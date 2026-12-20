"""Video 154 — ¿Cómo gira un cubo de colores sin desarmarse?  (Temporada 2 · regla vigente: pregunta situada)
Science: inside the puzzle cube there is a core with three perpendicular axes. The six center pieces are attached to
the ends of those axes, so they can rotate in place but never change places. Edge and corner pieces have hidden
extensions (feet) on their inner faces that reach in toward the core and lock under the neighbouring pieces. The
shapes of the pieces themselves hold the cube together, so every layer can turn while all pieces keep each other in.
Sources: mzrg.com "Rubik's Cube Mechanics"; USC Illumin "A Simple Complexity"; zhaojeffrey "The Rubik's Cube".
Not claimed: brand or inventor, springs/screws (vary by model), number of combinations, grooves.
"""
import math

ID = "154"
TITLE = "¿Cómo gira un cubo de colores sin desarmarse?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué tu cubo de colores gira sin desarmarse?",
    "Por dentro tiene un núcleo con tres ejes en cruz.",
    "Las seis piezas del centro se sujetan a esos ejes.",
    "Por eso los centros solo giran en su lugar.",
    "Las aristas y las esquinas tienen patas escondidas hacia dentro.",
    "Esas patas quedan atrapadas bajo los centros y sus vecinas.",
    "Así cada capa gira, y todas las piezas se sostienen entre sí.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"cubo", "colores", "gira", "desarmarse", "núcleo", "ejes", "cruz", "seis", "piezas", "centro",
            "sujetan", "centros", "lugar", "aristas", "esquinas", "patas", "escondidas", "atrapadas", "vecinas",
            "capa", "sostienen"}

COLS = [(230, 60, 50), (40, 170, 80), (40, 110, 220), (250, 210, 40), (245, 245, 245), (250, 130, 30)]
PLASTIC = (40, 42, 50)
CORE = (120, 126, 140)


def face(E, d, x, y, cell, grid, top_shift=0.0):
    """3x3 face; grid is 3x3 colour indices; the top row slides horizontally by top_shift cells (wraps)."""
    E.rrect(d, x - 1.5 * cell - 14, y - 1.5 * cell - 14, x + 1.5 * cell + 14, y + 1.5 * cell + 14, 26, PLASTIC)
    for r in range(3):
        for c in range(3):
            cx = x + (c - 1) * cell
            col = COLS[grid[r][c]]
            if r == 0 and top_shift:
                # draw sliding row: shifted stickers clipped to face width
                continue
            E.rrect(d, cx - cell / 2 + 8, y + (r - 1) * cell - cell / 2 + 8, cx + cell / 2 - 8,
                    y + (r - 1) * cell + cell / 2 - 8, 16, col)
    if top_shift:
        row = grid[0] + [grid[1][0], grid[2][2], grid[1][2]]
        off = (top_shift % 3) * cell
        for j in range(6):
            cx = x - cell + j * cell - off
            x0, x1 = cx - cell / 2 + 8, cx + cell / 2 - 8
            lo, hi = x - 1.5 * cell + 8, x + 1.5 * cell - 8
            x0, x1 = max(x0, lo), min(x1, hi)
            if x1 - x0 > 6:
                E.rrect(d, x0, y - cell - cell / 2 + 8, x1, y - cell + cell / 2 - 8, 12, COLS[row[j % len(row)]])


GRID = [[0, 1, 2], [3, 4, 5], [2, 0, 1]]


def rot_square(E, d, x, y, half, ang, fill):
    pts = []
    for k in range(4):
        a = ang + math.pi / 4 + k * math.pi / 2
        pts.append((x + half * math.sqrt(2) * math.cos(a), y + half * math.sqrt(2) * math.sin(a)))
    E.poly(d, pts, fill=fill)


