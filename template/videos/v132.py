"""Video 132 — ¿Por qué duele la cabeza al comer helado rápido?  (Temporada 2 · regla vigente: pregunta situada)
Science: "brain freeze" starts when something very cold touches the palate (roof of the mouth) or back of the throat.
The cold makes the blood vessels there constrict and then quickly dilate to bring back warm blood. Pain receptors detect
this sudden change and the signal travels along the trigeminal nerve, which also carries sensation from the forehead
and face, so the brain feels it as pain in the forehead (referred pain). Warming the palate, e.g. pressing the tongue
against it, eases it.
Sources: Johns Hopkins Medicine "How to Ease Brain Freeze"; Houston Methodist; BrainFacts.org.
Not claimed: duration in seconds, prevalence, link with migraine, which exact artery is involved.
"""
import math

ID = "132"
TITLE = "¿Por qué duele la cabeza al comer helado rápido?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué te duele la cabeza al comer helado muy rápido?",
    "El helado frío toca el paladar, el techo de tu boca.",
    "Ahí hay vasos sanguíneos que se enfrían de golpe y se cierran.",
    "Luego se abren rápido para traer sangre tibia y recuperar calor.",
    "Ese cambio brusco lo detecta un nervio de la cara: el trigémino.",
    "El cerebro lo siente como dolor en la frente.",
    "Se calma si calientas el paladar con la lengua.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"duele", "cabeza", "helado", "rápido", "frío", "paladar", "techo", "boca", "vasos", "sanguíneos", "enfrían",
            "cierran", "abren", "sangre", "tibia", "calor", "nervio", "trigémino", "cerebro", "dolor", "frente",
            "calma", "lengua"}

SKIN = (232, 180, 150)
SKIN_D = (200, 145, 115)
CREAM = (250, 205, 225)
CONE = (214, 160, 90)
MOUTH = (150, 50, 70)
BLOOD = (220, 60, 70)
NERVE = (255, 220, 90)


def profile(E, d, x, y, s, open_m=0.0):
    """Head in profile facing right; (x, y) = center of the head."""
    E.circle(d, x, y, 220 * s, fill=SKIN)
    E.poly(d, [(x + 180 * s, y - 40 * s), (x + 270 * s, y + 40 * s), (x + 190 * s, y + 60 * s)], fill=SKIN)  # nose
    E.rrect(d, x - 120 * s, y + 150 * s, x + 80 * s, y + 330 * s, 40 * s, fill=SKIN)  # neck
    E.circle(d, x + 110 * s, y - 60 * s, 16 * s, fill=(40, 40, 50))  # eye
    mh = 20 * s + 60 * s * open_m
    E.rrect(d, x + 130 * s, y + 90 * s, x + 220 * s, y + 90 * s + mh, 18 * s, fill=MOUTH)


def ice_cream(E, d, x, y, s):
    E.poly(d, [(x - 50 * s, y), (x + 50 * s, y), (x, y + 150 * s)], fill=CONE)
    E.circle(d, x, y - 30 * s, 62 * s, fill=CREAM)


def mouth_cut(E, d, frost=0.0):
    """Cross-section of the mouth: palate arch on top, tongue below."""
    E.rrect(d, 120, 340, 960, 1060, 80, fill=E.mix(SKIN_D, E.BG1, 0.3))
    pal = [(140 + 40 * j, 560 - 140 * math.sin(math.pi * j / 20)) for j in range(21)]
    E.line(d, pal, E.mix(E.HOT, E.COLD, frost), 28)
    E.poly(d, [(200, 900), (880, 900), (820, 760), (300, 740)], fill=(220, 100, 110))  # tongue
    E.label(d, "PALADAR", 540, 360, 40, E.WHITE)


