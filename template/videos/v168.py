"""Video 168 — ¿Por qué los girasoles jóvenes siguen al Sol?  (Temporada 2 · regla vigente: pregunta situada)
Science: growing sunflowers begin the day facing east, swing west during the day and turn back east at night. While
tracking the sun, the east side of the stem grows faster than the west side, bending the stem westward; at night the
west side grows faster and the head swings back east. The internal circadian clock, acting on growth hormones,
times this. As the plant matures, growth slows, the movement stops and the flower settles facing east; east-facing
flowers warm up faster in the morning and receive more pollinator visits.
Source: UC Davis news on Atamian et al., Science 2016 ("Sunflowers move by the clock").
Not claimed: the "five times" figure, the specific hormone, that mature flowers track the sun.
"""
import math

ID = "168"
TITLE = "¿Por qué los girasoles jóvenes siguen al Sol?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué los girasoles jóvenes giran mirando al Sol durante el día?",
    "Al amanecer, la planta joven mira hacia el este.",
    "De día, el lado este del tallo crece más rápido.",
    "Así el tallo se dobla hacia el oeste, siguiendo al Sol.",
    "De noche crece más el lado oeste y vuelve al este.",
    "Un reloj interno de la planta marca ese ritmo.",
    "De adulta, se queda mirando al este y recibe más insectos.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"girasoles", "jóvenes", "giran", "sol", "día", "amanecer", "este", "tallo", "crece", "rápido", "dobla",
            "oeste", "noche", "reloj", "interno", "ritmo", "adulta", "insectos"}

SUN = (255, 205, 60)
STEM = (70, 160, 70)
PETAL = (250, 200, 30)
GROUND = (90, 130, 60)


def sky(E, d, night=False):
    top, bot = ((10, 14, 40), (30, 40, 80)) if night else ((70, 130, 200), (160, 200, 240))
    for k in range(10):
        y0 = 260 + 93 * k
        E.poly(d, [(0, y0), (1080, y0), (1080, y0 + 94), (0, y0 + 94)], fill=E.mix(top, bot, k / 9))
    E.poly(d, [(0, 1080), (1080, 1080), (1080, 1190), (0, 1190)], fill=GROUND)
    E.label(d, "ESTE", 110, 1135, 34, E.WHITE)
    E.label(d, "OESTE", 960, 1135, 34, E.WHITE)


def sun_pos(f):  # f: 0 = sunrise (east, left) .. 1 = sunset (west, right)
    a = math.pi * (1 - f)
    return 540 + 430 * math.cos(a), 900 - 560 * math.sin(a)


