"""Video 096 — ¿Por qué sudamos?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: when exercise or hot weather raises body temperature, the hypothalamus in the brain detects it and, through
nerves, activates the eccrine sweat glands (millions of them, spread over the skin). They release sweat, mostly water
with a little salt, onto the surface. To evaporate, water needs energy (latent heat of vaporization), which it takes
from the skin as heat; so the skin cools, and so does the blood flowing in the vessels just beneath it. In very humid
air sweat evaporates less, so it cools less. Sources: Houston Methodist "How sweat works"; Human Kinetics "Sweat is cool".
Not claimed: exact number of glands, litres per hour or temperatures.
"""
import math

ID = "096"
TITLE = "¿Por qué sudamos?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Para qué sirve el sudor?",
    "Cuando corres o hace calor, tu cuerpo se calienta de más.",
    "El cerebro lo detecta y activa millones de glándulas en la piel.",
    "Ellas sacan agua con un poco de sal a la superficie.",
    "Para evaporarse, el agua necesita energía, y toma calor de tu piel.",
    "Así la piel se enfría, y también la sangre que pasa por debajo.",
    "Si el aire está muy húmedo, el sudor se evapora menos y enfría menos.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"sudor", "corres", "calor", "calienta", "cerebro", "glándulas", "piel", "agua", "sal", "superficie",
            "evaporarse", "energía", "enfría", "sangre", "húmedo", "evapora"}

SKIN = (235, 170, 130)
SKIN_D = (200, 130, 95)
DROP = (120, 190, 255)
HEAT = (255, 110, 60)
BLOOD = (200, 40, 50)


def runner(E, d, x, y, u):
    """Simple stick runner (no real person), limbs swinging."""
    a = math.sin(u * 9) * 0.6
    E.circle(d, x, y - 210, 46, fill=SKIN)
    E.line(d, [(x, y - 160), (x - 10, y)], SKIN, 26)
    for sg in (1, -1):
        E.line(d, [(x - 5, y - 130), (x + sg * 90 * math.sin(a), y - 60)], SKIN, 18)
        E.line(d, [(x - 10, y), (x + sg * 100 * math.sin(a), y + 170)], SKIN, 22)


def drop(E, d, x, y, s=1.0):
    E.poly(d, [(x, y - 26 * s), (x + 16 * s, y), (x - 16 * s, y)], fill=DROP)
    E.circle(d, x, y + 4 * s, 16 * s, fill=DROP)


def skin_section(E, d, top=640):
    """Cross-section of skin: surface at `top`, a gland below, a blood vessel deeper."""
    E.rrect(d, 80, top, 1000, 1150, 0, SKIN)
    E.rrect(d, 80, top, 1000, top + 20, 0, SKIN_D)
    E.rrect(d, 80, 1010, 1000, 1060, 24, BLOOD)


def gland(E, d, x, top=640):
    E.line(d, [(x, top), (x, top + 220)], SKIN_D, 12)
    E.circle(d, x, top + 250, 40, outline=SKIN_D, w=10)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: runner already running, drops already flying
        runner(E, d, 540, 820, u)
        for k in range(5):
            f = (u * 1.4 + k / 5) % 1.0
            drop(E, d, 470 + k * 40 - 60 * f, 560 + 260 * f, 0.9)
        E.label(d, "SUDOR", 800, 520, 48, color=DROP)
    elif i == 1:  # body heats up when running or in hot weather
        runner(E, d, 400, 820, u)
        E.circle(d, 860, 420, 70, fill=E.AMB)
        p = min(1.0, u / max(0.8, L * 0.8))
        E.rrect(d, 820, 640, 880, 1040, 30, (40, 54, 84))
        E.circle(d, 850, 1060, 46, fill=HEAT)
        E.rrect(d, 834, 1040 - 380 * (0.4 + 0.5 * p), 866, 1060, 16, HEAT)
        E.label(d, "SE CALIENTA", 540, 1150, 44, color=HEAT)
    elif i == 2:  # brain detects and activates glands
        E.circle(d, 540, 440, 130, fill=(230, 150, 170))
        E.label(d, "CEREBRO", 540, 440, 40, color=E.WHITE)
        skin_section(E, d, 760)
        f = (u * 1.2) % 1.0
        for x in (260, 540, 820):
            gland(E, d, x, 760)
            E.line(d, [(540, 580), (x, 580 + 180 * 1.0)], E.AMB, 5)
            E.circle(d, 540 + (x - 540) * f, 580 + 180 * f, 12, fill=E.AMB)
        E.label(d, "GLÁNDULAS", 540, 1120, 40, color=E.WHITE)
    elif i == 3:  # glands bring water with a little salt to the surface
        skin_section(E, d)
        for x in (260, 540, 820):
            gland(E, d, x)
            f = (u * 0.9 + x / 1000) % 1.0
            drop(E, d, x, 880 - 280 * f, 0.9)
            drop(E, d, x, 610, 1.4)
        E.label(d, "AGUA + UN POCO DE SAL", 540, 470, 42, color=DROP)
    elif i == 4:  # evaporating takes heat from the skin
        skin_section(E, d)
        for x in (260, 540, 820):
            f = (u * 0.8 + x / 900) % 1.0
            E.circle(d, x + 20 * math.sin(u * 4 + x), 600 - 260 * f, 14 * (1 - f) + 4, outline=DROP, w=4)
            E.arrow(d, x + 60, 760, x + 60, 640, HEAT, 8, 24)
        E.label(d, "SE EVAPORA", 540, 300, 44, color=DROP)
        E.label(d, "TOMA CALOR", 540, 900, 44, color=HEAT)
    elif i == 5:  # skin cools, and the blood under it
        p = E.ease(min(1.0, u / max(0.8, L * 0.7)))
        skin_section(E, d)
        for x in (220, 540, 860):
            E.arrow(d, x, 1000, x, 1000 - 300 * p, HEAT, 8, 24)
        E.label(d, "LA PIEL SE ENFRÍA", 540, 520, 46, color=E.COLD)
        E.label(d, "SANGRE", 540, 1100, 38, color=E.WHITE)
    elif i == 6:  # humid air: less evaporation, less cooling
        E.rrect(d, 80, 360, 520, 1080, 30, (30, 44, 72))
        E.rrect(d, 560, 360, 1000, 1080, 30, (50, 64, 92))
        for side, n, x0 in (("SECO", 5, 300), ("HÚMEDO", 1, 780)):
            E.rrect(d, x0 - 180, 900, x0 + 180, 1060, 0, SKIN)
            for k in range(n):
                f = (u * 0.8 + k / max(1, n)) % 1.0
                E.circle(d, x0 - 120 + k * 60, 880 - 380 * f, 12, outline=DROP, w=4)
            E.label(d, side, x0, 420, 44, color=E.WHITE)
        for k in range(10):
            E.circle(d, 620 + (k * 83) % 360, 500 + (k * 137) % 340, 8, fill=(110, 130, 160))
        drop(E, d, 680, 880, 1.2); drop(E, d, 860, 880, 1.2)
        E.label(d, "ENFRÍA MÁS", 300, 1130, 36, color=E.COLD)
        E.label(d, "ENFRÍA MENOS", 780, 1130, 36, color=HEAT)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.7), ("pop", s[1] + 0.6), ("click", s[2] + 0.6), ("pop", s[3] + 0.5),
            ("whoosh", s[4] + 0.5, 0.6), ("pop", s[5] + 0.5), ("click", s[6] + 0.6)]
