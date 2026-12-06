"""Video 112 — ¿Cómo genera electricidad un aerogenerador?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: wind pushes on the blades, which are shaped so the air flow makes the rotor turn. The rotor turns a main shaft
inside the nacelle at the top of the tower. In many turbines a gearbox raises the slow rotor speed to the much higher
speed the generator needs (direct-drive designs skip it). In the generator, a rotating part with magnets (or
electromagnets) moves past coils of copper wire; the changing magnetic field induces an electric current in the coils
(electromagnetic induction). Cables carry the electricity down the tower toward the grid.
Sources: US DOE "How a Wind Turbine Works - Text Version"; PBS NOVA "How Do Wind Turbines Work?"; Penn State EARTH 104.
Not claimed: power figures, rotor speeds or gear ratios, efficiency, transformer details, that every turbine has gears.
"""
import math

ID = "112"
TITLE = "¿Cómo genera electricidad un aerogenerador?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona un aerogenerador?",
    "El viento empuja las aspas y hace girar el rotor.",
    "El rotor mueve un eje dentro de la caja de arriba.",
    "En muchos modelos, unos engranajes hacen girar el eje más rápido.",
    "Ese eje hace girar imanes junto a bobinas de cobre.",
    "Al pasar los imanes, se genera corriente eléctrica en las bobinas.",
    "Un cable baja por la torre y lleva la electricidad a la red.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"aerogenerador", "viento", "aspas", "girar", "rotor", "eje", "caja", "engranajes", "rápido", "imanes",
            "bobinas", "cobre", "corriente", "eléctrica", "cable", "torre", "electricidad", "red"}

TOWER = (220, 226, 235)
BLADE = (245, 247, 250)
NAC = (170, 182, 200)
GEAR = (150, 160, 178)
COPPER = (214, 120, 60)
MAG_N = (238, 84, 54)
MAG_S = (43, 108, 176)
WIND = (140, 200, 255)
ZAP = (255, 220, 60)


def turbine(E, d, x, y, s, ang, tower_h=520):
    """Hub at (x,y); tower below."""
    E.poly(d, [(x - 22 * s, y + 30 * s), (x + 22 * s, y + 30 * s), (x + 40 * s, y + tower_h * s), (x - 40 * s, y + tower_h * s)], fill=TOWER)
    E.rrect(d, x - 20 * s, y - 34 * s, x + 130 * s, y + 34 * s, 16 * s, NAC)
    for k in range(3):
        a = ang + k * 2 * math.pi / 3
        ca, sa = math.cos(a), math.sin(a)
        nx, ny = -sa, ca
        L = 300 * s
        E.poly(d, [(x + nx * 14 * s, y + ny * 14 * s), (x + ca * L, y + sa * L),
                   (x + ca * 60 * s - nx * 26 * s, y + sa * 60 * s - ny * 26 * s)], fill=BLADE)
    E.circle(d, x, y, 30 * s, fill=NAC)


def wind(E, d, u, y0, y1, n=5, x0=60, x1=380):
    for j in range(n):
        t = (u * 0.9 + j / n) % 1.0
        y = y0 + (y1 - y0) * j / max(1, n - 1)
        xa = x0 + (x1 - x0) * t
        E.wave(d, xa - 120, y, xa, y, 80, 10, WIND, 5, phase=u * 6)


def gear(E, d, x, y, r, teeth, ang, col=GEAR):
    pts = []
    for k in range(teeth * 2):
        a = ang + k * math.pi / teeth
        rr = r if k % 2 == 0 else r * 0.82
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    E.poly(d, pts, fill=col)
    E.circle(d, x, y, r * 0.25, fill=(60, 70, 90))
    E.line(d, [(x, y), (x + r * 0.7 * math.cos(ang), y + r * 0.7 * math.sin(ang))], E.AMB, 8)


def generator(E, d, cx, cy, ang, glow=0.0):
    for k in range(8):  # coils (stator)
        a = k * math.pi / 4
        x, y = cx + 260 * math.cos(a), cy + 260 * math.sin(a)
        c = COPPER if glow <= 0 else E.mix(COPPER, ZAP, glow * (0.5 + 0.5 * math.sin(ang * 4 + k)))
        E.circle(d, x, y, 56, fill=c)
        for r in (40, 26):
            E.circle(d, x, y, r, outline=(120, 60, 30), w=4)
    E.circle(d, cx, cy, 175, fill=(40, 50, 72))
    for k in range(4):  # rotor magnets
        a = ang + k * math.pi / 2
        x, y = cx + 115 * math.cos(a), cy + 115 * math.sin(a)
        E.circle(d, x, y, 52, fill=MAG_N if k % 2 == 0 else MAG_S)
        E.label(d, "N" if k % 2 == 0 else "S", x, y, 40, color=E.WHITE)
    E.circle(d, cx, cy, 34, fill=GEAR)


