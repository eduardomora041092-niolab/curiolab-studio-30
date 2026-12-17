"""Video 145 — ¿Cómo entrega el producto una máquina expendedora?  (Temporada 2 · regla vigente: pregunta situada)
Science: in a classic snack vending machine each product sits in the space between two neighbouring turns of a
horizontal metal spiral (helix). When a product is chosen, an electric motor turns the spiral of that position. As it
turns, the spiral pushes every product forward like a screw; the front one is pushed out of the open end, loses its
support and falls down toward the delivery bin. In the classic design a cam closes a switch so that the motor keeps
turning until it completes one revolution: one product per sale.
Sources: US patent 4600119 (helical coil dispensing machine); US patent 6145699 (helix of a product-vending machine).
Not claimed: optical drop sensors, how payment is validated, that every machine turns exactly one revolution.
"""
import math

ID = "145"
TITLE = "¿Cómo entrega el producto una máquina expendedora?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué tu golosina cae justo al marcar el código?",
    "Cada producto va entre las vueltas de una espiral de metal.",
    "Al pagar y marcar el código, la máquina elige esa espiral.",
    "Un motor eléctrico la hace girar.",
    "Al girar, la espiral empuja los productos hacia adelante, como un tornillo.",
    "El de adelante se queda sin apoyo y cae a la bandeja de abajo.",
    "Al completar una vuelta, un interruptor apaga el motor: sale solo uno.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"golosina", "cae", "código", "producto", "vueltas", "espiral", "metal", "pagar", "elige", "motor",
            "eléctrico", "girar", "empuja", "adelante", "tornillo", "apoyo", "bandeja", "vuelta", "interruptor",
            "apaga", "uno"}

STEEL = (200, 208, 220)
STEEL_D = (120, 130, 145)
GLASS = (40, 60, 90)
CASE = (70, 78, 96)
SNACKS = [(238, 84, 54), (90, 170, 255), (110, 200, 120), (250, 200, 60), (190, 140, 255)]


def spiral(E, d, x0, x1, y, r, phase, turns=5, col=STEEL):
    """Side view of a horizontal coil from x0 (back) to x1 (front); phase in turns."""
    n = 160
    pts = []
    for k in range(n + 1):
        f = k / n
        a = 2 * math.pi * (f * turns + phase)
        pts.append((x0 + (x1 - x0) * f, y + r * math.cos(a)))
    E.line(d, pts, col, 7)


def snack(E, d, x, y, w, h, col):
    E.rrect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10, col)
    E.rrect(d, x - w / 2 + 8, y - h / 2 + 10, x + w / 2 - 8, y - h / 2 + 26, 6, E.mix(col, (255, 255, 255), 0.35))


def row(E, d, y, adv, x0=160, x1=900, turns=5, drop=None, ids=(0, 1, 2, 3, 4)):
    """A shelf row: spiral + snacks between turns; adv in turns (0..1) moves them forward."""
    pitch = (x1 - x0) / turns
    E.rrect(d, x0 - 20, y + 70, x1 + 20, y + 86, 6, STEEL_D)
    for j, c in enumerate(ids):
        x = x0 + pitch * (j + 0.5 + adv)
        if x > x1 + 10:
            continue
        snack(E, d, x, y, pitch * 0.62, 120, SNACKS[c % len(SNACKS)])
    spiral(E, d, x0, x1, y, 70, adv)
    if drop is not None:
        x, yy, c = drop
        snack(E, d, x, yy, pitch * 0.62, 120, SNACKS[c % len(SNACKS)])


