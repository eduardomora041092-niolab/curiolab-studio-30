"""Video 171 — ¿Cómo sube el agua hasta la punta de un árbol?  (Temporada 2 · regla vigente: pregunta situada · formato Profe Curi E)
Science (cohesion-tension): roots take water from the soil into the root xylem. The xylem is made of tubes of very small
bore that run up the trunk. In the leaves water evaporates and leaves through the stomata (transpiration); this creates
tension (negative pressure) that pulls on the water below. Water molecules cling to each other through hydrogen bonds
(cohesion) and to the vessel walls (adhesion), so the water forms a continuous column from the roots to the leaves.
The whole column is pulled up by purely physical forces, without a pump.
Source: LibreTexts Botany (Ha, Morrow & Algiers), "Cohesion-Tension Theory".
Not claimed: pressure values, maximum tree heights, root pressure, that the energy "comes from the Sun".
"""
import math

ID = "171"
TITLE = "¿Cómo sube el agua hasta la punta de un árbol?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
VISUAL_FORMAT = "profe-curi-e"
LINES = [
    "¿Cómo llega el agua del suelo a las hojas más altas?",
    "Primero, las raíces absorben el agua de la tierra.",
    "Por el tronco suben tubos diminutos llamados xilema.",
    "En las hojas, el agua se evapora por poros muy pequeños.",
    "Al irse, cada molécula jala a la que viene detrás.",
    "Las moléculas de agua se atraen y forman una columna continua.",
    "Así sube sin bomba: la evaporación tira de toda la columna.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"agua", "suelo", "hojas", "altas", "raíces", "absorben", "tierra", "tronco", "tubos", "xilema", "evapora",
            "poros", "molécula", "jala", "atraen", "columna", "continua", "bomba", "evaporación"}
# Profe Curi points at: a root taking water (1), the leaf pore releasing vapour (3), the bonded water column (5).
GESTURES = {1: (760, 760), 3: (760, 560), 5: (700, 560)}

BARK, BARK_D, BARK_H = (130, 85, 50), (80, 50, 28), (180, 130, 85)
LEAF, LEAF_D, LEAF_H = (70, 160, 80), (35, 100, 50), (140, 210, 130)
SOIL, SOIL_D, SOIL_T = (110, 75, 45), (70, 45, 25), (80, 150, 70)
WATER, WATER_D = (80, 170, 245), (40, 110, 200)
VAPOR = (200, 225, 245)
SUN = (255, 205, 60)


