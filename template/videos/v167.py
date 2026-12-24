"""Video 167 — ¿Cómo limpia el agua un filtro de carbón?  (Temporada 2 · regla vigente: pregunta situada)
Science: activated carbon is processed to have many small pores and therefore a very high internal surface area.
It works by adsorption: as water flows through, many contaminants are attracted to and held on the surface of the
carbon or trapped in its pores. It removes unwanted tastes and odours, chlorine and some organic chemicals. It does
not remove bacteria and viruses or hard-water minerals (calcium, magnesium). When the adsorption sites are full the
carbon is saturated and must be replaced.
Sources: University of Nebraska–Lincoln Extension G1489; UMass Amherst fact sheet "Activated Carbon Treatment".
Not claimed: surface area figures, filter lifetime, heavy metals.
"""
import math

ID = "167"
TITLE = "¿Cómo limpia el agua un filtro de carbón?"
LANG = "es-419"
LINES = [
    "¿Por qué el agua sabe mejor después de pasar por el filtro?",
    "Dentro del filtro hay carbón activado, lleno de poros diminutos.",
    "Esos poros le dan muchísima superficie por dentro.",
    "Al pasar el agua, muchas sustancias se pegan a esa superficie.",
    "Así quita el cloro y lo que da mal olor y sabor.",
    "Pero no elimina bacterias ni los minerales del agua dura.",
    "Cuando sus poros se llenan, hay que cambiar el filtro.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"agua", "sabe", "mejor", "filtro", "carbón", "activado", "poros", "diminutos", "superficie", "sustancias",
            "pegan", "cloro", "olor", "sabor", "bacterias", "minerales", "dura", "llenan", "cambiar"}

WATER = (70, 150, 230)
CARBON = (45, 45, 50)
DIRT = (190, 150, 60)


def cartridge(E, d, u, x0=360, x1=720, y0=380, y1=1000, fill=1.0):
    E.rrect(d, x0, y0, x1, y1, 40, (200, 210, 225), outline=E.WHITE, w=4)
    E.rrect(d, x0 + 20, y0 + 120, x1 - 20, y1 - 60, 24, CARBON)
    for j in range(40):
        gx = x0 + 50 + (j * 53) % (x1 - x0 - 100)
        gy = y0 + 150 + (j * 37) % (y1 - y0 - 240)
        E.circle(d, gx, gy, 14, fill=(70, 70, 78))
    for j in range(6):  # water above, drops falling in and out
        ph = (u * 0.9 + j / 6) % 1.0
        E.circle(d, x0 + 60 + j * 50, y0 - 120 + 220 * ph, 12, fill=WATER)
        E.circle(d, 540 + 20 * math.sin(j), y1 + 10 + 170 * ph, 12, fill=WATER)


def granule(E, d, cx=540, cy=760, r=300, filled=0.0):
    E.circle(d, cx, cy, r, fill=CARBON, outline=E.MUTED, w=4)
    for k in range(18):
        a = k * 2.399
        rr = r * 0.85 * math.sqrt((k + 1) / 18)
        px, py = cx + rr * math.cos(a), cy + rr * math.sin(a)
        E.circle(d, px, py, 26, fill=(15, 15, 20))
        if k / 18 < filled:
            E.circle(d, px, py, 16, fill=DIRT)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: water dripping through the filter
        cartridge(E, d, u + 0.4)
        E.label(d, "AGUA", 860, 400, 44, WATER)
    elif i == 1:  # activated carbon full of tiny pores
        cartridge(E, d, u, x0=120, x1=420, y0=420, y1=1000)
        k = E.ease(t)
        E.line(d, [(420, 700), (600, 760)], E.MUTED, 4)
        granule(E, d, 780, 760, 60 + 200 * k)
        E.label(d, "CARBÓN ACTIVADO", 540, 340, 44, E.AMB)
        if t > 0.5:
            E.label(d, "POROS", 780, 1100, 40, E.WHITE)
    elif i == 2:  # pores give a huge internal surface
        granule(E, d)
        k = E.ease(t)
        for j in range(6):
            a = j * 1.05
            pts = []
            for s in range(int(30 * k) + 2):
                rr = 40 + s * 8
                pts.append((540 + rr * math.cos(a + s * 0.25), 760 + rr * math.sin(a + s * 0.25)))
            E.line(d, pts, E.AMB, 6)
        E.label(d, "MUCHA SUPERFICIE", 540, 360, 46, E.AMB)
    elif i == 3:  # substances stick to that surface as water passes
        E.rrect(d, 120, 420, 960, 1100, 30, (20, 40, 70))
        E.rrect(d, 120, 980, 960, 1100, 0, CARBON)
        E.label(d, "SUPERFICIE DEL CARBÓN", 540, 1040, 36, E.WHITE)
        for j in range(9):
            x = 160 + (j * 97 + u * 220) % 760
            E.circle(d, x, 520 + (j * 41) % 200, 14, fill=WATER)
        for j in range(6):
            sx = 200 + j * 130
            f = min(1.0, max(0.0, t * 1.6 - j * 0.12))
            E.circle(d, sx, 470 + (965 - 470) * E.ease(f), 18, fill=DIRT)
        E.arrow(d, 900, 620, 900, 900, DIRT, 6, 22)
        E.label(d, "SE PEGAN", 540, 360, 46, DIRT)
    elif i == 4:  # removes chlorine, bad smell and taste
        granule(E, d, filled=E.ease(t))
        E.label(d, "CLORO", 230, 420, 40, DIRT)
        E.label(d, "OLOR", 850, 420, 40, DIRT)
        E.label(d, "SABOR", 540, 1130, 40, DIRT)
    elif i == 5:  # does not remove bacteria or hard-water minerals: they pass through
        cartridge(E, d, u, x0=360, x1=720, y0=440, y1=1000)
        for j in range(3):
            ph = (u * 0.5 + j / 3) % 1.0
            y = 380 + 780 * ph
            E.rrect(d, 440, y - 18, 500, y + 18, 18, (120, 200, 90))
            E.circle(d, 620, y, 16, fill=E.WHITE)
        E.label(d, "BACTERIAS", 190, 720, 36, (120, 200, 90))
        E.label(d, "MINERALES", 890, 720, 36, E.WHITE)
        if t > 0.3:
            E.pill(d, "PASAN", 540, 330, 44, bg=E.HOT)
    elif i == 6:  # pores fill up, change the filter
        granule(E, d, 300, 720, 220, filled=1.0)
        E.label(d, "LLENO", 300, 1000, 42, E.HOT)
        k = E.ease(t)
        E.rrect(d, 650, 420, 930, 1000, 34, (200, 210, 225), outline=E.WHITE, w=4)
        E.rrect(d, 670, 540, 910, 940, 20, CARBON)
        E.arrow(d, 480, 720, 480 + 140 * k, 720, E.AMB, 8, 26)
        if t > 0.4:
            E.pill(d, "CAMBIAR FILTRO", 540, 1110, 42)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.6), ("pop", s[2] + 0.6), ("click", s[3] + 0.6),
            ("pop", s[4] + 0.6), ("click", s[5] + 0.8), ("pop", s[6] + 0.8)]
