"""Video 149 — ¿Cómo corta el pasto una podadora?  (Temporada 2 · regla vigente: pregunta situada)
Science: a rotary lawn mower has an engine or motor that spins a very sharp horizontal blade, suspended a few
centimeters above the ground, thousands of times per minute. It does not cut like scissors (as a reel mower does):
the tips at both ends of the blade strike each blade of grass so fast that it is cut on impact. Because the blade
turns at a fixed height above the ground, the grass is left at that height. The blade sits inside a housing (deck)
that keeps grass and objects from flying in every direction; the clippings go into a bag or back to the ground.
Sources: HowStuffWorks "How do rotary lawn mowers work?" and "How Lawn Mowers Work".
Not claimed: airflow from the blade's sail, height adjustment with the wheels, exact speeds or engine power.
"""
import math

ID = "149"
TITLE = "¿Cómo corta el pasto una podadora?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el pasto queda parejo después de pasar la podadora?",
    "Debajo de la podadora gira una cuchilla horizontal muy afilada.",
    "Un motor la hace girar miles de veces por minuto.",
    "No corta como unas tijeras: cortan las puntas de la cuchilla.",
    "Golpean cada hoja de pasto tan rápido que la cortan al chocar.",
    "La cuchilla gira siempre a la misma altura, así todo queda parejo.",
    "Una carcasa frena lo que sale volando y lleva los recortes a una bolsa.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"pasto", "parejo", "podadora", "debajo", "gira", "cuchilla", "horizontal", "afilada", "motor", "miles",
            "minuto", "tijeras", "puntas", "golpean", "hoja", "rápido", "chocar", "altura", "carcasa", "volando",
            "recortes", "bolsa"}

GRASS = (70, 170, 80)
GRASS_D = (40, 120, 55)
SOIL = (90, 65, 45)
BODY = (220, 60, 50)
STEEL = (205, 212, 222)


def lawn(E, d, x0, x1, y, h_left, h_right, cut_x=None, sway=0.0):
    """Row of grass blades on the ground; blades left of cut_x have height h_left, the rest h_right."""
    E.rrect(d, x0, y, x1, y + 60, 8, SOIL)
    n = int((x1 - x0) / 22)
    for j in range(n):
        x = x0 + 11 + 22 * j
        h = h_left if (cut_x is not None and x < cut_x) else h_right
        tip = x + 8 * math.sin(sway + j * 0.7)
        E.line(d, [(x, y), (tip, y - h)], GRASS if j % 2 else GRASS_D, 7)


def mower_side(E, d, x, y):
    """Side view: deck with wheels, blade line at ground clearance, handle and bag."""
    E.rrect(d, x - 200, y - 150, x + 200, y - 40, 30, BODY)
    E.circle(d, x - 150, y - 20, 40, fill=(40, 40, 46))
    E.circle(d, x + 150, y - 20, 40, fill=(40, 40, 46))
    E.rrect(d, x - 70, y - 230, x + 70, y - 150, 16, (60, 64, 72))  # motor
    E.line(d, [(x + 180, y - 140), (x + 330, y - 420)], (60, 64, 72), 14)
    E.rrect(d, x + 200, y - 260, x + 330, y - 120, 20, (90, 110, 90))  # bag


