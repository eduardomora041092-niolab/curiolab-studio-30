"""Video 106 — ¿Cómo seca un secador de manos?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science (classic automatic warm-air hand dryer): a sensor, usually infrared, notices the hands under the nozzle and
switches the dryer on. An electric motor spins a fan that draws room air in through an intake grille. The air is pushed
across an electric resistance (heating element) that gets hot when current flows through it (Joule heating). The air
leaves the nozzle warm; warm, moving air makes the water on the hands evaporate faster.
Sources: US patents 4914833 and 5031337 (automatic hand dryer), 4497999 (warm-air hand drying); evaporation: textbook.
Not claimed: temperatures, air speed, drying time, power, high-speed "blade" dryers, hygiene comparisons.
"""
import math

ID = "106"
TITLE = "¿Cómo seca un secador de manos?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona un secador de manos?",
    "Al acercar las manos, un sensor infrarrojo nota que están ahí.",
    "El sensor enciende un motor que hace girar un ventilador.",
    "El ventilador aspira aire de la habitación por una rejilla.",
    "Ese aire pasa por una resistencia eléctrica que se calienta.",
    "Sale por la boquilla como un chorro de aire tibio.",
    "El aire caliente y en movimiento evapora el agua de tus manos más rápido.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"secador", "manos", "sensor", "infrarrojo", "motor", "ventilador", "aspira", "aire", "rejilla",
            "resistencia", "calienta", "boquilla", "chorro", "tibio", "caliente", "evapora", "agua"}

BODY = (205, 212, 222)
BODY_D = (128, 138, 152)
SKIN = (230, 190, 160)
SKIN_D = (196, 150, 118)
WATER = (90, 170, 255)
WARM = (255, 150, 60)
IR = (255, 80, 120)


def dryer(E, d, cx, cy, s=1.0):
    """Wall dryer (front view): box, nozzle at the bottom, sensor window."""
    E.rrect(d, cx - 230 * s, cy - 170 * s, cx + 230 * s, cy + 150 * s, 50 * s, BODY)
    E.rrect(d, cx - 200 * s, cy - 140 * s, cx + 200 * s, cy - 70 * s, 20 * s, BODY_D)
    E.poly(d, [(cx - 70 * s, cy + 150 * s), (cx + 70 * s, cy + 150 * s), (cx + 50 * s, cy + 210 * s),
               (cx - 50 * s, cy + 210 * s)], fill=BODY_D)
    E.rrect(d, cx + 110 * s, cy + 110 * s, cx + 170 * s, cy + 140 * s, 10 * s, (60, 20, 30))


def hand(E, d, cx, cy, s=1.0, flip=False):
    k = -1 if flip else 1
    E.rrect(d, cx - 90 * s, cy - 50 * s, cx + 90 * s, cy + 50 * s, 40 * s, SKIN)
    for j in range(4):
        fx = cx + k * (90 + 0) * s
        E.rrect(d, min(fx, fx + k * 90 * s), cy - 46 * s + j * 24 * s, max(fx, fx + k * 90 * s),
                cy - 28 * s + j * 24 * s, 9 * s, SKIN)
    E.rrect(d, cx - 30 * s, cy - 90 * s, cx + 10 * s, cy - 40 * s, 14 * s, SKIN_D)


def stream(E, d, x, y0, y1, u, col, n=5, spread=60):
    for k in range(n):
        xx = x + (k - (n - 1) / 2) * spread / max(1, n - 1) * 2
        E.wave(d, xx, y0, xx + (k - (n - 1) / 2) * 10, y1, 60, 8, col, 5, phase=u * 12 + k)


