# Plan de instalación — yt-audit, yt-retention, yt-script (PREPARADO, NO INSTALADO)

Origen: github.com/Jakeschincariol/youtube-agent-skill, commit `a2feb2104981a375ffd4f87ee04f4f5344ac43c6` (2026-09-16), MIT.
Destino: solo este proyecto, `curiolab-studio-30/.claude/skills/` (no `~/.claude`, sin permisos globales).
Estado: **pendiente de aprobación explícita del dueño**. Hasta entonces se usan las instrucciones ya revisadas en chat.

## Qué se copiaría (verificado por SHA-256)
| Archivo de origen | SHA-256 | Se copia |
|---|---|---|
| skills/yt-audit/SKILL.md | a4d6583d9d8ef274bb589abd3c222330bcd5d731b1a05d921dd0d25b8b1ecb98 | sí |
| skills/yt-retention/SKILL.md | 2777dd1f8f9ea04174bf13c9dc0132be907fb3852380376db359bcf786ba4f8e | sí |
| skills/yt-script/SKILL.md | 23fe2c4c52b4dbdae03295d71a8bdede254a94b3d6b0da83b025e8b622020366 | sí |
| skills/yt-script/hooks.json | 76c47b4ad410a8856c9d27aa489d7c447b3ebe30a9024f03e2d59fefe267f5cb | sí (solo datos de referencia) |
| skills/yt-script/hookscore.py | 8205dca03de1d5d8e25614e7c0d8d40fd756a99b838320462195b342d5eb0545 | **no** (puntuador en inglés) |
| skills/yt-retention/retention.py | 2ed29f0bc24e7b65e9661a879692fe954b4f29e486ebf19f3c2c672e21b0a906 | **no** (gancho = 30 s y «sano» < 25 %: umbrales de vídeo largo) |

## Adaptación CurioLab (archivo `CURIOLAB.md` añadido junto a cada SKILL.md; los SKILL.md no se editan)
- Perfil de voz: `curiolab-studio-30/.claude/youtube/voice.md` (narrador sintético Kokoro es-419, sin cara, español latino
  neutro, 8 frases, cierre «Sígueme para…»), en lugar de `~/.claude/youtube/voice.md`.
- No ejecutar `hookscore.py`, `retention.py` ni `../yt-package/title.py` (no se instalan).
- Shorts ≤ 33 s: gancho = 0–3 s; lectura de retención en 0–3 s y 3–5 s, solo con curvas reales de YouTube Studio; sin
  umbral «sano»; nunca TikTok como sustituto. Duración estimada a ≈ 2,7 palabras/s (voz del proyecto), no 150 ppm.
- Cualquier cambio editorial que sugieran pasa por el experimento vigente (un cambio a la vez, ficha con dato o HIPÓTESIS).

## Paso de aprobación (lo que se ejecutaría tras el «sí» del dueño)
- Herramienta: shell de esta sesión (Bash).
- Acción: `git clone` de solo lectura del repositorio candidato, `git checkout a2feb21`, `sha256sum -c` de los 4 archivos de
  la tabla, copia de esos 4 archivos + `CURIOLAB.md` + `voice.md`, `git commit` y `git push` a `main` de curiolab-studio-30.
- Destino: `curiolab-studio-30/.claude/skills/{yt-audit,yt-retention,yt-script}/` y `curiolab-studio-30/.claude/youtube/voice.md`.
- Impacto: las sesiones que trabajen en este repositorio (incluida la producción programada) verán los tres skills. No se
  ejecuta código del paquete, no se instala nada con pip, no se toca `~/.claude` ni otros proyectos, sin costo.
  Reversible con `git revert` del commit.
