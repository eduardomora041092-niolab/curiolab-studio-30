"""Video 137 — ¿Cómo enciende la gasolina una bujía?  (Temporada 2 · regla vigente: pregunta situada)
Science: in a petrol engine the piston compresses a mixture of air and petrol inside each cylinder. The spark plug sits
at the top of the cylinder, with two electrodes separated by a small gap. The ignition coil turns the battery's low
voltage into a very high voltage; that voltage breaks down the air in the gap and jumps across as a spark, just before
the piston reaches the top. The spark ignites the mixture, which burns all at once; the hot expanding gases push the
piston down. The engine's sound comes from these repeated combustions.
Sources: Georgia Tech Physics Book "Spark Plugs"; HowStuffWorks "How Automobile Ignition Systems Work".
Not claimed: voltages in numbers, number of cylinders, starter motor, ceramic insulator, diesel engines.
"""
import math

ID = "137"
TITLE = "¿Cómo enciende la gasolina una bujía?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué ruge el motor del auto al encenderlo?",
    "Ese ruido viene de pequeñas combustiones dentro de los cilindros.",
    "En cada cilindro, el pistón comprime aire mezclado con gasolina.",
    "Arriba está la bujía, con dos puntas metálicas muy cerca.",
    "Una bobina convierte el voltaje de la batería en uno altísimo.",
    "Ese voltaje salta entre las puntas y crea una chispa.",
    "La chispa enciende la mezcla, y los gases empujan el pistón.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"ruge", "motor", "auto", "encenderlo", "ruido", "combustiones", "cilindros", "cilindro", "pistón",
            "comprime", "aire", "gasolina", "bujía", "puntas", "bobina", "voltaje", "batería", "altísimo", "salta",
            "chispa", "enciende", "mezcla", "gases", "empujan"}

METAL = (150, 160, 172)
METAL_D = (95, 104, 116)
MIX = (120, 200, 140)
FIRE = (255, 140, 40)
SPARK = (170, 220, 255)
CERAMIC = (236, 236, 228)


def cylinder(E, d, x, y_top, h, pist_y, gas=None, fire=0.0):
    w = 300
    E.rrect(d, x - w / 2 - 30, y_top - 30, x + w / 2 + 30, y_top + h, 20, fill=METAL_D)
    E.rrect(d, x - w / 2, y_top, x + w / 2, y_top + h - 20, 10, fill=(30, 38, 56))
    if fire > 0:
        E.rrect(d, x - w / 2, y_top, x + w / 2, pist_y, 10, fill=E.mix((30, 38, 56), FIRE, fire))
    elif gas is not None:
        for j in range(10):
            gx = x - w / 2 + 30 + (j * 67) % (w - 60)
            gy = y_top + 20 + (j * 41 + gas * 60) % max(20, int(pist_y - y_top - 40))
            E.circle(d, gx, gy, 10, fill=MIX)
    E.rrect(d, x - w / 2 + 6, pist_y, x + w / 2 - 6, pist_y + 110, 14, fill=METAL)
    E.line(d, [(x, pist_y + 110), (x + 40, pist_y + 260)], METAL, 26)


