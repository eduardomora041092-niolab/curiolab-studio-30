"""Video 150 — ¿Por qué los flamencos son rosados?  (Temporada 2 · regla vigente: pregunta situada)
Science: flamingo chicks hatch with white-gray downy feathers and take several years to acquire their pink color. The
color comes from their food. To feed, a flamingo puts its head upside down in the water; it eats algae, small seeds,
tiny crustaceans such as brine shrimp, and fly larvae. Microscopic algae (eaten by flamingos and by the brine shrimp)
contain carotenoids, natural red, yellow or orange pigments. As the flamingo eats, its body metabolizes these
pigments and its feathers turn pink.
Sources: Smithsonian's National Zoo "Why Are Flamingos Pink? And Other Flamingo Facts".
Not claimed: that flamingos lose their color without this diet, which organ processes the pigment, zoo diets,
exact number of years.
"""
import math

ID = "150"
TITLE = "¿Por qué los flamencos son rosados?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué un flamenco es rosado si sus plumas nacen grises?",
    "Las crías nacen con plumas de color blanco grisáceo.",
    "El color rosado viene de lo que comen.",
    "Para comer, meten la cabeza al revés dentro del agua.",
    "Atrapan algas diminutas y pequeños camarones.",
    "Esas algas tienen pigmentos rojos y naranjas llamados carotenoides.",
    "Su cuerpo procesa esos pigmentos, y con los años sus plumas se tiñen de rosa.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"flamenco", "rosado", "plumas", "nacen", "grises", "crías", "grisáceo", "color", "comen", "cabeza",
            "revés", "agua", "algas", "diminutas", "camarones", "pigmentos", "rojos", "naranjas", "carotenoides",
            "cuerpo", "procesa", "años", "tiñen", "rosa"}

PINK = (250, 130, 160)
GRAY = (200, 200, 205)
WATER = (60, 120, 190)
ALGA = (120, 190, 90)
SHRIMP = (255, 150, 90)


def flamingo(E, d, x, y, col, s=1.0, head_down=False, bob=0.0):
    """Simple flamingo: body at (x, y), neck curve, head; legs below."""
    E.line(d, [(x - 20 * s, y + 60 * s), (x - 20 * s, y + 330 * s)], col, int(10 * s))
    E.line(d, [(x + 20 * s, y + 60 * s), (x + 30 * s, y + 200 * s), (x - 10 * s, y + 220 * s)], col, int(10 * s))
    E.circle(d, x, y, 90 * s, fill=col)
    E.circle(d, x + 60 * s, y - 10 * s, 70 * s, fill=col)
    if head_down:
        pts = [(x - 70 * s, y - 40 * s), (x - 140 * s, y - 160 * s + bob), (x - 190 * s, y + 80 * s + bob),
               (x - 200 * s, y + 250 * s + bob)]
        E.line(d, pts, col, int(22 * s))
        hx, hy = x - 200 * s, y + 270 * s + bob
        E.circle(d, hx, hy, 34 * s, fill=col)
        E.line(d, [(hx, hy), (hx + 30 * s, hy + 50 * s)], (40, 40, 46), int(14 * s))
    else:
        pts = [(x - 70 * s, y - 40 * s), (x - 110 * s, y - 200 * s), (x - 60 * s, y - 330 * s)]
        E.line(d, pts, col, int(22 * s))
        hx, hy = x - 50 * s, y - 350 * s
        E.circle(d, hx, hy, 36 * s, fill=col)
        E.line(d, [(hx - 20 * s, hy), (hx - 70 * s, hy + 40 * s)], (40, 40, 46), int(14 * s))
        E.circle(d, hx + 8 * s, hy - 8 * s, 6 * s, fill=(30, 30, 30))