def scene(i, u, L, E, im, d):
    spin = u * 2.4
    if i == 0:  # in action from frame 0: turbine already spinning in the wind
        turbine(E, d, 560, 560, 1.15, spin, 540)
        wind(E, d, u, 420, 760, 4)
    elif i == 1:  # wind pushes blades, rotor turns
        turbine(E, d, 640, 600, 1.0, spin, 560)
        wind(E, d, u, 380, 820, 5, 40, 330)
        E.label(d, "VIENTO", 200, 320, 50, color=WIND)
        E.label(d, "ROTOR", 640, 1000, 46, color=E.AMB)
        E.arrow(d, 640, 960, 640, 650, E.AMB, 6, 22)
    elif i == 2:  # rotor turns a shaft inside the nacelle
        E.rrect(d, 300, 520, 1000, 860, 40, NAC, outline=E.WHITE, w=3)
        E.rrect(d, 320, 540, 980, 840, 30, (40, 50, 72))
        E.rrect(d, 120, 660, 900, 720, 20, GEAR)
        for k in range(6):
            xx = 160 + ((u * 300 + k * 130) % 740)
            E.line(d, [(xx, 662), (xx + 30, 718)], E.AMB, 6)
        E.circle(d, 140, 690, 90, fill=NAC)
        for k in range(3):
            a = spin + k * 2 * math.pi / 3
            E.line(d, [(140, 690), (140 + 300 * math.cos(a) * 0.25, 690 + 300 * math.sin(a))], BLADE, 30)
        E.circle(d, 140, 690, 60, fill=NAC)
        E.label(d, "EJE", 640, 610, 46, color=E.AMB)
        E.label(d, "CAJA DE ARRIBA", 650, 940, 46, color=E.WHITE)
    elif i == 3:  # gears make the shaft turn faster
        a1 = u * 1.0
        gear(E, d, 400, 720, 220, 24, a1)
        gear(E, d, 668, 720, 75, 8, -a1 * 24 / 8 + 0.2)
        E.label(d, "LENTO", 400, 1010, 46, color=E.WHITE)
        E.label(d, "RÁPIDO", 830, 880, 46, color=E.AMB)
        E.pill(d, "ENGRANAJES", 540, 380, 42)
    elif i == 4:  # shaft spins magnets next to copper coils
        generator(E, d, 540, 720, spin * 1.5)
        E.label(d, "IMANES", 540, 340, 46, color=MAG_N)
        E.label(d, "BOBINAS DE COBRE", 540, 1100, 44, color=COPPER)
    elif i == 5:  # moving magnets induce current in the coils
        generator(E, d, 540, 700, spin * 1.5, glow=1.0)
        for k in range(5):
            t = (u * 1.2 + k / 5) % 1.0
            E.circle(d, 860 + 160 * t, 700, 12, fill=ZAP)
        E.line(d, [(800, 700), (1040, 700)], COPPER, 8)
        E.label(d, "CORRIENTE", 540, 1080, 52, color=ZAP)
    elif i == 6:  # a cable down the tower carries it to the grid
        turbine(E, d, 330, 420, 0.75, spin, 1000)
        E.line(d, [(330, 460), (330, 1150), (720, 1150)], ZAP, 8)
        for k in range(6):
            t = (u * 0.6 + k / 6) % 1.0
            p = t * (690 + 390)
            if p < 690:
                E.circle(d, 330, 460 + p, 12, fill=ZAP)
            else:
                E.circle(d, 330 + (p - 690), 1150, 12, fill=ZAP)
        px = 820  # pylon
        E.line(d, [(px - 70, 1160), (px, 740), (px + 70, 1160)], TOWER, 10)
        E.line(d, [(px - 110, 820), (px + 110, 820)], TOWER, 10)
        E.line(d, [(px - 60, 960), (px + 60, 960)], TOWER, 8)
        E.label(d, "A LA RED", 820, 650, 50, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.2, 0.8), ("whoosh", s[1] + 0.4, 0.6), ("click", s[2] + 0.5), ("zip", s[3] + 0.6, 0.6),
            ("click", s[4] + 0.6), ("pop", s[5] + 0.8), ("zip", s[6] + 0.5, 0.6)]
