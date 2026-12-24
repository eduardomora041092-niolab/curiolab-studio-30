"""Video 166 — ¿Cómo mide la presión un tensiómetro?  (Temporada 2 · regla vigente: pregunta situada)
Science: an automatic (oscillometric) blood pressure monitor inflates the arm cuff until its pressure stops arterial
blood flowing into the limb. A valve then lets the air out slowly. As cuff pressure falls, each arterial pulse wave
causes a small rise and fall in the volume of the arm, which makes the pressure inside the cuff rise and fall; a
pressure sensor (solid-state transducer) detects these oscillations. They grow to a peak and then diminish, and the
machine uses algorithms to estimate the systolic and diastolic pressure from them.
Source: Lewis et al., British and Irish Hypertension Society technical note (PMC8076036).
Not claimed: normal values, accuracy, auscultatory method, that systolic/diastolic are measured directly.
"""
import math

ID = "166"
TITLE = "¿Cómo mide la presión un tensiómetro?"
LANG = "es-419"
LINES = [
    "¿Por qué el brazalete del tensiómetro te aprieta y luego se afloja?",
    "Primero se infla hasta apretar la arteria del brazo.",
    "Así la sangre deja de pasar por un momento.",
    "Luego una válvula suelta el aire poco a poco.",
    "Con cada latido, la sangre vuelve a empujar la arteria.",
    "Esos empujones hacen subir y bajar la presión del brazalete.",
    "Un sensor mide esos pulsos y calcula tu presión.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"brazalete", "tensiómetro", "aprieta", "afloja", "infla", "arteria", "brazo", "sangre", "pasar",
            "válvula", "aire", "latido", "empujar", "empujones", "presión", "sensor", "pulsos", "calcula"}

SKIN = (222, 170, 135)
CUFF = (70, 95, 150)
BLOOD = (210, 40, 50)


def arm(E, d, y=720):
    E.rrect(d, 40, y - 110, 1040, y + 110, 110, SKIN)


def cuff(E, d, inflate, y=720):
    h = 130 + 40 * inflate
    E.rrect(d, 300, y - h, 780, y + h, 50, CUFF, outline=E.WHITE, w=4)
    for k in range(4):
        x = 360 + 120 * k
        E.line(d, [(x, y - h + 20), (x, y + h - 20)], E.mix(CUFF, E.WHITE, 0.25), 4)


def monitor(E, d, level, y=1040):
    E.line(d, [(540, 720 + 175), (540, y - 70)], E.MUTED, 10)
    E.rrect(d, 380, y - 70, 700, y + 90, 24, (30, 40, 60), outline=E.MUTED, w=4)
    E.rrect(d, 410, y - 40, 670, y + 10, 10, (12, 18, 30))
    E.rrect(d, 414, y - 36, 414 + 252 * max(0.02, min(1.0, level)), y + 6, 8, E.AMB)
    E.circle(d, 540, y + 50, 22, fill=E.HOT)


def section(E, d, squeeze, flow_u=None, cx=540, cy=760):
    # cross-section view: cuff ring around arm, artery in the middle
    E.circle(d, cx, cy, 330, fill=CUFF, outline=E.WHITE, w=4)
    E.circle(d, cx, cy, 270 - 40 * squeeze, fill=SKIN)
    r = max(6, 70 * (1 - squeeze))
    E.circle(d, cx, cy, r + 10, fill=(150, 60, 60))
    E.circle(d, cx, cy, r, fill=BLOOD)
    for k in range(10):
        a = k * math.pi / 5
        r0, r1 = 345, 300 - 30 * squeeze
        E.arrow(d, cx + r0 * math.cos(a) * 1.0, cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                E.AMB, 5, 18) if squeeze > 0.1 else None


