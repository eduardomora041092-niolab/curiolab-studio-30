"""Video 159 — ¿Cómo se forman las montañas?  (Temporada 2 · regla vigente: pregunta situada)
Science: Earth's crust is broken into tectonic plates that move very slowly. The largest mountain ranges form over
millions of years where plates collide. Compressional forces fold and fault the rock layers, and the crust thickens and
is pushed up. The Himalaya formed from the collision between the Indian Plate and the Eurasian Plate; it is still
rising, while weathering and erosion lower it at about the same rate.
Sources: Geological Society "Continental/Continental: The Himalayas"; National Geographic Education "Fold mountain";
UC Berkeley Understanding Global Change "Mountain building".
Not claimed: exact plate speeds, heights, ages, volcanic mountains.
"""
import math

ID = "159"
TITLE = "¿Cómo se forman las montañas?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué hay montañas tan altas si el suelo parece quieto?",
    "La corteza terrestre está partida en placas que se mueven muy despacio.",
    "Cuando dos placas chocan, empujan la roca una contra otra.",
    "Las capas de roca se doblan como una alfombra arrugada.",
    "La corteza se hace más gruesa y sube.",
    "Así nació el Himalaya, por el choque de la India con Asia.",
    "Y aún crece, mientras la erosión lo desgasta.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"montañas", "altas", "suelo", "quieto", "corteza", "terrestre", "placas", "despacio", "chocan", "empujan",
            "roca", "capas", "doblan", "alfombra", "arrugada", "gruesa", "sube", "himalaya", "choque", "india", "asia",
            "crece", "erosión", "desgasta"}

L1 = (196, 150, 98)
L2 = (160, 112, 70)
L3 = (214, 182, 120)
L4 = (130, 92, 62)
MANTLE = (150, 60, 40)
SNOW = (240, 244, 250)
SKY = (30, 46, 80)


