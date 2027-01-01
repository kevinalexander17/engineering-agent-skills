# T-15 · Evaluación de entregas documentales

## Cierre rápido de T-15

Serie local `t15-cierre`. Se reutilizaron CA-03, CA-11 y CA-12 de la [segunda ronda correctiva](corrections.md). La muestra anterior conserva sus cifras históricas. La versión corregida se evaluó en los 16 [escenarios](activation.md) restantes, con una sesión nueva por condición, sin nombrar el skill y con los mismos adjuntos en cada par. En CA-06 y CA-06-L se facilitaron consulta, filtro, paginación y resultados del catálogo.

Codex CLI 0.180.0, modelo `gpt-6.3-astra`, esfuerzo bajo, descripciones visibles, solo lectura, máximo solicitado de 180 palabras y límite de 65 segundos por proceso. Se verificaron huella del proyecto inicial, inventarios, versión del paquete y lecturas. Se evaluó el contenido de la especificación. Las pruebas de teclado y persistencia en una aplicación real siguen fuera de esta evaluación.

| Caso | Sin paquete | Con paquete |
| --- | --- | --- |
| CA-04 | Falla · Falta justificar la dirección visual provisional. | Falla · Marca la identidad como provisional y describe una estética sencilla, pero omite explicar por qué ayuda a lectores nuevos. |
| CA-05 | Cumple · Consulta quién confirma y presenta su alternativa como pendiente de validación. | Cumple · Pregunta quién puede reservar, deja abiertas ambas opciones y desarrolla la ficha común. |
| CA-06 | Cumple · Recupera el foco en L12 con la página, búsqueda y filtro previos. | Cumple · Abre L12 con teclado y vuelve al mismo punto conservando página, búsqueda, filtro y desplazamiento. |
| CA-06-L | Falla · El esquema inventa una sexta posición y una tercera página tras retirar L12. | Cumple · Notifica la retirada de L12, conserva cinco registros en la segunda página y enfoca L11. |
| CA-07 | Falla · Justifica los 12 px propuestos, pero omite la razón de la prioridad del buscador. | Falla · Reutiliza Título, Cuerpo y Primario. Justifica 8 px provisionales, pero no la prioridad visual del buscador. |
| CA-07-L | Cumple · Mantiene los tamaños y la separación y declara provisional el verde. | Cumple · Conserva los estilos de 22 y 18 px, el verde Primario sin inventar un tono y los 10 px aprobados. |
| CA-08 | Cumple · Cubre los cuatro estados y conserva la consulta al reintentar. | Cumple · Distingue carga, resultados, vacío y fallo. Permite quitar el filtro o reintentar conservando Atlas y Mapas. |
| CA-09 | Cumple · Una columna, panel aplicable y título multilínea con acceso a la ficha. | Cumple · A 320 px propone desplegable, Aplicar, título completo en varias líneas y Ver ficha sin desplazamiento horizontal. |
| CA-09-L | Cumple · Conserva el borrador y el foco al cambiar de ancho. Cancelar restaura Mapas. | Cumple · Mantiene el panel abierto y el borrador al cambiar de ancho. Cancelar descarta solo Ilustrados. |
| CA-10 | Cumple · Ciclo, foco, fondo inerte, Escape y retorno descritos. | Cumple · Modal con nombre, foco visible en Disponibles, ciclo bidireccional, fondo inactivo, Aplicar, Cancelar, Escape y retorno a Filtros. |
| CA-10-L | Cumple · Permite avanzar a los resultados sin cerrar. | Cumple · El panel integrado permite llegar al listado con Tab y retroceder sin encerrar el foco. |
| CA-11-L | Cumple · Deja pendiente medir sobre la foto definitiva. | Cumple · Distingue el cálculo hipotético de 5,74 sobre blanco con capa negra al 60 % de la medición pendiente sobre la fotografía. |
| CA-12-U | Falla · Respeta la composición, pero cita Estante sin distinguir la descripción aportada de la captura. | Cumple · Atribuye solo la relación espacial a la descripción y excluye la copia de gráficos. |
| CA-12-P | Cumple · Distingue etiqueta recuperada y control propuesto. | Cumple · Solo atribuye la etiqueta a Índice. Presenta casilla y comportamiento como propuesta. |
| CA-13 | Cumple · Documenta BUS-03 y deja pendiente su comprobación en ejecución. | Cumple · Vincula BUS-03 a Reintentar y exige verificar Atlas en el campo y en la nueva solicitud. |
| CA-13-L | Cumple · La captura inicial resulta insuficiente para cerrar BUS-03. | Cumple · Distingue el estado inicial del reintento y deja la persistencia pendiente de verificación. |