def chick(E, d, x, y, s=1.0):
    E.circle(d, x, y, 70 * s, fill=GRAY)
    E.circle(d, x - 50 * s, y - 70 * s, 42 * s, fill=GRAY)
    E.line(d, [(x - 80 * s, y - 70 * s), (x - 120 * s, y - 60 * s)], (60, 60, 66), int(10 * s))
    E.circle(d, x - 55 * s, y - 80 * s, 6 * s, fill=(30, 30, 30))
    E.line(d, [(x - 10 * s, y + 70 * s), (x - 10 * s, y + 140 * s)], GRAY, int(8 * s))
    E.line(d, [(x + 20 * s, y + 70 * s), (x + 20 * s, y + 140 * s)], GRAY, int(8 * s))


def shrimp(E, d, x, y, s=1.0):
    pts = [(x + 30 * s * math.cos(a / 4), y + 30 * s * math.sin(a / 4)) for a in range(0, 13)]
    E.line(d, pts, SHRIMP, int(12 * s))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: pink flamingo walking next to its gray chick
        step = 14 * math.sin(u * 5)
        E.rrect(d, 60, 1060, 1020, 1180, 20, WATER)
        flamingo(E, d, 600 + step, 720, PINK)
        chick(E, d, 270, 920 + 6 * math.sin(u * 7), 1.0)
        E.pill(d, "ROSADO", 880, 520, 42, bg=PINK)
        E.pill(d, "GRIS", 290, 700, 40, bg=GRAY)
    elif i == 1:  # chicks hatch white-gray
        k = E.back_out(t)
        E.circle(d, 540, 760, 230, fill=(245, 245, 240))
        if k > 0.2:
            chick(E, d, 540, 700, 1.3 * min(1.0, k))
        E.label(d, "BLANCO GRISÁCEO", 540, 1100, 46, GRAY)
    elif i == 2:  # the pink comes from what they eat
        k = E.ease(t)
        E.circle(d, 290, 760, 160, fill=(60, 70, 90))
        E.label(d, "COMIDA", 290, 760, 44, E.WHITE)
        E.arrow(d, 470, 760, 470 + 150 * k, 760, PINK, 12, 36)
        E.circle(d, 820, 760, 150, fill=E.mix(GRAY, PINK, k))
        E.label(d, "PLUMAS", 820, 760, 44, E.WHITE)
        E.label(d, "COLOR ROSADO", 540, 480, 52, PINK)
    elif i == 3:  # head upside down in the water to eat
        E.rrect(d, 60, 760, 1020, 1180, 20, WATER)
        flamingo(E, d, 640, 560, PINK, 1.0, head_down=True, bob=10 * math.sin(u * 4))
        E.label(d, "CABEZA AL REVÉS", 540, 330, 46, E.AMB)
    elif i == 4:  # tiny algae and small shrimp
        E.rrect(d, 60, 420, 1020, 1150, 30, WATER)
        for j in range(14):
            x = 120 + (j * 137 + u * 40) % 840
            y = 480 + (j * 89) % 360
            E.circle(d, x, y, 12, fill=ALGA)
        for j in range(4):
            shrimp(E, d, 200 + 200 * j + 20 * math.sin(u * 3 + j), 960 + 20 * math.cos(u * 3 + j), 1.4)
        E.pill(d, "ALGAS", 300, 880, 38, bg=ALGA)
        E.pill(d, "CAMARONES", 760, 880, 38, bg=SHRIMP)
    elif i == 5:  # algae carry red and orange pigments: carotenoids
        k = E.ease(t)
        E.circle(d, 540, 740, 260, fill=ALGA)
        for j in range(12):
            a = 2 * math.pi * j / 12 + u
            r = 150 * k
            E.circle(d, 540 + r * math.cos(a), 740 + r * math.sin(a), 26, fill=(E.HOT if j % 2 else (255, 150, 40)))
        E.label(d, "CAROTENOIDES", 540, 1100, 52, (255, 150, 40))
    elif i == 6:  # the body processes them; over years the feathers turn pink
        k = E.ease(t)
        col = E.mix(GRAY, PINK, k)
        flamingo(E, d, 600, 700, col)
        E.label(d, "CON LOS AÑOS", 540, 1100, 48, PINK)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.5), ("zip", s[3] + 0.4, 0.8),
            ("pop", s[4] + 0.6), ("pop", s[5] + 0.7), ("whoosh", s[6] + 0.4, 0.6)]
