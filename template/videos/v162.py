"""Video 162 — ¿Por qué el diamante es tan duro?  (Temporada 2 · regla vigente: pregunta situada)
Science: diamond is pure carbon, like the graphite in a pencil. In diamond each carbon atom is joined to four neighbours
by strong covalent bonds (shared electron pairs) arranged as a tetrahedron, and these bonds extend in all three
directions as one continuous network with no weak layers. To scratch or deform diamond many of these strong bonds would
have to break at once, so it is extremely hard: it is 10, the top of the Mohs hardness scale, and it scratches glass.
Sources: University of Oxford VR Chemistry "Electron sharing and covalent bonds — diamond"; CSB/SJU "Structure in
Chemistry: network solids — diamond".
Not claimed: indestructibility (diamond is brittle), absolute hardness values, formation pressures or temperatures.
"""
import math

ID = "162"
TITLE = "¿Por qué el diamante es tan duro?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué un diamante puede rayar el vidrio sin rayarse?",
    "Está hecho solo de carbono, el mismo elemento que el grafito de un lápiz.",
    "Pero en el diamante, cada átomo se une con cuatro vecinos.",
    "Esas uniones comparten electrones y son muy fuertes.",
    "Forman una red que se extiende en tres dimensiones, sin capas débiles.",
    "Para rayarlo habría que romper muchos enlaces a la vez.",
    "Por eso ocupa el número diez en la escala de dureza.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"diamante", "rayar", "vidrio", "rayarse", "carbono", "grafito", "lápiz", "átomo", "cuatro", "vecinos",
            "uniones", "electrones", "fuertes", "red", "tres", "dimensiones", "capas", "débiles", "romper", "enlaces",
            "diez", "escala", "dureza"}

GEM = (170, 225, 250)
GEM_D = (90, 160, 210)
GLASS = (120, 170, 210)
ATOM = (80, 86, 100)
BOND = (210, 220, 235)

# diamond cubic unit cell (atoms inside [0,1]^3)
_BASE = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]
_PTS = set()
for bx, by, bz in _BASE:
    for off in ((0, 0, 0), (.25, .25, .25)):
        for ix in (0, 1):
            for iy in (0, 1):
                for iz in (0, 1):
                    p = (bx + off[0] + ix, by + off[1] + iy, bz + off[2] + iz)
                    if all(-1e-6 <= c <= 1 + 1e-6 for c in p):
                        _PTS.add(tuple(round(c, 3) for c in p))
LAT = sorted(_PTS)
BONDS = [(a, b) for a in range(len(LAT)) for b in range(a + 1, len(LAT))
         if abs(math.dist(LAT[a], LAT[b]) - math.sqrt(3) / 4) < 0.01]
_USED = sorted({k for ab in BONDS for k in ab})
_MAP = {old: new for new, old in enumerate(_USED)}
LAT = [LAT[k] for k in _USED]
BONDS = [(_MAP[a], _MAP[b]) for a, b in BONDS]


def gem(E, d, x, y, s):
    top = [(x - 120 * s, y - 40 * s), (x - 70 * s, y - 100 * s), (x + 70 * s, y - 100 * s), (x + 120 * s, y - 40 * s)]
    E.poly(d, top, fill=GEM)
    E.poly(d, [(x - 120 * s, y - 40 * s), (x + 120 * s, y - 40 * s), (x, y + 140 * s)], fill=GEM_D)
    E.line(d, [(x - 120 * s, y - 40 * s), (x + 120 * s, y - 40 * s)], (230, 245, 255), 4)
    E.line(d, [(x - 40 * s, y - 40 * s), (x, y + 140 * s), (x + 40 * s, y - 40 * s)], (230, 245, 255), 3)


