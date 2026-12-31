# Tipografía y espaciado

## Partir del sistema existente

Busca en el brief, los componentes y los estilos del proyecto la familia, los tamaños, los pesos, el interlineado y las separaciones que ya se usan para la misma función. Conserva sus nombres. Si el proyecto define un estilo sin detallar sus valores, referencia el estilo y marca lo que no puedas verificar.

Relaciona cada decisión con la tarea que facilita. En una búsqueda, la persona necesita reconocer el campo y su acción antes de explorar los resultados. Agrupa el campo y el botón, y reserva más separación para el inicio de la lista. Si el usuario ya está comparando resultados, conserva el acceso al buscador sin dar al título más protagonismo que a los elementos comparados.

### Ejemplo con un sistema parcial

| Elemento | Decisión | Fundamento |
| --- | --- | --- |
| Encabezado «Buscar» | Reutilizar el estilo «Título». | Orienta al entrar. |
| Consulta y títulos de resultados | Partir de «Cuerpo» y usar las variantes aprobadas para distinguir enlaces. | Permite comparar nombres y reconocer la consulta activa. |
| Acción «Buscar» | Reutilizar el botón «Primario» con su etiqueta y sus estados actuales. | Conserva la acción que el usuario ya reconoce. |
| Separación entre campo y botón | Si falta un valor para controles relacionados, proponer provisionalmente 8 px y comprobar el ajuste con etiquetas largas. | Mantiene juntos los dos controles frente a los 24 px propuestos antes de los resultados. |

Si el sistema ya define la separación antes de los resultados, consérvala. Cuando solo falte una decisión, documenta únicamente esa propuesta y su efecto.

## Proponer una escala cuando falte

El [ejemplo de tokens](../assets/design-tokens.example.json) ilustra una interfaz web de lectura y búsqueda. Usa la familia del sistema para evitar depender de fuentes externas. Los tamaños son valores de partida para este ejemplo. Adapta la unidad y la escala a las convenciones del producto.

| Rol | Tamaño | Peso | Interlineado | Aplicación |
| --- | --- | --- | --- | --- |
| `type.title` | 24 px | 700 | 1,25 | Encabezado de la vista |
| `type.body` | 16 px | 400 | 1,5 | Texto del campo y lectura continua |
| `type.label` | 16 px | 600 | 1,5 | Etiqueta de la acción principal |
| `type.help` | 14 px | 400 | 1,5 | Ayuda asociada al campo |

El interlineado multiplica el tamaño de la fuente. Por ejemplo, el encabezado ocupa 30 px por línea. Para espaciar, distingue separación entre elementos de relleno interno. En el ejemplo, `space.xs` acerca la ayuda al campo (4 px), `space.sm` separa controles relacionados (8 px) y `space.xl` separa grupos (24 px). El botón usa `space.md` en el eje de bloque (12 px) y `space.lg` en el eje en línea (16 px).

## Comprobar la propuesta

- Revisa etiquetas largas, caracteres acentuados y títulos de varias líneas. Permite que el contenido crezca sin recortar la segunda línea ni tapar acciones.
- Si dos niveles compiten, revisa su posición, peso y separación antes de introducir otro tamaño. Mantén la jerarquía de encabezados del documento al cambiar el estilo visual.
- Identifica los valores heredados y los provisionales en el brief. Al pedir un mockup, conserva los valores acordados en todas las variantes y señala qué ajustes de texto requieren comprobarse en la interfaz real.
