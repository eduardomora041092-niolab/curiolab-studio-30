"""Video 151 — ¿Cómo vuela un helicóptero?  (Temporada 2 · regla vigente: pregunta situada)
Science: the main rotor blades of a helicopter are rotating wings: they work like the airfoils of an airplane wing.
Spinning fast, the air flowing over them produces lift. When the total lift equals the helicopter's weight, it hovers;
increasing the pitch angle of the blades (collective) increases lift and it climbs. The spinning rotor makes the body
tend to turn the opposite way (torque), so the tail rotor pushes sideways and keeps the nose straight.
Sources: HowStuffWorks "How Helicopters Fly"; Pilot Institute "How Do Helicopters Fly".
Not claimed: that blade profiles are identical to airplane wings, rotor speeds, cyclic control, twin-rotor designs.
"""
import math

ID = "151"
TITLE = "¿Cómo vuela un helicóptero?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué un helicóptero puede quedarse quieto en el aire?",
    "Sus aspas tienen forma de ala, como las de un avión.",
    "Al girar rápido, el aire que pasa por ellas crea sustentación.",
    "Si esa fuerza iguala su peso, se queda quieto.",
    "Con más inclinación en las aspas, hay más fuerza, y sube.",
    "Pero el giro del rotor empuja el cuerpo a girar al revés.",
    "El rotor de cola empuja de lado y lo mantiene recto.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"helicóptero", "quieto", "aire", "aspas", "ala", "avión", "girar", "rápido", "sustentación", "fuerza",
            "iguala", "peso", "inclinación", "sube", "rotor", "cuerpo", "revés", "cola", "lado", "recto"}

BODY = (230, 90, 70)
GLASS = (120, 190, 240)
DARK = (40, 44, 54)
SKY = (70, 130, 200)


