"""Video 146 — ¿Cómo cobra un peaje sin detenerte?  (Temporada 2 · regla vigente: pregunta situada)
Science: in electronic toll collection the vehicle carries a small electronic transponder (tag), usually mounted on
the inside of the windshield. Antennas at the toll point or over the lane communicate with it by radio as the vehicle
passes (radio-frequency identification) and read the account information it holds. The system then debits the toll
automatically from that account (often prepaid), so the driver passes at the posted speed without stopping. If there
is no tag or the read fails, cameras can photograph the license plate so the toll is billed later.
Sources: Delaware E-ZPass "How it works"; West Virginia Turnpike "How it works".
Not claimed: frequencies, distances or maximum speeds; whether the tag has a battery; fines; rules of each country.
"""
import math

ID = "146"
TITLE = "¿Cómo cobra un peaje sin detenerte?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el peaje te cobra aunque pases sin detenerte?",
    "En el parabrisas llevas una pequeña etiqueta electrónica.",
    "Arriba del carril, una antena le envía señales de radio al pasar.",
    "La etiqueta responde con un número que identifica tu cuenta.",
    "El sistema busca esa cuenta y descuenta el peaje del saldo.",
    "Si no llevas etiqueta, una cámara fotografía tus placas.",
    "Con esa foto, el cobro llega después al dueño del auto.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"peaje", "cobra", "detenerte", "parabrisas", "etiqueta", "electrónica", "antena", "señales", "radio",
            "número", "cuenta", "descuenta", "saldo", "cámara", "fotografía", "placas", "foto", "cobro", "después",
            "dueño", "auto"}

ROAD = (52, 58, 72)
CAR = (43, 108, 176)
CAR_D = (30, 78, 130)
TAG = (110, 200, 120)
SIGNAL = (90, 170, 255)


def gantry(E, d, x=540, y=430):
    E.rrect(d, x - 380, y - 30, x + 380, y + 20, 10, (150, 160, 180))
    E.rrect(d, x - 400, y - 30, x - 370, 1150, 8, (120, 130, 150))
    E.rrect(d, x + 370, y - 30, x + 400, 1150, 8, (120, 130, 150))
    E.rrect(d, x - 40, y + 20, x + 40, y + 80, 10, (200, 205, 215))


def road(E, d):
    E.poly(d, [(380, 300), (700, 300), (1040, 1180), (40, 1180)], fill=ROAD)
    for k in range(6):
        y = 340 + 150 * k
        E.line(d, [(540, y), (540, y + 60)], (230, 230, 230), 6)


def car_top(E, d, x, y, s=1.0, col=CAR, tag=True):
    w, h = 200 * s, 320 * s
    E.rrect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 40 * s, col)
    E.rrect(d, x - w / 2 + 20 * s, y - h / 2 + 50 * s, x + w / 2 - 20 * s, y - h / 2 + 110 * s, 14 * s, (150, 190, 230))
    if tag:
        E.rrect(d, x - 18 * s, y - h / 2 + 58 * s, x + 18 * s, y - h / 2 + 78 * s, 4 * s, TAG)


def waves(E, d, x, y0, y1, u, col=SIGNAL):
    for k in range(3):
        f = ((u * 1.5) + k / 3) % 1.0
        yy = y0 + (y1 - y0) * f
        r = 40 + 80 * f
        E.line(d, [(x - r, yy), (x, yy + 20), (x + r, yy)], col, 6)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: car drives under gantry without stopping
        road(E, d)
        gantry(E, d)
        y = 1050 - 520 * ((u * 0.45) % 1.0)
        car_top(E, d, 540, y, 1.0)
        waves(E, d, 540, 520, max(540, y - 160), u)
        E.pill(d, "SIN DETENERSE", 540, 300, 44)
    elif i == 1:  # small electronic tag on the windshield
        E.rrect(d, 160, 480, 920, 960, 40, (150, 190, 230))
        E.rrect(d, 160, 480, 920, 520, 20, CAR_D)
        k = E.back_out(t)
        E.rrect(d, 470, 560, 470 + 140 * max(0.2, k), 640, 12, TAG)
        E.label(d, "ETIQUETA", 540, 720, 50, TAG)
        E.label(d, "PARABRISAS", 540, 1040, 46, E.MUTED)
    elif i == 2:  # overhead antenna sends radio signals
        gantry(E, d, 540, 380)
        car_top(E, d, 540, 900, 1.0)
        waves(E, d, 540, 470, 720, u)
        E.label(d, "ANTENA", 760, 470, 46, E.AMB)
        E.pill(d, "SEÑALES DE RADIO", 540, 1110, 40)
    elif i == 3:  # tag answers with an account number
        gantry(E, d, 540, 380)
        car_top(E, d, 540, 900, 1.0)
        waves(E, d, 540, 720, 470, u, TAG)
        k = E.ease(t)
        if k > 0.2:
            E.rrect(d, 650, 560, 1010, 660, 20, (25, 32, 50))
            E.label(d, "CUENTA 4821", 830, 610, 40, TAG)
        E.label(d, "RESPONDE", 300, 620, 46, TAG)
    elif i == 4:  # system finds account and debits toll from balance
        k = E.ease(t)
        E.rrect(d, 200, 460, 880, 1000, 30, (25, 32, 50))
        E.label(d, "CUENTA 4821", 540, 540, 50, TAG)
        bal = 50 - int(5 * k)
        E.label(d, "SALDO", 540, 680, 44, E.MUTED)
        E.label(d, f"{bal}", 540, 790, 110, E.WHITE)
        if k > 0.3:
            E.label(d, "- PEAJE", 540, 920, 48, E.HOT)
    elif i == 5:  # no tag: a camera photographs the plates
        road(E, d)
        gantry(E, d)
        car_top(E, d, 540, 880, 1.0, col=(160, 160, 170), tag=False)
        E.rrect(d, 700, 470, 820, 540, 12, (30, 30, 36))
        E.circle(d, 760, 505, 24, fill=(90, 100, 120))
        if (u * 2) % 1.0 < 0.25:
            E.circle(d, 760, 505, 60, fill=(250, 250, 230))
        E.pill(d, "ABC 123", 540, 1055, 30, fg=(20, 20, 30), bg=(245, 245, 235))
        E.label(d, "SIN ETIQUETA", 300, 560, 40, E.HOT)
    elif i == 6:  # the bill reaches the owner later
        k = E.ease(t)
        E.rrect(d, 140, 520, 480, 820, 20, (245, 245, 235))
        E.pill(d, "ABC 123", 310, 640, 36, fg=(20, 20, 30), bg=(200, 200, 190))
        x = 500 + 200 * k
        E.arrow(d, 500, 670, x, 670, E.AMB, 8, 26)
        E.rrect(d, 720, 560, 960, 780, 16, E.AMB)
        E.pill(d, "COBRO", 840, 670, 40, fg=E.BG1, bg=E.AMB)
        E.pill(d, "LLEGA DESPUÉS", 540, 1000, 40)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.6), ("pop", s[1] + 0.5), ("zip", s[2] + 0.4, 0.8), ("pop", s[3] + 0.5),
            ("click", s[4] + 0.6), ("click", s[5] + 0.5), ("whoosh", s[6] + 0.4, 0.6)]
