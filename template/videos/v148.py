"""Video 148 — ¿Cómo mide la fiebre un termómetro de oído?  (Temporada 2 · regla vigente: pregunta situada)
Science: every warm body gives off infrared radiation that the eye cannot see, and a hotter body gives off more of it.
An infrared ear thermometer measures the infrared energy emitted by the eardrum (tympanic membrane). A short tube with
a protective sleeve is placed in the ear; when the button is pressed, the radiation from the eardrum falls on an
infrared detector for a short moment. Circuits convert the detector's signal into a temperature, the device beeps
and the reading appears on a display.
Sources: HyperPhysics "Infrared Ear Thermometer" (Georgia State University).
Not claimed: the exact type of sensor (pyroelectric or thermopile), accuracy, times or temperatures in numbers.
"""
import math

ID = "148"
TITLE = "¿Cómo mide la fiebre un termómetro de oído?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Cómo sabe tu temperatura un termómetro que solo entra en tu oído?",
    "Todo cuerpo tibio emite luz infrarroja que no podemos ver.",
    "Dentro del oído, el tímpano también emite esa luz.",
    "La punta del termómetro entra un poco, con una funda protectora.",
    "Al presionar el botón, un sensor capta esa luz por un instante.",
    "Cuanto más caliente está el tímpano, más luz recibe el sensor.",
    "Un circuito convierte la señal en grados y suena un pitido.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"temperatura", "termómetro", "oído", "cuerpo", "tibio", "emite", "luz", "infrarroja", "ver", "tímpano",
            "punta", "funda", "protectora", "botón", "sensor", "capta", "instante", "caliente", "recibe", "circuito",
            "señal", "grados", "pitido"}

SKIN = (220, 170, 130)
SKIN_D = (180, 130, 95)
IR = (255, 90, 70)
DEV = (235, 240, 248)
SLEEVE = (200, 230, 255)


def ear(E, d, cx, cy, s=1.0):
    """Side view of an ear (outer shape) with the opening at (cx, cy)."""
    E.circle(d, cx + 20 * s, cy, 210 * s, fill=SKIN)
    E.circle(d, cx + 20 * s, cy, 150 * s, fill=SKIN_D)
    E.circle(d, cx + 20 * s, cy, 110 * s, fill=SKIN)
    E.circle(d, cx, cy, 40 * s, fill=(60, 35, 30))


