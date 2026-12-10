"""Video 124 — ¿Cómo acerca la imagen un zoom óptico?  (Temporada 2 · regla vigente: pregunta situada)
Science: an optical zoom lens contains several groups of lens elements that slide forward and back inside the barrel.
Moving them changes the focal length of the lens. A longer focal length gives a narrower angle of view, so a distant
subject fills more of the sensor and looks bigger. Digital zoom instead crops the image and enlarges the crop;
optical zoom does not crop.
Sources: TechRadar "Optical zoom vs digital zoom"; Adorama "Optical Zoom vs Digital Zoom".
Not claimed: identical quality at every zoom, magnification figures, motor-driven zoom, phone zoom modules.
"""
import math

ID = "124"
TITLE = "¿Cómo acerca la imagen un zoom óptico?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué la cámara acerca lo lejano sin que tú te muevas?",
    "Dentro del objetivo hay varios grupos de lentes.",
    "Al hacer zoom, esos lentes se deslizan dentro del tubo.",
    "Así cambia la distancia focal del objetivo.",
    "Con más distancia focal, el ángulo de visión se hace más estrecho.",
    "Entonces lo lejano ocupa más espacio en el sensor.",
    "A diferencia del zoom digital, no recorta la imagen.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"cámara", "acerca", "lejano", "objetivo", "grupos", "lentes", "zoom", "deslizan", "tubo", "distancia",
            "focal", "ángulo", "visión", "estrecho", "sensor", "digital", "recorta", "imagen"}

BODY = (50, 62, 90)
BARREL = (70, 82, 112)
GLASS = (150, 205, 245)
SKY = (110, 170, 225)
GRASS = (70, 150, 90)
TREE = (40, 120, 70)
TRUNK = (110, 75, 45)


def tree(E, d, x, y, s):
    """Tree whose trunk base is at (x, y); s = scale."""
    E.rrect(d, x - 10 * s, y - 70 * s, x + 10 * s, y, 4 * s, fill=TRUNK)
    E.circle(d, x, y - 95 * s, 48 * s, fill=TREE)


def screen(E, d, x0, y0, x1, y1, z):
    """Camera screen showing a distant tree; z = magnification (1 = wide)."""
    E.rrect(d, x0, y0, x1, y1, 16, fill=SKY)
    cx, cy = (x0 + x1) / 2, y1 - 20
    gh = min(y1 - y0 - 10, 50 * z)
    E.rrect(d, x0, y1 - gh, x1, y1, 16, fill=GRASS)
    s = 0.55 * z
    if 150 * s < (y1 - y0):
        tree(E, d, cx, cy, s)
    else:
        tree(E, d, cx, y1 - 10, (y1 - y0 - 30) / 150)


