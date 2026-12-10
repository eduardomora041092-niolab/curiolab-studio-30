"""Video 125 — ¿Cómo se sostiene un avión en el aire?  (Temporada 2 · regla vigente: pregunta situada)
Science: the engines push the plane forward so the wings move fast through the air. The wing meets the air slightly
tilted (angle of attack) and, with its shape, turns the airflow downward; by Newton's third law the air pushes the
wing upward. Equivalently, the air pressure above the wing is lower than below it, and that difference pushes the wing
up. This upward force, lift, balances the weight of the plane in level flight.
Sources: Science Learning Hub "Wings and lift"; Smithsonian How Things Fly "Subsonic wings"; NASA Glenn "Angle of attack".
Not claimed: equal-transit-time explanation, that only one explanation is "the true one", speeds or angles in figures.
"""
import math

ID = "125"
TITLE = "¿Cómo se sostiene un avión en el aire?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué un avión tan pesado no se cae del cielo?",
    "Los motores lo empujan hacia adelante a gran velocidad.",
    "El aire choca con las alas, que van un poco inclinadas.",
    "Las alas desvían ese aire hacia abajo.",
    "Y el aire, a su vez, empuja las alas hacia arriba.",
    "Además, encima del ala la presión es menor que debajo.",
    "Esa fuerza, la sustentación, equilibra el peso del avión.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"avión", "pesado", "cielo", "motores", "empujan", "adelante", "velocidad", "aire", "alas", "inclinadas",
            "desvían", "abajo", "arriba", "presión", "menor", "debajo", "sustentación", "peso"}

PLANE = (225, 232, 242)
PLANE_D = (150, 160, 180)
CLOUD = (60, 78, 112)
WING = (200, 210, 225)
AIR = (120, 190, 255)

TILT = math.radians(8)


def plane(E, d, cx, cy, s=1.0, glow=False):
    """Side view of an airliner facing right."""
    E.rrect(d, cx - 260 * s, cy - 38 * s, cx + 230 * s, cy + 38 * s, 38 * s, fill=PLANE)
    E.poly(d, [(cx + 200 * s, cy - 38 * s), (cx + 290 * s, cy), (cx + 200 * s, cy + 38 * s)], fill=PLANE)
    E.poly(d, [(cx - 250 * s, cy - 30 * s), (cx - 300 * s, cy - 140 * s), (cx - 230 * s, cy - 140 * s), (cx - 170 * s, cy - 30 * s)], fill=PLANE_D)
    E.poly(d, [(cx - 40 * s, cy + 10 * s), (cx + 60 * s, cy + 10 * s), (cx - 60 * s, cy + 90 * s), (cx - 120 * s, cy + 90 * s)], fill=PLANE_D)
    E.rrect(d, cx - 30 * s, cy + 40 * s, cx + 60 * s, cy + 80 * s, 18 * s, fill=E.AMB if glow else (110, 120, 140))
    for k in range(7):
        E.circle(d, cx - 160 * s + 45 * k * s, cy - 8 * s, 8 * s, fill=(60, 80, 120))


def airfoil(E, d, cx, cy, hl=False):
    pts = []
    chord = 620
    for k in range(41):
        x = k / 40
        t = 0.12 * (1.4845 * math.sqrt(x) - 0.63 * x - 1.758 * x * x + 1.4215 * x ** 3 - 0.5075 * x ** 4)
        c = 0.06 * (0.8 * x - x * x) / 0.16 if x < 0.4 else 0.06 * (0.2 + 0.8 * x - x * x) / 0.36
        pts.append((x, c + t))
    for k in range(40, -1, -1):
        x = k / 40
        t = 0.12 * (1.4845 * math.sqrt(x) - 0.63 * x - 1.758 * x * x + 1.4215 * x ** 3 - 0.5075 * x ** 4)
        c = 0.06 * (0.8 * x - x * x) / 0.16 if x < 0.4 else 0.06 * (0.2 + 0.8 * x - x * x) / 0.36
        pts.append((x, c - t))
    poly = []
    for x, y in pts:
        px, py = (x - 0.5) * chord, y * chord          # py up-positive
        # nose-up tilt: leading edge (left) higher than trailing edge (right)
        rx = px * math.cos(TILT) + py * math.sin(TILT) * 0 + 0
        ry = py * math.cos(TILT) - px * math.sin(TILT)
        poly.append((cx - rx, cy - ry))   # mirrored: leading edge on the right (plane flies right)
    E.poly(d, poly, fill=E.AMB if hl else WING)


