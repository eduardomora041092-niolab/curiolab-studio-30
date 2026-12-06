"""Video 113 — ¿Cómo imprime una impresora 3D?  (Temporada 2 · experimento pregunta_situada · brazo B: pregunta situada)
Science: the common home 3D printer uses material extrusion (FDM / fused filament fabrication). A spool feeds a plastic
filament; drive gears/rollers push it into the hot end, where a heater melts it. The molten plastic is pushed out of a
very fine nozzle as a thin bead. The print head moves and traces the shape of one thin layer on the build plate; the
plastic cools and solidifies quickly. Then the head rises (or the plate lowers) a small step and the next layer is laid
on top, layer by layer, until the object is complete.
Sources: Wikipedia "Fused filament fabrication"; MIT CBA "What is Material Extrusion 3D Printing?"; Engadget "What does
FDM stand for in 3D printing and how does it work?".
Not claimed: nozzle temperatures, layer heights, print times, materials other than generic plastic, resin printers.
"""
import math

ID = "113"
TITLE = "¿Cómo imprime una impresora 3D?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo sale una figura sólida de un hilo de plástico?",
    "Unos rodillos empujan el hilo de plástico hacia una boquilla.",
    "La boquilla está tan caliente que derrite el plástico.",
    "El plástico sale por un agujero diminuto, como pasta de dientes.",
    "La boquilla se mueve y dibuja la primera capa de la figura.",
    "El plástico se enfría y se endurece enseguida.",
    "Luego sube un poquito y dibuja otra capa encima, y otra más.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"figura", "sólida", "hilo", "plástico", "rodillos", "empujan", "boquilla", "caliente", "derrite",
            "agujero", "diminuto", "pasta", "dientes", "capa", "enfría", "endurece", "sube", "encima"}

FRAME = (150, 160, 178)
FIL = (60, 200, 170)
HOTP = (255, 140, 40)
NOZ = (205, 212, 222)
HEAT = (238, 84, 54)
BED = (90, 100, 120)


def head(E, d, x, y, s=1.0, hot=False):
    """Print head with nozzle tip at (x, y)."""
    E.rrect(d, x - 70 * s, y - 190 * s, x + 70 * s, y - 70 * s, 14 * s, (70, 80, 100))
    E.rrect(d, x - 45 * s, y - 75 * s, x + 45 * s, y - 25 * s, 8 * s, HEAT if hot else NOZ)
    E.poly(d, [(x - 30 * s, y - 25 * s), (x + 30 * s, y - 25 * s), (x + 6 * s, y), (x - 6 * s, y)], fill=NOZ)
    E.line(d, [(x, y - 190 * s), (x, y - 300 * s)], FIL, 10 * s)


