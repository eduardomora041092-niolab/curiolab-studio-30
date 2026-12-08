"""Video 118 — ¿Cómo se mueven los limpiaparabrisas?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: a small electric motor combined with a worm-gear reduction powers the wipers. The worm gear slows the output
and multiplies the force (torque). A short crank (cam) on the output shaft is joined to a long rod; as the crank turns
continuously, it pushes and pulls the rod back and forth. The rod (and a second link) moves the levers at the base of
the wiper arms, so the arms swing: continuous rotation becomes a back-and-forth sweep.
Sources: HowStuffWorks "How Windshield Wipers Work" (auto.howstuffworks.com/wiper1.htm); Encyclopedia.com "Windshield wiper".
Not claimed: reduction ratio, speeds or intermittent modes, rain sensors, park position, exact linkage per model.
"""
import math

ID = "118"
TITLE = "¿Cómo se mueven los limpiaparabrisas?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona el limpiaparabrisas del auto?",
    "Bajo el parabrisas hay un motor eléctrico que gira sin parar.",
    "Un tornillo sin fin hace el giro más lento y con más fuerza.",
    "Ese engranaje hace girar una manivela corta.",
    "La manivela empuja y jala una varilla, adelante y atrás.",
    "La varilla mueve los brazos, que se balancean.",
    "Así, un giro continuo se vuelve un vaivén que barre el agua.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"limpiaparabrisas", "auto", "parabrisas", "motor", "eléctrico", "gira", "tornillo", "lento", "fuerza",
            "engranaje", "manivela", "empuja", "jala", "varilla", "adelante", "atrás", "brazos", "balancean",
            "giro", "continuo", "vaivén", "barre", "agua"}

GLASS = (70, 110, 160)
GLASS_D = (45, 75, 115)
METAL = (200, 205, 215)
DARK = (34, 42, 60)
BLADE = (25, 25, 30)
RAIN = (170, 210, 255)
PL, PR = (360, 712), (760, 712)   # wiper pivots
ARM = 290
GC = (600, 950)                   # gear centre
GR = 78
CR = 52                           # crank radius


def ang(th):
    """Wiper angle above horizontal-left for crank angle th."""
    return 0.18 + 1.25 * (0.5 - 0.5 * math.cos(th))


def scene_all(E, d, th, hl=None, rain=0.0, u=0.0):
    a = ang(th)
    # windshield
    E.poly(d, [(140, 712), (940, 712), (820, 320), (260, 320)], fill=GLASS)
    E.poly(d, [(140, 712), (940, 712), (920, 650), (160, 650)], fill=GLASS_D)
    # rain drops (fixed pseudo-random), only where the left arm has not just swept
    if rain > 0:
        for k in range(26):
            x = 240 + (k * 137) % 600
            y = 350 + (k * 89) % 320
            dx, dy = x - PL[0], PL[1] - y
            phi = math.atan2(dy, -dx) if dx < 0 else math.atan2(dy, -dx)
            if abs(phi - a) < 0.12:
                continue
            E.circle(d, x, y, 7, fill=RAIN)
    # dashboard / cowl panel with the mechanism
    E.rrect(d, 120, 760, 960, 1160, 30, DARK, outline=(70, 80, 100), w=4)
    # motor
    mcol = E.AMB if hl == "motor" else (120, 130, 150)
    E.rrect(d, 170, 990, 360, 1090, 18, mcol)
    E.label(d, "M", 265, 1040, 56, color=DARK)
    # worm shaft (helix strokes rotate with th)
    wcol = E.AMB if hl == "worm" else METAL
    E.line(d, [(360, GC[1] + GR + 8), (560, GC[1] + GR + 8)], wcol, 22)
    for k in range(6):
        x = 380 + k * 30 + (th * 8) % 30
        E.line(d, [(x, GC[1] + GR - 4), (x + 14, GC[1] + GR + 20)], DARK, 5)
    # gear wheel
    gcol = E.AMB if hl in ("worm", "gear") else METAL
    E.circle(d, GC[0], GC[1], GR, fill=(90, 100, 120), outline=gcol, w=8)
    for k in range(12):
        t = th + k * math.pi / 6
        E.line(d, [(GC[0] + (GR - 4) * math.cos(t), GC[1] + (GR - 4) * math.sin(t)),
                   (GC[0] + (GR + 10) * math.cos(t), GC[1] + (GR + 10) * math.sin(t))], gcol, 8)
    # crank
    cx, cy = GC[0] + CR * math.cos(th), GC[1] + CR * math.sin(th)
    ccol = E.AMB if hl == "crank" else (235, 120, 90)
    E.line(d, [GC, (cx, cy)], ccol, 18)
    E.circle(d, GC[0], GC[1], 12, fill=DARK)
    # levers at the pivots (rigid with the arms)
    lv = 80
    lr = (PR[0] - lv * math.sin(a), PR[1] + lv * math.cos(a))
    ll = (PL[0] - lv * math.sin(a), PL[1] + lv * math.cos(a))
    rcol = E.AMB if hl == "rod" else (160, 200, 120)
    E.line(d, [(cx, cy), lr], rcol, 12)
    E.line(d, [ll, lr], rcol, 10)
    E.circle(d, cx, cy, 11, fill=E.WHITE)
    for p, q in ((PL, ll), (PR, lr)):
        E.line(d, [p, q], METAL, 12)
    # wiper arms
    acol = E.AMB if hl == "arms" else BLADE
    for p in (PL, PR):
        tip = (p[0] - ARM * math.cos(a), p[1] - ARM * math.sin(a))
        E.line(d, [p, tip], acol, 12)
        # blade perpendicular-ish along the arm end
        bx, by = p[0] - (ARM - 130) * math.cos(a), p[1] - (ARM - 130) * math.sin(a)
        E.line(d, [(bx, by), tip], BLADE, 18)
        E.circle(d, p[0], p[1], 16, fill=METAL)
    return (cx, cy), lr


