"""Video 141 — ¿Por qué no hay sonido en el espacio?  (Temporada 2 · regla vigente: pregunta situada)
Science: sound is a vibration that travels through a medium (air, water, solids) as each particle pushes the next one.
When we speak, the vocal cords push the air and the disturbance passes from particle to particle until it reaches an
ear. Space is almost a vacuum: there are so few particles that there is nothing to carry the vibration, so an explosion
in space would make no sound, although it could be seen, because light does not need a medium. Astronauts talk by
radio: radio waves are electromagnetic waves (like light), not sound, and cross the vacuum.
Sources: Astronomy.com "Is there any sound in space? An astronomer explains"; Smithsonian How Things Fly
"How does sound travel through space?"; Science Notes "Is there sound in space?".
Not claimed: densities of interstellar gas in numbers, NASA sonifications, pressure waves in gas clouds or plasma.
"""
import math

ID = "141"
TITLE = "¿Por qué no hay sonido en el espacio?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué en el espacio una explosión no hace ruido?",
    "El sonido es una vibración que viaja de partícula en partícula.",
    "Cuando hablas, empujas el aire, y cada partícula empuja a la siguiente.",
    "Así la vibración avanza hasta llegar al oído de otra persona.",
    "Pero el espacio está casi vacío: casi no hay partículas.",
    "Sin nada que vibre, el sonido no tiene cómo viajar, aunque la explosión sí se ve.",
    "Por eso los astronautas hablan por radio, que sí cruza el vacío.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"espacio", "explosión", "ruido", "sonido", "vibración", "partícula", "hablas", "empujas", "aire", "empuja",
            "oído", "vacío", "partículas", "vibre", "viajar", "ve", "astronautas", "radio", "cruza"}

AIR = (150, 200, 245)
STAR = (220, 225, 240)
FIRE = (255, 140, 40)
HELM = (225, 230, 238)


def stars(E, d, n=40, seed=0.0):
    for j in range(n):
        x = 60 + 960 * ((j * 0.618 + seed) % 1.0)
        y = 300 + 880 * ((j * 0.377 + seed * 0.5) % 1.0)
        E.circle(d, x, y, 3 + (j % 3), fill=STAR)


def explosion(E, d, u, x, y, s=1.0):
    ph = (u * 0.6) % 1.0
    for r, c in ((170, FIRE), (120, E.AMB), (70, E.WHITE)):
        E.circle(d, x, y, r * s * (0.7 + 0.5 * ph), fill=E.mix(c, E.BG2, 0.15 + 0.3 * ph))
    for j in range(10):
        a = j * 0.628 + 0.3
        rr = (200 + 260 * ph) * s
        E.circle(d, x + rr * math.cos(a), y + rr * math.sin(a), 10 * s, fill=FIRE)


def particle_row(E, d, u, x0, x1, y, n=12, amp=18.0, active_to=None, col=AIR, r=14):
    for j in range(n):
        bx = x0 + (x1 - x0) * j / (n - 1)
        if active_to is not None and bx > active_to:
            dx = 0.0
        else:
            dx = amp * math.sin(j * 0.9 - u * 8)
        E.circle(d, bx + dx, y, r, fill=col)


def head(E, d, x, y):
    E.circle(d, x, y, 90, fill=(200, 170, 140))
    E.circle(d, x + 30, y - 20, 10, fill=E.BG1)
    E.rrect(d, x + 40, y + 25, x + 85, y + 45, 10, fill=E.HOT)


def ear(E, d, x, y):
    E.circle(d, x, y, 70, fill=(200, 170, 140))
    E.circle(d, x, y, 34, fill=(160, 125, 95))
    E.circle(d, x + 8, y, 14, fill=(110, 80, 60))


def helmet(E, d, x, y):
    E.circle(d, x, y, 90, fill=HELM)
    E.circle(d, x, y, 62, fill=(40, 60, 100))
    E.line(d, [(x + 50, y - 70), (x + 80, y - 140)], HELM, 8)
    E.circle(d, x + 80, y - 145, 10, fill=E.AMB)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: an explosion in space, in silence
        stars(E, d, 40)
        explosion(E, d, u, 540, 720, 1.2)
        E.pill(d, "SIN RUIDO", 540, 1100, 46)
    elif i == 1:  # sound is a vibration that travels particle to particle
        for row in range(3):
            particle_row(E, d, u, 140, 940, 620 + 120 * row, n=12)
        E.arrow(d, 300, 1010, 780, 1010, E.AMB, 10, 30)
        E.label(d, "VIBRACIÓN", 540, 450, 50, E.WHITE)
        E.pill(d, "PARTÍCULA A PARTÍCULA", 540, 1110, 38)
    elif i == 2:  # when you speak you push the air; each particle pushes the next
        head(E, d, 200, 740)
        k = E.ease(t)
        for row in range(3):
            particle_row(E, d, u, 330, 980, 640 + 100 * row, n=10, active_to=330 + 650 * k)
        E.label(d, "AIRE", 660, 480, 50, AIR)
        E.pill(d, "EMPUJA A LA SIGUIENTE", 600, 1080, 38)
    elif i == 3:  # the vibration travels until it reaches another person's ear
        for row in range(3):
            particle_row(E, d, u, 120, 760, 640 + 100 * row, n=10)
        ear(E, d, 900, 740)
        E.arrow(d, 640, 1000, 820, 830, E.AMB, 8, 26)
        E.label(d, "OÍDO", 900, 560, 50, E.WHITE)
    elif i == 4:  # space is almost empty: almost no particles
        stars(E, d, 24, 0.31)
        for j in range(3):
            x = 200 + 340 * j + 30 * math.sin(u * 1.5 + j)
            E.circle(d, x, 760 + 80 * math.sin(j * 2.1), 14, fill=AIR)
        E.label(d, "CASI VACÍO", 540, 450, 56, E.WHITE)
        E.pill(d, "CASI NO HAY PARTÍCULAS", 540, 1100, 38)
    elif i == 5:  # nothing to vibrate: sound cannot travel, but the explosion is seen
        stars(E, d, 24, 0.55)
        explosion(E, d, u, 260, 720, 0.7)
        for j in range(3):
            E.line(d, [(440, 640 + 80 * j), (900, 600 + 120 * j)], E.mix(E.AMB, E.BG2, 0.2), 6)
        E.label(d, "LUZ: SÍ SE VE", 700, 470, 42, E.AMB)
        E.wave(d, 440, 980, 700, 980, 60, 14, AIR, 6, phase=u * 8, head=False)
        E.cross(d, 760, 980, 40, E.HOT, 12)
        E.pill(d, "SONIDO: NO VIAJA", 600, 1110, 38, bg=E.HOT)
    elif i == 6:  # astronauts talk by radio, which crosses the vacuum
        stars(E, d, 20, 0.8)
        helmet(E, d, 220, 760)
        helmet(E, d, 860, 760)
        E.wave(d, 320, 620, 760, 620, 70, 14, E.AMB, 6, phase=u * 9)
        E.wave(d, 760, 900, 320, 900, 70, 14, E.AMB, 6, phase=u * 9)
        E.label(d, "RADIO", 540, 470, 54, E.AMB)
        E.pill(d, "CRUZA EL VACÍO", 540, 1100, 40)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("click", s[2] + 0.5), ("pop", s[3] + 0.5),
            ("whoosh", s[4] + 0.4, 0.6), ("zip", s[5] + 0.4, 0.8), ("whoosh", s[6] + 0.4, 0.6)]
