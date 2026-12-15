"""Video 140 — ¿Cómo enfría un cuarto el aire acondicionado?  (Temporada 2 · regla vigente: pregunta situada)
Science: an air conditioner does not make cold; it moves heat from inside the room to the outside. A fan blows warm
room air over a cold coil (the evaporator). Inside the coil a refrigerant evaporates and, as it evaporates, absorbs heat
from the air, so the air leaves cooler and returns to the room. The refrigerant gas travels to the outdoor unit, where a
compressor squeezes it, raising its temperature; in the condenser coil it releases that heat to the outside air,
turns back into liquid and the cycle repeats. That is why the outdoor unit blows hot air.
Sources: Penn State EGEE 102 "How Air Conditioners Work"; Carrier "How do air conditioners work?";
HowStuffWorks "How Air Conditioners Work".
Not claimed: temperatures or pressures in numbers, refrigerant names, efficiency, expansion valve details, dehumidifying.
"""
import math

ID = "140"
TITLE = "¿Cómo enfría un cuarto el aire acondicionado?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el aire acondicionado sopla frío y afuera, calor?",
    "No fabrica frío: lo que hace es sacar el calor del cuarto.",
    "Un ventilador pasa el aire tibio del cuarto por unos tubos muy fríos.",
    "Dentro de esos tubos, un refrigerante se evapora y absorbe el calor.",
    "El aire sale más frío y vuelve al cuarto.",
    "El refrigerante va afuera, y un compresor lo aprieta hasta calentarlo.",
    "Afuera suelta ese calor al aire, y el ciclo empieza otra vez.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"aire", "acondicionado", "sopla", "frío", "afuera", "calor", "fabrica", "sacar", "cuarto", "ventilador",
            "tibio", "tubos", "fríos", "refrigerante", "evapora", "absorbe", "compresor", "aprieta", "calentarlo",
            "suelta", "ciclo"}

UNIT = (225, 230, 238)
WALL = (60, 72, 98)
TUBE = (150, 160, 172)


def wall(E, d):
    E.rrect(d, 528, 300, 552, 1180, 4, fill=WALL)


def indoor_unit(E, d, x=290, y=420):
    E.rrect(d, x - 190, y - 60, x + 190, y + 50, 22, fill=UNIT)
    for j in range(5):
        E.line(d, [(x - 150, y + 20 + j * 0), (x + 150, y + 20)], (190, 196, 206), 4)
    E.line(d, [(x - 150, y + 30), (x + 150, y + 30)], (170, 176, 188), 6)


def fan(E, d, u, x, y, r, col=TUBE, speed=6.0):
    E.circle(d, x, y, r + 12, outline=col, w=6)
    for j in range(4):
        a = u * speed + j * math.pi / 2
        E.line(d, [(x, y), (x + r * math.cos(a), y + r * math.sin(a))], col, 18)
    E.circle(d, x, y, 16, fill=col)


def outdoor_unit(E, d, u, x=800, y=880):
    E.rrect(d, x - 170, y - 140, x + 170, y + 130, 18, fill=(110, 120, 135))
    fan(E, d, u, x, y - 5, 90, col=(210, 215, 225), speed=9.0)


def air_waves(E, d, u, x0, y0, x1, y1, col, n=3, gap=60):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    for j in range(n):
        o = (j - (n - 1) / 2) * gap
        E.wave(d, x0 + nx * o, y0 + ny * o, x1 + nx * o, y1 + ny * o, 70, 12, col, 6, phase=u * 9 + j)


