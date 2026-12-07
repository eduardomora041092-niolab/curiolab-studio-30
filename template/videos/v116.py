"""Video 116 — ¿Cómo saca el jabón un dispensador de bomba?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: pressing the pump head pushes the stem and a piston down inside a small chamber (cylinder) full of soap. At the
chamber inlet a check valve (often a small ball) is pushed onto its seat by the rising pressure, so the soap cannot go
back into the bottle; the only way out is up through the hollow stem to the spout. When released, a spring pushes the
piston back up; the pressure in the chamber drops, the ball lifts off its seat, and soap is drawn up the dip tube from
the bottle to refill the chamber.
Sources: Wikipedia "Soap dispenser"; US10875043 "Lotion pump"; US6234361 "Pump dispenser piston ... inlet check valve".
Not claimed: dose per stroke, outlet valve (varies by model), materials, automatic or foam dispensers.
"""
import math

ID = "116"
TITLE = "¿Cómo saca el jabón un dispensador de bomba?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona un dispensador de jabón de bomba?",
    "Al apretar, empujas hacia abajo un pistón dentro de una cámara llena de jabón.",
    "Abajo, una bolita tapa la entrada y el jabón no puede regresar.",
    "Así, el jabón sale hacia arriba, por el pico.",
    "Al soltar, un resorte sube el pistón.",
    "La presión en la cámara baja y la bolita se levanta.",
    "El jabón sube por el tubo y vuelve a llenarla.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"dispensador", "jabón", "bomba", "apretar", "pistón", "cámara", "bolita", "tapa", "entrada", "regresar", "arriba",
            "pico", "soltar", "resorte", "sube", "presión", "baja", "levanta", "tubo", "llenarla"}

SOAP = (110, 205, 150)
SOAP_D = (70, 150, 105)
GLASS = (150, 175, 210)
PLAST = (225, 230, 238)
CX = 540


def pump(E, d, p=0.0, b=0.0, fill=1.0, hl=None, s=1.0, oy=0):
    """Cross-section of a pump bottle. p = press 0..1, b = ball lift 0..1, fill = chamber fill 0..1."""
    def Y(y):
        return oy + y
    # bottle and soap
    E.rrect(d, CX - 250, Y(560), CX + 250, Y(1170), 50, (30, 40, 60), outline=GLASS, w=6)
    E.rrect(d, CX - 240, Y(700), CX + 240, Y(1160), 44, SOAP_D)
    E.rrect(d, CX - 70, Y(500), CX + 70, Y(570), 10, PLAST)  # collar
    # dip tube
    E.line(d, [(CX, Y(930)), (CX, Y(1145))], PLAST, 16)
    # chamber
    top, bot = Y(600), Y(910)
    E.rrect(d, CX - 62, top, CX + 62, bot, 14, (40, 50, 72), outline=E.AMB if hl == "chamber" else PLAST, w=6)
    py = Y(640) + 150 * p
    lvl = py + 26 + (bot - 12 - py - 26) * (1 - fill)
    if bot - 12 > lvl:
        E.rrect(d, CX - 54, lvl, CX + 54, bot - 8, 10, SOAP)
    # spring between piston and bottom
    n = 7
    y0, y1 = py + 26, bot - 40
    pts = [(CX + (28 if k % 2 else -28) * (0 if k in (0, n) else 1), y0 + (y1 - y0) * k / n) for k in range(n + 1)]
    E.line(d, pts, E.AMB if hl == "spring" else (200, 205, 215), 7)
    # ball valve and seat
    E.poly(d, [(CX - 40, bot - 6), (CX + 40, bot - 6), (CX + 14, bot + 14), (CX - 14, bot + 14)], fill=PLAST)
    E.circle(d, CX, bot - 22 - 30 * b, 20, fill=E.AMB if hl == "ball" else (240, 120, 90))
    # stem, piston and head
    hy = Y(380) + 150 * p
    E.line(d, [(CX, hy + 60), (CX, py)], PLAST, 22)
    E.line(d, [(CX, hy + 60), (CX, py)], SOAP if hl == "up" else (40, 50, 72), 8)
    E.rrect(d, CX - 58, py, CX + 58, py + 26, 8, E.AMB if hl == "piston" else PLAST)
    E.rrect(d, CX - 110, hy, CX + 90, hy + 70, 18, PLAST)
    E.rrect(d, CX + 80, hy + 14, CX + 250, hy + 44, 10, PLAST)
    return (CX + 250, hy + 30), py, bot


