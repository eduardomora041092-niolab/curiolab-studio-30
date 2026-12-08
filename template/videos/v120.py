"""Video 120 — ¿Por qué se tapan los oídos en un avión?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: behind the eardrum is the middle ear, an air-filled space. When a plane climbs after take-off or descends to
land, the air pressure changes. If the pressure in the middle ear and the pressure outside are out of balance, the
eardrum cannot move (vibrate) as usual and the ear feels blocked. The eustachian tube connects the middle ear to the
back of the nose and throat and keeps the pressure even; swallowing or yawning opens it, lets air through, and the
pressure equalizes.
Sources: Mayo Clinic "Airplane ear — symptoms and causes"; UTHealth Houston ORL "Ears and altitude".
Not claimed: cabin pressure values, whether climb or descent is worse, pain/injury, treatments, children.
Drawing: eardrum shown pushed inward only to illustrate the imbalance; the narration does not claim a direction.
"""
import math

ID = "120"
TITLE = "¿Por qué se tapan los oídos en un avión?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Qué hace la trompa de Eustaquio cuando vuelas en avión?",
    "Detrás del tímpano hay un hueco con aire: el oído medio.",
    "Al despegar o aterrizar, la presión de la cabina cambia.",
    "Si adentro y afuera la presión es distinta, el tímpano no vibra bien.",
    "Por eso sientes los oídos tapados.",
    "La trompa de Eustaquio une el oído medio con la garganta.",
    "Al tragar o bostezar se abre, pasa aire y la presión se iguala.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"trompa", "eustaquio", "avión", "tímpano", "aire", "oído", "medio", "despegar", "aterrizar", "presión",
            "cabina", "cambia", "distinta", "vibra", "tapados", "garganta", "tragar", "bostezar", "abre", "iguala"}

SKIN = (232, 190, 160)
SKIN_D = (190, 140, 115)
CAV = (40, 48, 70)
AIR = (150, 200, 255)
DRUM_X = 470
CAVITY = (480, 600, 700, 860)
TUBE = [(640, 860), (700, 960), (780, 1060), (860, 1140)]


def ear(E, d, bulge=0.0, hl=None, tube_open=0.0, air_out=10, air_in=10, u=0.0):
    # head tissue block
    E.rrect(d, 80, 480, 1000, 1180, 60, SKIN_D)
    # ear canal (outside air)
    E.rrect(d, 60, 690, DRUM_X, 770, 30, (25, 30, 45))
    # middle ear cavity
    x0, y0, x1, y1 = CAVITY
    E.rrect(d, x0, y0, x1, y1, 50, CAV, outline=E.AMB if hl == "middle" else None, w=8)
    # eustachian tube
    tw = 14 + 22 * tube_open
    tcol = E.AMB if hl == "tube" else (25, 30, 45)
    E.line(d, TUBE, tcol, tw + (8 if hl == "tube" else 0))
    if hl == "tube":
        E.line(d, TUBE, (25, 30, 45), tw)
    # throat
    E.rrect(d, 820, 1110, 1000, 1180, 20, (25, 30, 45))
    # eardrum (curved line)
    pts = []
    for k in range(13):
        y = 650 + 160 * k / 12
        s = math.sin(math.pi * k / 12)
        pts.append((DRUM_X + 40 * bulge * s, y))
    E.line(d, pts, E.AMB if hl == "drum" else (240, 225, 210), 12)
    # air particles
    for k in range(air_out):
        x = 90 + (k * 53 + int(u * 60)) % (DRUM_X - 110)
        y = 705 + (k * 37) % 50
        E.circle(d, x, y, 8, fill=AIR)
    for k in range(air_in):
        x = x0 + 40 + (k * 61) % (x1 - x0 - 80)
        y = y0 + 40 + (k * 47) % (y1 - y0 - 80)
        E.circle(d, x, y, 8, fill=AIR)


def plane(E, d, x, y, tilt=0.0):
    c, s = math.cos(tilt), math.sin(tilt)
    def R(px, py):
        return (x + px * c - py * s, y + px * s + py * c)
    E.poly(d, [R(-110, -14), R(110, -14), R(140, 0), R(110, 14), R(-110, 14)], fill=(235, 238, 245))
    E.poly(d, [R(-10, 0), R(30, 0), R(-30, 70), R(-60, 70)], fill=(200, 205, 215))
    E.poly(d, [R(-100, -10), R(-80, -10), R(-110, -55), R(-125, -55)], fill=(200, 205, 215))


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: plane descending, eardrum pushed in
        px = 200 + 140 * u
        plane(E, d, px % 1100, 330 + 40 * u, 0.12)
        b = 0.4 + 0.4 * math.sin(u * 3.0)
        ear(E, d, bulge=b, air_out=16, air_in=6, u=u)
    elif i == 1:  # behind the eardrum: an air-filled space, the middle ear
        ear(E, d, hl="middle", u=u)
        E.label(d, "TÍMPANO", 330, 620, 40, color=E.WHITE)
        E.label(d, "OÍDO MEDIO", 590, 560, 44, color=E.AMB)
    elif i == 2:  # take-off/landing: cabin pressure changes
        plane(E, d, 240 + 160 * u, 330 + 30 * math.sin(u), 0.12)
        n = 8 + int(10 * min(1.0, u / max(0.8, L * 0.8)))
        ear(E, d, bulge=0.0, air_out=n, air_in=8, u=u)
        E.pill(d, "LA PRESIÓN CAMBIA", 540, 1140, 32, bg=E.HOT, fg=E.WHITE)
    elif i == 3:  # different pressure inside/outside -> eardrum can't vibrate well
        b = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        ear(E, d, bulge=b, hl="drum", air_out=18, air_in=6, u=u)
        for k in range(3):
            E.arrow(d, 330, 670 + 50 * k, 430, 670 + 50 * k, E.AMB, 6, 22)
        E.label(d, "AFUERA", 220, 640, 38, color=E.WHITE)
        E.label(d, "ADENTRO", 590, 900, 38, color=E.WHITE)
    elif i == 4:  # that's why ears feel blocked
        ear(E, d, bulge=1.0, air_out=18, air_in=6, u=u)
        E.pill(d, "OÍDOS TAPADOS", 540, 1140, 36, bg=E.HOT, fg=E.WHITE)
    elif i == 5:  # the eustachian tube joins middle ear and throat
        ear(E, d, bulge=1.0, hl="tube", air_out=18, air_in=6, u=u)
        E.label(d, "TROMPA DE", 300, 960, 40, color=E.AMB)
        E.label(d, "EUSTAQUIO", 300, 1010, 40, color=E.AMB)
        E.label(d, "GARGANTA", 910, 1080, 34, color=E.WHITE)
    elif i == 6:  # swallowing opens it, air passes, pressure equalizes
        s = E.ease(min(1.0, u / max(0.8, L * 0.7)))
        ear(E, d, bulge=1.0 - s, tube_open=1.0, air_out=18, air_in=6 + int(12 * s), u=u)
        for k in range(3):
            t = (u * 1.2 + k / 3) % 1.0
            x = 860 - 220 * t
            y = 1140 - 280 * t
            E.circle(d, x, y, 10, fill=AIR)
        E.pill(d, "SE IGUALA", 300, 1000, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.4, 0.6), ("click", s[3] + 0.5),
            ("pop", s[4] + 0.4), ("zip", s[5] + 0.4, 0.8), ("pop", s[6] + 0.6)]
