"""Video 091 — ¿Cómo se cierra el velcro?  (Temporada 2 · piloto P1 · brazo B: pregunta situada)
Science: a hook-and-loop fastener has two strips. One carries a dense field of small, stiff hooks (woven or extruded);
the other carries a field of soft textile loops. Pressing them together makes many hooks catch one or more loops. A
single hook holds little, but thousands together hold a lot. Pulling the strips sideways (shear) loads all the engaged
hooks at once; peeling disengages the loops row by row (the manufacturer defines peel exactly that way), so it opens
with little force. Not claimed: that shear is X times stronger than peel, the hook material, or why it makes noise.
"""
import math

ID = "091"
TITLE = "¿Cómo se cierra el velcro?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué el velcro se cierra con solo apretarlo?",
    "Mira de cerca: un lado tiene miles de ganchitos diminutos.",
    "El otro lado tiene miles de bucles de hilo, pequeños y suaves.",
    "Al apretar, cada gancho se engancha en uno o varios bucles.",
    "Un gancho solo aguanta poco, pero miles juntos aguantan mucho.",
    "Si tiras de lado, todos los ganchos trabajan a la vez.",
    "Para abrirlo, lo despegas de a poco y se sueltan fila por fila.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"velcro", "cierra", "apretarlo", "ganchitos", "diminutos", "bucles", "hilo", "suaves", "gancho",
            "engancha", "miles", "aguantan", "lado", "vez", "despegas", "fila"}

HOOKC = (90, 170, 255)
LOOPC = (255, 176, 32)
BASE_H = (60, 110, 190)
BASE_L = (190, 120, 30)


def strip(E, d, x0, x1, y, h, col):
    E.rrect(d, x0, y, x1, y + h, 18, col)


def hook(E, d, x, y, s=1.0, col=HOOKC, down=True):
    """J-shaped hook hanging from a base at (x, y)."""
    k = 1 if down else -1
    pts = [(x, y), (x, y + k * 70 * s)]
    for a in range(0, 181, 20):
        r = math.radians(a)
        pts.append((x + 16 * s - 16 * s * math.cos(r), y + k * (70 * s + 16 * s * math.sin(r))))
    pts.append((x + 32 * s, y + k * 56 * s))
    E.line(d, pts, col, 7 * s)


def loop(E, d, x, y, s=1.0, col=LOOPC, up=True):
    k = -1 if up else 1
    pts = []
    for a in range(0, 361, 20):
        r = math.radians(a)
        pts.append((x + 22 * s * math.sin(r), y + k * (40 * s - 40 * s * math.cos(r)) * 0.9))
    E.line(d, pts, col, 5 * s)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: two strips moving together and sticking
        p = min(1.0, u / 0.9)
        gap = 260 * (1 - E.ease(p))
        strip(E, d, 170, 910, 640 - gap - 60, 60, BASE_H)
        strip(E, d, 170, 910, 700 + gap, 60, BASE_L)
        if p >= 1.0:
            E.label(d, "¡CERRADO!", 540, 980, 58, color=E.AMB)
        if p < 1:
            E.arrow(d, 540, 860 + gap * 0.5, 540, 780 + gap * 0.5, E.WHITE, 6, 22)
        E.label(d, "APRIETAS", 540, 1100, 46, color=E.WHITE)
    elif i == 1:  # hooks close-up
        strip(E, d, 120, 960, 420, 70, BASE_H)
        for k in range(9):
            hook(E, d, 170 + k * 90, 490, 1.25)
        E.label(d, "GANCHITOS", 540, 820, 52, color=HOOKC)
        E.label(d, "LADO 1", 540, 350, 40, color=E.MUTED)
    elif i == 2:  # loops close-up
        strip(E, d, 120, 960, 900, 70, BASE_L)
        for k in range(10):
            loop(E, d, 165 + k * 84, 900, 1.3)
        E.label(d, "BUCLES DE HILO", 540, 620, 52, color=LOOPC)
        E.label(d, "LADO 2", 540, 1040, 40, color=E.MUTED)
    elif i == 3:  # pressing: hooks go down into loops and catch
        p = E.ease(min(1.0, u / max(0.5, L * 0.6)))
        top = 380 + 170 * p
        strip(E, d, 120, 960, top, 60, BASE_H)
        strip(E, d, 120, 960, 900, 60, BASE_L)
        for k in range(10):
            loop(E, d, 165 + k * 84, 900, 1.3)
        for k in range(10):
            hook(E, d, 150 + k * 84, top + 60, 1.25, col=E.WHITE if p > 0.95 else HOOKC)
        if p > 0.95:
            E.label(d, "SE ENGANCHAN", 540, 1080, 48, color=E.AMB)
    elif i == 4:  # one hook holds little, thousands hold a lot
        # left: one hook, tiny weight
        hook(E, d, 250, 420, 1.4, col=HOOKC)
        loop(E, d, 272, 560, 1.4, up=False)
        E.line(d, [(272, 630), (272, 700)], E.MUTED, 4)
        E.rrect(d, 242, 700, 302, 750, 8, E.MUTED)
        E.label(d, "UNO: POCO", 270, 860, 42, color=E.WHITE)
        # right: many hooks, big weight
        E.rrect(d, 560, 400, 960, 450, 10, BASE_H)
        E.rrect(d, 560, 470, 960, 520, 10, BASE_L)
        for k in range(12):
            hook(E, d, 575 + k * 32, 450, 0.45, col=E.WHITE)
        sw = 6 * math.sin(u * 3)
        E.line(d, [(760, 520), (760 + sw, 640)], E.MUTED, 6)
        E.rrect(d, 650 + sw, 640, 870 + sw, 820, 16, E.AMB)
        E.label(d, "MILES: MUCHO", 760, 920, 44, color=E.AMB)
    elif i == 5:  # sideways pull: all hooks load at once
        sh = 18 * min(1.0, u / 0.8)
        E.rrect(d, 120 - sh, 560, 900 - sh, 620, 12, BASE_H)
        E.rrect(d, 180 + sh, 640, 960 + sh, 700, 12, BASE_L)
        for k in range(9):
            E.line(d, [(200 + k * 80, 620), (200 + k * 80 + sh, 640)], E.AMB, 8)
        E.arrow(d, 300, 470, 120, 470, E.WHITE, 8, 28)
        E.arrow(d, 780, 800, 960, 800, E.WHITE, 8, 28)
        E.label(d, "TODOS A LA VEZ", 540, 950, 50, color=E.AMB)
    elif i == 6:  # peel: rows let go one after another
        p = min(1.0, u / max(0.6, L * 0.8))
        E.rrect(d, 120, 820, 960, 880, 12, BASE_L)
        n = 10; free = int(p * n)
        pts = []
        for k in range(n + 1):
            x = 120 + k * 84
            lift = max(0, (free - k)) * 34 if k < free else 0
            pts.append((x, 800 - lift))
        E.line(d, pts, BASE_H, 40)
        for k in range(n):
            x = 160 + k * 84; held = k >= free
            E.circle(d, x, 810, 10, fill=E.AMB if held else E.MUTED)
        E.arrow(d, 260, 760 - free * 30, 160, 560 - free * 30, E.WHITE, 7, 24)
        E.label(d, "FILA POR FILA", 600, 470, 50, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.9), ("pop", s[1] + 0.4), ("pop", s[2] + 0.4), ("click", s[3] + 1.0),
            ("whoosh", s[4] + 0.5, 0.7), ("whoosh", s[5] + 0.3, 0.7), ("zip", s[6] + 0.3, 1.6)]
