"""Video 130 — ¿Cómo hace vapor una plancha?  (Temporada 2 · regla vigente: pregunta situada)
Science: a steam iron has a water tank on top and an electric heating element that heats the metal soleplate (a
thermostat keeps its temperature). A small valve lets water drip from the tank into a steam chamber inside the hot
soleplate. When the drops touch the hot metal they boil and turn into steam, which escapes through the holes in the
soleplate onto the fabric.
Sources: iFixit "Steam Iron - How does it work"; US patents 4277900 and 6209239 (steam chamber in the soleplate).
Not claimed: temperatures, power or flow figures; a specific fiber-level mechanism for removing wrinkles.
"""
import math

ID = "130"
TITLE = "¿Cómo hace vapor una plancha?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿De dónde sale el vapor que echa la plancha al planchar?",
    "La plancha guarda un tanque con agua en su parte de arriba.",
    "Abajo, una resistencia eléctrica calienta mucho la base de metal.",
    "Una pequeña válvula deja caer gotas de agua del tanque.",
    "Las gotas caen en una cámara dentro de la base caliente.",
    "Al tocar el metal caliente, el agua hierve y se vuelve vapor.",
    "Ese vapor sale por los agujeritos de la base hacia la ropa.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"vapor", "plancha", "planchar", "tanque", "agua", "resistencia", "calienta", "base", "metal", "válvula",
            "gotas", "cámara", "caliente", "hierve", "agujeritos", "ropa"}

BODY = (70, 130, 200)
BODY_D = (45, 95, 160)
WATER = (90, 170, 255)
CLOTH = (120, 90, 170)
STEAM = (230, 236, 245)


def iron(E, d, x, y, s, water=0.6, hot=0.0, cut=False):
    """Side view of an iron pointing left; (x, y) = middle of the soleplate bottom."""
    # soleplate
    sole = [(x - 260 * s, y), (x + 200 * s, y), (x + 200 * s, y - 50 * s), (x - 170 * s, y - 50 * s)]
    E.poly(d, sole, fill=E.mix(E.SIL, E.HOT, hot))
    # body shell
    body = [(x - 170 * s, y - 50 * s), (x + 200 * s, y - 50 * s), (x + 200 * s, y - 190 * s), (x - 40 * s, y - 190 * s)]
    E.poly(d, body, fill=BODY)
    # handle
    E.rrect(d, x - 20 * s, y - 300 * s, x + 220 * s, y - 250 * s, 25 * s, fill=BODY_D)
    E.line(d, [(x + 200 * s, y - 190 * s), (x + 200 * s, y - 260 * s)], BODY_D, 26 * s)
    E.line(d, [(x - 10 * s, y - 190 * s), (x - 10 * s, y - 260 * s)], BODY_D, 22 * s)
    # tank window (water level)
    tx0, ty0, tx1, ty1 = x - 20 * s, y - 175 * s, x + 180 * s, y - 70 * s
    E.rrect(d, tx0, ty0, tx1, ty1, 14 * s, fill=E.CAV)
    lvl = ty1 - (ty1 - ty0) * water
    E.rrect(d, tx0 + 6 * s, lvl, tx1 - 6 * s, ty1 - 6 * s, 10 * s, fill=WATER)
    if cut:  # steam chamber line inside the soleplate
        E.rrect(d, x - 150 * s, y - 42 * s, x + 170 * s, y - 14 * s, 8 * s, fill=E.CAV)


