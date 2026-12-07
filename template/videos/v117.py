"""Video 117 — ¿Cómo late el corazón?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: each heartbeat starts in the sinoatrial (sinus) node, a small group of cells at the top of the right atrium that
acts as the heart's natural pacemaker and fires electrical impulses on its own, without conscious control. The impulse
spreads through the atria, which contract and push blood into the ventricles. At the atrioventricular node the signal
is briefly delayed, then it spreads through the ventricles, which contract strongly: the right ventricle sends blood to
the lungs and the left ventricle to the rest of the body. Then the cycle repeats.
Sources: NHLBI "How the Heart Beats"; Johns Hopkins Medicine "Anatomy and Function of the Heart's Electrical System";
Science News Explores "Anatomy of a heartbeat".
Not claimed: heart-rate figures, voltages, conduction speeds, autonomic nervous control, diseases.
"""
import math

ID = "117"
TITLE = "¿Cómo late el corazón?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué tu corazón late solo, sin que se lo pidas?",
    "En su parte de arriba hay un marcapasos natural.",
    "Ese grupo de células lanza una pequeña señal eléctrica.",
    "La señal llega primero a las aurículas, que se contraen.",
    "Así empujan la sangre hacia los ventrículos, abajo.",
    "Tras una pausa breve, los ventrículos se contraen con fuerza.",
    "Mandan la sangre a los pulmones y al cuerpo, y todo se repite.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"corazón", "late", "solo", "marcapasos", "natural", "células", "señal", "eléctrica", "aurículas",
            "contraen", "sangre", "ventrículos", "pausa", "fuerza", "pulmones", "cuerpo", "repite"}

MUS = (190, 52, 66)
MUS_L = (226, 92, 100)
BLOOD = (150, 20, 36)
SPARK = (255, 210, 80)

RA = [(300, 430), (505, 430), (505, 610), (300, 610)]
LA = [(575, 430), (780, 430), (780, 610), (575, 610)]
RV = [(300, 630), (530, 630), (530, 990), (440, 1070), (320, 960)]
LV = [(550, 630), (800, 630), (780, 950), (610, 1100), (550, 1010)]
SA = (330, 450)
AV = (540, 625)


def sc(pts, k):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts]


def heart(E, d, ka=1.0, kv=1.0, hl_a=False, hl_v=False, sa_glow=0.0):
    for pts, k, hl, base in ((RV, kv, hl_v, MUS), (LV, kv, hl_v, MUS), (RA, ka, hl_a, MUS_L), (LA, ka, hl_a, MUS_L)):
        q = sc(pts, k)
        E.poly(d, q, fill=E.mix(base, E.AMB, 0.45) if hl else base)
        E.poly(d, sc(pts, k * 0.8), fill=BLOOD)
    # great vessels leave the ventricles: pulmonary artery (right ventricle) and aorta (left ventricle)
    E.line(d, [(524, 660), (524, 380), (400, 320)], (90, 120, 200), 26)
    E.line(d, [(556, 660), (556, 350), (690, 310)], (220, 80, 90), 28)
    r = 18 + 10 * sa_glow
    if sa_glow > 0:
        E.circle(d, SA[0], SA[1], r + 16, outline=SPARK, w=6)
    E.circle(d, SA[0], SA[1], r, fill=SPARK)


