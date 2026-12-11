"""Video 127 — ¿Cómo lee tu huella el celular?  (Temporada 2 · regla vigente: pregunta situada)
Science: a fingerprint is a pattern of ridges and valleys. A capacitive sensor is an array of tiny cells, each smaller
than the width of one ridge. Where a ridge touches the sensor, the cell under it has a greater capacitance and gives a
different (stronger) electrical output than a cell under a valley, where there is a pocket of air. Reading every cell,
the processor builds a picture of the fingerprint; the phone compares it with the one you registered and unlocks if
they match.
Sources: HowStuffWorks "How Fingerprint Scanners Work" (capacitance scanner); US patent 4353056 (capacitive
fingerprint sensor).
Not claimed: number of cells or resolution, optical/ultrasonic sensors, minutiae, security or error rates.
"""
import math

ID = "127"
TITLE = "¿Cómo lee tu huella el celular?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué tu celular se desbloquea solo con tu dedo?",
    "Tu huella tiene crestas y valles diminutos.",
    "Bajo el sensor hay una cuadrícula de celdas, más finas que una cresta.",
    "Donde una cresta toca, la celda detecta una señal eléctrica fuerte.",
    "Donde hay un valle queda aire, y la señal es más débil.",
    "Celda por celda, el celular arma un mapa de tu huella.",
    "Si coincide con el mapa que guardaste, el celular se desbloquea.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"celular", "desbloquea", "dedo", "huella", "crestas", "valles", "sensor", "cuadrícula", "celdas", "cresta",
            "señal", "fuerte", "valle", "aire", "débil", "mapa", "coincide"}

SKIN = (232, 180, 150)
SKIN_D = (196, 140, 112)
PHONE = (40, 52, 80)
SCREEN = (25, 34, 56)
CELL = (60, 78, 112)
DIM = (70, 110, 170)


def ridge(x, y):
    """Fingerprint-like ridge value at (x, y) relative to the print centre: >0 ridge, <0 valley."""
    r = math.hypot(x, y * 0.8)
    return math.sin(r / 9.0 + 0.35 * math.sin(math.atan2(y, x) * 2))


def lock(E, d, x, y, s, opened, col):
    E.rrect(d, x - 40 * s, y - 10 * s, x + 40 * s, y + 50 * s, 10 * s, fill=col)
    lift = 26 * s if opened else 0
    arc = [(x + 26 * s * math.cos(a), y - 10 * s - lift - 30 * s * math.sin(a)) for a in [k * math.pi / 12 for k in range(13)]]
    E.line(d, arc, col, 10 * s)


def fingerprint_cells(E, d, cx, cy, n, cell, reveal=1.0):
    half = n * cell / 2
    shown = int(n * n * reveal)
    k = 0
    for r in range(n):
        for c in range(n):
            x0, y0 = cx - half + c * cell, cy - half + r * cell
            px, py = (c - n / 2 + 0.5) * cell / 1.6, (r - n / 2 + 0.5) * cell / 1.6
            inside = (px / (n * cell / 3.4)) ** 2 + (py / (n * cell / 2.9)) ** 2 <= 1.0
            if k < shown and inside:
                col = E.AMB if ridge(px, py) > 0 else CELL
            else:
                col = (34, 46, 72)
            E.rrect(d, x0 + 1, y0 + 1, x0 + cell - 1, y0 + cell - 1, 2, fill=col)
            k += 1


