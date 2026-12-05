"""Video 111 — ¿Por qué se cierra la mimosa al tocarla?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: touching Mimosa pudica triggers an electrical signal that travels along the leaf. At the base of each leaflet
there is a pulvinus, a motor organ that works like a hinge. Its cells are swollen with water (turgid). The signal makes
ions (mainly potassium) leave the cells and water follows by osmosis, so the cells lose turgor and go limp and the
leaflets fold. After some minutes water returns and the leaf opens again.
Sources: Wikipedia "Pulvinus"; Science News "How plant 'muscles' fold up a mimosa leaf fast"; PMC3337191.
Not claimed: signal speed, exact reopening time, anti-herbivore function (hypothesis), specific proteins/aquaporins.
"Sales" simplifies "potassium and chloride ions".
"""
import math

ID = "111"
TITLE = "¿Por qué se cierra la mimosa al tocarla?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué la mimosa cierra sus hojas cuando la tocas?",
    "Al tocarla, una señal eléctrica recorre la hoja.",
    "En la base de cada hojita hay un pulvínulo, como una bisagra.",
    "Sus células están infladas de agua, como globos.",
    "La señal hace que salgan sales y, con ellas, el agua.",
    "Las células se desinflan y las hojitas se doblan.",
    "Minutos después, el agua vuelve y la hoja se abre otra vez.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"mimosa", "cierra", "hojas", "tocas", "señal", "eléctrica", "hoja", "base", "hojita", "pulvínulo",
            "bisagra", "células", "infladas", "agua", "globos", "sales", "desinflan", "doblan", "vuelve", "abre"}

LEAF = (90, 190, 100)
LEAF_D = (50, 130, 70)
STEM = (70, 140, 80)
WATER = (90, 170, 255)
SALT = (245, 245, 245)
SIG = (255, 230, 80)
SKIN = (225, 180, 150)


def leaf(E, d, x0, y0, x1, y1, fold, n=8, size=60):
    """Compound leaf: midrib from (x0,y0) to (x1,y1); fold 0 = open, 1 = leaflets folded up against the midrib."""
    E.line(d, [(x0, y0), (x1, y1)], STEM, 10)
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    for j in range(n):
        f = (j + 0.7) / n
        bx, by = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        for sgn in (1, -1):
            a = (1 - fold) * 1.45 + fold * 0.12  # angle from midrib
            dx = (ux * math.cos(a) + sgn * nx * math.sin(a)) * size
            dy = (uy * math.cos(a) + sgn * ny * math.sin(a)) * size
            E.poly(d, [(bx, by), (bx + dx * 0.5 - dy * 0.3, by + dy * 0.5 + dx * 0.3), (bx + dx, by + dy),
                       (bx + dx * 0.5 + dy * 0.3, by + dy * 0.5 - dx * 0.3)], fill=LEAF if sgn > 0 else LEAF_D)


def cell(E, d, x, y, r, water, salt=0, u=0.0):
    rx = r * (0.55 + 0.45 * water)
    E.circle(d, x, y, r, outline=LEAF, w=5)
    E.circle(d, x, y, rx, fill=E.mix((11, 18, 32), WATER, 0.25 + 0.6 * water))
    for k in range(salt):
        a = u * 2 + k * 2.1
        E.circle(d, x + 0.5 * rx * math.cos(a), y + 0.5 * rx * math.sin(a), 7, fill=SALT)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: a finger touches the leaf and the leaflets are already folding
        fold = min(1.0, 0.25 + u * 0.6)
        E.line(d, [(540, 1190), (540, 520)], STEM, 14)
        leaf(E, d, 540, 760, 160, 440, fold, 9, 70)
        leaf(E, d, 540, 760, 920, 440, min(1.0, fold * 0.7), 9, 70)
        E.circle(d, 330, 520, 38, fill=SKIN)
        E.rrect(d, 300, 300, 360, 520, 28, SKIN)
    elif i == 1:  # an electrical signal runs along the leaf
        leaf(E, d, 120, 900, 960, 500, 0.0, 9, 85)
        t = (u * 0.6) % 1.0
        x, y = 120 + 840 * t, 900 - 400 * t
        E.circle(d, x, y, 26, fill=SIG)
        E.circle(d, x, y, 46, outline=SIG, w=4)
        E.label(d, "SEÑAL ELÉCTRICA", 540, 1060, 48, color=SIG)
    elif i == 2:  # at the base of each leaflet: a pulvinus, like a hinge
        g = 0.5 + 0.5 * math.sin(u * 4)
        E.line(d, [(200, 900), (880, 900)], STEM, 18)
        E.poly(d, [(540, 890), (540 - 60, 460), (540, 400), (540 + 60, 460)], fill=LEAF)
        E.circle(d, 540, 885, 40, fill=E.mix(LEAF_D, SIG, 0.3 * g))
        E.circle(d, 540, 885, 62 + 8 * g, outline=E.AMB, w=6)
        E.label(d, "PULVÍNULO", 540, 1030, 50, color=E.AMB)
        E.label(d, "HOJITA", 760, 520, 44, color=LEAF)
    elif i == 3:  # its cells are swollen with water, like balloons
        for r_ in range(2):
            for c in range(3):
                cell(E, d, 300 + c * 240, 560 + r_ * 260, 110, 1.0)
        E.label(d, "LLENAS DE AGUA", 540, 1100, 48, color=WATER)
    elif i == 4:  # the signal makes salts leave, and the water follows
        t = min(1.0, u / max(0.8, L * 0.8))
        cell(E, d, 540, 700, 220, 1.0 - 0.5 * t, salt=max(0, 5 - int(t * 5)), u=u)
        for k in range(4):
            tt = (u * 0.8 + k * 0.25) % 1.0
            a = k * 1.57 + 0.6
            r = 230 + 160 * tt
            E.circle(d, 540 + r * math.cos(a), 700 + r * math.sin(a) * 0.9, 9, fill=SALT)
            a2 = a + 0.5
            E.circle(d, 540 + r * math.cos(a2), 700 + r * math.sin(a2) * 0.9, 13, fill=WATER)
        E.label(d, "SALES", 220, 340, 46, color=SALT)
        E.label(d, "AGUA", 860, 340, 46, color=WATER)
    elif i == 5:  # cells deflate and the leaflets fold
        t = min(1.0, u / max(0.8, L * 0.7))
        cell(E, d, 260, 520, 100, 1.0 - 0.9 * t)
        cell(E, d, 260, 760, 100, 1.0 - 0.9 * t)
        E.label(d, "SE DESINFLAN", 260, 930, 38, color=WATER)
        leaf(E, d, 560, 1100, 1000, 380, E.ease(t), 8, 70)
        E.label(d, "SE DOBLAN", 820, 1130, 40, color=LEAF)
    elif i == 6:  # minutes later water returns and the leaf opens again
        t = min(1.0, u / max(0.8, L * 0.8))
        leaf(E, d, 120, 900, 960, 500, 1.0 - E.ease(t), 9, 85)
        for k in range(5):
            tt = (u * 0.7 + k * 0.2) % 1.0
            E.circle(d, 200 + 160 * k, 1150 - 160 * tt, 12, fill=WATER)
        E.label(d, "MINUTOS DESPUÉS", 540, 330, 46, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.2, 0.8), ("zip", s[1] + 0.5, 0.6), ("click", s[2] + 0.6), ("pop", s[3] + 0.6),
            ("whoosh", s[4] + 0.5, 0.6), ("zip", s[5] + 0.5, 0.6), ("whoosh", s[6] + 0.5, 0.6)]
