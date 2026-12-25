# CurioLab Studio 30 — RUNBOOK de la ejecución diaria

Lo ejecuta una sesión programada de Claude en la nube tres veces al día (06:37, 13:37 y 18:37, America/New_York),
siempre después de una hora de publicación (09:00, 13:00, 18:00) para verificarla. Todas las ejecuciones siguen el
mismo RUNBOOK; producen solo lo que falte y programan solo lo que quepa en la cola. Todo es idempotente: repetir la
ejecución nunca debe crear publicaciones duplicadas.

## PRIORIDAD ABSOLUTA — transición 3D (autorización Eduardo 25-dic-2026)

La instrucción posterior sustituye todos los calendarios, colas y órdenes de producción antiguas; no se eliminan archivos ni publicaciones públicas. `pipeline/config.json → transition_3d.enabled` es el bloqueo permanente del catálogo anterior.
- Si enabled=true, **no crear, mover, publicar, renderizar ni alojar ningún vídeo 091–360 del calendario antiguo**. No usar Buffer para YouTube, no rellenar huecos antiguos, no reactivar retenciones, no regenerar. No gastar créditos ni generar material nuevo en esta fase.
- Antes de seguir el paso 0 o producir, leer la configuración; si transición activa, usar una ejecución de solo lectura: verificación de posts existentes y métricas (sin borrar ni alterar publicaciones), reportar que el catálogo está archivado y tomar nota de cualquier cancelación o publicación observada. No intentar publicar por ningún conector en esta fase. El operador Nio programa siete piezas 3D ya aprobadas, una por plataforma al día, con IDs/fechas verificados; consulta el registro `pipeline/profe_curi_e_batch_20261225.json`. No asumir que la propuesta es una cola ya creada.
- Mantener acceso a todo el historial y medios existentes. Los borradores y publicaciones anteriores no aprobados quedan fuera del plan. El archivo `pipeline/legacy_backlog_20261225.json` conserva la foto del estado observado en el repo al momento de autorización, NO confirma cancelación real ni publicación posterior.
- Desde ahora preparar únicamente fichas editoriales de temas nuevos, máximo siete propuestas semanales, sin generar vídeos: revisar historial íntegro y los siete activos elegidos para evitar duplicados o variaciones superficiales; para cada propuesta incluir tema, pregunta situada, mecanismo verificable, dos fuentes fiables, esquema de objeto 3D y gestos de Profe Curi E, revisión de física/escenas, zona segura, hipótesis de retención y métrica de evaluación. Leer `template/profe_curi/README.md`, `.claude/skills/yt-script/CURIOLAB.md`, `.claude/skills/yt-audit/CURIOLAB.md`, `.claude/skills/yt-retention/CURIOLAB.md`. Investigar y contrastar fuentes sin usar créditos. Si faltan fuentes o ya existe el tema, descartar dicha propuesta. Entregar propuestas como borrador editorial, no anexarlas al catálogo antiguo. No render ni voz ni vídeo ni subida sin una autorización posterior y explícita. Nunca volver al formato/plazos antiguos.

## Alcance y prohibiciones
- Proyecto exclusivo: CurioLab Studio 30. Organización de Buffer `6ad737f3bb7377f2534a518d`.
  Canales: YouTube `6ad73b1a778b240e2f677dbf` y TikTok `6ad739bd778b240e2f677654`.
- PROHIBIDO: usar Metricool; tocar NIO LAB u otras marcas; editar o borrar publicaciones existentes;
  activar planes o funciones de pago; usar créditos de vidIQ para generar audio o vídeo; publicar fuera
  del calendario; publicar dos veces el mismo vídeo en un mismo canal.
- Ventana activa: **Temporada 2** (America/New_York), vídeos 091–360, tope duro de 270 (`pipeline/config.json` → `season`).
  **Producción y TikTok: 2026-11-30 → 2027-02-27 18:00** (3/día). **YouTube: 2026-11-30 → 2027-04-14 09:00** (2/día;
  extensión autorizada por Eduardo el 2026-12-01 para publicar los 270, `config.json` → `youtube_extension`).
  Las fechas salen de `python3 pipeline/daily.py season-end` (catálogo + cupos), no se escriben a mano.
  Del 2027-02-28 al 2027-04-14 no se produce nada: solo se concilia, se mide y se programa YouTube.
  La temporada 1 (001–090, 2026-10-20 a 2026-11-18) está cerrada: no se toca.

