"""Video 133 — ¿Cómo se sumerge un submarino?  (Temporada 2 · regla vigente: pregunta situada)
Science: a submarine has ballast tanks between its inner and outer hull. To dive it opens vents and sea water floods the
tanks, pushing the air out; with that extra water it weighs more than the water it displaces (negative buoyancy) and
sinks, while fins (diving planes) tilt it down. To surface, compressed air stored on board is blown into the tanks and
pushes the water out; the submarine becomes lighter than the water it displaces and rises (Archimedes' principle).
Sources: HowStuffWorks "How Submarines Work"; Wikipedia "Ballast tank"; Explain that Stuff "Submarines".
Not claimed: depths, pressures in numbers, number of tanks, trim tanks, specific submarines.
"""
import math

ID = "133"
TITLE = "¿Cómo se sumerge un submarino?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué un submarino puede hundirse y luego volver a subir?",
    "Tiene tanques de lastre a los lados de su casco.",
    "Para bajar, abre válvulas y el agua del mar llena los tanques.",
    "Con ese peso extra, pesa más que el agua que desplaza.",
    "Entonces se hunde, y sus aletas lo inclinan hacia abajo.",
    "Para subir, sopla aire comprimido dentro de los tanques.",
    "El aire empuja el agua afuera, el submarino se aligera y sube.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"submarino", "hundirse", "subir", "tanques", "lastre", "casco", "bajar", "válvulas", "agua", "mar", "peso",
            "pesa", "desplaza", "hunde", "aletas", "abajo", "aire", "comprimido", "afuera", "aligera", "sube"}

SEA = (18, 60, 110)
SEA_D = (12, 40, 80)
HULL = (120, 130, 145)
HULL_D = (80, 88, 100)
WATER = (70, 150, 230)
AIR = (235, 240, 250)


def sea(E, d, surface=None):
    E.rrect(d, 40, 290, 1040, 1180, 40, fill=SEA)
    if surface is not None:
        E.rrect(d, 40, 290, 1040, surface, 40, fill=E.BG2)
        E.line(d, [(40 + 20 * j, surface + 8 * math.sin(j * 0.9)) for j in range(51)], E.COLD, 6)