def ell(E, d, cx, cy, rx, ry, fill, outline=None, w=2):
    d.ellipse(E.P(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill, outline=outline, width=w * E.S if outline else 0)


def cyl(E, d, x0, x1, y0, y1, dark, hi, top=True):
    n = 14
    for k in range(n):
        a = -math.pi / 2 + math.pi * (k + 0.5) / n
        lit = 0.5 + 0.5 * math.cos(a + 0.6)
        xa, xb = x0 + (x1 - x0) * k / n, x0 + (x1 - x0) * (k + 1) / n + 1
        E.poly(d, [(xa, y0), (xb, y0), (xb, y1), (xa, y1)], fill=E.mix(dark, hi, lit))
    if top:
        ell(E, d, (x0 + x1) / 2, y0, (x1 - x0) / 2, (x1 - x0) * 0.16, E.mix(dark, hi, 0.8))


def ball(E, d, x, y, r, dark, hi):
    """Shaded sphere: concentric discs offset toward the light (upper left)."""
    for k in range(7):
        f = k / 6
        E.circle(d, x - r * 0.3 * f, y - r * 0.3 * f, r * (1 - 0.75 * f), fill=E.mix(dark, hi, f))


def tree(E, d, u, flow=True, vapor=True):
    ell(E, d, 700, 1120, 260, 40, SOIL_T)
    cyl(E, d, 665, 735, 640, 1120, BARK_D, BARK_H, top=False)
    for (x, y, r) in ((600, 560, 120), (800, 560, 120), (700, 470, 150), (620, 420, 100), (790, 410, 100)):
        ball(E, d, x, y, r, LEAF_D, LEAF_H)
    if flow:
        for j in range(6):
            f = (u * 0.5 + j / 6) % 1.0
            E.circle(d, 700, 1100 - 520 * f, 9, fill=WATER)
    if vapor:
        for j in range(6):
            f = (u * 0.6 + j / 6) % 1.0
            x = 560 + 50 * j + 20 * math.sin(u * 2 + j)
            E.circle(d, x, 330 - 80 * f, 7 + 6 * f, fill=E.mix(VAPOR, (16, 24, 40), f))


def soil_block(E, d):
    # 3D soil cutaway: front face, top (grass) face and side face
    E.poly(d, [(420, 520), (880, 520), (960, 460), (500, 460)], fill=SOIL_T)
    E.poly(d, [(880, 520), (960, 460), (960, 1100), (880, 1160)], fill=SOIL_D)
    E.poly(d, [(420, 520), (880, 520), (880, 1160), (420, 1160)], fill=SOIL)
    for j in range(18):
        E.circle(d, 440 + (j * 137) % 420, 560 + (j * 211) % 560, 6, fill=SOIL_D)


def roots(E, d):
    paths = [[(690, 470), (690, 600), (650, 720), (560, 840)], [(690, 470), (700, 620), (760, 760), (820, 900)],
             [(690, 470), (680, 650), (690, 820), (680, 1000)], [(690, 520), (600, 600), (500, 660)]]
    for p in paths:
        E.line(d, p, (225, 200, 160), 14)
        E.line(d, p, (245, 225, 190), 6)
    return paths


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    k = E.ease(t)
    if i == 0:  # in action from frame 0: water drops climb the trunk, vapour leaves the crown
        E.circle(d, 930, 330, 55, fill=SUN)
        tree(E, d, u)
        E.arrow(d, 880, 1000, 880, 760, WATER, 8, 26)
        E.label(d, "SUBE", 900, 1060, 38, WATER)
    elif i == 1:  # the roots absorb water from the soil
        soil_block(E, d)
        cyl(E, d, 660, 720, 320, 480, BARK_D, BARK_H)
        paths = roots(E, d)
        for j, p in enumerate(paths):
            tip = p[-1]
            for m in range(3):
                f = (u * 0.7 + m / 3 + j * 0.2) % 1.0
                x = tip[0] + (60 if j % 2 else -60) * (1 - f)
                y = tip[1] + 40 * (1 - f)
                E.circle(d, x, y, 9, fill=WATER)
            for m in range(2):  # water travelling up inside the root
                f = (u * 0.6 + m / 2 + j * 0.3) % 1.0
                a = p[int(f * (len(p) - 1))]
                b = p[min(len(p) - 1, int(f * (len(p) - 1)) + 1)]
                g = f * (len(p) - 1) - int(f * (len(p) - 1))
                E.circle(d, a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g, 7, fill=WATER)
        E.label(d, "RAÍCES", 880, 1100, 38, E.AMB)
    elif i == 2:  # tiny tubes called xylem run up the trunk
        cyl(E, d, 520, 880, 320, 1120, BARK_D, BARK_H)
        E.poly(d, [(600, 360), (800, 360), (800, 1080), (600, 1080)], fill=(225, 200, 150))  # cut window
        E.poly(d, [(800, 360), (830, 340), (830, 1060), (800, 1080)], fill=(170, 140, 95))
        for j in range(6):
            x = 615 + 33 * j
            cyl(E, d, x, x + 22, 370, 1070, (60, 90, 120), (150, 190, 220), top=True)
            for m in range(4):
                f = (u * 0.5 + m / 4 + j * 0.17) % 1.0
                E.circle(d, x + 11, 1060 - 680 * f, 7, fill=WATER)
        E.label(d, "XILEMA", 700, 300, 44, E.AMB)
    elif i == 3:  # in the leaves water evaporates through tiny pores
        E.poly(d, [(430, 820), (650, 380), (960, 420), (820, 900)], fill=LEAF)  # tilted leaf (perspective)
        E.poly(d, [(820, 900), (960, 420), (980, 440), (840, 915)], fill=LEAF_D)
        E.line(d, [(450, 810), (900, 450)], LEAF_H, 6)
        for j in range(4):
            E.line(d, [(540 + 90 * j, 740 - 70 * j), (500 + 90 * j, 560 - 70 * j)], LEAF_H, 3)
        ell(E, d, 760, 600, 70, 46, (20, 60, 30))  # magnified pore (stoma) between two guard cells
        ell(E, d, 730, 600, 34, 46, LEAF_H)
        ell(E, d, 790, 600, 34, 46, LEAF_H)
        ell(E, d, 760, 600, 10, 30, (15, 25, 20))
        for j in range(5):
            f = (u * 0.8 + j / 5) % 1.0
            E.circle(d, 760 + 30 * math.sin(j * 1.7 + u), 570 - 240 * f, 9 + 5 * f, fill=E.mix(VAPOR, (16, 24, 40), f))
        E.label(d, "PORO", 900, 690, 38, E.WHITE)
        E.label(d, "VAPOR", 880, 330, 38, VAPOR)
    elif i == 4:  # as each molecule leaves, it pulls the next one up
        cyl(E, d, 640, 760, 380, 1120, (40, 70, 100), (110, 150, 190))
        sp = 70
        shift = sp * (u % 1.2) / 1.2
        for j in range(11):
            y = 1080 - j * sp - shift
            if y > 400:
                ball(E, d, 700, y, 24, WATER_D, (190, 225, 255))
            else:  # top molecule escapes as vapour
                f = (400 - y) / sp
                E.circle(d, 700 + 120 * f, 400 - 120 * f, 18, fill=E.mix(VAPOR, (16, 24, 40), f))
        E.arrow(d, 860, 900, 860, 560, E.AMB, 8, 26)
        E.label(d, "JALA", 880, 960, 40, E.AMB)
    elif i == 5:  # water molecules attract each other, forming a continuous column
        cyl(E, d, 640, 760, 380, 1120, (40, 70, 100), (110, 150, 190))
        pulse = 0.5 + 0.5 * math.sin(u * 5)
        for j in range(10):
            y = 1060 - j * 70
            if j < 9:
                E.line(d, [(700, y), (700, y - 70)], E.mix(E.AMB, (255, 255, 255), pulse), 6)
            ball(E, d, 700, y, 24, WATER_D, (190, 225, 255))
        E.label(d, "SE ATRAEN", 880, 330, 38, E.AMB)
        E.label(d, "COLUMNA", 880, 1060, 38, WATER)
    elif i == 6:  # it rises without a pump: evaporation pulls the whole column
        E.circle(d, 930, 330, 55, fill=SUN)
        tree(E, d, u * 1.6)
        E.line(d, [(700, 1110), (700, 520)], WATER, 6)
        E.pill(d, "SIN BOMBA", 880, 900, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.6), ("whoosh", s[2] + 0.5, 0.6), ("pop", s[3] + 0.6),
            ("click", s[4] + 0.7), ("pop", s[5] + 0.8), ("whoosh", s[6] + 0.5, 0.6)]
