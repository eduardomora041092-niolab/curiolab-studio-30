"""Appends the season-2 calendar (ids 091-360, 2026-11-30 .. 2027-02-27, 3 per day) to calendar/calendar.json and
writes the hook-experiment arms into pipeline/editorial.json. Idempotent: refuses to run twice.
Slots and times are the season-1 ones verified in Buffer (09:00, 13:00, 18:00 America/New_York): slots 1-2 Mecanismo,
slot 3 Ciencia. Topic order is shuffled with a fixed seed so topics are assigned to arms at random (not by theme)."""
import datetime as dt, json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE); import season2_topics as T

CAL = f"{REPO}/calendar/calendar.json"; ED = f"{REPO}/pipeline/editorial.json"
START = dt.date(2026, 11, 30); DAYS = 90; FIRST = 91
PILOT_HOOKS = {"091": "¿Por qué el velcro se cierra con solo apretarlo?",
               "092": "¿Por qué la pantalla gira sola cuando pones el celular de lado?",
               "093": "¿Por qué el metal se siente más frío que la madera?"}
EXP_LAST_DAY = 10   # experiment "pregunta_situada": ids 091-120

METRICA = ("Primaria: TikTok proporción media vista (visionado medio / duración; NO es % que terminó) a ~72 h "
           "(captura más cercana dentro de 69-93 h), mediana brazo B - brazo A >= 2 pp con n >= 10 por brazo. "
           "Secundaria: YouTube vistas a ~72 h, B >= 90 % de A. FALTAN en Buffer: YouTube 'decidió ver' y "
           "'porcentaje medio visto' (requieren el export de YouTube Studio por vídeo).")
RESPALDO = ("T1 (a ~72 h): los 8 ganchos definitorios rindieron 31 % de proporción media vista en TikTok frente a 34 % "
            "del resto de ganchos-pregunta, y 804 frente a ~1.000 vistas en YouTube. Débil: n=8, solo vistas en YouTube, "
            "y los 5 peores de YouTube (047, 063, 067, 069, 073) NO eran definitorios.")
CONSTANTES = ("Se mantienen (no se prueban): objeto/fenómeno en acción desde 0 s [DATO: TikTok 25-27 % -> 34-35 % tras 019]; "
              "duración <= 33 s y gancho <= 12 palabras [DATO: regla R1 vigente]; sin pregunta en el texto [DATO: R2]; "
              "cierre 'Sígueme para…' de T1; título y texto de la publicación iguales en ambos brazos. Requisitos del dueño, no "
              "mejoras medidas: voz Kokoro es-419 (seseo) y léxico latino neutro (factor de confusión solo frente a T1).")

def arm(day, slot):
    if day == 1: return "B"            # the three pilots are situated questions
    if day > EXP_LAST_DAY: return None
    return "A" if (day + slot) % 2 == 1 else "B"

def main():
    cal = json.load(open(CAL))
    if any(r["id"] >= f"{FIRST:03d}" for r in cal): print("ya existe la temporada 2 en calendar.json"); sys.exit(1)
    rng = random.Random(2026)
    mec = T.MECANISMO[:2] + rng.sample(T.MECANISMO[2:], len(T.MECANISMO) - 2)
    cie = T.CIENCIA[:1] + rng.sample(T.CIENCIA[1:], len(T.CIENCIA) - 1)
    assert len(mec) == 2 * DAYS and len(cie) == DAYS and len(set(mec + cie)) == 3 * DAYS
    arms, n = {}, FIRST
    for d in range(1, DAYS + 1):
        for s in (1, 2, 3):
            vid = f"{n:03d}"; n += 1
            titulo = mec.pop(0) if s < 3 else cie.pop(0); a = arm(d, s)
            if a: arms[vid] = a
            tipo = {"A": "definitoria", "B": "situada", None: "regla vigente (editorial.json rules.hook_type)"}[a]
            row = {"id": vid, "dia": d, "fecha": (START + dt.timedelta(days=d - 1)).isoformat(), "slot": s,
                   "categoria": "Mecanismo" if s < 3 else "Ciencia", "titulo": titulo,
                   "gancho": PILOT_HOOKS.get(vid, f"(se escribe en producción: pregunta {tipo})"),
                   "concepto_visual": "Fotograma 0: el objeto o fenómeno del título YA en acción (moviéndose u ocurriendo); "
                                      "después, corte o zoom al mecanismo, una escena por frase.",
                   "duracion_objetivo": "25-33 s", "dificultad": "media", "estado": "PLANNED",
                   "youtube_url": "", "tiktok_url": "", "buffer_post_ids": "", "archivo": "", "notas": "",
                   "temporada": 2, "brazo": a or "regla_vigente", "tipo_gancho": tipo}
            if a:
                row["cambio"] = ("Experimento pregunta_situada — brazo " + a + ": " +
                                 ("CONTROL, pregunta definitoria («¿Cómo funciona X?» / «¿Qué es X?»)." if a == "A" else
                                  "TRATAMIENTO, pregunta situada (situación cotidiana + comportamiento visible; nunca «¿Cómo funciona X?»/«¿Qué es X?»)."))
                row["respaldo"] = RESPALDO; row["evidencia"] = "HIPÓTESIS (dato débil)"; row["metrica"] = METRICA
            else:
                row["cambio"] = ("Aplica la decisión de pregunta_situada (por defecto situada hasta decidir). Después, UN solo cambio "
                                 "nuevo cada vez, elegido con los datos y anotado en logs/editorial_log.md con su métrica.")
                row["respaldo"] = "Depende del resultado de 091-120 (decisión prevista ~2026-12-13, cuando 120 cumpla ~72 h)."
                row["evidencia"] = "HIPÓTESIS hasta la decisión"; row["metrica"] = METRICA
            row["constantes"] = CONSTANTES
            cal.append(row)
    json.dump(cal, open(CAL, "w"), ensure_ascii=False, indent=1)
    ed = json.load(open(ED))
    hist = ed.get("experiments_history") or []
    if ed.get("experiment"): hist.append(ed["experiment"])
    ed["experiments_history"] = hist
    ed["experiment"] = {"name": "pregunta_situada", "applies_from": "091", "freeze_until": "120", "arms": arms,
                        "change": "Primera frase hablada: pregunta situada (B) frente a pregunta definitoria (A). Todo lo demás igual.",
                        "baseline": "brazo A dentro de la misma temporada (mismas fechas, mismos horarios), no la temporada 1",
                        "metric": METRICA, "support": RESPALDO, "status": "HIPÓTESIS",
                        "decide_with": "python3 pipeline/daily.py compare-arms 72h",
                        "decision": None}
    ed.setdefault("rules", {})["hook_type"] = "situada"
    json.dump(ed, open(ED, "w"), ensure_ascii=False, indent=1)
    print(f"calendario: {sum(1 for r in cal if r.get('temporada') == 2)} filas T2; brazos A={sum(v=='A' for v in arms.values())} "
          f"B={sum(v=='B' for v in arms.values())}")

if __name__ == "__main__":
    main()
