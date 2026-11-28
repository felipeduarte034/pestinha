"""CONTROLES - painel lateral com seletor de avatar, emoções, animações e loop."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

EMOCOES = (
    "observando",
    "feliz",
    "contente",
    "curioso",
    "bravo",
    "triste",
    "assustado",
    "dramatico",
    "dormindo",
)


class ControlesWidget(QWidget):
    """Painel de controle das emoções, animações, zoom e loop automático."""

    avatar_mudou = Signal(str)
    avatar2_mudou = Signal(str)
    comparar_mudou = Signal(bool)
    emocao_mudou = Signal(str)
    zoom_mudou = Signal(float)
    fundo_mudou = Signal(bool)
    seguir_mouse_mudou = Signal(bool)
    iris_livre_mudou = Signal(bool)
    loop_mudou = Signal(bool)

    piscar = Signal()
    carinho = Signal()
    exclamacao = Signal()
    escuta = Signal()
    recarregar = Signal()

    def __init__(self):
        """Monta os grupos de controle do Studio."""
        super().__init__()
        self.setFixedWidth(300)
        root = QVBoxLayout(self)
        root.setSpacing(10)

        # Avatar & Visual
        g_av = QGroupBox("Avatar & Palco")
        l_av = QVBoxLayout(g_av)

        row_av = QHBoxLayout()
        row_av.addWidget(QLabel("Avatar:"))
        self.combo_avatar = QComboBox()
        self.combo_avatar.addItem("Safira v2 (Neon)", "safira_v2")
        self.combo_avatar.addItem("Safira v1 (Gato)", "safira")
        self.combo_avatar.addItem("Bryan (Original)", "bryan")
        self.combo_avatar.currentIndexChanged.connect(
            lambda: self.avatar_mudou.emit(self.combo_avatar.currentData())
        )
        row_av.addWidget(self.combo_avatar, 1)
        l_av.addLayout(row_av)

        self.chk_comparar = QCheckBox("Comparar lado a lado")
        self.chk_comparar.toggled.connect(self._ao_comparar)
        l_av.addWidget(self.chk_comparar)

        row_av2 = QHBoxLayout()
        row_av2.addWidget(QLabel("Avatar 2:"))
        self.combo_avatar2 = QComboBox()
        self.combo_avatar2.addItem("Bryan (Original)", "bryan")
        self.combo_avatar2.addItem("Safira v1 (Gato)", "safira")
        self.combo_avatar2.addItem("Safira v2 (Neon)", "safira_v2")
        self.combo_avatar2.setEnabled(False)
        self.combo_avatar2.currentIndexChanged.connect(
            lambda: self.avatar2_mudou.emit(self.combo_avatar2.currentData())
        )
        row_av2.addWidget(self.combo_avatar2, 1)
        l_av.addLayout(row_av2)

        row_zoom = QHBoxLayout()
        row_zoom.addWidget(QLabel("Zoom:"))
        for valor in (1.0, 2.0, 3.0):
            btn = QPushButton(f"{int(valor)}x")
            btn.clicked.connect(lambda _=False, v=valor: self.zoom_mudou.emit(v))
            row_zoom.addWidget(btn)
        l_av.addLayout(row_zoom)

        self.chk_fundo = QCheckBox("Fundo escuro")
        self.chk_fundo.setChecked(True)
        self.chk_fundo.toggled.connect(self.fundo_mudou.emit)
        l_av.addWidget(self.chk_fundo)

        self.chk_mouse = QCheckBox("Olhos seguem o mouse")
        self.chk_mouse.setChecked(True)
        self.chk_mouse.toggled.connect(self.seguir_mouse_mudou.emit)
        l_av.addWidget(self.chk_mouse)

        self.chk_iris = QCheckBox("Íris livre 360° (Safira)")
        self.chk_iris.setChecked(True)
        self.chk_iris.toggled.connect(self.iris_livre_mudou.emit)
        l_av.addWidget(self.chk_iris)
        root.addWidget(g_av)

        # Emoções
        g_em = QGroupBox("Emoções")
        grid_em = QGridLayout(g_em)
        for i, nome in enumerate(EMOCOES):
            btn = QPushButton(nome.capitalize())
            btn.clicked.connect(lambda _=False, n=nome: self.emocao_mudou.emit(n))
            grid_em.addWidget(btn, i // 2, i % 2)
        root.addWidget(g_em)

        # Animações e Loop
        g_an = QGroupBox("Animações & Testes")
        grid_an = QGridLayout(g_an)
        acoes = [
            ("Piscar", self.piscar),
            ("Carinho (^ ^)", self.carinho),
            ("Exclamação (!)", self.exclamacao),
            ("Escutando (?)", self.escuta),
        ]
        for i, (rotulo, sinal) in enumerate(acoes):
            btn = QPushButton(rotulo)
            btn.clicked.connect(sinal.emit)
            grid_an.addWidget(btn, i // 2, i % 2)

        self.chk_loop = QCheckBox("Rodar loop automático (2s)")
        self.chk_loop.toggled.connect(self.loop_mudou.emit)
        grid_an.addWidget(self.chk_loop, 2, 0, 1, 2)

        btn_reload = QPushButton("Recarregar desenho agora")
        btn_reload.clicked.connect(self.recarregar.emit)
        grid_an.addWidget(btn_reload, 3, 0, 1, 2)
        root.addWidget(g_an)

        root.addStretch(1)

    def _ao_comparar(self, ativo: bool) -> None:
        """Habilita o seletor do segundo avatar e avisa a janela."""
        self.combo_avatar2.setEnabled(ativo)
        self.comparar_mudou.emit(ativo)