def cross_section(E, d, u, mode):
    """Side view: skin with ridges above a row of sensor cells."""
    E.rrect(d, 60, 860, 1020, 960, 8, fill=(30, 40, 64))
    cells = []
    for k in range(16):
        x0 = 80 + 58 * k
        cells.append(x0 + 24)
    # skin: rounded ridges reach the sensor (y=860); over the valleys the skin lifts 70 px (air gap)
    pts = [(60, 520)]
    for k in range(0, 961, 8):
        x = 60 + k
        pts.append((x, 860 - 70 * (1 - math.sin(x / 58.0 * math.pi)) / 2))
    pts.append((1020, 520))
    E.poly(d, pts, fill=SKIN)
    for k, x in enumerate(cells):
        touching = math.sin(x / 58.0 * math.pi) > 0.3
        if mode == "strong":
            col = E.AMB if touching else CELL
        else:
            col = CELL if touching else DIM
        pulse = 0.5 + 0.5 * math.sin(u * 6 + k)
        E.rrect(d, x - 24, 880, x + 24, 940, 6, fill=col)
        if (mode == "strong" and touching) or (mode == "weak" and not touching):
            h = (70 if mode == "strong" else 30) * (0.6 + 0.4 * pulse)
            E.rrect(d, x - 8, 1000, x + 8, 1000 + h, 4, fill=col)
    return cells


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: finger pressing the sensor, scan rings, phone unlocking
        E.rrect(d, 300, 300, 780, 1180, 50, fill=PHONE)
        glow = 0.5 + 0.5 * math.sin(u * 5)
        E.rrect(d, 330, 340, 750, 1000, 30, fill=E.mix(SCREEN, (60, 90, 140), glow * min(1.0, u)))
        lock(E, d, 540, 640, 1.6, u > 0.9, E.AMB if u > 0.9 else E.WHITE)
        for k in range(3):
            ph = (u * 1.2 + k / 3) % 1.0
            E.circle(d, 540, 1080, 50 + 70 * ph, outline=E.mix(E.AMB, PHONE, ph), w=5)
        press = 12 * math.sin(u * 4)
        E.rrect(d, 480, 1040 + press, 600, 1300, 55, fill=SKIN)
        E.circle(d, 540, 1095 + press, 50, fill=SKIN_D)
    elif i == 1:  # ridges and valleys of the fingerprint
        k = E.ease(t)
        for r in range(1, 13):
            rr = 34 * r
            pts = [(540 + rr * math.cos(a) * 0.82, 720 + rr * math.sin(a)) for a in
                   [math.pi * (1.05 + 0.9 * j / 30) for j in range(31)]]
            pts += [(540 + rr * 0.82 * math.cos(a), 720 + rr * 1.15 * math.sin(a)) for a in
                    [math.pi * (1.95 + 1.1 * j / 30) for j in range(31)]]
            E.line(d, pts, E.mix(CELL, E.AMB, k), 14)
        E.arrow(d, 860, 420, 760, 520, E.WHITE, 6, 24)
        E.label(d, "CRESTAS", 880, 380, 44, E.AMB)
        E.arrow(d, 220, 1060, 330, 960, E.WHITE, 6, 24)
        E.label(d, "VALLES", 220, 1110, 44, E.WHITE)
    elif i == 2:  # grid of cells, finer than a ridge
        n, cell = 14, 54
        half = n * cell / 2
        for r in range(n):
            for c in range(n):
                x0, y0 = 540 - half + c * cell, 700 - half + r * cell
                on = (r * n + c) < int(n * n * E.ease(t)) + 1
                E.rrect(d, x0 + 2, y0 + 2, x0 + cell - 2, y0 + cell - 2, 4, fill=CELL if on else (34, 46, 72))
        x = 540 + 60 * math.sin(u * 2)
        E.rrect(d, x - 80, 520, x + 80, 880, 20, outline=E.AMB, fill=None, w=8)
        E.label(d, "UNA CRESTA", x, 470, 40, E.AMB)
        E.pill(d, "CELDAS DIMINUTAS", 540, 1150, 36)
    elif i == 3:  # where a ridge touches: strong signal
        cross_section(E, d, u, "strong")
        E.label(d, "PIEL", 540, 620, 48, E.WHITE)
        E.pill(d, "CRESTA: SEÑAL FUERTE", 540, 1150, 36)
    elif i == 4:  # valley: air, weaker signal
        cross_section(E, d, u, "weak")
        for k in range(8):
            x = 87 + 116 * k
            if x < 1000:
                E.label(d, "aire", x, 830, 24, E.WHITE)
        E.label(d, "PIEL", 540, 620, 48, E.WHITE)
        E.pill(d, "VALLE: SEÑAL DÉBIL", 540, 1150, 36)
    elif i == 5:  # cell by cell, a map of your print
        fingerprint_cells(E, d, 540, 710, 22, 38, E.ease(t))
        y = 710 - 11 * 38 + 22 * 38 * E.ease(t)
        E.line(d, [(110, y), (970, y)], E.WHITE, 4)
        E.pill(d, "MAPA DE TU HUELLA", 540, 1150, 36)
    elif i == 6:  # if it matches the stored map, it unlocks
        k = E.ease(t)
        fingerprint_cells(E, d, 290, 600, 14, 26, 1.0)
        fingerprint_cells(E, d, 790, 600, 14, 26, 1.0)
        E.label(d, "=", 540, 600, 90, E.AMB)
        E.label(d, "TU DEDO", 290, 830, 36, E.WHITE)
        E.label(d, "GUARDADA", 790, 830, 36, E.WHITE)
        lock(E, d, 540, 960, 1.3, k > 0.5, E.AMB if k > 0.5 else E.WHITE)
        E.pill(d, "COINCIDE", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.3), ("whoosh", s[1] + 0.4, 0.6), ("pop", s[2] + 0.5), ("click", s[3] + 0.4),
            ("pop", s[4] + 0.6), ("zip", s[5] + 0.4, 0.8), ("click", s[6] + 0.5)]
