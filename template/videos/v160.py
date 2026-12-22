"""Video 160 — ¿Cómo sopla un ventilador sin aspas?  (Temporada 2 · regla vigente: pregunta situada)
Science: a "bladeless" fan does have blades: a motor-driven impeller hidden in the base draws air in through the base
and pushes it up into a hollow ring. The air leaves the ring at high speed through a narrow slit and follows the curved,
airfoil-shaped inner surface of the ring (Coanda effect). This fast jet drags the surrounding air of the room along with
it (entrainment/induction), so more air flows out of the front of the ring than enters through the base.
Sources: TechRadar "How do Dyson bladeless fans work" (Dyson engineer); US patents "Fan assembly" 7972111, 8308445.
Not claimed: numeric multiplication factor, air speed, power use, brands.
"""
import math

ID = "160"
TITLE = "¿Cómo sopla un ventilador sin aspas?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué un ventilador sin aspas sopla aire por un aro vacío?",
    "Sí tiene aspas, pero están escondidas dentro de la base.",
    "Un motor las hace girar, aspira aire y lo sube al aro hueco.",
    "El aire sale rápido por una ranura muy delgada.",
    "Esa corriente sigue la curva del aro, como un ala.",
    "Al pasar, ese chorro arrastra el aire que está alrededor.",
    "Por eso sopla más aire del que entra por la base.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"ventilador", "aspas", "sopla", "aire", "aro", "vacío", "escondidas", "base", "motor", "aspira", "sube",
            "hueco", "rápido", "ranura", "delgada", "corriente", "curva", "ala", "arrastra", "alrededor", "más", "entra"}

SHELL = (200, 208, 220)
SHELL_D = (120, 130, 148)
AIR = (150, 200, 245)
FAST = (255, 196, 80)


def ring_front(E, d, cx, cy, r, base_top, base_bot):
    """Front view: oval loop on a pedestal base."""
    E.rrect(d, cx - 90, base_top, cx + 90, base_bot, 30, SHELL_D, outline=SHELL, w=3)
    for k in range(5):
        yy = base_top + 40 + k * 26
        E.line(d, [(cx - 60, yy), (cx + 60, yy)], (80, 90, 108), 6)
    E.rrect(d, cx - 40, cy + r - 20, cx + 40, base_top + 10, 10, SHELL_D)
    E.circle(d, cx, cy, r + 26, outline=SHELL, w=28)
    E.circle(d, cx, cy, r - 6, outline=SHELL_D, w=4)


def airfoil(E, d, x0, y0, L, t, up=True, fill=SHELL):
    """Cross-section of the ring: rounded rear (left), thin trailing edge (right). Flat side faces the ring centre."""
    sg = -1 if up else 1
    top, bot = [], []
    n = 24
    for k in range(n + 1):
        s = k / n
        th = t * (1.2 * math.sqrt(max(s, 0.0)) * (1 - s) + 0.04)
        top.append((x0 + L * s, y0 + sg * th))
        bot.append((x0 + L * s, y0 - sg * th * 0.25))
    E.poly(d, top + bot[::-1], fill=fill)


