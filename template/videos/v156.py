"""Video 156 — ¿Por qué se arruga la piel en el agua?  (Temporada 2 · regla vigente: pregunta situada)
Science: many people think fingertips wrinkle because the skin swells with water, but wrinkling does not happen when
the nerves to the finger are damaged: it is an active response controlled by the nervous system. After a long soak,
a nerve signal makes the blood vessels just under the skin constrict; with less volume underneath, the outer layer of
skin is pulled down and folds into wrinkles. One hypothesis (not proven) is that the wrinkles improve grip on wet
objects.
Sources: Science News (2025) "Wet fingers always wrinkle in the same way"; The Scientist "The science behind pruney
fingers"; PBS NewsHour "Wrinkled when wet: accidental or adaptive?".
Not claimed: minutes needed, water temperature, salt-dilution detail, that the grip benefit is proven.
"""
import math

ID = "156"
TITLE = "¿Por qué se arruga la piel en el agua?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué se te arrugan los dedos después de un baño largo?",
    "Mucha gente cree que la piel se hincha con el agua.",
    "Pero si los nervios del dedo están dañados, no se arruga.",
    "Es una respuesta del sistema nervioso.",
    "Tras un rato en el agua, los vasos sanguíneos bajo la piel se estrechan.",
    "Con menos volumen debajo, la piel de arriba se pliega en arrugas.",
    "Una hipótesis: esas arrugas ayudan a agarrar objetos mojados.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"arrugan", "dedos", "baño", "largo", "piel", "hincha", "agua", "nervios", "dedo", "dañados", "arruga",
            "respuesta", "sistema", "nervioso", "vasos", "sanguíneos", "estrechan", "volumen", "pliega", "arrugas",
            "hipótesis", "agarrar", "mojados"}

SKIN = (236, 186, 150)
SKIN_D = (196, 140, 106)
WATER = (60, 130, 200)
BLOOD = (200, 50, 60)
NERVE = (250, 210, 90)


