"""Video 101 — ¿Cómo enfoca la cámara del celular?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: the lens gathers the light leaving each point of the scene and makes it converge on one point of the sensor. If
that convergence happens before or after the sensor, each point becomes a small patch and the picture is blurred. In most
phones a tiny voice coil motor (a coil next to a magnet) moves the lens back and forth. Contrast-detection autofocus looks
for the lens position where the edges in the image have the most contrast (look sharpest) and stops the lens there; that
back-and-forth is the brief blur you see while the camera focuses.
Sources: Analog Devices "Lens drivers focus on performance in high-resolution camera modules"; Herrmann et al.
"Learning to Autofocus" (arXiv 2004.12260).
Not claimed: distances in micrometres, focus times, phase-detection or laser autofocus (they also exist; simplified to
contrast), specific phone models.
"""
import math

ID = "101"
TITLE = "¿Cómo enfoca la cámara del celular?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué la foto del celular se ve borrosa y luego nítida?",
    "La lente junta la luz de cada punto en el sensor.",
    "Si se juntan antes o después, el punto sale borroso.",
    "Un pequeño imán con bobina mueve la lente adelante y atrás.",
    "El celular busca dónde los bordes se ven más marcados.",
    "Ahí la lente se detiene: la imagen queda nítida.",
    "Ese ir y venir es el borroso que ves.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"foto", "celular", "borrosa", "nítida", "lente", "luz", "punto", "sensor", "borroso", "imán", "bobina",
            "bordes", "marcados", "detiene", "venir"}

PHONE = (40, 46, 60)
SCREEN = (120, 190, 235)
FLOWER = (255, 120, 160)
STEM = (90, 190, 110)
LENS = (150, 210, 255)
SENSOR = (120, 220, 140)
RAY = (255, 214, 90)
COIL = (210, 140, 70)
MAG_N = (238, 84, 54)
MAG_S = (90, 140, 230)


def blob(E, d, x, y, r, col, blur, bg):
    """Fake blur: soft halo rings that fade into the background colour."""
    if blur > 0.02:
        n = 6
        for k in range(n, 0, -1):
            rr = r + blur * 40 * k / n
            E.circle(d, x, y, rr, fill=E.mix(bg, col, 0.35 + 0.65 * (1 - k / n) * (1 - blur * 0.5)))
    E.circle(d, x, y, r * (1 - 0.3 * blur), fill=E.mix(bg, col, 1 - 0.45 * blur))


def phone_view(E, d, cx, cy, blur, s=1.0):
    w, h = 420 * s, 780 * s
    E.rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 50 * s, PHONE)
    x0, y0, x1, y1 = cx - w / 2 + 22 * s, cy - h / 2 + 60 * s, cx + w / 2 - 22 * s, cy + h / 2 - 60 * s
    E.rrect(d, x0, y0, x1, y1, 20 * s, SCREEN)
    # simple scene: a flower with stem
    sw = max(6, int((14 + 30 * blur) * s))
    E.line(d, [(cx, cy + 60 * s), (cx, cy + 260 * s)], E.mix(SCREEN, STEM, 1 - 0.5 * blur), sw)
    for a in range(5):
        ang = a * 2 * math.pi / 5
        blob(E, d, cx + 70 * s * math.cos(ang), cy + 70 * s * math.sin(ang), 46 * s, FLOWER, blur, SCREEN)
    blob(E, d, cx, cy, 38 * s, (255, 210, 80), blur, FLOWER)
    # shutter button
    E.circle(d, cx, cy + h / 2 - 30 * s, 16 * s, fill=(230, 232, 240))
    # focus square
    col = E.AMB if blur < 0.1 else (230, 232, 240)
    q = 120 * s
    E.line(d, [(cx - q, cy - q), (cx + q, cy - q), (cx + q, cy + q), (cx - q, cy + q), (cx - q, cy - q)], col, 4)


