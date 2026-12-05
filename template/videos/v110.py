"""Video 110 — ¿Cómo se activa solo un rociador contra incendios?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: in the common wet-pipe system the pipes are always full of water under pressure. Each sprinkler head is closed
by a plug held in place by a small glass bulb filled with liquid. Heat from a fire warms the liquid, which expands; at a
set temperature the bulb shatters, the plug falls out and water sprays onto a deflector that spreads it. Each head
responds to its own temperature, so only the heads that get hot open, not all of them.
Sources: HowStuffWorks "How Fire Sprinkler Systems Work"; FPA "How do fire sprinklers work?"; Wikipedia "Fire sprinkler".
Not claimed: specific temperatures or bulb colour code, smoke as trigger, dry-pipe/deluge systems, flow rates.
"""
import math

ID = "110"
TITLE = "¿Cómo se activa solo un rociador contra incendios?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona un rociador contra incendios?",
    "Sus tubos están siempre llenos de agua a presión.",
    "Cada boquilla está tapada por una ampolla de vidrio con líquido.",
    "El calor del fuego hace que ese líquido se expanda.",
    "A cierta temperatura, la ampolla estalla y libera el tapón.",
    "El agua sale y choca con un disco que la reparte.",
    "Solo se abren las boquillas calientes, no todas a la vez.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"rociador", "incendios", "tubos", "agua", "presión", "boquilla", "tapada", "ampolla", "vidrio", "líquido",
            "calor", "fuego", "expanda", "temperatura", "estalla", "tapón", "disco", "reparte", "boquillas", "calientes"}

PIPE = (150, 160, 178)
BRASS = (210, 170, 70)
WATER = (90, 170, 255)
BULB = (235, 70, 60)
FIRE = (255, 120, 30)
FIRE2 = (255, 200, 60)


def flame(E, d, x, y, s, u):
    f = 1 + 0.12 * math.sin(u * 11 + x)
    E.poly(d, [(x - 50 * s, y), (x, y - 140 * s * f), (x + 50 * s, y)], fill=FIRE)
    E.poly(d, [(x - 25 * s, y), (x, y - 80 * s * f), (x + 25 * s, y)], fill=FIRE2)


def head(E, d, x, y, s=1.0, bulb="ok", fill=0.5):
    """Sprinkler head hanging below a pipe at (x,y). bulb: ok | broken | none."""
    E.rrect(d, x - 30 * s, y, x + 30 * s, y + 50 * s, 8 * s, BRASS)
    E.line(d, [(x - 28 * s, y + 50 * s), (x - 40 * s, y + 170 * s), (x, y + 190 * s)], BRASS, 10 * s)
    E.line(d, [(x + 28 * s, y + 50 * s), (x + 40 * s, y + 170 * s), (x, y + 190 * s)], BRASS, 10 * s)
    E.rrect(d, x - 70 * s, y + 188 * s, x + 70 * s, y + 202 * s, 6 * s, BRASS)  # deflector disc
    if bulb == "ok":
        E.rrect(d, x - 12 * s, y + 60 * s, x + 12 * s, y + 175 * s, 12 * s, (200, 220, 235))
        E.rrect(d, x - 8 * s, y + 175 * s - 105 * s * fill, x + 8 * s, y + 170 * s, 8 * s, BULB)
        E.rrect(d, x - 18 * s, y + 50 * s, x + 18 * s, y + 62 * s, 4 * s, PIPE)  # plug (cap)
    elif bulb == "broken":
        for j in range(5):
            a = j * 1.3
            E.poly(d, [(x + 30 * s * math.cos(a), y + 120 * s + 30 * s * math.sin(a)),
                       (x + 46 * s * math.cos(a + 0.2), y + 120 * s + 46 * s * math.sin(a + 0.2)),
                       (x + 38 * s * math.cos(a - 0.2), y + 120 * s + 38 * s * math.sin(a - 0.2))], fill=(200, 220, 235))


