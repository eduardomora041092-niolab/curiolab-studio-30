"""Video 093 — ¿Por qué el metal se siente más frío que la madera?  (Temporada 2 · piloto P2 · brazo B: pregunta situada)
Science: two spoons left in the same drawer reach the drawer's temperature. The hand is warmer, so heat flows from the
skin into whatever it touches. Metal conducts heat much faster than wood, so it draws heat away from the skin quickly;
wood conducts slowly and the skin barely cools. The skin's sensors respond to the skin's own temperature, which drops
quickly on metal; we feel that fast heat loss, not the object's temperature (HyperPhysics: "steel feels colder than
wood because its thermal conductivity is much higher"). Not claimed: numeric conductivities or temperatures.
"""
import math

ID = "093"
TITLE = "¿Por qué el metal se siente más frío que la madera?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el metal se siente más frío que la madera?",
    "Las dos están a la misma temperatura: la del cajón.",
    "Tu mano está más caliente, y el calor pasa de tu piel a la cuchara.",
    "El metal conduce el calor rápido y se lo lleva enseguida.",
    "La madera lo conduce lento: tu piel casi no se enfría.",
    "Tu piel no mide la temperatura del objeto: nota qué tan rápido se enfría.",
    "Por eso el metal parece más frío, aunque no lo esté.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"metal", "frío", "madera", "misma", "temperatura", "cajón", "mano", "caliente", "calor", "piel",
            "cuchara", "conduce", "rápido", "lento", "enfría", "parece"}

METAL = (175, 190, 210)
WOOD = (170, 110, 60)
SKIN = (235, 170, 130)
HEAT = (255, 110, 60)


def spoon(E, d, x, y, col, s=1.0):
    E.circle(d, x, y, 46 * s, fill=col)
    E.rrect(d, x - 12 * s, y + 30 * s, x + 12 * s, y + 330 * s, 10, col)


def hand(E, d, x, y, s=1.0):
    """Simple hand seen from the side, finger pointing down to (x, y)."""
    E.rrect(d, x - 70 * s, y - 330 * s, x + 70 * s, y - 120 * s, 50, SKIN)
    E.rrect(d, x - 22 * s, y - 160 * s, x + 22 * s, y, 22, SKIN)
    E.rrect(d, x + 40 * s, y - 230 * s, x + 110 * s, y - 190 * s, 20, SKIN)


def thermo(E, d, x, y, level, col=(90, 170, 255)):
    E.rrect(d, x - 22, y - 260, x + 22, y, 22, (40, 54, 84))
    E.circle(d, x, y + 10, 38, fill=col)
    E.rrect(d, x - 12, y - 30 - 210 * level, x + 12, y, 12, col)


def heat_arrows(E, d, x0, y0, x1, y1, n, speed, u, big):
    for k in range(n):
        f = ((u * speed) + k / n) % 1.0
        x = x0 + (x1 - x0) * f; y = y0 + (y1 - y0) * f
        E.arrow(d, x, y, x + (x1 - x0) * 0.12, y + (y1 - y0) * 0.12, HEAT, 8 if big else 4, 24 if big else 14)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: the hand is already reaching and touching both spoons
        p = E.ease(min(1.0, u / 0.8))
        spoon(E, d, 340, 640, METAL); spoon(E, d, 740, 640, WOOD)
        hand(E, d, 340, 600 - 100 * (1 - p), 0.7)
        hand(E, d, 740, 600 - 100 * (1 - p), 0.7)
        E.label(d, "METAL", 340, 1020, 44, color=METAL); E.label(d, "MADERA", 740, 1020, 44, color=WOOD)
        if p > 0.9:
            E.label(d, "¡FRÍO!", 340, 1100, 52, color=E.COLD)
            E.label(d, "NORMAL", 740, 1100, 48, color=E.WHITE)
    elif i == 1:  # same temperature
        spoon(E, d, 300, 520, METAL, 0.8); spoon(E, d, 560, 520, WOOD, 0.8)
        thermo(E, d, 800, 760, 0.45); thermo(E, d, 920, 760, 0.45)
        E.label(d, "MISMA TEMPERATURA", 540, 1030, 46, color=E.AMB)
        E.rrect(d, 180, 900, 680, 940, 8, (60, 72, 100))
        E.label(d, "CAJÓN", 430, 980, 36, color=E.MUTED)
    elif i == 2:  # heat flows from warm skin to the spoon
        spoon(E, d, 540, 640, METAL)
        hand(E, d, 540, 600, 0.9)
        heat_arrows(E, d, 540, 470, 540, 880, 4, 0.8, u, True)
        E.label(d, "MANO: MÁS CALIENTE", 540, 1060, 42, color=HEAT)
    elif i == 3:  # metal conducts fast
        spoon(E, d, 540, 640, METAL)
        hand(E, d, 540, 600, 0.9)
        heat_arrows(E, d, 540, 510, 540, 960, 6, 1.8, u, True)
        E.label(d, "METAL: RÁPIDO", 540, 1060, 48, color=E.AMB)
    elif i == 4:  # wood conducts slowly
        spoon(E, d, 540, 640, WOOD)
        hand(E, d, 540, 600, 0.9)
        heat_arrows(E, d, 540, 510, 540, 960, 2, 0.35, u, False)
        E.label(d, "MADERA: LENTO", 540, 1060, 48, color=WOOD)
    elif i == 5:  # skin senses how fast it cools, not the object's temperature
        p = min(1.0, u / max(0.8, L * 0.7))
        E.label(d, "QUÉ TAN RÁPIDO SE ENFRÍA TU PIEL", 540, 360, 36, color=E.WHITE)
        E.label(d, "METAL", 220, 560, 42, color=METAL)
        E.rrect(d, 360, 535, 360 + 520 * p, 585, 12, E.COLD)
        E.label(d, "MADERA", 220, 760, 42, color=WOOD)
        E.rrect(d, 360, 735, 360 + 130 * p, 785, 12, WOOD)
        E.label(d, "NO MIDE LA TEMPERATURA DEL OBJETO", 540, 1000, 32, color=E.MUTED)
    elif i == 6:  # seems colder but is not
        spoon(E, d, 330, 470, METAL, 0.75); spoon(E, d, 750, 470, WOOD, 0.75)
        thermo(E, d, 330, 1010, 0.45); thermo(E, d, 750, 1010, 0.45)
        E.label(d, "PARECE MÁS FRÍO", 330, 380, 40, color=E.COLD)
        E.label(d, "IGUAL TEMPERATURA", 540, 1120, 40, color=E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.8), ("pop", s[1] + 0.5), ("whoosh", s[2] + 0.5, 0.8), ("whoosh", s[3] + 0.4, 0.6),
            ("pop", s[4] + 0.5), ("click", s[5] + 0.6), ("pop", s[6] + 0.5)]