def heli(E, d, x, y, u, s=1.0, rot_speed=14.0, tail_spin=True):
    """Side view: cabin, tail boom, skids, main rotor (foreshortened spinning blade) and tail rotor."""
    E.line(d, [(x + 60 * s, y), (x + 330 * s, y - 30 * s)], BODY, int(26 * s))
    E.poly(d, [(x + 320 * s, y - 30 * s), (x + 360 * s, y - 110 * s), (x + 380 * s, y - 110 * s), (x + 350 * s, y - 20 * s)],
           fill=BODY)
    E.circle(d, x, y, 110 * s, fill=BODY)
    E.circle(d, x - 45 * s, y - 20 * s, 60 * s, fill=GLASS)
    E.line(d, [(x - 90 * s, y + 140 * s), (x + 90 * s, y + 140 * s)], DARK, int(10 * s))
    E.line(d, [(x - 50 * s, y + 100 * s), (x - 50 * s, y + 140 * s)], DARK, int(8 * s))
    E.line(d, [(x + 50 * s, y + 100 * s), (x + 50 * s, y + 140 * s)], DARK, int(8 * s))
    E.line(d, [(x, y - 110 * s), (x, y - 140 * s)], DARK, int(12 * s))
    for k in range(2):
        a = u * rot_speed + k * math.pi
        half = 330 * s * abs(math.cos(a)) + 30 * s
        E.line(d, [(x - half, y - 140 * s), (x + half, y - 140 * s)], (60, 64, 76), int(10 * s))
    ta = u * 20 if tail_spin else 0
    for k in range(2):
        a = ta + k * math.pi / 2
        E.line(d, [(x + 365 * s - 55 * s * math.cos(a), y - 80 * s - 55 * s * math.sin(a)),
                   (x + 365 * s + 55 * s * math.cos(a), y - 80 * s + 55 * s * math.sin(a))], DARK, int(8 * s))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: helicopter hovering, rotor spinning, gentle bob
        bob = 10 * math.sin(u * 3)
        E.rrect(d, 60, 1110, 1020, 1180, 16, (60, 110, 70))
        heli(E, d, 470, 720 + bob, u)
        E.pill(d, "QUIETO", 540, 1040, 42)
    elif i == 1:  # blades are shaped like a wing
        k = E.back_out(t)
        cx, cy = 540, 560
        E.poly(d, [(cx - 330 * k, cy + 20), (cx - 200 * k, cy - 60), (cx + 120 * k, cy - 40), (cx + 330 * k, cy + 10),
                   (cx + 120 * k, cy + 30), (cx - 200 * k, cy + 40)], fill=(70, 74, 88))
        E.label(d, "ASPA", 540, 420, 50, E.AMB)
        E.poly(d, [(cx - 330, 900), (cx - 200, 820), (cx + 120, 840), (cx + 330, 890), (cx + 120, 910),
                   (cx - 200, 920)], fill=E.SIL)
        E.label(d, "ALA DE AVIÓN", 540, 1020, 46, E.SIL)
    elif i == 2:  # spinning: air flows over the blades and creates lift
        k = E.ease(t)
        heli(E, d, 470, 820, u, 0.9)
        for j in range(5):
            xx = 200 + 140 * j
            ph = (u * 2 + j * 0.3) % 1.0
            E.arrow(d, xx, 330 + 40 * ph, xx, 450 + 40 * ph, E.COLD, 6, 20)
        E.arrow(d, 470, 620, 470, 620 - 200 * k, E.AMB, 14, 40)
        E.pill(d, "SUSTENTACIÓN", 800, 560, 38)
    elif i == 3:  # lift equals weight: hovers
        heli(E, d, 470, 720 + 6 * math.sin(u * 3), u, 0.85)
        E.arrow(d, 470, 560, 470, 340, E.AMB, 14, 40)
        E.arrow(d, 470, 900, 470, 1120, E.HOT, 14, 40)
        E.pill(d, "FUERZA", 220, 400, 40)
        E.pill(d, "PESO", 220, 1060, 40, bg=E.HOT)
        E.label(d, "=", 220, 730, 110, E.WHITE)
    elif i == 4:  # more blade pitch -> more lift -> climbs
        k = E.ease(t)
        cy = 900 - 300 * k
        heli(E, d, 470, cy, u, 0.85)
        ang = 0.1 + 0.4 * k
        E.line(d, [(830 - 120 * math.cos(ang), 1000 + 120 * math.sin(ang)),
                   (830 + 120 * math.cos(ang), 1000 - 120 * math.sin(ang))], (70, 74, 88), 22)
        E.label(d, "MÁS INCLINACIÓN", 760, 1140, 40, E.AMB)
        E.arrow(d, 470, cy - 160, 470, cy - 320, E.AMB, 14 + int(8 * k), 40)
        E.pill(d, "SUBE", 200, 400, 42)
    elif i == 5:  # torque: body tends to turn the opposite way (top view)
        k = E.ease(t)
        cx, cy = 540, 720
        for kk in range(2):
            a = u * 8 + kk * math.pi
            E.line(d, [(cx - 330 * math.cos(a), cy - 330 * math.sin(a)), (cx + 330 * math.cos(a), cy + 330 * math.sin(a))],
                   (70, 74, 88), 14)
        b = -0.5 * k
        E.line(d, [(cx, cy), (cx + 300 * math.cos(b), cy + 300 * math.sin(b))], BODY, 30)
        E.circle(d, cx, cy, 90, fill=BODY)
        E.circle(d, cx, cy, 20, fill=DARK)
        E.label(d, "ROTOR", 540, 330, 46, E.COLD)
        E.label(d, "CUERPO: AL REVÉS", 540, 1120, 46, E.HOT)
    elif i == 6:  # tail rotor pushes sideways, body stays straight (top view)
        cx, cy = 450, 720
        for kk in range(2):
            a = u * 8 + kk * math.pi
            E.line(d, [(cx - 300 * math.cos(a), cy - 300 * math.sin(a)), (cx + 300 * math.cos(a), cy + 300 * math.sin(a))],
                   (70, 74, 88), 12)
        E.line(d, [(cx, cy), (cx + 380, cy)], BODY, 30)
        E.circle(d, cx, cy, 90, fill=BODY)
        E.circle(d, cx + 380, cy, 40, outline=DARK, w=10)
        ph = (u * 2) % 1.0
        E.arrow(d, cx + 380, cy - 60, cx + 380, cy - 220 - 30 * ph, E.AMB, 12, 36)
        E.label(d, "ROTOR DE COLA", 760, 940, 42, E.AMB)
        E.label(d, "RECTO", 540, 1110, 50, E.WHITE)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.4, 0.6), ("click", s[3] + 0.5),
            ("zip", s[4] + 0.4, 0.8), ("whoosh", s[5] + 0.4, 0.6), ("pop", s[6] + 0.6)]
