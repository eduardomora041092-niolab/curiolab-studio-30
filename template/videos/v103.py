"""Video 103 — ¿Para qué sirve el embrague?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: the engine keeps turning even when the car is stopped. In a friction clutch a disc links the engine's flywheel
with the input shaft of the gearbox. Springs (the pressure plate / diaphragm spring) squeeze the disc against the
flywheel, and friction carries the rotation. Pressing the pedal takes that pressure away and the disc separates, so the
engine no longer drives the gearbox: gears can be changed without forcing them and the car can stop without stalling.
Releasing the pedal lets the springs clamp the disc again and the rotation reaches the wheels.
Sources: HowStuffWorks "What Is a Clutch?"; RAC "How does a clutch work?"; Haynes "Anatomy of your car's clutch".
Not claimed: forces or rpm, gearbox synchronisers, automatic or dual-clutch systems, hydraulic vs cable release.
"""
import math

ID = "103"
TITLE = "¿Para qué sirve el embrague?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué hay que pisar el embrague para cambiar de marcha?",
    "El motor gira sin parar, aunque el auto esté quieto.",
    "Un disco une el giro del motor con la caja de cambios.",
    "Unos resortes aprietan ese disco contra el volante del motor.",
    "Al pisar el pedal, el disco se separa y el motor gira solo.",
    "Así cambias de marcha sin forzar los engranajes.",
    "Al soltar el pedal, el disco vuelve a apretar y el auto avanza.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"pisar", "embrague", "marcha", "motor", "gira", "quieto", "disco", "caja", "cambios", "resortes",
            "aprietan", "volante", "pedal", "separa", "engranajes", "soltar", "avanza"}

STEEL = (170, 180, 196)
STEEL_D = (110, 120, 138)
DISC = (200, 120, 70)
SPRING = (120, 220, 140)
CAR = (60, 140, 220)
TYRE = (30, 34, 44)
SHOE = (90, 70, 60)


def spinning_block(E, d, x0, x1, cy, h, ang, col, n=8, lw=5):
    """Side view of a rotating disc: a slab with stripes that slide around it."""
    E.rrect(d, x0, cy - h / 2, x1, cy + h / 2, 8, col)
    dark = E.mix(col, (0, 0, 0), 0.35)
    for k in range(n):
        a = ang + 2 * math.pi * k / n
        if math.sin(a) > 0:
            y = cy + (h / 2 - 8) * math.cos(a)
            E.line(d, [(x0 + 4, y), (x1 - 4, y)], dark, lw)


def gearbox(E, d, x0, cy, ang, active=True):
    E.rrect(d, x0, cy - 170, x0 + 260, cy + 170, 24, (60, 74, 100))
    gear(E, d, x0 + 90, cy - 40, 60, 10, ang if active else 0, STEEL)
    gear(E, d, x0 + 180, cy + 60, 45, 8, -ang * 1.33 if active else 0, STEEL_D)


def gear(E, d, cx, cy, r, teeth, ang, col):
    pts = []
    for k in range(teeth * 2):
        a = ang + math.pi * k / teeth
        rr = r if k % 2 == 0 else r * 0.78
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    E.poly(d, pts, fill=col)
    E.circle(d, cx, cy, r * 0.25, fill=(40, 46, 60))