def steam_puffs(E, d, xs, y, u, h=180):
    for k, x in enumerate(xs):
        for j in range(3):
            ph = (u * 1.4 + k * 0.23 + j * 0.33) % 1.0
            r = 14 + 26 * ph
            E.circle(d, x + 12 * math.sin(ph * 6 + k), y + 10 + ph * h, r, fill=E.mix(STEAM, E.BG1, ph * 0.35))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: the iron glides over a shirt puffing steam
        E.rrect(d, 60, 820, 1020, 1000, 30, fill=CLOTH)
        x = 520 + 160 * math.sin(u * 2.2)
        iron(E, d, x, 800, 1.0, 0.6, 0.4)
        steam_puffs(E, d, [x - 200, x - 100, x, x + 100], 800, u, 150)
        for k in range(3):
            E.circle(d, x - 300 + 50 * k, 620 - 40 * ((u * 1.2 + k * 0.3) % 1), 26, fill=E.mix(STEAM, E.BG1, 0.4))
    elif i == 1:  # it keeps a water tank on top
        iron(E, d, 560, 860, 1.5, 0.3 + 0.4 * E.ease(t), 0.0)
        for k in range(3):
            yy = 330 + ((u * 300 + k * 90) % 240)
            E.circle(d, 650, yy, 14, fill=WATER)
        E.arrow(d, 860, 520, 720, 640, E.AMB, 8, 28)
        E.label(d, "TANQUE", 880, 470, 44, E.AMB)
        E.pill(d, "AGUA ARRIBA", 540, 1150, 36)
    elif i == 2:  # an electric heater warms the metal base a lot
        k = E.ease(t)
        iron(E, d, 560, 820, 1.5, 0.6, k)
        hx0, hx1 = 560 - 330, 560 + 280
        E.line(d, [(hx0 + j * 30, 770 + (12 if j % 2 else -12)) for j in range(21)], E.AMB, 8)
        for j in range(5):
            E.wave(d, 260 + 120 * j, 900, 260 + 120 * j, 1080, 50, 10, E.mix(E.BG1, E.HOT, k), 5, u * 8, head=False)
        E.label(d, "RESISTENCIA", 820, 420, 44, E.AMB)
        E.arrow(d, 820, 460, 700, 760, E.AMB, 6, 24)
        E.pill(d, "BASE CALIENTE", 540, 1150, 36)
    elif i == 3:  # a small valve lets drops fall from the tank
        E.rrect(d, 300, 330, 780, 620, 30, fill=E.CAV, outline=BODY, w=8)
        E.rrect(d, 310, 440, 770, 610, 24, fill=WATER)
        E.label(d, "TANQUE", 540, 380, 40, E.WHITE)
        E.rrect(d, 500, 620, 580, 700, 10, fill=E.SIL_D)
        a = math.sin(u * 6) * 0.5
        E.line(d, [(540, 660), (540 + 60 * math.cos(a), 660 + 60 * math.sin(a))], E.AMB, 10)
        for k in range(3):
            yy = 720 + ((u * 320 + k * 120) % 360)
            E.poly(d, [(540, yy - 26), (556, yy), (540, yy + 14), (524, yy)], fill=WATER)
        E.label(d, "VÁLVULA", 760, 660, 40, E.AMB)
        E.pill(d, "GOTA A GOTA", 540, 1150, 36)
    elif i == 4:  # drops fall into a chamber inside the hot base
        E.rrect(d, 120, 820, 960, 1000, 20, fill=E.mix(E.SIL, E.HOT, 0.6))
        E.rrect(d, 200, 850, 880, 940, 16, fill=E.CAV)
        E.rrect(d, 500, 600, 580, 820, 10, fill=E.SIL_D)
        for k in range(3):
            yy = 560 + ((u * 300 + k * 110) % 330)
            E.poly(d, [(540, yy - 22), (553, yy), (540, yy + 12), (527, yy)], fill=WATER)
        E.label(d, "CÁMARA", 540, 895, 40, E.WHITE)
        E.label(d, "BASE CALIENTE", 540, 1060, 36, E.HOT)
        E.pill(d, "CÁMARA DE VAPOR", 540, 1150, 36)
    elif i == 5:  # touching the hot metal, the water boils and becomes steam
        E.rrect(d, 120, 860, 960, 1000, 20, fill=E.mix(E.SIL, E.HOT, 0.7))
        k = E.ease(t)
        for j in range(4):
            x = 260 + 180 * j
            E.circle(d, x, 840, 24 * (1 - k) + 4, fill=WATER)
            for m in range(3):
                ph = (u * 1.5 + m * 0.33 + j * 0.2) % 1.0
                E.circle(d, x + 16 * math.sin(ph * 7), 820 - 380 * ph * k, 20 + 30 * ph, fill=E.mix(STEAM, E.BG1, ph * 0.7))
        E.label(d, "AGUA", 260, 760, 36, WATER)
        E.label(d, "VAPOR", 720, 400, 52, E.WHITE)
        E.pill(d, "HIERVE", 540, 1150, 36)
    elif i == 6:  # steam comes out of the small holes toward the clothes
        E.rrect(d, 60, 960, 1020, 1060, 24, fill=CLOTH)
        E.rrect(d, 140, 700, 940, 780, 20, fill=E.mix(E.SIL, E.HOT, 0.5))
        E.rrect(d, 200, 712, 880, 740, 10, fill=E.CAV)
        holes = [220 + 80 * j for j in range(9)]
        for x in holes:
            E.circle(d, x, 780, 10, fill=E.BG1)
        steam_puffs(E, d, holes, 780, u, 170)
        E.label(d, "AGUJERITOS", 540, 640, 40, E.AMB)
        E.pill(d, "VAPOR A LA ROPA", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("zip", s[2] + 0.4, 0.8), ("click", s[3] + 0.5),
            ("pop", s[4] + 0.5), ("whoosh", s[5] + 0.4, 0.6), ("whoosh", s[6] + 0.4, 0.6)]