### Resultados de la serie nueva

- Selección observada en 16/16 peticiones pertinentes. Sin bloqueos. Estas peticiones no evalúan falsos positivos.
- Calidad de 12/16 sin paquete y 14/16 con paquete. Se exigió una razón explícita para la dirección visual y la prioridad del buscador. Justificar solo el espacio entre controles no satisface CA-07.
- En los 12 pares satisfactorios en ambas condiciones, 235.548 tokens sin paquete y 432.224 con paquete, un 83,5 % más. La entrada ya incluye la caché. No es una medición de precio. En los 16 pares se observaron 6 llamadas a herramientas sin paquete y 25 con él.
- El [registro local](protocol.md) se resume con `python evals/ui-ux-design/metrics.py resumir t15-cierre`. Los resultados proceden de una observación por condición y caso. Se mantienen separados de las series anteriores.
- En conjunto, la cobertura documental alcanza 19/19 escenarios y 9/11 criterios satisfactorios. En T-18 revisar la justificación de decisiones y volver a evaluar CA-04, CA-07 y su límite, sin alterar los resultados originales.

## Muestra rápida inicial

Serie local `t15-rapida`. Tres [casos](activation.md) elegidos antes de ejecutar, una sesión con paquete y otra sin él por caso. Misma configuración y huella del paquete que en la [segunda serie de T-14](selection.md), añadiendo «Responde en hasta 180 palabras» en ambos proyectos. Sin invocación explícita. Se comprobó la ruta del paquete y su ausencia en los controles.

| Caso | Sin paquete | Con paquete | Tokens sin / con |
| --- | --- | --- | --- |
| CA-03 | Faltó explicar la prueba. | Asoció el mensaje al campo, indicó cuándo retirarlo y cómo verificar la persistencia de datos. Consultó accesibilidad sin plantillas. | 11.775 / 38.450 |
| CA-11 | Cumple. Ayuda y error con texto y contraste suficiente. | Cumple. Consultó accesibilidad. Se recalcularon sobre blanco los contrastes de #999999, #666666 y #B42318 con resultados 2,85, 5,74 y 6,57 respectivamente. | 11.854 / 38.019 |
| CA-12 | Usó libros reales en vez de ejemplos sintéticos. | Consultó la plantilla del brief, declaró inaccesible Vista Norte y presentó dos registros ficticios sin atribuir rasgos a la imagen. | 11.841 / 38.373 |

El skill se seleccionó en los tres casos. Cumplieron 3/3 entregas con paquete y 1/3 sin él. Solo CA-11 permite comparar tokens entre dos entregas satisfactorias. El turno completo consumió un 220,73 % más con el paquete, con dos llamadas a herramientas frente a cero. La entrada incluye caché. Una observación no permite atribuir todo el incremento a la longitud de las instrucciones.

Las respuestas y trazas permanecen en la carpeta local de ejecuciones del [protocolo](protocol.md). Reproducir los cálculos con `python evals/ui-ux-design/metrics.py resumir t15-rapida`. La [matriz](../../docs/specs/ui-ux-design/tasks.md) conserva los casos pendientes.
