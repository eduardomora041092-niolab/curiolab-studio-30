"""Video 153 — ¿Por qué jadean los perros?  (Temporada 2 · regla vigente: pregunta situada)
Science: dogs sweat very little; their true sweat glands are in the paw pads, and sweating contributes very little to
cooling. When dogs pant, they breathe fast and moisture evaporates from the tongue, the nasal passages and the lining
of the lungs. Evaporation takes heat away, which lowers body temperature (evaporative cooling). Dogs also rely on
vasodilation: blood vessels, especially in the ears and face, widen to release heat.
Sources: American Kennel Club "Do Dogs Sweat?"; Live Science "Do Dogs Sweat?".
Not claimed: breaths per minute, body temperatures, heatstroke, that paw sweat cools them (it is mostly for grip).
"""
import math

ID = "153"
TITLE = "¿Por qué jadean los perros?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué tu perro jadea con la lengua afuera cuando hace calor?",
    "Los perros sudan muy poco, sobre todo por las almohadillas.",
    "Eso no basta para enfriarlos.",
    "Al jadear, respiran rápido y el aire pasa por la lengua húmeda.",
    "El agua de la lengua, la nariz y los pulmones se evapora.",
    "Al evaporarse, el agua se lleva calor del cuerpo.",
    "También se ensanchan los vasos sanguíneos de orejas y cara.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"perro", "jadea", "lengua", "calor", "sudan", "almohadillas", "basta", "enfriarlos", "jadear",
            "respiran", "rápido", "aire", "húmeda", "agua", "nariz", "pulmones", "evapora", "evaporarse",
            "cuerpo", "ensanchan", "vasos", "sanguíneos", "orejas", "cara"}

FUR = (205, 150, 90)
FUR_D = (150, 100, 55)
TONGUE = (240, 110, 130)
SUN = (255, 200, 60)


def dog_head(E, d, x, y, u, s=1.0, pant=True):
    """Front-ish dog head with open mouth and tongue that moves with panting."""
    E.rrect(d, x - 235 * s, y - 150 * s, x - 125 * s, y + 90 * s, 50 * s, FUR_D)
    E.rrect(d, x + 125 * s, y - 150 * s, x + 235 * s, y + 90 * s, 50 * s, FUR_D)
    E.circle(d, x, y, 190 * s, fill=FUR)
    E.circle(d, x - 70 * s, y - 50 * s, 18 * s, fill=(30, 30, 30))
    E.circle(d, x + 70 * s, y - 50 * s, 18 * s, fill=(30, 30, 30))
    E.circle(d, x, y + 60 * s, 90 * s, fill=(235, 200, 150))
    E.circle(d, x, y + 20 * s, 26 * s, fill=(30, 30, 30))
    E.rrect(d, x - 60 * s, y + 80 * s, x + 60 * s, y + 130 * s, 20 * s, (90, 30, 40))
    tl = 90 + (40 * abs(math.sin(u * 9)) if pant else 0)
    E.rrect(d, x - 38 * s, y + 100 * s, x + 38 * s, y + (100 + tl) * s, 34 * s, TONGUE)


def paw(E, d, x, y, s=1.0, col=FUR):
    E.circle(d, x, y, 90 * s, fill=col)
    E.circle(d, x, y + 20 * s, 45 * s, fill=(60, 50, 50))
    for j in range(4):
        E.circle(d, x - 66 * s + 44 * s * j, y - 50 * s, 20 * s, fill=(60, 50, 50))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: dog panting under the sun, tongue moving
        E.circle(d, 880, 380, 80, fill=SUN)
        for j in range(8):
            a = 2 * math.pi * j / 8 + u
            E.line(d, [(880 + 100 * math.cos(a), 380 + 100 * math.sin(a)), (880 + 140 * math.cos(a), 380 + 140 * math.sin(a))],
                   SUN, 8)
        dog_head(E, d, 480, 700, u)
        E.pill(d, "CALOR", 200, 400, 42, bg=E.HOT)
    elif i == 1:  # sweat mostly via paw pads
        k = E.back_out(t)
        paw(E, d, 540, 720, 1.6 * min(1.0, k))
        for j in range(4):
            yy = 820 + ((u * 60 + j * 30) % 120)
            E.circle(d, 460 + 55 * j, yy, 9, fill=E.COLD)
        E.label(d, "ALMOHADILLAS", 540, 1090, 50, E.AMB)
    elif i == 2:  # not enough to cool down
        k = E.ease(t)
        E.rrect(d, 470, 380, 610, 1000, 70, (60, 70, 90))
        E.rrect(d, 490, 1000 - 560 * (0.4 + 0.5 * k), 590, 980, 50, E.HOT)
        E.circle(d, 540, 1040, 90, fill=E.HOT)
        E.label(d, "NO BASTA", 830, 600, 48, E.HOT)
    elif i == 3:  # fast breathing: air over the wet tongue
        dog_head(E, d, 420, 640, u, 0.9)
        ph = (u * 3) % 1.0
        for j in range(3):
            yy = 780 + 50 * j
            E.arrow(d, 640 + 80 * ph, yy, 860 + 80 * ph, yy, E.COLD, 8, 24)
        E.pill(d, "RÁPIDO", 820, 560, 40)
        E.label(d, "LENGUA HÚMEDA", 540, 1100, 46, TONGUE)
    elif i == 4:  # water evaporates from tongue, nose and lungs
        E.rrect(d, 380, 640, 700, 760, 50, TONGUE)
        E.circle(d, 540, 420, 60, fill=(30, 30, 30))
        E.circle(d, 330, 960, 90, fill=(230, 140, 150))
        E.circle(d, 750, 960, 90, fill=(230, 140, 150))
        for j in range(9):
            ph = (u * 0.8 + j / 9) % 1.0
            xx = 200 + 85 * j
            E.circle(d, xx, 1100 - 800 * ph, 12, fill=E.mix(E.COLD, (40, 60, 90), ph))
        E.pill(d, "LENGUA", 540, 820, 34, bg=TONGUE)
        E.pill(d, "NARIZ", 540, 520, 34)
        E.pill(d, "PULMONES", 540, 1080, 34, bg=(230, 140, 150))
    elif i == 5:  # evaporation carries heat away
        k = E.ease(t)
        E.circle(d, 540, 820, 220, fill=E.mix(E.HOT, E.COLD, k))
        for j in range(6):
            ph = (u * 0.9 + j / 6) % 1.0
            E.arrow(d, 360 + 72 * j, 600 - 200 * ph, 360 + 72 * j, 500 - 200 * ph, E.HOT, 8, 22)
        E.label(d, "SE LLEVA CALOR", 540, 1110, 48, E.AMB)
    elif i == 6:  # blood vessels in ears and face widen
        k = E.ease(t)
        dog_head(E, d, 540, 720, u, 1.0, pant=True)
        for side in (-1, 1):
            ex, ey = 540 + side * 180, 640
            for j in range(3):
                a = -1.2 + 0.6 * j
                E.line(d, [(ex, ey), (ex + side * 55 * math.cos(a), ey + 55 * math.sin(a))], E.HOT, int(4 + 8 * k))
        E.label(d, "VASOS MÁS ANCHOS", 540, 1110, 46, E.HOT)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.5), ("whoosh", s[3] + 0.4, 0.6),
            ("pop", s[4] + 0.6), ("zip", s[5] + 0.4, 0.8), ("pop", s[6] + 0.6)]