def layers(E, d, x0, x1, base, amp, k, phase=0.0, n=4, th=55):
    """Folded rock layers between x0..x1; amp = fold height; k = 0..1 progress."""
    cols = (L1, L2, L3, L4)
    for j in range(n):
        top, bot = [], []
        for q in range(41):
            f = q / 40
            x = x0 + (x1 - x0) * f
            env = math.sin(math.pi * f)
            y = base - j * th - amp * k * env * (0.6 + 0.4 * math.cos(f * 6 * math.pi + phase)) - amp * 0.6 * k * env
            top.append((x, y - th))
            bot.append((x, y))
        E.poly(d, top + bot[::-1], fill=cols[j % 4])


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: two blocks pushing, layers already folding upward
        k = min(1.0, 0.35 + u * 0.25)
        push = 40 * math.sin(u * 2)
        E.rrect(d, 80, 1000, 1000, 1180, 10, MANTLE)
        layers(E, d, 200 + push * 0.3, 880 - push * 0.3, 1000, 300, k, phase=u)
        E.arrow(d, 60, 820, 190, 820, E.AMB, 12, 34)
        E.arrow(d, 1020, 820, 890, 820, E.AMB, 12, 34)
    elif i == 1:  # crust split into plates that move slowly
        E.circle(d, 540, 730, 320, fill=(40, 90, 150))
        cracks = [[(300, 540), (410, 640), (470, 800), (440, 1030)], [(470, 800), (710, 740), (820, 600)],
                  [(710, 740), (760, 980)]]
        for c in cracks:
            E.line(d, c, E.AMB, 8)
        for k, (x, y, dx) in enumerate(((330, 800, -1), (650, 600, 1), (640, 930, 1))):
            off = 10 * math.sin(u * 1.5 + k)
            E.arrow(d, x + off * dx, y, x + off * dx + 70 * dx, y, E.WHITE, 6, 20)
        E.pill(d, "PLACAS", 540, 1110, 40)
        E.label(d, "MUY DESPACIO", 540, 320, 44, E.COLD)
    elif i == 2:  # two plates collide, pushing rock against rock
        k = E.ease(t)
        gap = 120 * (1 - k)
        E.rrect(d, 80, 900, 540 - gap, 1040, 10, L2)
        E.rrect(d, 540 + gap, 900, 1000, 1040, 10, L4)
        E.rrect(d, 80, 1040, 1000, 1170, 10, MANTLE)
        E.arrow(d, 150, 820, 360 - gap, 820, E.AMB, 12, 34)
        E.arrow(d, 930, 820, 720 + gap, 820, E.AMB, 12, 34)
        if k > 0.9:
            E.label(d, "CHOQUE", 540, 760, 54, E.HOT)
        E.label(d, "PLACA", 300, 1110, 36, E.WHITE)
        E.label(d, "PLACA", 780, 1110, 36, E.WHITE)
    elif i == 3:  # layers fold like a wrinkled rug
        k = E.ease(t)
        E.rrect(d, 80, 1060, 1000, 1180, 10, MANTLE)
        layers(E, d, 140, 940, 1060, 240, k, phase=0.5)
        E.arrow(d, 40, 900, 130, 900, E.AMB, 10, 30)
        E.arrow(d, 1040, 900, 950, 900, E.AMB, 10, 30)
        E.pill(d, "PLIEGUES", 540, 330, 40)
    elif i == 4:  # crust thickens and rises
        k = E.ease(t)
        h = 120 + 200 * k
        E.rrect(d, 80, 1060, 1000, 1180, 10, MANTLE)
        E.poly(d, [(80, 1060), (80, 980), (360, 980 - h * 0.5), (540, 980 - h), (720, 980 - h * 0.5),
                   (1000, 980), (1000, 1060)], fill=L2)
        E.poly(d, [(360, 1060), (540, 1060 + 0.4 * h), (720, 1060)], fill=L2)
        E.arrow(d, 540, 900 - h, 540, 700 - h, E.AMB, 12, 34)
        E.label(d, "MÁS GRUESA", 820, 1130, 36, E.WHITE)
        E.label(d, "SUBE", 700, 640 - h * 0.5, 52, E.AMB)
    elif i == 5:  # Himalaya: India colliding with Asia
        k = E.ease(t)
        E.poly(d, [(120, 420), (960, 380), (980, 700), (640, 760), (420, 740), (100, 640)], fill=(120, 150, 90))
        ix = 540
        iy = 1080 - 220 * k
        E.poly(d, [(ix - 170, iy - 160), (ix + 170, iy - 160), (ix + 40, iy + 110), (ix - 20, iy + 110)],
               fill=(160, 170, 100))
        E.label(d, "ASIA", 540, 500, 52, E.WHITE)
        E.label(d, "INDIA", ix, iy - 40, 40, E.WHITE)
        E.arrow(d, 820, 1100, 820, 900, E.AMB, 10, 30)
        for j in range(6):
            x = 380 + 55 * j
            E.poly(d, [(x - 40, 745), (x, 680 - 20 * (j % 2) - 20 * k), (x + 40, 745)], fill=SNOW)
        E.pill(d, "HIMALAYA", 540, 300, 40)
    elif i == 6:  # still growing while erosion wears it down
        E.poly(d, [(100, 1120), (400, 620), (540, 480), (700, 600), (980, 1120)], fill=L2)
        E.poly(d, [(470, 560), (540, 480), (610, 540), (580, 580), (510, 570)], fill=SNOW)
        E.arrow(d, 180, 1000, 180, 760, E.AMB, 10, 30)
        E.label(d, "CRECE", 180, 700, 42, E.AMB)
        for j in range(6):
            ph = (u * 0.8 + j / 6) % 1.0
            x = 760 + 30 * (j % 3)
            E.circle(d, x + ph * 120, 720 + ph * 380, 10, fill=(120, 190, 240))
        E.label(d, "EROSIÓN", 860, 640, 42, E.COLD)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.9), ("zip", s[3] + 0.4, 0.8),
            ("whoosh", s[4] + 0.4, 0.6), ("pop", s[5] + 0.6), ("pop", s[6] + 0.6)]
