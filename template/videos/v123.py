"""Video 123 — ¿Por qué sopla el viento?  (Temporada 2 · regla vigente: pregunta situada)
Science: the Sun heats the ground unevenly. Over warmer areas the air warms and rises, leaving lower pressure near the
ground; over colder areas the air is denser and the pressure is higher. Air moves from higher to lower pressure, and
that moving air is the wind.
Sources: NOAA SciJinks "What causes wind?"; Sciencing "What causes the differences in pressure that result in wind?".
Not claimed: Coriolis effect, wind speeds, pressure values, specific sea breezes, fronts.
"""
import math

ID = "123"
TITLE = "¿Por qué sopla el viento?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el viento mueve las hojas si nadie lo empuja?",
    "El Sol no calienta todo el suelo por igual: unas zonas se calientan más.",
    "Sobre las zonas más calientes, el aire se calienta y sube.",
    "Al subir, deja abajo una zona con menos presión.",
    "En las zonas más frías, el aire es más denso y hay más presión.",
    "El aire se mueve de donde hay más presión a donde hay menos.",
    "Ese aire en movimiento es el viento que mueve las hojas.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"viento", "hojas", "empuja", "sol", "calienta", "suelo", "igual", "calientes", "aire", "sube",
            "presión", "frías", "denso", "mueve", "movimiento"}

SUN = (255, 205, 60)
HOTG = (200, 120, 70)
COLDG = (80, 130, 170)
TRUNK = (110, 75, 50)
LEAF = (90, 180, 100)
HOTC = (255, 110, 80)


def ground(E, d):
    E.rrect(d, 60, 980, 540, 1180, 10, fill=HOTG)
    E.rrect(d, 540, 980, 1020, 1180, 10, fill=COLDG)


def sun(E, d, u, x=200, y=380):
    E.circle(d, x, y, 70, fill=SUN)
    for k in range(10):
        a = k * math.pi / 5 + u * 0.5
        E.line(d, [(x + 90 * math.cos(a), y + 90 * math.sin(a)), (x + 120 * math.cos(a), y + 120 * math.sin(a))], SUN, 8)


def gusts(E, d, u, y0=620, x0=880, x1=200, n=4, col=None):
    """Wind streaks moving from x0 toward x1 (cold to warm side)."""
    col = col or (200, 220, 240)
    span = x0 - x1
    for k in range(n):
        s = ((u * 0.9 + k / n) % 1.0)
        x = x0 - span * s
        y = y0 + 70 * k
        E.line(d, [(x + 120, y), (x, y)], col, 8)


def tree(E, d, u, x=540, y=980, wind=1.0):
    E.rrect(d, x - 20, y - 260, x + 20, y, 10, fill=TRUNK)
    sway = 30 * wind * math.sin(u * 5)
    E.circle(d, x - 30 + sway, y - 300, 110, fill=LEAF)
    for k in range(4):
        s = ((u * 0.8 + k * 0.27) % 1.0)
        lx = x + 60 - 400 * s
        ly = y - 330 + 80 * k + 40 * math.sin(s * 9)
        E.circle(d, lx, ly, 16, fill=LEAF)


def particles(E, d, cx, dens, u, rise=0.0, col=(220, 230, 245)):
    for r in range(dens):
        for c in range(6):
            x = cx - 180 + 72 * c + 10 * math.sin(r + c)
            y = 940 - 70 * r - rise * ((u * 120 + 37 * c) % 300)
            if 300 < y < 970:
                E.circle(d, x, y, 12, fill=col)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: tree swaying, leaves flying
        E.rrect(d, 60, 980, 1020, 1180, 10, fill=(90, 120, 80))
        gusts(E, d, u * 1.5, y0=480, x0=980, x1=80, n=4)
        tree(E, d, u)
    elif i == 1:  # the Sun does not heat the ground evenly
        ground(E, d)
        sun(E, d, u)
        for k in range(4):
            E.arrow(d, 240 + 60 * k, 480, 180 + 70 * k, 960, SUN, 6, 22)
        E.arrow(d, 300, 450, 720, 960, (255, 225, 120), 3, 16)
        E.label(d, "CALIENTE", 300, 1060, 44, E.WHITE)
        E.label(d, "FRÍO", 780, 1060, 44, E.WHITE)
    elif i == 2:  # over warm areas air heats and rises
        ground(E, d)
        particles(E, d, 300, 4, u, rise=1.0, col=(255, 170, 140))
        for k in range(3):
            y = 880 - ((u * 160 + k * 120) % 360)
            E.arrow(d, 300, y, 300, y - 80, HOTC, 8, 26)
        E.pill(d, "EL AIRE CALIENTE SUBE", 540, 1150, 32)
    elif i == 3:  # rising leaves lower pressure below
        ground(E, d)
        particles(E, d, 300, 2, u, rise=0.6, col=(255, 170, 140))
        E.circle(d, 300, 860, 90, outline=HOTC, w=8)
        E.label(d, "B", 300, 860, 80, HOTC)
        E.pill(d, "MENOS PRESIÓN", 300, 1150, 32, bg=HOTC, fg=E.WHITE)
    elif i == 4:  # over cold areas denser air, more pressure
        ground(E, d)
        particles(E, d, 300, 2, u, rise=0.6, col=(255, 170, 140))
        particles(E, d, 780, 6, u, rise=0.0, col=(170, 210, 255))
        E.circle(d, 780, 450, 90, outline=E.COLD, w=8)
        E.label(d, "A", 780, 450, 80, E.COLD)
        E.pill(d, "MÁS PRESIÓN", 780, 1150, 32, bg=E.COLD, fg=E.WHITE)
    elif i == 5:  # air moves from high to low pressure
        ground(E, d)
        E.label(d, "A", 820, 880, 80, E.COLD)
        E.label(d, "B", 260, 880, 80, HOTC)
        gusts(E, d, u, y0=600, x0=860, x1=220, n=3)
        E.arrow(d, 740, 880, 340, 880, E.AMB, 12, 40)
        E.pill(d, "DE MÁS A MENOS PRESIÓN", 540, 1150, 30)
    elif i == 6:  # that moving air is the wind
        E.rrect(d, 60, 980, 1020, 1180, 10, fill=(90, 120, 80))
        gusts(E, d, u * 1.5, y0=480, x0=980, x1=80, n=4)
        tree(E, d, u)
        E.pill(d, "ESO ES EL VIENTO", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.2, 0.8), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.4, 0.6), ("pop", s[3] + 0.5),
            ("pop", s[4] + 0.5), ("whoosh", s[5] + 0.4, 0.8), ("whoosh", s[6] + 0.4, 0.8)]
