"""Video 164 — ¿Cómo se cierra un broche de presión?  (Temporada 2 · regla vigente: pregunta situada)
Science: a snap fastener has two parts: a stud (male part) with an enlarged head on a narrower neck, and a socket
(female part) that is hollow. The socket holds a springy part (a split ring, bowed springs or springy fingers) whose
opening is smaller than the stud head. Pressing the parts together, the head pushes the springy part outward; once the
widest part of the head has passed, the spring returns inward around the neck, behind the head, and holds it. The
sudden return of the spring is felt and heard as a click. Pulling hard enough spreads the spring again and the parts
separate.
Sources: US patent 2724162 "Snap fastener socket" (stud with «enlarged head 13 and reduced neck 14»; socket fingers
that «spring outwardly» with «stud-gripping» beads); US patent 1897936 "Snap fastener" («bowed springs 25 ... snap
around the neck 30 beneath the crown 29»; members «may be readily separated»).
Not claimed: brands, forces in newtons, materials of any specific product, who invented it.
"""
import math

ID = "164"
TITLE = "¿Cómo se cierra un broche de presión?"
SUBTITLE = "CÓMO FUNCIONA EN 30 SEGUNDOS"
LANG = "es-419"
LINES = [
    "¿Por qué el broche de tu camisa se cierra con un clic?",
    "Tiene dos piezas: un botón con cabeza y una base hueca.",
    "Dentro de la base hay un aro que funciona como resorte.",
    "Al presionar, la cabeza empuja el aro y lo abre un poco.",
    "Cuando la cabeza pasa, el aro se cierra detrás de ella.",
    "Ese cierre rápido es el clic que escuchas.",
    "Para soltarlo, jalas fuerte y el aro vuelve a abrirse.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"broche", "camisa", "cierra", "clic", "dos", "piezas", "botón", "cabeza", "base", "hueca", "aro",
            "resorte", "presionar", "empuja", "abre", "pasa", "detrás", "rápido", "escuchas", "soltarlo", "jalas",
            "fuerte", "abrirse"}

METAL = (200, 208, 222)
METAL_D = (120, 130, 150)
CLOTH = (60, 110, 170)
CLOTH_L = (90, 145, 205)
RING = (255, 176, 32)

CX = 540
RING_Y = 830
HEAD_R = 55
NECK_W = 22
REST = 42
ENGAGED = 900


def ring_offset(yh):
    """Horizontal offset of the spring ring cross-sections for a stud head centred at yh (geometry, not drawn by hand)."""
    dy = RING_Y - yh
    if abs(dy) < HEAD_R:
        half = math.sqrt(HEAD_R ** 2 - dy ** 2)
    elif yh > RING_Y:
        half = NECK_W
    else:
        half = 0
    return max(REST, half + 14)


def socket(E, d, off, ring_col=RING):
    E.poly(d, [(330, 1000), (750, 1000), (750, 1040), (330, 1040)], fill=CLOTH)
    E.poly(d, [(400, 800), (680, 800), (680, 1000), (400, 1000)], fill=METAL_D)
    E.poly(d, [(450, 815), (630, 815), (630, 985), (450, 985)], fill=(24, 30, 46))
    E.poly(d, [(400, 790), (CX - 80, 790), (CX - 80, 815), (400, 815)], fill=METAL)
    E.poly(d, [(CX + 80, 790), (680, 790), (680, 815), (CX + 80, 815)], fill=METAL)
    for sg in (-1, 1):
        E.circle(d, CX + sg * off, RING_Y, 14, fill=ring_col)


def stud(E, d, yh):
    cap_y = yh - 130
    E.poly(d, [(330, cap_y - 70), (750, cap_y - 70), (750, cap_y - 30), (330, cap_y - 30)], fill=CLOTH_L)
    E.poly(d, [(380, cap_y - 30), (700, cap_y - 30), (700, cap_y), (380, cap_y)], fill=METAL)
    E.poly(d, [(CX - NECK_W, cap_y), (CX + NECK_W, cap_y), (CX + NECK_W, yh), (CX - NECK_W, yh)], fill=METAL)
    E.circle(d, CX, yh, HEAD_R, fill=METAL, outline=METAL_D, w=3)


def assembly(E, d, yh, ring_col=RING):
    socket(E, d, ring_offset(yh), ring_col)
    stud(E, d, yh)