def thermometer(E, d, x, y, ang=math.pi, L=360, screen=None, glow=0.0):
    """Ear thermometer: body ending in a probe tip at (x, y); body extends along ang from the tip."""
    ca, sa = math.cos(ang), math.sin(ang)
    bx, by = x + ca * 120, y + sa * 120
    ex, ey = x + ca * L, y + sa * L
    E.line(d, [(x, y), (bx, by)], SLEEVE, 44)
    E.line(d, [(bx, by), (ex, ey)], DEV, 110)
    E.circle(d, x, y, 22, fill=SLEEVE)
    if screen is not None:
        mx, my = bx + ca * 140, by + sa * 140
        E.rrect(d, mx - 70, my - 34, mx + 70, my + 34, 10, (30, 60, 50))
        E.label(d, screen, mx, my, 34, (120, 255, 170))
    if glow > 0:
        E.circle(d, x, y, 22 + 12 * glow, outline=IR, w=4)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: thermometer already in the ear, IR waves into the tip
        ear(E, d, 620, 720)
        thermometer(E, d, 600, 720, math.pi, 480, screen="...", glow=0.5 + 0.5 * math.sin(u * 8))
        for j in range(3):
            E.wave(d, 720, 660 + 60 * j, 630, 690 + 30 * j, 30, 10, IR, 4, phase=u * 12)
        E.pill(d, "SOLO EN EL OÍDO", 540, 1080, 42)
    elif i == 1:  # every warm body emits invisible infrared light
        E.circle(d, 540, 560, 90, fill=SKIN)
        E.rrect(d, 400, 650, 680, 1000, 80, SKIN)
        k = E.ease(t)
        for j in range(8):
            a = 2 * math.pi * j / 8
            r0, r1 = 300, 300 + 170 * k
            E.wave(d, 540 + r0 * math.cos(a), 780 + r0 * math.sin(a) * 0.8,
                   540 + r1 * math.cos(a), 780 + r1 * math.sin(a) * 0.8, 40, 10, IR, 4, phase=u * 10)
        E.label(d, "INFRARROJO", 540, 360, 54, IR)
        E.label(d, "INVISIBLE", 540, 1120, 40, E.MUTED)
    elif i == 2:  # the eardrum inside the ear emits it too
        E.rrect(d, 120, 600, 760, 860, 40, SKIN_D)  # ear canal
        E.rrect(d, 120, 640, 740, 820, 30, (60, 35, 30))
        E.line(d, [(760, 580), (790, 730), (760, 880)], (250, 200, 190), 18)  # eardrum
        for j in range(3):
            E.wave(d, 740, 670 + 40 * j, 300, 670 + 40 * j, 40, 10, IR, 4, phase=u * 10)
        E.label(d, "TÍMPANO", 800, 960, 46, E.AMB)
        E.label(d, "CANAL", 300, 520, 40, E.MUTED)
    elif i == 3:  # the tip goes in a little, with a protective sleeve
        k = E.ease(t)
        ear(E, d, 640, 720)
        thermometer(E, d, 420 + 200 * k, 720, math.pi, 400)
        E.label(d, "FUNDA", 360, 560, 44, SLEEVE)
        E.arrow(d, 360, 600, 470 + 180 * k, 690, SLEEVE, 6, 24)
    elif i == 4:  # press the button, a sensor captures the light for an instant
        E.rrect(d, 160, 600, 900, 860, 50, DEV)
        E.rrect(d, 160, 680, 260, 780, 20, SLEEVE)
        E.rrect(d, 300, 680, 400, 780, 14, (60, 70, 90))
        E.label(d, "SENSOR", 350, 560, 42, E.AMB)
        press = 1 if (u % 1.0) < 0.5 else 0
        E.circle(d, 700, 600 - 10 * (1 - press), 46, fill=E.HOT)
        E.label(d, "BOTÓN", 700, 480, 40, E.HOT)
        for j in range(3):
            E.wave(d, 60, 700 + 30 * j, 300, 700 + 30 * j, 30, 8, IR, 4, phase=u * 12)
    elif i == 5:  # hotter eardrum, more light reaches the sensor
        k = E.ease(t)
        for side, n, tag, col in ((0, 2, "TIBIO", E.COLD), (1, 6, "CALIENTE", E.HOT)):
            x0 = 120 + 460 * side
            E.rrect(d, x0, 520, x0 + 60, 900, 20, col)
            E.rrect(d, x0 + 320, 640, x0 + 400, 780, 14, (60, 70, 90))
            for j in range(n):
                y = 560 + 300 * j / max(1, n - 1) if n > 1 else 710
                E.wave(d, x0 + 70, y, x0 + 70 + 240 * k, 710 + (y - 710) * (1 - k), 30, 8, IR, 4, phase=u * 12)
            E.label(d, tag, x0 + 180, 1000, 42, col)
    elif i == 6:  # circuit converts the signal into degrees, beep
        thermometer(E, d, 200, 760, 0.0, 760, screen="37.0")
        k = E.back_out(t)
        if k > 0.1:
            for j in range(3):
                E.circle(d, 860, 560, 40 + 40 * j * k, outline=E.AMB, w=5)
            E.label(d, "¡PIP!", 860, 460, 48, E.AMB)
        E.label(d, "GRADOS", 540, 1000, 50, (120, 255, 170))
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("pop", s[2] + 0.5), ("zip", s[3] + 0.4, 0.8),
            ("click", s[4] + 0.6), ("pop", s[5] + 0.6), ("click", s[6] + 0.8)]
