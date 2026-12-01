"""Video 098 — ¿Cómo atrapa estaciones una radio FM?  (Temporada 2 · experimento pregunta_situada · brazo A: pregunta definitoria)
Science: every station broadcasts a radio wave (the carrier) at its own frequency, the number shown on the dial. In FM
(frequency modulation) the sound does not change the height of the wave but its frequency: the wave is squeezed and
stretched slightly in step with the voice or music. The antenna picks up the waves of all stations at once. The tuner, a
resonant/selective circuit adjusted by the dial, lets only the chosen frequency through. The demodulator turns those
frequency changes back into an electrical audio signal, which is amplified and turned into sound by the speaker.
Sources: Tutorialspoint "How does an FM radio set work"; Tutorialspoint "Principles of communication: FM radio".
Not claimed: exact MHz band, frequency deviation, superheterodyne/intermediate frequency (simplified).
"""
import math

ID = "098"
TITLE = "¿Cómo atrapa estaciones una radio FM?"
SUBTITLE = "¿CÓMO FUNCIONA POR DENTRO?"
LANG = "es-419"
LINES = [
    "¿Cómo funciona una radio FM?",
    "Cada estación envía una onda de radio con su propia frecuencia.",
    "En FM, el sonido aprieta y estira un poco esa onda.",
    "La antena recibe a la vez las ondas de todas las estaciones.",
    "Al mover el dial, el sintonizador deja pasar solo una frecuencia.",
    "Otro circuito convierte esos apretones en una señal de sonido.",
    "Se amplifica, y la bocina la vuelve música o voz.",
    "Sígueme para descubrir cómo funcionan más cosas.",
]
KEYWORDS = {"radio", "fm", "estación", "onda", "frecuencia", "sonido", "aprieta", "estira", "antena", "estaciones",
            "dial", "sintonizador", "circuito", "señal", "amplifica", "bocina", "música", "voz"}

CASE = (200, 90, 60)
CASE_D = (150, 60, 40)
GRILL = (60, 40, 35)
C1 = (90, 170, 255)
C2 = (120, 220, 140)
C3 = (255, 120, 180)
NOTE = (255, 214, 90)


def radio(E, d, cx, cy, s=1.0, needle=0.5, u=0.0, playing=True):
    """Generic portable radio (no brand): case, speaker grill, dial with moving needle, antenna."""
    w, h = 560 * s, 340 * s
    x0, y0 = cx - w / 2, cy - h / 2
    E.line(d, [(x0 + w - 60 * s, y0), (x0 + w + 40 * s, y0 - 300 * s)], (190, 195, 205), int(8 * s) + 2)
    E.rrect(d, x0, y0, x0 + w, y0 + h, 40 * s, CASE)
    E.circle(d, x0 + 140 * s, cy + 10 * s, 110 * s, fill=GRILL)
    pulse = 1 + (0.06 * math.sin(u * 18) if playing else 0)
    E.circle(d, x0 + 140 * s, cy + 10 * s, 60 * s * pulse, fill=CASE_D)
    E.rrect(d, x0 + 280 * s, y0 + 70 * s, x0 + w - 40 * s, y0 + 160 * s, 10, (230, 225, 200))
    for k in range(9):
        xx = x0 + 300 * s + k * (w - 360 * s) / 8
        E.line(d, [(xx, y0 + 80 * s), (xx, y0 + 100 * s)], (80, 80, 80), 3)
    nx = x0 + 300 * s + needle * (w - 360 * s)
    E.line(d, [(nx, y0 + 75 * s), (nx, y0 + 155 * s)], E.HOT, 6)
    E.circle(d, x0 + w - 120 * s, y0 + 250 * s, 44 * s, fill=CASE_D)
    if playing:
        for k in range(3):
            f = (u * 0.8 + k / 3) % 1.0
            E.circle(d, x0 - 40 * s - 120 * s * f, cy - 60 * s - 120 * f, 14 * s, fill=NOTE)


