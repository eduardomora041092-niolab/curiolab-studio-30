"""Video 139 — ¿Por qué el lavabo tiene un tubo en forma de U?  (Temporada 2 · regla vigente: pregunta situada)
Science: under a sink the drain pipe bends into a U (a trap). When the water stops running, some of it stays trapped at
the bottom of the bend and completely blocks the pipe: a water seal. Smelly gases rise from the drain line, but they
cannot get through the water, so they do not reach the room. Each time the tap runs, fresh water pushes the old water
out and the seal is renewed. If the sink goes unused for a long time, the water evaporates and the smell can come back.
Sources: Wikipedia "Trap (plumbing)"; Oatey "What is a P-trap and how does it work"; UH Engines of Our Ingenuity 3110.
Not claimed: seal depth or pipe size in numbers, plumbing codes, the vent pipe, chemical composition of the gases.
"""
import math

ID = "139"
TITLE = "¿Por qué el lavabo tiene un tubo en forma de U?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el lavabo no huele a drenaje?",
    "Mira debajo: el tubo hace una curva en forma de U.",
    "Cuando el lavabo se vacía, un poco de agua se queda atrapada en la curva.",
    "Esa agua tapa el tubo por completo, como un tapón.",
    "Los gases con mal olor que suben del drenaje no pueden atravesarla.",
    "Cada vez que abres la llave, el agua nueva reemplaza a la vieja.",
    "Si no lo usas por semanas, el agua se evapora y vuelve el olor.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"lavabo", "huele", "drenaje", "tubo", "curva", "u", "agua", "vacía", "atrapada", "tapón", "tapa", "completo", "gases",
            "atravesarla", "llave", "nueva", "reemplaza", "semanas", "evapora", "olor"}

PIPE = (150, 160, 172)
PIPE_D = (95, 105, 120)
WATER = (60, 150, 235)
GAS = (120, 170, 80)
SINK = (225, 230, 238)

# U-trap geometry (centre line): vertical down from the sink drain, U bend, then out sideways to the wall
TX, TTOP, TBOT, TR = 420, 560, 960, 110   # left leg x, top y, bottom of U (centre), bend radius
PW = 60  # pipe inner width


def sink(E, d, y=430):
    E.poly(d, [(200, y - 70), (880, y - 70), (780, y + 40), (300, y + 40)], fill=SINK)
    E.rrect(d, 180, y - 95, 900, y - 65, 10, fill=(200, 206, 216))
    E.rrect(d, TX - PW / 2, y + 30, TX + PW / 2, y + 60, 6, fill=PIPE_D)


def u_path(level_y=None):
    """Centre line of the trap: left leg down, U bend, right leg up, then out to the wall."""
    xl, xr, cx = TX, TX + 2 * TR, TX + TR
    pts = [(xl, TTOP + k * (TBOT - TTOP) / 30) for k in range(31)]
    pts += [(cx - TR * math.cos(math.pi * k / 30), TBOT + TR * math.sin(math.pi * k / 30)) for k in range(31)]
    pts += [(xr, TBOT - k * 260 / 20) for k in range(21)]
    if level_y is not None:
        return [p for p in pts if p[1] >= level_y]
    return pts + [(1000, TBOT - 260)]


def trap(E, d, level=1.0, water_col=WATER):
    """Draws the U trap; level 0..1 = water height in the U (0 empty, 1 up to 130 px above the bend)."""
    pts = u_path()
    E.line(d, pts, PIPE, PW + 20)
    E.line(d, pts, E.CAV, PW)
    E.label(d, "DRENAJE", 900, TBOT - 180, 34, E.MUTED)
    if level > 0.02:
        ly = TBOT + TR - (TR + 130) * level
        wp = u_path(ly)
        if len(wp) > 2:
            E.line(d, wp, water_col, PW - 6)
    return TX, TX + 2 * TR


