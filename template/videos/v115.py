"""Video 115 — ¿Cómo se recuesta un sillón reclinable?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: in a manual recliner, the side handle releases the mechanism (a catch/latch that keeps it closed). Under the
seat there is a linkage of metal bars joined by pivots (pins/rivets). The footrest sits on a folding "lazy tong"
(scissor) linkage: when released it stretches out and pushes the footrest forward. When the user leans back, their
weight pushes the backrest, which rotates about a pivot and reclines.
Sources: US7396074 "Linkage mechanism for a recliner chair"; USPC class 297/89 (legrest on lazy-tong linkage);
US4332417 "Reclining actuator for a recliner chair".
Not claimed: number of links, specific springs, powered recliners, recline angles, brands.
"""
import math

ID = "115"
TITLE = "¿Cómo se recuesta un sillón reclinable?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué sale el reposapiés al jalar la palanca del sillón?",
    "La palanca suelta un seguro del mecanismo.",
    "Debajo hay brazos de metal unidos por pernos que giran.",
    "Plegados, forman una tijera, como un acordeón cerrado.",
    "Al soltarse, la tijera se estira y saca el reposapiés.",
    "Si te echas hacia atrás, tu peso empuja el respaldo.",
    "El respaldo gira sobre un pivote y se inclina.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"reposapiés", "jalar", "palanca", "sillón", "suelta", "seguro", "mecanismo", "brazos", "metal", "pernos",
            "giran", "tijera", "acordeón", "estira", "saca", "atrás", "peso", "empuja", "respaldo", "pivote", "inclina"}

UPH = (176, 92, 70)      # upholstery
UPH_D = (120, 60, 46)
METAL = (175, 185, 200)
PIN = (255, 176, 32)


def scissor(E, d, ax, ay, bx, by, seg=95, color=METAL, w=12, pins=True):
    """Lazy-tong linkage from A to B: two crossing zigzags (2 cells)."""
    L = math.hypot(bx - ax, by - ay)
    if L < 1:
        return
    ux, uy = (bx - ax) / L, (by - ay) / L
    nx, ny = -uy, ux
    q = L / 4.0
    h = math.sqrt(max(0.0, seg * seg - q * q))
    h = min(h, 90)
    up, dn = [], []
    for k in range(5):
        s = q * k
        sign = 1 if k % 2 else 0
        px, py = ax + ux * s, ay + uy * s
        up.append((px + nx * h * sign, py + ny * h * sign))
        dn.append((px - nx * h * sign, py - ny * h * sign))
    E.line(d, up, color, w)
    E.line(d, dn, color, w)
    if pins:
        for p in up + dn:
            E.circle(d, p[0], p[1], 9, fill=PIN)


