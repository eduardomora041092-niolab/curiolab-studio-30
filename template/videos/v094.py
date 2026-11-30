"""Video 094 — ¿Cómo agranda la imagen un proyector?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: inside the projector a very bright lamp lights a tiny image (an LCD panel or a mirror chip). The projection
lens is a converging lens: the rays coming from each point of the small image are bent so that they cross and then
spread apart, forming a large real image on the wall. Because the rays cross, the real image is inverted, so the small
image is placed upside down inside. The farther the wall, the more the rays spread and the bigger the picture. Moving
the lens slightly changes the distance where the rays meet, which is how the picture is focused.
Not claimed: specific magnifications, focal lengths, lumens or chip sizes.
"""
import math

ID = "094"
TITLE = "¿Cómo agranda la imagen un proyector?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona un proyector?",
    "Adentro, una lámpara muy brillante ilumina una imagen diminuta.",
    "La luz sale de esa imagen y llega a una lente.",
    "La lente desvía los rayos y los hace cruzarse en un punto.",
    "Como se cruzan, la imagen de adentro va de cabeza para salir derecha.",
    "Después del cruce, los rayos se separan cada vez más.",
    "Por eso, cuanto más lejos está la pared, más grande se ve la imagen.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"proyector", "lámpara", "brillante", "imagen", "diminuta", "luz", "lente", "rayos", "cruzarse",
            "cruzan", "cabeza", "derecha", "separan", "lejos", "pared", "grande"}

BOX = (70, 84, 112)
LAMP = (255, 236, 150)
BEAM = (255, 220, 120)
LENS = (140, 200, 255)
WALL = (210, 205, 190)


def projector(E, d, x, y, w=300, h=170):
    E.rrect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 24, BOX)
    E.circle(d, x + w / 2, y, h * 0.36, fill=(40, 54, 84), outline=LENS, w=6)


def lens(E, d, x, y, h):
    E.poly(d, [(x, y - h / 2), (x + 26, y), (x, y + h / 2), (x - 26, y)], fill=LENS)


