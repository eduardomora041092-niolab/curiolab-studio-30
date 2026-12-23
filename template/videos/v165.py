"""Video 165 — ¿Por qué parece haber agua en la carretera caliente?  (Temporada 2 · regla vigente: pregunta situada)
Science: on a sunny day the asphalt gets very hot and heats the thin layer of air just above it. Hot air is less dense
than the cooler air above, and its refractive index is slightly lower. Light from the sky travelling down at a shallow
angle through this temperature gradient is bent (refracted) upward, away from the hot surface and towards the cooler
air, so it reaches the eye from below the horizon, as if it came from the road. The brain interprets that patch of sky
light on the ground as a reflection on water: this is an inferior mirage.
Sources: Harvard Natural Sciences Lecture Demonstrations "Hot road mirage" («light traveling through this temperature
gradient is bent so much that it appears reflected»; «deflect a wavefront towards the cooler air»; «inferior
mirage»); WMO International Cloud Atlas "Mirage" («upward refraction of light from the clear sky towards the
observer»; «light from the sky appears as though it is water on the ground»; differences in temperature «and thus
density»).
Not claimed: temperatures, refractive index values, that the puddle moves away as you approach.
"""
import math

ID = "165"
TITLE = "¿Por qué parece haber agua en la carretera caliente?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué la carretera parece mojada en un día de calor?",
    "El asfalto caliente calienta el aire que está justo encima.",
    "Ese aire caliente es menos denso que el aire más fresco de arriba.",
    "La luz del cielo se curva hacia arriba al cruzar ese aire.",
    "Así llega a tus ojos como si viniera del suelo.",
    "Tu cerebro ve un reflejo del cielo y lo interpreta como agua.",
    "Pero no hay agua: es un espejismo.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"carretera", "mojada", "calor", "asfalto", "caliente", "calienta", "aire", "encima", "menos", "denso",
            "fresco", "luz", "cielo", "curva", "arriba", "ojos", "suelo", "cerebro", "reflejo", "agua", "espejismo"}

SKY_T = (60, 110, 180)
SKY_B = (150, 195, 240)
ROAD = (52, 55, 62)
LINE_Y = (240, 220, 120)
HZ = 640


def perspective_road(E, d, u, patch=1.0, cross=False):
    for k in range(12):
        y0 = 280 + (HZ - 280) * k / 12
        y1 = 280 + (HZ - 280) * (k + 1) / 12
        E.poly(d, [(0, y0), (1080, y0), (1080, y1 + 1), (0, y1 + 1)], fill=E.mix(SKY_T, SKY_B, k / 11))
    E.poly(d, [(0, HZ), (1080, HZ), (1080, 1190), (0, 1190)], fill=(90, 120, 70))
    E.poly(d, [(500, HZ), (580, HZ), (1000, 1190), (80, 1190)], fill=ROAD)
    for j in range(6):
        ph = (u * 0.8 + j / 6) % 1.0
        y = HZ + (1190 - HZ) * ph ** 2
        h = 10 + 60 * ph ** 2
        E.poly(d, [(537, y), (543, y), (545 + 4 * ph, min(1190, y + h)), (535 - 4 * ph, min(1190, y + h))], fill=LINE_Y)
    if patch > 0.01:
        for r in range(8):
            yy = HZ + 24 + r * 18
            road_half = 40 + (yy - HZ) / (1190 - HZ) * 460
            half = 0.8 * road_half * patch
            sh = 8 * math.sin(u * 9 + r * 1.3)
            E.line(d, [(540 - half + sh, yy), (540 + half + sh, yy)], E.mix(SKY_B, SKY_T, 0.15 + 0.6 * r / 7), 16)
    if cross:
        E.cross(d, 540, HZ + 90, 90, E.HOT, 14)


def layers(E, d, top=860, bot=1080):
    n = 8
    for k in range(n):
        y0 = top + (bot - top) * k / n
        y1 = top + (bot - top) * (k + 1) / n
        E.poly(d, [(0, y0), (1080, y0), (1080, y1 + 1), (0, y1 + 1)], fill=E.mix((20, 30, 52), (110, 40, 30), (k / (n - 1)) ** 1.5))
    E.poly(d, [(0, bot), (1080, bot), (1080, 1140), (0, 1140)], fill=ROAD)


C_BEND = 150
XM, YM = 520, 1030
KL, KR = 1.52, 0.75


def ray_y(x):
    k = KL if x < XM else KR
    return YM - (math.sqrt(C_BEND ** 2 + (k * (x - XM)) ** 2) - C_BEND)


