"""Video 170 — ¿Cómo se abre la tapa deportiva de una botella?  (Temporada 2 · regla vigente: pregunta situada · formato Profe Curi E)
Science (push-pull closure): a fixed stem (post) rises through the centre of the cap body. The part you move is a
sleeve-shaped spout that slides over that post. When it is pushed down (closed), the inner wall around the spout hole
sits on the tip of the post and seals it. Pulling the spout up separates the hole from the tip: the seal is broken and
a flow path opens around the post and out through the hole. Pushing it back down reseats the hole on the tip, and a
small bead/projection holds the spout stably in the closed position.
Sources: patent JP3211486U (Obrist Closures, "Improvements in or on push-pull closures"); patent US6523711 background.
Not claimed: materials, dimensions, silicone-valve squeeze caps, that every brand uses this exact design.
"""
import math

ID = "170"
TITLE = "¿Cómo se abre la tapa deportiva de una botella?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
VISUAL_FORMAT = "profe-curi-e"
LINES = [
    "¿Por qué la tapa deportiva suelta agua solo cuando la jalas?",
    "Por dentro, justo en el centro, hay un poste fijo.",
    "La boquilla que mueves es un capuchón que cubre ese poste.",
    "Cerrada, la punta del poste tapa el agujero de la boquilla.",
    "Al jalar, la boquilla sube y se despega de esa punta.",
    "Queda un espacio alrededor del poste, y el agua sale por el agujero.",
    "Al empujarla, la punta vuelve a sellar el agujero.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"tapa", "deportiva", "agua", "jalas", "centro", "poste", "fijo", "boquilla", "capuchón", "punta",
            "agujero", "jalar", "sube", "despega", "espacio", "sale", "empujarla", "sellar"}
# Profe Curi points at: the fixed post (1), the post tip sealing the hole (3), the water leaving around the post (5).
GESTURES = {1: (700, 640), 3: (700, 470), 5: (700, 420)}

PLAST, PLAST_D, PLAST_H = (40, 170, 160), (18, 95, 90), (130, 225, 215)   # spout (teal)
BODY, BODY_D, BODY_H = (225, 230, 238), (140, 148, 160), (250, 252, 255)  # fixed cap body
POST, POST_D, POST_H = (255, 176, 32), (170, 110, 15), (255, 215, 130)     # fixed post (amber, highlighted)
WATER, WATER_D = (80, 160, 240), (40, 100, 190)
CAVITY = (16, 24, 40)
BOTTLE, BOTTLE_D = (150, 200, 235), (80, 130, 175)


