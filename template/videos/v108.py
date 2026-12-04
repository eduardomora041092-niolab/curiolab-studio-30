"""Video 108 — ¿Por qué se corta la leche con limón?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: most milk protein is casein, which forms tiny clusters (micelles) spread through the liquid. In normal milk
their surface carries a negative electric charge, so the clusters repel each other and stay dispersed and the milk looks
smooth. Lemon juice contains citric acid; the acid lowers the pH and neutralises those charges. With nothing pushing
them apart, the clusters stick together into lumps (curds); the liquid left is the whey.
Sources: Virtual Labs "Isoelectric precipitation of proteins: casein from milk"; Science News Today "Why does milk curdle
when lemon juice is added?"; Scientific American "A milk-curdling activity".
Not claimed: exact pH (isoelectric point ~4.6 left out), amounts of lemon, effect of heat, kappa-casein "hairy layer"
(simplified as "charges").
"""
import math

ID = "108"
TITLE = "¿Por qué se corta la leche con limón?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Qué hace el limón cuando cae en la leche?",
    "La leche tiene proteínas llamadas caseínas, agrupadas en bolitas diminutas.",
    "Esas bolitas tienen carga eléctrica negativa y se repelen entre sí.",
    "Por eso flotan separadas y la leche se ve lisa.",
    "El jugo de limón tiene ácido cítrico, que neutraliza esas cargas.",
    "Sin cargas que las separen, las bolitas se pegan y forman grumos.",
    "Así la leche se corta en grumos y suero.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"limón", "leche", "proteínas", "caseínas", "bolitas", "diminutas", "carga", "negativa", "repelen",
            "separadas", "lisa", "jugo", "ácido", "cítrico", "neutraliza", "cargas", "pegan", "grumos", "corta",
            "suero"}

MILK = (238, 240, 245)
MILK_D = (200, 205, 215)
LEMON = (250, 225, 60)
LEMON_D = (210, 180, 30)
GLASS = (150, 190, 230)
CAS = (120, 170, 255)
NEG = (90, 170, 255)
ACID = (255, 120, 90)
WHEY = (220, 225, 170)


def glass(E, d, cx, top, bot, w, level, col, lumps=0.0, u=0.0):
    E.poly(d, [(cx - w, top), (cx + w, top), (cx + w * 0.82, bot), (cx - w * 0.82, bot)],
           fill=E.mix((11, 18, 32), GLASS, 0.25))
    y = top + (bot - top) * (1 - level)
    f = lambda yy: w - (w - w * 0.82) * (yy - top) / (bot - top)
    E.poly(d, [(cx - f(y) + 10, y), (cx + f(y) - 10, y), (cx + f(bot) - 10, bot - 8), (cx - f(bot) + 10, bot - 8)],
           fill=col)
    if lumps > 0:
        for k in range(int(4 + 14 * lumps)):
            a = k * 2.399
            x = cx + (f(bot) - 60) * (((k * 0.618) % 1.0) * 2 - 1)
            yy = y + 30 + ((k * 47) % 100) / 100 * (bot - y - 60) + 6 * math.sin(u * 2 + a)
            E.circle(d, x, yy, 10 + 16 * lumps * (0.6 + 0.4 * (k % 3) / 2), fill=MILK if col != MILK else MILK_D)


def lemon_half(E, d, x, y, r, tilt=0.0):
    E.circle(d, x, y, r, fill=LEMON_D)
    E.circle(d, x, y, r * 0.86, fill=LEMON)
    for k in range(8):
        a = tilt + k * math.pi / 4
        E.line(d, [(x, y), (x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a))], LEMON_D, 4)