def streams(E, d, u, cx, cy, bend=1.0, n=6):
    """Air streamlines flowing right to left past the wing (the plane flies right); behind it they turn downward."""
    for j, off in enumerate((-270, -180, -105, 105, 180, 270)):
        y0 = cy + off
        pts = []
        for k in range(61):
            x = 2 * cx - 1000 + k * 15.3
            dy = 0.0
            if x > cx - 300:
                f = min(1.0, (x - (cx - 300)) / 600)
                near = math.exp(-((y0 - cy) / 260) ** 2)
                dy = bend * near * 150 * f * f
            if abs(y0 - cy) < 120 and cx - 320 < x < cx + 320:
                dy += (-1 if y0 < cy else 1) * 30 * math.sin(math.pi * (x - (cx - 320)) / 640)
            pts.append((2 * cx - x, y0 + dy))
        E.line(d, pts, AIR, 4)
        ph = (u * 0.9 + j * 0.13) % 1.0
        i = int(ph * 58)
        E.arrow(d, pts[i][0], pts[i][1], pts[i + 2][0], pts[i + 2][1], AIR, 4, 20)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    cx, cy = 560, 700
    if i == 0:  # in action from frame 0: plane flying, clouds rushing past
        for k in range(5):
            x = 1150 - ((u * 420 + k * 260) % 1300)
            y = 380 + 170 * k % 760
            E.rrect(d, x, y, x + 200, y + 50, 25, fill=CLOUD)
        plane(E, d, 520, 700 + 12 * math.sin(u * 2.5), 1.25)
    elif i == 1:  # engines push forward at high speed
        plane(E, d, 520, 700, 1.25, glow=True)
        for k in range(3):
            x = 360 - ((u * 500 + k * 90) % 260)
            E.line(d, [(x - 80, 770 + 15 * k), (x, 770 + 15 * k)], E.WHITE, 5)
        E.arrow(d, 640, 960, 940, 960, E.AMB, 10, 34)
        E.pill(d, "EMPUJE", 790, 1080, 38)
    elif i == 2:  # air meets the slightly tilted wings
        streams(E, d, u, cx, cy, bend=0.0)
        airfoil(E, d, cx, cy, hl=True)
        E.pill(d, "ALA INCLINADA", 540, 1120, 36)
    elif i == 3:  # wings turn the air downward
        streams(E, d, u, cx, cy, bend=E.ease(t))
        airfoil(E, d, cx, cy)
        E.arrow(d, 200, 790, 130, 920, E.AMB, 10, 32)
        E.pill(d, "AIRE HACIA ABAJO", 540, 1120, 36)
    elif i == 4:  # air pushes the wings up
        streams(E, d, u, cx, cy, bend=1.0)
        airfoil(E, d, cx, cy, hl=True)
        k = E.back_out(t)
        E.arrow(d, cx, cy - 40, cx, cy - 40 - 230 * k, E.AMB, 12, 40)
        E.pill(d, "EMPUJA HACIA ARRIBA", 540, 1120, 36)
    elif i == 5:  # lower pressure above, higher below
        streams(E, d, u, cx, cy, bend=1.0)
        airfoil(E, d, cx, cy)
        E.label(d, "MENOS PRESIÓN", cx, cy - 210, 44, E.COLD)
        E.label(d, "MÁS PRESIÓN", cx, cy + 210, 44, E.HOT)
        for k in range(4):
            x = cx - 180 + 120 * k
            E.arrow(d, x, cy + 170, x, cy + 70, E.HOT, 6, 22)
    elif i == 6:  # lift balances weight
        plane(E, d, 540, 700, 1.1)
        k = E.ease(t)
        E.arrow(d, 540, 640, 540, 640 - 280 * k, E.AMB, 12, 40)
        E.arrow(d, 540, 760, 540, 760 + 280 * k, E.HOT, 12, 40)
        E.label(d, "SUSTENTACIÓN", 540, 320, 46, E.AMB)
        E.label(d, "PESO", 540, 1100, 46, E.HOT)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.2, 0.8), ("zip", s[1] + 0.4, 0.8), ("whoosh", s[2] + 0.4, 0.6), ("whoosh", s[3] + 0.4, 0.6),
            ("pop", s[4] + 0.5), ("click", s[5] + 0.5), ("pop", s[6] + 0.6)]
