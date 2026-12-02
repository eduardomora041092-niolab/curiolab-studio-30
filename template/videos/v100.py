"""Video 100 — ¿Cómo corta el papel una guillotina de oficina?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: a lever paper cutter has a fixed blade along the edge of the base and a moving blade on the arm. The arm pivots
on an axis at one end, so it works as a lever lowered by the handle at the other end. The two blades pass very close to
each other (shear cut, like scissors): the paper trapped between both edges separates exactly along that line. The
moving blade comes down at an angle to the fixed edge, so the cutting point travels along the edge: it cuts one point at
a time and the force is concentrated there, which is why cutting takes little effort.
Sources: Wikipedia "Paper cutter"; MyBinding "How to use a guillotine paper cutter"; bookbinding.com "Basic principles".
Not claimed: angles, forces in newtons, sheet capacity, industrial straight-blade cutters with clamps.
"""
import math

ID = "100"
TITLE = "¿Cómo corta el papel una guillotina de oficina?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona una guillotina de oficina?",
    "Tiene una cuchilla fija en la mesa y otra en el brazo.",
    "El brazo es una palanca que gira sobre un eje.",
    "Al bajarlo, los filos se cruzan muy juntos, como unas tijeras.",
    "El papel atrapado entre ellos se parte en esa línea.",
    "La cuchilla baja inclinada y corta un punto a la vez.",
    "Así la fuerza se concentra ahí, y cortar cuesta poco.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"guillotina", "cuchilla", "fija", "brazo", "palanca", "eje", "filos", "tijeras", "papel", "línea",
            "inclinada", "punto", "fuerza", "concentra"}

BASE = (70, 92, 120)
BASE_D = (50, 66, 90)
ARM = (205, 212, 222)
PAPER = (245, 245, 235)
HANDLE = (40, 40, 48)

PX, PY = 170, 840      # pivot (slightly below the paper plane)
PAPER_Y = 820          # top of base / paper plane = fixed blade edge
ARM_LEN = 820


def arm_pts(theta):
    """Arm polygon for angle theta (radians, above horizontal). Bottom edge = moving blade."""
    ux, uy = math.cos(theta), -math.sin(theta)
    nx, ny = uy, -ux  # normal pointing "up" from the blade edge
    th = 46
    a = (PX, PY)
    b = (PX + ux * ARM_LEN, PY + uy * ARM_LEN)
    return [a, b, (b[0] + nx * th, b[1] + ny * th), (a[0] + nx * th, a[1] + ny * th)], b


def cut_x(theta):
    t = math.tan(max(theta, 1e-3))
    return PX + (PY - PAPER_Y) / t


def side_view(E, d, theta, labels=False, show_point=True, cut_progress=None):
    # base / table
    E.rrect(d, 100, PAPER_Y, 1000, PAPER_Y + 90, 14, BASE)
    E.line(d, [(100, PAPER_Y), (1000, PAPER_Y)], E.AMB if labels else BASE_D, 6)
    # paper sheet: the part to the right of the cut point is still whole
    cx = min(980, cut_x(theta))
    E.rrect(d, 230, PAPER_Y - 10, 980, PAPER_Y, 2, PAPER)
    if cut_progress is not None and cx > 240:
        E.line(d, [(240, PAPER_Y - 5), (cx, PAPER_Y - 5)], E.HOT, 3)
    # arm (moving blade)
    pts, end = arm_pts(theta)
    E.poly(d, pts, fill=ARM)
    E.line(d, [pts[0], pts[1]], E.HOT, 6)
    E.circle(d, end[0], end[1] - 20, 34, fill=HANDLE)
    E.circle(d, PX, PY - 10, 22, fill=(120, 130, 150))
    E.circle(d, PX, PY - 10, 9, fill=E.BG1)
    if show_point and 240 < cx < 980:
        E.circle(d, cx, PAPER_Y - 5, 16, fill=E.AMB)
    return cx


