"""Video 138 — ¿Por qué el hielo seco echa humo?  (Temporada 2 · regla vigente: pregunta situada)
Science: dry ice is solid carbon dioxide and it is very cold. It does not melt: it sublimates, turning straight from
solid into gas. That carbon dioxide gas is invisible. The cold gas chills the surrounding air and the water vapour in it
condenses into tiny droplets of water: that is the visible fog. Because the fog is cold (denser) and carbon dioxide is
heavier than air, it sinks and creeps along the floor.
Sources: USGS "Frozen carbon dioxide (dry ice) sublimates directly to a vapor"; ScienceInsights "Why does ice smoke?";
Wonderopolis "Is dry ice really dry?".
Not claimed: exact temperature, safety figures, effect of hot water.
"""
import math

ID = "138"
TITLE = "¿Por qué el hielo seco echa humo?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el hielo seco echa humo en las fiestas?",
    "El hielo seco es dióxido de carbono congelado, y está muy frío.",
    "No se derrite: pasa directo de sólido a gas.",
    "Ese gas es invisible, así que el humo no es el gas.",
    "El gas helado enfría el aire de alrededor, que tiene humedad.",
    "El vapor de agua se condensa en gotitas diminutas: eso es la niebla.",
    "Como está fría y pesada, la niebla baja y se arrastra por el piso.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"hielo", "seco", "humo", "fiestas", "dióxido", "carbono", "congelado", "frío", "derrite", "sólido", "gas",
            "invisible", "helado", "enfría", "aire", "humedad", "vapor", "agua", "condensa", "gotitas", "niebla",
            "fría", "pesada", "baja", "arrastra", "piso"}

ICE = (225, 235, 245)
ICE_D = (170, 190, 210)
FOG = (215, 225, 235)
CO2 = (140, 150, 160)
DROP = (110, 180, 245)


def ice_block(E, d, x, y, s=1.0):
    E.poly(d, [(x - 150 * s, y), (x - 120 * s, y - 130 * s), (x + 110 * s, y - 140 * s), (x + 150 * s, y)], fill=ICE)
    E.line(d, [(x - 120 * s, y - 130 * s), (x - 60 * s, y - 10 * s)], ICE_D, 5)
    E.line(d, [(x + 40 * s, y - 135 * s), (x + 80 * s, y - 20 * s)], ICE_D, 5)