def drivetrain(E, d, u, gap=0.0, disc_speed=1.0, springs=False, labels=True, cy=720):
    a = u * 7.0
    # engine block + crank
    E.rrect(d, 60, cy - 220, 230, cy + 220, 24, (70, 80, 104))
    E.label(d, "MOTOR", 145, cy - 260, 38, color=E.WHITE) if labels else None
    E.line(d, [(230, cy), (290, cy)], STEEL, 22)
    spinning_block(E, d, 290, 340, cy, 420, a, STEEL)               # flywheel
    dx = 345 + gap                                                  # clutch disc
    spinning_block(E, d, dx, dx + 26, cy, 360, a * disc_speed, DISC)
    px = dx + 30                                                    # pressure plate
    spinning_block(E, d, px, px + 30, cy, 380, a * disc_speed, STEEL_D)
    if springs:
        for yy in (cy - 120, cy + 120):
            pts = [(px + 34 + k * 9, yy + (14 if k % 2 else -14)) for k in range(12)]
            E.line(d, pts, SPRING, 6)
            E.arrow(d, px + 150, yy, px + 40, yy, E.AMB, 6, 20)
    E.line(d, [(dx + 13, cy), (700, cy)], STEEL_D, 16)              # input shaft
    gearbox(E, d, 700, cy, a * disc_speed, active=disc_speed > 0.05)
    if labels:
        E.label(d, "CAJA DE CAMBIOS", 830, cy - 230, 34, color=E.WHITE)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: the foot is already pressing the pedal and the lever is moving
        press = 0.5 + 0.5 * math.sin(u * 3.2)
        # pedal arm pivot at top
        px, py = 360, 420
        ang = math.radians(70 + 25 * press)
        ex, ey = px + 520 * math.cos(ang), py + 520 * math.sin(ang)
        E.line(d, [(px, py), (ex, ey)], STEEL, 20)
        E.circle(d, px, py, 18, fill=STEEL_D)
        E.rrect(d, ex - 80, ey - 22, ex + 80, ey + 22, 10, (50, 56, 70))
        # shoe pressing it
        E.poly(d, [(ex - 120, ey - 40), (ex + 100, ey - 40), (ex + 140, ey - 140), (ex - 60, ey - 210)], fill=SHOE)
        E.label(d, "EMBRAGUE", ex, ey + 80, 44, color=E.AMB)
        # gear lever
        gx = 800 + 90 * math.sin(u * 1.6)
        E.line(d, [(800, 1080), (gx, 720)], STEEL, 18)
        E.circle(d, gx, 700, 46, fill=(40, 46, 60))
        E.label(d, "MARCHA", 800, 1140, 40, color=E.WHITE)
    elif i == 1:  # engine spins nonstop, car stays still
        a = u * 8
        E.rrect(d, 300, 360, 780, 760, 30, (70, 80, 104))
        gear(E, d, 540, 560, 130, 12, a, STEEL)
        E.label(d, "MOTOR GIRA", 540, 320, 46, color=E.AMB)
        # car parked below
        E.rrect(d, 240, 900, 840, 1040, 40, CAR)
        E.poly(d, [(360, 900), (420, 800), (680, 800), (740, 900)], fill=E.mix(CAR, (255, 255, 255), 0.25))
        for wx in (370, 710):
            E.circle(d, wx, 1050, 62, fill=TYRE)
            E.circle(d, wx, 1050, 26, fill=STEEL)
        E.label(d, "AUTO QUIETO", 540, 1150, 42, color=E.WHITE)
    elif i == 2:  # a disc links engine rotation to the gearbox
        drivetrain(E, d, u)
        E.label(d, "DISCO", 358, 1010, 42, color=DISC)
    elif i == 3:  # springs press the disc against the flywheel
        drivetrain(E, d, u, springs=True, labels=False)
        E.label(d, "RESORTES", 600, 480, 42, color=SPRING)
        E.label(d, "VOLANTE", 300, 1010, 40, color=STEEL)
        E.label(d, "DISCO", 470, 1080, 40, color=DISC)
    elif i == 4:  # pedal pressed: disc separates, engine spins alone
        p = E.ease(min(1.0, u / max(0.8, L * 0.4)))
        drivetrain(E, d, u, gap=70 * p, disc_speed=1 - p, labels=False)
        E.arrow(d, 400, 1000, 400 + 70 * p + 60, 1000, E.AMB, 8, 24)
        E.label(d, "SE SEPARA", 540, 1100, 46, color=E.AMB)
        E.label(d, "MOTOR GIRA SOLO", 330, 420, 38, color=E.WHITE)
    elif i == 5:  # gears change without forcing
        p = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        gear(E, d, 420, 700, 150, 14, 0.0, STEEL)
        gear(E, d, 420 + 240 + 200 * (1 - p), 700, 100, 10, math.pi / 10, DISC)
        E.label(d, "SIN FORZAR", 540, 1020, 50, color=E.AMB)
        E.label(d, "ENGRANAJES", 540, 420, 42, color=E.WHITE)
    elif i == 6:  # release the pedal: disc clamps again, car moves
        p = E.ease(min(1.0, u / max(0.8, L * 0.35)))
        drivetrain(E, d, u, gap=70 * (1 - p), disc_speed=p, labels=False, cy=620)
        cx = 300 + 300 * max(0.0, (u - L * 0.35) / max(0.5, L * 0.65))
        E.rrect(d, cx - 160, 960, cx + 160, 1060, 30, CAR)
        for wx in (cx - 95, cx + 95):
            E.circle(d, wx, 1070, 42, fill=TYRE)
        E.label(d, "AVANZA", cx, 900, 42, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.7), ("click", s[1] + 0.6), ("zip", s[2] + 0.5, 0.5), ("click", s[3] + 0.6),
            ("whoosh", s[4] + 0.5, 0.6), ("click", s[5] + 0.8), ("pop", s[6] + 0.6)]