## Ruta vigente YouTube Studio nativo (aprobación explícita 2026-12-24)
- Eduardo autorizó «Sí, migrar y corregir CurioLab»: migrar 130–168 en lotes de máximo dos estrenos diarios y continuar exclusivamente por YouTube Studio; Buffer automatiza SOLO TikTok. La regla histórica de Buffer que sigue debajo NO autoriza crear ningún YouTube. Conserva `pipeline/yt_hold.json` intacto; ya no se pide borrarlo. `config.json → youtube_studio.enabled` bloquea todo create/record de YouTube por Buffer, incluso si alguien retira el hold.
- Las lecturas de Buffer siguen incluidas para conservar evidencia y detectar duplicados, errores o publicaciones antiguas; un post con fuente `youtube_studio` no se sustituye por errores/IDs de Buffer. No editar ni borrar los posts existentes. La producción y los horarios de TikTok no cambian.
- `python3 pipeline/daily.py studio-plan`: lista propuesta (NO evidencia de Studio ni autorización para subir sin conciliar). Los 39 vídeos iniciales 130–168 ya producidos; después se usa el mismo circuito para los siguientes. Máximo estrenos 2/día NY, desde el 25-dic, a las 09:00 y 13:00 cuando estén libres, respetando el orden y nunca antes de la fecha de calendario original. Si un lote no se puede subir, dejar pendiente; no intentar otro método para evadir límites de YouTube. La fecha de fin histórica del calendario no es una promesa de publicación; después de esa fecha se continúa en fase YouTube hasta confirmar las publicaciones, sin producción adicional.
- El operador con sesión de Studio verifica el canal **UCZUR4lHvbewJMwZYoeEHUww**, título exacto del catálogo, archivos originales aprobados por QA y ausencia de copias existentes en Studio/Buffer. Debe confirmar todos los horarios del día (incluidos vídeos ajenos al catálogo). Un conflicto o una subida incierta implica detenerse y buscar el ID existente; nunca reintentar a ciegas. Claude no tiene conector de Studio verificado: si no tiene acceso nativo no debe hacer la subida ni simularla; informa «YouTube Studio: pendiente de operador» y sigue con TikTok.
- Para registrar el resultado real, prepara un archivo JSON con una lista de observaciones después de consultar Studio. Campos exactos: `id` (catálogo), `youtube_id` (ID real de 11 caracteres), `channel_id`, `title` (título exacto), `source: "YouTube Studio"`, `verified_at` (ISO con zona), `status: "scheduled"` si Studio confirma Programado y `scheduled_at` (ISO con zona), o `status: "sent"` SOLO si Studio confirma Público. Para Público agrega `published_at` si conoces hora exacta o `published_date` si solo conoces fecha. No inventar hora si no aparece. Si la fecha programada vence, no se cambia a Público por calendario: verificar el mismo ID de Studio. Los IDs nativos existentes anteriores a 130 solo se pueden conciliar con el mismo ID.
- Ejecuta `python3 pipeline/daily.py studio-record ARCHIVO.json` con candado propio de la ejecución, o en un commit no concurrente tras comprobar que no exista candado de otra ejecución. El importador valida todo antes de escribir, conserva la evidencia del operador byte por byte bajo `evidence/youtube_studio/`, protege contra IDs duplicados y no modifica TikTok. El JSON documenta una observación humana/operativa; NO es una respuesta de API. Archiva también las capturas reales de Studio cuando las tengas. Una fecha pasada por sí sola no es evidencia. Después, revisa `studio-plan` y guarda cambios mediante commit/push con protección contra concurrencia.
- Métricas semanales de YouTube: el dato Buffer es cobertura parcial desde la migración. No declarar total de canal a partir de Buffer. Usar export real YouTube Studio con período exacto; si falta, indicar FALTANTE. No sustituir métricas de YouTube por TikTok. En cierre de ejecución, distinguir «Buffer/TikTok COMPLETO» de «YouTube Studio: nº pendientes, nº programados sin verificar, nº confirmados públicos»; no equiparar la finalización de Buffer con la de YouTube.
- Pruebas locales: `python3 pipeline/test_studio_direct.py .` (fixtures ficticios, nunca evidencia de producción).

## Formato editorial Profe Curi E — aprobado 24-dic-2026
- Eduardo aprobó el piloto E: personaje original recurrente, demostración de mecanismos en 3D, señala y mira la pieza al explicarla, subtítulos debajo de las manos. Desde el nuevo vídeo **169** en adelante; NO editar ni regenerar los vídeos 001–168 ya producidos, ni cambiar la cola.
- Lee `template/profe_curi/README.md` antes de redactar un spec nuevo. El compositor visual reutilizable se activa tanto en preview como en render; exige `VISUAL_FORMAT = "profe-curi-e"` y `GESTURES` con referencias reales del objeto. Nunca sustituye una vista plana por volumen automáticamente: construye geometría en perspectiva, iluminación y corte interior en cada nuevo spec. No uses la versión D, animación de mandíbula o lipsync deformado.
- Verificar visualmente las manos, orientación de ojos y dedo en cada gesto, mecanismo 3D anatómico/mecánico correcto, objeto reconocible desde el primer fotograma y subtítulos dentro de la zona segura antes de alojar. En `visual_review.md` registrar «Formato E: sí», «3D: [qué muestra]», «Gestos: [frases y pieza]», «subtítulos/manos: PASS»; si no cumple, no alojar ni publicar. Mantener guion, voz, calendario y plataformas según reglas vigentes, sin gastos adicionales.
- Hipótesis de mejora visual, no resultado de métricas. Comparar por edad y plataforma desde 169, mantener el seguimiento semanal y no introducir otro cambio editorial hasta evaluar esta hipótesis.

## Temporada 2 — reglas adicionales (autorización del dueño del 2026-11-29, ver DEPENDENCIAS.md)
- **Voz latino neutra:** cada `template/videos/vNNN.py` desde 091 declara `LANG = "es-419"` (Kokoro con fonética
  latinoamericana, seseo). Con `"es"` sonaba como en España (θ). El QA editorial falla si falta.
- **Léxico latino neutro:** el QA rechaza términos de uso de España (`SPAIN_ONLY` en queue_editorial.py: muelle→resorte,
  móvil→celular, coche→auto, ordenador→computadora, grifo→llave del agua, gafas→lentes, vosotros…).
