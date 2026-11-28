"""PALCO - widget de preview em tempo real dos avatares com zoom, mouse e animações."""

from __future__ import annotations

import importlib
import time

from PySide6.QtCore import QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QFont, QPainter
from PySide6.QtWidgets import QWidget

from pestinha.body import desenho_gato, desenho_gato_v2, desenho_rosto
from pestinha.body.indicador_escuta import desenhar_interrogacao
from pestinha.core.emotion import EYE_SHAPES


class PalcoWidget(QWidget):
    """Canvas central que renderiza o avatar escolhido com zoom e estados interativos."""

    def __init__(self):
        """Inicializa o palco no modo Safira (Gato) com zoom 2x."""
        super().__init__()
        self.setMinimumSize(460, 420)
        self.setMouseTracking(True)

        self.avatar = "safira_v2"
        self.avatar2 = "bryan"
        self.comparar = False
        self.emocao = "observando"
        self.zoom = 2.0
        self.fundo_escuro = True
        self.seguir_mouse = True
        self.iris_livre = True

        self.gaze = (0.0, 0.0)
        self.blink_until = 0.0
        self.carinho_until = 0.0
        self.exclamacao_until = 0.0
        self.escutando_until = 0.0

        self._timer = QTimer(self)
        self._timer.timeout.connect(self.update)
        self._timer.start(33)

    def recarregar_modulos(self) -> None:
        """Recarrega os módulos de desenho para hot-reload em tempo real."""
        try:
            importlib.reload(desenho_rosto)
            importlib.reload(desenho_gato)
            importlib.reload(desenho_gato_v2)
            self.update()
        except Exception as err:
            print(f"[studio] erro no hot-reload: {err}")

    def disparar_piscada(self) -> None:
        """Força uma piscada curta."""
        self.blink_until = time.monotonic() + 0.16

    def disparar_carinho(self) -> None:
        """Mostra olhos fechados de carinho (^ ^) por 2s."""
        self.carinho_until = time.monotonic() + 2.0

    def disparar_exclamacao(self) -> None:
        """Mostra '!' por 2s (substituindo '?')."""
        self.escutando_until = 0.0
        self.exclamacao_until = time.monotonic() + 2.0

    def disparar_escuta(self) -> None:
        """Mostra '?' por 3s (substituindo '!')."""
        self.exclamacao_until = 0.0
        self.escutando_until = time.monotonic() + 3.0

    def mouseMoveEvent(self, event):
        """Direciona o olhar do pet para o ponteiro do mouse dentro do palco."""
        if not self.seguir_mouse:
            self.gaze = (0.0, 0.0)
            return
        pos = event.position()
        dx = (pos.x() - self.width() / 2) / max(1.0, self.width() / 2)
        dy = (pos.y() - self.height() / 2) / max(1.0, self.height() / 2)
        self.gaze = (max(-1.0, min(1.0, dx)), max(-1.0, min(1.0, dy)))

    def _desenhar_avatar(self, p, nome_avatar: str, cx: float, cy: float, shape, blink, carinho, agora):
        """Renderiza um avatar específico na posição (cx, cy) com zoom e indicadores."""
        p.save()
        p.translate(cx, cy)
        p.scale(self.zoom, self.zoom)

        if nome_avatar == "safira_v2":
            ap = desenho_gato_v2.APARENCIA_SAFIRA_V2
            desenho_gato_v2.draw_cat_face_v2(
                p, shape, self.gaze, blink, self.emocao,
                carinho=carinho, aparencia=ap, iris_livre=self.iris_livre,
                escutando=(agora < self.escutando_until),
            )
        elif nome_avatar == "safira":
            ap = desenho_gato.APARENCIA_SAFIRA
            desenho_gato.draw_cat_face(
                p, shape, self.gaze, blink, self.emocao,
                carinho=carinho, aparencia=ap, iris_livre=self.iris_livre,
                escutando=(agora < self.escutando_until),
            )
        else:
            ap = desenho_rosto.PADRAO
            desenho_rosto.draw_face(p, shape, self.gaze, blink, self.emocao, carinho=carinho, aparencia=ap)

        if self.emocao == "dormindo":
            desenho_rosto.draw_zzz(p, 0, 0, agora, ap.olho)
        if agora < self.escutando_until:
            desenhar_interrogacao(p, 0, 0, desenho_rosto.BODY_H + 16, ap.olho)
        elif agora < self.exclamacao_until:
            p.setPen(ap.olho)
            p.setFont(QFont("Consolas", 16, QFont.Bold))
            p.drawText(QRectF(-20, -desenho_rosto.BODY_H / 2 - 34, 40, 26), Qt.AlignCenter, "!")

        p.restore()

    def paintEvent(self, _event):
        """Desenha o fundo, um ou dois avatares lado a lado e o rótulo discreto da emoção."""
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.fillRect(self.rect(), QColor("#0c121f") if self.fundo_escuro else QColor("#e8eef5"))

        agora = time.monotonic()
        blink = 0.08 if agora < self.blink_until else 1.0
        carinho = agora < self.carinho_until
        shape = EYE_SHAPES.get(self.emocao, EYE_SHAPES["observando"])

        cy = self.height() / 2
        if self.comparar:
            self._desenhar_avatar(p, self.avatar, self.width() * 0.28, cy, shape, blink, carinho, agora)
            self._desenhar_avatar(p, self.avatar2, self.width() * 0.72, cy, shape, blink, carinho, agora)
        else:
            self._desenhar_avatar(p, self.avatar, self.width() / 2, cy, shape, blink, carinho, agora)

        # Rótulo discreto da emoção ativa no canto superior esquerdo
        cor_txt = QColor(180, 210, 235, 130) if self.fundo_escuro else QColor(40, 60, 80, 150)
        p.setPen(cor_txt)
        p.setFont(QFont("Consolas", 10))
        p.drawText(QRectF(14, 10, self.width() - 28, 22), Qt.AlignLeft | Qt.AlignVCenter, f"emoção: {self.emocao}")
        p.end()
