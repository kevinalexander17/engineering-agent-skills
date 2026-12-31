# Recorridos y jerarquía visual

Usa esta guía para completar el recorrido y la jerarquía del brief. Si el encargo abarca una sola vista, limita el análisis a las decisiones que afectan a esa vista.

## Traza el recorrido antes de distribuir la pantalla

Parte del objetivo de la persona y de la señal que le permitirá reconocer que lo alcanzó. Recorre el camino de ida y de vuelta. Distingue cambios dentro de una vista, como aplicar un filtro, de los pasos que abren otro destino.

Para cada transición registra estos datos en el formato que mejor muestre el flujo.

| Entrada y contexto | Acción del usuario | Destino y respuesta visible | Retorno o cancelación |
| --- | --- | --- | --- |
| Desde dónde llega y qué selección trae | Control y acción concreta | Qué cambia y cómo se reconoce el resultado | Cómo volver, qué se conserva y qué se descarta |

Si la acción termina el recorrido, indica la señal de finalización y el siguiente paso disponible. Si una decisión depende de reglas de negocio desconocidas, separa la parte común de la pregunta pendiente.

## Ordena las regiones de cada vista

1. **Identifica la decisión inmediata.** Al entrar, ¿la persona debe iniciar una tarea, comparar opciones o confirmar una selección? Explica qué necesita ver primero para hacerlo.
2. **Agrupa lo que se usa en conjunto.** Sitúa la acción principal junto a la información necesaria para decidir. Mantén los controles que modifican una región cerca de ella y distingue las acciones de un elemento de las que afectan a toda la vista.
3. **Justifica el orden.** Describe las regiones en orden de lectura, su función y el motivo de su prioridad. Usa posición, proximidad, espacio y énfasis tipográfico para distinguir la acción principal de las alternativas. Comprueba que el orden de teclado permita seguir la misma tarea.
4. **Reutiliza el sistema visual.** Vincula cada elemento relevante al nombre de su estilo o componente vigente. Si falta un valor, señala cuál y para qué se necesita. Identifica cualquier valor sugerido como provisional.

La prioridad puede cambiar con el estado. En una búsqueda inicial, el campo y su acción permiten empezar. Una vez recibidos los resultados, el resumen de la consulta y las opciones permiten comparar. Mantén la consulta editable y los filtros activos visibles sin desplazar las opciones fuera del recorrido de lectura.

## Especifica cómo retomar la tarea

- **Volver de un detalle.** Indica qué pasa con la consulta, los filtros, el orden y la página o tramo cargado. Identifica el elemento abierto y su posición visible como referencia para recuperar el punto de lectura. Especifica dónde vuelve el foco si se usó el teclado.
- **Cancelar cambios.** Distingue los valores aplicados de los que siguen en edición. Si los cambios solo se confirman al aplicar, cancelar recupera la selección previa. Si se aplican al instante, aclara el efecto de cerrar el control.
- **Cambiar la consulta.** Decide si corresponde empezar al inicio de los nuevos resultados. Justifica qué filtros siguen siendo compatibles y muestra los que permanecen activos.
- **Llegar sin historial o perder el elemento original.** Un enlace directo puede carecer de lista previa. Ofrece un destino disponible. Si el elemento desapareció al volver, conserva el contexto válido, orienta a la persona hacia un resultado cercano o el resumen y explica el cambio.

## Revisa el esquema

Sigue las acciones descritas en el brief desde el punto de entrada. En cada paso debe poder identificarse qué se ve primero, qué acción permite avanzar y cómo se reconoce el destino. Repite el recorrido hacia atrás y comprueba que la propuesta explica dónde se retoma la tarea. Distingue estas decisiones de diseño de las comprobaciones pendientes en la interfaz ejecutable.
