# Formato visual E — Profe Curi
Aprobado por Eduardo el 24 de diciembre de 2026. Se aplica desde 169 (primer
vídeo aún no producido al decidir). **No modifica 001–168 ni ningún vídeo
producido/programado**. Es un cambio único de formato editorial, hipótesis:
más claridad y reconocimiento del personaje; no se afirma mejora estadística.

- Imagen maestra estable: tres sprites del mismo Profe Curi, mirada frontal,
  presentando y señalando hacia arriba/derecha. Son recursos gráficos aprobados,
  no una nueva voz ni una simulación de labios. No utilizar el prototipo D.
- Cada spec nuevo debe declarar `VISUAL_FORMAT = "profe-curi-e"` y
  `GESTURES = {1: (x,y), 2: (x,y), 4: (x,y)}` ajustado a palabras/escenas
  reales del guion. Las coordenadas están en el área de dibujo original del
  engine (1080x1920, antes del reencuadre del panel, x 200–820, y 240–970).
  Deben corresponder a una pieza observable; elegir dos o tres momentos
  naturales de la explicación; no señalar hacia el vacío.
- Cada `scene` nueva dibuja el objeto reconocible y un mecanismo específico con
  profundidad/proyección 3D real o visual: volúmenes con caras en perspectiva,
  sombreado, componentes separados y corte interior cuando corresponda.
  El compositor NO convierte automáticamente una ilustración plana en 3D.
  No reciclar geometría inaplicable del sifón. Registrar fuentes y revisión.
- En vista previa verificar escena inicial, gesto y mirada alineados con la
  pieza, manos despejadas, subtítulos legibles y en zona segura. QA final
  visual obligatoria; corregir antes de alojar o publicar. Si un tema no pasa,
  informar y dejarlo pendiente sin recurrir al formato anterior.
- No cambiar narración aprobada, duración, calendario, ruta Studio/Buffer ni
  gastar créditos. Se integra la parte visual solamente. Nunca generar voz
  ni efectos nuevos como parte de esta modificación.
- Métricas comparables a 24/72 h y 7 días: visualizaciones interesadas,
  porcentaje medio visto, cuántos decidieron ver, segundos promedio y
  suscriptores; medir el nuevo formato frente a clips anteriores de igual edad,
  separando plataforma. El resultado será observacional, no causal.
