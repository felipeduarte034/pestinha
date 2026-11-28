"""DESENHO GATO V2 - versão neon fiel à arte conceitual da Safira (borda dupla, olhos kawaii, cauda preenchida)."""

import math
import time

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QLinearGradient, QPainterPath, QPen, QPolygonF

from .desenho_rosto import Aparencia

W_V2, H_V2 = 108, 102

APARENCIA_SAFIRA_V2 = Aparencia(
    moldura=QColor("#4ef2ff"),
    casca=QColor("#111b2c"),
    tela=QColor("#172235"),
    olho=QColor("#3ee8ff"),
    brilho=QColor("#ffffff"),
)


def _grad_neon(y_top: float, y_bot: float) -> QLinearGradient:
    """Gradiente vertical ciano brilhante -> azul safira."""
    g = QLinearGradient(0, y_top, 0, y_bot)
    g.setColorAt(0.0, QColor("#6ff7ff"))
    g.setColorAt(0.55, QColor("#29b6ff"))
    g.setColorAt(1.0, QColor("#2a6bff"))
    return g


def _desenhar_cauda_v2(p, emotion: str, carinho: bool, t: float):
    """Cauda preenchida articulada (cadeia de segmentos de comprimento fixo = flexível e natural)."""
    bx, by = W_V2 / 2 - 6, H_V2 / 2 - 22
    esp_ext = 13.5
    esp_int = 9.0

    # (ângulo inicial em graus, curvatura por segmento, velocidade, amplitude em graus, atraso de fase)
    if emotion == "bravo":
        ang0, curva, vel, amp, fase = -15.0, -14.0, 7.5, 16.0, 0.55
    elif emotion == "assustado":
        esp_ext, esp_int = 16.0, 10.5
        ang0, curva, vel, amp, fase = -68.0, -5.0, 26.0, 4.0, 0.35
    elif emotion in ("triste", "dormindo"):
        ang0, curva, vel, amp, fase = 28.0, 22.0, 1.1, 2.5, 0.45
    elif carinho or emotion == "feliz":
        ang0, curva, vel, amp, fase = -32.0, -18.0, 4.8, 11.0, 0.55
    else:
        # Observando / Contente / Curioso: caída suave e flexível
        ang0, curva, vel, amp, fase = 18.0, 19.0, 2.2, 8.5, 0.55

    # Calcula 6 pontos articulados de comprimento fixo com amplitude crescente (efeito chicote na ponta)
    seg_len = 13.0
    pontos = [QPointF(bx, by)]
    x, y = bx, by
    ang_acum = ang0
    for i in range(1, 6):
        fator_chicote = 0.25 + 1.85 * ((i / 5.0) ** 1.4)
        ang_local = ang_acum + (amp * fator_chicote) * math.sin(vel * t - i * (fase + 0.22))
        rad = math.radians(ang_local)
        x += math.cos(rad) * seg_len
        y += math.sin(rad) * seg_len
        pontos.append(QPointF(x, y))
        ang_acum += curva

    # Liga os pontos com curva suave (quadTo nos pontos médios)
    path = QPainterPath()
    path.moveTo(pontos[0])
    for i in range(1, len(pontos) - 1):
        mid = QPointF((pontos[i].x() + pontos[i + 1].x()) / 2, (pontos[i].y() + pontos[i + 1].y()) / 2)
        path.quadTo(pontos[i], mid)
    path.lineTo(pontos[-1])

    ys = [pt.y() for pt in pontos]
    # Glow externo suave
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor(41, 182, 255, 55), esp_ext + 4.5, Qt.SolidLine, Qt.RoundCap))
    p.drawPath(path)

    # Contorno neon externo
    p.setPen(QPen(_grad_neon(min(ys) - 5, max(ys) + 5), esp_ext, Qt.SolidLine, Qt.RoundCap))
    p.drawPath(path)

    # Interior escuro da cauda
    p.setPen(QPen(QColor("#111b2c"), esp_int, Qt.SolidLine, Qt.RoundCap))
    p.drawPath(path)