def flower(E, d, bx, by, bend, face, scale=1.0):
    # bend: -1 (towards east/left) .. +1 (towards west/right); face: direction the head points
    h = 520 * scale
    tip = (bx + 220 * bend * scale, by - h + 60 * abs(bend))
    pts = []
    for s in range(21):
        f = s / 20
        pts.append((bx + (tip[0] - bx) * f ** 2, by - (by - tip[1]) * f))
    E.line(d, pts, STEM, int(18 * scale))
    hx, hy = tip[0] + 60 * face * scale, tip[1] - 20 * scale
    for k in range(12):
        a = k * math.pi / 6
        E.circle(d, hx + 70 * scale * math.cos(a) * (0.55 if abs(face) > 0.5 else 1.0), hy + 70 * scale * math.sin(a), 30 * scale, fill=PETAL)
    E.circle(d, hx, hy, 46 * scale, fill=(110, 70, 30))
    return hx, hy


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: sun crosses the sky and the young head follows it
        sky(E, d)
        f = 0.15 + 0.7 * ((u * 0.25) % 1.0)
        sx, sy = sun_pos(f)
        E.circle(d, sx, sy, 55, fill=SUN)
        b = 2 * f - 1
        flower(E, d, 540, 1080, 0.8 * b, -1 if b < 0 else 1, 0.75)
    elif i == 1:  # at dawn the young plant faces east
        sky(E, d)
        sx, sy = sun_pos(0.02 + 0.06 * t)
        E.circle(d, sx, sy, 55, fill=SUN)
        flower(E, d, 540, 1080, -0.7, -1)
        E.label(d, "AMANECER", 540, 340, 44, E.WHITE)
    elif i == 2:  # by day the east side of the stem grows faster
        E.rrect(d, 380, 320, 700, 1160, 30, (20, 40, 30))
        k = E.ease(t)
        for s in range(8):  # east (left) cells taller than west (right) cells
            hE = 80 + 18 * k
            hW = 80
            E.rrect(d, 420, 1140 - (s + 1) * hE, 535, 1140 - s * hE - 6, 10, STEM)
            E.rrect(d, 545, 1140 - (s + 1) * hW, 660, 1140 - s * hW - 6, 10, E.mix(STEM, (20, 40, 30), 0.35))
        E.label(d, "ESTE", 300, 820, 40, E.AMB)
        E.label(d, "OESTE", 800, 820, 40, E.WHITE)
        E.arrow(d, 300, 760, 300, 540, E.AMB, 8, 26)
        E.label(d, "CRECE MÁS", 230, 480, 36, E.AMB)
    elif i == 3:  # so the stem bends west following the sun
        sky(E, d)
        f = 0.2 + 0.7 * E.ease(t)
        sx, sy = sun_pos(f)
        E.circle(d, sx, sy, 55, fill=SUN)
        b = 2 * f - 1
        flower(E, d, 540, 1080, 0.8 * b, -1 if b < 0 else 1, 0.75)
        E.arrow(d, 380, 320, 700, 320, E.AMB, 8, 28)
    elif i == 4:  # at night the west side grows more and it swings back east
        sky(E, d, night=True)
        for j in range(14):
            E.circle(d, 60 + (j * 173) % 960, 300 + (j * 97) % 380, 4, fill=E.WHITE)
        b = 0.8 - 1.6 * E.ease(t)
        flower(E, d, 540, 1080, 0.8 * b, -1 if b < 0 else 1)
        E.arrow(d, 700, 380, 380, 380, E.COLD, 8, 28)
        E.label(d, "CRECE EL LADO OESTE", 540, 460, 38, E.COLD)
    elif i == 5:  # an internal clock sets the rhythm
        cx, cy = 540, 700
        E.circle(d, cx, cy, 260, fill=(30, 40, 60), outline=E.WHITE, w=6)
        for k in range(12):
            a = k * math.pi / 6
            E.line(d, [(cx + 220 * math.cos(a), cy + 220 * math.sin(a)), (cx + 245 * math.cos(a), cy + 245 * math.sin(a))], E.WHITE, 6)
        a = -math.pi / 2 + u * 1.6
        E.line(d, [(cx, cy), (cx + 190 * math.cos(a), cy + 190 * math.sin(a))], E.AMB, 10)
        E.circle(d, cx + 120, cy - 120, 40, fill=SUN)
        E.circle(d, cx - 120, cy + 120, 36, fill=(200, 210, 230))
        E.circle(d, cx - 105, cy + 108, 30, fill=(30, 40, 60))
        E.label(d, "RELOJ INTERNO", 540, 1060, 46, E.AMB)
    elif i == 6:  # mature flower stays facing east and gets more insects
        sky(E, d)
        E.circle(d, 140, 780, 55, fill=SUN)
        hx, hy = flower(E, d, 600, 1080, -0.5, -1, 1.1)
        for j in range(5):
            ph = (u * 0.5 + j / 5) % 1.0
            bx = hx - 300 + 300 * ph + 40 * math.sin(u * 4 + j)
            by = hy - 160 + 60 * math.sin(u * 3 + j * 1.7)
            E.circle(d, bx, by, 14, fill=(250, 200, 40))
            E.line(d, [(bx - 10, by), (bx + 10, by)], (20, 20, 20), 5)
        if t > 0.4:
            E.pill(d, "MIRA AL ESTE", 760, 1010, 44)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.6), ("pop", s[2] + 0.6), ("whoosh", s[3] + 0.5, 0.6),
            ("whoosh", s[4] + 0.6, 0.6), ("click", s[5] + 0.8), ("pop", s[6] + 0.8)]
