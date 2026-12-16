"""Video 143 — ¿Cómo dispara una cámara de fotos con temporizador?  (Temporada 2 · regla vigente: pregunta situada)
Science: with the self-timer on, pressing the shutter button does not take the picture right away; it starts a
countdown (the most common delay is ten seconds). During the countdown most cameras blink a light, beep or both, and
the warning speeds up in the last seconds. The delay gives the photographer time to get in front of the camera. When
the count reaches zero the camera releases the shutter, which opens for an instant so that light reaches the sensor,
and then closes: the photo is taken.
Sources: Wikipedia "Self-timer"; US patent 6512886 (camera with self-timer for delayed shutter release).
Not claimed: whether each model uses a mechanical (spring) or electronic timer, shutter speeds in numbers.
"""
import math

ID = "143"
TITLE = "¿Cómo dispara una cámara de fotos con temporizador?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué la cámara parpadea y luego toma la foto sola?",
    "Con el temporizador activado, presionar el botón no dispara la foto.",
    "En su lugar, empieza una cuenta regresiva, a menudo de diez segundos.",
    "Mientras cuenta, una luz parpadea, y al final parpadea más rápido.",
    "Ese tiempo te deja llegar a tu lugar frente a la cámara.",
    "Al llegar a cero, la cámara suelta el obturador.",
    "El obturador se abre un instante y la luz llega al sensor.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"cámara", "parpadea", "foto", "temporizador", "botón", "dispara", "cuenta", "regresiva", "diez",
            "segundos", "luz", "rápido", "tiempo", "lugar", "cero", "obturador", "abre", "instante", "sensor"}

BODY = (60, 66, 80)
BODY_D = (40, 44, 56)
LENS = (25, 30, 42)
GLASS = (70, 110, 160)
LED_ON = (255, 70, 50)
LED_OFF = (90, 40, 40)
SENS = (60, 160, 120)


def camera(E, d, x, y, s=1.0, led=False, blades=0.0):
    E.rrect(d, x - 260 * s, y - 170 * s, x + 260 * s, y + 170 * s, 36 * s, fill=BODY)
    E.rrect(d, x - 200 * s, y - 230 * s, x - 60 * s, y - 165 * s, 14 * s, fill=BODY_D)
    E.rrect(d, x + 120 * s, y - 210 * s, x + 200 * s, y - 165 * s, 10 * s, fill=E.AMB)
    E.circle(d, x, y, 130 * s, fill=LENS)
    E.circle(d, x, y, 95 * s, fill=GLASS)
    if blades > 0:
        E.circle(d, x, y, 95 * s * blades, fill=LENS)
    E.circle(d, x + 200 * s, y - 110 * s, 22 * s, fill=LED_ON if led else LED_OFF)


def blink(u, rate):
    return math.cos(u * rate * 2 * math.pi) > 0


def figure(E, d, x, y, s=1.0):
    E.circle(d, x, y - 150 * s, 50 * s, fill=(200, 170, 140))
    E.rrect(d, x - 60 * s, y - 95 * s, x + 60 * s, y + 80 * s, 30 * s, fill=(80, 140, 200))
    E.line(d, [(x - 30 * s, y + 80 * s), (x - 40 * s, y + 190 * s)], (80, 140, 200), 22 * s)
    E.line(d, [(x + 30 * s, y + 80 * s), (x + 40 * s, y + 190 * s)], (80, 140, 200), 22 * s)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: camera on a tripod, red light blinking fast
        camera(E, d, 540, 640, 1.0, led=blink(u, 4.0))
        E.line(d, [(540, 810), (400, 1120)], (150, 150, 160), 12)
        E.line(d, [(540, 810), (680, 1120)], (150, 150, 160), 12)
        E.line(d, [(540, 810), (540, 1120)], (150, 150, 160), 12)
        if blink(u, 4.0):
            E.circle(d, 740, 530, 60, outline=LED_ON, w=6)
        E.pill(d, "FOTO SOLA", 540, 330, 46)
    elif i == 1:  # timer on: pressing the button does not take the photo
        camera(E, d, 540, 700, 1.0)
        k = E.ease(t)
        E.arrow(d, 700, 380, 700, 440 + 20 * k, E.WHITE, 10, 30)
        E.pill(d, "TEMPORIZADOR", 360, 380, 38)
        E.cross(d, 540, 1000, 50, E.HOT, 14)
        E.label(d, "NO DISPARA AÚN", 540, 1110, 44, E.HOT)
    elif i == 2:  # a countdown starts, often ten seconds
        n = max(1, 10 - int(t * 10))
        E.circle(d, 540, 720, 260, outline=E.AMB, w=14)
        a1 = -math.pi / 2 + 2 * math.pi * (1 - t)
        E.line(d, [(540, 720), (540 + 230 * math.cos(a1), 720 + 230 * math.sin(a1))], E.WHITE, 10)
        E.label(d, str(n), 540, 720, 150, E.WHITE)
        E.pill(d, "CUENTA REGRESIVA", 540, 1110, 40)
    elif i == 3:  # the light blinks, faster at the end
        rate = 1.5 + 5.0 * t
        camera(E, d, 540, 700, 1.0, led=blink(u, rate))
        for j in range(8):
            x = 200 + 90 * j
            on = j < 8 * t + 1
            w = 30 if j < 4 else 14
            E.rrect(d, x - w / 2, 1040, x + w / 2, 1090, 6, fill=LED_ON if on else LED_OFF)
        E.label(d, "LENTO", 300, 990, 34, E.MUTED)
        E.label(d, "RÁPIDO", 780, 990, 34, E.AMB)
        E.pill(d, "LUZ DE AVISO", 540, 380, 40)
    elif i == 4:  # that time lets you reach your place in front of the camera
        camera(E, d, 240, 700, 0.55, led=blink(u, 3.0))
        k = E.ease(t)
        figure(E, d, 980 - 260 * k, 780, 1.0)
        E.arrow(d, 1000, 1080, 760, 1080, E.AMB, 8, 26)
        E.label(d, "LLEGAS A TU LUGAR", 600, 420, 46, E.WHITE)
    elif i == 5:  # at zero the camera releases the shutter
        camera(E, d, 540, 700, 1.0, led=True)
        E.label(d, "0", 540, 400, 110, E.AMB)
        E.arrow(d, 300, 1000, 470, 840, E.WHITE, 8, 26)
        E.pill(d, "SUELTA EL OBTURADOR", 540, 1120, 38)
    elif i == 6:  # the shutter opens for an instant and light reaches the sensor
        op = E.ease(t / 0.2) * (1 - E.ease((t - 0.75) / 0.2))
        E.rrect(d, 700, 560, 760, 880, 8, fill=SENS)
        E.label(d, "SENSOR", 730, 940, 38, SENS)
        E.circle(d, 400, 720, 150, fill=LENS)
        E.circle(d, 400, 720, 150 * (1 - op) + 1, fill=(120, 128, 140))
        if op > 0.2:
            for j in range(3):
                E.arrow(d, 120, 640 + 80 * j, 690, 640 + 80 * j, E.AMB, 7, 24)
        E.label(d, "OBTURADOR", 400, 500, 44, E.WHITE)
        E.pill(d, "SE ABRE UN INSTANTE", 540, 1120, 38)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.3), ("click", s[1] + 0.6), ("pop", s[2] + 0.5), ("click", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("click", s[5] + 0.5), ("pop", s[6] + 0.5)]
