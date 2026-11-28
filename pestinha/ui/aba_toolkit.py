"""ABA TOOLKIT - aba dedicada nas Configurações para áudio TTS, escuta, avatar e logs."""

import subprocess

from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from .. import config

DESCRICAO_COMANDOS = [
    ("jogar bolinha", "Coloca/joga a bolinha de tênis perto do pet."),
    ("guardar bolinha", "Esconde/guarda a bolinha de tênis."),
    ("trabalhar", "Pede para o pet sentar no notebook (ele pode aceitar ou recusar)."),
    ("dormir", "Pede para o pet dormir (se estiver acordado)."),
    ("esconder / mostrar notebook", "Alterna a visibilidade do notebook na tela."),
    ("aprontar / travessura", "Dispara uma travessura agora (bilhete ou meme, se Travessuras estiver ligado)."),
    ("limpar", "Fecha todos os bilhetes e memes abertos na tela."),
    ("castigo", "Mostra ou esconde a placa do Cantinho do Castigo."),
    ("pausar / voltar", "Pausa ou retoma o pet."),
    ("esconder", "Esconde o pet da tela (volta pelo ícone da bandeja)."),
    ("mudo", "Silencia os áudios TTS dos bilhetes e cartazes (audio = False)."),
    ("falar", "Religa os áudios TTS dos bilhetes e cartazes (audio = True; não fala na hora)."),
    ("parar escuta", "Desliga o microfone/escuta por voz (religue pelo menu do pet ou Configurações)."),
]


def abrir_modal_comandos(parent=None):
    """Abre um modal informativo com a descrição exata de cada comando de voz."""
    dlg = QDialog(parent)
    dlg.setWindowTitle("Descrição dos Comandos de Voz")
    dlg.resize(620, 420)
    if parent is not None:
        dlg.setStyleSheet(parent.styleSheet())

    layout = QVBoxLayout(dlg)
    titulo = QLabel("COMANDOS DE VOZ")
    titulo.setObjectName("title")
    layout.addWidget(titulo)

    sub = QLabel("Fale uma palavra-chave ativa (aparece '?' sobre o pet por 5s) e diga o comando:")
    sub.setObjectName("hint")
    sub.setWordWrap(True)
    layout.addWidget(sub)

    grid = QGridLayout()
    grid.setSpacing(6)
    for row, (cmd, desc) in enumerate(DESCRICAO_COMANDOS):
        lbl_cmd = QLabel(f"<b>{cmd}</b>")
        lbl_desc = QLabel(desc)
        lbl_desc.setObjectName("hint")
        lbl_desc.setWordWrap(True)
        grid.addWidget(lbl_cmd, row, 0)
        grid.addWidget(lbl_desc, row, 1)
    grid.setColumnStretch(1, 1)
    layout.addLayout(grid)

    btn_ok = QPushButton("Fechar")
    btn_ok.setObjectName("start")
    btn_ok.clicked.connect(dlg.accept)
    row_btn = QHBoxLayout()
    row_btn.addStretch(1)
    row_btn.addWidget(btn_ok)
    layout.addLayout(row_btn)
    dlg.exec()


def abrir_logs_terminal(log_file, filtro="todos"):
    """Abre um terminal PowerShell em UTF-8 acompanhando o log (escuta, comportamento ou todos)."""
    log_file.parent.mkdir(parents=True, exist_ok=True)
    if not log_file.exists():
        log_file.write_text("", encoding="utf-8")

    utf8 = "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8"
    base = f"Get-Content -Path '{log_file}' -Encoding UTF8 -Wait -Tail 40"
    if filtro == "escuta":
        cmd = f"{utf8}; {base} | Where-Object {{ $_ -match '\\[escuta\\]' }}"
    elif filtro == "comportamento":
        cmd = f"{utf8}; {base} | Where-Object {{ $_ -notmatch '\\[escuta\\]' }}"
    else:
        cmd = f"{utf8}; {base}"

    subprocess.Popen(
        ["powershell", "-NoExit", "-Command", cmd],
        creationflags=subprocess.CREATE_NEW_CONSOLE,
    )


