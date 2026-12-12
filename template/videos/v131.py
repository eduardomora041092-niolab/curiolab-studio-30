"""Video 131 — ¿Cómo gira una rueda de la fortuna?  (Temporada 2 · regla vigente: pregunta situada)
Science: a Ferris wheel turns on a central axle held up by a support structure; electric motors (often driving tires or
gears against the rim) turn it slowly. The passenger cars (canastillas) are not fixed: each hangs from a pivot on the
rim and can swing freely. Gravity keeps the car's weight below its pivot, so it stays upright while the wheel turns.
Sources: Wikipedia "Ferris wheel" ("kept upright, usually by gravity"); Firgelli "Ferris Wheel Mechanism Explained".
Not claimed: speeds, motor power, sizes; motor-levelled capsules of some giant observation wheels.
"""
import math

ID = "131"
TITLE = "¿Cómo gira una rueda de la fortuna?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué en la rueda de la fortuna nunca quedas de cabeza?",
    "Unos motores eléctricos hacen girar la gran rueda, despacio.",
    "La rueda gira sobre un eje central, sostenido por patas fuertes.",
    "Las canastillas no van pegadas: cuelgan de un perno en el borde.",
    "Pueden girar libremente alrededor de ese perno.",
    "La gravedad jala su peso hacia abajo, siempre debajo del perno.",
    "Por eso la canastilla sigue derecha mientras la rueda da la vuelta.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"rueda", "fortuna", "cabeza", "motores", "eléctricos", "girar", "despacio", "eje", "central", "patas",
            "canastillas", "cuelgan", "perno", "borde", "libremente", "gravedad", "peso", "abajo", "derecha", "vuelta"}

RIM = (120, 160, 220)
CAR_COLS = [(238, 84, 54), (255, 176, 32), (90, 200, 140), (180, 120, 230), (90, 170, 255), (240, 120, 170)]


def gondola(E, d, px, py, s, col, swing=0.0):
    """Car hanging from pivot (px, py); swing = angle from vertical (0 = hanging straight down)."""
    cx, cy = px + 70 * s * math.sin(swing), py + 70 * s * math.cos(swing)
    E.line(d, [(px, py), (cx, cy)], E.SIL_D, 6 * s)
    ca, sa = math.cos(swing), math.sin(swing)
    pts = []
    for dx, dy in ((-45, 0), (45, 0), (40, 60), (-40, 60)):
        dx, dy = dx * s, dy * s
        pts.append((cx + dx * ca + dy * sa, cy - dx * sa + dy * ca))
    E.poly(d, pts, fill=col)
    E.circle(d, px, py, 9 * s, fill=E.AMB)


def wheel(E, d, x, y, R, ang, cars=True, n=6, hl=None):
    E.circle(d, x, y, R, outline=RIM, w=12)
    E.circle(d, x, y, R * 0.72, outline=E.mix(RIM, E.BG1, 0.4), w=6)
    for k in range(n * 2):
        a = ang + k * math.pi / n
        E.line(d, [(x, y), (x + R * math.cos(a), y + R * math.sin(a))], E.mix(RIM, E.BG1, 0.3), 5)
    if cars:
        for k in range(n):
            a = ang + k * 2 * math.pi / n
            px, py = x + R * math.cos(a), y + R * math.sin(a)
            gondola(E, d, px, py, 1.0 if hl != k else 1.3, CAR_COLS[k % len(CAR_COLS)])
    E.circle(d, x, y, 26, fill=E.SIL)