def keypad(E, d, x, y, lit=None):
    E.rrect(d, x - 90, y - 120, x + 90, y + 120, 16, CASE)
    for r in range(3):
        for c in range(3):
            k = r * 3 + c
            col = E.AMB if lit == k else (150, 160, 180)
            E.rrect(d, x - 70 + 50 * c, y - 100 + 60 * r, x - 30 + 50 * c, y - 55 + 60 * r, 8, col)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: coil turning, front snack falling
        adv = min(1.0, u * 0.9)
        f = max(0.0, adv - 0.55) / 0.45
        E.rrect(d, 120, 380, 960, 1100, 24, GLASS)
        row(E, d, 520, adv * 0.999, ids=(1, 2, 3, 4, 0))
        x = 900 + 40 * f
        drop = (x, 520 + 520 * f * f, 0) if f > 0 else None
        row(E, d, 820, 0.0, ids=(2, 3, 4, 1, 0), drop=drop)
        E.rrect(d, 200, 1040, 880, 1090, 12, (25, 32, 50))
        E.pill(d, "¡CAE!", 540, 300, 46)
    elif i == 1:  # each product between turns of a metal spiral
        row(E, d, 700, 0.0)
        E.label(d, "ESPIRAL DE METAL", 540, 470, 50, STEEL)
        E.arrow(d, 540, 520, 530, 600, E.AMB, 6, 22)
        E.pill(d, "UN PRODUCTO POR VUELTA", 540, 1000, 38)
    elif i == 2:  # pay + code, machine picks that spiral
        k = E.ease(t)
        keypad(E, d, 860, 720, lit=4 if k > 0.3 else None)
        for j in range(3):
            yy = 470 + 230 * j
            col = E.AMB if (j == 1 and k > 0.5) else STEEL_D
            spiral(E, d, 140, 640, yy, 55, 0.0, 4, col)
        E.label(d, "B2", 860, 560, 54, E.AMB)
        E.pill(d, "ELIGE ESA ESPIRAL", 540, 1110, 40)
    elif i == 3:  # an electric motor turns it
        E.rrect(d, 120, 600, 300, 840, 20, CASE)
        E.label(d, "M", 210, 720, 80, E.AMB)
        ang = u * 6
        E.arrow(d, 210 + 110 * math.cos(ang), 720 + 110 * math.sin(ang), 210 + 110 * math.cos(ang + 0.8),
                720 + 110 * math.sin(ang + 0.8), E.AMB, 8, 24)
        spiral(E, d, 300, 960, 720, 70, u * 0.9)
        E.label(d, "MOTOR ELÉCTRICO", 540, 470, 50, E.AMB)
    elif i == 4:  # turning pushes products forward like a screw
        adv = 0.7 * E.ease(t)
        row(E, d, 720, adv)
        E.arrow(d, 360, 1000, 760, 1000, E.AMB, 10, 34)
        E.label(d, "COMO UN TORNILLO", 540, 470, 50, E.AMB)
    elif i == 5:  # front one loses support and falls into the bin
        f = E.ease(t)
        row(E, d, 560, 0.999, ids=(1, 2, 3, 4, 0))
        E.rrect(d, 260, 1060, 940, 1150, 16, (25, 32, 50))
        E.label(d, "BANDEJA", 600, 1105, 40, E.MUTED)
        snack(E, d, 910 - 200 * f, 560 + 470 * f * f, 92, 120, SNACKS[0])
        E.label(d, "SIN APOYO", 860, 380, 44, E.HOT)
    elif i == 6:  # one turn, switch stops motor: only one comes out
        k = E.ease(t)
        E.circle(d, 330, 720, 150, outline=STEEL, w=8)
        E.line(d, [(330, 720), (330 + 150 * math.cos(-math.pi / 2 + 2 * math.pi * k),
                                720 + 150 * math.sin(-math.pi / 2 + 2 * math.pi * k))], E.AMB, 10)
        E.label(d, "1 VUELTA", 330, 500, 50, E.AMB)
        on = k < 0.97
        E.rrect(d, 620, 640, 900, 800, 18, CASE)
        E.label(d, "MOTOR", 760, 690, 40, E.WHITE)
        E.label(d, "ENCENDIDO" if on else "APAGADO", 760, 750, 36, E.COLD if on else E.HOT)
        snack(E, d, 760, 960, 90, 120, SNACKS[0])
        E.pill(d, "SALE SOLO UNO", 540, 1110, 40)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.5), ("zip", s[3] + 0.3, 0.8),
            ("whoosh", s[4] + 0.4, 0.6), ("pop", s[5] + 0.6), ("click", s[6] + 0.8)]