def ecg(E, d, u, y=1140):
    pts = []
    for k in range(0, 161):
        x = 140 + k * 5
        ph = ((x - 140) / 800 * 2 + u * 0.9) % 1.0
        v = 0
        if 0.40 < ph < 0.44:
            v = -90 * math.sin((ph - 0.40) / 0.04 * math.pi)
        elif 0.44 < ph < 0.47:
            v = 40 * math.sin((ph - 0.44) / 0.03 * math.pi)
        elif 0.60 < ph < 0.70:
            v = -20 * math.sin((ph - 0.60) / 0.10 * math.pi)
        pts.append((x, y + v))
    E.line(d, pts, (90, 230, 140), 5)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: the heart is already beating
        beat = (u * 1.25) % 1.0
        ka = 1.0 - 0.12 * math.sin(min(1.0, beat / 0.25) * math.pi) if beat < 0.25 else 1.0
        kv = 1.0 - 0.14 * math.sin((beat - 0.3) / 0.3 * math.pi) if 0.3 < beat < 0.6 else 1.0
        heart(E, d, ka, kv, sa_glow=1.0 if beat < 0.1 else 0.0)
        ecg(E, d, u, y=1120)
    elif i == 1:  # at the top there is a natural pacemaker
        g = 0.5 + 0.5 * math.sin(u * 5)
        heart(E, d, sa_glow=g)
        E.arrow(d, 180, 330, SA[0] - 26, SA[1] - 20, E.AMB, 7, 24)
        E.pill(d, "MARCAPASOS NATURAL", 540, 1140, 40)
    elif i == 2:  # that group of cells fires a small electrical signal
        heart(E, d, sa_glow=1.0)
        for k in range(3):
            t = (u * 0.9 + k / 3) % 1.0
            E.circle(d, SA[0], SA[1], 30 + 140 * t, outline=E.mix(SPARK, (30, 40, 60), t), w=7)
        E.label(d, "CÉLULAS", 170, 520, 40, color=SPARK)
        E.pill(d, "SEÑAL ELÉCTRICA", 540, 1140, 40)
    elif i == 3:  # the signal reaches the atria first, which contract
        beat = (u * 1.3) % 1.0
        ka = 1.0 - 0.14 * math.sin(beat * math.pi)
        heart(E, d, ka=ka, hl_a=True, sa_glow=0.6)
        t = min(1.0, (u * 1.3) % 1.0 * 2)
        E.circle(d, SA[0] + (740 - SA[0]) * t, SA[1] + 40 * t, 16, fill=SPARK)
        E.pill(d, "AURÍCULAS", 540, 1140, 44)
    elif i == 4:  # they push the blood down into the ventricles
        beat = (u * 1.1) % 1.0
        heart(E, d, ka=1.0 - 0.12 * math.sin(beat * math.pi), kv=1.02)
        for cx in (410, 670):
            for k in range(3):
                t = (u * 1.1 + k / 3) % 1.0
                E.circle(d, cx, 520 + 300 * t, 14, fill=(255, 120, 130))
            E.arrow(d, cx + 60, 560, cx + 60, 760, E.WHITE, 6, 22)
        E.label(d, "VENTRÍCULOS", 540, 1140, 46, color=E.WHITE)
    elif i == 5:  # after a brief pause, the ventricles contract strongly
        t = min(1.0, u / max(0.8, L * 0.45))
        if t < 1.0:
            heart(E, d, sa_glow=0.0)
            E.circle(d, AV[0], AV[1], 22 + 6 * math.sin(u * 12), fill=SPARK)
            E.pill(d, "PAUSA", 540, 1140, 44)
        else:
            beat = ((u - L * 0.45) * 1.4) % 1.0
            heart(E, d, kv=1.0 - 0.16 * math.sin(beat * math.pi), hl_v=True)
            E.pill(d, "CON FUERZA", 540, 1140, 44)
    elif i == 6:  # they send blood to the lungs and the body, and it all repeats
        beat = (u * 1.2) % 1.0
        heart(E, d, kv=1.0 - 0.12 * math.sin(beat * math.pi))
        for k in range(3):
            t = (u * 1.2 + k / 3) % 1.0
            E.circle(d, 524 - 124 * max(0.0, t - 0.7) / 0.3, 660 - 280 * min(1.0, t / 0.7), 12, fill=(140, 170, 255))
            E.circle(d, 556 + 134 * max(0.0, t - 0.7) / 0.3, 660 - 310 * min(1.0, t / 0.7), 12, fill=(255, 120, 130))
        E.label(d, "PULMONES", 250, 330, 40, color=(140, 170, 255))
        E.label(d, "CUERPO", 840, 330, 40, color=(255, 120, 130))
        E.pill(d, "SE REPITE", 540, 1140, 42)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.2), ("click", s[1] + 0.5), ("zip", s[2] + 0.4, 0.6), ("pop", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("pop", s[5] + 1.2), ("whoosh", s[6] + 0.5, 0.6)]
