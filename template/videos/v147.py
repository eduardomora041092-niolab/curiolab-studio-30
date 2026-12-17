"""Video 147 — ¿Cómo quita la grasa el jabón?  (Temporada 2 · regla vigente: pregunta situada)
Science: grease and oil are nonpolar and do not mix with water, so water alone rinses them off poorly. A soap
molecule has an ionic (carboxylate) head that is hydrophilic and attracted to water, and a long nonpolar hydrocarbon
tail that is hydrophobic and more soluble in oils. The tails go into the grease while the heads stay facing the water;
the molecules surround small droplets and form spherical clusters called micelles, with the grease inside and the
charged heads on the surface. Once the grease is held this way in the water, it can be rinsed away.
Sources: OpenStax Organic Chemistry 27.2 "Soap".
Not claimed: micelles repelling each other, effect of hot or hard water, soap vs detergent, sizes in numbers.
"""
import math

ID = "147"
TITLE = "¿Cómo quita la grasa el jabón?"
SUBTITLE = "CIENCIA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el agua sola no quita la grasa de tus manos?",
    "La grasa no se mezcla con el agua.",
    "El jabón tiene moléculas con dos extremos distintos.",
    "Una cabeza atrae el agua y una cola prefiere la grasa.",
    "Las colas se meten en la grasa; las cabezas quedan en el agua.",
    "Así rodean la gotita de grasa y forman esferas llamadas micelas.",
    "Al enjuagar, el agua arrastra esas esferas con la grasa.",
    "Sígueme para descubrir más ciencia.",
]
KEYWORDS = {"agua", "sola", "grasa", "manos", "mezcla", "jabón", "moléculas", "extremos", "cabeza", "atrae",
            "cola", "prefiere", "colas", "cabezas", "rodean", "gotita", "esferas", "micelas", "enjuagar",
            "arrastra"}

WATER = (90, 170, 255)
GREASE = (240, 190, 60)
HEAD = (238, 84, 54)
TAIL = (200, 208, 220)
SKIN = (220, 170, 130)


def molecule(E, d, x, y, ang, L=110, r=20):
    """Soap molecule: red head at (x,y), zig-zag tail pointing along ang."""
    pts = []
    for k in range(7):
        f = k / 6
        px = x + math.cos(ang) * L * f - math.sin(ang) * (8 if k % 2 else -8)
        py = y + math.sin(ang) * L * f + math.cos(ang) * (8 if k % 2 else -8)
        pts.append((px, py))
    E.line(d, pts, TAIL, 6)
    E.circle(d, x, y, r, fill=HEAD)


def droplet(E, d, x, y, r):
    E.circle(d, x, y, r, fill=GREASE)
    E.circle(d, x - r * 0.35, y - r * 0.35, r * 0.2, fill=(250, 220, 140))


def micelle(E, d, x, y, R, k=1.0, n=14):
    droplet(E, d, x, y, R * 0.55)
    for j in range(n):
        a = 2 * math.pi * j / n
        rr = R * (1.0 + 1.2 * (1 - k))
        molecule(E, d, x + rr * math.cos(a), y + rr * math.sin(a), a + math.pi, L=R * 0.45, r=14)


def drops(E, d, u, x0, x1, y0, y1, n=8):
    for j in range(n):
        x = x0 + (x1 - x0) * ((j * 0.37) % 1.0)
        y = y0 + (y1 - y0) * ((u * 0.8 + j / n) % 1.0)
        E.circle(d, x, y, 12, fill=WATER)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: water running over a greasy hand, grease stays
        E.rrect(d, 260, 640, 820, 980, 120, SKIN)
        for j in range(4):
            E.rrect(d, 300 + 120 * j, 470, 380 + 120 * j, 700, 40, SKIN)
        for j in range(5):
            droplet(E, d, 340 + 100 * j, 800 + 40 * math.sin(j * 2), 34)
        drops(E, d, u, 300, 780, 360, 1000, 12)
        E.pill(d, "LA GRASA SIGUE", 540, 1100, 42)
    elif i == 1:  # grease does not mix with water
        E.rrect(d, 300, 420, 780, 1120, 30, (30, 60, 100))
        E.rrect(d, 300, 620, 780, 1120, 30, WATER)
        k = E.ease(t)
        E.rrect(d, 300, 520 + 20 * math.sin(u * 3), 780, 620, 10, GREASE)
        E.label(d, "GRASA", 540, 470, 46, GREASE)
        E.pill(d, "AGUA", 540, 880, 44, fg=E.BG1, bg=WATER)
        E.cross(d, 880, 620, 50)
    elif i == 2:  # soap has molecules with two different ends
        k = E.back_out(t)
        molecule(E, d, 300, 740, 0.0, L=480 * max(0.1, k), r=50)
        E.label(d, "2 EXTREMOS", 540, 520, 54, E.AMB)
    elif i == 3:  # head attracts water, tail prefers grease
        molecule(E, d, 300, 740, 0.0, L=480, r=50)
        drops(E, d, u * 0.3, 160, 300, 560, 640, 4)
        droplet(E, d, 880, 740, 70)
        E.label(d, "CABEZA", 300, 880, 44, HEAD)
        E.label(d, "AMA EL AGUA", 300, 950, 34, WATER)
        E.label(d, "COLA", 620, 880, 44, TAIL)
        E.label(d, "PREFIERE GRASA", 680, 950, 34, GREASE)
    elif i == 4:  # tails go into grease, heads stay in water
        k = E.ease(t)
        E.rrect(d, 120, 420, 960, 1150, 30, (30, 70, 120))
        droplet(E, d, 540, 780, 170)
        for j in range(10):
            a = 2 * math.pi * j / 10
            rr = 330 - 90 * k
            molecule(E, d, 540 + rr * math.cos(a), 780 + rr * math.sin(a), a + math.pi, L=120, r=18)
        E.label(d, "AGUA", 220, 480, 40, WATER)
        E.pill(d, "GRASA", 540, 780, 36, fg=E.BG1, bg=GREASE)
    elif i == 5:  # surround the droplet and form micelles
        k = E.ease(t)
        E.rrect(d, 120, 420, 960, 1150, 30, (30, 70, 120))
        micelle(E, d, 540, 760, 230, k, 16)
        E.label(d, "MICELA", 540, 1080, 50, E.AMB)
    elif i == 6:  # rinsing carries the spheres away
        k = E.ease(t)
        E.rrect(d, 120, 420, 960, 1150, 30, (30, 70, 120))
        for j in range(3):
            x = 260 + 240 * j + 160 * k
            if x < 1000:
                micelle(E, d, x, 600 + 200 * j, 90, 1.0, 10)
        E.arrow(d, 200, 1080, 880, 1080, WATER, 10, 34)
        E.label(d, "SE VA CON EL AGUA", 540, 480, 46, WATER)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("click", s[1] + 0.5), ("pop", s[2] + 0.5), ("pop", s[3] + 0.6),
            ("zip", s[4] + 0.4, 0.8), ("pop", s[5] + 0.7), ("whoosh", s[6] + 0.4, 0.6)]
