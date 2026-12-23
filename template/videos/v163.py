"""Video 163 — ¿Cómo baja escaleras un resorte de juguete?  (Temporada 2 · regla vigente: pregunta situada)
Science: a coil-spring toy placed on a step and nudged flips end over end down the stairs. The nudge tips its top end
over the edge; gravity pulls that end down to the next step and the spring stretches between the two steps, storing
elastic energy in its coils. The coils then transfer one after another from the upper end to the lower end, and the
momentum of the moving coils lifts the rear end and flips it over onto the lower step. Each step down converts
gravitational energy into motion, which is why it keeps going on stairs but stops on a flat floor.
Sources: Science Buddies "Slinking Slinkies" (also reprinted in Scientific American "Slinking Science"): «the Slinky
slowly flips end over end», «stretches to reach the next step down, reforms itself», «possible because of gravity and
the Slinky's own momentum».
Not claimed: brand names, wave speeds, numeric energies, the "falling slinky" levitation effect.
"""
import math

ID = "163"
TITLE = "¿Cómo baja escaleras un resorte de juguete?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué un resorte de juguete baja solo por las escaleras?",
    "Lo empujas y la parte de arriba cae hacia el escalón de abajo.",
    "La gravedad tira de ese extremo y el resorte se estira.",
    "Al estirarse, las espiras guardan energía como un elástico tenso.",
    "Luego las espiras pasan, una tras otra, al escalón de abajo.",
    "El impulso levanta el extremo de atrás y lo voltea.",
    "Bajar cada escalón le da energía para el siguiente paso.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"resorte", "juguete", "baja", "escaleras", "empujas", "arriba", "cae", "escalón", "gravedad", "tira",
            "extremo", "estira", "espiras", "energía", "elástico", "tenso", "pasan", "una", "otra", "impulso",
            "levanta", "atrás", "voltea", "cada", "siguiente", "paso"}

STEP = (70, 82, 104)
STEP_TOP = (120, 134, 160)
SILVER = (205, 212, 224)
SILVER_D = (140, 150, 168)


def step_pos(k):
    return 200 + 230 * k, 560 + 150 * k


def stairs(E, d, n=4):
    for k in range(n):
        x, y = step_pos(k)
        x0 = x - 120
        E.poly(d, [(x0, y), (1080, y), (1080, 1190), (x0, 1190)], fill=STEP)
        E.line(d, [(x0, y), (x0 + 230, y)], STEP_TOP, 8)
        E.line(d, [(x0 + 230, y), (x0 + 230, y + 150)], STEP_TOP, 4)


def bez(p0, c, p1, s):
    x = (1 - s) ** 2 * p0[0] + 2 * (1 - s) * s * c[0] + s ** 2 * p1[0]
    y = (1 - s) ** 2 * p0[1] + 2 * (1 - s) * s * c[1] + s ** 2 * p1[1]
    tx = 2 * (1 - s) * (c[0] - p0[0]) + 2 * s * (p1[0] - c[0])
    ty = 2 * (1 - s) * (c[1] - p0[1]) + 2 * s * (p1[1] - c[1])
    return x, y, tx, ty


def coil(E, d, x, y, tx, ty, a=52, b=14, color=SILVER, w=6):
    n = math.hypot(tx, ty) or 1.0
    tx, ty = tx / n, ty / n
    nx, ny = -ty, tx
    pts = []
    for m in range(25):
        th = 2 * math.pi * m / 24
        pts.append((x + nx * a * math.cos(th) + tx * b * math.sin(th), y + ny * a * math.cos(th) + ty * b * math.sin(th)))
    E.line(d, pts, color, w)


def slinky(E, d, back, front, H, n=16, hot=0.0, mark=None):
    """Spring as a row of coils along an arch from back end to front end (both resting on step surfaces)."""
    p0 = (back[0], back[1] - 18)
    p1 = (front[0], front[1] - 18)
    c = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - H)
    for j in range(n):
        s = j / (n - 1)
        x, y, tx, ty = bez(p0, c, p1, s)
        if abs(tx) + abs(ty) < 1e-6:
            tx, ty = 0.0, -1.0
        col = E.mix(SILVER, E.HOT, hot) if hot else (SILVER if j % 2 == 0 else SILVER_D)
        if mark is not None and abs(s - mark) < 0.5 / n:
            col = E.AMB
        coil(E, d, x, y, tx, ty, color=col)


def walk_state(ph, A, B):
    f = E_ease(min(1.0, ph / 0.5))
    b = E_ease(max(0.0, (ph - 0.5) / 0.5))
    front = (A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f)
    back = (A[0] + (B[0] - A[0]) * b, A[1] + (B[1] - A[1]) * b)
    return back, front, 50 + 170 * (f - b)


