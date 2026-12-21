"""Video 158 — ¿Cómo hace agujeros una perforadora de papel?  (Temporada 2 · regla vigente: pregunta situada)
Science: the handle of a hole punch works as a lever, reducing the force the user has to apply. It drives a metal
punch, usually a cylinder with a flat face and a hard edge, down through the paper. Under the paper is a die: a flat
plate with a hole matching the punch. The hard edge of the punch against the edge of the die cuts the paper (a
shearing cut, like the two blades of scissors) and pushes the cut circle out the bottom of the die.
Sources: Wikipedia "Hole punch" (head, face, die, lever handle, "the hard edge of the punch vs the die cuts a hole").
Not claimed: return spring, number of sheets, hole size standards, chad tray as universal.
"""
import math

ID = "158"
TITLE = "¿Cómo hace agujeros una perforadora de papel?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué la perforadora deja agujeros perfectos en tus hojas?",
    "Al bajar la palanca, multiplicas la fuerza de tu mano.",
    "La palanca empuja un cilindro de metal con el borde duro.",
    "Debajo hay una placa con un agujero igual.",
    "Los dos bordes cortan el papel como unas tijeras.",
    "El círculo cortado sale empujado por la parte de abajo.",
    "Por eso todos los agujeros salen del mismo tamaño.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"perforadora", "agujeros", "perfectos", "hojas", "palanca", "multiplicas", "fuerza", "mano", "empuja",
            "cilindro", "metal", "borde", "duro", "placa", "agujero", "igual", "bordes", "cortan", "papel",
            "tijeras", "círculo", "cortado", "abajo", "mismo", "tamaño"}

PAPER = (240, 240, 232)
BASE = (60, 70, 92)
METAL = (190, 198, 210)
METAL_D = (130, 140, 155)


