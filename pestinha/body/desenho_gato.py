"""DESENHO GATO - camada vetorial felina (orelhas, rabinho, bigodes e focinho) para a Safira."""

import math
import time

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QPainterPath, QPen, QPolygonF

from .desenho_rosto import Aparencia, BODY_H, BODY_W, draw_face

APARENCIA_SAFIRA = Aparencia(
    moldura=QColor("#29b6ff"),
    casca=QColor("#0c1524"),
    tela=QColor("#111e33"),
    olho=QColor("#38d6ff"),
    brilho=QColor("#dff8ff"),
)


def _desenhar_orelhas(p, ap: Aparencia, emotion: str, carinho: bool, escutando: bool, t: float):
    """Desenha as duas orelhinhas animadas conforme emoção, carinho e escuta."""
    top_y = -BODY_H / 2 + 4

    # Ângulo base em graus (positivo = abre/achata para fora; negativo = ergue/aponta)
    if emotion in ("bravo", "assustado"):
        ang_base = 22.0
    elif emotion in ("triste", "dormindo"):
        ang_base = 16.0
    elif escutando or emotion == "curioso":
        ang_base = -8.0
    elif carinho or emotion in ("feliz", "contente"):
        ang_base = math.sin(t * 5.0) * 5.0
    else:
        ang_base = 0.0

    # Twitch ocasional em uma orelha no estado de repouso
    ciclo = t % 4.5
    twitch_dir = math.sin((ciclo - 4.1) * math.pi / 0.25) * 10.0 if 4.1 < ciclo < 4.35 else 0.0

    for sinal in (-1, 1):
        ang = ang_base + (twitch_dir if sinal == 1 and ang_base == 0.0 else 0.0)
        pivo_x = sinal * 34
        pivo_y = top_y + 2

        p.save()
        p.translate(pivo_x, pivo_y)
        p.rotate(sinal * ang)
        p.translate(-pivo_x, -pivo_y)

        # Orelha externa
        ext = QPolygonF([
            QPointF(sinal * 18, top_y),
            QPointF(sinal * 46, top_y - 28),
            QPointF(sinal * 50, top_y + 6),
        ])
        p.setBrush(ap.casca)
        p.setPen(QPen(ap.moldura, 4, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.drawPolygon(ext)

        # Brilho interno da orelha
        interno = QPolygonF([
            QPointF(sinal * 25, top_y - 1),
            QPointF(sinal * 42, top_y - 18),
            QPointF(sinal * 44, top_y + 2),
        ])
        cor_interna = QColor(ap.olho)
        cor_interna.setAlpha(150)
        p.setBrush(cor_interna)
        p.setPen(Qt.NoPen)
        p.drawPolygon(interno)
        p.restore()


def _desenhar_rabinho(p, ap: Aparencia, emotion: str, carinho: bool, t: float):
    """Desenha a cauda animada conforme o estado emocional."""
    espessura = 6.0
    if emotion == "bravo":
        onda = math.sin(t * 10.0) * 14.0
        ponta_x, ponta_y = BODY_W / 2 + 22 + onda, BODY_H / 2 - 48
        ctrl2_x, ctrl2_y = BODY_W / 2 + 36 + onda * 0.6, BODY_H / 2 - 36
    elif emotion == "assustado":
        espessura = 8.5
        vib = math.sin(t * 24.0) * 2.5
        ponta_x, ponta_y = BODY_W / 2 + 14 + vib, BODY_H / 2 - 64
        ctrl2_x, ctrl2_y = BODY_W / 2 + 20, BODY_H / 2 - 42
    elif emotion in ("triste", "dormindo"):
        onda = math.sin(t * 0.9) * 2.0
        ponta_x, ponta_y = BODY_W / 2 + 24, BODY_H / 2 - 6 + onda
        ctrl2_x, ctrl2_y = BODY_W / 2 + 32, BODY_H / 2 - 2
    elif carinho or emotion == "feliz":
        vib = math.sin(t * 12.0) * 4.5
        ponta_x, ponta_y = BODY_W / 2 + 16 + vib, BODY_H / 2 - 58
        ctrl2_x, ctrl2_y = BODY_W / 2 + 36, BODY_H / 2 - 48
    else:
        onda = math.sin(t * 2.4) * 8.0
        ponta_x, ponta_y = BODY_W / 2 + 18 + onda, BODY_H / 2 - 52
        ctrl2_x, ctrl2_y = BODY_W / 2 + 34 + onda * 0.5, BODY_H / 2 - 44

    path = QPainterPath()
    path.moveTo(BODY_W / 2 - 4, BODY_H / 2 - 14)
    path.cubicTo(
        BODY_W / 2 + 24, BODY_H / 2 - 10,
        ctrl2_x, ctrl2_y,
        ponta_x, ponta_y,
    )
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(ap.moldura, espessura, Qt.SolidLine, Qt.RoundCap))
    p.drawPath(path)


def _desenhar_focinho_e_bigodes(p, ap: Aparencia):
    """Desenha narizinho pequeno, boquinha em 'w' e bigodes sutis."""
    # Narizinho triangular
    nariz = QPolygonF([
        QPointF(-4, 16),
        QPointF(4, 16),
        QPointF(0, 21),
    ])
    p.setBrush(ap.olho)
    p.setPen(Qt.NoPen)
    p.drawPolygon(nariz)

    # Boquinha felina
    boca = QPainterPath()
    boca.moveTo(-7, 24)
    boca.quadTo(-3.5, 28, 0, 23)
    boca.quadTo(3.5, 28, 7, 24)
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(ap.olho, 2, Qt.SolidLine, Qt.RoundCap))
    p.drawPath(boca)

    # Bigodes sutis nas laterais
    pen_bigode = QPen(ap.moldura, 1.8, Qt.SolidLine, Qt.RoundCap)
    p.setPen(pen_bigode)
    for sinal in (-1, 1):
        p.drawLine(QPointF(sinal * 32, 16), QPointF(sinal * 50, 12))
        p.drawLine(QPointF(sinal * 33, 22), QPointF(sinal * 52, 22))
        p.drawLine(QPointF(sinal * 32, 28), QPointF(sinal * 49, 32))


