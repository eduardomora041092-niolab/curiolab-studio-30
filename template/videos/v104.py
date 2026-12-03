"""Video 104 — ¿Cómo pica una picadora manual de cuerda?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: in pull-cord choppers the cord is wound on a spool inside the lid. Pulling it unwinds the cord and turns the
spool. A large gear joined to the spool drives a smaller gear, which therefore turns faster (gear step-up). The shaft of
the small gear goes down into the bowl and spins the blades, which cut the food. An internal spring winds the cord back
when it is released, ready for the next pull.
Sources: Starfrit "Pull Chopper"; Kuhn Rikon "Pull Chop" product page; KitchenAid pull chopper instructions (QVC K37754);
gear ratios: textbook mechanics.
Not claimed: specific gear ratio, turns per pull, brands or models, ratchets (they vary between models).
"""
import math

ID = "104"
TITLE = "¿Cómo pica una picadora manual de cuerda?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona una picadora manual de cuerda?",
    "Al tirar de la cuerda, esta se desenrolla de un carrete dentro de la tapa.",
    "El carrete gira y mueve un engranaje grande.",
    "Ese engranaje hace girar uno pequeño, mucho más rápido.",
    "El engranaje pequeño mueve las cuchillas dentro del recipiente.",
    "Las cuchillas giran rápido y cortan la comida en trozos pequeños.",
    "Al soltarla, un resorte enrolla la cuerda de nuevo para el siguiente tirón.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"picadora", "cuerda", "tirar", "desenrolla", "carrete", "tapa", "gira", "engranaje", "grande",
            "pequeño", "rápido", "cuchillas", "recipiente", "cortan", "trozos", "resorte", "enrolla"}

BOWL = (150, 210, 255)
LID = (120, 220, 140)
CORD = (255, 214, 90)
BLADE = (220, 228, 240)
VEG = (255, 120, 90)
VEG2 = (120, 200, 90)
STEEL = (170, 180, 196)
STEEL_D = (110, 120, 138)
SPRING = (238, 84, 54)


def gear(E, d, cx, cy, r, teeth, ang, col):
    pts = []
    for k in range(teeth * 2):
        a = ang + math.pi * k / teeth
        rr = r if k % 2 == 0 else r * 0.8
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    E.poly(d, pts, fill=col)
    E.circle(d, cx, cy, r * 0.22, fill=(40, 46, 60))
    E.line(d, [(cx, cy), (cx + r * 0.6 * math.cos(ang), cy + r * 0.6 * math.sin(ang))], (40, 46, 60), 8)


def blades(E, d, cx, cy, r, ang, flat=0.35):
    for k in range(2):
        a = ang + math.pi * k
        E.poly(d, [(cx, cy - 6), (cx + r * math.cos(a), cy + r * flat * math.sin(a) - 4),
                   (cx + r * math.cos(a), cy + r * flat * math.sin(a) + 10), (cx, cy + 8)], fill=BLADE)


def chopper(E, d, cx, cy, ang, pieces, s=1.0):
    # bowl (side view) with lid
    E.poly(d, [(cx - 230 * s, cy - 150 * s), (cx + 230 * s, cy - 150 * s), (cx + 190 * s, cy + 230 * s),
               (cx - 190 * s, cy + 230 * s)], fill=E.mix((11, 18, 32), BOWL, 0.35))
    E.rrect(d, cx - 250 * s, cy - 230 * s, cx + 250 * s, cy - 150 * s, 30 * s, LID)
    E.line(d, [(cx, cy - 150 * s), (cx, cy + 180 * s)], STEEL, 10 * s)
    for j in range(2):
        blades(E, d, cx, cy + (40 + 90 * j) * s, 170 * s, ang + j * 1.2)
    for k, (fx, fy, fr, col) in enumerate(pieces):
        E.circle(d, cx + fx * s, cy + fy * s, fr * s, fill=col)