def gas_puffs(E, d, u, x0, x1, y, n=6, block_x=None):
    for j in range(n):
        ph = (u * 0.4 + j / n) % 1.0
        x = x1 - (x1 - x0) * ph
        if block_x is not None and x < block_x:
            x = block_x + 10 * math.sin(u * 6 + j)
        E.circle(d, x, y + 12 * math.sin(u * 3 + j), 16 + 6 * math.sin(ph * 6), fill=GAS)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: tap running into the sink, water spiralling down the drain
        sink(E, d, 560)
        E.rrect(d, 520, 330, 560, 420, 8, fill=PIPE)
        E.rrect(d, 520, 330, 680, 360, 8, fill=PIPE)
        for j in range(8):
            ph = (u * 1.5 + j / 8) % 1.0
            E.circle(d, 540, 420 + 120 * ph, 10, fill=WATER)
        for j in range(10):
            a = u * 7 + j * 0.63
            r = 140 * (1 - ((j / 10 + u * 0.5) % 1.0))
            E.circle(d, 540 + r * math.cos(a), 545 + 0.3 * r * math.sin(a), 8, fill=WATER)
        E.circle(d, 540, 560, 22, fill=E.CAV)
        E.label(d, "SIN OLOR", 540, 820, 50, E.WHITE)
        for j in range(4):
            ph = (u * 0.5 + j / 4) % 1.0
            E.circle(d, 220 + 640 * (j / 3), 1050 - 40 * ph, 18, fill=E.mix(GAS, E.BG2, 0.2 + 0.7 * ph))
        E.cross(d, 540, 1040, 50, E.HOT, 12)
    elif i == 1:  # under it, the pipe bends into a U
        sink(E, d)
        trap(E, d, 0.0)
        k = E.ease(t)
        E.label(d, "U", TX + TR, TBOT + 190 - 20 * k, 90, E.AMB)
        E.arrow(d, 760, 1060, TX + TR + 110, TBOT + 60, E.AMB, 8, 26)
        E.pill(d, "CURVA EN U", 800, 1110, 38)
    elif i == 2:  # when it empties, a little water stays in the bend
        sink(E, d)
        k = E.ease(t)
        trap(E, d, 0.55 * k)
        for j in range(4):
            ph = (u * 1.2 + j / 4) % 1.0
            if u < L * 0.5:
                E.circle(d, TX, TTOP + 300 * ph, 10, fill=WATER)
        E.pill(d, "SE QUEDA AGUA", 780, 1110, 38)
    elif i == 3:  # that water blocks the pipe completely
        sink(E, d)
        trap(E, d, 0.55)
        k = E.back_out(t)
        E.rrect(d, TX - 120, TBOT - 40, TX + 2 * TR + 120, TBOT + 180, 30, fill=None, outline=E.AMB, w=int(6 * max(0.1, k)))
        E.pill(d, "SELLO DE AGUA", 780, 1110, 38)
    elif i == 4:  # drain gases cannot get through it
        sink(E, d)
        xl, xr = trap(E, d, 0.55)
        gas_puffs(E, d, u, xr - 10, 980, TBOT - 260, n=6, block_x=xr - 10)
        E.cross(d, xr, TBOT - 120, 34, E.HOT, 10)
        E.label(d, "GASES CON MAL OLOR", 760, 620, 36, GAS)
        E.pill(d, "NO PASAN", 540, 1110, 40, bg=E.HOT)
    elif i == 5:  # each time the tap runs, the water is renewed
        sink(E, d)
        k = E.ease(t)
        trap(E, d, 0.55, E.mix(PIPE_D, WATER, k))
        for j in range(6):
            ph = (u * 1.4 + j / 6) % 1.0
            E.circle(d, TX, TTOP + 380 * ph, 10, fill=WATER)
        E.arrow(d, TX + 2 * TR + 60, TBOT - 120, TX + 2 * TR + 60, TBOT - 230, E.AMB, 8, 24)
        E.pill(d, "AGUA NUEVA", 780, 1110, 38)
    elif i == 6:  # unused for weeks, it evaporates and the smell comes back
        sink(E, d)
        k = E.ease(t)
        trap(E, d, 0.55 * (1 - k))
        for j in range(6):
            ph = (u * 0.5 + j / 6) % 1.0
            E.circle(d, TX + TR + (j - 3) * 30, TBOT - 60 - 200 * ph, 7, fill=E.mix(WATER, E.BG2, ph))
        gas_puffs(E, d, u, TX, 980, TBOT - 260, n=6, block_x=None if k > 0.8 else TX + 2 * TR - 10)
        E.pill(d, "SE EVAPORA", 300, 1110, 38, bg=E.COLD)
        if k > 0.8:
            E.label(d, "VUELVE EL OLOR", 700, 1110, 40, GAS)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.4), ("pop", s[3] + 0.5),
            ("zip", s[4] + 0.4, 0.8), ("whoosh", s[5] + 0.4, 0.6), ("whoosh", s[6] + 0.4, 0.6)]
