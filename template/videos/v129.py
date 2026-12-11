"""Video 129 — ¿Por qué flotan los astronautas?  (Temporada 2 · regla vigente: pregunta situada)
Science: there is gravity in space; at the height of the space station Earth's gravity is almost as strong as on the
surface. Astronauts float because they are in free fall: the station, the crew and everything aboard are falling
toward Earth, but they also move sideways so fast that they keep missing it, so they fall around the planet (orbit).
Since they all fall together, nothing presses the crew against the floor and they appear to float.
Sources: NASA "What Is Microgravity?" (grades 5-8); Smithsonian How Things Fly "Falling Toward Earth".
Not claimed: altitude or orbital speed in figures, the exact percentage (generalised as "almost as strong"),
effects on the body.
"""
import math

ID = "129"
TITLE = "¿Por qué flotan los astronautas?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué en los videos del espacio los astronautas flotan?",
    "Mucha gente cree que en el espacio no hay gravedad.",
    "Pero allá arriba, la gravedad de la Tierra sigue casi igual de fuerte.",
    "La estación y los astronautas están cayendo todo el tiempo.",
    "Pero también avanzan de lado tan rápido que nunca llegan al suelo.",
    "Así caen alrededor de la Tierra: eso es estar en órbita.",
    "Como todo cae junto, nada los empuja contra el piso, y flotan.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"espacio", "astronautas", "flotan", "gravedad", "tierra", "fuerte", "estación", "cayendo", "lado",
            "rápido", "suelo", "alrededor", "órbita", "junto", "piso"}

EARTH = (45, 110, 200)
LAND = (70, 160, 90)
SUIT = (235, 238, 242)
VISOR = (255, 190, 80)
HULL = (150, 160, 175)
HULL_D = (95, 105, 122)


def astronaut(E, d, x, y, s, ang):
    ca, sa = math.cos(ang), math.sin(ang)

    def p(dx, dy):
        return (x + (dx * ca - dy * sa) * s, y + (dx * sa + dy * ca) * s)

    for (ax, ay, bx, by) in [(-30, 30, -80, 70), (30, 30, 85, 0), (-18, 90, -40, 170), (18, 90, 50, 165)]:
        E.line(d, [p(ax, ay), p(bx, by)], SUIT, 30 * s)
    body = [p(-40, 0), p(40, 0), p(40, 100), p(-40, 100)]
    E.poly(d, body, fill=SUIT)
    hx, hy = p(0, -40)
    E.circle(d, hx, hy, 45 * s, fill=SUIT)
    vx, vy = p(8, -42)
    E.circle(d, vx, vy, 28 * s, fill=VISOR)


def earth(E, d, x, y, r):
    E.circle(d, x, y, r, fill=EARTH)
    E.circle(d, x - r * 0.35, y - r * 0.2, r * 0.3, fill=LAND)
    E.circle(d, x + r * 0.3, y + r * 0.35, r * 0.22, fill=LAND)


def station(E, d, x, y, s):
    E.rrect(d, x - 50 * s, y - 18 * s, x + 50 * s, y + 18 * s, 8 * s, fill=HULL)
    E.rrect(d, x - 120 * s, y - 40 * s, x - 60 * s, y + 40 * s, 4 * s, fill=E.BLUE)
    E.rrect(d, x + 60 * s, y - 40 * s, x + 120 * s, y + 40 * s, 4 * s, fill=E.BLUE)
    E.line(d, [(x - 60 * s, y), (x + 60 * s, y)], HULL_D, 6 * s)


