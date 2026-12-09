# 123 — revisión visual
Escena 1 en acción desde 0 s: sí (fotograma 0,0 s del MP4 final: ráfagas de viento cruzando, el árbol ya se mece y vuelan hojas).
Gancho situado: sí («¿Por qué el viento mueve las hojas si nadie lo empuja?», 11 palabras; situación cotidiana + comportamiento visible). Regla vigente desde 121: situada.
Skills: yt-script (CURIOLAB.md) — gancho por criterios del RUNBOOK (¿…?, 11 palabras, situado, mostrable desde 0 s); 0–3 s árbol con hojas volando; 3–5 s Sol calentando suelo caliente/frío; sin hookscore.py.
(a) imágenes = frases (árbol meciéndose; Sol con más rayos sobre el suelo CALIENTE que sobre el FRÍO; partículas de aire subiendo con flechas «EL AIRE CALIENTE SUBE»; «B» sobre el lado caliente «MENOS PRESIÓN»; aire denso sobre el lado frío y «A» «MÁS PRESIÓN»; flecha de A a B junto al suelo con ráfagas «DE MÁS A MENOS PRESIÓN»; árbol y ráfagas «ESO ES EL VIENTO»; cierre);
(b) correcto según research.md: calentamiento desigual, el aire caliente sube y deja menor presión, el aire va de más a menos presión; no se dibuja Coriolis ni cifras;
(c) corregido tras la previsualización: en la escena 6 las letras A y B y la flecha estaban arriba en el cielo → bajadas junto al suelo (y=880) para que coincidan con las escenas 4–5; nada en y<260 ni y>1190;
(d) sin glifos vacíos.
Reglas: ≤33 s, gancho ≤12 palabras, léxico latino, voz es-419, R1–R3 congeladas por el experimento pregunta_situada.
QA: 1.er render 23,9 s → QA FAIL (duration_25_35s, < 25 s; EDITORIAL PASS). Corrección: frases 2, 4 y 7 alargadas («: unas zonas se calientan más», «una zona con menos presión», «el viento que mueve las hojas»). 2.º render 26,9 s, gancho y voz es-419 sin cambios, léxico latino, arm_ok (QA PASS, EDITORIAL PASS). Nota: el 1.er intento corrió en paralelo con 121 y su escritura en state.json se pisó, por lo que se repitió en serie antes de detectar el fallo de duración. final_sheet revisado.
