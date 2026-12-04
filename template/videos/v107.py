"""Video 107 — ¿Cómo levanta tierra una excavadora?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: the engine (usually diesel) drives a hydraulic pump that pushes oil under pressure. Hoses carry the oil to
hydraulic cylinders; oil entering a cylinder pushes its piston and the rod slides out, so the cylinder gets longer.
Force = pressure x area (Pascal's principle): with a wide piston, the oil pressure becomes a very large force. Separate
cylinders move the boom, the arm (stick) and the bucket. The operator's levers open control valves that send oil to
each cylinder.
Sources: HowStuffWorks "Large Hydraulic Machines"; Volvo CE "Understanding excavator hydraulics, part 1";
Compact Equipment "How mini excavator hydraulic systems work".
Not claimed: pressures, tonnage, brands or models, cab swing, pilot/electronic control details.
"""
import math

ID = "107"
TITLE = "¿Cómo levanta tierra una excavadora?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué el brazo de una excavadora levanta tanta tierra?",
    "Su motor mueve una bomba que empuja aceite a presión.",
    "El aceite viaja por mangueras hasta unos cilindros hidráulicos.",
    "Dentro, el aceite empuja un pistón y el cilindro se alarga.",
    "Con un pistón ancho, esa presión da una fuerza enorme.",
    "Un cilindro sube la pluma, otro el brazo y otro el cucharón.",
    "Con palancas, el operador decide hacia dónde va el aceite.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"brazo", "excavadora", "tierra", "motor", "bomba", "aceite", "presión", "mangueras", "cilindros",
            "hidráulicos", "pistón", "alarga", "ancho", "fuerza", "pluma", "cucharón", "palancas", "operador"}

YEL = (245, 190, 40)
YEL_D = (190, 140, 20)
DARK = (50, 58, 74)
OIL = (230, 120, 40)
STEEL = (190, 198, 210)
SOIL = (150, 105, 70)
SOIL_D = (110, 76, 50)


def cyl(E, d, x0, y0, x1, y1, ext, w=26):
    """Hydraulic cylinder from (x0,y0) toward (x1,y1); ext 0..1 = rod out."""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    bl = L * 0.55
    bx, by = x0 + ux * bl, y0 + uy * bl
    E.line(d, [(x0, y0), (bx, by)], DARK, w)
    rl = bl * (0.35 + 0.45 * ext)
    E.line(d, [(bx - ux * 10, by - uy * 10), (bx + ux * rl, by + uy * rl)], STEEL, w * 0.45)
    return bx + ux * rl, by + uy * rl


def excavator(E, d, ox, oy, b, a, k, u, s=1.0, soil=True):
    """Side view. b, a, k = boom, arm, bucket angles (radians)."""
    E.rrect(d, ox - 230 * s, oy + 60 * s, ox + 230 * s, oy + 130 * s, 35 * s, DARK)
    for j in range(5):
        E.circle(d, ox - 180 * s + j * 90 * s, oy + 95 * s, 24 * s, fill=(90, 98, 116))
    E.rrect(d, ox - 200 * s, oy - 60 * s, ox + 160 * s, oy + 60 * s, 20 * s, YEL)
    E.rrect(d, ox - 190 * s, oy - 200 * s, ox - 40 * s, oy - 50 * s, 18 * s, YEL_D)
    E.rrect(d, ox - 170 * s, oy - 180 * s, ox - 70 * s, oy - 100 * s, 10 * s, (150, 200, 240))
    px, py = ox + 40 * s, oy - 40 * s
    bx, by = px + 330 * s * math.cos(b), py + 330 * s * math.sin(b)
    E.line(d, [(px, py), (bx, by)], YEL, 40 * s)
    mx, my = px + 200 * s * math.cos(b), py + 200 * s * math.sin(b)
    cyl(E, d, px + 40 * s, py + 70 * s, mx + 10 * s, my + 30 * s, 1.0, 26 * s)
    ax, ay = bx + 260 * s * math.cos(a), by + 260 * s * math.sin(a)
    E.line(d, [(bx, by), (ax, ay)], YEL_D, 32 * s)
    cx2, cy2 = px + 230 * s * math.cos(b), py + 230 * s * math.sin(b)
    cyl(E, d, cx2, cy2 - 34 * s, bx - 10 * s * math.sin(a), by - 40 * s, 1.0, 20 * s)
    kx, ky = ax + 90 * s * math.cos(k), ay + 90 * s * math.sin(k)
    E.poly(d, [(ax, ay), (kx, ky), (kx - 60 * s * math.sin(k), ky + 60 * s * math.cos(k)),
               (ax - 30 * s * math.sin(k), ay + 30 * s * math.cos(k))], fill=DARK)
    if soil:
        E.circle(d, (ax + kx) / 2, (ay + ky) / 2 + 10 * s, 30 * s, fill=SOIL)
    E.circle(d, px, py, 14 * s, fill=DARK)
    E.circle(d, bx, by, 12 * s, fill=DARK)
    return (px, py), (bx, by), (ax, ay)