def _desenhar_orelhas_v2(p, emotion: str, carinho: bool, escutando: bool, t: float):
    """Orelhas com pontas arredondadas, contorno neon e degradê interno."""
    top_y = -H_V2 / 2 + 6

    if emotion in ("bravo", "assustado"):
        ang_base = 20.0
    elif emotion in ("triste", "dormindo"):
        ang_base = 14.0
    elif escutando or emotion == "curioso":
        ang_base = -7.0
    elif carinho or emotion in ("feliz", "contente"):
        ang_base = math.sin(t * 5.0) * 4.5
    else:
        ang_base = 0.0

    ciclo = t % 4.5
    twitch = math.sin((ciclo - 4.1) * math.pi / 0.25) * 9.0 if 4.1 < ciclo < 4.35 else 0.0

    for sinal in (-1, 1):
        ang = ang_base + (twitch if sinal == 1 and ang_base == 0.0 else 0.0)
        pivo_x, pivo_y = sinal * 32, top_y
        p.save()
        p.translate(pivo_x, pivo_y)
        p.rotate(sinal * ang)
        p.translate(-pivo_x, -pivo_y)

        # Forma externa da orelha com pontinha mais definida (como na arte conceitual)
        ext = QPainterPath()
        ext.moveTo(sinal * 14, top_y + 2)
        ext.quadTo(sinal * 28, top_y - 22, sinal * 42, top_y - 31)
        ext.quadTo(sinal * 45, top_y - 33, sinal * 47, top_y - 28)
        ext.quadTo(sinal * 52, top_y - 12, sinal * 49, top_y + 10)
        ext.closeSubpath()

        # Glow + preenchimento + contorno neon
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(QColor(41, 182, 255, 65), 7, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.drawPath(ext)

        p.setBrush(QColor("#111b2c"))
        p.setPen(QPen(_grad_neon(top_y - 32, top_y + 10), 2.8, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.drawPath(ext)

        # Interior com degradê ciano -> azul acompanhando a pontinha
        interno = QPainterPath()
        interno.moveTo(sinal * 22, top_y + 1)
        interno.quadTo(sinal * 32, top_y - 14, sinal * 40, top_y - 21)
        interno.quadTo(sinal * 44, top_y - 10, sinal * 43, top_y + 4)
        interno.closeSubpath()
        g_int = QLinearGradient(0, top_y - 20, 0, top_y + 4)
        g_int.setColorAt(0.0, QColor("#7affff"))
        g_int.setColorAt(1.0, QColor("#2468ff"))
        p.setBrush(g_int)
        p.setPen(Qt.NoPen)
        p.drawPath(interno)

        p.restore()


def _desenhar_corpo_v2(p):
    """Moldura dupla arredondada com glow neon suave e tela com degradê sutil."""
    rect_ext = QRectF(-W_V2 / 2, -H_V2 / 2, W_V2, H_V2)
    rect_int = QRectF(-W_V2 / 2 + 8, -H_V2 / 2 + 8, W_V2 - 16, H_V2 - 16)

    # Glow externo
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor(41, 182, 255, 50), 10))
    p.drawRoundedRect(rect_ext, 26, 26)

    # Casca escura + borda neon externa
    p.setBrush(QColor("#101929"))
    p.setPen(QPen(_grad_neon(-H_V2 / 2, H_V2 / 2), 3.0))
    p.drawRoundedRect(rect_ext, 26, 26)

    # Tela interna + segunda borda neon fina
    g_tela = QLinearGradient(0, -H_V2 / 2 + 8, 0, H_V2 / 2 - 8)
    g_tela.setColorAt(0.0, QColor("#1f2c42"))
    g_tela.setColorAt(1.0, QColor("#131c2c"))
    p.setBrush(g_tela)
    p.setPen(QPen(_grad_neon(-H_V2 / 2 + 8, H_V2 / 2 - 8), 2.2))
    p.drawRoundedRect(rect_int, 20, 20)


def _desenhar_olhos_v2(p, shape, gaze, blink, emotion, carinho, iris_livre):
    """Olhos ovais estilo anime/neon com anel ciano, pupila azul escura e 2 brilhos brancos."""
    gx, gy = gaze
    for side in (-1, 1):
        cx = side * 22 + gx * 3.5
        cy = shape["dy"] + gy * 2.5

        if carinho:
            arc = QPainterPath()
            arc.moveTo(cx - 10, cy + 3)
            arc.quadTo(cx, cy - 10, cx + 10, cy + 3)
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(QColor("#5cf2ff"), 3.8, Qt.SolidLine, Qt.RoundCap))
            p.drawPath(arc)
            continue

        if emotion == "dormindo":
            arc = QPainterPath()
            arc.moveTo(cx - 10, cy)
            arc.quadTo(cx, cy + 7, cx + 10, cy)
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(QColor("#48cfff"), 3.2, Qt.SolidLine, Qt.RoundCap))
            p.drawPath(arc)
            continue

        if emotion == "assustado":
            w = 28.0
            h = max(42.0 * blink, 3.0)
        elif emotion == "curioso":
            w = 27.0
            h = max(29.0 * blink, 3.0)
        else:
            w = min(22.0, shape["w"] * 0.85)
            h = max(min(30.0, shape["h"] * 0.92) * blink, 3.0)
        top = cy - h / 2

        eye = QPainterPath()
        eye.addEllipse(QRectF(cx - w / 2, top, w, h))

        p.save()
        p.setClipPath(eye)

        # Anel externo ciano/azul brilhante
        g_olho = QLinearGradient(0, top, 0, top + h)
        g_olho.setColorAt(0.0, QColor("#358bff"))
        g_olho.setColorAt(0.55, QColor("#3be4ff"))
        g_olho.setColorAt(1.0, QColor("#7effff"))
        p.fillPath(eye, g_olho)

        inner = shape["inner"] * h
        outer = shape["outer"] * h

        # Pupila azul-escura centralizada (acompanha o mouse se iris_livre)
        if h > 10:
            dx = gx * (w * 0.22) if iris_livre else gx * 2.0
            dy = gy * (h * 0.18) if iris_livre else gy * 1.5
            px, py = cx + dx, cy + dy
            if emotion == "assustado":
                pw, ph = w * 0.24, h * 0.24
            elif emotion == "observando":
                pw, ph = w * 0.28, h * 0.70
            elif emotion == "curioso":
                pw, ph = w * 0.78, h * 0.78
            else:
                pw, ph = w * 0.56, h * 0.62
            g_pup = QLinearGradient(0, py - ph / 2, 0, py + ph / 2)
            g_pup.setColorAt(0.0, QColor("#183266"))
            g_pup.setColorAt(1.0, QColor("#2557a8"))
            p.setBrush(g_pup)
            p.setPen(Qt.NoPen)
            p.drawEllipse(QPointF(px, py), pw / 2, ph / 2)

            # Brilho grande superior + brilho pequeno inferior
            p.setBrush(QColor("#ffffff"))
            p.drawEllipse(QPointF(px + 2.8, py - ph * 0.24), 3.3, 3.3)
            p.drawEllipse(QPointF(px - 3.6, py + ph * 0.24), 1.6, 1.6)

        # Pálpebras inclinadas por cima (bravo, triste, etc. — sem corte no curioso)
        if emotion != "curioso" and (inner > 0.5 or outer > 0.5):
            lid = QPolygonF([
                QPointF(cx - w / 2 - 2, top - 2),
                QPointF(cx + w / 2 + 2, top - 2),
                QPointF(cx + w / 2 + 2, top + (outer if side > 0 else inner)),
                QPointF(cx - w / 2 - 2, top + (inner if side > 0 else outer)),
            ])
            p.setBrush(QColor("#182438"))
            p.setPen(Qt.NoPen)
            p.drawPolygon(lid)

        # Bochecha sorrindo por baixo do olho (contente e feliz, igual ao Bryan)
        smile = shape.get("smile", 0.0)
        if smile > 0.05:
            cheek_h = h * smile * 0.72
            p.setBrush(QColor("#162134"))
            p.setPen(Qt.NoPen)
            p.drawEllipse(QRectF(cx - w * 0.65, top + h - cheek_h, w * 1.3, cheek_h * 1.9))

        p.restore()


