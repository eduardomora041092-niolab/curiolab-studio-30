"""Video 144 — ¿Por qué se pone café una manzana cortada?  (Temporada 2 · regla vigente: pregunta situada)
Science: cutting (or bruising) an apple breaks many of its cells and lets oxygen into the damaged tissue. Inside the
cells there is an enzyme, polyphenol oxidase, and phenolic compounds, normally kept in separate compartments. When the
cells break they mix, and the enzyme uses oxygen to oxidize the phenols into quinones, which join together (and with
proteins) into brown pigments. Lemon juice slows it down: its acidity lowers the pH and the enzyme works less.
Sources: Scientific American "Why do cut apples turn brown?"; HowStuffWorks "Why do apples and potatoes turn brown
when sliced?"; UW–Madison News "Curiosities: Why do apple slices turn brown?".
Not claimed: exact times, the chemical name of the pigment, the effect of cold, food safety.
"""
import math

ID = "144"
TITLE = "¿Por qué se pone café una manzana cortada?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué la manzana que cortaste se pone café al rato?",
    "Al cortarla, rompes muchas de sus células.",
    "Dentro hay una enzima y unas sustancias llamadas fenoles, guardadas por separado.",
    "Al romperse las células, se mezclan y les llega el oxígeno del aire.",
    "La enzima usa el oxígeno para transformar los fenoles.",
    "Esos productos se unen entre sí y forman pigmentos cafés.",
    "El jugo de limón lo frena: su acidez hace trabajar menos a la enzima.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"manzana", "cortaste", "café", "cortarla", "células", "enzima", "fenoles", "separado", "mezclan",
            "oxígeno", "aire", "transformar", "pigmentos", "cafés", "limón", "acidez", "frena"}

FLESH = (250, 240, 200)
BROWN = (150, 95, 45)
SKIN = (205, 40, 45)
ENZ = (90, 200, 140)
PHEN = (190, 140, 255)
OXY = (110, 180, 255)
LEMON = (250, 220, 60)


def apple_half(E, d, x, y, r, brown=0.0):
    E.circle(d, x, y, r + 16, fill=SKIN)
    E.circle(d, x, y, r, fill=E.mix(FLESH, BROWN, brown))
    E.circle(d, x, y, r * 0.18, fill=E.mix((235, 220, 170), BROWN, brown * 0.6))
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2
        E.circle(d, x + r * 0.12 * math.cos(a), y + r * 0.12 * math.sin(a), 8, fill=(90, 55, 30))


def cell(E, d, x, y, s, broken=0.0):
    pts = []
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        pts.append((x + s * math.cos(a), y + s * math.sin(a)))
    if broken > 0.5:
        E.line(d, pts[:4], (180, 190, 160), 6)
    else:
        E.poly(d, pts, outline=(180, 190, 160), w=6)


def enzyme(E, d, x, y, r=26):
    E.poly(d, [(x - r, y + r), (x, y - r), (x + r, y + r)], fill=ENZ)


def phenol(E, d, x, y, r=22, col=PHEN):
    pts = [(x + r * math.cos(k * math.pi / 3), y + r * math.sin(k * math.pi / 3)) for k in range(6)]
    E.poly(d, pts, fill=col)


def oxygen(E, d, x, y):
    E.circle(d, x - 14, y, 16, fill=OXY)
    E.circle(d, x + 14, y, 16, fill=OXY)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: cut apple halves browning
        b = 0.15 + 0.55 * ((u * 0.35) % 1.0)
        apple_half(E, d, 330, 740, 190, b)
        apple_half(E, d, 750, 740, 190, b)
        E.pill(d, "SE PONE CAFÉ", 540, 1080, 46)
    elif i == 1:  # cutting breaks many cells
        k = E.ease(t)
        for r in range(3):
            for c in range(4):
                cell(E, d, 240 + 200 * c, 560 + 180 * r, 90, broken=1.0 if c * 0.25 < k and (c + r) % 2 == 0 else 0.0)
        x = 120 + 840 * k
        E.line(d, [(x - 80, 1020), (x + 80, 420)], (210, 215, 225), 14)
        E.label(d, "CÉLULAS ROTAS", 540, 1110, 46, E.AMB)
    elif i == 2:  # an enzyme and phenols, kept apart
        cell(E, d, 540, 740, 300)
        E.line(d, [(540, 470), (540, 1010)], (180, 190, 160), 6)
        for j in range(3):
            enzyme(E, d, 380, 600 + 140 * j)
            phenol(E, d, 700, 600 + 140 * j)
        E.label(d, "ENZIMA", 330, 420, 44, ENZ)
        E.label(d, "FENOLES", 760, 420, 44, PHEN)
        E.pill(d, "POR SEPARADO", 540, 1110, 40)
    elif i == 3:  # they mix and oxygen from the air reaches them
        k = E.ease(t)
        cell(E, d, 540, 740, 300, broken=1.0)
        for j in range(3):
            enzyme(E, d, 380 + 120 * k, 600 + 140 * j)
            phenol(E, d, 700 - 120 * k, 620 + 140 * j)
        for j in range(4):
            oxygen(E, d, 200 + 220 * j, 420 + 120 * k + 20 * math.sin(u * 3 + j))
        E.label(d, "OXÍGENO", 540, 340, 44, OXY)
        E.pill(d, "SE MEZCLAN", 540, 1110, 40)
    elif i == 4:  # the enzyme uses oxygen to transform phenols
        k = E.ease(t)
        enzyme(E, d, 540, 740, 70)
        oxygen(E, d, 300 + 180 * k, 620)
        phenol(E, d, 300 + 180 * k, 860, 34)
        phenol(E, d, 820, 740, 40, E.mix(PHEN, BROWN, k))
        E.arrow(d, 640, 740, 750, 740, E.AMB, 8, 26)
        E.label(d, "ENZIMA", 540, 560, 44, ENZ)
        E.pill(d, "TRANSFORMA LOS FENOLES", 540, 1110, 36)
    elif i == 5:  # products join and form brown pigments
        k = E.ease(t)
        for j in range(6):
            x = 200 + 135 * j * (1 - 0.35 * k) + 120 * k
            phenol(E, d, x, 740 + 30 * math.sin(j + u * 2) * (1 - k), 34, BROWN)
            if j < 5 and k > 0.3:
                E.line(d, [(x + 30, 740), (x + 135 * (1 - 0.35 * k) - 30, 740)], BROWN, 8)
        E.label(d, "PIGMENTOS CAFÉS", 540, 520, 50, (200, 140, 80))
        apple_half(E, d, 540, 990, 80, 0.8)
    elif i == 6:  # lemon juice slows it: acidity makes the enzyme work less
        apple_half(E, d, 300, 760, 170, 0.75)
        apple_half(E, d, 780, 760, 170, 0.12)
        for j in range(5):
            y = 460 + ((u * 300 + j * 60) % 260)
            E.circle(d, 720 + 30 * j, y, 12, fill=LEMON)
        E.label(d, "SIN LIMÓN", 300, 1010, 38, E.MUTED)
        E.label(d, "CON LIMÓN", 780, 1010, 38, LEMON)
        E.pill(d, "ÁCIDO: ENZIMA MÁS LENTA", 540, 1120, 34)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("zip", s[1] + 0.4, 0.8), ("pop", s[2] + 0.5), ("whoosh", s[3] + 0.4, 0.6),
            ("click", s[4] + 0.5), ("pop", s[5] + 0.5), ("pop", s[6] + 0.5)]
