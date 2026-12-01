"""Video 097 — ¿Cómo funciona una calculadora solar?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: the dark strip on a solar calculator is a photovoltaic cell made of silicon. Light absorbed by the silicon frees
electrons; the junction between two differently treated layers creates an internal electric field that pushes those
electrons always toward the same side, so a small electric current flows out through the contacts. The current is tiny,
but enough, because the calculator chip and its liquid-crystal display (LCD) use very little energy. The LCD does not
emit light: liquid crystals twist (or not) the light passing between polarizing filters, darkening the segments of each
digit, so even a desk lamp is enough. Many models also carry a backup battery.
Sources: Wikipedia "Solar-powered calculator"; SolarSquare "What is a solar calculator"; EPFL Graph Search.
Not claimed: power in microwatts, voltages, efficiency or the exact kind of silicon.
"""
import math

ID = "097"
TITLE = "¿Cómo funciona una calculadora solar?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué tu calculadora funciona años sin cargarla ni enchufarla?",
    "Esa franja es una celda solar, hecha de silicio.",
    "La luz que le llega suelta electrones dentro del silicio.",
    "Dos capas distintas los empujan siempre hacia el mismo lado.",
    "Así nace una corriente eléctrica, muy pequeña pero suficiente.",
    "La pantalla no da luz: sus cristales líquidos solo oscurecen los números.",
    "Gasta tan poco que alcanza hasta la luz de una lámpara.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"calculadora", "funciona", "años", "cargarla", "enchufarla", "franja", "celda", "solar", "silicio", "luz", "electrones",
            "capas", "empujan", "corriente", "eléctrica", "pantalla", "cristales", "líquidos", "números", "lámpara"}

BODY = (70, 80, 100)
BODY_D = (50, 58, 76)
KEY = (110, 122, 146)
CELL = (40, 30, 60)
CELL_L = (90, 70, 120)
LCD = (170, 190, 150)
DIGIT = (30, 40, 30)
SUN = (255, 214, 90)
ELEC = (90, 170, 255)


def calculator(E, d, cx, cy, on=True, covered=0.0, s=1.0, digits="1234"):
    """Generic calculator (no brand): solar strip at the top, LCD, key grid."""
    w, h = 420 * s, 640 * s
    x0, y0 = cx - w / 2, cy - h / 2
    E.rrect(d, x0, y0, x0 + w, y0 + h, 36 * s, BODY)
    # solar strip
    E.rrect(d, x0 + 40 * s, y0 + 40 * s, x0 + w - 40 * s, y0 + 110 * s, 8, CELL)
    for k in range(1, 5):
        xx = x0 + 40 * s + k * (w - 80 * s) / 5
        E.line(d, [(xx, y0 + 40 * s), (xx, y0 + 110 * s)], CELL_L, 3)
    # LCD
    E.rrect(d, x0 + 40 * s, y0 + 140 * s, x0 + w - 40 * s, y0 + 260 * s, 10, LCD)
    if on:
        E.label(d, digits, x0 + w - 70 * s, y0 + 200 * s, int(70 * s), color=DIGIT, anchor="rm")
    # keys
    for r in range(4):
        for c in range(4):
            kx = x0 + 50 * s + c * (w - 100 * s) / 4
            ky = y0 + 300 * s + r * 80 * s
            E.rrect(d, kx + 6, ky, kx + (w - 100 * s) / 4 - 6, ky + 60 * s, 12, KEY)
    if covered > 0:
        # a hand-like finger pad (generic shape) sliding over the strip
        fx = x0 - 60 * s + covered * (w * 0.5 + 60 * s)
        E.rrect(d, fx - 160 * s, y0 + 20 * s, fx + 170 * s, y0 + 130 * s, 50, (225, 170, 135))