def drops(E, d, nx, ny, u, n=3, speed=1.6):
    for k in range(n):
        t = (u * speed + k / n) % 1.0
        E.circle(d, nx + 10, ny + 20 + 220 * t, 14 - 6 * t, fill=SOAP)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: a finger presses and soap squirts out
        p = 0.5 + 0.5 * math.sin(u * 4.0 + 1.0)
        (nx, ny), _, _ = pump(E, d, p=p, b=0.0, fill=0.8)
        hy = 380 + 150 * p
        E.rrect(d, CX - 90, hy - 200, CX + 30, hy - 4, 50, (232, 190, 160))
        drops(E, d, nx, ny, u)
    elif i == 1:  # pressing pushes a piston inside a chamber with soap
        p = E.ease(min(1.0, u / max(0.8, L * 0.7)))
        _, py, _ = pump(E, d, p=p, fill=1.0, hl="piston")
        E.arrow(d, CX - 200, 380, CX - 200, 560, E.AMB, 8, 26)
        E.label(d, "PISTÓN", CX + 220, py + 10, 46, color=E.AMB)
        E.label(d, "CÁMARA", CX - 200, 760, 44, color=E.WHITE)
    elif i == 2:  # below, a small ball closes the inlet
        _, _, bot = pump(E, d, p=0.6, b=0.0, fill=1.0, hl="ball")
        E.label(d, "BOLITA", CX + 220, bot - 30, 48, color=E.AMB)
        E.arrow(d, CX - 210, bot - 140, CX - 90, bot - 30, E.AMB, 6, 22)
        E.pill(d, "ENTRADA CERRADA", CX, 1110, 40, bg=E.HOT, fg=E.WHITE)
    elif i == 3:  # so the soap goes up and out of the spout
        p = 0.4 + 0.6 * min(1.0, u / max(0.8, L * 0.8))
        (nx, ny), py, _ = pump(E, d, p=p, b=0.0, fill=0.9, hl="up")
        for k in range(3):
            t = (u * 1.2 + k / 3) % 1.0
            y = py - 20 - (py - 20 - (380 + 150 * p + 80)) * t
            E.arrow(d, CX + 50, y + 30, CX + 50, y, SOAP, 5, 16)
        drops(E, d, nx, ny, u)
        E.label(d, "PICO", nx - 30, ny - 90, 46, color=SOAP)
    elif i == 4:  # on release, a spring lifts the piston
        p = 1.0 - E.ease(min(1.0, u / max(0.8, L * 0.7)))
        _, py, _ = pump(E, d, p=p, b=0.0, fill=0.25, hl="spring")
        E.arrow(d, CX + 200, 820, CX + 200, 640, E.AMB, 8, 26)
        E.label(d, "RESORTE", CX + 200, 880, 44, color=E.AMB)
    elif i == 5:  # pressure drops and the ball lifts
        b = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        _, _, bot = pump(E, d, p=0.0, b=b, fill=0.25, hl="ball")
        E.pill(d, "MENOS PRESIÓN", CX - 190, 700, 34)
        E.arrow(d, CX + 160, bot - 20, CX + 160, bot - 80, E.AMB, 6, 22)
        E.label(d, "SE LEVANTA", CX + 200, bot + 50, 40, color=E.AMB)
    elif i == 6:  # soap rises through the tube and refills the chamber
        f = 0.25 + 0.75 * E.ease(min(1.0, u / max(0.8, L * 0.8)))
        _, _, bot = pump(E, d, p=0.0, b=1.0, fill=f)
        for k in range(3):
            t = (u * 1.4 + k / 3) % 1.0
            y = 1130 - 200 * t
            E.arrow(d, CX + 30, y, CX + 30, y - 30, SOAP, 5, 16)
        E.label(d, "TUBO", CX - 150, 1080, 44, color=E.WHITE)
        E.pill(d, "SE LLENA", CX + 210, 760, 36)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("pop", s[0] + 0.3), ("click", s[1] + 0.5), ("click", s[2] + 0.5), ("whoosh", s[3] + 0.4, 0.6),
            ("zip", s[4] + 0.4, 0.8), ("pop", s[5] + 0.6), ("whoosh", s[6] + 0.4, 0.6)]
