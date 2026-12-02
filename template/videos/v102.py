"""Video 102 — ¿Por qué hace más frío en la montaña?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: sunlight passes through most of the atmosphere and mainly heats the ground; the air is warmed from below, in
contact with the ground. Higher up there is less air above, so the pressure is lower. Air that rises meets lower pressure
and expands, and expanding air cools (adiabatic cooling). The thinner air higher up holds less heat and lets more of the
ground's heat escape to space. That is why, in general, temperature falls as you go up (in the troposphere).
Sources: HowStuffWorks "Why is it colder at the top of a mountain"; Scientific American "If heat rises, why is it colder
at higher elevations?"; MeteoSwiss "Temperaturabnahme in der Höhe".
Not claimed: degrees per kilometre, temperature inversions (exceptions), heights of specific mountains.
"""
import math

ID = "102"
TITLE = "¿Por qué hace más frío en la montaña?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Qué hace que la montaña sea más fría?",
    "El Sol calienta sobre todo el suelo, no tanto el aire.",
    "El aire se calienta desde abajo, al tocar ese suelo.",
    "Arriba hay menos aire encima, así que la presión del aire es menor.",
    "El aire que sube se expande, y al expandirse se enfría.",
    "Además, el aire delgado guarda menos calor y lo deja escapar al espacio.",
    "Por eso, cuanto más alto subes, más frío hace.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"montaña", "fría", "sol", "calienta", "suelo", "aire", "abajo", "presión", "menor", "sube", "expande",
            "enfría", "delgado", "calor", "escapar", "frío"}

ROCK = (110, 100, 120)
ROCK_D = (80, 72, 92)
SNOW = (240, 245, 255)
GRASS = (80, 150, 90)
SUN = (255, 200, 60)


def mountain(E, d, s=1.0, cx=540, base=1080):
    peak = (cx, base - 640 * s)
    E.poly(d, [(cx - 460 * s, base), peak, (cx + 460 * s, base)], fill=ROCK)
    E.poly(d, [(cx, base - 640 * s), (cx + 460 * s, base), (cx + 120 * s, base)], fill=ROCK_D)
    E.poly(d, [peak, (cx - 120 * s, base - 470 * s), (cx - 40 * s, base - 500 * s), (cx + 30 * s, base - 460 * s),
               (cx + 120 * s, base - 470 * s)], fill=SNOW)
    E.rrect(d, 60, base, 1020, base + 60, 10, GRASS)
    return peak


def thermo(E, d, x, y, level, h=220):
    """Thermometer: level 0 (cold) .. 1 (warm)."""
    col = E.mix(E.COLD, E.HOT, level)
    E.rrect(d, x - 16, y - h, x + 16, y, 16, (230, 232, 240))
    E.rrect(d, x - 8, y - 20 - (h - 40) * level, x + 8, y - 10, 8, col)
    E.circle(d, x, y + 10, 28, fill=col)