def E_ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: spring flipping down the stairs
        stairs(E, d)
        cyc = 0.35 + u * 0.7
        k = int(cyc) % 3
        back, front, H = walk_state(cyc % 1.0, step_pos(k), step_pos(k + 1))
        slinky(E, d, back, front, H)
    elif i == 1:  # nudge: top end tips over towards the lower step
        stairs(E, d, 2)
        f = E_ease(t * 1.2)
        A, B = step_pos(0), step_pos(1)
        front = (A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f)
        slinky(E, d, A, front, 50 + 170 * f)
        if t < 0.5:
            E.arrow(d, 40, 420, 140, 420, E.AMB, 12, 34)
            E.label(d, "EMPUJÓN", 200, 330, 44, E.AMB)
        E.label(d, "ESCALÓN DE ABAJO", 660, 1110, 40, E.MUTED)
    elif i == 2:  # gravity pulls the falling front end down; the spring stretches
        stairs(E, d, 2)
        A, B = step_pos(0), step_pos(1)
        f = 0.55 + 0.45 * E_ease(t)
        front = (A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f)
        slinky(E, d, A, front, 50 + 170 * f)
        E.arrow(d, front[0] + 110, front[1] - 200, front[0] + 110, front[1] - 60, E.COLD, 12, 34)
        E.label(d, "GRAVEDAD", 820, 400, 42, E.COLD)
        E.label(d, "SE ESTIRA", 250, 330, 46, E.AMB)
    elif i == 3:  # stretched coils store elastic energy
        k = E_ease(t)
        gap = 34 + 46 * k
        n = 10
        x0 = 540 - gap * (n - 1) / 2
        for j in range(n):
            coil(E, d, x0 + j * gap, 720, 1, 0, a=150, b=26, color=E.mix(SILVER, E.HOT, 0.85 * k), w=10)
        E.arrow(d, x0 - 30, 720, x0 - 130, 720, E.AMB, 12, 34)
        E.arrow(d, 1080 - x0 + 30, 720, 1080 - x0 + 130, 720, E.AMB, 12, 34)
        E.label(d, "ESPIRAS", 540, 480, 48, E.MUTED)
        if k > 0.4:
            E.pill(d, "ENERGÍA ELÁSTICA", 540, 1020, 42)
    elif i == 4:  # coils transfer one after another to the lower step
        stairs(E, d, 2)
        A, B = step_pos(0), step_pos(1)
        b = 0.45 * E_ease(t)
        back = (A[0] + (B[0] - A[0]) * b, A[1] + (B[1] - A[1]) * b)
        slinky(E, d, back, B, 220 - 120 * b, mark=(u * 0.9) % 1.0)
        E.label(d, "UNA TRAS OTRA", 540, 330, 46, E.AMB)
    elif i == 5:  # momentum lifts the rear end and flips it over
        stairs(E, d, 2)
        A, B = step_pos(0), step_pos(1)
        b = E_ease(min(1.0, u / max(0.6, L * 0.9)))
        back = (A[0] + (B[0] - A[0]) * b, A[1] + (B[1] - A[1]) * b)
        slinky(E, d, back, B, 50 + 170 * (1 - b))
        cx, cy, r = (A[0] + B[0]) / 2, A[1] - 60, 110
        a1 = math.pi * (1 - 0.85 * b)
        pts = [(cx + r * math.cos(a), cy - r * math.sin(a)) for a in [math.pi - (math.pi - a1) * m / 12 for m in range(13)]]
        if b > 0.08:
            E.line(d, pts, E.AMB, 10)
            E.arrow(d, pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], E.AMB, 10, 34)
        E.label(d, "IMPULSO", 800, 400, 46, E.AMB)
    elif i == 6:  # each step down gives energy for the next step
        stairs(E, d)
        cyc = u * 0.8
        k = int(cyc) % 3
        back, front, H = walk_state(cyc % 1.0, step_pos(k), step_pos(k + 1))
        slinky(E, d, back, front, H)
        for j in range(3):
            x, y = step_pos(j)
            E.arrow(d, x + 150, y + 30, x + 150, y + 120, E.COLD if j != k else E.AMB, 8, 24)
        E.pill(d, "UN ESCALÓN, UN PASO", 540, 380, 40)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.3, 0.8), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.5, 0.6), ("click", s[3] + 0.6),
            ("pop", s[4] + 0.6), ("whoosh", s[5] + 0.4, 0.6), ("pop", s[6] + 1.0)]