def fog(E, d, u, x0, x1, y, n=14, a=1.0, drift=0.0):
    for j in range(n):
        ph = (u * 0.25 + j * 0.071) % 1.0
        x = x0 + (x1 - x0) * ((j * 0.618 + drift * ph) % 1.0)
        yy = y - 40 * math.sin(ph * 3.1)
        E.circle(d, x, yy, (40 + 40 * ph) * a, fill=E.mix(FOG, E.BG2, 0.35 + 0.5 * ph))


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: fog pouring out of a bowl at a party
        E.poly(d, [(260, 820), (820, 820), (740, 1060), (340, 1060)], fill=(70, 90, 130))
        fog(E, d, u, 200, 880, 830, n=16, a=1.2, drift=0.6)
        for j in range(10):
            ph = (u * 0.35 + j * 0.1) % 1.0
            x = 180 + 720 * ((j * 0.37) % 1.0) + (300 * ph if j % 2 else -300 * ph)
            E.circle(d, x, 1100 + 30 * math.sin(ph * 4), 50 + 30 * ph, fill=E.mix(FOG, E.BG2, 0.3 + 0.6 * ph))
        for j in range(5):
            E.circle(d, 200 + 170 * j, 400 + 40 * math.sin(u * 3 + j), 14, fill=(E.AMB, HOT, DROP, ICE, E.AMB)[j])
    elif i == 1:  # dry ice is frozen carbon dioxide, very cold
        ice_block(E, d, 540, 880, 1.8)
        E.label(d, "CO₂ CONGELADO" if False else "DIÓXIDO DE CARBONO", 540, 420, 44, E.WHITE)
        E.pill(d, "CONGELADO", 540, 520, 40, bg=COLD)
        for j in range(6):
            a = j * 1.05 + u
            E.line(d, [(540 + 300 * math.cos(a), 700 + 120 * math.sin(a)),
                       (540 + 340 * math.cos(a), 700 + 140 * math.sin(a))], COLD, 6)
        E.label(d, "MUY FRÍO", 540, 1020, 50, COLD)
    elif i == 2:  # it does not melt: solid straight to gas
        k = E.ease(t)
        ice_block(E, d, 300, 900, 1.0 - 0.3 * k)
        E.arrow(d, 480, 820, 640, 820, E.AMB, 10, 30)
        for j in range(12):
            ph = (u * 0.6 + j * 0.083) % 1.0
            E.circle(d, 700 + 260 * ((j * 0.43) % 1.0), 900 - 400 * ph, 12, outline=CO2, w=4)
        E.label(d, "SÓLIDO", 300, 1010, 44, E.WHITE)
        E.label(d, "GAS", 830, 1010, 44, E.WHITE)
        E.cross(d, 300, 520, 40, HOT, 10)
        E.label(d, "NO SE DERRITE", 300, 420, 40, HOT)
    elif i == 3:  # the gas is invisible: the smoke is not the gas
        ice_block(E, d, 540, 1000, 1.2)
        for j in range(10):
            ph = (u * 0.5 + j * 0.1) % 1.0
            E.circle(d, 360 + 360 * ((j * 0.61) % 1.0), 860 - 420 * ph, 14,
                     outline=E.mix(CO2, E.BG2, 0.6), w=3)
        E.pill(d, "GAS INVISIBLE", 540, 420, 40)
        E.label(d, "EL HUMO NO ES EL GAS", 540, 1120, 40, E.WHITE)
    elif i == 4:  # icy gas chills the surrounding air, which holds moisture
        k = E.ease(t)
        ice_block(E, d, 540, 1000, 1.2)
        for j in range(14):
            x = 160 + 760 * ((j * 0.618) % 1.0)
            y = 400 + 480 * ((j * 0.37) % 1.0)
            E.circle(d, x + 10 * math.sin(u * 3 + j), y, 9, fill=E.mix(DROP, COLD, k))
        E.rrect(d, 120, 380, 960, 900, 40, fill=None, outline=E.mix(E.BG2, COLD, k), w=6)
        E.label(d, "AIRE CON HUMEDAD", 540, 330, 46, DROP)
        E.pill(d, "SE ENFRÍA", 540, 1120, 40, bg=COLD)
    elif i == 5:  # water vapour condenses into tiny droplets: the fog
        k = E.ease(t)
        for j in range(18):
            x = 180 + 720 * ((j * 0.618) % 1.0)
            y = 450 + 450 * ((j * 0.37) % 1.0)
            r = 8 + 16 * k
            E.circle(d, x, y, r, fill=E.mix(DROP, FOG, k))
        E.circle(d, 540, 680, 160, outline=E.AMB, w=6)
        E.label(d, "GOTITAS DE AGUA", 540, 360, 48, DROP)
        E.pill(d, "ESO ES LA NIEBLA", 540, 1060, 40)
    elif i == 6:  # cold and heavy, the fog goes down and creeps across the floor
        E.rrect(d, 80, 1080, 1000, 1180, 10, fill=(60, 70, 90))
        E.poly(d, [(380, 640), (700, 640), (660, 760), (420, 760)], fill=(70, 90, 130))
        for j in range(14):
            ph = (u * 0.3 + j * 0.071) % 1.0
            if ph < 0.4:
                x, y = 540 + (j % 3 - 1) * 60, 660 + 1050 * ph
            else:
                x = 540 + (1 if j % 2 else -1) * 900 * (ph - 0.4)
                y = 1060
            E.circle(d, x, y, 40 + 30 * ph, fill=E.mix(FOG, E.BG2, 0.3 + 0.5 * ph))
        E.arrow(d, 860, 640, 860, 900, E.AMB, 10, 30)
        E.label(d, "FRÍA Y PESADA", 540, 420, 50, FOG)
        E.pill(d, "BAJA AL PISO", 540, 540, 40)
    else:
        E.outro(d, u, "SÍGUEME")


HOT = (238, 84, 54)
COLD = (90, 170, 255)


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("zip", s[2] + 0.4, 0.8), ("click", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("pop", s[5] + 0.5), ("whoosh", s[6] + 0.4, 0.6)]