def flow_arrows(E, d, x0, y0, x1, y1, u, color, n=3, w=6, speed=1.2):
    for j in range(n):
        ph = (u * speed + j / n) % 1.0
        xa = x0 + (x1 - x0) * ph
        ya = y0 + (y1 - y0) * ph
        dx, dy = (x1 - x0) * 0.12, (y1 - y0) * 0.12
        E.arrow(d, xa, ya, xa + dx, ya + dy, color, w, 20)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: air rushing out of the empty ring, ribbons fluttering
        ring_front(E, d, 540, 560, 230, 830, 1110)
        for j in range(4):
            ph = (u * 0.9 + j / 4) % 1.0
            E.circle(d, 540, 560, 30 + 190 * ph, outline=E.mix(AIR, (11, 18, 32), ph), w=6)
        for k, (x, y) in enumerate(((300, 470), (300, 650), (780, 470), (780, 650))):
            side = -1 if x < 540 else 1
            pts = []
            for m in range(8):
                pts.append((x + side * m * 22, y + 14 * math.sin(u * 14 + m * 0.9 + k)))
            E.line(d, pts, E.AMB, 10)
    elif i == 1:  # hidden blades in the base (cut-away window)
        ring_front(E, d, 540, 470, 170, 700, 1130)
        E.rrect(d, 430, 780, 650, 1060, 20, (24, 34, 56), outline=E.AMB, w=5)
        a = u * 10
        for k in range(6):
            b = a + k * math.pi / 3
            E.line(d, [(540, 920), (540 + 95 * math.cos(b), 920 + 95 * math.sin(b))], SHELL, 16)
        E.circle(d, 540, 920, 24, fill=E.AMB)
        E.label(d, "ASPAS", 820, 920, 50, E.AMB)
        E.arrow(d, 740, 920, 670, 920, E.AMB, 8, 24)
    elif i == 2:  # motor sucks air in through the base and sends it up into the hollow ring
        ring_front(E, d, 540, 560, 170, 820, 1130)
        E.circle(d, 540, 560, 187, outline=(24, 34, 56), w=10)
        for side in (-1, 1):
            flow_arrows(E, d, 540 + side * 330, 1000, 540 + side * 110, 1000, u, AIR, n=2, w=8)
        flow_arrows(E, d, 540, 810, 540, 740, u, FAST, n=2, w=8)
        for j in range(6):
            ang = math.pi / 2 + (j / 6 + u * 0.35) % 1.0 * 2 * math.pi
            px, py = 540 + 187 * math.cos(ang), 560 + 187 * math.sin(ang)
            qx, qy = 540 + 187 * math.cos(ang + 0.25), 560 + 187 * math.sin(ang + 0.25)
            E.arrow(d, px, py, qx, qy, FAST, 6, 18)
        E.label(d, "AIRE", 180, 940, 40, AIR)
        E.label(d, "MOTOR", 540, 1160, 44, E.COLD)
        E.label(d, "ARO HUECO", 860, 330, 44, FAST)
    elif i == 3:  # cross-section: fast air leaves through a thin slit onto the inner surface
        airfoil(E, d, 230, 760, 640, 300, up=True)
        k = E.ease(t)
        E.rrect(d, 300, 640, 420, 745, 16, (24, 34, 56))
        E.line(d, [(400, 745), (440, 772)], (24, 34, 56), 12)
        for j in range(3):
            ph = (u * 1.8 + j / 3) % 1.0
            xx = 450 + 380 * ph
            E.arrow(d, xx, 790, xx + 80, 790, FAST, 9, 26)
        E.label(d, "RANURA", 330, 900, 48, FAST)
        E.arrow(d, 360, 865, 425, 785, FAST, 5, 18)
        E.label(d, "CORTE DEL ARO", 540, 330, 44, E.MUTED)
        if k > 0.5:
            E.pill(d, "MUY RÁPIDO", 700, 1060, 40)
    elif i == 4:  # jet follows the curved surface, like a wing
        airfoil(E, d, 220, 640, 660, 250, up=True)
        pts = []
        for m in range(30):
            s = m / 29
            th = 250 * (1.2 * math.sqrt(s) * (1 - s) + 0.04)
            pts.append((220 + 660 * s, 640 + 30 + th * 0.25 * 0 + 20))
        E.line(d, pts, FAST, 6)
        for j in range(4):
            ph = (u * 1.2 + j / 4) % 1.0
            xx = 300 + 560 * ph
            E.arrow(d, xx, 662, xx + 60, 662, FAST, 8, 22)
        E.label(d, "SIGUE LA CURVA", 540, 840, 48, FAST)
        E.pill(d, "COMO UN ALA", 540, 1060, 42)
    elif i == 5:  # side view: jet drags surrounding air along (entrainment)
        airfoil(E, d, 330, 430, 330, 110, up=True)
        airfoil(E, d, 330, 930, 330, 110, up=False)
        k = E.ease(t)
        for yy in (470, 890):
            flow_arrows(E, d, 380, yy, 960, yy, u, FAST, n=3, w=8, speed=1.5)
        for yy in (560, 680, 800):
            flow_arrows(E, d, 120, yy, 960, yy, u, AIR, n=3, w=6, speed=0.8)
        for yy, sg in ((330, 1), (1040, -1)):
            flow_arrows(E, d, 380, yy, 600, yy + sg * 90, u, AIR, n=2, w=5, speed=0.8)
        if k > 0.4:
            E.label(d, "AIRE ARRASTRADO", 540, 1130, 46, AIR)
    elif i == 6:  # more air out than in
        ring_front(E, d, 330, 560, 170, 800, 1110)
        flow_arrows(E, d, 120, 1000, 230, 1000, u, AIR, n=1, w=6)
        E.label(d, "ENTRA", 150, 940, 40, AIR)
        for yy in (450, 520, 590, 660, 730):
            flow_arrows(E, d, 560, yy, 990, yy, u, FAST, n=2, w=10, speed=1.1)
        E.label(d, "SALE", 790, 360, 52, FAST)
        k = E.ease(t)
        if k > 0.5:
            E.pill(d, "MÁS AIRE", 760, 1060, 44)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.5, 0.6), ("zip", s[3] + 0.4, 0.8),
            ("whoosh", s[4] + 0.4, 0.6), ("whoosh", s[5] + 0.5, 0.6), ("pop", s[6] + 0.8)]
