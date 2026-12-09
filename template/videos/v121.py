"""Video 121 — ¿Cómo corta una rasuradora eléctrica?  (Temporada 2 · regla vigente: pregunta situada)
Science: in a foil shaver the head is covered by a thin, curved metal foil full of small holes. Hairs poke through
the holes. Underneath, a row of blades driven by a small electric motor moves back and forth (vibrates) at high
speed and cuts the hair that pokes through. The foil stays between the skin and the moving blades.
Sources: HowStuffWorks "Types of Electric Razors"; Coolblue "How do you shave with a shaving foil system?";
Wikipedia/Wikiwand "Electric shaver".
Not claimed: oscillations per minute, scissor-like shearing against the foil edge, that cuts are impossible,
rotary shavers, brands.
"""
import math

ID = "121"
TITLE = "¿Cómo corta una rasuradora eléctrica?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Por qué la rasuradora corta la barba sin cortarte la piel?",
    "Su cabezal está cubierto por una lámina de metal muy delgada.",
    "Esa lámina está llena de agujeros diminutos.",
    "Los pelos se meten por los agujeros.",
    "Debajo, un motor mueve unas cuchillas de un lado a otro, muy rápido.",
    "Al pasar, cortan cada pelo que asoma por un agujero.",
    "Y la lámina mantiene las cuchillas lejos de la piel.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"rasuradora", "barba", "piel", "cabezal", "lámina", "metal", "delgada", "agujeros", "diminutos", "pelos",
            "motor", "cuchillas", "rápido", "cortan", "pelo", "asoma", "lejos"}

SKIN = (222, 170, 135)
SKIN_D = (190, 135, 100)
HAIR = (60, 42, 30)
FOIL = (200, 208, 222)
BLADE = (150, 160, 180)
BODY = (50, 62, 90)

# cross-section geometry (zoomed view)
SKIN_Y = 900      # top of the skin
FOIL_Y = 830      # foil line
BLADE_Y = 770     # blade row
HOLES = [180 + 90 * k for k in range(9)]  # hole x positions


def skin(E, d, y=SKIN_Y):
    E.rrect(d, 60, y, 1020, 1180, 20, fill=SKIN)
    E.line(d, [(60, y), (1020, y)], SKIN_D, 6)


def hairs(E, d, cut=None, y=SKIN_Y, h=110, only=None):
    """Hairs growing from the skin; cut[k] = True shortens hair k to below the foil."""
    for k, x in enumerate(HOLES):
        if only is not None and k not in only:
            continue
        top = y - h
        if cut and cut[k]:
            top = FOIL_Y + 18
        E.line(d, [(x, y + 10), (x, top)], HAIR, 9)


def foil(E, d, hl=False, sag=0.0):
    col = E.AMB if hl else FOIL
    # foil with holes as gaps between short segments
    xs = [60] + [x for h in HOLES for x in (h - 20, h + 20)] + [1020]
    for a, b in zip(xs[0::2], xs[1::2]):
        E.line(d, [(a, FOIL_Y), (b, FOIL_Y)], col, 12)
    if hl:
        for x in HOLES:
            E.circle(d, x, FOIL_Y, 22, outline=E.AMB, w=4)


def blades(E, d, off, hl=False):
    col = E.AMB if hl else BLADE
    for k in range(10):
        x = 135 + 90 * k + off
        E.poly(d, [(x - 22, BLADE_Y - 40), (x + 22, BLADE_Y - 40), (x + 30, FOIL_Y - 14), (x - 30, FOIL_Y - 14)],
               fill=col)


