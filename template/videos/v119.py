"""Video 119 — ¿Cómo exprime la ropa una lavadora al centrifugar?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: in the spin cycle the drum turns fast. The drum wall pushes the clothes toward the centre (centripetal force),
forcing them to move in a circle. Nothing gives the water that push, because it can slip through the holes in the drum:
by inertia it tends to keep going in a straight line, so it leaves through the holes while the clothes stay inside
with much less water.
Sources: Explain that Stuff "Centrifuges" (explainthatstuff.com/centrifuges.html); Physics Forums "Newton's First Law
to explain washing machine spin cycle".
Not claimed: rpm, final moisture, "centrifugal force" as a real force, machine types.
"""
import math

ID = "119"
TITLE = "¿Cómo exprime la ropa una lavadora al centrifugar?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué la ropa sale casi seca después de centrifugar?",
    "Al centrifugar, el tambor de la lavadora gira muy rápido.",
    "Sus paredes empujan la ropa y la obligan a dar vueltas.",
    "Pero el agua tiende a seguir en línea recta.",
    "Las paredes del tambor están llenas de agujeros.",
    "El agua sale por ellos y la ropa se queda adentro.",
    "Así se escurre sin que nadie la exprima.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"ropa", "seca", "centrifugar", "tambor", "lavadora", "gira", "rápido", "paredes", "empujan", "vueltas",
            "agua", "línea", "recta", "agujeros", "sale", "adentro", "escurre", "exprima"}

C = (540, 740)
R = 300
TUB = (60, 72, 95)
DRUM = (190, 198, 212)
WATER = (90, 170, 240)
CLOTH = [(220, 90, 90), (90, 160, 220), (240, 190, 80), (140, 200, 120)]
NH = 24


def drum(E, d, rot, hl=None, wet=1.0):
    E.circle(d, C[0], C[1], R + 70, fill=TUB, outline=(90, 100, 125), w=6)
    E.circle(d, C[0], C[1], R, fill=(28, 34, 50), outline=E.AMB if hl == "wall" else DRUM, w=18)
    for k in range(NH):
        t = rot + 2 * math.pi * k / NH
        E.circle(d, C[0] + R * math.cos(t), C[1] + R * math.sin(t), 9,
                 fill=E.AMB if hl == "holes" else (28, 34, 50))
    # clothes pressed against the wall
    for k in range(4):
        t = rot + k * math.pi / 2 + 0.3
        for j in range(5):
            tt = t + (j - 2) * 0.13
            r = R - 48 + 8 * math.sin(j * 1.7)
            col = CLOTH[k]
            if wet < 1.0:
                col = tuple(min(255, int(c * (0.85 + 0.25 * (1 - wet)))) for c in col)
            E.circle(d, C[0] + r * math.cos(tt), C[1] + r * math.sin(tt), 40, fill=col)
        if wet > 0.3:
            E.circle(d, C[0] + (R - 48) * math.cos(t), C[1] + (R - 48) * math.sin(t), 14, fill=WATER)
    E.circle(d, C[0], C[1], 40, fill=DRUM)


def flying(E, d, rot, u, n=8, speed=1.0):
    """Water drops leaving tangentially through the holes."""
    for k in range(n):
        t0 = rot + 2 * math.pi * k / n
        s = ((u * speed + k * 0.37) % 1.0)
        px, py = C[0] + R * math.cos(t0), C[1] + R * math.sin(t0)
        tx, ty = -math.sin(t0), math.cos(t0)
        dist = 30 + 200 * s
        x, y = px + tx * dist + math.cos(t0) * 40 * s, py + ty * dist + math.sin(t0) * 40 * s
        if 270 < y < 1180 and 20 < x < 1060:
            E.circle(d, x, y, 12 - 5 * s, fill=WATER)


def scene(i, u, L, E, im, d):
    w = 5.0
    rot = u * w
    if i == 0:  # in action from frame 0: fast spin, water flying out
        drum(E, d, rot)
        flying(E, d, rot, u, n=10, speed=1.6)
    elif i == 1:  # the drum spins very fast
        drum(E, d, rot)
        for k in range(3):
            a0 = rot + k * 2 * math.pi / 3
            pts = [(C[0] + (R + 110) * math.cos(a0 + j * 0.08), C[1] + (R + 110) * math.sin(a0 + j * 0.08)) for j in range(10)]
            E.line(d, pts, E.AMB, 8)
            E.arrow(d, pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], E.AMB, 8, 26)
        E.pill(d, "GIRA RÁPIDO", 540, 1150, 36)
    elif i == 2:  # walls push the clothes inward, making them go round
        drum(E, d, rot, hl="wall")
        for k in range(4):
            t = rot + k * math.pi / 2 + 0.3
            E.arrow(d, C[0] + (R - 4) * math.cos(t), C[1] + (R - 4) * math.sin(t),
                    C[0] + (R - 140) * math.cos(t), C[1] + (R - 140) * math.sin(t), E.AMB, 8, 26)
        E.pill(d, "EMPUJE HACIA EL CENTRO", 540, 1150, 32)
    elif i == 3:  # water tends to go in a straight line
        rot = 0.9 + u * 0.6
        drum(E, d, rot)
        t0 = rot + 0.3
        px, py = C[0] + (R - 48) * math.cos(t0), C[1] + (R - 48) * math.sin(t0)
        tx, ty = -math.sin(t0), math.cos(t0)
        for j in range(8):
            a, b = 40 + j * 45, 40 + j * 45 + 25
            E.line(d, [(px + tx * a, py + ty * a), (px + tx * b, py + ty * b)], WATER, 6)
        s = min(1.0, u / max(0.8, L * 0.8))
        E.circle(d, px + tx * 360 * s, py + ty * 360 * s, 20, fill=WATER)
        E.pill(d, "LÍNEA RECTA", 540, 1150, 36)
    elif i == 4:  # drum walls are full of holes
        drum(E, d, rot * 0.3, hl="holes")
        E.pill(d, "AGUJEROS", 540, 1150, 36)
    elif i == 5:  # water exits through them, clothes stay inside
        drum(E, d, rot, wet=0.6)
        flying(E, d, rot, u, n=12, speed=1.4)
        E.pill(d, "EL AGUA SALE", 300, 1150, 30, bg=E.HOT, fg=E.WHITE)
        E.pill(d, "LA ROPA SE QUEDA", 760, 1150, 30)
    elif i == 6:  # wrung out without anyone squeezing
        drum(E, d, rot, wet=0.0)
        flying(E, d, rot, u, n=4, speed=1.0)
        E.pill(d, "CASI SECA", 540, 1150, 38)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("zip", s[1] + 0.4, 0.8), ("click", s[2] + 0.5), ("whoosh", s[3] + 0.4, 0.6),
            ("pop", s[4] + 0.5), ("whoosh", s[5] + 0.4, 0.6), ("pop", s[6] + 0.6)]