def optics(E, d, lens_x, u, show_label=True):
    sx = 900       # sensor plane
    px, py = 120, 560  # object point (above the axis)
    ay = 720
    E.line(d, [(80, ay), (1000, ay)], (60, 74, 100), 3)
    # lens
    E.poly(d, [(lens_x + 40 * math.sin(math.pi * k / 20), 500 + 440 * k / 20) for k in range(21)]
           + [(lens_x - 40 * math.sin(math.pi * k / 20), 940 - 440 * k / 20) for k in range(21)], fill=LENS)
    # the rays meet at a fixed distance behind the lens, so moving the lens moves the meeting point
    fx = lens_x + 420
    fy = ay + (ay - py) * 0.6
    for yy in (520, 720, 920):
        E.line(d, [(px, py), (lens_x, yy)], RAY, 4)
        # from the lens towards the convergence point, continued to the sensor plane
        t = (sx - lens_x) / max(1, (fx - lens_x))
        ex, ey = sx, yy + (fy - yy) * t
        E.line(d, [(lens_x, yy), (ex, ey)], RAY, 4)
    E.circle(d, px, py, 16, fill=FLOWER)
    E.rrect(d, sx, 470, sx + 26, 1070, 6, SENSOR)
    if show_label:
        E.label(d, "LENTE", lens_x, 1000, 40, color=LENS)
        E.label(d, "SENSOR", sx + 10, 1120, 40, color=SENSOR)
    return fx, fy, sx


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: the photo is already going blurry -> sharp on the phone
        blur = max(0.0, abs(math.sin(u * 1.7)))
        phone_view(E, d, 540, 720, blur)
        E.label(d, "BORROSA" if blur > 0.35 else "NÍTIDA", 540, 1150, 50, color=E.HOT if blur > 0.35 else E.AMB)
    elif i == 1:  # the lens brings the light of each point together on the sensor
        fx, fy, sx = optics(E, d, 480, u)
        E.circle(d, sx + 13, fy, 14 + 4 * math.sin(u * 8), fill=E.AMB)
        E.label(d, "UN PUNTO", 520, 380, 48, color=E.AMB)
    elif i == 2:  # if they meet before or after the sensor, the point is blurred
        lens_x = 480 + 120 * math.sin(u * 1.8)
        fx, fy, sx = optics(E, d, lens_x, u)
        # spot size on the sensor grows with the mismatch
        spread = abs(sx - fx) * 0.45
        E.line(d, [(sx + 13, fy - spread), (sx + 13, fy + spread)], E.HOT, 22)
        E.label(d, "BORROSO", 520, 380, 52, color=E.HOT)
    elif i == 3:  # small magnet + coil moves the lens back and forth
        off = 90 * math.sin(u * 3.0)
        E.rrect(d, 200, 520, 880, 900, 30, (40, 54, 84))
        E.rrect(d, 220, 520, 860, 580, 10, MAG_N)
        E.rrect(d, 220, 840, 860, 900, 10, MAG_S)
        E.label(d, "IMÁN", 540, 470, 40, color=MAG_N)
        cx = 540 + off
        E.rrect(d, cx - 120, 600, cx + 120, 820, 20, COIL)
        for k in range(9):
            x = cx - 100 + k * 25
            E.line(d, [(x, 605), (x, 815)], (150, 95, 40), 5)
        E.poly(d, [(cx, 620)] + [(cx + 30 * math.sin(math.pi * k / 12), 620 + 180 * k / 12) for k in range(13)]
               + [(cx - 30 * math.sin(math.pi * k / 12), 800 - 180 * k / 12) for k in range(13)], fill=LENS)
        E.label(d, "BOBINA", 540, 960, 40, color=COIL)
        E.arrow(d, 420, 1060, 260, 1060, E.AMB, 8, 26)
        E.arrow(d, 660, 1060, 820, 1060, E.AMB, 8, 26)
        E.label(d, "LENTE", 540, 1060, 40, color=LENS)
    elif i == 4:  # the phone looks for where the edges are sharpest (contrast)
        x0, x1, yb = 160, 920, 1050
        E.line(d, [(x0, yb), (x1, yb)], E.WHITE, 4)
        E.line(d, [(x0, yb), (x0, 560)], E.WHITE, 4)
        pts = [(x0 + k * (x1 - x0) / 100, yb - 420 * math.exp(-((k - 60) / 18.0) ** 2)) for k in range(101)]
        E.line(d, pts, E.AMB, 6)
        k = 50 + 45 * math.sin(u * 2.2)
        mx = x0 + k * (x1 - x0) / 100
        my = yb - 420 * math.exp(-((k - 60) / 18.0) ** 2)
        E.circle(d, mx, my, 18, fill=E.HOT)
        E.label(d, "BORDES MARCADOS", 540, 440, 44, color=E.AMB)
        E.label(d, "POSICIÓN DE LA LENTE", 540, 1120, 36, color=E.WHITE)
    elif i == 5:  # lens stops there: image sharp
        p = E.ease(min(1.0, u / max(0.8, L * 0.5)))
        x0, x1, yb = 160, 600, 1050
        E.line(d, [(x0, yb), (x1, yb)], E.WHITE, 4)
        pts = [(x0 + k * (x1 - x0) / 100, yb - 300 * math.exp(-((k - 60) / 18.0) ** 2)) for k in range(101)]
        E.line(d, pts, E.AMB, 5)
        k = 20 + 40 * p
        E.circle(d, x0 + k * (x1 - x0) / 100, yb - 300 * math.exp(-((k - 60) / 18.0) ** 2), 16, fill=E.HOT)
        phone_view(E, d, 810, 720, 1 - p, s=0.62)
        if p > 0.95:
            E.label(d, "NÍTIDA", 810, 1120, 46, color=E.AMB)
        E.label(d, "SE DETIENE", 380, 600, 44, color=E.WHITE)
    elif i == 6:  # that back-and-forth is the blur you see
        blur = abs(math.sin(u * 2.4)) * max(0.0, 1 - u / max(1.0, L))
        phone_view(E, d, 540, 700, blur, s=0.85)
        off = 60 * math.sin(u * 2.4) * max(0.0, 1 - u / max(1.0, L))
        E.arrow(d, 540 + off - 10, 1150, 540 + off - 120, 1150, E.AMB, 6, 20)
        E.arrow(d, 540 + off + 10, 1150, 540 + off + 120, 1150, E.AMB, 6, 20)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.7), ("pop", s[1] + 0.6), ("zip", s[2] + 0.5, 0.5), ("click", s[3] + 0.6),
            ("whoosh", s[4] + 0.5, 0.6), ("click", s[5] + 0.8), ("pop", s[6] + 0.6)]
