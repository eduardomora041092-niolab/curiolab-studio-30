"""Video 114 — ¿Por qué un globo frotado se pega al pelo?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: matter is made of atoms that contain positive charges (protons, in the nucleus) and negative charges
(electrons). Normally objects are neutral: the charges are balanced. Rubbing a rubber balloon on dry hair transfers
electrons from the hair to the balloon (textbook triboelectric model). The balloon ends up negatively charged and the
hair positively charged. Opposite charges attract, so the hair is pulled toward the balloon and the balloon sticks.
Each hair carries the same (positive) charge, and like charges repel, so the hairs spread away from each other.
Sources: HowStuffWorks "Why Do Balloons Stick to Hair?"; Scientific American "Attraction with Static Electricity";
Case Western Reserve University "Why does rubbing a balloon on your hair make it stick?"; NSTA "What is static electricity?".
Not claimed: amount of charge or voltage, humidity numbers; recent research shows contact charging can also involve
material transfer, so the video keeps the standard textbook electron-transfer explanation without extra detail.
"""
import math

ID = "114"
TITLE = "¿Por qué un globo frotado se pega al pelo?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Cómo funciona la electricidad estática de un globo?",
    "Todo está hecho de átomos con cargas positivas y negativas.",
    "Normalmente, esas cargas están equilibradas.",
    "Al frotar el globo, pasan electrones del pelo al globo.",
    "El globo queda con carga negativa y el pelo, con carga positiva.",
    "Las cargas opuestas se atraen, y el pelo se levanta hacia el globo.",
    "Como cada cabello tiene la misma carga, se separan entre sí.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"electricidad", "estática", "globo", "átomos", "cargas", "positivas", "negativas", "equilibradas",
            "frotar", "electrones", "pelo", "negativa", "positiva", "opuestas", "atraen", "levanta", "cabello",
            "misma", "separan"}

BAL = (238, 84, 54)
BAL_H = (255, 150, 120)
SKIN = (230, 190, 150)
HAIR = (120, 80, 50)
POS = (255, 176, 32)
NEG = (90, 170, 255)


def plus(E, d, x, y, r=16, c=POS):
    E.line(d, [(x - r, y), (x + r, y)], c, 7)
    E.line(d, [(x, y - r), (x, y + r)], c, 7)


def minus(E, d, x, y, r=16, c=NEG):
    E.line(d, [(x - r, y), (x + r, y)], c, 7)


def balloon(E, d, x, y, s=1.0):
    E.circle(d, x, y, 150 * s, fill=BAL)
    E.circle(d, x - 50 * s, y - 55 * s, 30 * s, fill=BAL_H)
    E.poly(d, [(x - 18 * s, y + 160 * s), (x + 18 * s, y + 160 * s), (x, y + 140 * s)], fill=BAL)
    E.line(d, [(x, y + 160 * s), (x + 20 * s, y + 230 * s), (x - 10 * s, y + 300 * s)], (220, 220, 220), 3)