def eye(E, d, x, y):
    E.poly(d, [(x - 50, y), (x, y - 28), (x + 50, y), (x, y + 28)], fill=E.WHITE)
    E.circle(d, x - 6, y, 18, fill=(40, 90, 160))
    E.circle(d, x - 6, y, 8, fill=(10, 14, 24))


def ray_scene(E, d, prog, apparent=False):
    layers(E, d)
    E.label(d, "AIRE CALIENTE", 230, 1040, 34, E.HOT)
    E.circle(d, 110, 500, 40, fill=SKY_B)
    E.label(d, "CIELO", 110, 420, 34, SKY_B)
    xr = 960
    eye(E, d, xr, ray_y(xr))
    xs = 120
    xe = xs + (xr - 30 - xs) * prog
    pts = [(x, ray_y(x)) for x in range(int(xs), int(xe) + 1, 8)]
    if len(pts) > 1:
        E.line(d, pts, E.AMB, 8)
        x1, y1 = pts[-1]
        x0, y0 = pts[-2]
        E.arrow(d, x0, y0, x1, y1, E.AMB, 8, 30)
    if apparent:
        x0, y0 = xr - 40, ray_y(xr - 40)
        sl = KR
        for j in range(8):
            a, b = j * 50, j * 50 + 28
            E.line(d, [(x0 - a, y0 + sl * a), (x0 - b, y0 + sl * b)], E.WHITE, 5)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: shimmering "water" on the hot road ahead
        perspective_road(E, d, u + 0.3)
        for j in range(5):
            x = 260 + 140 * j
            ph = (u * 0.6 + j * 0.2) % 1.0
            E.wave(d, x, 1150 - 300 * ph, x, 1150 - 300 * ph - 90, 40, 8, E.mix(E.HOT, (90, 120, 70), ph), 4, u * 8, head=False)
    elif i == 1:  # hot asphalt heats the air just above
        layers(E, d, 860, 1080)
        k = E.ease(t)
        for j in range(6):
            x = 140 + 160 * j
            ph = (u * 0.7 + j * 0.17) % 1.0
            y0 = 1050 - 220 * ph
            E.wave(d, x, y0, x, y0 - 90, 40, 8, E.mix(E.HOT, E.AMB, ph), 5, u * 8)
        E.label(d, "ASFALTO CALIENTE", 540, 1115, 40, E.HOT)
        E.label(d, "AIRE FRESCO", 540, 420, 44, E.COLD)
        if k > 0.3:
            E.label(d, "AIRE CALIENTE", 540, 800, 44, E.HOT)
    elif i == 2:  # hot air is less dense
        E.rrect(d, 120, 340, 960, 640, 30, (24, 36, 62), outline=E.COLD, w=4)
        E.rrect(d, 120, 760, 960, 1060, 30, (60, 30, 30), outline=E.HOT, w=4)
        for j in range(28):
            x = 170 + (j * 137) % 740 + 8 * math.sin(u * 3 + j)
            y = 380 + (j * 71) % 220 + 8 * math.cos(u * 3 + j)
            E.circle(d, x, y, 14, fill=E.COLD)
        for j in range(10):
            x = 170 + (j * 211) % 740 + 30 * math.sin(u * 7 + j)
            y = 800 + (j * 97) % 220 + 30 * math.cos(u * 6 + j)
            E.circle(d, x, y, 14, fill=E.HOT)
        E.label(d, "MÁS DENSO", 540, 300, 42, E.COLD)
        E.label(d, "MENOS DENSO", 540, 1110, 42, E.HOT)
    elif i == 3:  # sky light curves upward through the hot layer
        ray_scene(E, d, E.ease(t))
        E.label(d, "LA LUZ SE CURVA", 620, 330, 44, E.AMB)
    elif i == 4:  # reaches the eye as if it came from the ground
        ray_scene(E, d, 1.0, apparent=t > 0.2)
        if t > 0.4:
            E.label(d, "PARECE VENIR DEL SUELO", 540, 330, 40, E.WHITE)
    elif i == 5:  # brain reads the image of the sky as water
        perspective_road(E, d, u, patch=0.6 + 0.4 * E.ease(t))
        E.label(d, "REFLEJO DEL CIELO", 540, 960, 44, E.WHITE)
        E.arrow(d, 540, 910, 540, HZ + 180, E.WHITE, 8, 26)
    elif i == 6:  # but there is no water: a mirage
        perspective_road(E, d, u, cross=t > 0.3)
        if t > 0.5:
            E.pill(d, "ESPEJISMO", 540, 990, 46)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.6), ("pop", s[2] + 0.6), ("whoosh", s[3] + 0.5, 0.6),
            ("click", s[4] + 0.6), ("pop", s[5] + 0.8), ("pop", s[6] + 0.8)]
