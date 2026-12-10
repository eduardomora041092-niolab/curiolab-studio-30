"""Video 126 — ¿Cómo se forman las estalactitas?  (Temporada 2 · regla vigente: pregunta situada)
Science: rainwater picks up carbon dioxide from the air and the soil and becomes carbonic acid, a weak acid. Seeping
through limestone, it dissolves a little calcite (calcium carbonate). When the water reaches the air of a cave, it
releases carbon dioxide and can no longer hold all the calcite, so each drop leaves a very thin ring of calcite on the
ceiling. Ring after ring, a hollow tube grows downward; stalactites grow very slowly.
Sources: NPS Ozark "How stalactites and stalagmites form"; Live Science "How are stalactites and stalagmites formed?";
Wikipedia "Stalactite".
Not claimed: growth rates in figures, ages, whether the ring forms while the drop hangs or as it falls, stalagmites.
"""
import math

ID = "126"
TITLE = "¿Cómo se forman las estalactitas?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué del techo de las cuevas cuelgan picos de piedra?",
    "Todo empieza con la lluvia, que atrapa dióxido de carbono.",
    "Así se vuelve un ácido muy débil.",
    "Al filtrarse por la roca caliza, disuelve un poco de ella.",
    "En el techo de la cueva, cada gota suelta ese gas.",
    "Entonces deja un anillo diminuto de mineral.",
    "Gota tras gota, muy lentamente, la estalactita crece hacia abajo.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"techo", "cuevas", "picos", "piedra", "lluvia", "dióxido", "carbono", "ácido", "débil", "roca", "caliza",
            "disuelve", "gota", "gas", "anillo", "mineral", "lentamente", "estalactita", "abajo"}

ROCK = (120, 110, 100)
ROCK_D = (90, 82, 75)
STONE = (225, 210, 180)
WATER = (110, 190, 255)
SOIL = (95, 70, 50)
GAS = (200, 215, 235)


def ceiling(E, d, y=470):
    E.rrect(d, 40, 290, 1040, y, 10, fill=ROCK)
    for k in range(9):
        E.circle(d, 90 + 115 * k, y, 30, fill=ROCK)


def stalactite(E, d, x, top, length, w=34, col=STONE):
    E.poly(d, [(x - w, top), (x + w, top), (x, top + length)], fill=col)


def drop(E, d, x, y, r=16, col=WATER):
    E.circle(d, x, y, r, fill=col)
    E.poly(d, [(x - r * 0.8, y - r * 0.5), (x + r * 0.8, y - r * 0.5), (x, y - r * 2.0)], fill=col)


def bubbles(E, d, u, x, y, n=4, spread=60):
    for k in range(n):
        ph = (u * 0.8 + k / n) % 1.0
        bx = x + spread * math.sin(k * 2.1 + u)
        by = y - 160 * ph
        E.circle(d, bx, by, 12 + 4 * (k % 2), outline=GAS, w=3)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: drops falling from stalactites in a cave
        ceiling(E, d)
        for k, (x, ln) in enumerate([(220, 330), (420, 460), (600, 260), (800, 400), (930, 220)]):
            stalactite(E, d, x, 470, ln, 30 + (k % 2) * 10)
            ph = (u * 0.7 + k * 0.23) % 1.0
            drop(E, d, x, 470 + ln + 8 + 500 * ph * ph, 12)
        E.rrect(d, 40, 1110, 1040, 1190, 10, fill=ROCK_D)
    elif i == 1:  # rain picks up carbon dioxide
        E.rrect(d, 40, 820, 1040, 1100, 10, fill=SOIL)
        for k in range(12):
            x = 90 + 80 * k
            y = 320 + ((u * 420 + k * 70) % 480)
            drop(E, d, x, y, 12)
        for k, (x, y) in enumerate([(250, 560), (560, 680), (840, 600)]):
            E.label(d, "CO2", x, y + 10 * math.sin(u * 3 + k), 44, E.WHITE)
        E.pill(d, "DIÓXIDO DE CARBONO", 540, 1150, 34)
    elif i == 2:  # weak acid
        k = E.back_out(t)
        E.circle(d, 540, 700, 160 * k, fill=WATER)
        E.poly(d, [(540 - 130 * k, 700 - 80 * k), (540 + 130 * k, 700 - 80 * k), (540, 700 - 320 * k)], fill=WATER)
        E.label(d, "ÁCIDO DÉBIL", 540, 960, 52, E.AMB)
    elif i == 3:  # seeps through limestone and dissolves some of it
        E.rrect(d, 40, 320, 1040, 1100, 10, fill=ROCK)
        for r in range(5):
            for c in range(6):
                x0, y0 = 60 + 165 * c + (80 if r % 2 else 0), 340 + 150 * r
                if x0 + 150 > 1030:
                    continue
                E.rrect(d, x0, y0, x0 + 150, y0 + 135, 12, fill=ROCK_D)
        for k in range(3):
            x = 300 + 240 * k
            y = 320 + ((u * 300 + k * 160) % 760)
            drop(E, d, x, y, 18)
            for g in range(3):
                E.circle(d, x + 30 + 10 * g, y - 40 - 25 * g, 6, fill=STONE)
        E.pill(d, "ROCA CALIZA", 540, 1150, 36)
    elif i == 4:  # at the cave ceiling each drop releases the gas
        ceiling(E, d, 520)
        stalactite(E, d, 540, 520, 120, 40)
        drop(E, d, 540, 690, 34)
        bubbles(E, d, u, 540, 800, 5, 150)
        E.label(d, "CO2", 820, 700, 46, E.WHITE)
        E.pill(d, "SUELTA EL GAS", 540, 1150, 36)
    elif i == 5:  # leaves a tiny ring of mineral
        ceiling(E, d, 520)
        k = E.ease(t)
        E.rrect(d, 490, 545, 590, 545 + 30 * k + 1, 6, fill=E.AMB)      # thin ring seen from the side
        drop(E, d, 540, 610 + 30 * k, 30)
        E.arrow(d, 700, 760, 610, 590, E.AMB, 6, 24)
        E.circle(d, 780, 880, 70 * k + 1, outline=E.AMB, w=16)           # the same ring seen from below
        E.pill(d, "ANILLO DE MINERAL", 540, 1150, 36)
    elif i == 6:  # drop after drop, very slowly, it grows downward
        ceiling(E, d, 470)
        ln = 60 + 520 * E.ease(t)
        stalactite(E, d, 540, 470, ln, 70)
        n = int(ln / 40)
        for r in range(n):
            y = 470 + 40 * r
            w = 70 * (1 - (40 * r) / ln)
            E.line(d, [(540 - w, y), (540 + w, y)], (200, 185, 155), 3)
        ph = (u * 1.4) % 1.0
        drop(E, d, 540, 470 + ln + 10 + 200 * ph * ph, 14)
        E.arrow(d, 760, 560, 760, 560 + 300 * E.ease(t), E.AMB, 8, 28)
        E.pill(d, "MUY LENTAMENTE", 540, 1150, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.3), ("whoosh", s[1] + 0.4, 0.6), ("pop", s[2] + 0.5), ("whoosh", s[3] + 0.4, 0.6),
            ("pop", s[4] + 0.6), ("click", s[5] + 0.5), ("zip", s[6] + 0.4, 0.8)]