- **Experimento `pregunta_situada` (091–120), UN solo cambio:** `status` da para cada vídeo `brazo` y `tipo_gancho`.
  - Brazo **A** (control): la primera frase es una pregunta **definitoria** que empieza por «¿Cómo funciona…?», «¿Qué es…?»,
    «¿Qué son…?», «¿Qué hace…?», «¿Para qué sirve…?» o «¿Cómo se hace…?».
  - Brazo **B** (tratamiento): pregunta **situada**: una situación cotidiana que el espectador vivió + el comportamiento
    visible («¿Por qué el metal se siente más frío que la madera?»); nunca con esos comienzos definitorios.
  - Todo lo demás es idéntico en ambos brazos: acción desde 0 s, ≤ 33 s, gancho ≤ 12 palabras, cierre «Sígueme para…» de
    T1, título y texto de la publicación (en T2 el texto ya no lleva el gancho). El QA comprueba el brazo (`arm_ok`).
  - En `visual_review.md` añade `Gancho situado: sí` (B) o `Gancho definitorio: sí` (A).
  - Cada ficha del calendario trae `cambio`, `respaldo`, `evidencia` (DATO / HIPÓTESIS) y `metrica`: respétalas.
- **Decisión del experimento:** en cada ejecución, `python3 pipeline/daily.py compare-arms 72h`. Cuando `decision` deje de
  ser null (≥ 10 vídeos por brazo medidos en TikTok a ~72 h, previsto ~2026-12-13): escribe en `pipeline/editorial.json`
  `experiment.decision` (con la salida completa) y `rules.hook_type` = "situada" si la decisión es "B"; si es
  "sin diferencia", deja "situada" y márcalo como HIPÓTESIS no confirmada. Anótalo en `logs/editorial_log.md`.
  Desde 121 se usa `rules.hook_type`. El resultado registrado del 10-dic es «sin diferencia», y la regla situada sigue como HIPÓTESIS, no confirmada. `daily.py editorial` conserva la clave y la decisión existente al recalcular, sin reabrirla. Un cambio editorial NUEVO solo se introduce después de esa decisión, de uno en uno,
  con su ficha (dato que lo respalda o HIPÓTESIS + métrica) en editorial_log.md; nunca dos a la vez.
- **Métricas de YouTube que faltan:** Buffer no da «decidió ver» ni «porcentaje medio visto»; anótalo así en cada
  informe. No uses TikTok como sustituto de esas métricas de YouTube.
- **Máximo operativo de YouTube: 2 Shorts/día (decisión del dueño, 2026-11-30).** Buffer rechaza el 3.º Short de YouTube
  del día («Limit reached: … maximum number of posts YouTube allows in a day (2)»). Desde 091 (`config.json` →
  `youtube_daily`): **TikTok** mantiene 3/día en su hora de calendario (09:00, 13:00, 18:00); **YouTube** sigue su propia
  secuencia en orden de calendario, 2/día a las 09:00 y 13:00 (091–092 el 30-nov, 093–094 el 1-dic, 095–096 el 2-dic…),
  calculada por `daily.platform_due()`. El plan nunca propone un 3.º YouTube en un día que ya tenga 2 vivos en Buffer
  (queda en `waiting` con «cupo diario de YouTube (2) ya ocupado el …»). YouTube va por detrás de TikTok y termina el
  **2027-04-14 09:00** (vídeo 360): la temporada sigue activa hasta entonces (extensión del 2026-12-01; el piloto 3D de 116 ocupa el turno de YouTube del 2026-12-16 09:00 y desplaza una posición a 123–360, `config.json` → `youtube_daily.extra_slots`).
  La publicación del piloto (asset `CurioLab_116_3D.mp4`) no es un vídeo del calendario: la producción no la crea, no la edita y no la concilia; solo cuenta como ocupada en la cola y en el cupo de ese día. Las publicaciones
  ya confirmadas en Buffer conservan su `dueAt` (coinciden con `platform_due`; lo comprueba `test_season_ext.py`).
  La columna `youtube_publica_NY`/`tiktok_publica_NY` del calendario T2 (export) muestra la hora de cada plataforma.
- **Cola diferida de YouTube (autorización de Eduardo, 2026-12-15: «Aplicar cola diferida en YouTube»; `config.json` →
  `youtube_daily.deferred_queue`, desde 122).** Buffer cuenta los YouTube en **24 h MÓVILES**, no por día natural: los
  `shareNow` de recuperación hacían fallar las 09:00/13:00 del día siguiente (113, 115–122). Desde ahora:
  - YouTube **nunca** usa `shareNow` (tampoco para recuperar fallos). `queue` asigna a cada YouTube pendiente, en orden
    de calendario, el primer hueco de 15 min entre 09:00 y 20:00 ET, ≥ su `platform_due` y ≥ ahora+60 min, tal que
    cualesquiera 3 YouTube consecutivos (enviados en `sentAt` reales; programados y reservados —piloto incluido— en
    `[dueAt, dueAt+15 min]`) disten ≥ 24 h 15 min. TikTok no cambia.
  - **Prueba en seco:** `queue` avisa `COLISIÓN YT [...]` si los posts ya programados violan la ventana, y
    `python3 pipeline/daily.py yt-dryrun <dir> [POST_ID [AAAA-MM-DDTHH:MM …]]` da colisiones, candidatos y primer hueco
    seguro sin escribir nada. Un post ya confirmado solo se mueve con autorización expresa del dueño (como el 123 el 15-dic).
  - **Duplicados:** solo por conciliación (un vídeo con post vivo o enviado en el canal nunca se recrea); no se borra nada.
  - **Datos ausentes o nuevo rechazo:** si falta `sentAt`/`dueAt` de algún YouTube, o un `create_post` de YouTube falla,
    no se escribe YouTube: queda diferido. El fallo deja `pipeline/yt_hold.json` y, mientras exista, YouTube queda en
    `waiting` («retenido tras rechazo de Buffer»); solo lo levanta el dueño (o una ejecución con su autorización).
  - Pruebas: `python3 pipeline/test_yt_deferred.py .`
