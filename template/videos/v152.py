"""Video 152 — ¿Cómo alisa el pelo una plancha de cabello?  (Temporada 2 · regla vigente: pregunta situada)
Science: hair is made mainly of a fibrous protein called keratin. The keratin chains are held in place partly by weak
hydrogen bonds. The hot plates supply enough energy to break those hydrogen bonds; pressed between the plates, the
hair is held straight, and as it cools new hydrogen bonds form in that straight configuration and hold the style.
The effect is temporary: humidity, sweat or washing add water back and the bonds reset, so the curl returns.
Sources: ScienceABC "What Is The Science Behind Hair Straighteners/Curlers?"; Lab Muffin "How does hair
straightening (and perming) work?".
Not claimed: that hydrogen bonds are the only shape bonds (disulfide bonds matter more), temperatures, hair damage,
how the plates are heated inside.
"""
import math

ID = "152"
TITLE = "¿Cómo alisa el pelo una plancha de cabello?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el pelo rizado queda lacio con una plancha caliente?",
    "El pelo está hecho de una proteína llamada queratina.",
    "Sus cadenas se sostienen con enlaces débiles: los puentes de hidrógeno.",
    "Las placas calientes rompen esos enlaces.",
    "Al presionar, el pelo queda estirado y liso.",
    "Al enfriarse, los enlaces se vuelven a formar en esa forma lisa.",
    "Pero con la humedad se rearman, y el rizo vuelve.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"pelo", "rizado", "lacio", "plancha", "caliente", "proteína", "queratina", "cadenas", "enlaces",
            "débiles", "puentes", "hidrógeno", "placas", "rompen", "presionar", "estirado", "liso", "enfriarse",
            "forma", "lisa", "humedad", "rearman", "rizo"}

HAIR = (150, 95, 55)
PLATE = (90, 96, 112)


def curl_pts(x0, y0, length, amp, waves, straight=0.0, phase=0.0):
    pts = []
    for j in range(41):
        f = j / 40
        a = (1 - straight) * amp
        pts.append((x0 + a * math.sin(f * waves * 2 * math.pi + phase), y0 + f * length))
    return pts


def iron(E, d, x, y, open_k=0.0, hot=1.0):
    """Two hot plates (vertical) around a strand at x."""
    col = E.mix(PLATE, E.HOT, hot)
    gap = 18 + 120 * open_k
    E.rrect(d, x - gap - 50, y, x - gap, y + 360, 12, col)
    E.rrect(d, x + gap, y, x + gap + 50, y + 360, 12, col)
    E.rrect(d, x - gap - 60, y - 220, x - gap - 10, y, 14, (50, 54, 66))
    E.rrect(d, x + gap + 10, y - 220, x + gap + 60, y, 14, (50, 54, 66))


def chain(E, d, cx, cy, u, bonds=1.0, straight=False, broken=False):
    """Two keratin chains with hydrogen bonds (dashes) between them."""
    for side in (-1, 1):
        pts = []
        for j in range(25):
            f = j / 24
            xx = cx - 380 + 760 * f
            yy = cy + side * 70 + (0 if straight else 60 * math.sin(f * 4 * math.pi))
            pts.append((xx, yy))
        E.line(d, pts, HAIR, 16)
    for j in range(1, 8):
        f = j / 8
        xx = cx - 380 + 760 * f
        off = 0 if straight else 60 * math.sin(f * 4 * math.pi)
        if broken:
            E.circle(d, xx, cy + off - 25, 7, fill=E.COLD)
            E.circle(d, xx, cy + off + 25, 7, fill=E.COLD)
        elif bonds > 0:
            E.line(d, [(xx, cy + off - 45), (xx, cy + off - 45 + 90 * bonds)], E.COLD, 6)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: hot iron sliding down a curly strand that turns straight behind it
        pos = 360 + (u * 220) % 560
        x = 540
        top = [p for p in curl_pts(x, 300, 860, 0, 1) if p[1] <= pos]
        bot = [p for p in curl_pts(x, 300, 860, 70, 5, phase=u) if p[1] >= pos]
        if len(top) > 1:
            E.line(d, top, HAIR, 18)
        if len(bot) > 1:
            E.line(d, bot, HAIR, 18)
        iron(E, d, x, pos - 180)
        E.pill(d, "LACIO", 260, 420, 40)
        E.pill(d, "RIZADO", 820, 1080, 40, bg=HAIR)
    elif i == 1:  # hair is made of keratin protein
        k = E.back_out(t)
        E.circle(d, 540, 720, 260 * k, fill=(60, 40, 30))
        for j in range(9):
            a = 2 * math.pi * j / 9 + u * 0.4
            E.circle(d, 540 + 150 * k * math.cos(a), 720 + 150 * k * math.sin(a), 46 * k, fill=HAIR)
        E.circle(d, 540, 720, 60 * k, fill=HAIR)
        E.label(d, "QUERATINA", 540, 1080, 56, E.AMB)
    elif i == 2:  # chains held by weak hydrogen bonds
        chain(E, d, 540, 700, u, bonds=E.ease(t))
        E.label(d, "PUENTES DE HIDRÓGENO", 540, 1040, 44, E.COLD)
        E.label(d, "CADENAS", 540, 420, 46, HAIR)
    elif i == 3:  # hot plates break the bonds
        k = E.ease(t)
        E.rrect(d, 100, 380, 980, 450, 14, E.mix(PLATE, E.HOT, k))
        E.rrect(d, 100, 950, 980, 1020, 14, E.mix(PLATE, E.HOT, k))
        chain(E, d, 540, 700, u, broken=k > 0.4, bonds=1.0)
        if k > 0.4:
            E.cross(d, 540, 700, 40)
        E.label(d, "CALOR", 540, 1100, 50, E.HOT)
    elif i == 4:  # pressed: hair held stretched and smooth
        k = E.ease(t)
        x = 540
        E.line(d, curl_pts(x, 320, 820, 70, 5, straight=k), HAIR, 18)
        iron(E, d, x, 500, open_k=0.0, hot=0.8)
        E.pill(d, "LISO", 800, 700, 44)
    elif i == 5:  # cooling: bonds re-form in the straight shape
        k = E.ease(t)
        chain(E, d, 540, 700, u, bonds=k, straight=True)
        E.label(d, "AL ENFRIARSE", 540, 440, 50, E.COLD)
        E.label(d, "FORMA LISA", 540, 1000, 50, E.AMB)
    elif i == 6:  # humidity: bonds re-form, curl returns
        k = E.ease(t)
        for j in range(10):
            xx = 130 + (j * 97) % 820
            yy = 340 + ((j * 131 + u * 160) % 700)
            E.circle(d, xx, yy, 14, fill=E.COLD)
        E.line(d, curl_pts(540, 320, 820, 70, 5, straight=1 - k, phase=u), HAIR, 18)
        E.pill(d, "HUMEDAD", 260, 1100, 40, bg=E.COLD)
        E.pill(d, "RIZO", 820, 1100, 40, bg=HAIR)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("zip", s[0] + 0.3, 0.8), ("pop", s[1] + 0.5), ("click", s[2] + 0.6), ("pop", s[3] + 0.6),
            ("zip", s[4] + 0.4, 0.8), ("click", s[5] + 0.6), ("whoosh", s[6] + 0.4, 0.6)]
