"""Video 109 — ¿Cómo se cierra un seguro de gancho?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: a snap hook / carabiner has a gate (the "seguro"), a small bar hinged at one end. It can only swing toward the
inside of the hook, so pushing it inward opens the hook. A spring inside is compressed while the gate is pushed; when
released, the spring pushes the gate back to the closed position. Closed, the free tip of the gate rests against the
hook's nose, so a load pulling from inside presses the gate against the nose and cannot open it.
Sources: Wikipedia "Carabiner"; Mammut "Carabiners for climbing: everything you need to know"; US patent 5005266
(self-closing carabiner).
Not claimed: strengths in kN, screw/twist locks, climbing safety advice, exact spring type.
"""
import math

ID = "109"
TITLE = "¿Cómo se cierra un seguro de gancho?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué la pestaña de un gancho se cierra sola al soltarla?",
    "El seguro es una pestaña con bisagra en un extremo.",
    "Solo gira hacia adentro: al empujarla, abre el gancho.",
    "Dentro, un resorte se comprime mientras la empujas.",
    "Al soltarla, el resorte la devuelve a su lugar.",
    "La punta del seguro apoya contra la nariz del gancho.",
    "Así, si la cuerda tira desde adentro, no se abre.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"pestaña", "gancho", "cierra", "sola", "seguro", "bisagra", "extremo", "adentro", "empujarla", "abre",
            "resorte", "comprime", "devuelve", "punta", "nariz", "cuerda", "tira"}

STEEL = (190, 198, 210)
STEEL_D = (120, 130, 148)
GATE = (245, 190, 40)
ROPE = (230, 120, 40)
SPR = (120, 220, 160)

# hook geometry (big C shape): spine on the left, nose at top-right, hinge at bottom-right
CX, CY = 540, 720


def hook(E, d, s=1.0, cx=CX, cy=CY):
    pts = []
    for j in range(0, 41):
        a = math.radians(-60 - j * 6)  # from -60 deg going counter-clockwise to -300 deg
        pts.append((cx + 260 * s * math.cos(a) * 0.85, cy + 330 * s * math.sin(a)))
    E.line(d, pts, STEEL, 46 * s)
    nose = pts[0]
    hinge = pts[-1]
    E.circle(d, nose[0], nose[1], 26 * s, fill=STEEL_D)
    E.circle(d, hinge[0], hinge[1], 22 * s, fill=STEEL_D)
    return nose, hinge


