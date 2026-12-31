# Revisión de diseño · {entrega o versión}

<!-- Adapta la lista al encargo. Sustituye las indicaciones entre llaves y omite lo que no aplique. Para una decisión puntual basta con una fila de criterio. Incluye el registro visual solo si se pidieron imágenes. -->

## Evidencia por criterio

Conserva el identificador y el texto del criterio original. Si no hay identificador, usa la petición concreta. Separa las comprobaciones de diseño de las que requieren una interfaz ejecutable cuando tengan resultados distintos.

| Criterio original | Vista o estado | Decisión de diseño | Evidencia observada | Resultado | Comprobación pendiente |
| --- | --- | --- | --- | --- | --- |
| {ID y condición} | {Dónde aplica} | {Qué se propone} | {Sección, archivo o medición y qué demuestra} | {Pendiente, Cumple, Falla o Bloqueado} | {Paso, resultado esperado e impedimento si existe} |

- **Cumple** requiere evidencia del resultado esperado. **Falla** indica una discrepancia observada.
- **Pendiente** indica que falta comprobar el criterio. **Bloqueado** requiere indicar qué impide comprobarlo. Si no hay evidencia, deja un guion en esa columna.
- Para un reintento, especifica qué dato debe permanecer intacto y cómo comparar su valor antes y después de la acción. Una descripción del comportamiento permite revisar el diseño. La persistencia real se comprueba al ejecutar la acción.

## Comprobaciones aplicables

Marca una casilla solo cuando hayas revisado ese aspecto. Registra el resultado, incluso si hay un defecto, en la fila del criterio correspondiente.

- [ ] **Recorrido.** Se reconoce la acción principal, su efecto y el modo de volver, cancelar o recuperarse sin perder el contexto acordado.
- [ ] **Controles y errores.** Cada campo tiene etiqueta. El mensaje identifica el problema, está asociado al campo y explica la corrección.
- [ ] **Diálogo modal.** El diseño especifica nombre accesible, foco inicial y visible, recorrido interno con Tab y Mayús + Tab, fondo inactivo, cierre visible, Escape y retorno del foco.
- [ ] **Contraste y señales.** Se registraron los colores efectivos, la relación calculada y el umbral aplicable. Si hace falta una alternativa, incluye su medición. Los avisos se entienden sin distinguir el color.
- [ ] **Interacción real.** Con una interfaz ejecutable, registra el entorno, los pasos y el resultado observado de teclado, foco y anuncios. Si solo existe una maqueta, deja esas pruebas pendientes.
- [ ] **Variantes.** Los textos, datos y componentes coinciden entre vistas equivalentes. La acción principal y los títulos siguen legibles al ancho solicitado.

## Registro de imágenes

Incluye una fila por variante solicitada, incluso si falta el archivo. Usa el mismo identificador del criterio para relacionar la imagen con la revisión anterior.

| Criterio | Pantalla | Ancho CSS de referencia | Tema | Estado de interfaz | Archivo y dimensiones medidas | Resultado de inspección | Hallazgo o pendiente |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {ID o petición} | {Vista} | {px} | {Tema} | {Estado mostrado} | {Enlace y tamaño real si se conoce} | {Estado de revisión} | {Observación, impedimento o siguiente comprobación} |

- **Revisada** · Imagen abierta al tamaño de referencia y criterios visuales comprobados sin defectos pendientes.
- **Con defectos** · Indica la ubicación y el efecto del defecto persistente. Conserva la mejor versión inspeccionada.
- **Sin inspeccionar** · Hay un archivo, pero falta completar la inspección. Indica qué se pudo observar y qué falta.
- **Pendiente de generación** · Falta la imagen. Registra el fallo observado y conserva las demás variantes disponibles.

### Correcciones por defecto y variante

| Criterio y variante | Defecto y ubicación | Corrección | Cambio aplicado | Evidencia tras volver a abrir la imagen | Pendiente |
| --- | --- | --- | --- | --- | --- |
| {ID, pantalla, ancho, tema y estado} | {Qué se esperaba y qué ocurrió} | {1 o 2} | {Ajuste} | {Archivo y resultado al mismo tamaño} | {Problema restante o guion} |

La imagen inicial queda fuera del recuento. Limita a dos las correcciones por defecto y variante. Si un título invade una acción, comprueba que ambos queden legibles tras el ajuste. Si falta la nueva inspección, conserva el hallazgo abierto.