def legs(E, d, x, y, base_y):
    E.line(d, [(x, y), (x - 230, base_y)], E.SIL_D, 22)
    E.line(d, [(x, y), (x + 230, base_y)], E.SIL_D, 22)
    E.line(d, [(x - 160, base_y - 110), (x + 160, base_y - 110)], E.SIL_D, 10)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: the wheel turns and every car stays upright
        legs(E, d, 540, 680, 1120)
        wheel(E, d, 540, 680, 330, u * 0.6)
        E.arrow(d, 900, 470, 930, 560, E.AMB, 8, 28)
    elif i == 1:  # electric motors turn the big wheel slowly
        legs(E, d, 540, 640, 1120)
        wheel(E, d, 540, 640, 300, u * 0.5, cars=False)
        for mx in (440, 640):
            E.rrect(d, mx - 50, 950, mx + 50, 1030, 14, fill=E.BRA)
            E.circle(d, mx, 950, 40, fill=E.SIL_D)
            a = u * 6
            E.line(d, [(mx, 950), (mx + 34 * math.cos(a), 950 + 34 * math.sin(a))], E.WHITE, 6)
        E.label(d, "MOTORES", 540, 1080, 38, E.AMB)
        E.arrow(d, 260, 520, 300, 420, E.AMB, 8, 28)
        E.pill(d, "GIRA DESPACIO", 540, 1150, 36)
    elif i == 2:  # it turns on a central axle held by strong legs
        legs(E, d, 540, 640, 1120)
        wheel(E, d, 540, 640, 300, u * 0.5, cars=False)
        k = E.ease(t)
        E.circle(d, 540, 640, 26 + 20 * k, outline=E.AMB, w=8)
        E.label(d, "EJE", 700, 600, 44, E.AMB)
        E.label(d, "PATAS", 540, 1060, 40, E.WHITE)
        E.pill(d, "EJE CENTRAL", 540, 1150, 36)
    elif i == 3:  # cars are not glued: they hang from a pin on the rim
        a = -math.pi / 2 + 0.6
        E.circle(d, 540, 1100, 760, outline=RIM, w=14)
        px, py = 540, 360
        E.line(d, [(px - 260, py + 40), (px + 260, py + 40)], RIM, 14)
        gondola(E, d, px, py + 40, 3.0, CAR_COLS[0], 0.0)
        E.circle(d, px, py + 40, 26, fill=E.AMB)
        E.arrow(d, 820, 330, px + 40, py + 40, E.AMB, 6, 24)
        E.label(d, "PERNO", 860, 290, 44, E.AMB)
        E.pill(d, "CUELGA DEL BORDE", 540, 1150, 36)
    elif i == 4:  # they can turn freely around that pin
        px, py = 540, 400
        E.line(d, [(px - 260, py), (px + 260, py)], RIM, 14)
        sw = 0.45 * math.sin(u * 3.2)
        gondola(E, d, px, py, 3.0, CAR_COLS[0], sw)
        E.circle(d, px, py, 26, fill=E.AMB)
        pts = [(px + 120 * math.cos(-math.pi / 2 - 0.9 + j * 0.13), py - 120 * math.sin(-math.pi / 2 - 0.9 + j * 0.13))
               for j in range(15)]
        E.line(d, pts, E.AMB, 6)
        E.pill(d, "GIRA LIBRE", 540, 1150, 36)
    elif i == 5:  # gravity pulls its weight down, always below the pin
        px, py = 540, 400
        E.line(d, [(px - 260, py), (px + 260, py)], RIM, 14)
        sw = 0.45 * (1 - E.ease(t)) * math.cos(u * 4)
        gondola(E, d, px, py, 3.0, CAR_COLS[0], sw)
        E.circle(d, px, py, 26, fill=E.AMB)
        cx = px + 300 * math.sin(sw)
        E.arrow(d, cx, 820, cx, 1040, E.HOT, 10, 34)
        E.label(d, "PESO", cx + 150, 940, 44, E.HOT)
        E.label(d, "GRAVEDAD", 540, 300, 44, E.WHITE)
        E.pill(d, "SIEMPRE ABAJO", 540, 1150, 36)
    elif i == 6:  # so the car stays upright while the wheel goes around
        legs(E, d, 540, 640, 1120)
        wheel(E, d, 540, 640, 330, u * 0.9, hl=0)
        a = u * 0.9
        px, py = 540 + 330 * math.cos(a), 640 + 330 * math.sin(a)
        E.circle(d, px, py + 105, 90, outline=E.AMB, w=6)
        E.pill(d, "SIEMPRE DERECHA", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("zip", s[1] + 0.4, 0.8), ("click", s[2] + 0.5), ("pop", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("pop", s[5] + 0.6), ("whoosh", s[6] + 0.4, 0.6)]
