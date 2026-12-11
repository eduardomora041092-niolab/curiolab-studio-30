"""Video 128 — ¿Cómo avanza un carrito de juguete a fricción?  (Temporada 2 · regla vigente: pregunta situada)
Science: a friction-motor toy has a heavy flywheel connected to its drive wheels through a gear train, so the flywheel
spins much faster than the wheels. Pushing the toy against the floor turns the wheels (friction with the floor makes
this possible), and the gears spin up the flywheel, which stores the energy of the push as rotational kinetic energy.
When the toy is let go, the spinning flywheel drives the wheels through the same gears and the toy rolls forward
until friction slows it down.
Sources: Wikipedia "Friction motor"; US patent 4443967 "Flywheel driven toy car".
Not claimed: gear ratios or speeds in figures, distances, one-way clutches (not every model has one).
"""
import math

ID = "128"
TITLE = "¿Cómo avanza un carrito de juguete a fricción?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué un carrito sigue avanzando solo después de empujarlo?",
    "Al empujarlo contra el piso, sus ruedas giran.",
    "Esas ruedas mueven unos engranes escondidos adentro.",
    "Los engranes hacen girar muy rápido una rueda pesada: el volante.",
    "El volante guarda la energía de tu empujón en su giro.",
    "Cuando lo sueltas, el volante sigue girando y mueve las ruedas.",
    "Por eso el carrito avanza solo, hasta que el roce lo frena.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"carrito", "avanzando", "empujarlo", "piso", "ruedas", "giran", "engranes", "rápido", "pesada", "volante",
            "energía", "empujón", "giro", "sueltas", "girando", "solo", "roce", "frena"}

BODY = (220, 60, 60)
BODY_D = (160, 40, 40)
WIN = (150, 200, 240)
TIRE = (35, 35, 40)
FLOOR = (70, 80, 105)
SKIN = (232, 180, 150)


def wheel(E, d, x, y, r, ang):
    E.circle(d, x, y, r, fill=TIRE)
    E.circle(d, x, y, r * 0.55, fill=E.SIL)
    for k in range(3):
        a = ang + k * 2 * math.pi / 3
        E.line(d, [(x, y), (x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a))], E.SIL_D, 6)


def gear(E, d, x, y, r, teeth, ang, col):
    pts = []
    for k in range(teeth * 2):
        a = ang + k * math.pi / teeth
        rr = r if k % 2 == 0 else r * 0.82
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    E.poly(d, pts, fill=col)
    E.circle(d, x, y, r * 0.25, fill=E.BG1)


def car(E, d, x, y, s, ang):
    E.rrect(d, x - 170 * s, y - 70 * s, x + 170 * s, y + 20 * s, 30 * s, fill=BODY)
    E.poly(d, [(x - 90 * s, y - 70 * s), (x - 50 * s, y - 140 * s), (x + 60 * s, y - 140 * s), (x + 110 * s, y - 70 * s)],
           fill=BODY_D)
    E.poly(d, [(x - 70 * s, y - 75 * s), (x - 42 * s, y - 125 * s), (x + 50 * s, y - 125 * s), (x + 88 * s, y - 75 * s)],
           fill=WIN)
    wheel(E, d, x - 105 * s, y + 25 * s, 45 * s, ang)
    wheel(E, d, x + 105 * s, y + 25 * s, 45 * s, ang)


def flywheel(E, d, x, y, r, ang, glow=0.0):
    if glow > 0:
        E.circle(d, x, y, r + 30 * glow, outline=E.mix(E.BG1, E.AMB, glow), w=10)
    E.circle(d, x, y, r, fill=E.SIL_D)
    E.circle(d, x, y, r * 0.8, fill=E.SIL)
    for k in range(4):
        a = ang + k * math.pi / 2
        E.line(d, [(x, y), (x + r * 0.78 * math.cos(a), y + r * 0.78 * math.sin(a))], E.SIL_D, 10)
    E.circle(d, x, y, r * 0.15, fill=E.BG1)


