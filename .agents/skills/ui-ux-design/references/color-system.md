# Color y contraste

## Asignar colores por función

1. Recupera los temas, superficies, colores de texto y estados del componente aprobado. Usa los nombres del proyecto y conserva la identidad visual solicitada.
2. Identifica cada pareja de primer plano y fondo, incluido el fondo que queda bajo un borde. Revisa los estados que cambian el color, como el paso del puntero. Repite la comprobación para cada tema solicitado.
3. Si falta un rol, selecciona un valor existente que funcione sobre la superficie prevista. Si hace falta un color nuevo, explica su finalidad y márcalo como provisional. Ante una combinación aprobada con contraste insuficiente, registra el conflicto y propone una alternativa sin sustituir el valor original en silencio.

## Leer el ejemplo

El [JSON de ejemplo](../assets/design-tokens.example.json) usa las convenciones de [formato](https://www.designtokens.org/tr/2025.10/format/) y [color](https://www.designtokens.org/tr/2025.10/color/) de Design Tokens Community Group. Es una propuesta para tema claro. Adapta sus roles al formato del proyecto consumidor.

- `palette` contiene valores sRGB. `color` nombra su propósito y `component` vincula cada parte de la interfaz con el rol que utiliza.
- Sigue cada referencia entre llaves hasta el valor concreto. Por ejemplo, `component.primary-button.background` apunta a `color.action`, que remite a `palette.ocean` (#1E40AF). Si el producto ya tiene un botón primario, conserva sus estilos y verifica sus pares reales.
- Si falta identidad visual, una propuesta provisional para el buscador puede reservar el azul para la acción principal y usar neutros para el texto. Así el campo y el botón destacan sin que las ayudas compitan con ellos.

## Comprobar los pares

Para [texto normal](https://www.w3.org/TR/WCAG22/#contrast-minimum) toma como mínimo 4,5:1. Para texto grande según ese criterio, 3:1. Comprueba 3:1 para la [información visual necesaria para identificar controles o estados](https://www.w3.org/TR/WCAG22/#non-text-contrast) respecto de los colores adyacentes, considerando las excepciones aplicables.

Calcula el contraste con los colores finales mediante la [luminancia relativa](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance). Suma 0,05 a cada luminancia y divide la mayor ajustada por la menor ajustada. Compara el resultado sin redondear y redondea solo para presentarlo. Si hay transparencias, imágenes o degradados, determina el fondo efectivo bajo el contenido. Si se desconoce, indica qué medición queda pendiente.

| Uso en el ejemplo | Primer plano | Fondo | Contraste aproximado |
| --- | --- | --- | --- |
| Texto del campo | #1F2937 | #FFFFFF | 14,68:1 |
| Ayuda | #475569 | #FFFFFF | 7,58:1 |
| Borde del campo sobre superficie blanca | #64748B | #FFFFFF | 4,76:1 |
| Etiqueta del botón | #FFFFFF | #1E40AF | 8,72:1 |
| Etiqueta al pasar el puntero | #FFFFFF | #1E3A8A | 10,36:1 |
| Mensaje de error | #B91C1C | #FFFFFF | 6,47:1 |

**Caso de corrección.** El texto normal #999999 sobre #FFFFFF alcanza 2,85:1. Para una ayuda sobre esa superficie, proponer #475569 eleva la relación a 7,58:1. Registra ambos resultados y el rol afectado. En un aviso de error, acompaña el color con un mensaje asociado al campo, por ejemplo «Escribe un título para buscar». Comprueba que se pueda identificar el problema y su solución sin distinguir el tono.