def head(E, d, x, y, lift=0.0, tx=None, ty=None, spread=0.0):
    """Generic cartoon head; hair strands bend toward (tx,ty) by 'lift' and fan out by 'spread'."""
    E.circle(d, x, y, 170, fill=SKIN)
    n = 13
    for k in range(n):
        a = math.pi * (1.05 + 0.9 * k / (n - 1))
        bx, by = x + 160 * math.cos(a), y + 160 * math.sin(a)
        ex, ey = x + 215 * math.cos(a), y + 215 * math.sin(a)
        if spread > 0:
            ex, ey = x + (215 + 140 * spread) * math.cos(a), y + (215 + 140 * spread) * math.sin(a)
        if tx is not None and lift > 0:
            ex, ey = ex + (tx - ex) * lift * 0.6, ey + (ty - ey) * lift * 0.6
        E.line(d, [(bx, by), ((bx + ex) / 2, (by + ey) / 2 - 10), (ex, ey)], HAIR, 8)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: balloon rubbing hair, strands already rising
        bx = 540 + 150 * math.sin(u * 7)
        head(E, d, 540, 900, lift=0.6, tx=bx, ty=520)
        balloon(E, d, bx, 470, 0.9)
    elif i == 1:  # atoms with positive and negative charges
        cx, cy = 540, 720
        E.circle(d, cx, cy, 70, fill=(60, 70, 95))
        for k in range(3):
            plus(E, d, cx - 30 + 30 * k, cy, 14)
        for k in range(3):
            a = u * 2 + k * 2 * math.pi / 3
            E.circle(d, cx, cy, 200 + 60 * k, outline=(60, 75, 105), w=3)
            ex, ey = cx + (200 + 60 * k) * math.cos(a), cy + (200 + 60 * k) * math.sin(a) * 0.9
            E.circle(d, ex, ey, 26, fill=(30, 50, 90))
            minus(E, d, ex, ey, 14)
        E.label(d, "POSITIVAS", 540, 380, 46, color=POS)
        E.label(d, "NEGATIVAS", 540, 1110, 46, color=NEG)
    elif i == 2:  # normally balanced
        for (x0, name) in ((280, "PELO"), (800, "GLOBO")):
            E.rrect(d, x0 - 180, 520, x0 + 180, 920, 30, (40, 50, 72))
            for r in range(3):
                for c in range(2):
                    plus(E, d, x0 - 90 + 180 * c, 600 + 120 * r, 16)
                    minus(E, d, x0 - 30 + 60 * c, 600 + 120 * r, 16)
            E.label(d, name, x0, 460, 46, color=E.WHITE)
        E.pill(d, "EQUILIBRADAS", 540, 1060, 42)
    elif i == 3:  # rubbing moves electrons from hair to balloon
        bx = 540 + 120 * math.sin(u * 7)
        head(E, d, 540, 960, lift=0.3, tx=bx, ty=560)
        balloon(E, d, bx, 500, 0.85)
        for k in range(5):
            t = (u * 0.8 + k / 5) % 1.0
            x = 400 + 70 * k
            y = 780 - 260 * t
            E.circle(d, x, y, 20, fill=(30, 50, 90))
            minus(E, d, x, y, 11)
        E.label(d, "ELECTRONES", 860, 760, 42, color=NEG)
    elif i == 4:  # balloon negative, hair positive
        balloon(E, d, 760, 600, 1.0)
        for k in range(6):
            a = k * math.pi / 3 + 0.3
            minus(E, d, 760 + 90 * math.cos(a), 600 + 90 * math.sin(a), 18, E.WHITE)
        head(E, d, 300, 880)
        for k in range(5):
            a = math.pi * (1.15 + 0.7 * k / 4)
            plus(E, d, 300 + 250 * math.cos(a), 880 + 250 * math.sin(a), 18)
        E.label(d, "NEGATIVO", 760, 330, 46, color=NEG)
        E.label(d, "POSITIVO", 300, 1120, 46, color=POS)
    elif i == 5:  # opposites attract: hair rises toward the balloon
        lift = min(1.0, u / max(0.8, L * 0.6))
        head(E, d, 540, 980, lift=lift, tx=540, ty=520)
        balloon(E, d, 540, 440, 0.8)
        E.arrow(d, 300, 700, 420, 600, E.AMB, 6, 22)
        E.arrow(d, 780, 700, 660, 600, E.AMB, 6, 22)
        E.pill(d, "SE ATRAEN", 860, 330, 40)
    elif i == 6:  # like charges: each hair repels the others and they spread
        sp = min(1.0, u / max(0.8, L * 0.6))
        head(E, d, 540, 900, spread=sp)
        for k in range(5):
            a = math.pi * (1.1 + 0.8 * k / 4)
            r = 250 + 140 * sp
            plus(E, d, 540 + r * math.cos(a), 900 + r * math.sin(a), 16)
        E.pill(d, "SE SEPARAN", 540, 1130, 40)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.2, 0.8), ("pop", s[1] + 0.6), ("click", s[2] + 0.5), ("zip", s[3] + 0.4, 0.8),
            ("click", s[4] + 0.6), ("whoosh", s[5] + 0.5, 0.6), ("pop", s[6] + 0.6)]