def lattice(E, d, cx, cy, size, ang, tilt=0.35, hot=None):
    def proj(p):
        x, y, z = p[0] - .5, p[1] - .5, p[2] - .5
        x, z = x * math.cos(ang) - z * math.sin(ang), x * math.sin(ang) + z * math.cos(ang)
        y, z = y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)
        return cx + x * size, cy + y * size, z
    P = [proj(p) for p in LAT]
    for n, (a, b) in enumerate(BONDS):
        col = E.HOT if hot is not None and n % 2 == 0 and hot > 0.3 else BOND
        E.line(d, [(P[a][0], P[a][1]), (P[b][0], P[b][1])], col, 8)
    for x, y, z in sorted(P, key=lambda q: q[2]):
        E.circle(d, x, y, 22, fill=E.mix(ATOM, (150, 158, 175), 0.5 + 0.5 * max(-1, min(1, z))), outline=(20, 26, 40), w=2)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: diamond tip scratching a glass pane
        E.poly(d, [(140, 760), (940, 760), (1000, 1060), (80, 1060)], fill=(40, 70, 100), outline=GLASS, w=4)
        ph = (u * 0.35) % 1.0
        x = 220 + 640 * ph
        E.line(d, [(200, 900), (x, 900)], (240, 248, 255), 6)
        for k in range(int(ph * 10)):
            xx = 210 + k * 64
            E.line(d, [(xx, 890), (xx + 14, 878)], (240, 248, 255), 3)
        gem(E, d, x, 760, 1.1)
        E.label(d, "VIDRIO", 540, 1120, 46, GLASS)
        E.label(d, "DIAMANTE", x, 560, 44, GEM)
    elif i == 1:  # same element as pencil graphite: carbon
        gem(E, d, 300, 620, 1.2)
        E.poly(d, [(700, 420), (790, 420), (790, 860), (745, 950), (700, 860)], fill=(230, 180, 70))
        E.poly(d, [(700, 860), (790, 860), (745, 950)], fill=(230, 200, 160))
        E.poly(d, [(728, 916), (762, 916), (745, 950)], fill=(60, 60, 66))
        k = E.back_out(t * 1.5)
        for xx in (300, 745):
            E.circle(d, xx, 1060, 60 * max(0.05, min(1.2, k)), fill=ATOM, outline=E.AMB, w=4)
            if k > 0.5:
                E.label(d, "C", xx, 1060, 56, E.WHITE)
        E.label(d, "GRAFITO", 745, 360, 42, E.MUTED)
        E.pill(d, "CARBONO", 540, 1150, 38)
    elif i == 2:  # each atom bonds to four neighbours (tetrahedral)
        cx, cy = 540, 720
        dirs = [(0, -1, 0), (0.94, 0.33, 0), (-0.47, 0.33, 0.82), (-0.47, 0.33, -0.82)]
        ang = u * 0.8
        k = E.ease(t)
        pts = []
        for (x, y, z) in dirs:
            xr = x * math.cos(ang) - z * math.sin(ang)
            zr = x * math.sin(ang) + z * math.cos(ang)
            pts.append((cx + 300 * xr * k, cy + 300 * y * k, zr))
        for px, py, z in pts:
            E.line(d, [(cx, cy), (px, py)], BOND, 12)
        for px, py, z in sorted(pts, key=lambda q: q[2]):
            E.circle(d, px, py, 50, fill=ATOM, outline=E.COLD, w=4)
        E.circle(d, cx, cy, 62, fill=ATOM, outline=E.AMB, w=6)
        E.label(d, "C", cx, cy, 56, E.WHITE)
        E.pill(d, "4 VECINOS", 540, 1130, 40)
    elif i == 3:  # shared electron pair = strong bond
        E.line(d, [(300, 720), (780, 720)], BOND, 14)
        E.circle(d, 300, 720, 110, fill=ATOM, outline=E.AMB, w=6)
        E.circle(d, 780, 720, 110, fill=ATOM, outline=E.AMB, w=6)
        E.label(d, "C", 300, 720, 70, E.WHITE)
        E.label(d, "C", 780, 720, 70, E.WHITE)
        for sg in (-1, 1):
            E.circle(d, 540 + 30 * math.sin(u * 5), 720 + sg * 34, 20, fill=E.COLD)
        E.label(d, "ELECTRONES COMPARTIDOS", 540, 500, 42, E.COLD)
        E.pill(d, "ENLACE FUERTE", 540, 960, 42)
    elif i == 4:  # 3D network, no weak layers
        lattice(E, d, 540, 760, 500, u * 0.6)
        E.label(d, "RED EN 3D", 540, 340, 48, E.AMB)
        E.pill(d, "SIN CAPAS DÉBILES", 540, 1130, 38)
    elif i == 5:  # to scratch it, many bonds must break at once
        k = E.ease(t)
        lattice(E, d, 540, 800, 460, 0.6, hot=k)
        tip_y = 300 + 160 * k
        E.poly(d, [(500, tip_y - 60), (580, tip_y - 60), (540, tip_y + 40)], fill=(200, 205, 215))
        E.arrow(d, 540, tip_y - 150, 540, tip_y - 70, E.AMB, 10, 30)
        if k > 0.4:
            E.label(d, "MUCHOS ENLACES", 540, 1150, 42, E.HOT)
    elif i == 6:  # 10 on the Mohs hardness scale
        x0, x1, y = 130, 950, 760
        E.line(d, [(x0, y), (x1, y)], (70, 82, 104), 18)
        for n in range(1, 11):
            xx = x0 + (x1 - x0) * (n - 1) / 9
            E.circle(d, xx, y, 16, fill=E.AMB if n == 10 else (120, 130, 150))
            E.label(d, str(n), xx, y + 70, 40, E.WHITE)
        k = E.ease(t)
        mx = x0 + (x1 - x0) * k
        gem(E, d, mx, 560, 0.7)
        E.label(d, "ESCALA DE DUREZA", 540, 340, 44, E.MUTED)
        if k > 0.9:
            E.pill(d, "DIEZ", x1 - 40, 1000, 44)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.3, 0.8), ("pop", s[1] + 0.5), ("click", s[2] + 0.6), ("pop", s[3] + 0.6),
            ("whoosh", s[4] + 0.4, 0.6), ("click", s[5] + 0.8), ("pop", s[6] + 1.0)]