def ell(E, d, cx, cy, rx, ry, fill, outline=None, w=2):
    d.ellipse(E.P(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill, outline=outline, width=w * E.S if outline else 0)


def cyl(E, d, x0, x1, y0, y1, base, dark, hi, top=True):
    """Vertical cylinder: shaded strips across the width plus an elliptical top face (3D projection)."""
    n = 16
    for k in range(n):
        a = -math.pi / 2 + math.pi * (k + 0.5) / n
        lit = 0.5 + 0.5 * math.cos(a + 0.6)
        xa, xb = x0 + (x1 - x0) * k / n, x0 + (x1 - x0) * (k + 1) / n + 1
        E.poly(d, [(xa, y0), (xb, y0), (xb, y1), (xa, y1)], fill=E.mix(dark, hi, lit))
    ry = (x1 - x0) * 0.16
    ell(E, d, (x0 + x1) / 2, y1, (x1 - x0) / 2, ry, E.mix(dark, hi, 0.35))
    if top:
        ell(E, d, (x0 + x1) / 2, y0, (x1 - x0) / 2, ry, E.mix(dark, hi, 0.8))


def section(E, d, lift, water=0.0, u=0.0):
    """Cut-away of the push-pull cap. lift: 0 closed .. 1 open (spout raised). water: flow amount 0..1."""
    cx = 700
    # bottle neck and fixed body (cut in half: back wall shaded, cut faces light)
    cyl(E, d, 540, 860, 760, 1080, BODY, BODY_D, BODY_H, top=False)
    E.poly(d, [(575, 770), (825, 770), (825, 1070), (575, 1070)], fill=CAVITY)
    if water > 0:
        E.poly(d, [(575, 860), (825, 860), (825, 1070), (575, 1070)], fill=WATER_D)
    # fixed outlet tube of the body around the post
    E.poly(d, [(620, 640), (640, 640), (640, 780), (620, 780)], fill=BODY_H)
    E.poly(d, [(760, 640), (780, 640), (780, 780), (760, 780)], fill=BODY_H)
    ell(E, d, cx, 640, 80, 14, None, BODY_D, 3)
    # spout sleeve, raised by lift
    dy = -95 * lift
    top = 450 + dy
    cyl(E, d, 600, 800, top, 720 + dy, PLAST, PLAST_D, PLAST_H)
    E.poly(d, [(625, top + 30), (775, top + 30), (775, 720 + dy), (625, 720 + dy)], fill=E.mix(CAVITY, PLAST_D, 0.25))
    # hole in the top of the spout
    ell(E, d, cx, top, 22, 6, CAVITY)
    E.poly(d, [(678, top), (722, top), (722, top + 30), (678, top + 30)], fill=E.mix(CAVITY, PLAST_D, 0.25))
    # water inside the spout when open
    if water > 0:
        h = (720 + dy - (top + 30)) * min(1.0, water)
        E.poly(d, [(645, 720 + dy - h), (755, 720 + dy - h), (755, 760), (645, 760)], fill=WATER)
        E.poly(d, [(575, 760), (825, 760), (825, 870), (575, 870)], fill=WATER_D)
    # fixed post (amber) from the base up to its tip
    cyl(E, d, 684, 716, 470, 1060, POST, POST_D, POST_H, top=False)
    E.circle(d, cx, 470, 16, fill=POST_H)
    if water > 0.3:  # stream leaving the hole
        for j in range(6):
            f = (u * 1.2 + j / 6) % 1.0
            E.circle(d, cx + 18 * math.sin(j * 2.1) * f, top - 10 - 200 * f, 11 * (1 - 0.4 * f), fill=WATER)


def bottle(E, d, lift, u):
    cx = 700
    cyl(E, d, 560, 840, 640, 1150, BOTTLE, BOTTLE_D, (215, 235, 250))
    E.poly(d, [(575, 760), (825, 760), (825, 1140), (575, 1140)], fill=E.mix(BOTTLE, WATER, 0.6))
    ell(E, d, cx, 760, 125, 22, E.mix(BOTTLE, WATER, 0.3))
    cyl(E, d, 600, 800, 540, 650, BODY, BODY_D, BODY_H)
    for j in range(5):
        x = 612 + 40 * j
        E.line(d, [(x, 560), (x, 640)], BODY_D, 3)
    dy = -70 * lift
    cyl(E, d, 640, 760, 420 + dy, 560, PLAST, PLAST_D, PLAST_H)
    ell(E, d, cx, 420 + dy, 14, 5, CAVITY)
    return 420 + dy


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    k = E.ease(t)
    if i == 0:  # in action from frame 0: the spout pops up and water squirts out
        ph = (u % 2.2) / 2.2
        lift = E.ease(min(1.0, ph * 4))
        top = bottle(E, d, lift, u)
        if lift > 0.5:
            for j in range(7):
                f = (u * 1.4 + j / 7) % 1.0
                E.circle(d, 700 + 120 * f * math.sin(0.4 + j * 0.15), top - 15 - 220 * f + 160 * f * f, 12, fill=WATER)
        E.arrow(d, 880, 520, 880, 400, E.AMB, 8, 26)
        E.label(d, "JALAS", 880, 590, 38, E.AMB)
    elif i == 1:  # inside, right in the centre, there is a fixed post
        section(E, d, 0.0)
        glow = 0.5 + 0.5 * math.sin(u * 5)
        E.line(d, [(684, 470), (684, 1060)], E.mix(POST, (255, 255, 255), glow), 4)
        E.label(d, "POSTE FIJO", 910, 860, 38, E.AMB)
        E.arrow(d, 880, 820, 735, 720, E.AMB, 6, 22)
    elif i == 2:  # the spout you move is a cap that covers that post
        lift = 0.5 + 0.5 * math.sin(u * 2.4)
        section(E, d, 0.35 * lift)
        E.label(d, "BOQUILLA", 700, 330, 40, PLAST_H)
        E.arrow(d, 880, 560, 880, 450, PLAST_H, 6, 22)
        E.arrow(d, 880, 600, 880, 700, PLAST_H, 6, 22)
    elif i == 3:  # closed: the post tip plugs the hole of the spout
        section(E, d, 0.0)
        E.circle(d, 700, 455, 34 + 4 * math.sin(u * 5), outline=E.AMB, w=4)
        E.pill(d, "SELLADO", 880, 330, 36)
    elif i == 4:  # pulling: the spout rises and comes off that tip
        section(E, d, k)
        E.arrow(d, 860, 520, 860, 380, E.AMB, 8, 26)
        E.label(d, "SUBE", 930, 560, 38, E.AMB)
        if k > 0.6:
            E.label(d, "SE DESPEGA", 470, 300, 36, E.WHITE)
    elif i == 5:  # a gap opens around the post and water leaves through the hole
        section(E, d, 1.0, water=min(1.0, 0.2 + t * 1.5), u=u)
        for j in range(3):
            f = (u * 0.8 + j / 3) % 1.0
            y = 700 - 260 * f
            E.arrow(d, 662, y + 40, 662, y, WATER, 5, 16)
            E.arrow(d, 738, y + 40, 738, y, WATER, 5, 16)
        E.label(d, "AGUA", 900, 420, 40, WATER)
    elif i == 6:  # pushing: the tip seals the hole again
        section(E, d, 1.0 - k, water=max(0.0, 1.0 - 2 * t), u=u)
        E.arrow(d, 860, 380, 860, 520, E.AMB, 8, 26)
        if k > 0.9:
            E.pill(d, "CERRADO", 880, 330, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.3), ("pop", s[1] + 0.6), ("whoosh", s[2] + 0.5, 0.6), ("click", s[3] + 0.7),
            ("pop", s[4] + 0.6), ("whoosh", s[5] + 0.5, 0.6), ("click", s[6] + 0.9)]