- **Cada plataforma se procesa por separado.** Si un `create_post` falla (p. ej. ese límite), `record … - failed "<mensaje>"`
  detiene SOLO esa plataforma en este plan; `create-next` sigue ofreciendo la otra. Al final `create-next` responde `STOP`
  con los fallidos y su motivo (etapa scheduling FAIL), y en la confirmación cada publicación prevista que no esté en
  Buffer queda en `pending` con su motivo (confirm FAIL) → la ejecución es PARCIAL (❌). Nunca cambies fecha, hora ni
  modo para esquivar un rechazo.

## 0. Preparación
1. `git clone --depth 1 --single-branch -b main https://github.com/eduardomora041092-niolab/curiolab-studio-30 curiolab && cd curiolab`.
   Si existe la herramienta `add_repo`, úsala antes con owner `eduardomora041092-niolab`, repo `curiolab-studio-30`
   y access "push". Comprueba la escritura con `git push --dry-run origin main`. Si falla, anota el error exacto:
   sin push no se pueden alojar vídeos nuevos (paso 5e), pero sí publicar los que ya tengan `media_url`.
2. `./setup.sh`: instala SOLO las dependencias de `requirements.txt` (PyPI, versión y hash SHA-256 fijados, `--require-hashes`) y los modelos
   Kokoro v1.0 del release oficial, comprobando su SHA-256. Está autorizado por el dueño; ver `DEPENDENCIAS.md`.
   Si el control de seguridad lo deniega o falla, NO lo intentes de otra forma: registra el motivo exacto con
   `daily.py log ERROR`, sáltate la producción (5a–5e), sigue con la publicación de lo ya alojado y termina con ❌.

## 0b. Bloqueo de ejecución
`python3 pipeline/daily.py lock acquire`. Si devuelve `BUSY`, hay otra ejecución en curso: termina sin
hacer nada, con el mensaje "⏸ CurioLab: otra ejecución en curso" (no liberes nada: el candado no es tuyo).
Cómo funciona: el candado es `pipeline/lock.json` en `main` (commit + push). `acquire` guarda un token aleatorio en el
candado y una copia en `.git/curiolab_lock_token` de este clon (nunca se sube). `lock check` responde `OWNER`,
`NOT_OWNER` o `NONE` comparando con el candado remoto; `lock release` solo borra el candado si el token es el de
esta ejecución, y exige que todo lo demás ya esté commiteado y subido. Un candado de más de 2 h se considera
caducado y la siguiente ejecución lo retoma (queda un WARN en `run_log.csv`). La liberación se hace al FINAL del
paso 7 (después del push y de comprobar la copia en Drive), también si la ejecución falla; ver 7.

## 1. Guarda de fechas
`python3 pipeline/daily.py guard`
`guard --detail` da además `phase`: `production` (hasta el 2027-02-27) o `youtube-only` (2027-02-28 → 2027-04-14: no hay
nada que producir; `status` solo lista vídeos ya producidos a los que les falta YouTube).
- `ENDED` (con ruta Studio, solo al confirmar los 270 vídeos de T2 publicados en ambos canales; en modo histórico también al pasar el cierre indicado por `season-end`): haz antes los pasos 2 y 3 (conciliación y métricas finales), desactiva la tarea programada
  "CurioLab — producción diaria" con `update_trigger` (enabled=false), registra `daily.py log INFO "experimento finalizado"`, exporta, haz push, ejecuta `lock release` y termina con
  el mensaje "✅ CurioLab: experimento finalizado".
- `WAITING`: no hagas nada más que `lock release` y termina.
- `ACTIVE`: continúa.

## 2. Instantánea de Buffer y conciliación (verifica lo publicado)
**Desde el 2026-10-29 el conector de Buffer NO tiene `execute_query`.** Herramientas verificadas: `get_account`,
`list_channels`, `get_channel`, `list_posts`, `get_post`, `create_post`, `edit_post`, `delete_post`, ideas, plantillas y
`get_aggregated_post_metrics`. La instantánea se hace con llamadas de solo lectura a esas herramientas:
- `get_account` → `organizations[].limits.scheduledPosts` y `currentTime` (reloj de Buffer, con zona): prueba de frescura.
- `list_posts` (máx. 100 por página, `pageInfo.hasNextPage`/`endCursor`) → id, estado, `dueAt`, `sentAt`, canal, error y
  título/duración del vídeo. **No** devuelve `externalLink`: el enlace público solo sale de `get_post`.
- **Ninguna herramienta expone el límite diario por canal** (`dailyPostingLimits` del GraphQL anterior). Si Buffer
  rechaza un `create_post` por ese límite, se registra `failed` y el plan se detiene (paso 6.2).