def layers_side(E, d, cx, base_y, n, frac, w=360, lh=34):
    """Side view of a stepped figure, n full layers + current one at frac."""
    for k in range(n):
        ww = w - k * 26
        E.rrect(d, cx - ww / 2, base_y - (k + 1) * lh, cx + ww / 2, base_y - k * lh - 2, 8, FIL)
    ww = w - n * 26
    if frac > 0:
        E.rrect(d, cx - ww / 2, base_y - (n + 1) * lh, cx - ww / 2 + ww * frac, base_y - n * lh - 2, 8, HOTP)
    return cx - ww / 2 + ww * frac, base_y - n * lh - 2 - lh


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: the head is already laying a hot bead on a growing figure
        E.rrect(d, 120, 1080, 960, 1120, 10, BED)
        E.line(d, [(140, 380), (940, 380)], FRAME, 14)
        n = 5
        frac = (u * 0.6) % 1.0
        x, y = layers_side(E, d, 540, 1080, n, frac)
        head(E, d, x, y + 34 - 34, 1.0, hot=True)
    elif i == 1:  # rollers push the filament toward the nozzle
        E.circle(d, 200, 520, 150, fill=(50, 60, 80))
        E.circle(d, 200, 520, 120, fill=FIL)
        E.circle(d, 200, 520, 40, fill=(50, 60, 80))
        E.line(d, [(320, 470), (540, 470), (540, 1060)], FIL, 12)
        for k, rx in enumerate((470, 610)):
            a = u * 4 * (1 if k == 0 else -1)
            E.circle(d, rx, 720, 62, fill=FRAME)
            E.line(d, [(rx, 720), (rx + 50 * math.cos(a), 720 + 50 * math.sin(a))], E.AMB, 8)
        for k in range(4):
            t = (u * 0.8 + k / 4) % 1.0
            E.arrow(d, 540, 820 + 160 * t, 540, 860 + 160 * t, E.WHITE, 5, 18)
        E.rrect(d, 490, 1060, 590, 1120, 10, NOZ)
        E.label(d, "HILO", 420, 400, 46, color=FIL)
        E.label(d, "RODILLOS", 820, 720, 46, color=E.AMB)
        E.label(d, "BOQUILLA", 800, 1090, 42, color=NOZ)
    elif i == 2:  # the nozzle is so hot it melts the plastic
        E.rrect(d, 380, 320, 700, 980, 40, (40, 50, 72))
        E.rrect(d, 400, 600, 680, 860, 30, HEAT)
        E.rrect(d, 520, 300, 560, 700, 10, FIL)
        melt = 0.5 + 0.5 * math.sin(u * 3)
        E.circle(d, 540, 730, 50 + 6 * melt, fill=HOTP)
        E.poly(d, [(480, 860), (600, 860), (552, 1000), (528, 1000)], fill=NOZ)
        for k in range(3):
            E.wave(d, 720 + k * 60, 860, 720 + k * 60, 620, 60, 10, HEAT, 5, phase=u * 6, head=False)
        E.label(d, "SÓLIDO", 820, 420, 44, color=FIL)
        E.label(d, "DERRETIDO", 200, 730, 44, color=HOTP)
        E.pill(d, "MUY CALIENTE", 540, 1100, 40, bg=HEAT, fg=E.WHITE)
    elif i == 3:  # it comes out of a tiny hole like toothpaste
        head(E, d, 540, 820, 1.6, hot=True)
        g = min(1.0, u / max(0.8, L * 0.7))
        E.line(d, [(540, 820), (540, 820 + 240 * g)], HOTP, 12)
        E.circle(d, 540, 820 + 240 * g, 12, fill=HOTP)
        E.label(d, "AGUJERO DIMINUTO", 540, 1130, 44, color=E.AMB)
        E.arrow(d, 820, 700, 580, 812, E.AMB, 6, 22)
    elif i == 4:  # the head moves and draws the first layer (top view)
        E.rrect(d, 140, 380, 940, 1120, 20, BED)
        pts = [(300, 520), (780, 520), (780, 980), (300, 980), (300, 540)]
        seg_len = [math.hypot(pts[k + 1][0] - pts[k][0], pts[k + 1][1] - pts[k][1]) for k in range(4)]
        total = sum(seg_len)
        p = min(1.0, u / max(1.0, L * 0.85)) * total
        drawn = [pts[0]]
        for k in range(4):
            if p >= seg_len[k]:
                drawn.append(pts[k + 1]); p -= seg_len[k]
            else:
                t = p / seg_len[k]
                drawn.append((pts[k][0] + (pts[k + 1][0] - pts[k][0]) * t, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * t))
                break
        if len(drawn) > 1:
            E.line(d, drawn, HOTP, 18)
        hx, hy = drawn[-1]
        E.circle(d, hx, hy, 34, outline=NOZ, w=8)
        E.circle(d, hx, hy, 10, fill=NOZ)
        E.pill(d, "CAPA 1", 540, 750, 44)
    elif i == 5:  # the plastic cools and hardens right away
        E.rrect(d, 140, 900, 940, 950, 10, BED)
        t = min(1.0, u / max(0.8, L * 0.6))
        c = E.mix(HOTP, FIL, t)
        E.rrect(d, 260, 830, 820, 898, 12, c)
        for k in range(4):
            tt = (u * 0.9 + k / 4) % 1.0
            E.wave(d, 300 + k * 150, 820 - 200 * tt, 300 + k * 150, 760 - 200 * tt, 40, 6, (140, 200, 255), 4, phase=u * 5, head=False)
        E.label(d, "SE ENFRÍA", 540, 500, 54, color=(140, 200, 255))
        E.label(d, "DURO", 540, 1040, 50, color=FIL) if t >= 1.0 else E.label(d, "BLANDO", 540, 1040, 50, color=HOTP)
    elif i == 6:  # it rises a little and draws another layer on top, and another
        E.rrect(d, 120, 1080, 960, 1120, 10, BED)
        prog = min(5.999, 1 + u / max(0.6, L / 5.5))
        n = int(prog)
        frac = prog - n
        x, y = layers_side(E, d, 540, 1080, n, frac)
        head(E, d, x, y, 1.0, hot=True)
        E.arrow(d, 860, 900, 860, 620, E.AMB, 8, 26)
        E.label(d, "SUBE", 880, 560, 46, color=E.AMB)
        E.pill(d, "CAPA %d" % (n + 1), 260, 420, 42)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.2, 0.8), ("click", s[1] + 0.5), ("whoosh", s[2] + 0.5, 0.6), ("pop", s[3] + 0.6),
            ("zip", s[4] + 0.4, 0.8), ("whoosh", s[5] + 0.5, 0.6), ("click", s[6] + 0.6)]