def artery(E, d, u, gap, pulse_x=None, y=740):
    # side view: artery tube under the cuff region (300..780)
    E.rrect(d, 40, y - 60, 1040, y + 60, 60, SKIN)
    open_h = 34 * (1 - gap)
    E.poly(d, [(40, y - 34), (300, y - 34), (360, y - max(4, open_h)), (720, y - max(4, open_h)), (780, y - 34), (1040, y - 34),
               (1040, y + 34), (780, y + 34), (720, y + max(4, open_h)), (360, y + max(4, open_h)), (300, y + 34), (40, y + 34)],
           fill=BLOOD)
    return y


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: cuff squeezing and relaxing on the arm
        k = 0.5 + 0.5 * math.sin(u * 3.0)
        arm(E, d)
        cuff(E, d, k)
        monitor(E, d, 0.3 + 0.6 * k)
        E.arrow(d, 540, 520 - 40 * k, 540, 560 - 40 * k, E.AMB, 8, 24)
        E.arrow(d, 540, 920 + 40 * k, 540, 880 + 40 * k, E.AMB, 8, 24)
    elif i == 1:  # inflates and squeezes the artery
        section(E, d, 0.95 * E.ease(t))
        E.label(d, "BRAZALETE", 540, 380, 44, E.WHITE)
        E.label(d, "ARTERIA", 540, 1140, 40, BLOOD)
        E.line(d, [(540, 1100), (540, 800)], BLOOD, 4)
    elif i == 2:  # blood stops passing
        y = artery(E, d, u, 1.0)
        E.rrect(d, 300, y - 150, 780, y - 70, 30, CUFF)
        E.rrect(d, 300, y + 70, 780, y + 150, 30, CUFF)
        for j in range(8):
            x = 60 + ((u * 160 + j * 32) % 240)
            E.circle(d, x, y, 12, fill=(255, 120, 120))
        E.arrow(d, 80, y - 110, 260, y - 110, BLOOD, 8, 26)
        if t > 0.3:
            E.cross(d, 540, y, 70, E.HOT, 14)
            E.pill(d, "SIN PASO DE SANGRE", 540, 1060, 42)
    elif i == 3:  # valve lets air out slowly
        k = 1 - 0.6 * E.ease(t)
        arm(E, d)
        cuff(E, d, k)
        monitor(E, d, k)
        for j in range(4):
            ph = (u * 0.9 + j * 0.25) % 1.0
            E.circle(d, 880 + 80 * ph, 470 - 140 * ph, 10 + 14 * ph, outline=E.COLD, w=4)
        E.label(d, "VÁLVULA", 820, 520, 38, E.COLD)
        E.circle(d, 780, 560, 16, fill=E.COLD)
        E.label(d, "SALE EL AIRE", 540, 340, 44, E.AMB)
    elif i == 4:  # each heartbeat pushes blood through the artery again
        y = artery(E, d, u, 0.55)
        E.rrect(d, 300, y - 150, 780, y - 70, 30, CUFF)
        E.rrect(d, 300, y + 70, 780, y + 150, 30, CUFF)
        beat = (u * 1.2) % 1.0
        hx = 140
        E.circle(d, hx, 420, 50 + 18 * math.exp(-8 * beat), fill=BLOOD)
        E.label(d, "LATIDO", hx + 160, 420, 40, BLOOD)
        xp = 40 + 1000 * beat
        for j in range(5):
            E.circle(d, xp - j * 30, y, 13, fill=(255, 130, 130))
        E.arrow(d, 360, 1000, 720, 1000, E.AMB, 8, 26)
        E.label(d, "LA SANGRE EMPUJA", 540, 1090, 40, E.AMB)
    elif i == 5:  # pulses make cuff pressure rise and fall: oscillations grow then shrink
        x0, x1, ya, yb = 120, 960, 360, 1040
        E.line(d, [(x0, yb), (x1, yb)], E.MUTED, 4)
        E.line(d, [(x0, ya), (x0, yb)], E.MUTED, 4)
        E.label(d, "PRESIÓN DEL BRAZALETE", 540, 310, 38, E.WHITE)
        xe = x0 + (x1 - x0) * E.ease(t)
        pts = []
        x = x0
        while x <= xe:
            f = (x - x0) / (x1 - x0)
            base = ya + 60 + (yb - ya - 120) * f
            amp = 70 * math.exp(-((f - 0.5) / 0.2) ** 2)
            pts.append((x, base - amp * math.sin(f * 60)))
            x += 4
        if len(pts) > 1:
            E.line(d, pts, E.AMB, 6)
        E.label(d, "PULSOS", 540, 1110, 42, E.AMB)
    elif i == 6:  # sensor measures the pulses and calculates the pressure
        E.rrect(d, 280, 420, 800, 860, 40, (30, 40, 60), outline=E.MUTED, w=5)
        E.rrect(d, 330, 470, 750, 700, 16, (12, 18, 30))
        pts = []
        for k in range(0, 400, 4):
            f = k / 400
            amp = 60 * math.exp(-((f - 0.5) / 0.2) ** 2)
            pts.append((340 + k, 585 - amp * math.sin(f * 40 + u * 4)))
        E.line(d, pts, E.AMB, 5)
        E.rrect(d, 470, 740, 610, 820, 12, (60, 70, 90), outline=E.COLD, w=4)
        E.label(d, "SENSOR", 540, 780, 30, E.COLD)
        if t > 0.4:
            E.pill(d, "TU PRESIÓN", 540, 980, 50)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.6), ("click", s[2] + 0.6), ("whoosh", s[3] + 0.5, 0.6),
            ("pop", s[4] + 0.6), ("pop", s[5] + 0.8), ("click", s[6] + 0.8)]