def _desenhar_olhos_iris_livre(p, shape, gaze, blink, emotion, ap: Aparencia):
    """Desenha os olhos com a bolinha centralizada se movendo em 360° na direção do mouse."""
    gx, gy = gaze
    for side in (-1, 1):
        w = shape["w"]
        h = max(shape["h"] * blink, 3.0)
        cx = side * 24 + gx * 4
        cy = shape["dy"] + gy * 3
        top = cy - h / 2

        eye = QPainterPath()
        r = shape.get("r", min(w, h) * 0.35)
        eye.addRoundedRect(QRectF(cx - w / 2, top, w, h), r, r)
        p.save()
        p.setClipPath(eye)
        p.fillPath(eye, ap.olho)

        inner = shape["inner"] * h
        outer = shape["outer"] * h

        # Bolinha/íris centralizada na área azul visível (antes da pálpebra)
        if h > 10 and emotion != "dormindo":
            ix = cx + gx * (w * 0.28)
            min_y = top + max(inner, outer) * 0.55 + 4.5
            max_y = top + h - 5.0
            centro_y = (min_y + max_y) / 2 if min_y < max_y else cy
            amp_y = max(0.0, (max_y - min_y) * 0.45)
            iy = max(min_y, min(max_y, centro_y + gy * amp_y))
            p.setBrush(ap.brilho)
            p.setPen(Qt.NoPen)
            p.drawEllipse(QPointF(ix, iy), 4.2, 4.2)

        # Pálpebras inclinadas por cima (bravo, triste, etc.)
        if inner > 0.5 or outer > 0.5:
            lid = QPolygonF([
                QPointF(cx - w / 2 - 2, top - 2),
                QPointF(cx + w / 2 + 2, top - 2),
                QPointF(cx + w / 2 + 2, top + (outer if side > 0 else inner)),
                QPointF(cx - w / 2 - 2, top + (inner if side > 0 else outer)),
            ])
            p.setBrush(ap.tela)
            p.setPen(Qt.NoPen)
            p.drawPolygon(lid)
        p.restore()


def draw_cat_face(p, shape, gaze, blink, emotion, carinho=False, aparencia=None, iris_livre=True, escutando=False):
    """Desenha o avatar de gato completo (rabinho + orelhas + rosto + focinho/bigodes)."""
    ap = aparencia or APARENCIA_SAFIRA
    t = time.monotonic()
    _desenhar_rabinho(p, ap, emotion, carinho, t)
    _desenhar_orelhas(p, ap, emotion, carinho, escutando, t)
    if iris_livre and not carinho and emotion != "dormindo":
        # Desenha só a carcaça/tela pelo draw_face (usando olhos fechados invisíveis? melhor desenhar carcaça direto)
        p.setBrush(ap.casca)
        p.setPen(QPen(ap.moldura, 5))
        p.drawRoundedRect(QRectF(-BODY_W / 2, -BODY_H / 2, BODY_W, BODY_H), 20, 20)
        p.setBrush(ap.tela)
        p.setPen(Qt.NoPen)
        p.drawRoundedRect(QRectF(-BODY_W / 2 + 9, -BODY_H / 2 + 9, BODY_W - 18, BODY_H - 18), 13, 13)
        _desenhar_olhos_iris_livre(p, shape, gaze, blink, emotion, ap)
    else:
        draw_face(p, shape, gaze, blink, emotion, carinho=carinho, aparencia=ap)
    _desenhar_focinho_e_bigodes(p, ap)
