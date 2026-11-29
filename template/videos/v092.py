"""Video 092 — ¿Cómo sabe el celular que lo giraste?  (Temporada 2 · piloto P3 · brazo B: pregunta situada)
Science: phones carry a MEMS accelerometer. A tiny silicon proof mass hangs from thin flexible silicon beams that act as
springs. Tilting the phone changes how gravity pulls on the mass, which shifts it by only a few nanometres (to tens of
nanometres, depending on design). Movable comb fingers on the mass sit between fixed electrodes, so the shift changes
the gaps and therefore the capacitance; the chip measures that electrical change along three perpendicular axes. From
the direction of gravity the operating system knows which way is down and rotates the screen.
Not claimed: beam width ("thinner than a hair"), that the gyroscope is or is not used by every phone.
"""
import math

ID = "092"
TITLE = "¿Cómo sabe el celular que lo giraste?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué la pantalla gira sola cuando pones el celular de lado?",
    "Dentro hay un chip que siente hacia dónde está el suelo.",
    "Tiene una pieza de silicio diminuta, colgada de resortes muy finos.",
    "Al girar el celular, la gravedad mueve esa pieza apenas unos nanómetros.",
    "Así cambia la distancia entre la pieza y unas placas fijas.",
    "El chip mide ese cambio eléctrico en tres direcciones.",
    "Con eso sabe dónde está el suelo, y gira la pantalla.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"pantalla", "gira", "celular", "lado", "chip", "suelo", "silicio", "diminuta", "resortes", "gravedad",
            "nanómetros", "distancia", "placas", "fijas", "eléctrico", "tres", "direcciones"}

PHONE = (34, 46, 74)
SCREEN = (60, 120, 200)
SIL = (150, 165, 190)
MASS = (70, 95, 140)


def phone(E, d, cx, cy, ang, screen_ang=None, chip=False):
    """Phone rotated by ang (radians). Screen content (a little window with lines) rotated by screen_ang."""
    w, h = 230, 440
    def rot(x, y, a):
        return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
    E.poly(d, [rot(-w / 2, -h / 2, ang), rot(w / 2, -h / 2, ang), rot(w / 2, h / 2, ang), rot(-w / 2, h / 2, ang)], fill=PHONE)
    sw, sh = w - 30, h - 50
    E.poly(d, [rot(-sw / 2, -sh / 2, ang), rot(sw / 2, -sh / 2, ang), rot(sw / 2, sh / 2, ang), rot(-sw / 2, sh / 2, ang)], fill=SCREEN)
    sa = ang if screen_ang is None else screen_ang
    # content: a "sun" icon and two text bars, upright in screen_ang
    s = 0.8
    E.circle(d, *rot(0, -60 * s, sa), 26, fill=E.AMB)
    for k, ln in enumerate((120, 80)):
        a0, a1 = rot(-ln / 2, (10 + 34 * k) * s, sa), rot(ln / 2, (10 + 34 * k) * s, sa)
        E.line(d, [a0, a1], E.WHITE, 12)
    if chip:
        c = rot(0, 120, ang)
        E.rrect(d, c[0] - 34, c[1] - 34, c[0] + 34, c[1] + 34, 6, E.AMB)