def mini_picture(E, d, x, y, s, flip=False):
    """Tiny picture: a house (square + roof) so 'upside down' is visible."""
    sg = -1 if flip else 1
    E.rrect(d, x - 30 * s, y - (0 if not flip else 40 * s), x + 30 * s, y + (40 * s if not flip else 0), 4, (110, 200, 140))
    E.poly(d, [(x - 40 * s, y), (x + 40 * s, y), (x, y - sg * 40 * s)], fill=(238, 84, 54))


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: beam already shooting out, picture growing on the wall
        p = E.ease(min(1.0, 0.25 + u / 1.2))
        projector(E, d, 230, 720)
        E.rrect(d, 900, 360, 960, 1080, 8, WALL)
        E.poly(d, [(330, 690), (330, 750), (900, 720 + 320 * p), (900, 720 - 320 * p)], fill=(90, 82, 50))
        mini_picture(E, d, 870, 740, 2.4 * p + 0.3)
        E.label(d, "PROYECTOR", 230, 880, 40, color=E.MUTED)
    elif i == 1:  # bright lamp lights a tiny image
        E.rrect(d, 140, 460, 940, 980, 40, BOX)
        k = 0.85 + 0.15 * math.sin(u * 8)
        E.circle(d, 300, 720, 80 * k, fill=LAMP)
        for a in (-0.35, 0, 0.35):
            E.arrow(d, 390, 720 + a * 120, 560, 720 + a * 120, BEAM, 8, 26)
        E.rrect(d, 600, 660, 680, 780, 6, (40, 54, 84), outline=E.WHITE, w=3)
        mini_picture(E, d, 640, 720, 0.7, flip=True)
        E.label(d, "LÁMPARA", 300, 870, 40, color=LAMP)
        E.label(d, "IMAGEN DIMINUTA", 640, 880, 40, color=E.WHITE)
    elif i == 2:  # light leaves the image and reaches a lens
        E.rrect(d, 200, 660, 260, 780, 6, (40, 54, 84), outline=E.WHITE, w=3)
        mini_picture(E, d, 230, 720, 0.6, flip=True)
        lens(E, d, 640, 720, 360)
        f = (u * 0.9) % 1.0
        for y0 in (680, 760):
            for yl in (590, 720, 850):
                x = 260 + 380 * f; y = y0 + (yl - y0) * f
                E.line(d, [(260, y0), (x, y)], BEAM, 4)
        E.label(d, "LENTE", 640, 960, 46, color=LENS)
    elif i == 3:  # the lens bends the rays so they cross at a point
        lens(E, d, 360, 720, 400)
        p = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        cx = 620
        for yl in (540, 630, 720, 810, 900):
            E.line(d, [(120, yl), (360, yl)], BEAM, 5)
            E.line(d, [(360, yl), (360 + (cx - 360) * p, yl + (720 - yl) * p)], BEAM, 5)
        if p > 0.95:
            E.circle(d, cx, 720, 18, fill=E.AMB)
            E.label(d, "CRUCE", cx, 640, 44, color=E.AMB)
    elif i == 4:  # because rays cross, the inside image is upside down so the wall picture is upright
        E.rrect(d, 120, 660, 200, 780, 6, (40, 54, 84), outline=E.WHITE, w=3)
        mini_picture(E, d, 160, 720, 0.7, flip=True)
        lens(E, d, 400, 720, 300)
        E.line(d, [(160, 690), (400, 650), (980, 1000)], BEAM, 4)
        E.line(d, [(160, 750), (400, 790), (980, 440)], BEAM, 4)
        mini_picture(E, d, 880, 740, 2.6)
        E.label(d, "DE CABEZA", 160, 560, 38, color=E.HOT)
        E.label(d, "DERECHA", 880, 1100, 44, color=(110, 200, 140))
    elif i == 5:  # after crossing, rays spread more and more
        lens(E, d, 220, 720, 300)
        cx = 400; p = E.ease(min(1.0, u / max(0.8, L * 0.7)))
        x1 = cx + 560 * p
        for yl, ye in ((600, 1100), (840, 340)):
            E.line(d, [(220, yl), (cx, 720)], BEAM, 5)
            E.line(d, [(cx, 720), (cx + (x1 - cx), 720 + (ye - 720) * p)], BEAM, 5)
        E.label(d, "SE SEPARAN", 700, 1150, 44, color=E.AMB)
    elif i == 6:  # farther wall, bigger picture
        # top: wall close -> small picture
        projector(E, d, 150, 450, 180, 110)
        E.poly(d, [(240, 435), (240, 465), (480, 540), (480, 360)], fill=(90, 82, 50))
        E.rrect(d, 480, 340, 500, 560, 6, WALL)
        mini_picture(E, d, 460, 460, 1.0)
        E.label(d, "CERCA: PEQUEÑA", 760, 450, 40, color=E.MUTED)
        # bottom: wall far -> big picture
        p = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        x1 = 500 + 460 * p
        projector(E, d, 150, 880, 180, 110)
        E.poly(d, [(240, 865), (240, 895), (x1, 880 + 260 * p + 90), (x1, 880 - 260 * p - 90)], fill=(90, 82, 50))
        E.rrect(d, x1, 880 - 260 * p - 110, x1 + 20, 880 + 260 * p + 110, 6, WALL)
        mini_picture(E, d, x1 - 30, 900, 1.0 + 1.6 * p)
        E.label(d, "LEJOS: MÁS GRANDE", 540, 1170, 40, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.8), ("click", s[1] + 0.5), ("pop", s[2] + 0.6), ("whoosh", s[3] + 0.5, 0.6),
            ("pop", s[4] + 0.6), ("whoosh", s[5] + 0.4, 0.6), ("pop", s[6] + 0.6)]
