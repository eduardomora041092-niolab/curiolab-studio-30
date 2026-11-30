# Adaptación CurioLab (léase ANTES que SKILL.md; prevalece sobre él)
Origen: github.com/Jakeschincariol/youtube-agent-skill @ a2feb2104981a375ffd4f87ee04f4f5344ac43c6 (MIT). SKILL.md sin editar.
- Perfil de voz: `.claude/youtube/voice.md` de este repositorio (NO `~/.claude/youtube/voice.md`). No crear archivos fuera del repositorio.
- NO instalados y NO se ejecutan: `hookscore.py` (puntuador en inglés), `retention.py` (gancho = 30 s y «sano» < 25 %,
  umbrales de vídeo largo), `../yt-package/title.py`. No los descargues ni los recrees.
- Formato: Shorts de 25–33 s, 8 frases, una escena por frase, objeto en acción desde 0 s. El «primer tramo de 15 s» del
  skill se lee como 0–3 s (gancho) y 3–5 s. Duración estimada a ≈ 2,7 palabras/s (voz Kokoro es-419), no 150 ppm.
- Retención: solo con curvas reales exportadas de YouTube Studio; leer 0–3 s y 3–5 s; sin umbral «sano»; nunca usar
  TikTok como sustituto. Si faltan, decir exactamente qué curva/columna falta y dejar el resultado pendiente.
- yt-script: los ganchos se eligen con los criterios del RUNBOOK (¿…?, ≤ 12 palabras, tipo de gancho del brazo/regla
  vigente, mostrable desde 0 s), no con puntuación.
- Cualquier sugerencia editorial pasa por el experimento vigente de `pipeline/editorial.json`: un cambio a la vez, con
  ficha (dato que la respalda o HIPÓTESIS + métrica). Nada publica: el flujo de publicación es el del RUNBOOK.
