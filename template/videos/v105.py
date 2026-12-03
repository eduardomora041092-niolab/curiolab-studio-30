"""Video 105 — ¿Cómo se forma un tornado?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science (classic supercell tornado, simplified): there is usually warm, humid air near the ground and colder, drier air
above. Wind shear — the wind changing speed and direction with height — makes the air roll like a horizontal tube. The
strong updraft of the thunderstorm tilts that tube upright, so the rising air starts to rotate (mesocyclone). When the
rotating column is stretched and narrowed it spins faster (conservation of angular momentum, like a skater pulling in
the arms). If the rotating column reaches the ground, it is a tornado.
Sources: Britannica "Tornado formation"; Penn State METEO 3 "Putting a Spin on Supercells and Tornadoes"; Physics Today
"What we know and don't know about tornado formation".
Not claimed: wind speeds, Fujita scale, why only some supercells make tornadoes (still researched), rear-flank downdraft.
"""
import math

ID = "105"
TITLE = "¿Cómo se forma un tornado?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué una tormenta fuerte a veces baja un embudo que gira?",
    "Cerca del suelo hay aire cálido y húmedo; arriba, aire más frío.",
    "Además, en lo alto el viento sopla más fuerte y en otra dirección.",
    "Esa diferencia hace rodar el aire como un tubo acostado.",
    "La corriente que sube en la tormenta levanta ese tubo y lo pone de pie.",
    "Al estirarse y estrecharse, gira más rápido, como un patinador.",
    "Si ese embudo que gira toca el suelo, es un tornado.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"tormenta", "embudo", "gira", "suelo", "cálido", "húmedo", "frío", "viento", "fuerte", "dirección",
            "rodar", "tubo", "acostado", "sube", "levanta", "pie", "estirarse", "estrecharse", "rápido", "tornado"}

CLOUD = (90, 100, 125)
CLOUD_D = (60, 68, 90)
GROUND = (70, 120, 80)
WARM = (238, 120, 70)
COLDC = (90, 170, 255)
FUNNEL = (160, 170, 190)
DUST = (150, 120, 90)


def cloud(E, d, cx, cy, w, col=CLOUD):
    for k, (dx, dy, r) in enumerate([(-0.38, 0.05, 0.22), (-0.12, -0.08, 0.28), (0.15, -0.04, 0.26), (0.38, 0.06, 0.2),
                                     (0.0, 0.1, 0.3)]):
        E.circle(d, cx + dx * w, cy + dy * w, r * w, fill=col if k % 2 == 0 else E.mix(col, CLOUD_D, 0.4))


def funnel(E, d, cx, top, bottom, w_top, w_bot, ang, col=FUNNEL, bands=7):
    E.poly(d, [(cx - w_top, top), (cx + w_top, top), (cx + w_bot, bottom), (cx - w_bot, bottom)], fill=col)
    dark = E.mix(col, (40, 46, 60), 0.45)
    for k in range(bands):
        t = (k + 0.5) / bands
        y = top + (bottom - top) * t
        hw = w_top + (w_bot - w_top) * t
        ph = (ang * (1 + 1.5 * t) + k) % (2 * math.pi)
        x = cx + hw * 0.85 * math.cos(ph)
        if math.sin(ph) > 0:
            E.line(d, [(x - hw * 0.25, y - 8), (x + hw * 0.25, y + 8)], dark, 7)