1. `python3 pipeline/daily.py snapshot-query reconcile` → imprime `request_id`, `dir` y `calls`: la lista EXACTA de llamadas
   (herramienta y argumentos) y el archivo de cada una. Haz las llamadas en ese orden (`get_account` la última) y guarda
   con Write la salida COMPLETA de cada herramienta, sin editar ni recortar (incluido el objeto `rateLimit` final), en
   `dir/<archivo>`. Si una lista trae `hasNextPage: true`, repite la misma llamada con `after` = `endCursor` y guárdala
   como `<nombre>.p2.json` (`.p3.json`, …). Nunca reconstruyas, combines ni completes a mano una respuesta, ni reutilices
   archivos de otra petición.
   Enlaces: `python3 pipeline/daily.py snapshot-links <dir>` → lista las llamadas `get_post` necesarias (posts `sent` sin
   enlace en `state.json`); guarda cada salida completa en el archivo que indica (`dir/link_<id>.json`).
2. `python3 pipeline/daily.py queue <dir>` → valida cada archivo (claves, organización, que cada post cumpla el filtro de
   su llamada, páginas completas y sin repetidos, `currentTime` posterior a la petición y como mucho 10 min después),
   lo archiva byte a byte en `evidence/buffer/<carpeta>/` (con SHA-256 en `evidence/buffer/index.csv`), concilia `state.json` con Buffer (estado
   real, `externalLink` público, PUBLISHED cuando ambos canales están en `sent`), calcula la capacidad y escribe
   `pipeline/queue_plan.json`. Este plan es solo informativo (`for_create: false`): `create-next` lo rechaza.
   Si falta un archivo o una página, responde `REFUSED: instantánea incompleta: …` diciendo exactamente qué llamada
   falta: hazla y repite (o empieza con una petición nueva si han pasado más de 10 min). Ese rechazo queda como etapa
   `reconcile BLOCKED`.
   Registra solo; no crees nada todavía. Avisos que imprime:
   - `RETRASO`: un post sigue `scheduled` 45 min después de su hora → repórtalo en el mensaje final (no lo edites).
   - `SIN ENLACE`: `sent` sin enlace público (falta `get_post`, o Buffer aún no lo da) → se reintenta en la siguiente ejecución.
   - `DUPLICADO`: dos posts vivos del mismo vídeo y canal → ❌ en el mensaje final; no borres nada.
   - `blocked`: un post falló dos veces → ❌; no se vuelve a crear.

## 3. Métricas y ajuste editorial (antes de producir)
1. `python3 pipeline/daily.py metrics-due <dir>` (la carpeta del paso 2) → lista de posts a capturar ahora: la primera captura dentro
   de la franja ~24 h (21–45 h desde `sentAt`), la primera dentro de ~72 h (69–93 h) y, si no, una al día a partir de
   21 h. Cada elemento trae `video_id` como texto de 3 cifras (p. ej. "008"). Para cada uno llama a `get_post` con
   `includeMetrics: true`, guarda `[{video_id, platform, post_id, metrics:[{type,value}]}]` (copiando `video_id`,
   `platform` y `post_id` tal cual de metrics-due) en `/tmp/m.json` y ejecuta `python3 pipeline/daily.py metrics /tmp/m.json`.
   `metrics` valida todas las filas antes de escribir: si alguna tiene un `video_id`, plataforma o `post_id` no válidos,
   no escribe nada y sale con código 2 (corrige el archivo; no edites `metrics.csv` a mano).
   Comparación a igual antigüedad: `python3 pipeline/daily.py compare 24h` y `compare 72h`.
2. `python3 pipeline/daily.py editorial` → recalcula `pipeline/editorial.json` con reglas deterministas (R1 retención →
   duración máxima y longitud del gancho; R2 sin comentarios → pregunta en el texto; R3 categoría con menos visionado →
   gancho más concreto) y, si algo cambia, lo anota con datos y motivo en `logs/editorial_log.md`. Las reglas se
   aplican desde el siguiente vídeo sin guion (`applies_from`), nunca retroactivamente. Tras 6 vídeos con la regla R1
   se compara la retención antes/después y, si no mejora al menos 3 puntos, se revierte sola.

## 3b. Skills de YouTube del proyecto (obligatorio)
Están en `.claude/skills/` de este repositorio (yt-audit, yt-retention, yt-script; commit d51c86a, solo SKILL.md y
hooks.json de youtube-agent-skill@a2feb21). Una sesión programada que clona el repositorio en una subcarpeta puede no
cargarlos sola: **léelos con la herramienta Read** en los pasos indicados, siempre primero su `CURIOLAB.md` (prevalece) y
`.claude/youtube/voice.md`. Nunca descargues ni ejecutes hookscore.py, retention.py ni title.py, ni uses umbrales de vídeo largo.
- **yt-script** → en el paso 5b, antes de escribir cada guion nuevo.
- **yt-retention** y **yt-audit** → en el seguimiento semanal (3c).
Deja constancia: en `evidence/NNN/visual_review.md` la línea `Skills: yt-script (CURIOLAB.md) — <qué aplicaste>`; en el
informe semanal, qué dijo cada skill. Sin esa línea, la vigilancia lo marca como FALLO.

