"""Video 099 — ¿Qué es un año luz?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: light is very fast but not instantaneous: about 300,000 km per second in vacuum. Sunlight takes about 8 minutes
to reach Earth. A light-year is the distance light travels in one year: a unit of distance, not of time, close to ten
trillion kilometres (9.46 x 10^12 km). The nearest star after the Sun is about 4 light-years away (Proxima Centauri,
~4.2), so the light we see from it left about 4 years ago. Looking at stars, we always see light that left them in the
past. Sources: NASA Space Place "What is a light-year?"; NASA Goddard glossary; Space.com; EarthSky.
Not claimed: that any particular star no longer exists; figures with decimals; distances of other stars.
"""
import math

ID = "099"
TITLE = "¿Qué es un año luz?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué la estrella que miras de noche es luz del pasado?",
    "La luz es rapidísima, pero no llega al instante.",
    "Recorre unos trescientos mil kilómetros cada segundo.",
    "Aun así, la luz del Sol tarda unos ocho minutos en llegarnos.",
    "Un año luz es la distancia que la luz recorre en un año.",
    "Es una distancia, no un tiempo: casi diez billones de kilómetros.",
    "La estrella más cercana está a unos cuatro: su luz salió hace cuatro años.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"estrella", "noche", "luz", "pasado", "rapidísima", "instante", "trescientos", "kilómetros", "segundo",
            "sol", "ocho", "minutos", "año", "distancia", "tiempo", "billones", "cercana", "cuatro", "años"}

SKY = (14, 20, 40)
STAR = (255, 236, 160)
SUN = (255, 196, 60)
EARTH = (60, 140, 220)
LAND = (80, 180, 110)
LIGHT = (255, 230, 120)


def stars_bg(E, d, u, n=30):
    for k in range(n):
        x = 80 + (k * 197) % 920
        y = 300 + (k * 113) % 860
        r = 3 + (k % 3) + 1.5 * math.sin(u * 3 + k)
        E.circle(d, x, y, max(2, r), fill=(200, 210, 240))


def earth(E, d, x, y, r):
    E.circle(d, x, y, r, fill=EARTH)
    E.circle(d, x - r * 0.3, y - r * 0.2, r * 0.35, fill=LAND)
    E.circle(d, x + r * 0.35, y + r * 0.3, r * 0.25, fill=LAND)


def star(E, d, x, y, r, col=STAR):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    E.poly(d, pts, fill=col)


def pulses(E, d, u, x0, y0, x1, y1, n=4, speed=0.6, col=LIGHT):
    E.line(d, [(x0, y0), (x1, y1)], (70, 70, 50), 3)
    for k in range(n):
        f = (u * speed + k / n) % 1.0
        E.circle(d, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, 12, fill=col)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: light already travelling from a star to a person looking up
        stars_bg(E, d, u)
        star(E, d, 820, 380, 60 + 6 * math.sin(u * 6))
        # generic stick figure looking up (no real person)
        x, y = 260, 1000
        E.circle(d, x, y - 200, 40, fill=(235, 170, 130))
        E.line(d, [(x, y - 160), (x, y)], (235, 170, 130), 22)
        E.line(d, [(x, y), (x - 50, y + 140)], (235, 170, 130), 20)
        E.line(d, [(x, y), (x + 50, y + 140)], (235, 170, 130), 20)
        pulses(E, d, u, 800, 420, 290, 790, n=5, speed=0.7)
        E.label(d, "LUZ DEL PASADO", 640, 1120, 44, color=E.AMB)
    elif i == 1:  # light is very fast but not instantaneous
        p = (u * 0.5) % 1.0
        E.rrect(d, 120, 700, 960, 720, 8, (60, 66, 80))
        E.circle(d, 140 + 800 * p, 710, 24, fill=LIGHT)
        for k in range(1, 6):
            E.circle(d, 140 + 800 * p - k * 26, 710, 24 - k * 4, fill=(200, 180, 90))
        E.label(d, "RAPIDÍSIMA", 540, 520, 54, color=LIGHT)
        E.label(d, "PERO NO INSTANTÁNEA", 540, 900, 44, color=E.WHITE)
    elif i == 2:  # ~300 thousand km each second (straight path, one sweep per second)
        p = u % 1.0
        E.rrect(d, 120, 740, 960, 756, 8, (60, 66, 80))
        for k in range(7):
            E.line(d, [(120 + k * 140, 720), (120 + k * 140, 776)], (120, 130, 150), 4)
        E.rrect(d, 120, 738, 120 + 840 * p, 758, 8, LIGHT)
        E.circle(d, 120 + 840 * p, 748, 22, fill=LIGHT)
        E.circle(d, 540, 960, 70, outline=E.WHITE, w=6)
        E.line(d, [(540, 960), (540 + 55 * math.sin(2 * math.pi * p), 960 - 55 * math.cos(2 * math.pi * p))], E.WHITE, 6)
        E.label(d, "300.000 KM", 540, 560, 56, color=E.AMB)
        E.label(d, "CADA SEGUNDO", 540, 1110, 46, color=E.WHITE)
    elif i == 3:  # sunlight takes ~8 minutes to reach us
        E.circle(d, 180, 720, 130, fill=SUN)
        earth(E, d, 920, 720, 50)
        pulses(E, d, u, 320, 720, 860, 720, n=4, speed=0.35)
        E.label(d, "SOL", 180, 900, 40, color=SUN)
        E.label(d, "TIERRA", 920, 820, 36, color=EARTH)
        E.label(d, "UNOS 8 MINUTOS", 540, 500, 50, color=E.AMB)
    elif i == 4:  # a light-year: distance light travels in one year
        p = E.ease(min(1.0, u / max(0.8, L * 0.8)))
        E.rrect(d, 120, 760, 960, 780, 8, (60, 66, 80))
        x = 140 + 800 * p
        E.rrect(d, 140, 755, x, 785, 8, LIGHT)
        E.circle(d, x, 770, 22, fill=LIGHT)
        E.label(d, "1 AÑO DE VIAJE", 540, 600, 46, color=E.WHITE)
        E.label(d, "= 1 AÑO LUZ", 540, 940, 54, color=E.AMB)
    elif i == 5:  # a distance, not a time: ~10 trillion km
        E.rrect(d, 120, 460, 520, 760, 30, (30, 44, 72))
        E.rrect(d, 560, 460, 960, 760, 30, (30, 44, 72))
        E.label(d, "DISTANCIA", 320, 610, 44, color=E.AMB)
        E.label(d, "TIEMPO", 760, 610, 44, color=E.MUTED)
        E.cross(d, 760, 610, 110, E.HOT, 12)
        E.label(d, "CASI 10 BILLONES", 540, 920, 50, color=E.WHITE)
        E.label(d, "DE KILÓMETROS", 540, 1000, 44, color=E.WHITE)
    elif i == 6:  # nearest star ~4 light-years: you see light that left 4 years ago
        stars_bg(E, d, u, 18)
        earth(E, d, 200, 900, 70)
        star(E, d, 860, 460, 60)
        pulses(E, d, u, 820, 500, 250, 860, n=4, speed=0.4)
        E.label(d, "UNOS 4 AÑOS LUZ", 380, 540, 42, color=E.AMB)
        E.label(d, "SALIÓ HACE 4 AÑOS", 600, 1110, 42, color=LIGHT)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.7), ("whoosh", s[1] + 0.5, 0.6), ("pop", s[2] + 0.6), ("click", s[3] + 0.6),
            ("zip", s[4] + 0.5, 0.5), ("pop", s[5] + 0.6), ("click", s[6] + 0.6)]