def lens_barrel(E, d, ext, hl=False, groups=None):
    """Side cross-section of a zoom lens. ext in [0,1] = how far it is zoomed."""
    x0, y0, y1 = 140, 560, 860
    xb = 560 + 260 * ext
    E.rrect(d, 60, 470, 240, 950, 30, fill=BODY)               # camera body
    E.rrect(d, 200, 620, 230, 800, 4, fill=E.AMB if hl == "sensor" else (90, 100, 130))  # sensor
    E.rrect(d, 240, y0, xb, y1, 20, fill=BARREL)
    E.rrect(d, 240, y0 + 20, xb - 10, y1 - 20, 14, fill=(30, 40, 62))
    pos = groups if groups is not None else [300 + 120 * ext, 420 + 230 * ext, xb - 60]
    for k, gx in enumerate(pos):
        col = E.AMB if hl == "groups" else GLASS
        E.poly(d, [(gx, 600), (gx + 18, 640), (gx + 18, 780), (gx, 820), (gx - 18, 780), (gx - 18, 640)], fill=col)
    return xb, pos


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: zoom running, the distant tree grows on the screen
        k = 0.5 - 0.5 * math.cos(min(1.0, (u + 0.4) / 3.0) * math.pi)
        z = 1 + 2.2 * k
        E.rrect(d, 120, 320, 960, 860, 40, fill=BODY)
        screen(E, d, 170, 360, 910, 820, z)
        E.rrect(d, 240, 950, 840, 970, 10, fill=(90, 100, 130))
        E.circle(d, 240 + 600 * k, 960, 30, fill=E.AMB)
        E.label(d, "-", 200, 958, 50, E.WHITE)
        E.label(d, "+", 885, 958, 50, E.WHITE)
        E.pill(d, "ZOOM", 540, 1080, 40)
    elif i == 1:  # several groups of lenses inside
        lens_barrel(E, d, 0.0, hl="groups")
        E.pill(d, "GRUPOS DE LENTES", 540, 1120, 36)
    elif i == 2:  # they slide inside the tube
        ext = E.ease(t)
        xb, pos = lens_barrel(E, d, ext, hl="groups")
        for gx in pos[:2]:
            E.arrow(d, gx - 40, 900, gx + 60, 900, E.AMB, 7, 24)
        E.pill(d, "SE DESLIZAN", 540, 1120, 36)
    elif i == 3:  # focal length changes
        ext = 0.5 + 0.5 * math.sin(u * 2.0)
        xb, pos = lens_barrel(E, d, ext)
        E.line(d, [(215, 420), (215, 460)], E.AMB, 6)
        E.line(d, [(pos[1], 420), (pos[1], 460)], E.AMB, 6)
        E.line(d, [(215, 440), (pos[1], 440)], E.AMB, 6)
        E.pill(d, "DISTANCIA FOCAL", 540, 1120, 36)
    elif i == 4:  # longer focal length -> narrower angle of view
        a = math.radians(lerp_deg(32, 9, E.ease(t)))
        ox, oy = 180, 760
        for sgn in (-1, 1):
            E.line(d, [(ox, oy), (ox + 860 * math.cos(a), oy + sgn * 860 * math.sin(a))], E.AMB, 6)
        E.rrect(d, 80, 700, 200, 820, 20, fill=BODY)
        E.label(d, "ÁNGULO DE VISIÓN", 600, 400, 46, E.AMB)
        E.pill(d, "MÁS ESTRECHO", 540, 1120, 36)
    elif i == 5:  # distant subject fills more of the sensor
        z = 1 + 2.0 * E.ease(t)
        E.rrect(d, 200, 360, 880, 1000, 20, fill=(90, 100, 130))
        screen(E, d, 230, 390, 850, 970, z)
        E.pill(d, "SENSOR", 540, 1120, 36)
    elif i == 6:  # unlike digital zoom, no crop
        E.label(d, "DIGITAL", 290, 340, 42, E.WHITE)
        E.label(d, "ÓPTICO", 790, 340, 42, E.AMB)
        # digital: the same zoomed view, but blocky (cropped and enlarged pixels)
        for r in range(15):
            for c in range(12):
                x, y = 80 + 35 * (c + 0.5), 400 + 40 * (r + 0.5)
                col = SKY
                if y > 850: col = GRASS
                if (r + c) % 2 and col == SKY: col = (100, 160, 215)
                if abs(x - 290) < 18 and 865 < y < 980: col = TRUNK
                if (x - 290) ** 2 + (y - 823) ** 2 < 85 ** 2: col = TREE
                E.rrect(d, 80 + 35 * c, 400 + 40 * r, 80 + 35 * (c + 1), 400 + 40 * (r + 1), 0, fill=col)
        E.cross(d, 160, 470, 36)
        # optical: sharp
        screen(E, d, 580, 400, 1000, 1000, 3.0)
        E.pill(d, "NO RECORTA", 540, 1120, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def lerp_deg(a, b, t):
    return a + (b - a) * t


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.2, 0.8), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.4, 0.6), ("click", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("pop", s[5] + 0.6), ("click", s[6] + 0.5)]