def ground(E, d, y):
    E.rrect(d, 0, y, 1080, 1190, 0, E.mix((11, 18, 32), SOIL_D, 0.6))
    E.poly(d, [(700, y), (1000, y), (950, y + 60), (750, y + 60)], fill=SOIL_D)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: the arm is already lifting a bucket full of soil
        p = 0.5 + 0.5 * math.sin(u * 2.2)
        ground(E, d, 1000)
        excavator(E, d, 330, 880, -0.55 - 0.35 * p, 0.6 - 0.5 * p, 1.6 - 0.7 * p, u)
        for j in range(4):
            t = (u * 1.5 + j * 0.25) % 1.0
            E.circle(d, 780 + j * 30, 700 + 300 * t, 10, fill=SOIL)
    elif i == 1:  # engine drives a pump that pushes pressurised oil
        a = u * 8
        E.rrect(d, 100, 520, 420, 800, 30, DARK)
        for j in range(4):
            E.rrect(d, 130 + j * 70, 470, 180 + j * 70, 520, 8, (90, 98, 116))
        E.label(d, "MOTOR", 260, 870, 46, color=E.WHITE)
        E.line(d, [(420, 660), (560, 660)], STEEL, 18)
        E.circle(d, 680, 660, 120, fill=YEL_D)
        for j in range(6):
            aa = a + j * math.pi / 3
            E.line(d, [(680, 660), (680 + 100 * math.cos(aa), 660 + 100 * math.sin(aa))], DARK, 12)
        E.label(d, "BOMBA", 680, 870, 46, color=E.AMB)
        E.line(d, [(800, 660), (1000, 660)], OIL, 26)
        for j in range(3):
            t = (u * 0.9 + j * 0.33) % 1.0
            E.circle(d, 810 + 180 * t, 660, 12, fill=(255, 220, 140))
        E.label(d, "ACEITE", 900, 580, 42, color=OIL)
    elif i == 2:  # oil travels through hoses to the cylinders
        ground(E, d, 1000)
        (px, py), (bx, by), (ax, ay) = excavator(E, d, 300, 880, -0.8, 0.35, 1.3, u, soil=False)
        hose = [(330, 820), (430, 700), (px + 200, py - 120), (bx - 20, by - 60), (bx + 40, by + 20)]
        E.line(d, hose, OIL, 12)
        n = len(hose) - 1
        for j in range(5):
            t = (u * 0.6 + j * 0.2) % 1.0
            seg = min(n - 1, int(t * n)); f = t * n - seg
            x = hose[seg][0] + (hose[seg + 1][0] - hose[seg][0]) * f
            y = hose[seg][1] + (hose[seg + 1][1] - hose[seg][1]) * f
            E.circle(d, x, y, 12, fill=(255, 220, 140))
        E.label(d, "MANGUERAS", 760, 420, 46, color=OIL)
        E.label(d, "CILINDROS", 260, 560, 42, color=STEEL)
    elif i == 3:  # inside, oil pushes the piston and the cylinder gets longer
        ext = min(1.0, u / max(0.8, L * 0.8))
        E.rrect(d, 120, 580, 620, 800, 30, DARK)
        px = 160 + 380 * ext
        E.rrect(d, 140, 600, px, 780, 20, OIL)
        E.rrect(d, px, 590, px + 40, 790, 10, STEEL)
        E.rrect(d, px + 40, 665, px + 420, 715, 20, STEEL)
        E.arrow(d, px - 160, 690, px - 20, 690, E.WHITE, 8, 26)
        E.label(d, "PISTÓN", px + 20, 520, 44, color=STEEL)
        E.label(d, "ACEITE", 300, 880, 44, color=OIL)
        E.label(d, "SE ALARGA", 760, 940, 46, color=E.AMB)
    elif i == 4:  # wide piston: same pressure, big force
        g = 0.5 + 0.5 * math.sin(u * 4)
        E.rrect(d, 160, 650, 300, 750, 10, STEEL)
        E.arrow(d, 230, 620, 230, 560, E.AMB, 6, 20)
        E.label(d, "ESTRECHO", 230, 820, 38, color=E.WHITE)
        E.rrect(d, 480, 620, 940, 780, 14, STEEL)
        for j in range(5):
            x = 520 + j * 95
            E.arrow(d, x, 590, x, 470 - 40 * g, E.AMB, 10, 30)
        E.label(d, "ANCHO", 710, 850, 44, color=E.WHITE)
        E.label(d, "FUERZA ENORME", 710, 380, 48, color=E.AMB)
        E.label(d, "MISMA PRESIÓN", 540, 1020, 42, color=OIL)
    elif i == 5:  # three cylinders: boom, arm, bucket
        p = 0.5 + 0.5 * math.sin(u * 2.0)
        ground(E, d, 1040)
        (px, py), (bx, by), (ax, ay) = excavator(E, d, 300, 920, -0.7 - 0.25 * p, 0.5 - 0.4 * p, 1.5 - 0.6 * p, u)
        E.label(d, "PLUMA", (px + bx) / 2 - 90, (py + by) / 2 - 40, 40, color=YEL)
        E.label(d, "BRAZO", (bx + ax) / 2 + 120, (by + ay) / 2 - 10, 40, color=YEL_D)
        E.label(d, "CUCHARÓN", ax + 40, ay + 130, 40, color=STEEL)
    elif i == 6:  # levers send the oil where the operator wants
        t = math.sin(u * 3)
        E.rrect(d, 200, 700, 880, 880, 30, DARK)
        for j, x in enumerate((380, 700)):
            ang = (0.35 if j == 0 else -0.35) * t
            E.line(d, [(x, 700), (x + 200 * math.sin(ang), 700 - 200 * math.cos(ang))], STEEL, 18)
            E.circle(d, x + 200 * math.sin(ang), 700 - 200 * math.cos(ang), 36, fill=(40, 46, 60))
        E.label(d, "PALANCAS", 540, 960, 46, color=E.WHITE)
        E.line(d, [(540, 880), (540, 1060), (240, 1060)], OIL, 12)
        E.line(d, [(540, 1060), (840, 1060)], OIL, 12)
        side = 240 if t < 0 else 840
        E.circle(d, side, 1060, 22, fill=(255, 220, 140))
        E.label(d, "VÁLVULAS", 540, 1130, 38, color=OIL)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.2, 0.8), ("zip", s[1] + 0.5, 0.6), ("whoosh", s[2] + 0.5, 0.6), ("zip", s[3] + 0.5, 0.7),
            ("pop", s[4] + 0.8), ("click", s[5] + 0.6), ("click", s[6] + 0.6)]