def shirt_front(E, d, u):
    """Front view of a shirt placket closing: the left flap slides over and snaps onto the sockets."""
    E.poly(d, [(250, 330), (830, 330), (900, 1180), (180, 1180)], fill=(70, 95, 140))
    ph = (u * 0.8) % 1.0
    k = min(1.0, ph / 0.45)
    k = k * k * (3 - 2 * k)
    dx = 150 * (1 - k)
    E.poly(d, [(400, 330), (540, 330), (560, 1180), (420, 1180)], fill=CLOTH)
    for j in range(4):
        E.circle(d, 500, 450 + 200 * j, 26, fill=METAL_D, outline=METAL, w=3)
    E.poly(d, [(470 - dx, 330), (600 - dx, 330), (620 - dx, 1180), (490 - dx, 1180)], fill=CLOTH_L)
    for j in range(4):
        E.circle(d, 535 - dx, 450 + 200 * j, 34, fill=METAL, outline=METAL_D, w=3)
    if 0.45 < ph < 0.8:
        j = 1
        for a in range(8):
            ang = a * math.pi / 4
            E.line(d, [(535 + 50 * math.cos(ang), 650 + 50 * math.sin(ang)),
                       (535 + 90 * math.cos(ang), 650 + 90 * math.sin(ang))], E.AMB, 6)
        E.label(d, "CLIC", 760, 650, 64, E.AMB)


def scene(i, u, L, E, im, d):
    t = min(1.0, u / max(0.6, L * 0.8))
    if i == 0:  # in action from frame 0: shirt flap snapping closed
        shirt_front(E, d, u + 0.2)
    elif i == 1:  # two parts, separated
        yh = 560
        socket(E, d, REST)
        stud(E, d, yh)
        E.label(d, "BOTÓN CON CABEZA", CX, 300, 42, E.AMB)
        E.arrow(d, 700, 560, CX + HEAD_R + 15, 560, E.AMB, 8, 26)
        E.label(d, "BASE HUECA", CX, 1110, 42, E.COLD)
    elif i == 2:  # spring ring inside the socket
        socket(E, d, REST, ring_col=E.mix(RING, (255, 230, 160), 0.5 + 0.5 * math.sin(u * 6)))
        # top view of the split ring
        cx, cy = CX, 480
        E.circle(d, cx, cy, 130, outline=METAL_D, w=14)
        E.circle(d, cx, cy, 70, outline=RING, w=18)
        E.line(d, [(cx + 52, cy - 20), (cx + 88, cy - 20)], (24, 30, 46), 10)
        E.label(d, "VISTA DE ARRIBA", cx, 300, 36, E.MUTED)
        E.pill(d, "ARO DE RESORTE", CX, 1110, 40)
    elif i == 3:  # pressing: head pushes the ring open
        yh = 650 + (RING_Y - 650) * E.ease(t)
        assembly(E, d, yh)
        E.arrow(d, 860, 420, 860, 560, E.AMB, 12, 34)
        E.label(d, "PRESIONAS", 860, 360, 40, E.AMB)
        off = ring_offset(yh)
        if off > REST + 2:
            E.arrow(d, CX - off - 20, RING_Y, CX - off - 90, RING_Y, E.HOT, 8, 24)
            E.arrow(d, CX + off + 20, RING_Y, CX + off + 90, RING_Y, E.HOT, 8, 24)
            E.label(d, "SE ABRE", CX, 1110, 44, E.HOT)
    elif i == 4:  # head passes; ring closes behind it
        yh = RING_Y + (ENGAGED - RING_Y) * E.ease(t)
        assembly(E, d, yh)
        off = ring_offset(yh)
        if t > 0.6:
            E.arrow(d, CX - off - 90, RING_Y, CX - off - 22, RING_Y, E.COLD, 8, 24)
            E.arrow(d, CX + off + 90, RING_Y, CX + off + 22, RING_Y, E.COLD, 8, 24)
            E.label(d, "SE CIERRA DETRÁS", CX, 1110, 42, E.COLD)
    elif i == 5:  # the quick snap is the click
        yh = ENGAGED
        assembly(E, d, yh)
        k = (u * 2.0) % 1.0
        for a in range(10):
            ang = a * math.pi / 5
            r0, r1 = 230 + 60 * k, 280 + 60 * k
            E.line(d, [(CX + r0 * math.cos(ang), 860 + r0 * math.sin(ang)),
                       (CX + r1 * math.cos(ang), 860 + r1 * math.sin(ang))], E.AMB, 6)
        E.label(d, "CLIC", CX, 380, 90, E.AMB)
    elif i == 6:  # pulling hard opens the ring again
        yh = ENGAGED - (ENGAGED - 700) * E.ease(t)
        assembly(E, d, yh)
        E.arrow(d, 860, 560, 860, 400, E.AMB, 12, 34)
        E.label(d, "JALAS FUERTE", 820, 330, 40, E.AMB)
        off = ring_offset(yh)
        if off > REST + 2:
            E.arrow(d, CX - off - 20, RING_Y, CX - off - 90, RING_Y, E.HOT, 8, 24)
            E.arrow(d, CX + off + 20, RING_Y, CX + off + 90, RING_Y, E.HOT, 8, 24)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("click", s[0] + 0.5), ("pop", s[1] + 0.5), ("pop", s[2] + 0.6), ("whoosh", s[3] + 0.4, 0.6),
            ("click", s[4] + 1.0), ("click", s[5] + 0.3), ("whoosh", s[6] + 0.6, 0.6)]