def mems(E, d, shift=0.0, hl_springs=False):
    """Proof mass in a frame, hung by zig-zag springs left and right; shift in px (exaggerated)."""
    E.rrect(d, 170, 470, 910, 950, 14, None, outline=E.MUTED, w=4)
    mx0, mx1 = 400 + shift, 680 + shift
    E.rrect(d, mx0, 600, mx1, 820, 12, MASS, outline=SIL, w=4)
    E.label(d, "PIEZA", (mx0 + mx1) / 2, 710, 40, color=E.WHITE)
    col = E.AMB if hl_springs else E.WHITE
    for side in (0, 1):
        xa, xb = (174, mx0) if side == 0 else (mx1, 906)
        pts = []
        n = 8
        for k in range(n + 1):
            x = xa + (xb - xa) * k / n
            pts.append((x, 710 + (0 if k in (0, n) else (30 if k % 2 else -30))))
        E.line(d, pts, col, 6)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: phone already turning, content rotating to stay upright
        p = E.ease(min(1.0, (u + 0.3) / 1.7))   # already turning at frame 0
        ang = -p * math.pi / 2
        scr = ang if p < 0.75 else ang + (p - 0.75) / 0.25 * (math.pi / 2)
        phone(E, d, 540, 730, ang, scr)
        E.arrow(d, 760, 420, 860, 560, E.WHITE, 7, 24)
    elif i == 1:  # chip that senses where the floor is
        phone(E, d, 540, 640, 0, chip=True)
        E.label(d, "CHIP", 700, 780, 44, color=E.AMB)
        E.arrow(d, 540, 900, 540, 1080, E.WHITE, 8, 28)
        E.line(d, [(300, 1110), (780, 1110)], E.MUTED, 6)
        E.label(d, "SUELO", 840, 1060, 40, color=E.MUTED)
    elif i == 2:  # tiny silicon piece hanging from springs
        mems(E, d, 0, hl_springs=True)
        E.label(d, "RESORTES", 540, 420, 46, color=E.AMB)
        E.label(d, "SILICIO", 540, 1030, 44, color=SIL)
    elif i == 3:  # gravity shifts the mass a tiny bit (exaggerated)
        p = E.ease(min(1.0, u / max(0.6, L * 0.5)))
        mems(E, d, 60 * p)
        E.arrow(d, 540 + 60 * p, 870, 540 + 60 * p + 110 * p + 1, 870, E.AMB, 8, 26)
        E.label(d, "GRAVEDAD", 540, 420, 46, color=E.AMB)
        E.label(d, "NANÓMETROS (DIBUJO EXAGERADO)", 540, 1030, 34, color=E.MUTED)
    elif i == 4:  # comb fingers: gap to fixed plates changes
        p = 0.5 + 0.5 * math.sin(u * 2.4)
        off = 26 * p
        for k in range(5):
            y = 470 + k * 120
            E.rrect(d, 200, y, 520, y + 30, 6, E.MUTED)            # fixed plate (left)
            E.rrect(d, 560, y + 50 - off, 880, y + 80 - off, 6, SIL)  # moving finger
        E.label(d, "PLACAS FIJAS", 360, 420, 40, color=E.MUTED)
        E.label(d, "PIEZA QUE SE MUEVE", 720, 1110, 38, color=SIL)
        E.arrow(d, 940, 640, 940, 600 - 20 * p, E.AMB, 6, 20)
    elif i == 5:  # measured in three directions
        ox, oy = 540, 780
        E.arrow(d, ox, oy, ox + 280, oy, E.AMB, 9, 30); E.label(d, "X", ox + 320, oy, 54, color=E.AMB)
        E.arrow(d, ox, oy, ox, oy - 320, E.COLD, 9, 30); E.label(d, "Y", ox, oy - 370, 54, color=E.COLD)
        E.arrow(d, ox, oy, ox - 210, oy + 200, E.WHITE, 9, 30); E.label(d, "Z", ox - 250, oy + 240, 54, color=E.WHITE)
        E.rrect(d, ox - 40, oy - 40, ox + 40, oy + 40, 8, SIL)
        E.label(d, "3 DIRECCIONES", 540, 360, 48, color=E.WHITE)
    elif i == 6:  # knows where the floor is, rotates the screen
        p = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        phone(E, d, 540, 680, -math.pi / 2, -math.pi / 2 + p * math.pi / 2)
        E.arrow(d, 540, 960, 540, 1110, E.WHITE, 8, 28)
        E.label(d, "SUELO", 700, 1080, 40, color=E.MUTED)
        E.label(d, "GIRA LA PANTALLA", 540, 380, 46, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.1, 1.0), ("pop", s[1] + 0.5), ("pop", s[2] + 0.5), ("click", s[3] + 0.6),
            ("click", s[4] + 0.6), ("pop", s[5] + 0.5), ("whoosh", s[6] + 0.4, 0.8)]
