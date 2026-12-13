"""Video 134 — ¿Cómo lee la música un tocadiscos?  (Temporada 2 · regla vigente: pregunta situada)
Science: the record spins on the platter. Sound is stored as one spiral groove whose walls wiggle following the shape of
the sound wave. The stylus (needle) rides in the groove and vibrates as it follows those wiggles. In the cartridge
(moving-magnet type, the most common) the vibration moves a tiny magnet next to coils, which induces a small electric
current that copies the vibration. An amplifier makes that weak signal stronger and the speaker turns it back into
vibrations of the air: sound.
Sources: Live Science "How Do Record Players Work?"; HowStuffWorks "How Record Players Work"; What Hi-Fi.
Not claimed: rpm values, stereo 45-degree walls, voltages; moving-coil cartridges are not detailed.
"""
import math

ID = "134"
TITLE = "¿Cómo lee la música un tocadiscos?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Cómo sale música de un disco solo con una aguja?",
    "El disco gira y tiene un surco en espiral lleno de ondulaciones.",
    "Esas ondulaciones son la forma del sonido, grabada en el vinilo.",
    "La aguja recorre el surco y vibra con cada curva.",
    "En la cápsula, esa vibración mueve un imán junto a unas bobinas.",
    "Así se crea una pequeña señal eléctrica que copia el sonido.",
    "Un amplificador la hace más fuerte y la bocina la vuelve música.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"música", "disco", "aguja", "gira", "surco", "espiral", "ondulaciones", "sonido", "vinilo", "vibra", "curva",
            "cápsula", "vibración", "imán", "bobinas", "señal", "eléctrica", "amplificador", "fuerte", "bocina"}

VINYL = (25, 25, 30)
GROOVE = (70, 72, 82)
LABEL_C = (230, 90, 70)
ARM = (200, 205, 215)
COPPER = (205, 120, 60)


def record(E, d, cx, cy, r, ang):
    E.circle(d, cx, cy, r + 20, fill=E.SIL_D)  # platter
    E.circle(d, cx, cy, r, fill=VINYL)
    for j in range(6):
        E.circle(d, cx, cy, r - 30 - j * (r - 120) / 7, outline=GROOVE, w=3)
    E.circle(d, cx, cy, r * 0.3, fill=LABEL_C)
    E.circle(d, cx, cy, 12, fill=E.WHITE)
    # a mark on the label makes the rotation visible
    E.circle(d, cx + r * 0.2 * math.cos(ang), cy + r * 0.2 * math.sin(ang), 16, fill=E.WHITE)
    for j in range(3):
        a = ang + j * 2.1
        E.line(d, [(cx + (r - 60) * math.cos(a), cy + (r - 60) * math.sin(a)),
                   (cx + (r - 20) * math.cos(a + 0.25), cy + (r - 20) * math.sin(a + 0.25))], (120, 125, 140), 5)


def tonearm(E, d, px, py, tx, ty):
    E.circle(d, px, py, 40, fill=E.SIL)
    E.line(d, [(px, py), (tx, ty)], ARM, 16)
    E.rrect(d, tx - 30, ty - 20, tx + 30, ty + 40, 8, fill=E.AMB)


def groove(E, d, x0, x1, y, amp, ph, w=40):
    """Close-up of a groove: two wavy walls."""
    top = [(x, y - w + amp * math.sin(0.045 * x - ph)) for x in range(int(x0), int(x1) + 1, 8)]
    bot = [(x, y + w + amp * math.sin(0.045 * x - ph)) for x in range(int(x0), int(x1) + 1, 8)]
    E.poly(d, top + bot[::-1], fill=(10, 10, 14))
    E.line(d, top, (150, 155, 170), 6)
    E.line(d, bot, (150, 155, 170), 6)