def punch_cut(E, d, cx, top, depth, u, cut=0.0, sheet=True, chad_drop=0.0, lever=True, scale=1.0):
    """Cross-section: base+die with hole at cx, paper on top, punch cylinder above; depth 0..1 = punch travel."""
    s = scale
    hw = 60 * s  # half width of hole / punch
    die_top = top + 330 * s
    # base / die (cross-section: two blocks with a gap = hole)
    E.rrect(d, cx - 420 * s, die_top, cx - hw - 4, die_top + 120 * s, 10, BASE)
    E.rrect(d, cx + hw + 4, die_top, cx + 420 * s, die_top + 120 * s, 10, BASE)
    E.rrect(d, cx - 420 * s, die_top + 120 * s, cx + 420 * s, die_top + 170 * s, 10, (45, 52, 70))
    # paper
    py = die_top - 18 * s
    if sheet:
        if cut < 1.0:
            E.rrect(d, cx - 380 * s, py, cx + 380 * s, die_top - 2, 4, PAPER)
        else:
            E.rrect(d, cx - 380 * s, py, cx - hw, die_top - 2, 4, PAPER)
            E.rrect(d, cx + hw, py, cx + 380 * s, die_top - 2, 4, PAPER)
    # chad falling out the bottom
    if chad_drop > 0:
        cy = die_top + chad_drop * 260 * s
        E.rrect(d, cx - hw + 6, cy, cx + hw - 6, cy + 16 * s, 4, PAPER)
    # punch cylinder
    ptop = top + 40 * s
    pbot = py - 4 + depth * 150 * s
    E.rrect(d, cx - hw + 4, ptop, cx + hw - 4, pbot, 8, METAL)
    E.line(d, [(cx - hw + 8, pbot - 4), (cx + hw - 8, pbot - 4)], E.AMB, int(8 * s))
    if lever:
        # lever from pivot on the right pressing on the punch head
        px, pyv = cx + 380 * s, top + 20 * s
        ang = 0.03 + 0.12 * (1 - depth)
        hx = cx - 360 * s
        hy = pyv - math.tan(ang) * (px - hx) + depth * 60 * s
        E.line(d, [(px, pyv), (hx, hy)], METAL_D, int(30 * s))
        E.circle(d, px, pyv, 22 * s, fill=E.SIL)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: punch cycling through the paper, circles dropping
        ph = (u * 0.9) % 1.0
        depth = math.sin(ph * math.pi)
        punch_cut(E, d, 540, 380, depth, u, cut=1.0 if ph > 0.5 else 0.0, chad_drop=max(0.0, (ph - 0.5) * 2))
        for k in range(3):
            E.rrect(d, 470, 1020 + 40 * k, 610, 1034 + 40 * k, 4, PAPER)
    elif i == 1:  # lever multiplies the force of the hand
        k = E.ease(t)
        px, py = 860, 700
        ang = 0.20 * (1 - k) + 0.05
        hx, hy = 200, py - math.tan(ang) * 660
        E.line(d, [(px, py), (hx, hy)], METAL_D, 32)
        E.circle(d, px, py, 26, fill=E.SIL)
        E.label(d, "PIVOTE", px, py + 80, 34, E.SIL)
        E.arrow(d, hx, hy - 170, hx, hy - 40, E.COLD, 10, 30)
        E.label(d, "MANO", hx + 10, hy - 210, 36, E.COLD)
        mx = 720
        my = py - math.tan(ang) * (px - mx)
        E.arrow(d, mx, my + 30, mx, my + 300, E.AMB, 18, 44)
        E.pill(d, "MÁS FUERZA", 720, 1100, 40)
    elif i == 2:  # lever pushes a metal cylinder with a hard edge
        k = E.ease(t)
        punch_cut(E, d, 540, 380, 0.3 * k, u, lever=True)
        E.label(d, "CILINDRO", 260, 560, 40, E.SIL)
        E.arrow(d, 360, 560, 470, 560, E.SIL, 6, 20)
        E.label(d, "BORDE DURO", 830, 600, 36, E.AMB)
        E.arrow(d, 760, 620, 610, 655, E.AMB, 6, 20)
    elif i == 3:  # under the paper: plate with matching hole
        punch_cut(E, d, 540, 380, 0.0, u, sheet=False, lever=False)
        glow = 0.5 + 0.5 * math.sin(u * 5)
        E.rrect(d, 478, 712, 602, 830, 8, E.mix((30, 40, 60), E.AMB, 0.3 * glow))
        E.label(d, "PLACA", 260, 880, 40, E.SIL)
        E.pill(d, "AGUJERO IGUAL", 540, 1110, 40)
        E.line(d, [(482, 600), (482, 700)], E.AMB, 4)
        E.line(d, [(598, 600), (598, 700)], E.AMB, 4)
    elif i == 4:  # both edges cut like scissors (zoom on the edge)
        k = E.ease(t)
        punch_cut(E, d, 540, 380, 0.45 * k, u, cut=0.0, lever=False)
        for sx in (476, 604):
            E.circle(d, sx, 712, 40, outline=E.HOT, w=6)
        E.label(d, "CORTE", 540, 960, 48, E.HOT)
        # scissors icon
        E.line(d, [(380, 1100), (700, 1040)], E.SIL, 10)
        E.line(d, [(380, 1040), (700, 1100)], E.SIL, 10)
        E.circle(d, 360, 1100, 26, outline=E.SIL, w=6)
        E.circle(d, 360, 1040, 26, outline=E.SIL, w=6)
    elif i == 5:  # cut circle is pushed out the bottom
        k = E.ease(t)
        punch_cut(E, d, 540, 380, 0.8 + 0.2 * k, u, cut=1.0, chad_drop=0.2 + 0.8 * k, lever=False)
        E.arrow(d, 700, 760, 700, 1000, E.AMB, 8, 24)
        E.label(d, "SALE ABAJO", 860, 900, 40, E.AMB)
    elif i == 6:  # every hole the same size: sheet with identical holes
        E.rrect(d, 260, 340, 820, 1120, 10, PAPER)
        for j in range(4):
            yy = 440 + 200 * j
            on = (u * 2.0) > j * 0.5
            if on:
                E.circle(d, 340, yy, 34, fill=(22, 33, 58))
            E.line(d, [(420, yy - 30), (760, yy - 30)], (200, 200, 195), 6)
            E.line(d, [(420, yy + 10), (720, yy + 10)], (200, 200, 195), 6)
        E.pill(d, "MISMO TAMAÑO", 540, 1160, 38)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.3), ("click", s[0] + 1.4), ("whoosh", s[1] + 0.4, 0.6), ("pop", s[2] + 0.5),
            ("pop", s[3] + 0.5), ("zip", s[4] + 0.4, 0.8), ("pop", s[5] + 0.8), ("click", s[6] + 0.5)]