def blade_top(E, d, cx, cy, ang, R=300, w=46):
    ca, sa = math.cos(ang), math.sin(ang)
    E.line(d, [(cx - ca * R, cy - sa * R), (cx + ca * R, cy + sa * R)], STEEL, w)
    E.circle(d, cx, cy, 40, fill=(90, 96, 110))
    for sgn in (-1, 1):
        E.circle(d, cx + sgn * ca * R, cy + sgn * sa * R, 18, fill=E.AMB)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: mower rolling left, tall grass ahead, even grass behind
        x = 760 - 380 * min(1.0, u / 3.0)
        lawn(E, d, 60, 1020, 1000, 240, 70, cut_x=x - 200, sway=u * 3)
        mower_side(E, d, x, 1000)
        E.pill(d, "PAREJO", 900, 600, 40, bg=GRASS)
        E.label(d, "ALTO", 180, 680, 40, GRASS)
    elif i == 1:  # under the mower spins a sharp horizontal blade
        E.circle(d, 540, 760, 380, fill=BODY)
        E.circle(d, 540, 760, 350, fill=(40, 30, 34))
        blade_top(E, d, 540, 760, u * 9)
        E.label(d, "CUCHILLA", 540, 1180 - 40, 46, E.AMB)
        E.label(d, "VISTA DE ABAJO", 540, 330, 40, E.MUTED)
    elif i == 2:  # a motor spins it thousands of times per minute
        E.rrect(d, 400, 330, 680, 520, 30, (60, 64, 72))
        E.label(d, "MOTOR", 540, 425, 46, E.WHITE)
        E.line(d, [(540, 520), (540, 760)], (120, 126, 140), 20)
        blade_top(E, d, 540, 820, u * 14, R=320, w=36)
        for j in range(3):
            a0 = u * 6 + j * 2.1
            E.arrow(d, 540 + 400 * math.cos(a0), 820 + 120 * math.sin(a0),
                    540 + 400 * math.cos(a0 + 0.5), 820 + 120 * math.sin(a0 + 0.5), E.AMB, 6, 24)
        E.label(d, "MILES DE VUELTAS", 540, 1060, 44, E.AMB)
    elif i == 3:  # not like scissors: the tips cut
        E.line(d, [(160, 420), (380, 560)], STEEL, 16)
        E.line(d, [(160, 560), (380, 420)], STEEL, 16)
        E.cross(d, 270, 490, 90)
        E.label(d, "TIJERAS", 270, 660, 40, E.MUTED)
        blade_top(E, d, 700, 760, 0.3, R=260, w=40)
        for sgn in (-1, 1):
            E.circle(d, 700 + sgn * 260 * math.cos(0.3), 760 + sgn * 260 * math.sin(0.3),
                     30 + 10 * math.sin(u * 8), outline=E.AMB, w=6)
        E.label(d, "LAS PUNTAS", 700, 1060, 48, E.AMB)
    elif i == 4:  # they hit each grass blade so fast it is cut on impact
        x = 140 + 800 * ((u * 0.6) % 1.0)
        lawn(E, d, 140, 940, 1080, 110, 280, cut_x=x)
        E.rrect(d, x - 120, 950, x + 20, 980, 12, STEEL)
        E.circle(d, x + 20, 965, 16, fill=E.AMB)
        for j in range(4):
            px = x - 40 - 60 * j
            py = 900 - 70 * j - 20 * math.sin(u * 9 + j)
            E.line(d, [(px, py), (px + 30, py - 40)], GRASS, 7)
        E.label(d, "CORTE AL CHOCAR", 540, 600, 48, E.AMB)
    elif i == 5:  # the blade always turns at the same height
        lawn(E, d, 60, 1020, 1000, 80, 80)
        mower_side(E, d, 540, 1000)
        E.line(d, [(60, 920), (1020, 920)], E.AMB, 5)
        E.label(d, "MISMA ALTURA", 540, 560, 50, E.AMB)
        E.arrow(d, 900, 760, 900, 905, E.AMB, 6, 24)
    elif i == 6:  # the housing stops flying bits and sends clippings to a bag
        k = E.ease(t)
        E.rrect(d, 200, 600, 700, 900, 40, BODY)
        E.rrect(d, 240, 640, 660, 860, 30, (40, 30, 34))
        E.rrect(d, 760, 560, 960, 940, 30, (90, 110, 90))
        E.label(d, "BOLSA", 860, 500, 42, (150, 210, 150))
        E.label(d, "CARCASA", 450, 520, 42, BODY)
        for j in range(8):
            f = ((u * 0.8 + j / 8) % 1.0)
            px = 300 + 560 * f
            py = 760 + 60 * math.sin(j * 1.7 + f * 6)
            E.line(d, [(px, py), (px + 22, py - 10)], GRASS, 8)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("zip", s[1] + 0.4, 0.8), ("whoosh", s[2] + 0.5, 0.6), ("click", s[3] + 0.6),
            ("pop", s[4] + 0.5), ("click", s[5] + 0.7), ("whoosh", s[6] + 0.4, 0.6)]