def coil(E, d, x0, y0, x1, y1, col, rows=6):
    pts = []
    for k in range(rows + 1):
        y = y0 + (y1 - y0) * k / rows
        pts += [(x0, y), (x1, y)] if k % 2 == 0 else [(x1, y), (x0, y)]
    E.line(d, pts, TUBE, 30)
    E.line(d, pts, col, 18)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: cold air pouring out indoors, hot air blowing outside
        wall(E, d)
        indoor_unit(E, d)
        air_waves(E, d, u, 290, 500, 290, 860, E.COLD, n=3, gap=90)
        outdoor_unit(E, d, u, 800, 820)
        air_waves(E, d, u, 800, 980, 800, 1150, E.HOT, n=3, gap=90)
        E.label(d, "ADENTRO", 290, 320, 40, E.MUTED)
        E.label(d, "AFUERA", 800, 320, 40, E.MUTED)
        E.pill(d, "FRÍO", 290, 980, 44, bg=E.COLD)
        E.pill(d, "CALOR", 800, 600, 44, bg=E.HOT)
    elif i == 1:  # it does not make cold: it takes the heat out of the room
        wall(E, d)
        E.rrect(d, 100, 500, 500, 1100, 20, fill=None, outline=E.MUTED, w=5)
        k = E.ease(t)
        for j in range(12):
            ph = (u * 0.35 + j / 12) % 1.0
            x = 150 + 820 * ph
            y = 620 + 400 * ((j * 0.618) % 1.0)
            E.circle(d, x, y, 14, fill=E.HOT)
        E.arrow(d, 440, 800, 680, 800, E.AMB, 10, 30)
        E.label(d, "CUARTO", 300, 460, 40, E.WHITE)
        E.label(d, "CALOR", 820, 700, 50, E.HOT)
        E.label(d, "NO FABRICA FRÍO", 540, 360, 46, E.COLD)
    elif i == 2:  # a fan pushes warm room air over very cold tubes
        fan(E, d, u, 230, 760, 110)
        coil(E, d, 560, 540, 900, 980, E.COLD)
        air_waves(E, d, u, 360, 760, 540, 760, E.HOT, n=3, gap=110)
        E.label(d, "VENTILADOR", 230, 1000, 38, E.WHITE)
        E.label(d, "AIRE TIBIO", 450, 480, 40, E.HOT)
        E.pill(d, "TUBOS MUY FRÍOS", 730, 1100, 38, bg=E.COLD)
    elif i == 3:  # inside the tubes a refrigerant evaporates and absorbs the heat
        k = E.ease(t)
        E.rrect(d, 120, 640, 960, 860, 100, fill=TUBE)
        E.rrect(d, 150, 670, 930, 830, 80, fill=E.CAV)
        for j in range(14):
            x = 200 + 700 * ((j * 0.618 + u * 0.15) % 1.0)
            y = 750 + 40 * math.sin(j * 1.7 + u * 2)
            if x < 200 + 700 * (1 - k):
                E.circle(d, x, y, 18, fill=E.COLD)
            else:
                E.circle(d, x, y, 18, outline=E.COLD, w=4)
        for j in range(8):
            ph = (u * 0.6 + j / 8) % 1.0
            E.circle(d, 200 + 90 * j, 470 + 160 * ph, 12, fill=E.mix(E.HOT, E.BG2, ph * 0.6))
        E.label(d, "REFRIGERANTE", 540, 940, 44, E.COLD)
        E.pill(d, "SE EVAPORA", 300, 1080, 38, bg=E.COLD)
        E.pill(d, "ABSORBE CALOR", 760, 1080, 38, bg=E.HOT)
        E.label(d, "CALOR DEL AIRE", 540, 380, 40, E.HOT)
    elif i == 4:  # the air comes out colder and returns to the room
        coil(E, d, 180, 540, 520, 980, E.COLD)
        air_waves(E, d, u, 560, 760, 900, 760, E.COLD, n=3, gap=110)
        E.label(d, "AIRE FRÍO", 760, 520, 48, E.COLD)
        E.pill(d, "VUELVE AL CUARTO", 540, 1100, 40)
    elif i == 5:  # refrigerant goes outside; the compressor squeezes it until it heats up
        k = E.ease(t)
        wall(E, d)
        E.rrect(d, 100, 720, 900, 780, 20, fill=TUBE)
        E.rrect(d, 700, 620, 960, 980, 30, fill=(110, 120, 135))
        py = 700 + 120 * (0.5 + 0.5 * math.sin(u * 8))
        E.rrect(d, 740, 660, 920, py, 10, fill=(160, 170, 182))
        n = 10
        for j in range(n):
            ph = (u * 0.4 + j / n) % 1.0
            x = 130 + 560 * ph
            E.circle(d, x, 750, 12, fill=E.mix(E.COLD, E.HOT, ph * k))
        for j in range(8):
            E.circle(d, 770 + 20 * (j % 4) * 2, 900 + 22 * (j // 4), 10, fill=E.mix(E.COLD, E.HOT, k))
        E.label(d, "COMPRESOR", 830, 560, 42, E.WHITE)
        E.label(d, "AFUERA", 800, 380, 40, E.MUTED)
        E.label(d, "ADENTRO", 290, 380, 40, E.MUTED)
        E.pill(d, "SE CALIENTA", 830, 1080, 38, bg=E.HOT)
    elif i == 6:  # outside it releases that heat to the air, and the cycle starts again
        wall(E, d)
        outdoor_unit(E, d, u, 800, 760)
        air_waves(E, d, u, 800, 400, 800, 600, E.HOT, n=3, gap=90)
        indoor_unit(E, d, 290, 600)
        a0 = u * 1.5
        for j in range(8):
            a = a0 + j * math.pi / 4
            E.circle(d, 540 + 330 * math.cos(a), 1000 + 90 * math.sin(a), 12,
                     fill=E.COLD if math.cos(a) < 0 else E.HOT)
        E.pill(d, "SUELTA EL CALOR", 760, 330, 38, bg=E.HOT)
        E.label(d, "EL CICLO SE REPITE", 540, 1130, 40, E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.4, 0.6), ("pop", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("click", s[5] + 0.5), ("whoosh", s[6] + 0.4, 0.6)]
