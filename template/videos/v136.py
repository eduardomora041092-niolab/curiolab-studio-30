"""Video 136 — ¿Cómo saca un espresso una cafetera de presión?  (Temporada 2 · regla vigente: pregunta situada)
Science: an espresso machine heats water (boiler or thermoblock) to just below boiling. Coffee is ground fine and
tamped into the portafilter basket as a compact puck. A pump pushes the hot water through that puck under pressure; the
combination of hot water and pressure extracts the flavour and emulsifies the coffee oils quickly. Those emulsified oils
form the golden foam on top of the cup, called crema.
Sources: HowStuffWorks "How Espresso Works"; Seattle Coffee Gear "How does an espresso machine work?".
Not claimed: pressure in bar, temperatures, extraction times, CO2 in the crema, other kinds of coffee makers.
"""
import math

ID = "136"
TITLE = "¿Cómo saca un espresso una cafetera de presión?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el espresso de la cafetera sale espeso y con espuma?",
    "Adentro, una resistencia calienta el agua casi hasta hervir.",
    "El café se muele muy fino y se aprieta en el filtro.",
    "Una bomba empuja el agua caliente con mucha presión.",
    "La presión obliga al agua a cruzar el café compacto.",
    "Así extrae sabor y aceites del café en muy poco tiempo.",
    "Esos aceites forman encima una espuma dorada llamada crema.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"espresso", "cafetera", "espeso", "espuma", "resistencia", "calienta", "agua", "hervir", "café", "fino",
            "aprieta", "filtro", "bomba", "empuja", "presión", "cruzar", "compacto", "extrae", "sabor", "aceites",
            "dorada", "crema"}

MACH = (190, 198, 210)
MACH_D = (120, 128, 140)
WATER = (90, 160, 235)
COFFEE = (110, 66, 36)
COFFEE_D = (70, 40, 22)
CREMA = (214, 160, 90)
CUP = (240, 240, 236)


def cup(E, d, x, y, fill=0.0, crema=0.0):
    E.rrect(d, x - 110, y - 120, x + 110, y + 40, 30, fill=CUP)
    E.circle(d, x + 140, y - 40, 50, outline=CUP, w=18)
    if fill > 0:
        top = y + 20 - 120 * fill
        E.rrect(d, x - 92, top, x + 92, y + 22, 20, fill=COFFEE_D)
        if crema > 0:
            E.rrect(d, x - 92, top - 4, x + 92, top + 26 * crema, 12, fill=CREMA)
    E.rrect(d, x - 170, y + 40, x + 170, y + 60, 10, fill=CUP)


