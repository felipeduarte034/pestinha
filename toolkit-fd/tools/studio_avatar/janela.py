"""JANELA - integra palco, controles, loop automático e hot-reload de arquivos."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QFileSystemWatcher, QTimer
from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QWidget

from .controles import EMOCOES, ControlesWidget
from .palco import PalcoWidget

RAIZ = Path(__file__).resolve().parents[3]
ARQUIVOS_MONITORADOS = [
    str(RAIZ / "pestinha" / "body" / "desenho_gato.py"),
    str(RAIZ / "pestinha" / "body" / "desenho_gato_v2.py"),
    str(RAIZ / "pestinha" / "body" / "desenho_rosto.py"),
]


class StudioJanela(QMainWindow):
    """Janela principal do Studio de Avatar com hot-reload automático."""

    def __init__(self):
        """Monta o layout dividido e conecta sinais e monitoramento de arquivos."""
        super().__init__()
        self.setWindowTitle("Studio de Avatar — Hirax Pestinha")
        self.resize(840, 520)

        central = QWidget()
        layout = QHBoxLayout(central)
        self.palco = PalcoWidget()
        self.controles = ControlesWidget()
        layout.addWidget(self.palco, 1)
        layout.addWidget(self.controles)
        self.setCentralWidget(central)

        self._loop_idx = 0
        self._loop_timer = QTimer(self)
        self._loop_timer.timeout.connect(self._proximo_loop)

        self.controles.avatar_mudou.connect(self._set_avatar)
        self.controles.avatar2_mudou.connect(self._set_avatar2)
        self.controles.comparar_mudou.connect(self._set_comparar)
        self.controles.emocao_mudou.connect(self._set_emocao)
        self.controles.zoom_mudou.connect(self._set_zoom)
        self.controles.fundo_mudou.connect(self._set_fundo)
        self.controles.seguir_mouse_mudou.connect(self._set_mouse)
        self.controles.iris_livre_mudou.connect(self._set_iris)
        self.controles.loop_mudou.connect(self._set_loop)
        self.controles.piscar.connect(self.palco.disparar_piscada)
        self.controles.carinho.connect(self.palco.disparar_carinho)
        self.controles.exclamacao.connect(self.palco.disparar_exclamacao)
        self.controles.escuta.connect(self.palco.disparar_escuta)
        self.controles.recarregar.connect(self.palco.recarregar_modulos)

        self._watcher = QFileSystemWatcher(self)
        existentes = [arq for arq in ARQUIVOS_MONITORADOS if Path(arq).exists()]
        if existentes:
            self._watcher.addPaths(existentes)
        self._watcher.fileChanged.connect(self._ao_salvar_arquivo)

    def _set_avatar(self, avatar: str) -> None:
        self.palco.avatar = avatar
        self.palco.update()

    def _set_avatar2(self, avatar2: str) -> None:
        self.palco.avatar2 = avatar2
        self.palco.update()

    def _set_comparar(self, ativo: bool) -> None:
        self.palco.comparar = ativo
        self.palco.update()

    def _set_emocao(self, emocao: str) -> None:
        self.palco.emocao = emocao
        self.palco.update()

    def _set_zoom(self, zoom: float) -> None:
        self.palco.zoom = zoom
        self.palco.update()

    def _set_fundo(self, escuro: bool) -> None:
        self.palco.fundo_escuro = escuro
        self.palco.update()

    def _set_mouse(self, seguir: bool) -> None:
        self.palco.seguir_mouse = seguir
        if not seguir:
            self.palco.gaze = (0.0, 0.0)
        self.palco.update()

    def _set_iris(self, livre: bool) -> None:
        self.palco.iris_livre = livre
        self.palco.update()

    def _set_loop(self, ativo: bool) -> None:
        if ativo:
            self._loop_timer.start(2000)
        else:
            self._loop_timer.stop()

    def _proximo_loop(self) -> None:
        self._loop_idx = (self._loop_idx + 1) % len(EMOCOES)
        self.palco.emocao = EMOCOES[self._loop_idx]
        self.palco.update()

    def _ao_salvar_arquivo(self, caminho: str) -> None:
        QTimer.singleShot(120, self.palco.recarregar_modulos)
        if Path(caminho).exists() and caminho not in self._watcher.files():
            self._watcher.addPath(caminho)
