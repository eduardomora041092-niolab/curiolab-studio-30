"""Video 155 — ¿Por qué se baja el interruptor diferencial?  (Temporada 2 · regla vigente: pregunta situada)
Science: a ground-fault (residual-current) breaker compares the current going out on the live (phase) wire with the
current coming back on the neutral. Both wires pass through a ring-shaped iron core; when the currents are equal,
their magnetic fields cancel. If some current leaks to ground (for example through a person), the currents are no
longer equal, the core is magnetised and a current is induced in a sensing (search) coil. That current triggers a
relay that cuts off the power within milliseconds.
Sources: HyperPhysics "Ground Fault Interrupter"; Explain that Stuff "How do RCDs work?".
Not claimed: trip thresholds in mA, lethal currents, exact times, comparison with the thermal-magnetic breaker.
"""
import math

ID = "155"
TITLE = "¿Por qué se baja el interruptor diferencial?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el interruptor diferencial se baja solo y corta la luz?",
    "La corriente va por un cable y regresa por otro.",
    "El diferencial pasa los dos cables por un anillo de hierro.",
    "Si las dos corrientes son iguales, sus efectos magnéticos se anulan.",
    "Si una parte se fuga a tierra, por ejemplo por una persona, ya no son iguales.",
    "Esa diferencia crea una corriente en una bobina detectora.",
    "La bobina activa un mecanismo que corta la luz en milisegundos.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"interruptor", "diferencial", "baja", "corta", "luz", "corriente", "cable", "regresa", "cables",
            "anillo", "hierro", "corrientes", "iguales", "magnéticos", "anulan", "fuga", "tierra", "persona",
            "diferencia", "bobina", "detectora", "mecanismo", "milisegundos"}

PANEL = (70, 76, 92)
IRON = (140, 146, 160)
COPPER = (214, 130, 60)


def breaker(E, d, x, y, down, s=1.0):
    E.rrect(d, x - 110 * s, y - 210 * s, x + 110 * s, y + 210 * s, 24 * s, PANEL)
    E.rrect(d, x - 40 * s, y - 120 * s, x + 40 * s, y + 120 * s, 16 * s, (30, 34, 44))
    ly = y - 70 * s + 140 * s * down
    E.rrect(d, x - 34 * s, ly - 44 * s, x + 34 * s, ly + 44 * s, 12 * s, E.AMB if down < 0.5 else E.HOT)
    E.label(d, "ON" if down < 0.5 else "OFF", x, y + 170 * s, int(30 * s), E.WHITE)


def bulb(E, d, x, y, on, s=1.0):
    col = E.mix((70, 70, 80), (255, 230, 120), on)
    if on > 0.05:
        E.circle(d, x, y, 120 * s * (0.8 + 0.2 * on), fill=E.mix((22, 33, 58), (120, 100, 40), on))
    E.circle(d, x, y, 80 * s, fill=col)
    E.rrect(d, x - 40 * s, y + 70 * s, x + 40 * s, y + 130 * s, 10 * s, (150, 150, 160))


def ground(E, d, x, y):
    for j, w in enumerate((70, 46, 22)):
        E.line(d, [(x - w, y + 18 * j), (x + w, y + 18 * j)], E.SIL, 8)


def dashes(E, d, x0, x1, y, u, col, direction):
    ph = (u * 1.5 * direction) % 1.0
    n = int(abs(x1 - x0) / 80)
    for j in range(n):
        xx = x0 + (j + ph) * 80 * (1 if x1 > x0 else -1)
        if min(x0, x1) <= xx <= max(x0, x1) - 30:
            E.arrow(d, xx, y, xx + 30 * direction, y, col, 6, 18)


