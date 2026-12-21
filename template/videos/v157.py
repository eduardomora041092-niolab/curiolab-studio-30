"""Video 157 — ¿Cómo se mantiene quieto un dron en el aire?  (Temporada 2 · regla vigente: pregunta situada)
Science: a quadcopter's four propellers push air downward; by Newton's third law the air pushes the drone upward
(thrust). To hover, the combined thrust of all propellers equals the drone's weight. Two propellers spin clockwise and
two counterclockwise, so their twisting forces cancel and the drone does not spin. A gyroscope and an accelerometer
(IMU) detect tilt, and the flight controller corrects each motor's speed hundreds of times per second to keep it level.
Sources: cursa.app "How Multirotor Drones Fly: Lift, Thrust and the Physics of Hovering"; DroneBot Workshop
"How does a quadcopter work".
Not claimed: specific motor speeds, battery figures, GPS/barometer details, exact update rate.
"""
import math

ID = "157"
TITLE = "¿Cómo se mantiene quieto un dron en el aire?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué un dron se queda quieto en el aire sin caerse?",
    "Sus cuatro hélices empujan el aire hacia abajo.",
    "El aire, a su vez, empuja al dron hacia arriba.",
    "Para flotar, ese empuje iguala su peso.",
    "Dos hélices giran al revés que las otras dos, y el dron no gira.",
    "Un giroscopio detecta cualquier inclinación cientos de veces por segundo.",
    "Y la computadora ajusta cada motor para mantenerlo nivelado.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"dron", "quieto", "aire", "caerse", "cuatro", "hélices", "empujan", "abajo", "empuja", "arriba", "flotar",
            "empuje", "iguala", "peso", "giran", "revés", "gira", "giroscopio", "inclinación", "cientos", "segundo",
            "computadora", "ajusta", "motor", "nivelado"}

BODY = (70, 80, 96)
ARM = (120, 130, 146)
PROP = (200, 210, 225)
AIR = (150, 200, 245)


def _rot(px, py, cx, cy, a):
    c, s = math.cos(a), math.sin(a)
    return (cx + (px - cx) * c - (py - cy) * s, cy + (px - cx) * s + (py - cy) * c)


def drone_side(E, d, x, y, s, u, tilt=0.0, spin=1.0):
    """Side view: body with two visible rotors (the other two are behind). tilt in radians."""
    R = lambda px, py: _rot(px, py, x, y, tilt)
    E.poly(d, [R(x - 300 * s, y - 12 * s), R(x + 300 * s, y - 12 * s), R(x + 300 * s, y + 12 * s),
               R(x - 300 * s, y + 12 * s)], fill=ARM)
    E.poly(d, [R(x - 110 * s, y - 50 * s), R(x + 110 * s, y - 50 * s), R(x + 110 * s, y + 50 * s),
               R(x - 110 * s, y + 50 * s)], fill=BODY)
    cxl, cyl = R(x, y + 15 * s)
    E.circle(d, cxl, cyl, 22 * s, fill=(30, 40, 60), outline=E.COLD, w=4)
    for k, side in enumerate((-1, 1)):
        mx, my = R(x + side * 300 * s, y - 40 * s)
        E.circle(d, mx, my, 26 * s, fill=(60, 66, 80))
        half = 150 * s * abs(math.cos(u * 25 * spin + k))
        half = max(half, 30 * s)
        a0 = R(x + side * 300 * s - half, y - 70 * s)
        a1 = R(x + side * 300 * s + half, y - 70 * s)
        E.line(d, [a0, a1], PROP, int(12 * s))


