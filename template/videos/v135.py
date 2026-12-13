"""Video 135 — ¿Por qué se oxida el hierro?  (Temporada 2 · regla vigente: pregunta situada)
Science: rust forms when iron is in contact with oxygen and water at the same time. It is a redox reaction: iron loses
electrons (it is oxidised) and oxygen dissolved in the water gains them; water is needed for it to happen. The product is
hydrated iron oxide, a reddish, porous and brittle layer that flakes off and does not protect: fresh iron underneath is
exposed and keeps rusting. Paint, oil or other coatings protect iron because they keep water and oxygen away.
Sources: Frostburg State "How does iron rust?"; HyperPhysics "Corrosion as an electrochemical process"; Wikipedia "Rust".
Not claimed: rusting times, chemical formulas, how much salt speeds it up, galvanising.
"""
import math

ID = "135"
TITLE = "¿Por qué se oxida el hierro?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué una bicicleta olvidada bajo la lluvia se llena de óxido?",
    "El hierro de la bicicleta reacciona con el oxígeno del aire.",
    "Pero necesita agua: la humedad ayuda a que el hierro pierda electrones.",
    "El oxígeno toma esos electrones y se une al hierro.",
    "Así se forma óxido de hierro, una capa rojiza y quebradiza.",
    "Esa capa se cae y deja expuesto más hierro, que también se oxida.",
    "Por eso la pintura lo protege: aleja el agua y el aire.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"bicicleta", "lluvia", "óxido", "hierro", "reacciona", "oxígeno", "aire", "agua", "humedad", "electrones",
            "toma", "une", "capa", "rojiza", "quebradiza", "cae", "expuesto", "oxida", "pintura", "protege"}

IRON = (150, 160, 172)
IRON_D = (100, 108, 120)
RUST = (178, 84, 40)
RUST_D = (130, 60, 30)
RAIN = (110, 170, 240)
O2 = (235, 90, 90)
ELEC = (255, 220, 90)


def bike(E, d, x, y, s, rust=0.0):
    col = E.mix(IRON, RUST, rust)
    for wx in (x - 170 * s, x + 170 * s):
        E.circle(d, wx, y, 120 * s, outline=col, w=int(14 * s))
        E.circle(d, wx, y, 14 * s, fill=col)
    pts = [(x - 170 * s, y), (x - 40 * s, y - 170 * s), (x + 120 * s, y - 170 * s), (x + 170 * s, y), (x, y),
           (x - 40 * s, y - 170 * s)]
    E.line(d, pts, col, 16 * s)
    E.line(d, [(x, y), (x - 70 * s, y - 230 * s)], col, 14 * s)
    E.rrect(d, x - 120 * s, y - 250 * s, x - 20 * s, y - 225 * s, 10 * s, fill=E.mix(IRON_D, RUST_D, rust))
    E.line(d, [(x + 120 * s, y - 170 * s), (x + 100 * s, y - 250 * s), (x + 160 * s, y - 260 * s)], col, 12 * s)
    if rust > 0.05:
        for j in range(int(10 * rust)):
            a = j * 1.3
            E.circle(d, x - 170 * s + 110 * s * math.cos(a), y + 110 * s * math.sin(a), 12 * s, fill=RUST_D)


def rain(E, d, u, x0=80, x1=1000, y0=300, y1=1180, n=16):
    for j in range(n):
        x = x0 + (x1 - x0) * ((j * 0.618) % 1.0)
        y = y0 + ((u * 700 + j * 97) % (y1 - y0))
        E.line(d, [(x, y), (x - 8, y + 34)], RAIN, 5)