## 3c. Seguimiento semanal (lunes, primera ejecución que lo encuentre pendiente)
1. `python3 pipeline/daily.py weekly --check` → `DUE <lunes>` o `DONE <lunes>`. Si es `DONE`, salta a 4.
2. Fuentes de YouTube (solo con accesos existentes; nunca métricas de TikTok como sustituto):
   - Vistas: Buffer (`metrics.csv`, ya capturado en el paso 3).
   - Suscriptores ganados, porcentaje medio visto y porcentaje que decidió ver: SOLO YouTube Studio/Analytics.
     `vidiq_user_channels` (0 créditos). Si el canal de CurioLab aparece y `config.json` → `weekly_metrics.vidiq_credits_authorized`
     es `true`: `vidiq_channel_analytics` (channelId del canal, startDate = lunes, endDate = domingo, metrics `views`,
     `subscribersGained`, `averageViewPercentage`, `filters` `creatorContentType==shorts`) y `vidiq_channel_analytics_extended`
     report `shorts_stayed_to_watch` (startDate = lunes, endDate = lunes siguiente). Guarda las respuestas COMPLETAS en
     `metrics/youtube_studio/<lunes>.raw.json` y los totales en `metrics/youtube_studio/<lunes>.json` con
     `{"source": "...", "retrieved_at": "...", "channel": {"views": n, "subscribersGained": n, "averageViewPercentage": n, "stayedToWatchPct": n}}`
     copiando los valores tal cual (null si no vienen; nunca calcules «decidió ver» a partir de otros campos).
     Si el canal no aparece, o los créditos no están autorizados, o el informe pide la extensión del navegador, NO
     lo intentes de otra forma: esas métricas quedan FALTANTE con el motivo exacto.
3. `python3 pipeline/daily.py weekly` → escribe `logs/weekly/<lunes>.md` y `logs/weekly_metrics.csv`.
4. Lee yt-retention y yt-audit (3b) y añade a `logs/weekly/<lunes>.md` como máximo UNA propuesta para cada eje —
   guion, tema, primeros segundos — con su ficha (DATO que la respalda o HIPÓTESIS + métrica de éxito + vídeos donde se
   probaría). Mientras haya un experimento abierto en `editorial.json` (hoy `pregunta_situada`, decisión prevista ~2026-12-13),
   las propuestas quedan **en cola** y no se aplican. Después, se aplica solo la primera de la cola, de una en una, con
   su entrada en `logs/editorial_log.md` y `applies_from`, como cualquier cambio editorial.
5. Copia el resumen semanal al `CurioLab_run_…txt` de Drive de esa ejecución.

## 4. Lista de trabajo
`python3 pipeline/daily.py status` → vídeos con fecha ≤ MAÑANA a los que les falta alguna plataforma, más
`editorial_rules` y `editorial_reasons`, que son obligatorias para los guiones nuevos.
Si el mensaje de la ejecución pide adelantar la producción, usa `status --through AAAA-MM-DD`. Los vídeos
futuros se programan para su hora con `customScheduled`; nunca se publican antes.
Procésalos del más antiguo al más reciente. `status` limita a 3 los vídeos NUEVOS (sin guion) por ejecución:
se produce como mucho un día de calendario por ejecución, y cada ID se publica una sola vez por canal.

## 5. Por cada vídeo pendiente
### 5a. Investigación (solo si `needs` contiene `spec`)
Verifica el mecanismo o fenómeno con 1–2 búsquedas web y guarda `evidence/NNN/research.md` con: los hechos
que vas a afirmar, las fuentes (URL) y lo que decidiste NO afirmar por dudoso. No uses créditos de vidIQ.

### 5b. Guion y escenas
Crea `template/videos/vNNN.py` siguiendo el formato de `v002.py`–`v012.py`:
- Docstring con la **ficha científica**: el mecanismo o fenómeno explicado en 3–6 frases. Solo
  conocimiento consolidado de libro de texto. Sin cifras salvo que sean seguras; si dudas, generaliza.
- `LINES`: 8 frases en español, una escena por frase, la última "Sígueme para…". Gancho en la primera frase.
  Respeta `editorial_rules`: vídeo final ≤ `target_max_s` (y ≥ 25 s del QA) y primera frase ≤ `hook_max_words`
  palabras. Referencia: ≈ 2,9 palabras por segundo de vídeo (28 s ≈ 70–74 palabras). Si `weak_category` es la
  categoría del vídeo, la primera frase y la primera escena muestran un objeto o situación cotidiana concreta.
- **Experimento `gancho_en_accion` (desde 019, ver `editorial.json` → `experiment`)**: la primera frase es UNA
  pregunta clara (empieza por ¿, termina en ?, ≤ `hook_max_words` palabras) y la escena 1 muestra el objeto o
  fenómeno YA en acción desde el fotograma 0 (moviéndose, funcionando u ocurriendo), sin pantalla de título ni
  objeto quieto que tarde en arrancar. Las demás reglas no cambian. Base de comparación: 016–018 (mismas reglas);
  013–015 (sin R3) se informa aparte. En `visual_review.md` escribe la línea
  `Escena 1 en acción desde 0 s: sí` (o `no` y por qué) tras mirar el primer fotograma de `preview_sheet.png`
  y un fotograma a 0,0 s del MP4 final.
- `scene()`: dibujos originales y específicos del tema, con las primitivas de `engine.py`. Cada escena
  debe mostrar exactamente lo que dice su frase. Etiquetas que no tapen el mecanismo. Nada de logotipos,
  marcas, personajes conocidos ni personas reales. Poppins no tiene "→" ni "✓": no los uses.
- `KEYWORDS`: palabras clave en minúscula que se resaltan en los subtítulos.
- **Skill yt-script (3b):** antes de escribir, lee `.claude/skills/yt-script/CURIOLAB.md`, `SKILL.md` y `voice.md`. Úsalo
  para el gancho y los tiempos de los primeros 0–3 s y 3–5 s, siempre dentro de las reglas de este RUNBOOK (brazo del
  experimento, ≤ 12 palabras, ¿…?, acción desde 0 s). Si hay una propuesta semanal ya APLICADA (3c.4), respétala.