def module(E, d, x0, y0, x1, y1):
    E.rrect(d, x0, y0, x1, y1, 60, fill=(40, 52, 78), outline=HULL, w=10)
    E.rrect(d, x0 + 30, y1 - 50, x1 - 30, y1 - 30, 8, fill=HULL_D)  # floor


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: astronaut and a pencil drifting inside the station
        module(E, d, 80, 340, 1000, 1140)
        astronaut(E, d, 520 + 40 * math.sin(u * 1.3), 640 + 50 * math.sin(u * 1.7), 1.3, 0.3 * math.sin(u) + u * 0.25)
        px, py = 820 + 30 * math.sin(u * 2), 500 + 40 * math.cos(u * 1.5)
        a = u * 1.2
        E.line(d, [(px - 60 * math.cos(a), py - 60 * math.sin(a)), (px + 60 * math.cos(a), py + 60 * math.sin(a))], E.AMB, 14)
        E.circle(d, 250 + 20 * math.sin(u * 2.3), 920 - 30 * math.sin(u * 1.1), 26, fill=E.HOT)
    elif i == 1:  # many people think there is no gravity in space
        earth(E, d, 540, 1300, 520)
        station(E, d, 540 + 40 * math.sin(u), 520, 1.4)
        E.label(d, "¿SIN GRAVEDAD?", 540, 380, 60, E.WHITE)
        k = E.back_out(min(1.0, max(0.0, (u - 0.8) / 0.4)))
        if k > 0.05:
            E.cross(d, 540, 380, 120 * k, E.HOT, 14)
    elif i == 2:  # gravity up there is almost as strong
        earth(E, d, 540, 1300, 520)
        station(E, d, 540, 560, 1.3)
        k = E.ease(t)
        E.arrow(d, 540, 640, 540, 640 + 150 * k + 1, E.AMB, 12, 36)
        E.label(d, "GRAVEDAD", 800, 700, 46, E.AMB)
        E.pill(d, "CASI IGUAL DE FUERTE", 540, 360, 36)
    elif i == 3:  # station and astronauts are falling all the time
        y = 520 + 120 * ((u * 0.6) % 1.0)
        module(E, d, 260, y - 160, 820, y + 220)
        astronaut(E, d, 540, y, 0.9, 0.2)
        E.arrow(d, 920, y - 100, 920, y + 160, E.AMB, 10, 32)
        E.arrow(d, 160, y - 100, 160, y + 160, E.AMB, 10, 32)
        E.pill(d, "CAYENDO", 540, 1150, 36)
    elif i == 4:  # but they move sideways so fast they never reach the ground
        earth(E, d, 540, 1700, 700)
        k = E.ease(t)
        pts = []
        for j in range(41):
            s = j / 40 * k
            pts.append((200 + 680 * s, 520 + 160 * s * s))
        E.line(d, pts, E.MUTED, 6)
        sx, sy = pts[-1]
        station(E, d, sx, sy, 0.9)
        E.arrow(d, sx + 120, sy, sx + 260, sy, E.WHITE, 8, 26)
        E.arrow(d, sx, sy + 60, sx, sy + 160, E.AMB, 8, 26)
        E.label(d, "MUY RÁPIDO", 760, 400, 42, E.WHITE)
        E.pill(d, "NUNCA LLEGAN AL SUELO", 540, 1150, 34)
    elif i == 5:  # they fall around Earth: orbit
        earth(E, d, 540, 700, 210)
        E.circle(d, 540, 700, 340, outline=E.MUTED, w=4)
        a = -math.pi / 2 + u * 1.4
        sx, sy = 540 + 340 * math.cos(a), 700 + 340 * math.sin(a)
        station(E, d, sx, sy, 0.7)
        E.arrow(d, sx, sy, sx + (540 - sx) * 0.3, sy + (700 - sy) * 0.3, E.AMB, 7, 22)
        E.pill(d, "EN ÓRBITA", 540, 1150, 36)
    elif i == 6:  # everything falls together: nothing pushes them to the floor, they float
        bob = 30 * math.sin(u * 2)
        module(E, d, 200, 380, 880, 1080)
        astronaut(E, d, 540, 640 + bob, 1.0, 0.15 * math.sin(u))
        E.arrow(d, 960, 520, 960, 760, E.AMB, 10, 30)
        E.arrow(d, 120, 520, 120, 760, E.AMB, 10, 30)
        E.pill(d, "CAEN JUNTOS: FLOTAN", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.9), ("click", s[2] + 0.5), ("whoosh", s[3] + 0.4, 0.6),
            ("zip", s[4] + 0.4, 0.8), ("whoosh", s[5] + 0.5, 0.6), ("pop", s[6] + 0.5)]
