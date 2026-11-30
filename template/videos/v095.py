"""Video 095 — ¿Cómo sube un barco por una esclusa?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: a lock is a chamber with watertight gates at each end that joins two stretches of water at different levels.
To go up, the boat enters from the low side and the lower gates close. Valves (sluices) are opened so water from the
upper level flows down into the chamber through culverts or paddles; in most locks no pumps are needed, gravity does
it. A floating boat rises with the water (like a toy in a filling bathtub). When the chamber level equals the upper
level, the upper gates can open and the boat continues. Going down is the reverse: water is released downstream.
Sources: Parks Canada "How locks work"; USACE "How Locks Operate"; Practical Engineering.
Not claimed: specific lift heights, volumes or times; "no pumps" is qualified with "casi siempre".
"""
import math

ID = "095"
TITLE = "¿Cómo sube un barco por una esclusa?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué un barco sube como un juguete al llenar la tina?",
    "Una esclusa es una caja de agua con compuertas en cada extremo.",
    "El barco entra por el lado bajo y la compuerta se cierra.",
    "Se abren unas válvulas y el agua del lado alto baja a la caja.",
    "Casi siempre sin bombas: el agua cae sola por gravedad.",
    "El nivel sube, y el barco flota y sube con él.",
    "Cuando los niveles se igualan, se abre la otra compuerta y el barco sigue.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"barco", "sube", "juguete", "tina", "esclusa", "caja", "agua", "compuertas", "compuerta", "bajo",
            "válvulas", "alto", "bombas", "gravedad", "nivel", "flota", "igualan", "sigue"}

WATER = (43, 108, 176)
WATER_H = (80, 150, 220)
WALLC = (120, 128, 140)
GATE = (200, 140, 60)
HULL = (238, 84, 54)
CABIN = (245, 247, 250)

# side view geometry (shared by scenes 1-6)
FLOOR = 1080          # bottom of the canal
LOW = 900             # low water level (y)
HIGH = 640            # high water level (y)
CH0, CH1 = 360, 720   # chamber x range


def boat(E, d, x, y, s=1.0):
    """Boat floating with its waterline at y."""
    E.poly(d, [(x - 110 * s, y - 30 * s), (x + 110 * s, y - 30 * s), (x + 80 * s, y + 30 * s), (x - 80 * s, y + 30 * s)], fill=HULL)
    E.rrect(d, x - 50 * s, y - 90 * s, x + 40 * s, y - 30 * s, 8, CABIN)