def front_section(E, d, k, split=0.0):
    """Cross-section across the cut line: fixed blade (left, below paper) and moving blade (right, coming down)."""
    # fixed blade block (edge at x=540)
    E.poly(d, [(220, 760), (540, 760), (540, 1060), (220, 1060)], fill=BASE)
    E.poly(d, [(500, 760), (540, 760), (540, 800)], fill=E.AMB)
    # paper: left part rests on fixed blade, right part deflects as the blade pushes
    dy = 90 * split
    E.rrect(d, 160, 744, 538, 758, 3, PAPER)
    E.poly(d, [(542, 744 + dy), (940, 744 + dy + 30 * split), (940, 758 + dy + 30 * split), (542, 758 + dy)], fill=PAPER)
    # moving blade (to the right of the edge, small gap)
    yb = 540 + k * 360
    E.poly(d, [(546, 400), (860, 400), (860, yb - 40), (546, yb)], fill=ARM)
    E.line(d, [(546, 400), (546, yb)], E.HOT, 6)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: the arm is already coming down and the cut point already travels
        theta = 0.42 - 0.40 * ((u * 0.55) % 1.0)
        side_view(E, d, theta, cut_progress=True)
        E.label(d, "GUILLOTINA", 600, 1020, 56, color=E.AMB)
        E.arrow(d, 860, 360, 860, 470, E.AMB, 8, 26)
    elif i == 1:  # fixed blade on the table, moving blade on the arm
        theta = 0.30 + 0.04 * math.sin(u * 3)
        side_view(E, d, theta, labels=True, show_point=False)
        E.label(d, "CUCHILLA FIJA", 560, 980, 44, color=E.AMB)
        E.label(d, "CUCHILLA MÓVIL", 620, 420, 44, color=E.HOT)
    elif i == 2:  # the arm is a lever turning on an axis
        theta = 0.25 + 0.15 * math.sin(u * 2.2)
        side_view(E, d, theta, show_point=False)
        E.circle(d, PX, PY - 10, 44, outline=E.AMB, w=6)
        E.label(d, "EJE", PX + 10, PY + 130, 46, color=E.AMB)
        pts, end = arm_pts(theta)
        E.arrow(d, end[0] + 60, end[1] - 120, end[0] + 60, end[1] + 40, E.AMB, 8, 26)
        E.label(d, "PALANCA", 560, 340, 50, color=E.WHITE)
    elif i == 3:  # edges cross very close, like scissors
        k = E.ease((u * 0.6) % 1.0)
        front_section(E, d, k * 0.9, split=0.0)
        E.label(d, "FILOS MUY JUNTOS", 540, 320, 46, color=E.WHITE)
        E.label(d, "FIJA", 360, 1110, 40, color=E.AMB)
        E.label(d, "MÓVIL", 720, 1110, 40, color=E.HOT)
        # small scissors icon (generic)
        E.line(d, [(880, 520), (1000, 600)], E.MUTED, 8)
        E.line(d, [(880, 600), (1000, 520)], E.MUTED, 8)
        E.circle(d, 870, 510, 16, outline=E.MUTED, w=5)
        E.circle(d, 870, 610, 16, outline=E.MUTED, w=5)
    elif i == 4:  # the trapped paper splits along that line
        p = E.ease(min(1.0, u / max(0.8, L * 0.5)))
        front_section(E, d, 0.85 + 0.15 * p, split=p)
        for y in range(380, 1080, 40):
            E.line(d, [(543, y), (543, y + 20)], E.AMB, 4)
        E.label(d, "LÍNEA DE CORTE", 300, 400, 42, color=E.AMB)
    elif i == 5:  # inclined blade: one point at a time
        theta = 0.30 - 0.28 * ((u * 0.45) % 1.0)
        cx = side_view(E, d, theta, cut_progress=True)
        if 240 < cx < 980:
            E.circle(d, cx, PAPER_Y - 5, 34, outline=E.AMB, w=6)
        E.label(d, "UN PUNTO A LA VEZ", 560, 1030, 48, color=E.AMB)
    elif i == 6:  # force concentrated at that point
        theta = 0.12
        cx = side_view(E, d, theta, cut_progress=True)
        pulse = 1 + 0.15 * math.sin(u * 10)
        E.arrow(d, cx, 360, cx, PAPER_Y - 40, E.HOT, 14 * pulse, 40)
        E.circle(d, cx, PAPER_Y - 5, 20 * pulse, fill=E.AMB)
        E.label(d, "FUERZA", cx - 170, 470, 50, color=E.HOT)
        E.label(d, "CUESTA POCO", 560, 1030, 48, color=E.WHITE)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.2, 0.6), ("click", s[1] + 0.6), ("whoosh", s[2] + 0.5, 0.6), ("zip", s[3] + 0.5, 0.5),
            ("pop", s[4] + 0.8), ("zip", s[5] + 0.5, 0.6), ("click", s[6] + 0.6)]
