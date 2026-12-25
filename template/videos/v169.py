"""Video 169 — ¿Cómo copia una hoja una fotocopiadora?  (Temporada 2 · regla vigente: pregunta situada · formato Profe Curi E)
Science (xerography): a photoreceptor drum is given an electrostatic charge. A bright lamp lights the original; light
reflected from the white areas reaches the drum and neutralises the charge there, while the dark text reflects no light,
so a charged copy of the text remains on the drum. Oppositely charged toner powder sticks only to those charged areas.
A sheet of paper with a stronger charge passes the drum and pulls the toner onto the paper. Finally the fuser's heated
rollers melt the toner into the paper, which is why copies come out warm.
Sources: HowStuffWorks "How Photocopiers Work"; Explain that Stuff "Photocopiers".
Not claimed: temperatures, voltages, the sign of each charge, colour copiers.
"""
import math

ID = "169"
TITLE = "¿Cómo copia una hoja una fotocopiadora?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
VISUAL_FORMAT = "profe-curi-e"
LINES = [
    "¿Por qué tu copia sale calientita de la fotocopiadora?",
    "Adentro gira un tambor con carga eléctrica estática.",
    "Una lámpara ilumina tu hoja, y lo blanco refleja la luz.",
    "Donde llega esa luz, el tambor pierde su carga.",
    "Las letras oscuras dejan zonas cargadas, y ahí se pega el tóner.",
    "Luego la hoja nueva, con más carga, atrae el tóner del tambor.",
    "Al final, rodillos calientes derriten el tóner: por eso sale calientita.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"copia", "calientita", "fotocopiadora", "tambor", "carga", "eléctrica", "estática", "lámpara", "blanco",
            "luz", "pierde", "letras", "oscuras", "cargadas", "tóner", "hoja", "atrae", "rodillos", "calientes", "derriten"}
# Profe Curi points at: the charged drum (1), the drum area that lost its charge (3), the paper pulling toner (5).
GESTURES = {1: (700, 560), 3: (480, 580), 5: (760, 640)}

CASE, CASE_D, CASE_T = (214, 222, 232), (140, 150, 166), (238, 242, 247)
DRUM, DRUM_D, DRUM_H = (60, 140, 95), (30, 80, 55), (120, 200, 150)
PAPER, PAPER_D = (250, 250, 245), (200, 202, 200)
TONER = (25, 25, 30)
LAMP = (255, 240, 170)
HEATC = (238, 84, 54)


def box(E, d, x, y, w, h, dz, front, top, side):
    dx, dy = dz * 0.75, dz * 0.5
    E.poly(d, [(x, y), (x + w, y), (x + w + dx, y - dy), (x + dx, y - dy)], fill=top)
    E.poly(d, [(x + w, y), (x + w + dx, y - dy), (x + w + dx, y + h - dy), (x + w, y + h)], fill=side)
    E.poly(d, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=front)


def sheet(E, d, x, y, w, dz, col=PAPER, edge=PAPER_D):
    dx, dy = dz * 0.75, dz * 0.5
    E.poly(d, [(x, y), (x + w, y), (x + w + dx, y - dy), (x + dx, y - dy)], fill=col, outline=edge, w=2)


def drum(E, d, x0, x1, cy, r, angle, base=DRUM, dark=DRUM_D, hi=DRUM_H):
    """Horizontal cylinder with shading bands, a visible end cap and rotating seam lines."""
    n = 14
    for k in range(n):
        a0 = -math.pi / 2 + math.pi * k / n
        a1 = -math.pi / 2 + math.pi * (k + 1) / n
        lit = 0.5 + 0.5 * math.cos((a0 + a1) / 2 + 0.5)
        col = E.mix(dark, hi, lit)
        E.poly(d, [(x0, cy + r * math.sin(a0)), (x1, cy + r * math.sin(a0)), (x1, cy + r * math.sin(a1) + 1), (x0, cy + r * math.sin(a1) + 1)], fill=col)
    for k in range(6):  # seam lines that travel round the drum
        a = angle + k * math.pi / 3
        if math.cos(a) > 0:
            y = cy + r * math.sin(a)
            E.line(d, [(x0, y), (x1, y)], E.mix(dark, (10, 30, 20), 0.4), 3)
    E.circle(d, x1, cy, r, fill=E.mix(dark, hi, 0.25))  # end cap (seen slightly from the side)
    E.poly(d, [(x1 - r * 0.35, cy - r), (x1, cy - r), (x1, cy + r), (x1 - r * 0.35, cy + r)], fill=E.mix(dark, hi, 0.25))
    E.circle(d, x1, cy, r * 0.25, fill=(90, 100, 110))
    E.line(d, [(x0, cy - r), (x1, cy - r)], hi, 3)