### 5c. Previsualización y revisión visual
`python3 template/build.py template/videos/vNNN.py --preview` y **mira** `work/NNN/preview_sheet.png`
con la herramienta Read. Comprueba en cada fotograma:
- (a) la imagen corresponde a la frase del subtítulo;
- (b) la física o el mecanismo dibujado es correcto, sin flechas que contradigan la ficha;
- (c) ninguna etiqueta tapa el mecanismo ni invade la cabecera (y < 260) o la zona de subtítulos (y > 1190);
- (d) los textos se leen y no hay glifos vacíos (□).
Corrige y repite, como máximo 3 veces.

### 5d. Render y QA automático
`python3 pipeline/daily.py render NNN` (código de salida 0 = QA PASS, que ahora incluye `EDITORIAL PASS` cuando
las reglas aplican). Un render tarda 5–7 min: lánzalos en segundo plano (`nohup … &`) con registro en el
directorio temporal y espera a que terminen; si se ejecutan en paralelo, no ejecutes otros comandos que escriban
`state.json` hasta que acaben. Si falla (QA o EDITORIAL), corrige (p. ej. acorta frases) y reintenta una vez; si
vuelve a fallar, registra el error y pasa al siguiente vídeo. Después mira `work/NNN/final_sheet.png`.

Al terminar el QA, `evidence/NNN/` debe contener qa.json, segs.json, preview_sheet.png, final_sheet.png y
research.md. Escribe en `evidence/NNN/visual_review.md` qué comprobaste en cada fotograma, qué corregiste y qué
reglas editoriales aplicaste.

### 5e. Alojamiento público
`python3 pipeline/daily.py host NNN` → imprime la URL pública verificada (HTTP 200 y tamaño correcto).

## 6. Programación según la capacidad real de Buffer (sin duplicados)
1. Instantánea NUEVA justo antes de crear (obligatoria aunque la del paso 2 sea de hace un momento):
   `snapshot-query pre-create` → las llamadas de `calls` → Write de cada salida completa en su archivo de `dir` →
   `python3 pipeline/daily.py queue <dir> --for-create`. Se rechaza (`REFUSED`, código 5) si la carpeta no corresponde a
   una petición de `snapshot-query`, si el `currentTime` de `get_account` es anterior a la petición o tiene más de 10 min,
   si esa instantánea ya se usó antes o si está incompleta: en ese caso repite este punto con una petición nueva (no
   edites los archivos). El plan concilia por vídeo
   y canal con lo que hay realmente en Buffer: un (vídeo, canal) que ya tiene un post vivo no entra en `create`,
   aunque `state.json` no lo tenga registrado (p. ej. una ejecución anterior se cortó entre `create_post` y `record`).
   `create` solo incluye lo que cabe: límite de la organización (`limits.scheduledPosts`, hoy 10) − 1 de margen −
   posts `scheduled`/`sending`, en orden de hora de publicación de cada plataforma (`platform_due`; a igual hora,
   YouTube y luego TikTok). Lo demás queda en `waiting`
   con su motivo: no es un error, el vídeo queda producido y alojado y la siguiente ejecución lo programa. Un post en
   `error` se recrea una sola vez. El plan autoriza crear durante 10 min (`valid_until`).
   **Horarios vencidos (política vigente, `caption()` en daily.py; SOLO TikTok desde la cola diferida de YouTube):** si la hora de calendario ya pasó (o faltan ≤ 5 min),
   el post se crea con `shareNow`; si no, `customScheduled` a su hora; nunca antes de su hora.
   *Propuesta pendiente de aprobación del dueño (NO aplicada):* esta política puede publicar varios vídeos vencidos a la
   vez en un canal. Propuesta: como máximo un `shareNow` por canal y ejecución; los demás vencidos pasan al siguiente
   hueco libre de calendario (09:00/13:00/18:00) con al menos 3 h de separación, respetando el orden de calendario.
2. Bucle, un post cada vez: `python3 pipeline/daily.py create-next`.
   - Si imprime un elemento (JSON): `create_post` con `channelId`, `schedulingType: automatic`, `mode`, `dueAt` (si
     no es null), `text`, `assets: [{video:{url: asset.url, metadata:{title: asset.title}}}]` y `metadata` tal cual
     vienen. Si `asset.thumbnailOffset` existe (solo TikTok), añádelo en `metadata.thumbnailOffset` del vídeo: es el
     fotograma de portada donde ya se lee la pregunta completa del gancho. No cambies el modo ni la hora para esquivar
     un control de seguridad. Inmediatamente después, `python3 pipeline/daily.py record NNN <youtube|tiktok> <post_id> <status>`.
     Si `create_post` falla (p. ej. `LimitReachedError`), `record NNN <plataforma> - failed "<mensaje>"`: esa plataforma
     se detiene en este plan; la otra sigue (vuelve a pedir `create-next`).
   - `NONE` (código 3): todo creado. `STOP` (código 3): hubo fallos; imprime cuáles y su motivo. En ambos casos sigue al punto 3.
   - `PENDING_RECORD` (código 6): falta el `record` del elemento anterior; regístralo (no lo vuelvas a crear).
   - `STALE`/`REFUSED` (código 5): el plan caducó o no autoriza crear; vuelve al punto 1 con una consulta nueva.
     Si no sabes si un `create_post` llegó a hacerse, NO lo repitas: la nueva instantánea lo mostrará y lo conciliará.