def speaker(E, d, x, y, k, s=1.0):
    E.rrect(d, x - 110 * s, y - 170 * s, x + 110 * s, y + 170 * s, 24 * s, fill=(45, 50, 65))
    E.circle(d, x, y + 40 * s, (80 + 8 * k) * s, fill=(80, 85, 100))
    E.circle(d, x, y + 40 * s, 30 * s, fill=(30, 32, 40))
    E.circle(d, x, y - 110 * s, 30 * s, fill=(80, 85, 100))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: the record spins, the arm plays, music notes fly out
        record(E, d, 480, 720, 330, u * 3.5 + 0.5)
        tonearm(E, d, 900, 380, 640 + 6 * math.sin(u * 30), 860)
        for j in range(4):
            ph = (u * 0.8 + j * 0.25) % 1.0
            nx, ny = 700 + 260 * ph, 840 - 480 * ph
            E.circle(d, nx, ny, 18, fill=E.AMB)
            E.line(d, [(nx + 16, ny), (nx + 16, ny - 60)], E.AMB, 6)
    elif i == 1:  # the record spins and has a spiral groove full of wiggles
        record(E, d, 540, 720, 330, u * 3.5)
        k = E.ease(t)
        pts = []
        for j in range(200):
            a = j * 0.18
            r = 300 - j * 0.85 + 6 * math.sin(j * 1.7)
            pts.append((540 + r * math.cos(a + u * 3.5), 720 + r * math.sin(a + u * 3.5)))
        E.line(d, pts[:max(2, int(200 * k))], E.AMB, 4)
        E.label(d, "SURCO EN ESPIRAL", 540, 330, 46, E.AMB)
        E.pill(d, "LLENO DE ONDULACIONES", 540, 1120, 36)
    elif i == 2:  # those wiggles are the shape of the sound, recorded in the vinyl
        k = E.ease(t)
        E.wave(d, 120, 470, 960, 470, 140, 60 * k + 10, E.COLD, 8, u * 4, head=False)
        E.label(d, "SONIDO", 540, 360, 46, E.COLD)
        E.arrow(d, 540, 560, 540, 700, E.WHITE, 6, 24)
        E.rrect(d, 80, 740, 1000, 1060, 30, fill=VINYL)
        groove(E, d, 120, 960, 900, 40 * k, u * 4)
        E.pill(d, "GRABADA EN EL VINILO", 540, 1120, 36)
    elif i == 3:  # the needle runs along the groove and vibrates with every curve
        E.rrect(d, 60, 560, 1020, 1060, 30, fill=VINYL)
        ph = u * 6
        groove(E, d, 80, 1000, 810, 40, ph)
        nx = 540
        ny = 810 + 40 * math.sin(0.045 * nx - ph)
        E.line(d, [(nx, ny), (nx - 10, 420)], ARM, 14)
        E.poly(d, [(nx - 14, ny - 30), (nx + 14, ny - 30), (nx, ny + 6)], fill=E.AMB)
        E.circle(d, nx, ny, 10, fill=E.WHITE)
        for sgn in (-1, 1):
            E.arrow(d, nx + 60 * sgn, 500, nx + 120 * sgn, 500, E.AMB, 6, 22)
        E.label(d, "AGUJA", 760, 420, 46, E.AMB)
        E.pill(d, "VIBRA CON CADA CURVA", 540, 1120, 36)
    elif i == 4:  # in the cartridge that vibration moves a magnet next to coils
        E.rrect(d, 200, 360, 880, 1000, 40, fill=(50, 55, 72))
        dx = 40 * math.sin(u * 14)
        for sgn in (-1, 1):  # coils
            cx = 540 + 220 * sgn
            E.rrect(d, cx - 60, 520, cx + 60, 760, 20, fill=E.SIL_D)
            for j in range(7):
                E.line(d, [(cx - 60, 540 + 32 * j), (cx + 60, 556 + 32 * j)], COPPER, 8)
        E.rrect(d, 490 + dx, 560, 540 + dx, 720, 6, fill=E.HOT)    # N
        E.rrect(d, 540 + dx, 560, 590 + dx, 720, 6, fill=E.COLD)   # S
        E.line(d, [(540 + dx, 720), (540 + dx * 1.6, 960)], ARM, 10)
        E.circle(d, 540 + dx * 1.6, 960, 10, fill=E.WHITE)
        E.label(d, "IMÁN", 540, 500, 44, E.WHITE)
        E.label(d, "BOBINAS", 540, 420, 44, COPPER)
        E.pill(d, "DENTRO DE LA CÁPSULA", 540, 1100, 36)
    elif i == 5:  # a small electric signal is created that copies the sound
        k = E.ease(t)
        E.rrect(d, 120, 600, 300, 840, 30, fill=(50, 55, 72))
        E.label(d, "CÁPSULA", 210, 560, 36, E.WHITE)
        E.line(d, [(300, 680), (980, 680)], COPPER, 8)
        E.line(d, [(300, 760), (980, 760)], COPPER, 8)
        x1 = 320 + 640 * k
        E.wave(d, 320, 720, x1, 720, 110, 22, E.AMB, 7, u * 8, head=False)
        E.wave(d, 200, 420, 900, 420, 110, 40, E.COLD, 6, u * 8, head=False)
        E.label(d, "COPIA DEL SONIDO", 540, 340, 40, E.COLD)
        E.pill(d, "SEÑAL ELÉCTRICA", 540, 1100, 36)
    elif i == 6:  # an amplifier makes it stronger and the speaker turns it into music
        k = 0.5 + 0.5 * math.sin(u * 12)
        E.wave(d, 80, 720, 300, 720, 80, 12, E.AMB, 6, u * 8, head=False)
        E.rrect(d, 300, 620, 520, 820, 24, fill=(60, 66, 85))
        E.label(d, "AMPLI", 410, 720, 40, E.WHITE)
        E.wave(d, 520, 720, 700, 720, 80, 45, E.AMB, 8, u * 8, head=False)
        speaker(E, d, 820, 700, k)
        for j in range(3):
            r = 60 + ((u * 160 + j * 60) % 180)
            E.line(d, [(940 + r * 0.3, 700 - r), (960 + r * 0.5, 700), (940 + r * 0.3, 700 + r)], E.mix(E.AMB, E.BG1, r / 260), 6)
        E.label(d, "BOCINA", 820, 470, 44, E.AMB)
        E.pill(d, "MÁS FUERTE: MÚSICA", 540, 1100, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.3), ("whoosh", s[1] + 0.4, 0.6), ("zip", s[2] + 0.4, 0.8), ("click", s[3] + 0.5),
            ("pop", s[4] + 0.5), ("zip", s[5] + 0.4, 0.8), ("whoosh", s[6] + 0.4, 0.6)]