def criar_aba_toolkit(perms, paths, boxes, on_set):
    """Monta o QScrollArea completo da aba Toolkit (áudio, escuta, avatar, comandos e logs)."""
    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setFrameShape(scroll.Shape.NoFrame)
    content = QWidget()
    content.setObjectName("conteudo")
    scroll.setWidget(content)

    root = QVBoxLayout(content)
    root.setSpacing(8)

    title = QLabel("TOOLKIT")
    title.setObjectName("title")
    root.addWidget(title)
    hint = QLabel("Recursos adicionais do fork (áudio TTS, escuta por voz, avatar e diagnóstico).")
    hint.setObjectName("hint")
    hint.setWordWrap(True)
    root.addWidget(hint)

    wake_pills = {}

    def atualizar_wake_words(_checked=False):
        selecionadas = [k for k, btn in wake_pills.items() if btn.isChecked()]
        on_set("wake_words", selecionadas or ["safira"])

    for group_title, items in config.TOOLKIT_PERMISSION_GROUPS:
        group = QGroupBox(group_title)
        layout = QVBoxLayout(group)
        for key, label, description in items:
            box = QCheckBox(label)
            box.setChecked(bool(perms[key]))
            box.setToolTip(description)
            box.toggled.connect(lambda on, k=key: on_set(k, on))
            boxes[key] = box
            layout.addWidget(box)
            desc = QLabel(description)
            desc.setObjectName("hint")
            desc.setWordWrap(True)
            desc.setContentsMargins(26, 0, 0, 4)
            layout.addWidget(desc)

        if group_title == "Áudio e Voz":
            ww_lbl = QLabel("Palavras-chave ativas (pode marcar várias):")
            ww_lbl.setObjectName("hint")
            layout.addWidget(ww_lbl)
            ww_grid = QGridLayout()
            ww_grid.setSpacing(8)
            ativas = set(perms.get("wake_words", ["safira", "oi_amigo"]))
            for idx, (ww_id, ww_label) in enumerate(config.WAKE_WORDS_OPCOES):
                pill = QPushButton(ww_label)
                pill.setObjectName("pill")
                pill.setCheckable(True)
                pill.setChecked(ww_id in ativas)
                pill.toggled.connect(atualizar_wake_words)
                wake_pills[ww_id] = pill
                ww_grid.addWidget(pill, idx // 2, idx % 2)
            layout.addLayout(ww_grid)
        root.addWidget(group)

    g_cmds = QGroupBox("Comandos de Voz Disponíveis")
    l_cmds = QVBoxLayout(g_cmds)
    cmds_txt = QLabel(
        "• Bolinha:  \"jogar bolinha\"  |  \"guardar bolinha\"\n"
        "• Rotina:   \"trabalhar\"  |  \"dormir\"  |  \"esconder notebook\"  |  \"mostrar notebook\"\n"
        "• Ações:    \"aprontar\"  |  \"travessura\"  |  \"limpar\"  |  \"castigo\"\n"
        "• Controle: \"pausar\"  |  \"voltar\"  |  \"esconder\"  |  \"mudo\"  |  \"falar\"  |  \"parar escuta\""
    )
    cmds_txt.setObjectName("hint")
    cmds_txt.setWordWrap(True)
    l_cmds.addWidget(cmds_txt)
    btn_info = QPushButton("ℹ Ver descrição exata de cada comando")
    btn_info.clicked.connect(lambda: abrir_modal_comandos(scroll.window()))
    l_cmds.addWidget(btn_info)
    root.addWidget(g_cmds)

    g_diag = QGroupBox("Diagnóstico (Logs ao vivo em UTF-8)")
    l_diag = QHBoxLayout(g_diag)
    for rotulo, filtro in (
        ("Logs: Escuta", "escuta"),
        ("Logs: Comportamento", "comportamento"),
        ("Logs: Todos", "todos"),
    ):
        btn = QPushButton(rotulo)
        btn.clicked.connect(lambda _=False, f=filtro: abrir_logs_terminal(paths.log, f))
        l_diag.addWidget(btn)
    root.addWidget(g_diag)

    root.addStretch(1)
    return scroll
