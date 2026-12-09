"""Video 122 — ¿Cómo pesa una báscula digital?  (Temporada 2 · regla vigente: pregunta situada)
Science: a digital scale uses a load cell, a metal piece with strain gauges (a thin conductive zigzag grid) glued to
it. The weight bends the metal very slightly; the gauge is stretched or compressed and its electrical resistance
changes. That change is measured as an electrical signal, which a converter and a chip turn into the number on the
display. More load gives more deformation and a bigger signal.
Sources: Wikipedia "Load cell"; Hunker "How Does a Digital Scale Work?".
Not claimed: number of load cells, voltages, mV/V, accuracy, Wheatstone bridge, body-fat (bioimpedance) scales.
"""
import math

ID = "122"
TITLE = "¿Cómo pesa una báscula digital?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo sabe la báscula tu peso apenas te subes?",
    "Debajo hay una pieza de metal: la celda de carga.",
    "Tu peso la dobla un poquito, tan poco que no se nota a simple vista.",
    "Pegada al metal hay una rejilla conductora en zigzag.",
    "Al estirarse, cambia su resistencia eléctrica.",
    "Un pequeño chip mide ese cambio y lo convierte en el número de la pantalla.",
    "Más peso, más se dobla el metal, y más alto el número.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"báscula", "peso", "subes", "metal", "celda", "carga", "dobla", "poquito", "rejilla", "conductora",
            "zigzag", "estirarse", "resistencia", "eléctrica", "chip", "número", "más"}

PLAT = (70, 84, 118)
METAL = (170, 180, 200)
GAUGE = (255, 120, 80)
LCD = (20, 40, 30)
LCDT = (120, 255, 160)


def display(E, d, x, y, text, w=300):
    E.rrect(d, x - w / 2, y - 70, x + w / 2, y + 70, 20, fill=LCD, outline=(60, 90, 70), w=4)
    E.label(d, text, x, y, 80, LCDT)


def feet(E, d, x, y, s=1.0):
    for dx in (-60, 60):
        E.rrect(d, x + dx * s - 40 * s, y - 120 * s, x + dx * s + 40 * s, y, 30 * s, fill=(60, 70, 95))


def scale(E, d, kg_text, press=0.0):
    yb = 820 + 10 * press
    E.rrect(d, 200, yb, 880, yb + 70, 30, fill=PLAT)
    E.rrect(d, 230, yb + 70, 850, yb + 110, 20, fill=(40, 48, 70))
    display(E, d, 540, 520, kg_text)


def beam(E, d, bend, hl=False, gauge=False, stretch=0.0):
    """Load cell seen from the side: clamped on the left, loaded on the right."""
    x0, x1, y = 200, 880, 720
    pts_top, pts_bot = [], []
    for k in range(41):
        t = k / 40
        x = x0 + (x1 - x0) * t
        dy = bend * t * t * (3 - t) / 2
        pts_top.append((x, y - 50 + dy))
        pts_bot.append((x, y + 50 + dy))
    E.poly(d, pts_top + pts_bot[::-1], fill=E.AMB if hl else METAL)
    E.rrect(d, 140, 600, 210, 860, 10, fill=(60, 70, 95))  # support
    if gauge:
        gx0, gx1 = 330, 560
        n = 9
        zz = []
        sx = 1.0 + stretch
        cx = (gx0 + gx1) / 2
        for k in range(n + 1):
            x = cx + ((gx0 + (gx1 - gx0) * k / n) - cx) * sx
            t = (x - x0) / (x1 - x0)
            dy = bend * t * t * (3 - t) / 2
            zz.append((x, y - 50 + dy - (6 if k % 2 else 40)))
        E.line(d, zz, GAUGE, 8)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: feet step on, numbers climbing
        k = E.ease(min(1.0, u / 0.8))
        feet(E, d, 540, 820 - 200 * (1 - k))
        val = int(68 * min(1.0, u / 1.6))
        scale(E, d, f"{val}.0", press=k)
    elif i == 1:  # under the cover: a metal piece, the load cell
        E.rrect(d, 200, 420, 880, 500, 30, fill=None, outline=PLAT, w=6)
        beam(E, d, 0, hl=True)
        E.pill(d, "CELDA DE CARGA", 540, 1150, 36)
    elif i == 2:  # your weight bends it a little
        b = 60 * E.ease(min(1.0, u / max(0.6, L * 0.6)))
        beam(E, d, b)
        E.arrow(d, 840, 440, 840, 600 + b * 0.8, E.AMB, 10, 34)
        E.label(d, "PESO", 840, 400, 48, E.AMB)
        E.pill(d, "SE DOBLA UN POQUITO", 540, 1150, 34)
    elif i == 3:  # zigzag conductive grid glued to the metal
        beam(E, d, 20, gauge=True)
        E.circle(d, 445, 650, 150, outline=E.AMB, w=6)
        E.pill(d, "REJILLA EN ZIGZAG", 540, 1150, 36)
    elif i == 4:  # stretching changes its electrical resistance
        s = 0.18 * (0.5 + 0.5 * math.sin(u * 4))
        beam(E, d, 20 + 100 * s, gauge=True, stretch=s)
        E.arrow(d, 300, 520, 220, 520, E.AMB, 8, 26)
        E.arrow(d, 590, 520, 670, 520, E.AMB, 8, 26)
        E.label(d, "R", 445, 470, 64, E.WHITE)
        E.arrow(d, 490, 500, 490, 430, E.HOT, 8, 26)
        E.pill(d, "CAMBIA LA RESISTENCIA", 540, 1150, 32)
    elif i == 5:  # a chip measures it and turns it into a number
        beam(E, d, 30, gauge=True)
        E.rrect(d, 430, 860, 650, 1000, 16, fill=(30, 36, 52), outline=E.AMB, w=4)
        E.label(d, "CHIP", 540, 930, 44, E.AMB)
        p = min(1.0, u / max(0.6, L * 0.7))
        E.line(d, [(445, 640), (445, 800), (540, 800), (540, 860)], GAUGE, 6)
        E.circle(d, 445 + 95 * max(0.0, p - 0.7) / 0.3, 640 + 160 * min(1.0, p / 0.7), 12, fill=E.WHITE)
        display(E, d, 540, 380, "68.0")
        E.arrow(d, 540, 860, 540, 470, E.AMB, 6, 22)
    elif i == 6:  # more weight, more bending, higher number
        k = E.ease(min(1.0, u / max(0.6, L * 0.7)))
        beam(E, d, 30 + 70 * k)
        E.arrow(d, 840, 440, 840, 600 + (30 + 70 * k) * 0.8, E.AMB, 10 + 6 * k, 34)
        display(E, d, 540, 380, f"{68 + int(12 * k)}.0")
        E.pill(d, "MÁS PESO, MÁS NÚMERO", 540, 1150, 34)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.3), ("whoosh", s[1] + 0.4, 0.6), ("click", s[2] + 0.5), ("pop", s[3] + 0.5),
            ("zip", s[4] + 0.4, 0.8), ("click", s[5] + 0.6), ("pop", s[6] + 0.6)]
