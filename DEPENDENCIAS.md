# Dependencias autorizadas — CurioLab Studio 30

**Autorización del dueño (2026-10-21, 14:30 America/New_York, literal):**
"Autorizo que las ejecuciones de CurioLab Studio 30 instalen las dependencias necesarias del proyecto y
descarguen los modelos de voz Kokoro desde sus fuentes oficiales, sin gasto adicional y únicamente para este
experimento."

Esta autorización se limita a lo que aparece en esta lista. No modifica ningún control de seguridad. Si una
instalación se deniega, la ejecución se detiene en ese paso y lo informa; no se intenta otra vía.

## Paquetes Python (origen: PyPI, https://pypi.org) — `requirements.txt`
Desde el 2026-10-24 cada paquete (incluidas las transitivas) está fijado por versión **y** hash SHA-256 de la rueda
exacta; `setup.sh` usa `pip --require-hashes --no-deps --only-binary=:all:`, así que no se instala nada que no esté
en la lista ni ningún archivo distinto del registrado.
| Paquete | Versión | Uso |
|---|---|---|
| kokoro-onnx | 0.6.1 | Síntesis de voz local (TTS) |
| espeakng-loader | 0.2.4 | Fonemas de espeak-ng (dependencia de kokoro-onnx) |
| onnxruntime | 1.29.0 | Ejecución del modelo ONNX |
| phonemizer | 3.4.0 | Conversión texto→fonemas |
| soundfile | 0.14.0 | Lectura y escritura de WAV |
| pillow | 12.3.0 | Dibujo de los fotogramas |
| numpy | 2.5.3 | Cálculo numérico y audio |
| Transitivas | flatbuffers 25.12.19, packaging 26.3, protobuf 7.36.1, joblib 1.6.0, cloudpickle 3.1.2, attrs 26.1.0, dlinfo 2.0.0, typing_extensions 4.16.0, cffi 2.1.1, pycparser 3.0 | Instaladas por pip |

## Modelos de voz (origen oficial: release `model-files-v1.0` de https://github.com/thewh1teagle/kokoro-onnx)
| Archivo | Tamaño | SHA-256 |
|---|---|---|
| kokoro-v1.0.onnx | 325 532 387 B | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 |
| voices-v1.0.bin | 28 214 398 B | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d |

`setup.sh` comprueba ambas sumas SHA-256 y se detiene si no coinciden.

## Ya presentes en la imagen (no se instalan)
Python 3.13, ffmpeg 6.1.1 (libx264, aac).

## Autorización de ejecución del código del repositorio
**Autorización del dueño (2026-10-24, 07:16 America/New_York, literal):**
"Autorizo que las ejecuciones de CurioLab Studio 30 ejecuten el código del repositorio
eduardomora041092-niolab/curiolab-studio-30, incluyendo setup.sh, pipeline/ y template/, únicamente para este
experimento y dentro del alcance ya acordado: producción, publicación, métricas y mejora editorial. Esta autorización
no incluye nuevos gastos ni desactivar controles de seguridad."

Si el control de seguridad deniega un paso, la ejecución lo registra (paso exacto y motivo) y lo notifica con ❌;
no se intenta otra vía.


## Temporada 2 — autorización del dueño (texto literal recibido el 2026-11-29 23:32 UTC)
"Eduardo autorizó producir y programar la segunda temporada de CurioLab Studio 30: 270 Shorts nuevos, 3 al día por 90 días consecutivos, con el mismo flujo de YouTube Shorts y TikTok, horarios de publicación del primer experimento según Buffer en hora de Nueva York y voz latino neutra. Usa el repositorio y los canales existentes, no mezcles proyectos." … "Eduardo autoriza esta programación y la producción de la temporada, con herramientas y suscripciones existentes, sin compras nuevas."
Alcance: vídeos 091–360 (tope 270), 2026-11-30 a 2027-02-27, canales de Buffer YouTube 6ad73b1a778b240e2f677dbf y TikTok
6ad739bd778b240e2f677654 (organización 6ad737f3bb7377f2534a518d). Mismas dependencias fijadas por hash que la temporada 1;
la voz latino neutra usa el mismo modelo Kokoro con `lang="es-419"` (sin descargas nuevas).
Skills externos (yt-audit, yt-retention, yt-script): NO instalados; plan y paso de aprobación en docs/skills_install_plan.md.