def lock(E, d, level, low_gate_open=False, high_gate_open=False):
    # ground: low side left, high side right
    E.rrect(d, 40, LOW + 10, CH0, FLOOR + 40, 0, (60, 66, 80))
    E.rrect(d, CH1, HIGH + 10, 1040, FLOOR + 40, 0, (60, 66, 80))
    # water: low canal, chamber, high canal
    E.rrect(d, 40, LOW, CH0, LOW + 10, 0, WATER)
    E.rrect(d, 40, LOW - 2, CH0, LOW + 12, 0, WATER_H)
    E.rrect(d, CH0, level, CH1, FLOOR, 0, WATER)
    E.rrect(d, CH1, HIGH - 2, 1040, HIGH + 12, 0, WATER_H)
    E.rrect(d, CH0 - 10, FLOOR, CH1 + 10, FLOOR + 30, 0, WALLC)
    # gates
    if not low_gate_open:
        E.rrect(d, CH0 - 14, 560, CH0 + 6, FLOOR, 4, GATE)
    if not high_gate_open:
        E.rrect(d, CH1 - 6, 560, CH1 + 14, FLOOR, 4, GATE)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: a toy boat rising in a filling bathtub
        p = E.ease(min(1.0, u / max(1.0, L)))
        E.rrect(d, 160, 520, 920, 1100, 60, (230, 235, 240))
        E.rrect(d, 190, 540, 890, 1070, 50, (40, 54, 84))
        lvl = 1000 - 300 * p
        E.rrect(d, 190, lvl, 890, 1070, 40, WATER)
        E.rrect(d, 610, 380, 650, 560, 10, WALLC)
        E.rrect(d, 600, 380, 720, 410, 10, WALLC)
        for k in range(4):
            y = 420 + ((u * 600 + k * 120) % (lvl - 420))
            E.circle(d, 700, y, 10, fill=WATER_H)
        boat(E, d, 400, lvl, 0.8)
        E.arrow(d, 400, lvl - 140, 400, lvl - 220, E.AMB, 8, 26)
    elif i == 1:  # a lock is a water box with gates at each end
        lock(E, d, LOW)
        E.label(d, "COMPUERTA", CH0, 500, 36, color=GATE)
        E.label(d, "COMPUERTA", CH1, 440, 36, color=GATE)
        E.label(d, "ESCLUSA", (CH0 + CH1) / 2, 980, 44, color=E.WHITE)
        E.label(d, "LADO BAJO", 190, 1000, 32, color=E.MUTED)
        E.label(d, "LADO ALTO", 900, 590, 32, color=E.MUTED)
    elif i == 2:  # boat enters from the low side, gate closes
        p = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        lock(E, d, LOW, low_gate_open=p < 0.8)
        boat(E, d, 150 + 390 * p, LOW, 0.9)
        if p >= 0.8:
            E.label(d, "SE CIERRA", CH0, 500, 40, color=GATE)
    elif i == 3:  # valves open, water from the high side flows down into the chamber
        lock(E, d, LOW - 40 * min(1.0, u / L))
        boat(E, d, 540, LOW - 40 * min(1.0, u / L), 0.9)
        # culvert through the high-side wall
        E.line(d, [(1000, HIGH + 60), (1000, 1000), (CH1 + 30, 1000)], WATER_H, 26)
        E.circle(d, 1000, 820, 26, fill=E.AMB)
        f = (u * 1.2) % 1.0
        for k in range(3):
            g = (f + k / 3) % 1.0
            yy = HIGH + 60 + (1000 - HIGH - 60) * g
            E.arrow(d, 1000, yy, 1000, yy + 40, E.WHITE, 6, 18)
        E.arrow(d, CH1 + 40, 1000, CH1 - 40, 1000, E.WHITE, 8, 24)
        E.label(d, "VÁLVULA", 900, 760, 34, color=E.AMB)
    elif i == 4:  # no pumps: water falls by gravity
        lvl = LOW - 40 - 80 * min(1.0, u / L)
        lock(E, d, lvl)
        boat(E, d, 540, lvl, 0.9)
        E.line(d, [(1000, HIGH + 60), (1000, 1000), (CH1 + 30, 1000)], WATER_H, 26)
        E.arrow(d, 1000, 700, 1000, 960, E.WHITE, 8, 26)
        E.label(d, "GRAVEDAD", 900, 470, 48, color=E.AMB)
        E.cross(d, 220, 470, 36)
        E.label(d, "BOMBA", 220, 400, 34, color=E.MUTED)
    elif i == 5:  # level rises, boat floats up with it
        lvl = LOW - 120 - (LOW - 120 - HIGH) * E.ease(min(1.0, u / max(0.8, L * 0.85)))
        lock(E, d, lvl)
        boat(E, d, 540, lvl, 0.9)
        E.arrow(d, 680, lvl + 60, 680, lvl - 60, E.AMB, 10, 30)
        E.label(d, "FLOTA Y SUBE", 540, 400, 48, color=E.AMB)
    elif i == 6:  # levels equal, upper gate opens, boat continues
        p = E.ease(min(1.0, u / max(0.8, L * 0.7)))
        lock(E, d, HIGH, high_gate_open=p > 0.2)
        boat(E, d, 540 + 380 * max(0.0, (p - 0.2) / 0.8), HIGH, 0.9)
        E.label(d, "MISMO NIVEL", 540, 460, 46, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.6), ("click", s[1] + 0.6), ("click", s[2] + 1.2), ("whoosh", s[3] + 0.4, 0.8),
            ("whoosh", s[4] + 0.4, 0.6), ("pop", s[5] + 0.8), ("whoosh", s[6] + 0.8, 0.6)]