def plug(E, d, x, y, s=1.0, spark=False):
    E.rrect(d, x - 30 * s, y - 260 * s, x + 30 * s, y - 120 * s, 14 * s, fill=CERAMIC)
    E.rrect(d, x - 50 * s, y - 120 * s, x + 50 * s, y - 40 * s, 10 * s, fill=METAL)
    E.line(d, [(x, y - 40 * s), (x, y)], METAL_D, 14 * s)
    E.line(d, [(x - 50 * s, y - 40 * s), (x - 50 * s, y + 40 * s), (x - 6 * s, y + 40 * s)], METAL_D, 14 * s)
    if spark:
        E.line(d, [(x, y + 2 * s), (x - 10 * s, y + 14 * s), (x + 6 * s, y + 24 * s), (x - 4 * s, y + 36 * s)],
               SPARK, 7 * s)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: engine running, pistons pumping, flashes and noise waves
        for j in range(3):
            ph = u * 7 + j * 2.1
            py = 760 + 90 * math.sin(ph)
            fire = max(0.0, math.cos(ph)) ** 6
            cylinder(E, d, 220 + 320 * j, 520, 460, py, gas=u + j, fire=fire)
        for j in range(3):
            r = 50 + ((u * 120 + j * 40) % 90)
            E.circle(d, 540, 390, r, outline=E.mix(E.AMB, E.BG1, r / 150), w=6)
        E.pill(d, "BRRRUM", 540, 390, 44)
    elif i == 1:  # the noise comes from small combustions inside the cylinders
        ph = u * 4
        py = 820 + 120 * math.sin(ph)
        fire = max(0.0, math.cos(ph)) ** 4
        cylinder(E, d, 540, 480, 600, py, gas=u, fire=fire)
        for j in range(3):
            E.wave(d, 720, 600 + 60 * j, 980, 560 + 80 * j, 60, 14, E.AMB, 5, phase=u * 8)
        E.pill(d, "COMBUSTIÓN", 540, 1130, 40)
        E.label(d, "CILINDRO", 540, 380, 50, E.WHITE)
    elif i == 2:  # the piston compresses air mixed with petrol
        k = E.ease(t)
        py = 980 - 360 * k
        cylinder(E, d, 540, 480, 640, py, gas=u * 0.3)
        E.arrow(d, 760, 1000, 760, 760, E.AMB, 10, 30)
        E.label(d, "AIRE + GASOLINA", 540, 380, 48, MIX)
        E.pill(d, "COMPRIME", 540, 1150, 40)
    elif i == 3:  # the spark plug on top, two metal tips very close
        k = E.ease(t)
        cylinder(E, d, 540, 800, 380, 1020, gas=u * 0.3)
        plug(E, d, 540, 700 + 20 * k, 1.3)
        E.circle(d, 525, 740, 80, outline=E.AMB, w=6)
        E.label(d, "BUJÍA", 820, 480, 56, E.AMB)
        E.arrow(d, 760, 500, 600, 520, E.AMB, 8, 24)
        E.pill(d, "DOS PUNTAS MUY CERCA", 540, 340, 36)
    elif i == 4:  # a coil turns battery voltage into a very high one
        E.rrect(d, 100, 760, 320, 960, 20, fill=(50, 56, 70))
        E.label(d, "BATERÍA", 210, 860, 36, E.WHITE)
        E.rrect(d, 420, 640, 640, 1080, 30, fill=METAL_D)
        for j in range(12):
            E.line(d, [(430, 670 + 34 * j), (630, 686 + 34 * j)], BRA, 8)
        E.label(d, "BOBINA", 530, 580, 48, E.WHITE)
        E.line(d, [(320, 860), (420, 860)], E.AMB, 8)
        E.line(d, [(640, 860), (760, 860), (760, 620), (860, 620)], SPARK, 10)
        for j in range(4):
            x = 330 + ((u * 300 + j * 40) % 90)
            E.circle(d, x, 860, 8, fill=E.AMB)
        for j in range(5):
            p = (u * 0.8 + j * 0.2) % 1.0
            E.circle(d, 650 + 110 * p, 860, 10, fill=SPARK)
        plug(E, d, 900, 560, 0.8)
        E.pill(d, "VOLTAJE ALTÍSIMO", 540, 380, 40, bg=SPARK)
    elif i == 5:  # the voltage jumps between the tips: spark
        on = (u * 5) % 1.0 < 0.55
        plug(E, d, 540, 860, 2.0, spark=on)
        if on:
            E.circle(d, 530, 895, 60, outline=SPARK, w=6)
        E.label(d, "CHISPA", 540, 1060, 60, SPARK)
        E.pill(d, "SALTA ENTRE LAS PUNTAS", 540, 1150, 36)
    elif i == 6:  # the spark ignites the mixture and the gases push the piston
        k = E.ease(t)
        py = 700 + 300 * k
        cylinder(E, d, 540, 640, 520, py, fire=1.0 - 0.4 * k)
        plug(E, d, 540, 640, 0.9, spark=k < 0.3)
        E.arrow(d, 760, 700, 760, 960, E.AMB, 10, 30)
        E.label(d, "GASES CALIENTES", 540, 330, 48, FIRE)
        E.pill(d, "EMPUJAN EL PISTÓN", 540, 1160, 36)
    else:
        E.outro(d, u, "SÍGUEME")


BRA = (224, 179, 90)


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("zip", s[2] + 0.4, 0.8), ("click", s[3] + 0.5),
            ("zip", s[4] + 0.4, 0.8), ("pop", s[5] + 0.4), ("whoosh", s[6] + 0.4, 0.6)]