def iron_block(E, d, y_top, rust_h=0.0):
    E.rrect(d, 100, y_top, 980, 1150, 20, fill=IRON)
    for j in range(5):
        E.line(d, [(140 + 180 * j, y_top + 40), (220 + 180 * j, y_top + 40)], E.SIL_H, 4)
    if rust_h > 0:
        E.rrect(d, 100, y_top - rust_h, 980, y_top + 10, 16, fill=RUST)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: rain falls on a bike that turns rusty
        rain(E, d, u)
        k = 0.35 + 0.35 * (0.5 - 0.5 * math.cos(u * 1.6))
        bike(E, d, 540, 860, 1.3, rust=k)
        E.rrect(d, 120, 1010, 960, 1040, 14, fill=(60, 70, 90))
        for j in range(3):
            r = 20 + ((u * 50 + j * 25) % 70)
            E.circle(d, 300 + 240 * j, 1025, r, outline=E.mix(RAIN, E.BG1, r / 90), w=4)
    elif i == 1:  # the iron of the bike reacts with oxygen in the air
        iron_block(E, d, 860)
        E.label(d, "HIERRO", 540, 1010, 52, E.WHITE)
        for j in range(6):
            x = 200 + 130 * j
            y = 420 + 300 * ((u * 0.5 + j * 0.17) % 1.0)
            E.circle(d, x - 22, y, 26, fill=O2)
            E.circle(d, x + 22, y, 26, fill=O2)
        E.label(d, "OXÍGENO DEL AIRE", 540, 340, 46, O2)
        E.pill(d, "REACCIONAN", 540, 780, 36)
    elif i == 2:  # it needs water: moisture helps the iron lose electrons
        k = E.ease(t)
        iron_block(E, d, 860)
        E.rrect(d, 100, 800 - 20 * k, 980, 870, 20, fill=E.mix(E.BG2, RAIN, 0.8))
        E.label(d, "AGUA", 540, 830, 40, E.WHITE)
        for j in range(5):
            x = 220 + 160 * j
            y = 900 - 360 * ((u * 0.9 + j * 0.2) % 1.0)
            E.circle(d, x, y, 18, fill=ELEC)
            E.label(d, "-", x, y - 3, 34, E.WHITE)
        E.label(d, "ELECTRONES", 540, 400, 46, ELEC)
        E.pill(d, "EL HIERRO LOS PIERDE", 540, 1100, 36, bg=E.WHITE)
    elif i == 3:  # oxygen takes those electrons and binds to the iron
        k = E.ease(t)
        iron_block(E, d, 880)
        E.rrect(d, 100, 820, 980, 890, 20, fill=E.mix(E.BG2, RAIN, 0.8))
        for j in range(4):
            ox = 230 + 200 * j
            oy = 460 + 300 * k
            E.circle(d, ox - 20, oy, 26, fill=O2)
            E.circle(d, ox + 20, oy, 26, fill=O2)
            ex = ox + 120 * (1 - k)
            ey = 820 - 280 * k
            E.circle(d, ex, ey, 14, fill=ELEC)
            E.arrow(d, ex, ey - 20, ox, oy + 40, ELEC, 4, 16)
        E.label(d, "OXÍGENO", 540, 360, 46, O2)
        E.pill(d, "TOMA LOS ELECTRONES", 540, 1100, 36)
    elif i == 4:  # iron oxide forms, a reddish brittle layer
        k = E.ease(t)
        iron_block(E, d, 860, rust_h=160 * k)
        for j in range(8):
            x = 150 + 105 * j
            E.line(d, [(x, 860 - 150 * k), (x + 20, 860 - 90 * k), (x - 10, 860 - 30 * k)], RUST_D, 5)
        E.label(d, "ÓXIDO DE HIERRO", 540, 560, 52, RUST)
        E.label(d, "HIERRO", 540, 1010, 52, E.WHITE)
        E.pill(d, "ROJIZO Y QUEBRADIZO", 540, 420, 36)
    elif i == 5:  # the layer falls off and exposes more iron, which also rusts
        iron_block(E, d, 860, rust_h=120)
        for j in range(4):
            ph = (u * 0.7 + j * 0.25) % 1.0
            x = 250 + 180 * j + 40 * ph
            y = 700 - 260 * ph * 0 + 400 * ph * ph
            E.poly(d, [(x, y), (x + 70, y + 10), (x + 50, y + 50), (x - 10, y + 40)], fill=RUST)
        E.rrect(d, 380, 750, 700, 880, 16, fill=IRON)
        k = 0.5 + 0.5 * math.sin(u * 6)
        E.rrect(d, 380, 750, 700, 880, 16, fill=None, outline=E.mix(E.AMB, E.WHITE, k), w=6)
        E.label(d, "HIERRO EXPUESTO", 540, 1010, 44, E.WHITE)
        E.pill(d, "TAMBIÉN SE OXIDA", 540, 420, 36)
    elif i == 6:  # paint protects it: it keeps water and air away
        k = E.ease(t)
        iron_block(E, d, 880)
        E.rrect(d, 100, 820, 980, 890, 20, fill=E.BLUE)
        E.label(d, "PINTURA", 540, 855, 40, E.WHITE)
        for j in range(6):
            x = 170 + 150 * j
            y = 420 + ((u * 300 + j * 60) % 380)
            if j % 2:
                E.line(d, [(x, y), (x - 8, y + 34)], RAIN, 6)
            else:
                E.circle(d, x - 18, y, 20, fill=O2)
                E.circle(d, x + 18, y, 20, fill=O2)
        for j in range(4):
            E.cross(d, 220 + 210 * j, 760, 22, E.HOT, 8)
        E.pill(d, "NO LLEGAN AL HIERRO", 540, 1100, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("zip", s[2] + 0.4, 0.8), ("click", s[3] + 0.5),
            ("pop", s[4] + 0.5), ("whoosh", s[5] + 0.4, 0.6), ("click", s[6] + 0.5)]