def scene(i, u, L, E, im, d):
    sp = 3.2
    if i == 0:  # in action from frame 0: wipers sweeping the rain
        scene_all(E, d, 1.2 + u * sp, rain=1.0, u=u)
    elif i == 1:  # an electric motor that spins non-stop
        scene_all(E, d, 1.2 + u * sp, hl="motor")
        E.label(d, "MOTOR ELÉCTRICO", 265, 920, 42, color=E.AMB)
        for j in range(3):  # spinning marks on the motor shaft end
            t = u * 9.0 + j * 2 * math.pi / 3
            E.circle(d, 380 + 22 * math.cos(t), GC[1] + GR + 8 + 22 * math.sin(t), 7, fill=E.AMB)
    elif i == 2:  # worm gear: slower and stronger
        scene_all(E, d, 1.2 + u * sp * 0.5, hl="worm")
        E.pill(d, "TORNILLO SIN FIN", 460, 1110, 32)
        E.pill(d, "MÁS LENTO", 820, 880, 32)
        E.pill(d, "MÁS FUERZA", 820, 960, 32, bg=E.HOT, fg=E.WHITE)
    elif i == 3:  # the gear turns a short crank
        (cx, cy), _ = scene_all(E, d, 1.2 + u * sp, hl="crank")
        E.label(d, "MANIVELA", 820, 1100, 44, color=E.AMB)
        E.arrow(d, 760, 1080, cx + 20, cy + 10, E.AMB, 6, 22)
    elif i == 4:  # the crank pushes and pulls a rod back and forth
        th = 1.2 + u * sp
        (cx, cy), lr = scene_all(E, d, th, hl="rod")
        E.label(d, "VARILLA", 860, 820, 44, color=(160, 200, 120))
        dirn = 1 if math.sin(th) > 0 else -1
        E.arrow(d, 840 - 45 * dirn, 900, 840 + 45 * dirn, 900, E.AMB, 8, 26)
    elif i == 5:  # the rod moves the arms, which swing
        scene_all(E, d, 1.2 + u * sp, hl="arms")
        E.label(d, "BRAZOS", 540, 380, 48, color=E.AMB)
    elif i == 6:  # continuous turn -> back-and-forth sweep
        th = 1.2 + u * sp
        (cx, cy), _ = scene_all(E, d, th, rain=1.0, u=u)
        E.pill(d, "GIRO", 850, 1100, 34)
        E.pill(d, "VAIVÉN", 540, 380, 36, bg=E.HOT, fg=E.WHITE)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("zip", s[1] + 0.4, 0.8), ("click", s[2] + 0.5), ("click", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("whoosh", s[5] + 0.4, 0.6), ("pop", s[6] + 0.6)]