def sun(E, d, x, y, u, r=70):
    E.circle(d, x, y, r, fill=SUN)
    for k in range(10):
        a = k * math.pi / 5 + u * 0.6
        E.line(d, [(x + (r + 14) * math.cos(a), y + (r + 14) * math.sin(a)),
                   (x + (r + 40) * math.cos(a), y + (r + 40) * math.sin(a))], SUN, 6)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: a hiker is already climbing and the thermometer is already falling
        peak = mountain(E, d)
        f = (u * 0.35) % 1.0
        hx = 540 - 460 * (1 - f) + 0 * f
        hy = 1080 - 640 * f
        E.circle(d, hx, hy - 22, 18, fill=E.AMB)
        E.line(d, [(hx, hy - 4), (hx, hy - 40)], E.AMB, 8)
        thermo(E, d, 900, 620, 1 - f)
        E.label(d, "MÁS ALTO", 880, 330, 40, color=E.WHITE)
        sun(E, d, 170, 380, u)
    elif i == 1:  # the Sun heats mainly the ground, not the air
        sun(E, d, 540, 380, u)
        for k in range(5):
            x = 220 + k * 160
            E.wave(d, x, 470, x, 960, 60, 10, SUN, 5, phase=u * 9)
        glow = 0.6 + 0.4 * math.sin(u * 4)
        E.rrect(d, 80, 980, 1000, 1080, 14, E.mix(GRASS, E.HOT, glow))
        E.label(d, "SUELO", 540, 1130, 46, color=E.HOT)
        E.label(d, "AIRE", 880, 720, 40, color=E.MUTED)
    elif i == 2:  # air is warmed from below, touching the ground
        E.rrect(d, 80, 1000, 1000, 1080, 14, E.HOT)
        for k in range(14):
            x = 120 + (k * 67) % 860
            base_y = 960 - (k % 4) * 120
            y = base_y - (u * 60 + k * 30) % 120
            warm = max(0.0, 1 - (1000 - y) / 520)
            E.circle(d, x, y, 22, fill=E.mix(E.COLD, E.HOT, warm))
        for k in range(4):
            x = 220 + k * 220
            E.arrow(d, x, 990, x, 880, E.AMB, 6, 22)
        E.label(d, "DESDE ABAJO", 540, 420, 50, color=E.AMB)
    elif i == 3:  # less air above: lower pressure
        for row in range(12):
            y = 1060 - row * 62
            n = max(2, 16 - row * 1.3)
            for k in range(int(n)):
                x = 120 + (k + 0.5) * 840 / int(n) + 8 * math.sin(u * 3 + row + k)
                E.circle(d, x, y, 10, fill=E.MUTED)
        E.pill(d, "MENOS PRESIÓN", 540, 330, 40)
        E.pill(d, "MÁS PRESIÓN", 540, 1130, 40, bg=E.HOT)
    elif i == 4:  # rising air expands and cools
        p = (u * 0.4) % 1.0
        y = 1000 - 540 * p
        r = 60 + 80 * p
        E.circle(d, 540, y, r, fill=E.mix(E.HOT, E.COLD, p))
        for k in range(8):
            a = k * math.pi / 4
            E.arrow(d, 540 + r * math.cos(a), y + r * math.sin(a), 540 + (r + 40) * math.cos(a),
                    y + (r + 40) * math.sin(a), E.WHITE, 4, 16)
        E.arrow(d, 160, 1000, 160, 420, E.AMB, 8, 26)
        E.label(d, "SUBE", 160, 1080, 40, color=E.AMB)
        thermo(E, d, 920, 760, 1 - p)
        E.label(d, "SE EXPANDE", 600, 1130, 46, color=E.WHITE)
    elif i == 5:  # thin air keeps less heat and lets it escape
        E.rrect(d, 80, 1040, 1000, 1090, 10, E.HOT)
        for k in range(40):
            x = 110 + (k * 97) % 860
            y = 1000 - (k * 53) % 260
            E.circle(d, x, y, 9, fill=E.MUTED)
        for k in range(6):
            x = 140 + (k * 151) % 820
            y = 700 - (k * 71) % 200
            E.circle(d, x, y, 9, fill=E.MUTED)
        for k in range(3):
            x = 260 + k * 280
            E.wave(d, x, 760, x, 360, 50, 12, E.HOT, 5, phase=u * 8)
        E.label(d, "SE ESCAPA", 540, 320, 46, color=E.HOT)
        E.label(d, "AIRE DELGADO", 760, 600, 38, color=E.WHITE)
        E.label(d, "AIRE DENSO", 760, 980, 38, color=E.WHITE)
    elif i == 6:  # the higher you go, the colder
        mountain(E, d, s=0.95, cx=470)
        p = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        for k, (y, lvl) in enumerate(((1020, 0.9), (780, 0.55), (520, 0.15))):
            if p > k * 0.3:
                thermo(E, d, 900, y, lvl, h=160)
        E.arrow(d, 760, 1040, 760, 420, E.AMB, 8, 26)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.7), ("pop", s[1] + 0.6), ("whoosh", s[2] + 0.5, 0.6), ("click", s[3] + 0.6),
            ("zip", s[4] + 0.5, 0.5), ("whoosh", s[5] + 0.6, 0.6), ("pop", s[6] + 0.6)]