def gate(E, d, hinge, nose, open_a, s=1.0, spring=None):
    """Gate pivots at hinge; open_a 0 = closed (tip at nose), >0 rotates toward inside (left)."""
    hx, hy = hinge
    L = math.hypot(nose[0] - hx, nose[1] - hy) - 10 * s
    a0 = math.atan2(nose[1] - hy, nose[0] - hx)
    a = a0 - open_a
    tx, ty = hx + L * math.cos(a), hy + L * math.sin(a)
    E.line(d, [(hx, hy), (tx, ty)], GATE, (38 if spring is not None else 30) * s)
    E.circle(d, hx, hy, 14 * s, fill=(60, 66, 80))
    if spring is not None:  # zig-zag spring drawn inside the gate, compressed by 'spring' 0..1
        n = 9
        sl = L * (0.85 - 0.35 * spring)
        pts = []
        for j in range(n + 1):
            f = j / n
            px = hx + math.cos(a) * (20 * s + sl * f)
            py = hy + math.sin(a) * (20 * s + sl * f)
            off = (13 * s if j % 2 else -13 * s)
            pts.append((px - math.sin(a) * off, py + math.cos(a) * off))
        E.line(d, pts, (30, 90, 60), 7 * s)
    return tx, ty


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: a finger pushes the gate open and it snaps back shut
        ph = (u * 1.3 + 0.35) % 2.0
        oa = 0.45 * math.sin(math.pi * min(1.0, ph)) if ph < 1.0 else 0.0
        nose, hinge = hook(E, d)
        tx, ty = gate(E, d, hinge, nose, oa)
        E.circle(d, tx + 40, ty + 20, 34, fill=(225, 180, 150))
        if ph >= 1.0 and ph < 1.25:
            E.label(d, "¡CLIC!", 860, 420, 56, color=E.AMB)
    elif i == 1:  # the gate is a tab hinged at one end
        nose, hinge = hook(E, d)
        gate(E, d, hinge, nose, 0.15 + 0.1 * math.sin(u * 3))
        E.arrow(d, hinge[0] + 190, hinge[1] + 120, hinge[0] + 40, hinge[1] + 20, E.AMB, 7, 24)
        E.label(d, "BISAGRA", hinge[0] + 170, hinge[1] + 170, 44, color=E.AMB)
        E.label(d, "SEGURO", 860, 640, 46, color=GATE)
    elif i == 2:  # it only swings inward: pushing it opens the hook
        oa = 0.45 * min(1.0, u / max(0.6, L * 0.6))
        nose, hinge = hook(E, d)
        tx, ty = gate(E, d, hinge, nose, oa)
        E.arrow(d, tx + 150, ty + 10, tx + 40, ty + 10, E.WHITE, 8, 26)
        E.label(d, "HACIA ADENTRO", 540, 1120, 46, color=E.AMB)
        E.label(d, "ABIERTO", 540, 330, 44, color=E.WHITE)
    elif i == 3:  # inside, a spring is compressed while you push
        c = 0.5 + 0.5 * math.sin(u * 3)
        nose, hinge = hook(E, d)
        gate(E, d, hinge, nose, 0.4 * c, spring=c)
        E.label(d, "RESORTE", 860, 1000, 46, color=SPR)
        E.label(d, "SE COMPRIME", 540, 330, 44, color=E.WHITE)
    elif i == 4:  # when released, the spring pushes it back
        t = min(1.0, u / max(0.5, L * 0.5))
        oa = 0.45 * (1 - E.ease(t))
        nose, hinge = hook(E, d)
        tx, ty = gate(E, d, hinge, nose, oa, spring=oa / 0.45)
        if t < 1.0:
            E.arrow(d, tx + 20, ty + 60, tx + 120, ty + 20, E.AMB, 8, 26)
        else:
            E.label(d, "CERRADO", 860, 420, 50, color=E.AMB)
        E.label(d, "RESORTE", 540, 1120, 44, color=SPR)
    elif i == 5:  # the tip of the gate rests against the hook's nose
        g = 0.5 + 0.5 * math.sin(u * 4)
        nose, hinge = hook(E, d)
        gate(E, d, hinge, nose, 0.0)
        E.circle(d, nose[0], nose[1], 52 + 10 * g, outline=E.AMB, w=6)
        E.label(d, "NARIZ", nose[0] + 150, nose[1] - 30, 46, color=E.AMB)
        E.label(d, "PUNTA", nose[0] + 120, nose[1] + 120, 42, color=GATE)
    elif i == 6:  # a rope pulling from inside presses the gate against the nose: it stays shut
        k = 0.5 + 0.5 * math.sin(u * 5)
        nose, hinge = hook(E, d)
        gate(E, d, hinge, nose, 0.0)
        pts = [(462 + 178 * math.cos(math.radians(a)), 760 + 70 * math.sin(math.radians(a))) for a in range(0, 361, 10)]
        E.line(d, pts, ROPE, 20)
        E.line(d, [(300, 790), (240, 1000), (200, 1180)], ROPE, 20)
        E.arrow(d, 560, 760, 610 + 15 * k, 760, E.WHITE, 8, 26)
        E.label(d, "CUERDA", 260, 1000, 44, color=ROPE)
        E.label(d, "NO SE ABRE", 860, 330, 46, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.9), ("whoosh", s[1] + 0.3, 0.6), ("zip", s[2] + 0.5, 0.6), ("zip", s[3] + 0.5, 0.7),
            ("click", s[4] + 0.9), ("pop", s[5] + 0.6), ("whoosh", s[6] + 0.5, 0.6)]