def chair(E, d, cx, cy, e=0.0, r=0.0, lever=0.0, hl_back=False, hl_link=False, show_link=True):
    """Side view, facing right. e = footrest extension 0..1, r = recline 0..1, lever = lever pull 0..1."""
    # base and frame
    E.rrect(d, cx - 230, cy + 110, cx + 120, cy + 170, 18, (70, 76, 92))
    E.rrect(d, cx - 210, cy + 40, cx + 110, cy + 110, 10, (60, 66, 80))
    # backrest (pivot at rear of seat)
    px, py = cx - 200, cy - 10
    a = math.radians(10 + 32 * r)
    tx, ty = px - math.sin(a) * 340, py - math.cos(a) * 340
    E.line(d, [(px, py), (tx, ty)], E.AMB if hl_back else UPH_D, 96)
    E.line(d, [(px + 8, py - 10), (tx + 8, ty - 6)], E.mix(UPH, E.AMB, 0.4) if hl_back else UPH, 70)
    # seat cushion
    E.rrect(d, cx - 220, cy - 50, cx + 140, cy + 45, 30, UPH)
    # armrest
    E.rrect(d, cx - 170, cy - 140, cx + 120, cy - 70, 30, UPH_D)
    # footrest linkage + pad
    ax, ay = cx + 100, cy + 60
    bx, by = cx + 150 + 220 * e, cy + 70 - 40 * e
    if show_link:
        scissor(E, d, ax, ay, bx, by, color=E.AMB if hl_link else METAL)
    ang = math.radians(90 - 80 * e)
    fx, fy = bx + math.cos(ang) * 150, by + math.sin(ang) * 150
    E.line(d, [(bx, by), (fx, fy)], UPH_D, 64)
    E.line(d, [(bx + 6, by - 6), (fx + 6, fy - 6)], UPH, 44)
    # lever on the side
    la = math.radians(-60 + 50 * lever)
    E.line(d, [(cx + 60, cy + 10), (cx + 60 + math.cos(la) * 110, cy + 10 + math.sin(la) * 110)], (120, 128, 146), 22)
    E.circle(d, cx + 60, cy + 10, 14, fill=METAL)
    return (px, py), (bx, by), (cx + 60 + math.cos(la) * 110, cy + 10 + math.sin(la) * 110)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: lever pulled and footrest already popping out
        t = min(1.0, 0.25 + u / 1.6)
        e = E.ease(t)
        _, _, lv = chair(E, d, 470, 800, e=e, r=0.0, lever=min(1.0, 0.4 + u))
        E.arrow(d, lv[0] - 60, lv[1] - 140, lv[0] - 10, lv[1] - 40, E.AMB, 8, 26)
    elif i == 1:  # the lever releases a catch of the mechanism
        lv = min(1.0, u / max(0.6, L * 0.5))
        E.rrect(d, 160, 560, 920, 1040, 30, (40, 48, 68))
        E.line(d, [(300, 980), (300 + 260 * math.cos(math.radians(-110 + 50 * lv)),
                                980 + 260 * math.sin(math.radians(-110 + 50 * lv)))], (60, 66, 80), 30)
        E.circle(d, 300, 980, 22, fill=METAL)
        E.line(d, [(300, 980), (560, 900)], METAL, 12)
        # catch hooked on a pin, lifting off as the lever is pulled
        E.circle(d, 700, 800, 26, fill=PIN)
        lift = 70 * lv
        E.poly(d, [(560, 900 - lift), (740, 760 - lift), (760, 800 - lift), (720, 830 - lift), (590, 930 - lift)], fill=METAL)
        E.label(d, "PALANCA", 300, 600, 48, color=E.WHITE)
        E.label(d, "SEGURO", 760, 640, 48, color=E.AMB)
        if lv >= 1.0:
            E.pill(d, "SUELTO", 540, 1120, 44)
    elif i == 2:  # metal arms joined by pins that rotate
        e = 0.5 + 0.35 * math.sin(u * 2.2)
        L2 = 260 + 360 * e
        scissor(E, d, 540 - L2 / 2, 760, 540 + L2 / 2, 760, seg=150, w=22, pins=False)
        Lx = L2 / 4
        h = min(140, math.sqrt(max(0.0, 150 * 150 - Lx * Lx)))
        for k in range(5):
            x = 540 - L2 / 2 + Lx * k
            for sgn in ((1, -1) if k % 2 else (0,)):
                y = 760 + sgn * h
                E.circle(d, x, y, 22, fill=PIN)
                E.line(d, [(x, y), (x + 14 * math.cos(u * 5), y + 14 * math.sin(u * 5))], (60, 40, 10), 5)
        E.label(d, "BRAZOS DE METAL", 540, 440, 54, color=METAL)
        E.pill(d, "PERNOS QUE GIRAN", 540, 1080, 42)
    elif i == 3:  # folded, they form a scissor, like a closed accordion
        e = 0.08 + 0.04 * math.sin(u * 3)
        L2 = 140 + 300 * e
        scissor(E, d, 380 - L2 / 2, 760, 380 + L2 / 2, 760, seg=150, w=22)
        for k in range(6):
            x = 700 + k * 32
            E.line(d, [(x, 620), (x + 16, 700), (x, 780), (x + 16, 860), (x, 900)], E.AMB, 8)
        E.label(d, "PLEGADA", 380, 520, 52, color=METAL)
        E.label(d, "ACORDEÓN", 780, 520, 52, color=E.AMB)
    elif i == 4:  # once released, the scissor stretches and pushes the footrest out
        e = E.ease(min(1.0, u / max(0.8, L * 0.7)))
        _, b, _ = chair(E, d, 420, 800, e=e, r=0.0, lever=1.0, hl_link=True)
        E.arrow(d, 640, 560, 880, 560, E.AMB, 8, 28)
        E.label(d, "REPOSAPIÉS", 760, 470, 48, color=E.WHITE)
    elif i == 5:  # if you lean back, your weight pushes the backrest
        r = 0.4 * E.ease(min(1.0, u / max(0.8, L * 0.7)))
        (px, py), _, _ = chair(E, d, 480, 820, e=1.0, r=r, lever=1.0, hl_back=True)
        a = math.radians(10 + 32 * r)
        mx, my = px - math.sin(a) * 220, py - math.cos(a) * 220
        E.arrow(d, mx + 230, my + 20, mx + 50, my - 10, E.AMB, 10, 34)
        E.pill(d, "TU PESO", 620, 420, 44)
    elif i == 6:  # the backrest rotates about a pivot and reclines
        r = 0.4 + 0.6 * E.ease(min(1.0, u / max(0.8, L * 0.7)))
        (px, py), _, _ = chair(E, d, 480, 820, e=1.0, r=r, lever=1.0, hl_back=True)
        E.circle(d, px, py, 30, outline=E.AMB, w=8)
        E.circle(d, px, py, 12, fill=E.AMB)
        E.label(d, "PIVOTE", px + 30, py + 230, 48, color=E.AMB)
        E.pill(d, "SE INCLINA", 700, 420, 44)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.2), ("click", s[1] + 0.6), ("zip", s[2] + 0.4, 0.8), ("pop", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("whoosh", s[5] + 0.5, 0.6), ("click", s[6] + 0.6)]