def air_down(E, d, x, y, u, n=3, length=260, color=AIR):
    for j in range(n):
        ph = (u * 1.4 + j / n) % 1.0
        yy = y + ph * length
        for dx in (-70, 0, 70):
            E.arrow(d, x + dx, yy, x + dx, yy + 60, color, 6, 18)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: drone hovering, props spinning, air pushed down, slight bob
        yy = 560 + 14 * math.sin(u * 4)
        drone_side(E, d, 540, yy, 1.1, u)
        air_down(E, d, 210, yy + 10, u)
        air_down(E, d, 870, yy + 10, u)
        E.line(d, [(120, 1130), (960, 1130)], (60, 80, 110), 8)
    elif i == 1:  # four propellers push air down (top view + air arrows)
        cx, cy = 540, 620
        for k, (dx, dy) in enumerate(((-220, -150), (220, -150), (-220, 150), (220, 150))):
            E.line(d, [(cx, cy), (cx + dx, cy + dy)], ARM, 22)
            E.circle(d, cx + dx, cy + dy, 105, fill=(40, 52, 76), outline=PROP, w=3)
            a = u * 9 * (1 if k in (0, 3) else -1)
            E.line(d, [(cx + dx - 95 * math.cos(a), cy + dy - 95 * math.sin(a)),
                       (cx + dx + 95 * math.cos(a), cy + dy + 95 * math.sin(a))], PROP, 14)
        E.rrect(d, cx - 80, cy - 80, cx + 80, cy + 80, 24, BODY)
        E.pill(d, "4 HÉLICES", 540, 310, 40)
        for k, xx in enumerate((240, 420, 660, 840)):
            ph = (u * 1.3 + k * 0.25) % 1.0
            E.arrow(d, xx, 930 + 120 * ph, xx, 990 + 120 * ph, AIR, 8, 22)
        E.label(d, "AIRE HACIA ABAJO", 540, 1150, 44, AIR)
    elif i == 2:  # reaction: air pushes drone up
        yy = 600
        drone_side(E, d, 540, yy, 1.0, u)
        air_down(E, d, 240, yy + 20, u)
        air_down(E, d, 840, yy + 20, u)
        k = E.ease(t)
        E.arrow(d, 540, yy - 90, 540, yy - 90 - 220 * k, E.AMB, 14, 40)
        E.label(d, "EMPUJE", 780, 420, 52, E.AMB)
    elif i == 3:  # thrust equals weight: balanced arrows
        yy = 680
        drone_side(E, d, 540, yy, 1.0, u)
        E.arrow(d, 540, yy - 70, 540, yy - 330, E.AMB, 14, 40)
        E.label(d, "EMPUJE", 760, yy - 260, 44, E.AMB)
        E.arrow(d, 540, yy + 70, 540, yy + 330, E.HOT, 14, 40)
        E.label(d, "PESO", 740, yy + 260, 44, E.HOT)
        E.pill(d, "EMPUJE = PESO", 540, 1130, 40)
    elif i == 4:  # two CW, two CCW: twist cancels
        cx, cy = 540, 660
        for k, (dx, dy) in enumerate(((-230, -200), (230, -200), (-230, 200), (230, 200))):
            cw = k in (0, 3)
            E.line(d, [(cx, cy), (cx + dx, cy + dy)], ARM, 22)
            col = E.AMB if cw else E.COLD
            E.circle(d, cx + dx, cy + dy, 125, outline=col, w=6)
            a = u * 7 * (1 if cw else -1)
            E.line(d, [(cx + dx - 105 * math.cos(a), cy + dy - 105 * math.sin(a)),
                       (cx + dx + 105 * math.cos(a), cy + dy + 105 * math.sin(a))], PROP, 14)
            # curved direction arrow on the ring
            b = a * 0.5
            sgn = 1 if cw else -1
            p0 = (cx + dx + 125 * math.cos(b), cy + dy + 125 * math.sin(b))
            p1 = (cx + dx + 125 * math.cos(b + sgn * 0.5), cy + dy + 125 * math.sin(b + sgn * 0.5))
            E.arrow(d, p0[0], p0[1], p1[0], p1[1], col, 6, 22)
        E.rrect(d, cx - 80, cy - 80, cx + 80, cy + 80, 24, BODY)
        E.label(d, "HORARIO", 300, 330, 38, E.AMB)
        E.label(d, "ANTIHORARIO", 780, 330, 38, E.COLD)
        E.pill(d, "NO GIRA", 540, 1120, 40)
    elif i == 5:  # gyroscope detects tilt
        tilt = 0.18 * math.sin(u * 3)
        drone_side(E, d, 540, 640, 1.0, u, tilt=tilt)
        E.circle(d, 540, 900, 95, outline=E.COLD, w=6)
        E.line(d, [(540 - 80 * math.cos(tilt), 900 - 80 * math.sin(tilt)),
                   (540 + 80 * math.cos(tilt), 900 + 80 * math.sin(tilt))], E.AMB, 8)
        E.label(d, "GIROSCOPIO", 540, 1060, 44, E.COLD)
        E.pill(d, "INCLINACIÓN", 540, 340, 40, bg=E.HOT)
    elif i == 6:  # computer adjusts each motor, drone levels out
        k = E.ease(t)
        tilt = 0.22 * (1 - k)
        drone_side(E, d, 540, 620, 1.0, u, tilt=tilt)
        E.rrect(d, 400, 820, 680, 960, 20, (30, 44, 70), outline=E.COLD, w=4)
        E.label(d, "COMPUTADORA", 540, 890, 34, E.COLD)
        E.arrow(d, 440, 820, 280, 700, E.AMB, 6, 20)
        E.arrow(d, 640, 820, 800, 700, E.AMB, 6, 20)
        E.label(d, "MENOS", 220, 780, 40, E.COLD)
        E.label(d, "MÁS", 880, 780, 40, E.AMB)
        if k > 0.95:
            E.pill(d, "NIVELADO", 540, 1110, 40)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("whoosh", s[1] + 0.4, 0.6), ("pop", s[2] + 0.5), ("click", s[3] + 0.5),
            ("zip", s[4] + 0.4, 0.8), ("click", s[5] + 0.5), ("pop", s[6] + 0.8)]