def food(u, n0=4, n1=14):
    """Pieces that get smaller and more numerous as u grows (deterministic)."""
    t = max(0.0, min(1.0, u))
    n = int(n0 + (n1 - n0) * t)
    out = []
    for k in range(n):
        a = k * 2.399
        rr = 40 + (k * 37) % 120
        out.append((rr * math.cos(a), 170 + 25 * math.sin(a * 1.7), (46 - 26 * t) * (0.8 + 0.2 * (k % 3) / 2),
                    VEG if k % 2 else VEG2))
    return out


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: the cord is already being pulled and the blades are spinning
        pull = 0.5 + 0.5 * math.sin(u * 3.0)
        ang = u * 14
        chopper(E, d, 470, 760, ang, food(u / max(1.0, L), 5, 12))
        hx = 760 + 220 * pull
        E.line(d, [(720, 560), (hx, 560)], CORD, 8)
        E.rrect(d, hx - 10, 520, hx + 60, 600, 20, (230, 190, 160))
        E.label(d, "TIRA", hx + 20, 470, 44, color=E.AMB)
    elif i == 1:  # the cord unwinds from a spool inside the lid
        a = u * 5
        E.rrect(d, 140, 520, 940, 900, 40, E.mix((11, 18, 32), LID, 0.5))
        E.circle(d, 400, 710, 140, fill=(60, 74, 100))
        E.circle(d, 400, 710, 110, fill=CORD)
        for k in range(6):
            aa = a + k * math.pi / 3
            E.line(d, [(400, 710), (400 + 105 * math.cos(aa), 710 + 105 * math.sin(aa))], (200, 160, 60), 6)
        x_end = 640 + 300 * min(1.0, u / max(0.8, L * 0.8))
        E.line(d, [(400, 600), (x_end, 600)], CORD, 8)
        E.arrow(d, x_end - 40, 470, x_end + 60, 470, E.AMB, 8, 26)
        E.label(d, "CARRETE", 400, 960, 44, color=CORD)
        E.label(d, "TAPA", 800, 860, 40, color=LID)
    elif i == 2:  # the spool turns a big gear
        a = u * 4
        E.circle(d, 540, 700, 120, fill=CORD)
        gear(E, d, 540, 700, 260, 20, a, STEEL)
        E.circle(d, 540, 700, 110, fill=CORD)
        E.circle(d, 540, 700, 30, fill=(40, 46, 60))
        E.label(d, "ENGRANAJE GRANDE", 540, 1040, 46, color=E.WHITE)
        E.label(d, "CARRETE", 540, 390, 44, color=CORD)
    elif i == 3:  # big gear drives a small one, much faster
        a = u * 3
        R, r = 230, 92
        gear(E, d, 400, 720, R, 20, a, STEEL)
        gear(E, d, 400 + R * 0.9 + r * 0.9, 720, r, 8, -a * R / r + math.pi / 8, E.AMB)
        E.label(d, "GRANDE", 400, 1010, 42, color=E.WHITE)
        E.label(d, "PEQUEÑO", 400 + R * 0.9 + r * 0.9, 880, 42, color=E.AMB)
        E.label(d, "MÁS RÁPIDO", 780, 480, 44, color=E.AMB)
    elif i == 4:  # the small gear moves the blades inside the bowl
        a = u * 14
        chopper(E, d, 540, 820, a, [], s=0.95)
        gear(E, d, 540, 540, 70, 8, a, E.AMB)
        E.label(d, "CUCHILLAS", 540, 1150, 44, color=BLADE)
        E.label(d, "RECIPIENTE", 860, 700, 36, color=BOWL)
    elif i == 5:  # blades spin and chop food into small pieces (top view)
        a = u * 16
        E.circle(d, 540, 720, 330, fill=E.mix((11, 18, 32), BOWL, 0.35))
        p = min(1.0, u / max(1.0, L))
        n = int(5 + 25 * p)
        for k in range(n):
            ang = k * 2.399 + u * 2.0
            rr = 90 + (k * 53) % 210
            E.circle(d, 540 + rr * math.cos(ang), 720 + rr * math.sin(ang), 46 - 30 * p, fill=VEG if k % 2 else VEG2)
        blades(E, d, 540, 720, 280, a, flat=1.0)
        E.circle(d, 540, 720, 34, fill=STEEL)
        E.label(d, "TROZOS PEQUEÑOS", 540, 1120, 46, color=E.AMB)
    elif i == 6:  # a spring winds the cord back
        a = -u * 5
        E.circle(d, 400, 720, 150, fill=CORD)
        n = 60
        pts = []
        for k in range(n):
            t = k / (n - 1)
            aa = a + t * 6 * math.pi
            rr = 20 + 110 * t
            pts.append((400 + rr * math.cos(aa), 720 + rr * math.sin(aa)))
        E.line(d, pts, SPRING, 7)
        x_end = 940 - 300 * min(1.0, u / max(0.8, L * 0.8))
        E.line(d, [(400, 570), (x_end, 570)], CORD, 8)
        E.arrow(d, x_end + 60, 470, x_end - 60, 470, E.AMB, 8, 26)
        E.label(d, "RESORTE", 400, 950, 46, color=SPRING)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.2, 0.7), ("zip", s[1] + 0.5, 0.6), ("click", s[2] + 0.6), ("whoosh", s[3] + 0.5, 0.6),
            ("click", s[4] + 0.6), ("pop", s[5] + 0.8), ("zip", s[6] + 0.6, 0.6)]