def plus(E, d, x, y, s=30, col=None):
    E.label(d, "+", x, y, s, col or E.AMB)


def grid():
    """8x3 patch of drum surface; the letter T (dark on the original) keeps its charge."""
    out = []
    for row in range(3):
        for c in range(8):
            letter = (row == 0 and 3 <= c <= 7) or (row > 0 and c == 5)
            out.append((440 + 40 * c, 440 + 70 * row, letter, c))
    return out


def heat(E, d, x, y, u, n=3, col=HEATC):
    for k in range(n):
        ph = u * 3 + k * 1.3
        pts = [(x + k * 40 + 10 * math.sin(ph + j * 0.9), y - j * 14) for j in range(8)]
        E.line(d, pts, col, 5)


def copier(E, d, u):
    box(E, d, 300, 560, 520, 330, 160, CASE, CASE_T, CASE_D)
    E.poly(d, [(330, 548), (790, 548), (890, 482), (430, 482)], fill=(40, 55, 75))  # glass
    k = (u * 0.6) % 1.0  # scanning light bar under the glass
    xb = 350 + 400 * k
    E.poly(d, [(xb, 546), (xb + 30, 546), (xb + 120, 486), (xb + 90, 486)], fill=LAMP)
    box(E, d, 330, 620, 200, 40, 20, (90, 100, 115), (120, 130, 145), (70, 78, 90))  # control panel
    E.circle(d, 360, 640, 10, fill=(80, 220, 140))
    for j in range(3):
        box(E, d, 340, 700 + 60 * j, 460, 45, 10, (190, 198, 210), (225, 230, 238), (150, 158, 170))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    k = E.ease(t)
    if i == 0:  # in action from frame 0: the copier scans and a warm copy slides out
        copier(E, d, u)
        out = min(1.0, (u % 2.4) / 1.6)
        x = 820 + 120 * out
        box(E, d, 830, 790, 140, 18, 6, (150, 158, 170), (190, 198, 210), (120, 128, 140))  # exit tray
        sheet(E, d, x - 60, 788 - 6 * out, 190, 110)
        for r in range(4):
            E.line(d, [(x - 30 + r * 14, 760 - r * 9 - 6 * out), (x + 70 + r * 14, 760 - r * 9 - 6 * out)], TONER, 3)
        heat(E, d, x + 10, 700, u)
    elif i == 1:  # a drum with a static electric charge spins inside
        box(E, d, 420, 380, 480, 420, 120, (32, 44, 66), (46, 60, 86), (24, 34, 52))  # cut-open case
        ang = u * 2.2
        drum(E, d, 480, 820, 560, 130, ang)
        for j in range(7):
            a = ang * 0.6 + j * math.pi / 4.5
            if math.cos(a) > 0.15:
                plus(E, d, 520 + 42 * j, 560 + 115 * math.sin(a), 34)
        E.line(d, [(470, 395), (830, 395)], E.AMB, 4)  # corona wire charging the drum
        E.label(d, "TAMBOR", 650, 760, 40, E.WHITE)
        E.label(d, "CARGA", 650, 330, 40, E.AMB)
    elif i == 2:  # a lamp lights your sheet; white areas reflect the light
        E.poly(d, [(330, 520), (830, 520), (900, 470), (400, 470)], fill=(40, 55, 75))  # glass, perspective
        sheet(E, d, 400, 512, 380, 52)
        for j, wd in enumerate(("A", "B", "C")):
            E.label(d, wd, 500 + 110 * j, 490, 44, TONER)
        xl = 420 + 340 * k
        box(E, d, xl, 610, 120, 40, 40, (230, 200, 80), LAMP, (180, 150, 50))
        for x, dark in ((445, False), (500, True), (555, False), (610, True), (665, False), (720, True), (775, False)):
            E.line(d, [(xl + 60, 610), (x, 525)], E.mix(LAMP, (60, 60, 60), 0.5 if dark else 0.0), 3)
            if not dark:
                E.arrow(d, x, 525, x + 110, 860, LAMP, 4, 20)
        drum(E, d, 520, 880, 930, 70, u * 2)
        E.label(d, "LÁMPARA", 880, 690, 36, LAMP)
        E.label(d, "BLANCO REFLEJA", 640, 400, 38, E.WHITE)
    elif i == 3:  # where that light lands, the drum loses its charge
        drum(E, d, 400, 900, 520, 150, 0.3)
        for x, y, letter, c in grid():
            if not letter and k > c / 9:
                E.circle(d, x, y, 8, fill=(150, 215, 170))
            else:
                plus(E, d, x, y, 32)
        for j in range(4):
            E.arrow(d, 440 + 45 * j, 300, 430 + 45 * j, 390, LAMP, 4, 18)
        E.label(d, "SIN CARGA", 520, 740, 40, LAMP)
        E.label(d, "LETRA", 640, 360, 36, E.AMB)
    elif i == 4:  # dark letters leave charged areas; toner sticks there
        drum(E, d, 400, 900, 520, 150, 0.3)
        cells = [(x, y) for x, y, letter, c in grid() if letter]
        for x, y, letter, c in grid():
            if letter:
                plus(E, d, x, y, 32)
            else:
                E.circle(d, x, y, 8, fill=(150, 215, 170))
        for j, (x, y) in enumerate(cells):
            f = E.ease(t * 1.6 - j * 0.08)
            sy = 300 + (y - 300) * f
            E.circle(d, x + 6 * (1 - f) * math.sin(j), sy, 13, fill=TONER, outline=(90, 90, 100), w=2)
        for j in range(8):  # loose toner cloud above
            E.circle(d, 560 + 30 * j, 300 + 18 * math.sin(u * 3 + j), 9, fill=TONER)
        E.label(d, "TÓNER", 640, 760, 42, E.WHITE)
    elif i == 5:  # the new sheet, with more charge, pulls the toner from the drum
        drum(E, d, 470, 860, 470, 120, -u * 1.5)
        xs = 420 + 140 * k
        sheet(E, d, xs, 680, 420, 120)
        for j in range(8):
            plus(E, d, xs + 40 + 45 * j, 650 - 30 * (j % 2), 32, E.AMB)
        for j in range(6):
            f = (u * 0.9 + j / 6) % 1.0
            E.circle(d, 560 + 50 * j, 590 + 50 * f, 11, fill=TONER)
        E.label(d, "MÁS CARGA", 690, 860, 40, E.AMB)
    elif i == 6:  # hot rollers melt the toner: that's why it comes out warm
        drum(E, d, 440, 860, 470, 80, u * 3, base=HEATC, dark=(150, 40, 25), hi=(255, 150, 110))
        drum(E, d, 440, 860, 650, 80, -u * 3, base=(200, 200, 205), dark=(110, 110, 120), hi=(240, 240, 245))
        xs = 300 + 400 * ((u * 0.35) % 1.0)
        sheet(E, d, xs, 572, 300, 40)
        heat(E, d, 560, 370, u, 4)
        E.label(d, "CALIENTE", 650, 820, 46, HEATC)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.6), ("whoosh", s[2] + 0.5, 0.6), ("pop", s[3] + 0.6),
            ("pop", s[4] + 0.8), ("whoosh", s[5] + 0.5, 0.6), ("click", s[6] + 0.8)]