def spin_arcs(E, d, x, y, r, u, col):
    for k in range(2):
        a0 = u * 8 + k * math.pi
        pts = [(x + r * math.cos(a0 + j * 0.08), y + r * math.sin(a0 + j * 0.08)) for j in range(14)]
        E.line(d, pts, col, 6)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: the toy car rolls across the floor by itself
        E.rrect(d, 40, 900, 1040, 960, 10, fill=FLOOR)
        x = 200 + (u * 260) % 700
        car(E, d, x, 820, 1.0, u * 9)
        for k in range(3):
            E.line(d, [(x - 230 - 40 * k, 740 + 40 * k), (x - 300 - 40 * k, 740 + 40 * k)], E.MUTED, 6)
    elif i == 1:  # pushing it against the floor turns the wheels
        E.rrect(d, 40, 900, 1040, 960, 10, fill=FLOOR)
        x = 420 + 160 * E.ease(t)
        car(E, d, x, 820, 1.0, u * 9)
        E.rrect(d, x - 330, 720, x - 168, 830, 40, fill=SKIN)  # hand pressing the back of the car
        E.arrow(d, x - 260, 620, x + 60, 620, E.AMB, 8, 28)
        spin_arcs(E, d, x - 105, 845, 70, u, E.AMB)
        spin_arcs(E, d, x + 105, 845, 70, u, E.AMB)
        E.pill(d, "EMPUJÓN", 540, 1150, 36)
    elif i == 2:  # the wheels move hidden gears inside
        E.rrect(d, 140, 420, 940, 900, 60, outline=BODY, fill=None, w=10)
        a = u * 3
        wheel(E, d, 300, 900, 90, a)
        E.line(d, [(300, 900), (300, 680)], E.SIL_D, 14)
        gear(E, d, 300, 680, 120, 16, a, E.BRA)
        gear(E, d, 300 + 120 + 52, 680, 60, 8, -a * 2 - 0.2, E.AMB)
        E.label(d, "ADENTRO", 540, 360, 44, E.WHITE)
        E.pill(d, "ENGRANES", 540, 1150, 36)
    elif i == 3:  # gears spin a heavy wheel very fast: the flywheel
        a = u * 2.5
        gear(E, d, 250, 720, 150, 20, a, E.BRA)
        gear(E, d, 250 + 150 + 45, 720, 55, 7, -a * 2.7 - 0.2, E.AMB)
        flywheel(E, d, 760, 720, 210, -a * 2.7)
        E.line(d, [(445, 720), (760, 720)], E.SIL_D, 12)
        spin_arcs(E, d, 760, 720, 250, u * 2.7, E.AMB)
        E.label(d, "LENTO", 250, 480, 40, E.WHITE)
        E.label(d, "MUY RÁPIDO", 760, 460, 40, E.AMB)
        E.pill(d, "VOLANTE PESADO", 540, 1150, 36)
    elif i == 4:  # the flywheel stores the push's energy in its spin
        k = E.ease(t)
        flywheel(E, d, 540, 720, 240, -u * 7, glow=k)
        spin_arcs(E, d, 540, 720, 300, u * 2.5, E.AMB)
        E.label(d, "ENERGÍA", 540, 380, 52, E.AMB)
        E.pill(d, "GUARDA EL GIRO", 540, 1150, 36)
    elif i == 5:  # when you let go, the flywheel keeps spinning and turns the wheels
        E.rrect(d, 40, 1000, 1040, 1060, 10, fill=FLOOR)
        x = 380 + 220 * E.ease(t)
        E.rrect(d, x - 260, 600, x + 260, 960, 50, outline=BODY, fill=None, w=10)
        flywheel(E, d, x + 60, 760, 110, -u * 14)
        gear(E, d, x - 70, 760, 34, 6, u * 14, E.AMB)
        wheel(E, d, x - 150, 940, 60, u * 6)
        wheel(E, d, x + 150, 940, 60, u * 6)
        E.line(d, [(x - 70, 760), (x - 150, 940)], E.SIL_D, 8)
        hy = 540 - 160 * E.ease(t)
        E.rrect(d, 140, hy - 60, 300, hy + 60, 40, fill=SKIN)  # hand lifting away
        E.arrow(d, 220, hy - 80, 220, hy - 180, E.WHITE, 6, 24)
        E.pill(d, "LO SUELTAS", 540, 1150, 36)
    elif i == 6:  # so it rolls by itself until friction slows it down
        E.rrect(d, 40, 900, 1040, 960, 10, fill=FLOOR)
        k = 1 - (1 - t) ** 2
        x = 160 + 640 * k
        car(E, d, x, 820, 0.9, 10 * k)
        E.arrow(d, x + 230, 640, x + 230 + 140 * (1 - t), 640, E.AMB, 8, 26)
        for j in range(4):
            E.line(d, [(x - 140 - 30 * j, 905), (x - 120 - 30 * j, 930)], E.HOT, 5)
        E.label(d, "ROCE", x - 200, 1010, 40, E.HOT)
        E.pill(d, "EL ROCE LO FRENA", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("whoosh", s[1] + 0.4, 0.6), ("click", s[2] + 0.5), ("zip", s[3] + 0.4, 0.8),
            ("pop", s[4] + 0.6), ("whoosh", s[5] + 0.4, 0.6), ("pop", s[6] + 0.5)]