def ring(E, d, x, y, r, glow=0.0):
    E.circle(d, x, y, r + 40, fill=E.mix(IRON, E.AMB, glow))
    E.circle(d, x, y, r, fill=(22, 33, 58))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: lever already dropping, bulb going dark
        k = E.ease(min(1.0, (u + 0.25) / 1.0))
        breaker(E, d, 330, 700, k)
        bulb(E, d, 780, 640, 1 - k)
        if k > 0.6:
            E.pill(d, "¡CLIC!", 330, 400, 42)
    elif i == 1:  # current goes out on one wire and returns on the other
        E.line(d, [(160, 560), (820, 560)], E.HOT, 12)
        E.line(d, [(160, 860), (820, 860)], E.COLD, 12)
        E.line(d, [(820, 560), (820, 860)], (150, 150, 160), 12)
        bulb(E, d, 880, 710, 1.0, 0.8)
        dashes(E, d, 180, 780, 520, u, E.HOT, 1)
        dashes(E, d, 780, 180, 900, u, E.COLD, -1)
        E.pill(d, "VA", 300, 440, 36, bg=E.HOT)
        E.pill(d, "REGRESA", 360, 980, 36, bg=E.COLD)
    elif i == 2:  # both wires pass through an iron ring
        k = E.back_out(t)
        ring(E, d, 540, 720, 170 * min(1.0, k))
        E.line(d, [(100, 680), (980, 680)], E.HOT, 14)
        E.line(d, [(100, 770), (980, 770)], E.COLD, 14)
        E.label(d, "ANILLO DE HIERRO", 540, 1080, 46, E.AMB)
    elif i == 3:  # equal currents cancel
        ring(E, d, 540, 720, 170)
        E.line(d, [(100, 680), (980, 680)], E.HOT, 14)
        E.line(d, [(100, 770), (980, 770)], E.COLD, 14)
        ph = (u * 1.2) % 1.0
        E.arrow(d, 140 + 200 * ph, 620, 260 + 200 * ph, 620, E.HOT, 10, 28)
        E.arrow(d, 940 - 200 * ph, 830, 820 - 200 * ph, 830, E.COLD, 10, 28)
        E.label(d, "=", 540, 470, 110, E.WHITE)
        E.pill(d, "SE ANULAN", 540, 1080, 40)
    elif i == 4:  # part of the current leaks to ground through a person
        k = E.ease(t)
        E.line(d, [(100, 500), (980, 500)], E.COLD, 10)
        E.line(d, [(100, 600), (980, 600)], E.HOT, 12)
        # generic stick figure touching the live wire
        px, py = 760, 880
        E.circle(d, px, py - 110, 40, fill=E.SIL)
        E.line(d, [(px, py - 70), (px, py + 80)], E.SIL, 14)
        E.line(d, [(px, py - 40), (px - 110, py - 280)], E.SIL, 12)
        E.line(d, [(px, py + 80), (px - 50, py + 200)], E.SIL, 12)
        E.line(d, [(px, py + 80), (px + 50, py + 200)], E.SIL, 12)
        ground(E, d, px, 1100)
        ph = (u * 1.5) % 1.0
        E.arrow(d, px + 70, 820 + 160 * ph, px + 70, 880 + 160 * ph, E.HOT, 8, 22)
        E.pill(d, "FUGA A TIERRA", 360, 860, 36, bg=E.HOT)
        E.label(d, "DISTINTAS", 360, 980, 46, E.AMB)
    elif i == 5:  # imbalance induces current in a sensing coil
        k = E.ease(t)
        ring(E, d, 540, 700, 170, glow=0.5 + 0.5 * math.sin(u * 6) * 0.5)
        E.line(d, [(100, 660), (980, 660)], E.HOT, 14)
        E.line(d, [(100, 750), (980, 750)], E.COLD, 8)
        for j in range(7):
            a = math.pi * 0.15 + j * 0.12
            cx, cy = 540 + 230 * math.cos(a), 700 + 230 * math.sin(a)
            E.circle(d, cx, cy, 26, outline=COPPER, w=8)
        E.arrow(d, 740, 980, 600 + 140 * (1 - k), 980, COPPER, 8, 24)
        E.label(d, "BOBINA", 820, 1060, 48, COPPER)
    elif i == 6:  # mechanism cuts the power in milliseconds
        k = E.ease(min(1.0, u / 0.8))
        breaker(E, d, 330, 700, k)
        bulb(E, d, 780, 640, 1 - k)
        E.pill(d, "CORTA", 540, 1080, 44, bg=E.HOT)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.5), ("zip", s[1] + 0.3, 0.6), ("pop", s[2] + 0.5), ("pop", s[3] + 0.6),
            ("whoosh", s[4] + 0.5, 0.6), ("zip", s[5] + 0.4, 0.6), ("click", s[6] + 0.5)]