def micelle(E, d, x, y, r, charges=1.0, col=CAS):
    E.circle(d, x, y, r, fill=col)
    if charges > 0.05:
        c = E.mix(col, NEG, 1.0)
        for k in range(6):
            a = k * math.pi / 3
            mx, my = x + (r + 18) * math.cos(a), y + (r + 18) * math.sin(a)
            E.line(d, [(mx - 9 * charges, my), (mx + 9 * charges, my)], (255, 255, 255), 5)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: lemon drops falling into milk, lumps already forming
        glass(E, d, 540, 560, 1140, 260, 0.75, MILK, lumps=min(1.0, 0.2 + u / max(1.0, L)), u=u)
        lemon_half(E, d, 760, 400, 90, u)
        for k in range(4):
            t = (u * 1.4 + k * 0.25) % 1.0
            E.circle(d, 700 - 30 * k, 500 + 220 * t, 12, fill=LEMON)
        E.label(d, "LIMÓN", 900, 300, 44, color=LEMON)
    elif i == 1:  # casein proteins in tiny clusters
        E.circle(d, 540, 700, 360, fill=E.mix((11, 18, 32), MILK, 0.18))
        for k in range(9):
            a = k * 2.399 + u * 0.3
            rr = 60 + (k * 71) % 250
            micelle(E, d, 540 + rr * math.cos(a), 700 + rr * math.sin(a), 34, charges=0)
        E.label(d, "CASEÍNAS", 540, 1110, 50, color=CAS)
    elif i == 2:  # negative charges, they repel
        sep = 260 + 40 * math.sin(u * 4)
        for sgn in (-1, 1):
            x = 540 + sgn * sep / 2
            micelle(E, d, x, 700, 90, charges=1.0)
            E.arrow(d, x + sgn * 120, 700, x + sgn * 230, 700, E.AMB, 8, 26)
        E.label(d, "CARGA NEGATIVA", 540, 480, 46, color=NEG)
        E.label(d, "SE REPELEN", 540, 960, 48, color=E.AMB)
    elif i == 3:  # they float apart: smooth milk
        glass(E, d, 540, 480, 1120, 280, 0.85, MILK)
        for k in range(8):
            a = k * 2.399 + u * 0.4
            x = 540 + 170 * math.sin(a)
            y = 820 + 200 * math.cos(a * 1.3)
            E.circle(d, x, y, 14, fill=CAS)
        E.label(d, "LISA", 840, 400, 48, color=E.WHITE)
    elif i == 4:  # citric acid neutralises the charges
        p = min(1.0, u / max(0.8, L * 0.8))
        lemon_half(E, d, 210, 520, 110, u)
        E.label(d, "ÁCIDO CÍTRICO", 260, 700, 40, color=ACID)
        micelle(E, d, 700, 720, 120, charges=1.0 - p)
        for k in range(6):
            t = (u * 0.9 + k / 6) % 1.0
            E.circle(d, 340 + 260 * t, 560 + 160 * t + 30 * math.sin(k), 12, fill=ACID)
        E.label(d, "SIN CARGA", 700, 960, 46, color=E.AMB)
    elif i == 5:  # without charges, clusters stick into lumps
        p = min(1.0, u / max(0.8, L * 0.8))
        for k in range(7):
            a = k * 2 * math.pi / 7
            rr = 300 * (1 - p) + 80
            micelle(E, d, 540 + rr * math.cos(a), 720 + rr * math.sin(a), 60, charges=0, col=MILK_D)
        micelle(E, d, 540, 720, 60, charges=0, col=MILK_D)
        E.label(d, "GRUMOS", 540, 1110, 50, color=E.AMB)
    elif i == 6:  # curds and whey
        glass(E, d, 540, 480, 1120, 280, 0.85, WHEY, lumps=1.0, u=u)
        E.label(d, "GRUMOS", 260, 400, 46, color=MILK)
        E.label(d, "SUERO", 840, 400, 46, color=WHEY)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.3), ("click", s[1] + 0.6), ("zip", s[2] + 0.5, 0.6), ("whoosh", s[3] + 0.5, 0.6),
            ("pop", s[4] + 0.7), ("click", s[5] + 0.8), ("pop", s[6] + 0.6)]
