# Accesibilidad en decisiones de interfaz

Aplica las secciones pertinentes a la tarea. Para cada decisión, indica qué percibe la persona, cómo actúa y qué resultado puede comprobarse. Usa [WCAG 2.2](https://www.w3.org/TR/WCAG22/) como referencia para los criterios de nivel A y AA aplicables. Las pautas de interacción de los ejemplos se adaptan al componente real.

## Etiquetas y errores de campo

Mantén la etiqueta visible al escribir y vincúlala al control. Indica si el dato es obligatorio antes del envío. Reserva el texto de ejemplo dentro del campo para sugerir un formato. Si hay un error, comunica en palabras qué dato falla y cómo corregirlo. Conserva los valores válidos de los demás campos.

**Ejemplo de un correo obligatorio**

| Momento | Decisión de diseño | Comprobación en la interfaz |
| --- | --- | --- |
| Antes de validar | Mostrar «Correo electrónico (obligatorio)» junto al campo. | La etiqueta da nombre al campo y se comunica su obligatoriedad. El campo aún no se anuncia como erróneo. |
| Envío en blanco | Mostrar «Escribe tu correo electrónico para continuar» debajo del campo. Si es el único error, llevar el foco al campo. | Al recibir el foco se identifican el campo, el estado inválido y la indicación para corregirlo. |
| Nueva validación correcta | Retirar el aviso y permitir continuar con los demás datos intactos. | El mensaje anterior deja de formar parte de la descripción y el campo deja de anunciarse como inválido. |

Para validación personalizada, una opción es marcar el campo con [`aria-invalid`](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA21) tras detectar el error y vincular el mensaje mediante [`aria-describedby`](https://www.w3.org/WAI/tutorials/forms/notifications/). Si el campo ya tenía ayuda, conservar su asociación al añadir o retirar la referencia al error. Cuando el envío produce varios errores, considerar un resumen con enlaces a los campos afectados.

## Teclado y foco

Especifica qué control inicia cada acción, cómo se alcanza, qué tecla se usa y dónde queda el foco. Comprueba el avance y el retroceso. Diseña un indicador de [foco visible](https://www.w3.org/TR/WCAG22/#focus-visible) distinguible de la selección. Revisa que cabeceras fijas, paneles y barras de acciones no [oculten el control enfocado](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum).

### Ejemplo de filtros en un diálogo modal

Aplica el [patrón de diálogo modal de WAI-ARIA](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) cuando el resto de la vista quede inactivo. Si los filtros se expanden dentro de la página y el resto sigue disponible, conserva el recorrido normal de teclado.

1. **Abrir.** El botón «Filtros» responde a Intro y Espacio. El diálogo toma su nombre accesible del título visible «Filtrar resultados». Al abrirlo, el foco entra en la primera opción útil. Si hay instrucciones extensas que se perderían al desplazar la vista, enfoca primero el título.
2. **Recorrer.** En un diálogo breve, el orden puede ser «Disponibles» → «Aplicar» → «Cancelar». Tab desde «Cancelar» vuelve a «Disponibles». Mayús + Tab desde «Disponibles» vuelve a «Cancelar». El fondo permanece inactivo y el foco se distingue en cada paso.
3. **Actuar.** Espacio alterna la casilla «Disponibles». Si hay confirmación explícita, «Aplicar» actualiza los resultados. «Cancelar» o Escape cierran el diálogo y descartan solo el borrador. Mantén un control de cierre visible.
4. **Retomar.** Devuelve el foco al botón «Filtros». Si desapareció al cambiar la composición, elige el control equivalente o un destino lógico para continuar. Al aplicar filtros, comunica el nuevo recuento sin obligar a la persona a buscarlo.

## Color, señales y cálculo de contraste

Acompaña los cambios de color con una señal que comunique el mismo significado. Un mensaje escrito identifica el error, una marca en la casilla revela la selección y un contorno distingue el foco. Revisa la vista imaginando que los tonos se perciben iguales.

Para texto normal sobre fondo sólido usa el umbral de 4,5:1. Consulta [color y contraste](color-system.md) para texto grande, controles, estados y fondos complejos. Para colores sRGB opacos, calcula la [luminancia relativa](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance) de cada color y la [relación de contraste](https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio).

1. Divide cada canal de 8 bits entre 255 para obtener `c`.
2. Linealiza cada canal. Si `c <= 0.04045`, usa `c / 12.92`. En otro caso, usa `((c + 0.055) / 1.055) ^ 2.4`.
3. Con los canales lineales calcula `L = 0.2126 R + 0.7152 G + 0.0722 B`.
4. Calcula `(L mayor + 0.05) / (L menor + 0.05)`. Compara sin redondear y presenta el resultado con dos decimales.

| Texto de ayuda sobre blanco | Luminancia del texto aproximada | Contraste | Decisión |
| --- | --- | --- | --- |
| `#999999` | 0,31855 | 2,85:1 | Insuficiente para texto normal. |
| `#475569` | 0,08857 | 7,58:1 | Alternativa legible para ese fondo. |

Si falta el fondo efectivo o hay transparencias sin resolver, registra el umbral y deja la medición pendiente.

## Evidencia para la entrega

- **Brief o mockup.** Documenta las etiquetas y mensajes, el orden de foco previsto, los estados visibles y los cálculos con colores conocidos. Indica qué sigue siendo una propuesta.
- **Interfaz ejecutable.** Recorre la tarea con teclado, comprueba el foco al abrir y cerrar, inspecciona nombre, rol, estado y descripción, y verifica con un lector de pantalla cómo se anuncian errores y actualizaciones. Registra entorno, pasos y resultado observado. Si solo se pidió diseño, deja esas comprobaciones pendientes.

Una imagen estática no acredita el comportamiento del teclado, los anuncios de tecnologías de asistencia ni la conformidad completa de la aplicación.
