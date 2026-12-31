# Diseño adaptable entre anchos

Parte de la tarea principal y del espacio que queda para el contenido después de reservar márgenes, navegación y paneles. Describe la adaptación en el brief por región. Indica qué cambia, qué lo provoca y qué debe conservarse.

## Elegir cuándo reorganizar la vista

1. Identifica la acción principal y el contenido necesario para realizarla. Mantén disponibles ambos en todo el recorrido.
2. Respeta los puntos de cambio del proyecto si funcionan con el contenido previsto. Comprueba qué elemento pierde espacio primero usando una etiqueta larga, varios filtros activos y un título de varias líneas.
3. Cuando dos regiones ya no quepan juntas, reordena o apila los controles relacionados. Reduce columnas y pliega opciones secundarias antes de comprimir texto o recortar acciones. Si propones un ancho de cambio sin haberlo medido, márcalo como provisional.
4. Explica el orden de lectura y de teclado después del cambio. Si se sustituye el control que tenía el foco, indica dónde continúa la interacción.

## Adaptar las regiones

| Región | Con espacio suficiente | Cuando falta ancho |
| --- | --- | --- |
| Navegación | Mostrar destinos y sección actual. | Mantener visible la ubicación y agrupar destinos secundarios en un menú con nombre. Indicar cómo abrirlo, cerrarlo y volver al control de origen. |
| Búsqueda | Agrupar campo y acción principal en una fila. | Permitir que la acción pase debajo del campo si su etiqueta o el texto introducido quedan ocultos. |
| Filtros | Conservar el panel lateral mientras la lista sea legible. | Situar «Filtros» junto al resumen de resultados. Mostrar el recuento activo y permitir consultar o quitar la selección con el panel cerrado. |
| Resultados | Alinear la información que permite comparar elementos. | Usar una columna, permitir títulos completos en varias líneas y mover metadatos y acciones debajo si compiten por el mismo espacio. |
| Acciones | Mantener cada acción cerca del contenido que modifica. | Conservar la etiqueta principal y trasladar las secundarias a un menú si hace falta. Evitar que una barra fija tape el último resultado o el control enfocado. |

## Conservar el contexto al cambiar de ancho

Usa la misma consulta, selección, orden y registros al componer variantes de una misma vista. Al pasar de un panel lateral a uno desplegable y regresar, mantén el elemento de referencia y la posición de lectura relativa, aunque cambie el número de líneas.

Distingue los filtros aplicados del borrador. Si existe «Aplicar», cambiar el ancho debe conservar las ediciones sin confirmarlas. «Aplicar» actualiza los resultados y el resumen. «Cancelar» recupera la selección anterior. Si los cambios son inmediatos, cerrar el panel mantiene lo aplicado. Conserva el modelo de interacción acordado para el producto.

## Ejemplo de búsqueda

Estos anchos son puntos de revisión del ejemplo. El contenido determina cuándo cambia la composición.

- **1440 px CSS.** Mantener los filtros a la izquierda y la consulta sobre la lista. Mostrar el título y el acceso al detalle de cada resultado.
- **Ancho intermedio.** Si el panel obliga a truncar títulos o empuja la acción fuera de la vista, plegar los filtros antes de reducir la tipografía. Conservar campo y botón en una fila mientras quepan.
- **390 px CSS.** Mostrar una columna y el botón «Filtros (1)» sobre los resultados. Mantener visibles la consulta y el filtro activo. Dar al título espacio para crecer y conservar el acceso al detalle.
- **320 px CSS.** Apilar campo y botón cuando sea necesario. Abrir «Filtros», elegir una opción y pulsar «Aplicar» para regresar al resumen actualizado. Ajustar las etiquetas y títulos a varias líneas, incluso si contienen una cadena sin espacios. Situar «Ver detalle» debajo del título. La página completa debe poder recorrerse solo en vertical.

## Revisar la entrega

- En una especificación, indica cómo alcanzar cada acción y qué se conserva al estrechar y ensanchar la vista. Para el [reajuste de contenido de WCAG 2.2](https://www.w3.org/TR/WCAG22/#reflow), considera 320 píxeles CSS en páginas de desplazamiento vertical. Si una región requiere dos dimensiones para conservar su sentido, como un mapa, justifica la excepción y limita a esa región el desplazamiento adicional.
- En mockups, entrega las variantes solicitadas e identifica el ancho de referencia de cada una. Compara texto, filtros, cantidad y orden de resultados, jerarquía y legibilidad. Si se exigen anchos exactos, comprueba las dimensiones de los archivos a escala 1 antes de declararlas verificadas.
- En una interfaz ejecutable, revisa ambos lados del cambio de composición y vuelve al ancho inicial con un filtro en edición. Si solo dispones de imágenes, deja pendientes las comprobaciones de interacción, foco y persistencia real.