def finger(E, d, x, y, s=1.0, wr=0.0, u=0.0):
    """Vertical finger pointing up, tip at (x, y)."""
    E.rrect(d, x - 85 * s, y, x + 85 * s, y + 520 * s, 85 * s, SKIN)
    E.rrect(d, x - 55 * s, y + 25 * s, x + 55 * s, y + 140 * s, 40 * s, (245, 214, 196))
    if wr > 0:
        for j in range(6):
            yy = y + 170 * s + 50 * s * j
            pts = []
            for q in range(13):
                f = q / 12
                pts.append((x - 70 * s + 140 * s * f, yy + 10 * s * wr * math.sin(f * 6 * math.pi + j)))
            E.line(d, pts, E.mix(SKIN, SKIN_D, wr), int(6 * s))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: hand in water, ripples moving, wrinkles forming
        E.rrect(d, 80, 760, 1000, 1180, 30, E.mix(WATER, (22, 33, 58), 0.3))
        for k in range(4):
            x0 = 120 + ((u * 120 + k * 230) % 760)
            E.line(d, [(x0, 780), (x0 + 120, 780)], (150, 200, 240), 6)
        for k, xx in enumerate((360, 540, 720)):
            finger(E, d, xx, 430 + 30 * abs(k - 1), 0.9, wr=min(1.0, 0.35 + u * 0.5))
        for k in range(6):
            ph = (u * 0.7 + k / 6) % 1.0
            E.circle(d, 200 + 130 * k, 1150 - 340 * ph, 10, fill=(170, 210, 245))
    elif i == 1:  # common belief: skin swells with water
        k = E.ease(t)
        finger(E, d, 540, 420, 1.0 + 0.12 * k)
        for j in range(6):
            ph = (u * 0.9 + j / 6) % 1.0
            side = -1 if j % 2 else 1
            E.arrow(d, 540 + side * (330 - 150 * ph), 560 + 70 * j, 540 + side * (290 - 150 * ph), 560 + 70 * j,
                    WATER, 6, 18)
        E.pill(d, "¿SE HINCHA?", 540, 320, 40, bg=E.COLD)
    elif i == 2:  # damaged nerves: no wrinkles
        finger(E, d, 540, 380, 1.0, wr=0.0)
        E.line(d, [(540, 900), (540, 1170)], NERVE, 10)
        E.line(d, [(540, 470), (540, 760)], NERVE, 10)
        E.cross(d, 540, 830, 50, E.HOT, 14)
        E.label(d, "NERVIO DAÑADO", 820, 700, 38, E.HOT)
        E.pill(d, "SIN ARRUGAS", 540, 300, 38)
    elif i == 3:  # nervous system response: signal travels along the nerve
        E.circle(d, 270, 470, 150, fill=(230, 150, 170))
        for j in range(3):
            E.line(d, [(160 + 70 * j, 420), (200 + 70 * j, 500)], (200, 110, 130), 8)
        E.label(d, "CEREBRO", 270, 680, 36, E.SIL)
        path = [(330, 600), (420, 820), (600, 900), (860, 830)]
        E.line(d, path, NERVE, 12)
        finger(E, d, 860, 520, 0.6)
        ph = (u * 0.9) % 1.0
        seg = min(2, int(ph * 3)); f = ph * 3 - seg
        px = path[seg][0] + (path[seg + 1][0] - path[seg][0]) * f
        py = path[seg][1] + (path[seg + 1][1] - path[seg][1]) * f
        E.circle(d, px, py, 26, fill=E.AMB)
        E.label(d, "SISTEMA NERVIOSO", 540, 1100, 46, E.AMB)
    elif i == 4:  # blood vessels under the skin constrict
        k = E.ease(t)
        E.rrect(d, 100, 440, 980, 560, 20, SKIN)
        E.label(d, "PIEL", 200, 400, 36, E.SIL)
        E.rrect(d, 100, 560, 980, 1060, 20, (180, 110, 100))
        for j, yy in enumerate((680, 900)):
            h = 70 * (1 - 0.6 * k)
            E.rrect(d, 140, yy - h, 940, yy + h, int(h), BLOOD)
            E.arrow(d, 540, yy - 150, 540, yy - h - 10, E.WHITE, 6, 20)
            E.arrow(d, 540, yy + 150, 540, yy + h + 10, E.WHITE, 6, 20)
        E.pill(d, "VASOS MÁS ESTRECHOS", 540, 1130, 36)
    elif i == 5:  # less volume below: outer skin folds
        k = E.ease(t)
        E.rrect(d, 100, 700, 980, 1060, 20, (180, 110, 100))
        E.rrect(d, 140, 860, 940, 900, 20, BLOOD)
        pts_top, pts_bot = [], []
        for q in range(61):
            f = q / 60
            xx = 100 + 880 * f
            yy = 600 + 60 * k * math.sin(f * 10 * math.pi) + 70 * k
            pts_top.append((xx, yy))
            pts_bot.append((xx, yy + 110))
        E.poly(d, pts_top + pts_bot[::-1], fill=SKIN)
        E.arrow(d, 540, 520, 540, 600 + 60 * k, E.AMB, 8, 24)
        E.label(d, "SE PLIEGA", 540, 420, 52, E.AMB)
    elif i == 6:  # hypothesis: better grip on wet objects
        E.circle(d, 540, 820, 150, fill=(110, 170, 230))
        for j in range(5):
            E.circle(d, 450 + 45 * j, 700 + 30 * math.sin(j + u * 3), 10, fill=(200, 230, 250))
        finger(E, d, 330, 560, 0.7, wr=1.0)
        finger(E, d, 750, 560, 0.7, wr=1.0)
        E.pill(d, "HIPÓTESIS", 540, 370, 40, bg=E.COLD)
        E.label(d, "MEJOR AGARRE", 540, 1120, 48, E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.5), ("zip", s[3] + 0.3, 0.8),
            ("whoosh", s[4] + 0.5, 0.6), ("pop", s[5] + 0.6), ("pop", s[6] + 0.6)]
