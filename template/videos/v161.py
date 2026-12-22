"""Video 161 — ¿Cómo limpia el aire un purificador?  (Temporada 2 · regla vigente: pregunta situada)
Science: a fan inside the purifier draws in room air and pushes it through one or more filters before blowing the
cleaner air back into the room. A coarse first filter catches large particles such as hair and big dust. A HEPA filter is
a dense mat of very fine fibres: particles are caught when they hit or touch the fibres (impaction, interception,
diffusion) and stay stuck. Many purifiers also have an activated-carbon filter whose tiny pores hold gases and odours.
The room air passes through again and again, so the amount of airborne particles goes down.
Sources: Live Science "How do air purifiers work?"; IQAir "How do air purifiers work?".
Not claimed: 99.97 % at 0.3 microns, removal of viruses, air changes per hour, brands.
"""
import math
import random

ID = "161"
TITLE = "¿Cómo limpia el aire un purificador?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué hay menos polvo en el aire con un purificador?",
    "Un ventilador escondido adentro aspira el aire del cuarto.",
    "Primero, un filtro grueso atrapa pelos y polvo grande.",
    "Luego cruza un filtro HEPA, una maraña de fibras finísimas y apretadas.",
    "Las partículas pequeñas chocan con las fibras y se quedan pegadas.",
    "Muchos llevan carbón activado, que retiene olores y gases.",
    "El aire limpio sale y vuelve a pasar por el filtro muchas veces.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"polvo", "aire", "purificador", "ventilador", "aspira", "cuarto", "filtro", "grueso", "atrapa", "pelos",
            "hepa", "maraña", "fibras", "finísimas", "partículas", "chocan", "pegadas", "carbón", "activado", "olores",
            "gases", "limpio", "sale", "veces"}

CASE = (210, 216, 226)
CASE_D = (130, 140, 156)
AIR = (150, 200, 245)
DUST = (190, 150, 100)
FIBER = (225, 232, 240)
CARBON = (60, 64, 72)
GAS = (140, 220, 140)

_R = random.Random(161)
DOTS = [(_R.uniform(0, 1), _R.uniform(0, 1), _R.uniform(0, 1)) for _ in range(40)]
FIBERS = []
for _ in range(26):
    x0, y0 = _R.uniform(260, 820), _R.uniform(400, 1100)
    a = _R.uniform(0, math.pi)
    FIBERS.append((x0, y0, a, _R.uniform(160, 340)))


