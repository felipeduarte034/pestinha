"""INDICADOR ESCUTA - desenha o '?' sobre o pet quando está ouvindo comandos de voz."""

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QFont


def desenhar_interrogacao(painter, cx, cy, body_h, cor):
    """Desenha um '?' centralizado acima da cabeça do pet."""
    painter.setPen(cor)
    painter.setFont(QFont("Consolas", 18, QFont.Bold))
    painter.drawText(QRectF(cx - 20, cy - body_h / 2 - 32, 40, 28), Qt.AlignCenter, "?")