def sun_rays(E, d, x, y, u, tx, ty, n=4):
    E.circle(d, x, y, 60, fill=SUN)
    for k in range(n):
        f = (u * 0.9 + k / n) % 1.0
        sx = x + (tx - x) * f
        sy = y + (ty - y) * f
        E.circle(d, sx + (k - n / 2) * 30, sy, 9, fill=SUN)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: calculator already counting, plug crossed out
        n = 1000 + int(u * 37) * 7
        calculator(E, d, 400, 760, digits=str(n % 10000))
        E.circle(d, 860, 360, 50, fill=SUN)
        for k in range(3):
            f = (u * 0.9 + k / 3) % 1.0
            E.circle(d, 860 - 400 * f, 400 + 60 * f, 9, fill=SUN)
        # generic plug, crossed out
        E.rrect(d, 760, 700, 900, 820, 20, (190, 195, 205))
        E.rrect(d, 785, 640, 805, 700, 4, (190, 195, 205))
        E.rrect(d, 855, 640, 875, 700, 4, (190, 195, 205))
        E.line(d, [(830, 820), (830, 900)], (190, 195, 205), 12)
        E.cross(d, 830, 760, 90, E.HOT, 12)
        E.label(d, "SIN ENCHUFE", 830, 1000, 40, color=E.HOT)
    elif i == 1:  # the strip is a silicon solar cell
        calculator(E, d, 540, 820, s=0.8)
        E.rrect(d, 200, 340, 880, 520, 20, CELL)
        for k in range(1, 6):
            E.line(d, [(200 + k * 680 / 6, 340), (200 + k * 680 / 6, 520)], CELL_L, 4)
        E.line(d, [(380, 538), (380, 620)], E.AMB, 6)
        E.label(d, "CELDA SOLAR", 540, 300, 46, color=E.AMB)
        E.label(d, "SILICIO", 540, 430, 44, color=E.WHITE)
    elif i == 2:  # light frees electrons inside the silicon
        E.rrect(d, 140, 640, 940, 1040, 20, CELL)
        sun_rays(E, d, 540, 380, u, 540, 640, 5)
        for k in range(6):
            f = (u * 1.1 + k / 6) % 1.0
            x = 220 + k * 120
            E.circle(d, x, 760 + 80 * math.sin(u * 5 + k), 16, fill=ELEC)
            E.circle(d, x, 760 + 80 * math.sin(u * 5 + k), 26 * f + 16, outline=ELEC, w=3)
        E.label(d, "ELECTRONES SUELTOS", 540, 1110, 42, color=ELEC)
    elif i == 3:  # two different layers push them always to the same side
        E.rrect(d, 140, 560, 940, 760, 10, (60, 50, 100))
        E.rrect(d, 140, 760, 940, 1000, 10, (100, 60, 80))
        E.label(d, "CAPA 1", 240, 620, 34, color=E.WHITE)
        E.label(d, "CAPA 2", 240, 940, 34, color=E.WHITE)
        for k in range(5):
            f = (u * 0.9 + k / 5) % 1.0
            x = 400 + k * 110
            E.circle(d, x, 960 - 380 * f, 15, fill=ELEC)
        E.arrow(d, 860, 960, 860, 600, E.AMB, 8, 28)
        E.label(d, "SIEMPRE HACIA ARRIBA", 540, 470, 42, color=E.AMB)
    elif i == 4:  # a small electric current is born
        E.rrect(d, 140, 820, 560, 960, 10, CELL)
        E.label(d, "CELDA", 350, 890, 36, color=E.WHITE)
        E.rrect(d, 700, 760, 960, 1020, 20, (40, 54, 84))
        E.label(d, "CHIP", 830, 890, 36, color=E.WHITE)
        path = [(560, 860), (630, 860), (630, 560), (830, 560), (830, 760)]
        E.line(d, path, E.AMB, 8)
        E.line(d, [(560, 930), (660, 930), (660, 1080), (830, 1080), (830, 1020)], E.AMB, 8)
        f = (u * 0.8) % 1.0
        for k in range(4):
            g = (f + k / 4) % 1.0
            if g < 0.5:
                x, y = 630, 860 - 600 * g
            else:
                x, y = 630 + 400 * (g - 0.5), 560
            E.circle(d, min(x, 830), y, 13, fill=ELEC)
        E.label(d, "CORRIENTE PEQUEÑA", 540, 440, 44, color=E.AMB)
    elif i == 5:  # LCD gives no light: liquid crystals darken segments
        E.rrect(d, 120, 480, 960, 860, 20, LCD)
        on = int(u * 2) % 2 == 0
        # seven-segment style "8" built from bars; some darken
        segs = [(300, 540, 460, 570), (440, 560, 470, 670), (440, 690, 470, 800), (300, 790, 460, 820),
                (290, 690, 320, 800), (290, 560, 320, 670), (300, 665, 460, 695)]
        for k, (a, b, c, e) in enumerate(segs):
            dark = on or k in (1, 2)
            E.rrect(d, a, b, c, e, 6, DIGIT if dark else (150, 170, 135))
            E.rrect(d, a + 340, b, c + 340, e, 6, DIGIT if (k != 6) else (150, 170, 135))
        E.label(d, "NO DA LUZ", 540, 400, 46, color=E.HOT)
        E.label(d, "CRISTALES LÍQUIDOS", 540, 960, 42, color=E.WHITE)
    elif i == 6:  # so little that a desk lamp is enough
        E.line(d, [(220, 1060), (220, 560), (420, 420)], (160, 170, 190), 16)
        E.poly(d, [(380, 360), (520, 360), (560, 470), (340, 470)], fill=(160, 170, 190))
        E.poly(d, [(340, 470), (560, 470), (760, 900), (160, 900)], fill=(90, 84, 70))
        calculator(E, d, 720, 880, s=0.6, digits="42")
        for k in range(4):
            f = (u * 0.9 + k / 4) % 1.0
            E.circle(d, 450 + 160 * f + k * 20, 480 + 220 * f, 9, fill=SUN)
        E.label(d, "LUZ DE LÁMPARA", 540, 1140, 44, color=SUN)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.7), ("click", s[1] + 0.6), ("pop", s[2] + 0.6), ("pop", s[3] + 0.5),
            ("zip", s[4] + 0.5, 0.5), ("click", s[5] + 0.6), ("pop", s[6] + 0.6)]