def purifier(E, d, x, y, w, h, fan_u=None):
    E.rrect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 40, CASE_D, outline=CASE, w=4)
    for k in range(9):
        yy = y + h / 2 - 60 - k * 26
        E.line(d, [(x - w / 2 + 30, yy), (x + w / 2 - 30, yy)], (96, 106, 122), 6)
    E.rrect(d, x - w / 2 + 30, y - h / 2 + 24, x + w / 2 - 30, y - h / 2 + 70, 16, (40, 50, 70))
    if fan_u is not None:
        cx, cy = x, y - h / 2 + 160
        E.circle(d, cx, cy, 90, fill=(30, 40, 62), outline=E.AMB, w=5)
        for k in range(5):
            b = fan_u * 9 + k * 2 * math.pi / 5
            E.line(d, [(cx, cy), (cx + 78 * math.cos(b), cy + 78 * math.sin(b))], CASE, 14)
        E.circle(d, cx, cy, 16, fill=E.AMB)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: dust drawn in at the bottom, clean air out the top
        purifier(E, d, 540, 760, 300, 640)
        for k, (a, b, c) in enumerate(DOTS[:24]):
            side = -1 if k % 2 else 1
            ph = (u * 0.5 + c) % 1.0
            x = 540 + side * (480 - 300 * ph)
            y = 450 + b * 600 + (930 - (450 + b * 600)) * ph
            E.circle(d, x, y, 9, fill=DUST)
        for j in range(3):
            ph = (u * 1.2 + j / 3) % 1.0
            for dx in (-80, 0, 80):
                E.arrow(d, 540 + dx, 420 - 70 * ph, 540 + dx, 360 - 70 * ph, AIR, 7, 20)
    elif i == 1:  # a fan inside sucks room air in
        purifier(E, d, 540, 760, 320, 680, fan_u=u)
        for side in (-1, 1):
            for j in range(2):
                ph = (u * 1.1 + j / 2) % 1.0
                xx = 540 + side * (470 - 220 * ph)
                E.arrow(d, xx, 980, xx - side * 60, 980, AIR, 7, 22)
        E.label(d, "VENTILADOR", 540, 340, 46, E.AMB)
    elif i == 2:  # coarse pre-filter stops hair and big dust
        for k, xx in enumerate((380, 600, 800)):
            col = E.AMB if k == 0 else (70, 82, 104)
            E.rrect(d, xx - 30, 420, xx + 30, 1100, 12, (30, 40, 62), outline=col, w=5)
        for yy in range(450, 1100, 60):
            E.line(d, [(352, yy), (408, yy + 30)], E.AMB, 4)
        k = E.ease(t)
        for n, (a, b, c) in enumerate(DOTS[:10]):
            y = 470 + b * 600
            x = 120 + (330 - 120) * min(1.0, k * 1.2 + a * 0.2)
            if n % 3 == 0:
                E.line(d, [(x - 40, y - 10), (x - 10, y + 6), (x + 10, y - 8)], (200, 170, 130), 5)
            else:
                E.circle(d, x, y, 16, fill=DUST)
        E.label(d, "FILTRO GRUESO", 380, 340, 44, E.AMB)
        E.label(d, "PELOS Y POLVO", 220, 1150, 40, DUST)
    elif i == 3:  # HEPA: tangle of very fine fibres
        E.rrect(d, 200, 380, 880, 1130, 30, (24, 34, 56), outline=E.COLD, w=4)
        for (x0, y0, a, ln) in FIBERS:
            pts = []
            for m in range(10):
                s = m / 9 - 0.5
                pts.append((x0 + ln * s * math.cos(a), y0 + ln * s * math.sin(a) + 18 * math.sin(m + u * 2)))
            E.line(d, [(min(860, max(220, px)), min(1110, max(400, py))) for px, py in pts], FIBER, 4)
        E.pill(d, "FILTRO HEPA", 540, 330, 40, bg=E.COLD)
    elif i == 4:  # particles hit fibres and stick
        E.rrect(d, 200, 380, 880, 1130, 30, (24, 34, 56), outline=E.COLD, w=4)
        cl = lambda px, py: (min(860, max(220, px)), min(1110, max(400, py)))
        for (x0, y0, a, ln) in FIBERS[:14]:
            E.line(d, [cl(x0 - ln / 2 * math.cos(a), y0 - ln / 2 * math.sin(a)),
                       cl(x0 + ln / 2 * math.cos(a), y0 + ln / 2 * math.sin(a))], FIBER, 4)
        k = E.ease(t)
        for n, (x0, y0, a, ln) in enumerate(FIBERS[:12]):
            tx, ty = x0, y0
            sx = 90
            x = sx + (tx - sx) * min(1.0, k * 1.3)
            E.circle(d, x, ty, 11, fill=DUST)
        E.label(d, "SE QUEDAN PEGADAS", 540, 1170 - 10, 40, DUST)
    elif i == 5:  # activated carbon holds gases in its pores
        E.rrect(d, 260, 420, 820, 1080, 40, CARBON, outline=(110, 116, 128), w=4)
        for (a, b, c) in DOTS:
            E.circle(d, 290 + a * 500, 450 + b * 600, 14 + 10 * c, fill=(30, 32, 38))
        k = E.ease(t)
        for n, (a, b, c) in enumerate(DOTS[:8]):
            tx, ty = 290 + a * 500, 450 + b * 600
            x = 60 + (tx - 60) * min(1.0, k * 1.2)
            E.circle(d, x - 9, ty, 9, fill=GAS)
            E.circle(d, x + 9, ty, 9, fill=GAS)
        E.label(d, "CARBÓN ACTIVADO", 540, 340, 46, E.AMB)
        E.label(d, "OLORES Y GASES", 540, 1150, 40, GAS)
    elif i == 6:  # clean air comes out, room air passes again and again; fewer particles
        purifier(E, d, 540, 820, 220, 460)
        for j in range(8):
            ang = (j / 8 + u * 0.25) % 1.0 * 2 * math.pi
            px, py = 540 + 380 * math.cos(ang), 720 + 330 * math.sin(ang)
            qx, qy = 540 + 380 * math.cos(ang + 0.25), 720 + 330 * math.sin(ang + 0.25)
            E.arrow(d, px, py, qx, qy, AIR, 7, 22)
        k = E.ease(t)
        left = int(24 * (1 - k)) + 2
        for (a, b, c) in DOTS[:left]:
            E.circle(d, 180 + a * 720, 420 + b * 650, 8, fill=DUST)
        if k > 0.6:
            E.pill(d, "MENOS POLVO", 540, 1130, 40)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("whoosh", s[1] + 0.5, 0.6), ("click", s[2] + 0.6), ("zip", s[3] + 0.4, 0.8),
            ("pop", s[4] + 0.8), ("pop", s[5] + 0.8), ("whoosh", s[6] + 0.5, 0.6)]