def machine(E, d, x=540, y=720):
    E.rrect(d, x - 320, y - 420, x + 320, y - 180, 40, fill=MACH)
    E.rrect(d, x - 320, y - 180, x - 220, y + 420, 30, fill=MACH_D)
    E.rrect(d, x - 320, y + 380, x + 320, y + 440, 20, fill=MACH_D)
    # group head + portafilter
    E.rrect(d, x - 120, y - 180, x + 120, y - 110, 16, fill=MACH_D)
    E.rrect(d, x - 140, y - 110, x + 140, y - 50, 20, fill=(60, 64, 72))
    E.line(d, [(x + 140, y - 80), (x + 320, y - 60)], (40, 40, 46), 34)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: espresso already pouring into the cup, foam growing
        machine(E, d)
        for j in range(2):
            x = 515 + 50 * j
            E.line(d, [(x, 670), (x, 1010)], COFFEE, 14)
            for k in range(4):
                yy = 690 + ((u * 420 + k * 80) % 300)
                E.circle(d, x, yy, 9, fill=CREMA)
        cup(E, d, 540, 1100, fill=0.45 + 0.3 * min(1.0, u / 3.0), crema=0.6 + 0.4 * math.sin(u * 3) ** 2)
    elif i == 1:  # a heating element heats the water almost to boiling
        k = E.ease(t)
        E.rrect(d, 200, 420, 880, 1100, 40, fill=MACH_D)
        E.rrect(d, 230, 520 - 0 * k, 850, 1070, 30, fill=E.mix(WATER, E.HOT, 0.45 * k))
        E.line(d, [(280, 980), (380, 940), (480, 980), (580, 940), (680, 980), (780, 940)], E.mix(E.AMB, E.HOT, k), 16)
        for j in range(7):
            ph = (u * 0.8 + j * 0.15) % 1.0
            E.circle(d, 290 + 85 * j, 940 - 380 * ph, 10 + 8 * ph, outline=E.WHITE, w=4)
        E.label(d, "AGUA", 540, 620, 56, E.WHITE)
        E.pill(d, "RESISTENCIA", 540, 1140, 36)
        E.label(d, "CASI HIRVIENDO", 540, 340, 50, E.HOT)
    elif i == 2:  # coffee is ground fine and pressed in the filter
        k = E.ease(t)
        E.rrect(d, 260, 760, 820, 1000, 30, fill=(60, 64, 72))
        E.line(d, [(820, 860), (1040, 880)], (40, 40, 46), 40)
        h = 150 - 70 * k
        E.rrect(d, 300, 960 - h, 780, 960, 16, fill=COFFEE)
        for j in range(30):
            E.circle(d, 320 + (j * 61) % 440, 960 - h + 15 + (j * 37) % max(10, int(h - 25)), 5, fill=COFFEE_D)
        ty = 520 + (960 - h - 120 - 520) * k
        E.rrect(d, 330, ty + 60, 750, ty + 120, 16, fill=MACH)
        E.rrect(d, 500, ty - 120, 580, ty + 60, 16, fill=MACH_D)
        E.arrow(d, 860, 520, 860, 700, E.AMB, 8, 26)
        E.label(d, "CAFÉ MOLIDO FINO", 540, 380, 48, E.AMB)
        E.pill(d, "APRETADO EN EL FILTRO", 540, 1110, 36)
    elif i == 3:  # a pump pushes hot water with lots of pressure
        E.rrect(d, 140, 560, 420, 860, 30, fill=MACH_D)
        r = 90
        a = u * 6
        E.circle(d, 280, 710, r, outline=E.WHITE, w=10)
        E.line(d, [(280, 710), (280 + r * math.cos(a), 710 + r * math.sin(a))], E.WHITE, 10)
        E.label(d, "BOMBA", 280, 500, 48, E.WHITE)
        E.rrect(d, 420, 680, 960, 740, 20, fill=E.mix(WATER, E.HOT, 0.45))
        for j in range(5):
            x = 450 + ((u * 500 + j * 110) % 480)
            E.arrow(d, x, 710, x + 60, 710, E.WHITE, 6, 20)
        E.pill(d, "MUCHA PRESIÓN", 690, 880, 40)
    elif i == 4:  # pressure forces water through the compact coffee
        E.rrect(d, 220, 640, 860, 860, 26, fill=COFFEE)
        for j in range(40):
            E.circle(d, 250 + (j * 53) % 580, 660 + (j * 29) % 180, 6, fill=COFFEE_D)
        E.rrect(d, 220, 420, 860, 600, 26, fill=E.mix(WATER, E.HOT, 0.45))
        for j in range(6):
            x = 280 + 105 * j
            ph = (u * 0.7 + j * 0.13) % 1.0
            y = 450 + 600 * ph
            E.circle(d, x, y, 12, fill=WATER if y < 640 else COFFEE_D)
        for j in range(5):
            E.arrow(d, 290 + 125 * j, 440, 290 + 125 * j, 560, E.WHITE, 6, 20)
        E.label(d, "AGUA A PRESIÓN", 540, 340, 48, WATER)
        E.label(d, "CAFÉ COMPACTO", 540, 750, 44, E.WHITE)
        E.pill(d, "LO CRUZA", 540, 1000, 40)
    elif i == 5:  # extracts flavour and oils in very little time
        E.rrect(d, 220, 420, 860, 600, 26, fill=COFFEE)
        for j in range(8):
            ph = (u * 0.9 + j * 0.125) % 1.0
            x = 280 + 70 * j
            y = 620 + 420 * ph
            E.circle(d, x, y, 14, fill=CREMA if j % 2 else COFFEE_D)
        E.rrect(d, 300, 1050, 780, 1080, 12, fill=CUP)
        E.label(d, "SABOR", 380, 860, 46, COFFEE_D if False else E.AMB)
        E.label(d, "ACEITES", 720, 860, 46, CREMA)
        E.pill(d, "EN POCO TIEMPO", 540, 340, 40)
    elif i == 6:  # oils form a golden foam on top: crema
        k = E.ease(t)
        cup(E, d, 540, 960, fill=0.9, crema=0.4 + 0.6 * k)
        for j in range(10):
            a = j * 0.63 + u
            E.circle(d, 540 + 70 * math.cos(a), 852 + 6 * math.sin(a), 7, fill=(240, 200, 140))
        E.arrow(d, 760, 640, 640, 820, E.AMB, 8, 26)
        E.label(d, "CREMA", 800, 590, 60, CREMA)
        E.pill(d, "ESPUMA DORADA", 540, 400, 40)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.5), ("zip", s[3] + 0.4, 0.8),
            ("whoosh", s[4] + 0.4, 0.6), ("pop", s[5] + 0.5), ("click", s[6] + 0.5)]