def drops(E, d, cx, cy, u, n=10, size=14):
    for k in range(n):
        a = k * 2.399
        t = (u * 1.3 + k * 0.17) % 1.0
        x = cx + 150 * math.cos(a) * (0.4 + t)
        y = cy + 40 * math.sin(a) + 220 * t
        E.circle(d, x, y, size * (1 - 0.5 * t), fill=WATER)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: hands under the dryer, warm air blowing, drops flying
        dryer(E, d, 540, 520)
        stream(E, d, 540, 740, 900, u, WARM)
        hand(E, d, 470, 960, 1.0)
        hand(E, d, 610, 1000, 1.0, flip=True)
        drops(E, d, 540, 1000, u)
    elif i == 1:  # the infrared sensor sees the hands
        dryer(E, d, 540, 520)
        hand(E, d, 540, 1000, 1.1)
        ph = u * 10
        E.wave(d, 680, 660, 600, 930, 50, 10, IR, 5, phase=ph)
        E.wave(d, 560, 930, 650, 670, 50, 10, IR, 5, phase=ph + 1)
        E.label(d, "SENSOR", 860, 720, 44, color=IR)
        E.label(d, "INFRARROJO", 860, 780, 36, color=IR)
    elif i == 2:  # the sensor switches on a motor that spins a fan
        a = u * 9
        E.rrect(d, 170, 470, 470, 770, 40, BODY_D)
        E.circle(d, 320, 620, 70, fill=(60, 74, 100))
        E.label(d, "MOTOR", 320, 830, 44, color=E.WHITE)
        E.line(d, [(470, 620), (560, 620)], BODY, 16)
        E.circle(d, 740, 620, 190, fill=E.mix((11, 18, 32), BODY, 0.3))
        for k in range(8):
            aa = a + k * math.pi / 4
            E.poly(d, [(740, 620), (740 + 180 * math.cos(aa), 620 + 180 * math.sin(aa)),
                       (740 + 170 * math.cos(aa + 0.35), 620 + 170 * math.sin(aa + 0.35))], fill=E.AMB)
        E.circle(d, 740, 620, 34, fill=(40, 46, 60))
        E.label(d, "VENTILADOR", 740, 880, 46, color=E.AMB)
    elif i == 3:  # the fan sucks room air in through a grille
        E.rrect(d, 300, 380, 780, 1100, 60, BODY)
        for k in range(7):
            E.line(d, [(380, 820 + k * 34), (700, 820 + k * 34)], BODY_D, 10)
        for k in range(4):
            t = (u * 0.8 + k * 0.25) % 1.0
            x0 = 120 + 0 * k
            y = 820 + k * 60
            xa = 100 + 200 * t
            E.arrow(d, xa - 80, y - 20 * k + 30, xa, y - 20 * k + 30, (180, 220, 255), 7, 24)
            xb = 980 - 200 * t
            E.arrow(d, xb + 80, y - 20 * k + 30, xb, y - 20 * k + 30, (180, 220, 255), 7, 24)
        E.label(d, "REJILLA", 540, 760, 46, color=BODY_D)
        E.label(d, "AIRE", 160, 700, 44, color=(180, 220, 255))
    elif i == 4:  # the air crosses an electric resistance that gets hot
        glow = 0.5 + 0.5 * math.sin(u * 6)
        col = E.mix((150, 40, 30), (255, 110, 50), glow)
        pts = []
        for k in range(15):
            pts.append((300 + k * 34, 700 + (60 if k % 2 else -60)))
        E.line(d, pts, col, 14)
        E.label(d, "RESISTENCIA", 540, 900, 48, color=E.HOT)
        for k in range(3):
            y = 560 + k * 140
            t = (u * 0.7 + k * 0.3) % 1.0
            x = 80 + 860 * t
            c = E.mix((140, 200, 255), WARM, min(1.0, max(0.0, (x - 300) / 500)))
            E.arrow(d, x - 90, y, x, y, c, 8, 26)
        E.label(d, "FRÍO", 150, 460, 40, color=(140, 200, 255))
        E.label(d, "CALIENTE", 900, 460, 40, color=WARM)
    elif i == 5:  # a stream of warm air leaves the nozzle
        dryer(E, d, 540, 480)
        stream(E, d, 540, 700, 1120, u, WARM, n=7, spread=90)
        E.label(d, "BOQUILLA", 820, 700, 42, color=BODY)
        E.label(d, "AIRE TIBIO", 820, 1000, 44, color=WARM)
    elif i == 6:  # warm moving air evaporates the water faster
        hand(E, d, 540, 860, 1.6)
        p = min(1.0, u / max(1.0, L))
        for k in range(9):
            a = k * 2.0
            x = 420 + (k * 61) % 260
            y = 830 + 30 * math.sin(a)
            r = 18 * (1 - p) + 2
            E.circle(d, x, y, r, fill=WATER)
            yy = y - 60 - 160 * ((u * 0.9 + k * 0.13) % 1.0)
            E.wave(d, x, y - 30, x + 10, yy, 40, 6, (200, 220, 240), 3, phase=u * 8 + k, head=False)
        for k in range(3):
            E.wave(d, 160, 560 + k * 50, 900, 560 + k * 50, 70, 8, WARM, 4, phase=u * 10 + k)
        E.label(d, "EVAPORA", 540, 1100, 50, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.2, 0.8), ("click", s[1] + 0.6), ("zip", s[2] + 0.5, 0.6), ("whoosh", s[3] + 0.5, 0.6),
            ("click", s[4] + 0.6), ("whoosh", s[5] + 0.4, 0.7), ("pop", s[6] + 0.8)]