def scene(i, u, L, E, im, d):
    if i == 0:  # in action from frame 0: needle already sweeping, waves already arriving, speaker pulsing
        needle = 0.5 + 0.4 * math.sin(u * 1.6)
        radio(E, d, 580, 860, needle=needle, u=u)
        for k, col in enumerate((C1, C2, C3)):
            E.wave(d, 120, 380 + k * 70, 860, 560 + k * 20, 70 + k * 30, 18, col, 5, phase=u * 8)
        E.label(d, "FM", 260, 1110, 60, color=E.AMB)
    elif i == 1:  # each station has its own frequency
        for k, (col, wl, name) in enumerate(((C1, 70, "ESTACIÓN 1"), (C2, 110, "ESTACIÓN 2"), (C3, 160, "ESTACIÓN 3"))):
            y = 440 + k * 250
            E.rrect(d, 100, y - 60, 180, y + 60, 10, (60, 66, 80))
            E.line(d, [(140, y - 60), (140, y - 120)], (190, 195, 205), 6)
            E.wave(d, 200, y, 980, y, wl, 40, col, 6, phase=u * 9)
            E.label(d, name, 600, y + 95, 34, color=col)
        E.label(d, "CADA UNA, SU FRECUENCIA", 540, 1150, 38, color=E.AMB)
    elif i == 2:  # sound squeezes and stretches the wave (FM)
        E.label(d, "SONIDO", 540, 360, 44, color=NOTE)
        pts = []
        for k in range(200):
            x = 100 + k * 4.4
            pts.append((x, 500 + 70 * math.sin(2 * math.pi * k / 200 * 2 - u * 3)))
        E.line(d, pts, NOTE, 6)
        # FM wave: instantaneous frequency follows the sound
        pts = []
        ph = 0.0
        for k in range(400):
            x = 100 + k * 2.2
            snd = math.sin(2 * math.pi * k / 400 * 2 - u * 3)
            ph += 2 * math.pi * (0.025 + 0.015 * snd)
            pts.append((x, 860 + 90 * math.sin(ph)))
        E.line(d, pts, C1, 6)
        E.label(d, "APRIETA", 330, 1040, 40, color=C1)
        E.label(d, "ESTIRA", 760, 1040, 40, color=C1)
        E.label(d, "ONDA FM", 540, 700, 40, color=E.WHITE)
    elif i == 3:  # antenna receives all stations at once
        E.line(d, [(540, 1060), (540, 520)], (190, 195, 205), 12)
        E.circle(d, 540, 510, 18, fill=(190, 195, 205))
        for k, col in enumerate((C1, C2, C3)):
            sx = 100 if k != 1 else 980
            E.wave(d, sx, 380 + k * 160, 540 + (-30 if sx < 540 else 30), 600 + k * 120, 60 + k * 40, 16, col, 5, phase=u * 9)
        E.label(d, "TODAS A LA VEZ", 540, 1130, 46, color=E.AMB)
    elif i == 4:  # moving the dial: tuner lets only one frequency through
        p = E.ease(min(1.0, u / max(0.8, L * 0.6)))
        E.rrect(d, 380, 520, 700, 920, 24, (40, 54, 84))
        E.label(d, "SINTONIZADOR", 540, 720, 34, color=E.WHITE)
        for k, col in enumerate((C1, C2, C3)):
            E.wave(d, 80, 600 + k * 120, 370, 600 + k * 120, 50 + k * 30, 14, col, 4, phase=u * 9, head=False)
        E.wave(d, 710, 720, 1000, 720, 80, 22, C2, 6, phase=u * 9)
        E.rrect(d, 300, 1020, 780, 1060, 20, (230, 225, 200))
        E.line(d, [(330 + 420 * p * 0.5 + 100, 1000), (330 + 420 * p * 0.5 + 100, 1080)], E.HOT, 8)
        E.label(d, "SOLO UNA", 860, 620, 40, color=C2)
        E.label(d, "DIAL", 540, 1130, 36, color=E.WHITE)
    elif i == 5:  # demodulator: frequency changes back into a sound signal
        pts = []
        ph = 0.0
        for k in range(160):
            x = 80 + k * 2.2
            snd = math.sin(2 * math.pi * k / 160 - u * 3)
            ph += 2 * math.pi * (0.06 + 0.035 * snd)
            pts.append((x, 720 + 60 * math.sin(ph)))
        E.line(d, pts, C2, 5)
        E.rrect(d, 450, 600, 640, 840, 20, (40, 54, 84))
        E.label(d, "CIRCUITO", 545, 720, 30, color=E.WHITE)
        pts = [(660 + k * 2, 720 + 70 * math.sin(2 * math.pi * k / 160 - u * 3)) for k in range(160)]
        E.line(d, pts, NOTE, 6)
        E.label(d, "APRETONES", 255, 560, 36, color=C2)
        E.label(d, "SEÑAL DE SONIDO", 820, 960, 36, color=NOTE)
    elif i == 6:  # amplified; the speaker turns it into music or voice
        E.rrect(d, 120, 640, 360, 820, 20, (40, 54, 84))
        E.label(d, "AMPLIFICA", 240, 900, 34, color=E.WHITE)
        pts = [(140 + k * 1.3, 730 + 30 * math.sin(k / 10 - u * 6)) for k in range(160)]
        E.line(d, pts, NOTE, 4)
        E.arrow(d, 380, 730, 520, 730, E.AMB, 8, 26)
        pulse = 1 + 0.08 * math.sin(u * 18)
        E.poly(d, [(560, 660), (620, 660), (720, 560), (720, 900), (620, 800), (560, 800)], fill=(160, 170, 190))
        for k in range(3):
            f = (u * 0.9 + k / 3) % 1.0
            r = 60 + 220 * f
            E.circle(d, 720, 730, r * pulse, outline=NOTE, w=5)
        E.label(d, "BOCINA", 640, 1000, 40, color=E.WHITE)
    else:
        E.outro(d, u, "SÍGUEME")


def sfx(segs):
    s = [x["start"] for x in segs]
    return [("whoosh", s[0] + 0.3, 0.7), ("click", s[1] + 0.6), ("whoosh", s[2] + 0.5, 0.6), ("pop", s[3] + 0.5),
            ("click", s[4] + 0.6), ("zip", s[5] + 0.5, 0.5), ("pop", s[6] + 0.6)]