def tube(E, d, cx, cy, length, r, ang, tilt=0.0):
    """Rolling tube of air, side view; tilt 0 = lying down, 1 = upright."""
    th = tilt * math.pi / 2
    ux, uy = math.cos(th), -math.sin(th)
    nx, ny = -uy, ux
    x0, y0 = cx - ux * length / 2, cy - uy * length / 2
    x1, y1 = cx + ux * length / 2, cy + uy * length / 2
    E.poly(d, [(x0 + nx * r, y0 + ny * r), (x1 + nx * r, y1 + ny * r), (x1 - nx * r, y1 - ny * r),
               (x0 - nx * r, y0 - ny * r)], fill=E.mix((11, 18, 32), COLDC, 0.45))
    n = 6
    for k in range(n):
        s = (k + 0.5) / n
        px, py = x0 + (x1 - x0) * s, y0 + (y1 - y0) * s
        ph = ang + k * 0.6
        o = r * math.cos(ph)
        if math.sin(ph) > 0:
            E.line(d, [(px + nx * o - ux * 14, py + ny * o - uy * 14), (px + nx * o + ux * 14, py + ny * o + uy * 14)],
                   E.WHITE, 8)
    # round end cap with a turning arrow: the tube spins around its own axis
    E.circle(d, x1, y1, r, fill=E.mix((11, 18, 32), COLDC, 0.7))
    a0 = ang % (2 * math.pi)
    pts = [(x1 + r * 0.65 * math.cos(a0 + k * 0.25), y1 + r * 0.65 * math.sin(a0 + k * 0.25)) for k in range(18)]
    E.line(d, pts, E.WHITE, 7)
    E.circle(d, pts[-1][0], pts[-1][1], 11, fill=E.WHITE)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: a rotating funnel is already coming down from the storm
        p = 0.55 + 0.45 * min(1.0, u / max(1.0, L))
        E.rrect(d, 0, 1080, 1080, 1190, 0, GROUND)
        cloud(E, d, 540, 480, 520)
        funnel(E, d, 540, 540, 520 + 560 * p, 150, 26, u * 6)
        if p > 0.95:
            for k in range(8):
                a = u * 5 + k * 0.8
                E.circle(d, 540 + 90 * math.cos(a), 1070 - 25 * abs(math.sin(a)), 14, fill=DUST)
        E.label(d, "GIRA", 820, 820, 50, color=E.AMB)
    elif i == 1:  # warm humid air near the ground, colder air above
        E.rrect(d, 0, 1090, 1080, 1190, 0, GROUND)
        E.rrect(d, 80, 800, 1000, 1070, 30, E.mix((11, 18, 32), WARM, 0.45))
        E.rrect(d, 80, 330, 1000, 600, 30, E.mix((11, 18, 32), COLDC, 0.45))
        for k in range(6):
            x = 160 + k * 150
            y = 1030 - ((u * 120 + k * 40) % 180)
            E.circle(d, x, y, 12, fill=WARM)
        E.label(d, "CÁLIDO Y HÚMEDO", 540, 935, 48, color=WARM)
        E.label(d, "FRÍO", 540, 465, 52, color=COLDC)
    elif i == 2:  # stronger wind, in another direction, up high
        E.rrect(d, 0, 1090, 1080, 1190, 0, GROUND)
        off = (u * 160) % 240
        for k in range(4):
            x = 60 + k * 240 + off * 0.35
            E.arrow(d, x, 1000, x + 90, 1000, WARM, 7, 22)
        for k in range(3):
            x = 60 + k * 330 + off
            E.arrow(d, x, 470, x + 230, 400, COLDC, 10, 32)
        E.label(d, "VIENTO FUERTE", 540, 330, 46, color=COLDC)
        E.label(d, "VIENTO SUAVE", 540, 1130, 40, color=WARM)
    elif i == 3:  # that difference rolls the air like a lying tube
        E.rrect(d, 0, 1090, 1080, 1190, 0, GROUND)
        E.arrow(d, 160, 1010, 360, 1010, WARM, 7, 22)
        E.arrow(d, 620, 430, 920, 430, COLDC, 10, 32)
        tube(E, d, 540, 720, 760, 110, u * 5)
        E.label(d, "TUBO QUE RUEDA", 540, 900, 46, color=E.AMB)
    elif i == 4:  # the storm's updraft lifts the tube and stands it up
        p = E.ease(min(1.0, u / max(0.8, L * 0.7)))
        E.rrect(d, 0, 1090, 1080, 1190, 0, GROUND)
        cloud(E, d, 540, 470, 500)
        tube(E, d, 540, 820 - 60 * p, 560, 90, u * 5, tilt=p)
        E.arrow(d, 840, 1060, 840, 640, E.AMB, 12, 34)
        E.label(d, "CORRIENTE QUE SUBE", 540, 1140, 40, color=E.AMB)
    elif i == 5:  # stretching and narrowing spins it faster, like a skater
        p = E.ease(min(1.0, u / max(0.8, L * 0.8)))
        w = 200 - 130 * p
        funnel(E, d, 400, 360, 1060, w, w * 0.8, u * (4 + 14 * p))
        # skater (simple figure) pulling arms in
        sx, sy = 820, 760
        E.circle(d, sx, sy - 170, 40, fill=E.WHITE)
        E.line(d, [(sx, sy - 130), (sx, sy + 40)], E.WHITE, 16)
        E.line(d, [(sx, sy + 40), (sx - 40, sy + 200)], E.WHITE, 14)
        E.line(d, [(sx, sy + 40), (sx + 40, sy + 200)], E.WHITE, 14)
        arm = 150 - 110 * p
        E.line(d, [(sx - arm, sy - 90), (sx + arm, sy - 90)], E.WHITE, 12)
        E.label(d, "MÁS RÁPIDO", 540, 1140, 48, color=E.AMB)
    elif i == 6:  # if the rotating funnel touches the ground, it is a tornado
        E.rrect(d, 0, 1080, 1080, 1190, 0, GROUND)
        cloud(E, d, 540, 480, 520)
        funnel(E, d, 540, 540, 1080, 140, 40, u * 8)
        for k in range(12):
            a = u * 6 + k * 0.55
            E.circle(d, 540 + (110 + 20 * (k % 3)) * math.cos(a), 1060 - 50 * abs(math.sin(a)), 16, fill=DUST)
        E.label(d, "TORNADO", 540, 1140, 56, color=E.HOT)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.8), ("pop", s[1] + 0.6), ("whoosh", s[2] + 0.5, 0.6), ("zip", s[3] + 0.6, 0.5),
            ("whoosh", s[4] + 0.5, 0.7), ("zip", s[5] + 0.8, 0.5), ("pop", s[6] + 0.6)]