def vessel(E, d, x0, x1, y, width, col):
    E.rrect(d, x0, y - width / 2, x1, y + width / 2, width / 2, fill=E.mix(col, E.BG1, 0.2))
    E.rrect(d, x0 + 6, y - width / 2 + 6, x1 - 6, y + width / 2 - 6, max(2, width / 2 - 6), fill=col)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: big fast bites of ice cream, a jolt of pain in the forehead
        profile(E, d, 460, 640, 1.2, 0.5 + 0.5 * math.sin(u * 9))
        bx = 860 - 60 * abs(math.sin(u * 4.5))
        ice_cream(E, d, bx, 780, 1.2)
        k = 0.5 + 0.5 * math.sin(u * 10)
        for j in range(5):
            a = -2.2 + j * 0.35
            E.line(d, [(600 + 140 * math.cos(a), 480 + 140 * math.sin(a)), (600 + (175 + 25 * k) * math.cos(a),
                                                                            480 + (175 + 25 * k) * math.sin(a))], E.HOT, 10)
    elif i == 1:  # cold ice cream touches the palate, the roof of your mouth
        k = E.ease(t)
        mouth_cut(E, d, k)
        cx = 1000 - 360 * k
        E.circle(d, cx, 560, 90, fill=CREAM)
        for j in range(6):
            a = j * math.pi / 3 + u
            E.line(d, [(cx + 100 * math.cos(a), 560 + 100 * math.sin(a)), (cx + 130 * math.cos(a), 560 + 130 * math.sin(a))],
                   E.COLD, 6)
        E.pill(d, "FRÍO EN EL PALADAR", 540, 1150, 36)
    elif i == 2:  # blood vessels there chill suddenly and close up
        k = E.ease(t)
        for j, y in enumerate((520, 720, 920)):
            vessel(E, d, 160, 920, y, 120 - 80 * k, E.mix(BLOOD, E.COLD, 0.5 * k))
        for j in range(8):
            yy = 380 + ((u * 200 + j * 50) % 120)
            E.circle(d, 200 + 90 * j, yy, 10, fill=E.COLD)
        E.label(d, "VASOS SANGUÍNEOS", 540, 330, 40, E.WHITE)
        E.pill(d, "SE CIERRAN", 540, 1150, 36)
    elif i == 3:  # then they open fast to bring warm blood back
        k = E.ease(t)
        for y in (520, 720, 920):
            vessel(E, d, 160, 920, y, 40 + 110 * k, E.mix(E.mix(BLOOD, E.COLD, 0.5), BLOOD, k))
            for j in range(3):
                xx = 180 + ((u * 420 + j * 250) % 720)
                E.circle(d, xx, y, 12 + 20 * k, fill=E.mix(BLOOD, E.AMB, 0.4))
        E.label(d, "SANGRE TIBIA", 540, 330, 44, E.HOT)
        E.pill(d, "SE ABREN RÁPIDO", 540, 1150, 36)
    elif i == 4:  # a nerve of the face detects the sudden change: the trigeminal
        profile(E, d, 460, 640, 1.2, 0.2)
        k = E.ease(t)
        path = [(700, 760), (620, 700), (560, 600), (520, 470), (560, 400)]
        n = max(2, int(2 + 3 * k))
        E.line(d, path[:n], NERVE, 12)
        ph = (u * 1.5) % 1.0
        idx = min(len(path) - 1, int(ph * (n - 1)))
        E.circle(d, path[idx][0], path[idx][1], 20, fill=E.WHITE)
        E.label(d, "NERVIO", 820, 560, 44, NERVE)
        E.pill(d, "TRIGÉMINO", 540, 1150, 36)
    elif i == 5:  # the brain feels it as pain in the forehead
        profile(E, d, 460, 640, 1.2, 0.2)
        k = 0.5 + 0.5 * math.sin(u * 8)
        E.circle(d, 620, 470, 70 + 30 * k, fill=E.mix(SKIN, E.HOT, 0.4 + 0.4 * k))
        for j in range(5):
            a = -2.4 + j * 0.4
            E.line(d, [(620 + 130 * math.cos(a), 470 + 130 * math.sin(a)), (620 + 180 * math.cos(a), 470 + 180 * math.sin(a))],
                   E.HOT, 10)
        E.label(d, "FRENTE", 860, 380, 44, E.HOT)
        E.pill(d, "DOLOR EN LA FRENTE", 540, 1150, 36)
    elif i == 6:  # it eases if you warm the palate with your tongue
        k = E.ease(t)
        E.rrect(d, 120, 340, 960, 1060, 80, fill=E.mix(SKIN_D, E.BG1, 0.3))
        pal = [(140 + 40 * j, 560 - 140 * math.sin(math.pi * j / 20)) for j in range(21)]
        E.line(d, pal, E.mix(E.COLD, E.HOT, k), 28)
        up = 160 * k
        E.poly(d, [(200, 900 - up * 0.4), (880, 900 - up * 0.4), (800, 620 - up * 0.9), (300, 620 - up * 0.9)],
               fill=(220, 100, 110))
        for j in range(4):
            E.wave(d, 360 + 110 * j, 600 - up * 0.9, 360 + 110 * j, 450, 40, 8, E.mix(E.BG1, E.HOT, k), 5, u * 8, head=False)
        E.label(d, "LENGUA", 540, 960, 40, E.WHITE)
        E.pill(d, "CALIENTA EL PALADAR", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.3), ("whoosh", s[1] + 0.4, 0.6), ("zip", s[2] + 0.4, 0.8), ("whoosh", s[3] + 0.4, 0.6),
            ("click", s[4] + 0.5), ("pop", s[5] + 0.5), ("whoosh", s[6] + 0.4, 0.6)]