def spray(E, d, x, y, u, s=1.0, n=10):
    for j in range(n):
        a = math.pi * (0.08 + 0.84 * j / (n - 1))
        for k in range(3):
            t = (u * 1.2 + k / 3 + j * 0.07) % 1.0
            r = 30 * s + 280 * s * t
            E.circle(d, x + r * math.cos(a) * 1.3, y + r * math.sin(a), 8 * s, fill=WATER)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: a head is already spraying water over a fire
        E.rrect(d, 0, 300, 1080, 360, 0, PIPE)
        head(E, d, 540, 360, 1.2, bulb="none")
        spray(E, d, 540, 600, u, 1.4, 12)
        flame(E, d, 540, 1180, 2.0 * max(0.5, 1 - u * 0.15), u)
    elif i == 1:  # pipes always full of pressurised water
        E.rrect(d, 60, 540, 1020, 680, 30, PIPE)
        E.rrect(d, 80, 560, 1000, 660, 24, WATER)
        for j in range(6):
            t = (u * 0.5 + j / 6) % 1.0
            E.arrow(d, 100 + 860 * t, 610, 150 + 860 * t, 610, E.WHITE, 6, 20)
        for x in (300, 780):
            head(E, d, x, 680, 1.0)
        E.label(d, "AGUA A PRESIÓN", 540, 460, 50, color=WATER)
    elif i == 2:  # each nozzle closed by a liquid-filled glass bulb
        E.rrect(d, 300, 300, 780, 380, 20, PIPE)
        head(E, d, 540, 380, 3.2, fill=0.55)
        E.label(d, "AMPOLLA", 860, 760, 46, color=BULB)
        E.label(d, "TAPÓN", 860, 480, 44, color=E.WHITE)
        E.arrow(d, 760, 480, 620, 560, E.WHITE, 6, 22)
    elif i == 3:  # fire heat makes the liquid expand
        fill = 0.55 + 0.4 * min(1.0, u / max(0.8, L * 0.8))
        E.rrect(d, 300, 300, 780, 380, 20, PIPE)
        head(E, d, 540, 380, 3.2, fill=fill)
        for j in range(3):
            t = (u * 0.8 + j * 0.33) % 1.0
            E.arrow(d, 300 + j * 240, 1170 - 120 * t, 300 + j * 240, 1110 - 120 * t, FIRE, 8, 22)
        E.label(d, "CALOR", 180, 1000, 46, color=FIRE)
        flame(E, d, 160, 1185, 0.6, u)
        flame(E, d, 920, 1185, 0.6, u)
        E.label(d, "SE EXPANDE", 860, 760, 44, color=BULB)
    elif i == 4:  # the bulb bursts and releases the plug
        t = u / max(0.6, L * 0.4)
        E.rrect(d, 300, 300, 780, 380, 20, PIPE)
        if t < 1.0:
            head(E, d, 540, 380, 3.2, fill=0.98)
            E.label(d, "CALOR", 540, 1100, 46, color=FIRE)
        else:
            head(E, d, 540, 380, 3.2, bulb="broken")
            dy = min(500, (t - 1.0) * 500)
            E.rrect(d, 482, 540 + dy, 598, 578 + dy, 10, PIPE)
            E.label(d, "¡ESTALLA!", 860, 560, 50, color=E.AMB)
            E.label(d, "TAPÓN", 820, 640 + dy, 40, color=E.WHITE)
    elif i == 5:  # water hits a disc that spreads it
        E.rrect(d, 300, 300, 780, 380, 20, PIPE)
        head(E, d, 540, 380, 2.2, bulb="none")
        for j in range(4):
            t = (u * 1.5 + j * 0.25) % 1.0
            E.circle(d, 540, 500 + 300 * t * 0.25, 12, fill=WATER)
        spray(E, d, 540, 830, u, 1.2, 12)
        E.label(d, "DISCO", 860, 860, 46, color=BRASS)
    elif i == 6:  # only the hot nozzles open
        E.rrect(d, 0, 330, 1080, 390, 0, PIPE)
        for k, x in enumerate((180, 540, 900)):
            if k == 1:
                head(E, d, x, 390, 0.9, bulb="none")
                spray(E, d, x, 580, u, 1.0, 10)
                flame(E, d, x, 1185, 1.0, u)
            else:
                head(E, d, x, 390, 0.9, fill=0.5)
                E.label(d, "CERRADA", x, 720, 34, color=E.WHITE)
        E.pill(d, "SOLO LA CALIENTE", 540, 660, 38)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.2, 0.8), ("zip", s[1] + 0.5, 0.6), ("click", s[2] + 0.6), ("whoosh", s[3] + 0.5, 0.6),
            ("pop", s[4] + 0.9), ("whoosh", s[5] + 0.4, 0.6), ("click", s[6] + 0.6)]