def _desenhar_rosto_v2(p):
    """Narizinho fofo, boquinha :3 e 2 bigodinhos curtos de cada lado."""
    cor = QColor("#67f3ff")
    # Narizinho suave
    nariz = QPolygonF([QPointF(-3.5, 9), QPointF(3.5, 9), QPointF(0, 13.5)])
    p.setBrush(cor)
    p.setPen(Qt.NoPen)
    p.drawPolygon(nariz)

    # Boquinha :3
    boca = QPainterPath()
    boca.moveTo(-7.5, 16)
    boca.quadTo(-3.8, 21.5, 0, 15.5)
    boca.quadTo(3.8, 21.5, 7.5, 16)
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(cor, 2.3, Qt.SolidLine, Qt.RoundCap))
    p.drawPath(boca)

    # 2 bigodinhos curtos de cada lado
    p.setPen(QPen(QColor("#48d9ff"), 2.1, Qt.SolidLine, Qt.RoundCap))
    for sinal in (-1, 1):
        p.drawLine(QPointF(sinal * 35, 14), QPointF(sinal * 41, 13))
        p.drawLine(QPointF(sinal * 35, 19), QPointF(sinal * 40, 21))


def _desenhar_garras_gota(p, cx: float, gy_base: float, garra_len: float):
    """Desenha 3 garras em formato de gota/unha curvada em arco."""
    garras_cfg = [
        (-7.2, -1.8, garra_len * 0.85, -1.4),
        (0.0, 0.4, garra_len * 1.15, 0.0),
        (7.2, -1.8, garra_len * 0.85, 1.4),
    ]
    for dx, dy_off, comp, curva_x in garras_cfg:
        gx = cx + dx
        gy = gy_base + dy_off
        garra = QPainterPath()
        garra.moveTo(gx, gy - 1.2)
        garra.quadTo(gx - 2.6, gy + comp * 0.35, gx + curva_x, gy + comp)
        garra.quadTo(gx + 2.6, gy + comp * 0.35, gx, gy - 1.2)
        garra.closeSubpath()

        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(QColor(110, 245, 255, 110), 2.6, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.drawPath(garra)

        g_garra = QLinearGradient(0, gy - 1.0, 0, gy + comp)
        g_garra.setColorAt(0.0, QColor("#ffffff"))
        g_garra.setColorAt(0.7, QColor("#b8fbff"))
        g_garra.setColorAt(1.0, QColor("#5eeeff"))
        p.setBrush(g_garra)
        p.setPen(Qt.NoPen)
        p.drawPath(garra)


def _desenhar_patinhas_v2(p, emotion: str, carinho: bool = False, cutucando_lado: int = 0):
    """Patinhas com garras em bravo/assustado e patinha cutucando (sem garras) quando cutucando_lado != 0."""
    base_y = H_V2 / 2 - 5.0
    pw, ph = 22.0, 15.0

    if emotion == "assustado":
        # Ambas as patinhas esticadas para fora com garras (espelhadas)
        for sinal in (-1, 1):
            p.save()
            p.scale(-sinal, 1.0)
            p.translate(-W_V2 / 2 + 1, H_V2 / 2 - 14)
            p.rotate(-18.0)

            braco = QPainterPath()
            braco.moveTo(0, -6.2)
            braco.lineTo(-21, -6.2)
            braco.quadTo(-32.5, -6.2, -33.0, 0.5)
            braco.quadTo(-32.5, 7.5, -21, 7.2)
            braco.lineTo(0, 6.2)
            braco.closeSubpath()

            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(QColor(41, 182, 255, 65), 5.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            p.drawPath(braco)
            p.setBrush(QColor("#111b2c"))
            p.setPen(QPen(_grad_neon(-8, 8), 2.3, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            p.drawPath(braco)

            p.translate(-30.0, 0.8)
            p.rotate(86.0)
            _desenhar_garras_gota(p, 0.0, 0.0, 6.5)
            p.restore()
        return

    if emotion == "bravo":
        for sinal in (-1, 1):
            cx = sinal * 23.0
            cy = base_y + 1.5
            rect = QRectF(cx - pw / 2, cy - ph / 2, pw, ph)

            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(QColor(41, 182, 255, 65), 6.0))
            p.drawRoundedRect(rect, 9, 9)

            p.setBrush(QColor("#111b2c"))
            p.setPen(QPen(_grad_neon(cy - ph / 2, cy + ph / 2), 2.4))
            p.drawRoundedRect(rect, 9, 9)

            p.setPen(QPen(QColor("#48d9ff"), 1.6, Qt.SolidLine, Qt.RoundCap))
            for dx in (-4.2, 4.2):
                p.drawLine(QPointF(cx + dx, cy + 1.0), QPointF(cx + dx, cy + ph / 2 - 2.0))

            _desenhar_garras_gota(p, cx, cy + ph / 2 - 3.2, 6.2)
        return

    # Patinha esticada cutucando (sem garras) para o lado do alvo (-1 esq, +1 dir)
    if cutucando_lado in (-1, 1) and not carinho and emotion not in ("dormindo", "triste"):
        p.save()
        p.scale(-cutucando_lado, 1.0)
        p.translate(-W_V2 / 2 + 1, H_V2 / 2 - 14)
        p.rotate(-16.0)

        braco = QPainterPath()
        braco.moveTo(0, -6.0)
        braco.lineTo(-22, -6.0)
        braco.quadTo(-32.5, -6.0, -32.5, 0.8)
        braco.quadTo(-32.5, 7.5, -22, 7.0)
        braco.lineTo(0, 6.0)
        braco.closeSubpath()

        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(QColor(41, 182, 255, 65), 5.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.drawPath(braco)
        p.setBrush(QColor("#111b2c"))
        p.setPen(QPen(_grad_neon(-8, 8), 2.3, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.drawPath(braco)

        p.setPen(QPen(QColor("#48d9ff"), 1.5, Qt.SolidLine, Qt.RoundCap))
        p.drawLine(QPointF(-24, -1.5), QPointF(-27, 4.5))
        p.drawLine(QPointF(-19, -0.5), QPointF(-21.5, 5.5))
        p.restore()

        # Outra patinha apoiada na borda inferior (sem garras)
        outro = -cutucando_lado
        cx = outro * 23.0
        cy = base_y + 1.5
        rect = QRectF(cx - pw / 2, cy - ph / 2, pw, ph)
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(QColor(41, 182, 255, 65), 6.0))
        p.drawRoundedRect(rect, 9, 9)
        p.setBrush(QColor("#111b2c"))
        p.setPen(QPen(_grad_neon(cy - ph / 2, cy + ph / 2), 2.4))
        p.drawRoundedRect(rect, 9, 9)
        p.setPen(QPen(QColor("#48d9ff"), 1.6, Qt.SolidLine, Qt.RoundCap))
        for dx in (-4.2, 4.2):
            p.drawLine(QPointF(cx + dx, cy + 1.0), QPointF(cx + dx, cy + ph / 2 - 2.0))


def draw_cat_face_v2(
    p, shape, gaze, blink, emotion, carinho=False, aparencia=None,
    iris_livre=True, escutando=False, cutucando_lado=0,
):
    """Desenha a Safira v2 (Neon) completa com animações de orelhas, cauda e patinhas."""
    t = time.monotonic()
    _desenhar_cauda_v2(p, emotion, carinho, t)
    _desenhar_orelhas_v2(p, emotion, carinho, escutando, t)
    _desenhar_corpo_v2(p)
    _desenhar_olhos_v2(p, shape, gaze, blink, emotion, carinho, iris_livre)
    _desenhar_rosto_v2(p)
    _desenhar_patinhas_v2(p, emotion, carinho=carinho, cutucando_lado=cutucando_lado)