def shaver_outside(E, d, u, cx=540):
    """Whole shaver from the side, gliding over a chin, from frame 0."""
    # chin skin with stubble
    E.circle(d, 540, 1350, 560, fill=SKIN)
    x = cx + 140 * math.sin(u * 2.2)
    for k in range(-9, 10):
        hx = 540 + k * 48
        hy = 1350 - math.sqrt(max(0, 560 ** 2 - (hx - 540) ** 2))
        if abs(hx - x) < 90:
            continue  # already shaved under the head
        E.line(d, [(hx, hy), (hx, hy - 26)], HAIR, 7)
    # shaver body
    jit = 3 * math.sin(u * 60)
    E.rrect(d, x - 110, 330 + jit, x + 110, 700 + jit, 50, fill=BODY)
    E.rrect(d, x - 130, 700 + jit, x + 130, 770 + jit, 30, fill=FOIL)
    for k in range(9):
        E.circle(d, x - 104 + 26 * k, 735 + jit, 5, fill=BODY)
    E.circle(d, x, 470 + jit, 24, fill=E.AMB)


def scene(i, u, L, E, im, d):
    off = 26 * math.sin(u * 30)
    if i == 0:  # in action from frame 0: shaver gliding over stubble
        shaver_outside(E, d, u)
    elif i == 1:  # thin metal foil covers the head
        x = 540
        E.rrect(d, x - 170, 380, x + 170, 900, 70, fill=BODY)
        E.rrect(d, x - 200, 880, x + 200, 1000, 40, fill=E.AMB)
        E.pill(d, "LÁMINA DE METAL", 540, 1150, 36)
    elif i == 2:  # the foil is full of tiny holes
        E.rrect(d, 120, 420, 960, 1000, 40, fill=FOIL)
        for r in range(8):
            for c in range(12):
                E.circle(d, 175 + 66 * c + (33 if r % 2 else 0), 470 + 70 * r, 16, fill=(40, 48, 70))
        k = E.ease(min(1.0, u / max(0.6, L * 0.6)))
        E.circle(d, 175 + 66 * 5, 470 + 70 * 3, 16 + 40 * k, outline=E.AMB, w=6)
        E.pill(d, "AGUJEROS DIMINUTOS", 540, 1150, 36)
    elif i == 3:  # hairs go into the holes
        skin(E, d)
        g = E.ease(min(1.0, u / max(0.6, L * 0.7)))
        hairs(E, d, h=40 + 110 * g)
        foil(E, d, hl=True)
        E.pill(d, "EL PELO ENTRA", 540, 1150, 36)
    elif i == 4:  # motor moves blades side to side, fast
        skin(E, d)
        hairs(E, d)
        foil(E, d)
        blades(E, d, off, hl=True)
        E.arrow(d, 420, 560, 260, 560, E.AMB, 8, 30)
        E.arrow(d, 660, 560, 820, 560, E.AMB, 8, 30)
        E.rrect(d, 440, 480, 640, 640, 30, fill=BODY)
        E.label(d, "MOTOR", 540, 560, 40, E.WHITE)
    elif i == 5:  # cut each hair poking through
        skin(E, d)
        n = int(len(HOLES) * min(1.0, u / max(0.6, L * 0.8)))
        cut = [k < n for k in range(len(HOLES))]
        hairs(E, d, cut=cut)
        foil(E, d)
        blades(E, d, off)
        E.pill(d, "CORTE", 540, 1150, 38)
    elif i == 6:  # foil keeps blades away from the skin
        skin(E, d)
        hairs(E, d, cut=[True] * len(HOLES))
        foil(E, d, hl=True)
        blades(E, d, off)
        E.arrow(d, 1000, FOIL_Y - 60, 1000, SKIN_Y - 6, E.AMB, 6, 22)
        E.arrow(d, 1000, SKIN_Y - 6, 1000, FOIL_Y - 60, E.AMB, 6, 22)
        E.pill(d, "LA LÁMINA PROTEGE", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.2, 0.8), ("pop", s[1] + 0.5), ("pop", s[2] + 0.5), ("whoosh", s[3] + 0.4, 0.6),
            ("zip", s[4] + 0.4, 0.8), ("click", s[5] + 0.5), ("pop", s[6] + 0.6)]