def core(E, d, x, y, s, u, ext=1.0, caps=0.0):
    """Core with three axes: drawn as a cross (x,y) plus a diagonal (depth)."""
    arms = [(1, 0), (-1, 0), (0, 1), (0, -1), (0.55, -0.45), (-0.55, 0.45)]
    for j, (ax, ay) in enumerate(arms):
        ex, ey = x + ax * 260 * s * ext, y + ay * 260 * s * ext
        E.line(d, [(x, y), (ex, ey)], CORE, int(26 * s))
        if caps > 0:
            k = max(0.0, min(1.0, caps * 6 - j))
            if k > 0:
                rot_square(E, d, ex, ey, 52 * s * k, 0.0, COLS[j])
    E.circle(d, x, y, 70 * s, fill=CORE)
    E.circle(d, x, y, 34 * s, fill=(90, 96, 110))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: top row of the cube already turning
        face(E, d, 540, 720, 190, GRID, top_shift=0.35 + u * 1.2)
        E.arrow(d, 760, 380, 320, 380, E.AMB, 12, 36)
        E.pill(d, "GIRA", 540, 1080, 42)
    elif i == 1:  # core with three axes
        k = E.ease(t)
        core(E, d, 540, 720, 1.0, u, ext=0.3 + 0.7 * k)
        E.label(d, "NÚCLEO", 540, 1100, 52, E.AMB)
        E.pill(d, "3 EJES", 840, 400, 38)
    elif i == 2:  # six centre pieces attached to the axes
        core(E, d, 540, 720, 1.0, u, caps=t)
        E.label(d, "6 CENTROS", 540, 1100, 52, E.AMB)
    elif i == 3:  # centres only rotate in place
        E.line(d, [(540, 1000), (540, 760)], CORE, 30)
        E.circle(d, 540, 1040, 60, fill=CORE)
        rot_square(E, d, 540, 640, 150, u * 1.6, COLS[0])
        E.arrow(d, 760, 520, 760, 760, E.AMB, 10, 30)
        E.pill(d, "GIRA EN SU LUGAR", 540, 380, 40)
    elif i == 4:  # edge and corner pieces have hidden feet pointing inward
        k = E.back_out(t)
        # edge piece (side view): outer block + foot reaching down toward the core
        E.rrect(d, 200, 520, 500, 700, 24, PLASTIC)
        E.rrect(d, 215, 535, 485, 600, 14, COLS[1])
        E.rrect(d, 300, 700, 400, 700 + 260 * k, 20, (90, 92, 104))
        E.rrect(d, 270, 700 + 220 * k, 430, 700 + 290 * k, 20, (90, 92, 104))
        E.label(d, "ARISTA", 350, 460, 40, E.SIL)
        # corner piece
        E.rrect(d, 600, 520, 880, 700, 24, PLASTIC)
        E.rrect(d, 615, 535, 865, 600, 14, COLS[3])
        E.rrect(d, 700, 700, 790, 700 + 240 * k, 20, (90, 92, 104))
        E.rrect(d, 670, 700 + 200 * k, 820, 700 + 270 * k, 20, (90, 92, 104))
        E.label(d, "ESQUINA", 740, 460, 40, E.SIL)
        E.pill(d, "PATAS", 540, 1110, 40)
    elif i == 5:  # feet trapped under centre caps and neighbours (cross-section)
        k = E.ease(t)
        E.circle(d, 540, 1040, 80, fill=CORE)
        E.line(d, [(540, 1000), (540, 640)], CORE, 30)
        E.rrect(d, 420, 560, 660, 660, 20, PLASTIC)    # centre cap with flange
        E.rrect(d, 430, 570, 650, 610, 12, COLS[0])
        for side in (-1, 1):
            off = side * (40 + 220 * (1 - k))
            bx = 540 + side * 260 + off
            E.rrect(d, bx - 110, 560, bx + 110, 660, 20, PLASTIC)
            E.rrect(d, bx - 100, 570, bx + 100, 610, 12, COLS[2] if side < 0 else COLS[3])
            fx = bx - side * 80
            E.rrect(d, fx - 25, 655, fx + 25, 750, 12, (90, 92, 104))
            tx = fx - side * 140
            E.rrect(d, min(fx, tx) - 25, 700, max(fx, tx) + 25, 750, 14, (90, 92, 104))
        E.pill(d, "PATA", 300, 860, 32)
        E.arrow(d, 300, 820, 380, 760, E.AMB, 6, 20)
        E.label(d, "ATRAPADAS", 540, 1150, 48, E.AMB)
    elif i == 6:  # every layer turns, pieces hold each other
        face(E, d, 540, 700, 180, GRID, top_shift=u * 1.0)
        E.arrow(d, 320, 1000, 760, 1000, E.AMB, 10, 30)
        E.label(d, "SE SOSTIENEN", 540, 1110, 48, E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.2), ("whoosh", s[1] + 0.3, 0.6), ("pop", s[2] + 0.5), ("click", s[3] + 0.4),
            ("pop", s[4] + 0.6), ("click", s[5] + 0.6), ("whoosh", s[6] + 0.3, 0.6)]