3. Confirmación: `snapshot-query confirm` → las llamadas de `calls` → Write → `queue <dir>` (sin `--for-create`).
   Debe salir `create: []` (o solo lo que siga sin capacidad); si aparece un `DUPLICADO`, ❌. Además `queue` comprueba
   solo (`verified_created`) que cada post creado en esta ejecución aparece en Buffer con el canal del plan, `status`
   scheduled/sending/sent y el mismo `dueAt`; si no, `NO VERIFICADO` → etapa confirm FAIL → ❌.
   Todas las instantáneas quedan archivadas tal cual en `evidence/buffer/` y se suben con el commit del paso 7.

## 7. Ciclo y cierre
1. `python3 pipeline/daily.py cycle` → `verdict` de ESTA ejecución, a partir de `pipeline/run_status.json` (diario de
   etapas que `lock acquire` reinicia y que `queue`, `metrics-due`, `metrics`, `create-next`, `record` y `render` rellenan;
   para lo demás, `daily.py stage <nombre> <PASS|FAIL|BLOCKED|PENDING|SKIP> "motivo"`):
   - `COMPLETO`: reconcile, metrics, pre-create, scheduling y confirm en PASS.
   - `PARCIAL`: Buffer se pudo leer pero alguna de esas etapas no pasó (se listan en `not_passed`).
   - `BLOQUEADO`: no se pudo leer/conciliar Buffer (`reconcile` ≠ PASS).
   **Producir vídeos con QA PASS no hace completa una ejecución.** `historical_cycle` (vídeos A y B del experimento) es
   informativo y no sustituye al veredicto de la ejecución. Copia ambos al resumen.
2. `python3 pipeline/daily.py export`.
3. `python3 pipeline/daily.py lock check` → debe ser `OWNER`. Si es `NOT_OWNER`/`NONE` (otra ejecución retomó el
   candado caducado), NO hagas push: sube `pipeline/state.json` a Drive como `CurioLab_state_<fecha>_<hora>.json`,
   no ejecutes `lock release` y termina con ❌ explicando el solapamiento.
4. `git add -A && git commit -m "run <fecha> <hora>" && git push origin main` (el candado sigue puesto: aún no se libera).
   Si el push falla, sube `pipeline/state.json` a Drive como `CurioLab_state_<fecha>_<hora>.json` y trata la ejecución como ❌.
5. Copia de seguridad en Google Drive, carpeta `1TBANuVlSLiGgyTtx3yWWSwSuGtfKIVGV`: crea
   `CurioLab_run_<AAAA-MM-DD>_<HHMM>.txt` con el resumen (vídeos procesados, IDs de publicación, enlaces, capacidad de la
   cola, en espera, cambios editoriales, veredicto del ciclo, errores) y confírmalo con `get_file_metadata` (que exista,
   esté en esa carpeta y su propietario sea eduardomora0317@gmail.com). Si no se confirma, ❌ (y crea el
   `CurioLab_ERROR_<fecha>.txt` si Drive lo permite), pero continúa con el punto 6: el candado se libera igualmente.
6. `python3 pipeline/daily.py lock release` (siempre al final, también tras un ❌). Respuestas:
   - `OK`: liberado. `OK (sin candado)`: no había candado.
   - `NOT_OWNER` (código 7): el candado es de otra ejecución; no se toca. Repórtalo.
   - `ERROR` (código 8): quedan cambios sin commit (haz el commit/push del punto 4 y reintenta una vez) o falló el
     push. Si no se puede liberar, repórtalo con ❌: el candado caduca solo a las 2 h y la siguiente ejecución lo retoma.
   Si la sesión se interrumpe en cualquier punto, el candado queda en `main` como máximo 2 h; nadie más puede
   liberarlo antes (no tiene el token), y una ejecución tardía que vuelva después ya no podrá liberar el de la nueva.
7. Mensaje final:
   - Solo si `cycle` da `COMPLETO`: `✅ CurioLab <fecha> <hora>: NNN, NNN programados (YT y TT); NNN publicados; en espera: …; ejecución: COMPLETO`.
   - Si da `PARCIAL` o `BLOQUEADO`: `❌ CurioLab <fecha> <hora>: ejecución PARCIAL|BLOQUEADO — <etapas que no pasaron y motivo>`,
     aunque la producción haya ido bien, y el `CurioLab_ERROR_<fecha>.txt` de Drive.
   - Si una acción la bloquea el control de seguridad de la sesión, no intentes rodearlo: regístrala y repórtala.
   - Si algo falló: `❌ CurioLab ERROR <fecha>: <qué falló>`, y además crea en Drive
     `CurioLab_ERROR_<fecha>.txt` con el detalle. El aviso llega al teléfono y al correo del dueño.

## Lo que este proceso NO puede comprobar automáticamente
- Cómo suena la voz: pronunciación, entonación y naturalidad. Solo se mide la sonoridad (LUFS) y la duración.
- La exactitud científica más allá del conocimiento del propio modelo: no hay revisión externa.
- El juicio estético final y cómo reacciona la audiencia.
- Si las reglas editoriales causan la mejora: con 3 vídeos al día y pocas visualizaciones, las diferencias pueden
  deberse al azar o al tema. `editorial_log.md` registra cada decisión con sus datos para revisarla.
- Si las plataformas limitan el alcance o etiquetan el contenido.
