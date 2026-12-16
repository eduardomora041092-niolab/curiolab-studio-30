"""Video 142 — ¿Cómo cocina parejo un horno de convección?  (Temporada 2 · regla vigente: pregunta situada)
Science: in an ordinary oven the air only moves by natural convection: hot air rises, so the top of the oven is hotter
than the bottom and food on different shelves or spots cooks unevenly. A convection oven adds a fan at the back,
usually surrounded by a ring-shaped heating element, that pushes the hot air around the whole cavity. Around any food
a still layer of cooler air forms and insulates it; the moving air sweeps that layer away, so heat reaches every piece
more evenly and faster.
Sources: Wikipedia "Convection oven"; Cook's Illustrated "What is convection?".
Not claimed: how many degrees to lower the temperature, percentages of time saved.
"""
import math

ID = "142"
TITLE = "¿Cómo cocina parejo un horno de convección?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué en el horno con ventilador las galletas salen parejas?",
    "En un horno normal, el aire caliente sube y se queda arriba.",
    "Por eso unas galletas se doran más que otras.",
    "El horno de convección tiene un ventilador al fondo, rodeado por una resistencia.",
    "El ventilador mueve el aire caliente por todo el horno.",
    "Además, barre la capa de aire más frío que rodea la comida.",
    "Así el calor llega parejo y más rápido a cada galleta.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"horno", "ventilador", "galletas", "parejas", "aire", "caliente", "sube", "arriba", "doran", "convección",
            "resistencia", "mueve", "barre", "capa", "frío", "comida", "calor", "parejo", "rápido"}

OVEN = (70, 80, 100)
CAVITY = (30, 36, 52)
TRAY = (160, 168, 180)
COOKIE = (214, 160, 80)
COOKIE_D = (150, 95, 40)
AIRH = (255, 120, 60)
AIRC = (110, 180, 255)


def oven(E, d, x0=140, y0=360, x1=940, y1=1100):
    E.rrect(d, x0, y0, x1, y1, 30, fill=OVEN)
    E.rrect(d, x0 + 40, y0 + 40, x1 - 40, y1 - 40, 20, fill=CAVITY)


def tray(E, d, y, x0=220, x1=860, done=None):
    E.rrect(d, x0, y, x1, y + 14, 6, fill=TRAY)
    for j in range(4):
        cx = x0 + 80 + (x1 - x0 - 160) * j / 3
        c = COOKIE if done is None else E.mix(COOKIE, COOKIE_D, done[j])
        E.circle(d, cx, y - 26, 34, fill=c)


def fan(E, d, x, y, u, r=110, speed=6.0):
    E.circle(d, x, y, r + 30, outline=HOT_RING, w=10)
    for k in range(4):
        a = u * speed + k * math.pi / 2
        E.poly(d, [(x, y), (x + r * math.cos(a - 0.35), y + r * math.sin(a - 0.35)),
                   (x + r * math.cos(a + 0.35), y + r * math.sin(a + 0.35))], fill=(200, 208, 220))
    E.circle(d, x, y, 20, fill=(90, 98, 115))


HOT_RING = (238, 84, 54)


def loop_arrows(E, d, u, cx=540, cy=730, rx=330, ry=280, n=8, col=AIRH):
    for k in range(n):
        a = u * 2.2 + k * 2 * math.pi / n
        x0, y0 = cx + rx * math.cos(a), cy + ry * math.sin(a)
        x1, y1 = cx + rx * math.cos(a + 0.35), cy + ry * math.sin(a + 0.35)
        E.arrow(d, x0, y0, x1, y1, col, 7, 22)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: fan oven running, hot air looping, even cookies
        oven(E, d)
        fan(E, d, 540, 560, u, r=80)
        loop_arrows(E, d, u, cy=760, rx=320, ry=260)
        tray(E, d, 860, done=[0.5, 0.5, 0.5, 0.5])
        tray(E, d, 1020, done=[0.5, 0.5, 0.5, 0.5])
        E.pill(d, "PAREJAS", 540, 300, 46)
    elif i == 1:  # normal oven: hot air rises and stays at the top
        oven(E, d)
        for j in range(6):
            x = 260 + 110 * j
            y = 1000 - ((u * 220 + j * 90) % 520)
            E.arrow(d, x, y + 60, x, y, AIRH, 7, 22)
        E.rrect(d, 190, 410, 890, 520, 16, fill=E.mix(AIRH, CAVITY, 0.55))
        E.label(d, "MÁS CALIENTE", 540, 465, 46, E.WHITE)
        E.pill(d, "EL AIRE CALIENTE SUBE", 540, 1150, 36)
    elif i == 2:  # so some cookies brown more than others
        oven(E, d)
        E.rrect(d, 190, 410, 890, 500, 16, fill=E.mix(AIRH, CAVITY, 0.6))
        tray(E, d, 640, done=[0.95, 0.85, 0.95, 0.9])
        tray(E, d, 980, done=[0.0, 0.0, 0.05, 0.0])
        E.label(d, "DORADAS", 540, 560, 42, E.AMB)
        E.label(d, "PÁLIDAS", 540, 900, 42, E.MUTED)
        E.pill(d, "DISPAREJAS", 540, 1150, 40, bg=E.HOT)
    elif i == 3:  # convection oven: fan at the back, surrounded by a heating element
        E.rrect(d, 190, 380, 890, 1080, 30, fill=CAVITY)
        fan(E, d, 540, 730, u, r=170, speed=5.0)
        glow = 0.5 + 0.5 * math.sin(u * 6)
        E.circle(d, 540, 730, 240, outline=E.mix(HOT_RING, E.AMB, glow), w=16)
        E.label(d, "VENTILADOR", 540, 440, 48, E.WHITE)
        E.label(d, "RESISTENCIA", 540, 1020, 44, E.AMB)
    elif i == 4:  # the fan moves the hot air through the whole oven
        oven(E, d)
        fan(E, d, 540, 730, u, r=80)
        loop_arrows(E, d, u, rx=340, ry=290, n=10)
        loop_arrows(E, d, -u, rx=200, ry=170, n=6)
        E.pill(d, "AIRE EN MOVIMIENTO", 540, 1150, 38)
    elif i == 5:  # it sweeps away the layer of cooler air around the food
        k = E.ease(t)
        E.circle(d, 540, 760, 150, fill=COOKIE)
        E.circle(d, 540, 760, 200, outline=AIRC, w=int(max(4, 30 * (1 - 0.8 * k))))
        for j in range(5):
            y = 520 + 120 * j
            x = 120 + ((u * 380 + j * 70) % 260)
            E.arrow(d, x, y, x + 120, y, AIRH, 8, 24)
        E.label(d, "CAPA DE AIRE FRÍO", 540, 470, 44, AIRC)
        E.pill(d, "EL AIRE LA BARRE", 540, 1150, 40)
    elif i == 6:  # heat reaches every cookie evenly and faster
        oven(E, d)
        fan(E, d, 540, 560, u, r=80)
        k = E.ease(t)
        tray(E, d, 860, done=[0.55 * k] * 4)
        tray(E, d, 1020, done=[0.55 * k] * 4)
        for j in range(4):
            x = 300 + 160 * j
            E.wave(d, x, 680, x, 780, 40, 8, AIRH, 5, phase=u * 8)
        E.label(d, "PAREJO Y RÁPIDO", 540, 300, 48, E.AMB)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.5), ("zip", s[3] + 0.4, 0.8),
            ("whoosh", s[4] + 0.4, 0.6), ("whoosh", s[5] + 0.4, 0.6), ("pop", s[6] + 0.5)]
