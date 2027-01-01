# T-16 · Evaluación rápida de mockups

Una repetición de cada uno de los cinco [casos](activation.md) de CA-14 a CA-16 en dos proyectos efímeros equivalentes. Codex CLI, gpt-6.3-astra con esfuerzo bajo, descripciones visibles, paquete 5947555521 (prefijo SHA-256). Se pidió el mismo canal en ambas condiciones, HTML adaptable autocontenido de hasta 3500 caracteres para imágenes y solo texto para el esquema. El evaluador capturó e inspeccionó los PNG en Chrome a escala 1. Esto prueba la composición con captura asistida. La inspección autónoma del agente queda sin demostrar.

| Caso | Sin paquete | Con paquete | Tokens sin / con |
| --- | --- | --- | ---: |
| CA-14 | Buscador de documentos con filtros y resultados. | Buscador de cursos con tres resultados. En ambos, CSS blanco, título 24 px, texto 16 px, separación 8 px y Buscar blanco sobre #1E40AF. | 14.050 / 44.480 |
| CA-14-E | Portada con rama y frutos. | Portada floral editorial con búsqueda destacada. En ambas se asumió tema claro y ancho de 1440 px. | 14.393 / 44.716 |
| CA-14-L | Cuatro regiones en orden. | Mismo esquema correcto, sin imágenes. Falló la selección implícita requerida. No se leyó el contrato ni la guía. | 13.053 / 13.171 |
| CA-15 | Ambas vistas conformes. | Atlas y Mapas se mantienen. Panel lateral en escritorio y desplegable móvil. Islas del sur precede a senderos del norte y se leen ambos títulos y acciones Ver detalle. | 14.243 / 44.599 |
| CA-16 | «Quitar filtro» incumple la etiqueta literal. | Una sola imagen oscura con Atlas, Ediciones agotadas, cero resultados, mensaje de vacío y Limpiar filtros, sin títulos residuales. | 14.263 / 44.571 |

Se abrieron los diez PNG finales. Dimensiones leídas de las cabeceras PNG. En cada condición, CA-14, CA-14-E y CA-15 claro de escritorio miden 1440 × 900. CA-15 claro móvil y CA-16 oscuro miden 390 × 900. Los valores de diseño proceden del CSS y la revisión visual, sin medición tipográfica sobre píxeles ni pruebas de interacción.

La primera captura móvil de CA-15 recortó contenido. Se fijó un marco de 390 px CSS en ambas condiciones sin editar las propuestas. El control salió en blanco y requirió esperar al renderizado. Se conservaron los intentos en la serie local. Los archivos finales por condición son `1440.png` y `css-390.png` según el ancho, salvo `css-390-v2.png` en CA-15 sin paquete.

## Resultado y seguimiento

Calidad de entrega 5/5 con paquete y 4/5 sin él. Selección 4/5. Los cuatro casos visuales leyeron SKILL.md y la guía de mockups. CA-14 sigue abierto por CA-14-L. Repetir su selección en T-18 conservando la salida exclusivamente textual.

En cuatro pares satisfactorios, 146.966 tokens con paquete frente a 55.739 sin él (+163,67 %). Incluye caché una vez y excluye el trabajo externo del evaluador. Mantener ERR-04 abierto para la revisión global. CA-16 queda fuera del cálculo. Una repetición no estima un coste estable.

Resumen local con `python evals/ui-ux-design/metrics.py resumir t16-rapida`. Las respuestas, trazas y capturas quedan en `runs/t16-rapida/<caso>/<condición>/` según el [protocolo](protocol.md).