def sub(E, d, x, y, s, fill_k=0.0, tilt=0.0, air_k=0.0):
    """Side view of a submarine centred at (x, y); fill_k = water level in the ballast tanks (0..1)."""
    L, H = 360 * s, 95 * s
    dy = tilt * 60 * s
    body = [(x - L, y - H - dy), (x + L - 60 * s, y - H + dy), (x + L, y + dy), (x + L - 60 * s, y + H + dy),
            (x - L, y + H - dy), (x - L - 50 * s, y - dy)]
    E.poly(d, body, fill=HULL)
    E.rrect(d, x - 60 * s, y - H - 90 * s, x + 60 * s, y - H + 10 * s, 20 * s, fill=HULL_D)  # sail / tower
    # ballast tanks (lower band of the hull)
    for tx0, tx1 in ((x - L + 30 * s, x - 40 * s), (x + 40 * s, x + L - 90 * s)):
        top, bot = y + 10 * s, y + H - 15 * s
        E.rrect(d, tx0, top, tx1, bot, 14 * s, fill=AIR)
        lvl = bot - (bot - top) * fill_k
        if fill_k > 0.02:
            E.rrect(d, tx0, lvl, tx1, bot, 14 * s, fill=WATER)
        if air_k > 0:
            for j in range(4):
                bx = tx0 + (tx1 - tx0) * (0.2 + 0.2 * j)
                E.circle(d, bx, top + (bot - top) * 0.4, 10 * s * air_k, fill=E.WHITE)
    # diving fins (stern)
    E.poly(d, [(x - L + 10 * s, y + dy * 0), (x - L - 80 * s, y - 20 * s + tilt * 50 * s),
               (x - L - 80 * s, y + 20 * s + tilt * 50 * s)], fill=E.AMB)
    # propeller
    E.circle(d, x - L - 60 * s, y - dy, 16 * s, fill=HULL_D)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: the sub goes down, then back up, with bubbles
        a = u * 2.2 + 1.0
        ph = 0.5 - 0.5 * math.cos(a)
        sea(E, d, 420)
        y = 520 + 420 * ph
        sub(E, d, 540, y, 0.95, fill_k=ph, tilt=0.4 * math.sin(a))
        for j in range(6):
            by = y - 120 - ((u * 220 + j * 70) % 300)
            if by > 430:
                E.circle(d, 420 + 50 * j, by, 10, fill=E.WHITE)
        E.arrow(d, 960, 700 - 120 * math.sin(a), 960, 700 + 120 * math.sin(a), E.AMB, 10, 34)
    elif i == 1:  # ballast tanks on the sides of the hull
        sea(E, d)
        sub(E, d, 560, 700, 1.15, fill_k=0.0)
        k = 0.5 + 0.5 * math.sin(u * 5)
        E.arrow(d, 300, 960, 330, 830, E.mix(E.AMB, E.WHITE, k), 8, 28)
        E.arrow(d, 760, 960, 730, 830, E.mix(E.AMB, E.WHITE, k), 8, 28)
        E.label(d, "TANQUES DE LASTRE", 540, 380, 48, E.AMB)
        E.pill(d, "A LOS LADOS DEL CASCO", 540, 1100, 36)
    elif i == 2:  # to go down it opens valves and sea water fills the tanks
        sea(E, d)
        k = E.ease(t)
        sub(E, d, 560, 680, 1.15, fill_k=k)
        for j in range(5):
            ax = 300 + 110 * j
            yy = 900 - ((u * 260 + j * 40) % 110)
            E.arrow(d, ax, yy + 60, ax, yy, WATER, 8, 24)
        E.label(d, "VÁLVULAS ABIERTAS", 540, 380, 46, E.COLD)
        E.pill(d, "ENTRA AGUA DE MAR", 540, 1100, 36)
    elif i == 3:  # with that extra weight it is heavier than the water it displaces
        sea(E, d)
        k = E.ease(t)
        sub(E, d, 540, 640, 1.0, fill_k=1.0)
        E.arrow(d, 540, 790, 540, 900 + 120 * k, E.HOT, 16, 44)
        E.label(d, "PESO", 680, 920, 46, E.HOT)
        E.arrow(d, 300, 900, 300, 820 - 40 * (1 - k), E.COLD, 10, 30)
        E.label(d, "EMPUJE", 300, 960, 40, E.COLD)
        E.pill(d, "PESA MÁS QUE EL AGUA", 540, 1100, 36)
    elif i == 4:  # it sinks and its fins tilt it downwards
        sea(E, d, 360)
        k = E.ease(t)
        y = 520 + 380 * k
        sub(E, d, 560 + 60 * k, y, 0.95, fill_k=1.0, tilt=0.6)
        E.circle(d, 560 - 330 + 60 * k, y + 20, 70, outline=E.AMB, w=6)
        E.label(d, "ALETAS", 230, y - 120, 44, E.AMB)
        E.arrow(d, 900, 520, 900, 700 + 200 * k, E.AMB, 10, 32)
        E.pill(d, "SE HUNDE", 540, 1120, 36)
    elif i == 5:  # to rise it blows compressed air into the tanks
        sea(E, d)
        k = E.ease(t)
        sub(E, d, 560, 680, 1.15, fill_k=1.0 - 0.3 * k, air_k=0.6 + 0.4 * math.sin(u * 8))
        E.rrect(d, 470, 470, 650, 560, 30, fill=E.SIL_D)
        E.label(d, "AIRE", 560, 515, 40, E.WHITE)
        for j in range(3):
            E.arrow(d, 520 + 40 * j, 570, 360 + 200 * j, 720, E.WHITE, 6, 22)
        E.pill(d, "AIRE COMPRIMIDO", 540, 1100, 36)
    elif i == 6:  # the air pushes the water out, the sub becomes lighter and rises
        k = E.ease(t)
        sea(E, d, 400)
        y = 900 - 400 * k
        sub(E, d, 560, y, 0.95, fill_k=1.0 - k, tilt=-0.35)
        for j in range(6):
            E.arrow(d, 260 + 110 * j, y + 100, 260 + 110 * j, y + 180 + 40 * math.sin(u * 6 + j), WATER, 8, 24)
        E.arrow(d, 950, 900, 950, 560, E.AMB, 10, 32)
        E.pill(d, "SE ALIGERA Y SUBE", 540, 1120, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.4, 0.6), ("click", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("zip", s[5] + 0.4, 0.8), ("whoosh", s[6] + 0.4, 0.6)]
