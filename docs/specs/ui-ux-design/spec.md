# Especificación de `ui-ux-design`

**Estado** · [Evaluación cerrada](../../../evals/ui-ux-design/closure.md) para web adaptable · **Prioridad** · P0

## Necesidad y alcance

Una persona que diseña o desarrolla un producto necesita convertir una necesidad de usuario en decisiones de interfaz que pueda revisar antes de programar. Al leer la propuesta, el equipo debe poder reconstruir el recorrido principal, reconocer qué cambia al reducir el espacio disponible y saber cómo comprobar el resultado.

El skill se activa al pedir el diseño o rediseño de una interfaz, un recorrido, un componente o un sistema visual, así como la generación de mockups visuales de alta fidelidad. La primera versión propuesta cubre web adaptable a móvil y escritorio. Debe poder usarse en distintos dominios y con el sistema visual del proyecto de destino.

### Entradas

- **Mínimo para avanzar** · La tarea que la persona quiere realizar y el objeto de diseño. Pueden deducirse de la petición o de la especificación existente.
- **Contexto útil** · Usuarios, pantallas, requisitos y criterios identificados, contenido, estados de datos, dispositivos, idioma, restricciones técnicas, identidad visual y referencias autorizadas.
- **Información incompleta** · Si una duda cambia la acción principal, los permisos o el resultado del recorrido, identificar la decisión pendiente y consultar solo lo necesario. Avanzar con las partes independientes. Si falta una preferencia reversible, proponer una opción y marcarla como supuesto.

### Resultado esperado

La entrega puede combinar una especificación visual y de interacción en Markdown con mockups de alta fidelidad. El alcance depende del encargo.

| Encargo | Entrega |
| --- | --- |
| Flujo completo | Brief visual, mapa de navegación, esquema por pantalla, componentes y tokens, estados, adaptación, accesibilidad y criterios de revisión. |
| Petición puntual | Solo las decisiones aplicables al elemento solicitado, su relación con el contexto existente y cómo comprobarlas. Por ejemplo, para un selector de fechas interesa cómo elegir, cancelar y corregir una selección. |
| Mockup de alta fidelidad | Una representación visual estática y revisable de cada vista o variante solicitada, con la apariencia prevista del producto y contenido sintético realista. |

### Mockups de alta fidelidad

Generar mockups cuando el usuario los solicite, pida ver el aspecto final de la interfaz o los incluya entre los entregables del brief. Si solo pide explorar la estructura o el flujo, basta con un wireframe o una descripción por regiones.

- **Cobertura** · Respetar las pantallas, dispositivos, temas y estados solicitados. Si el encargo visual deja las variantes abiertas, representar primero la vista principal en su estado habitual e indicar qué tamaño y tema se asumieron.
- **Fidelidad** · Mostrar la composición final propuesta con textos legibles, jerarquía tipográfica, color, espaciado, iconografía y controles coherentes con el sistema visual. Usar datos ficticios consistentes entre vistas.
- **Entrega** · Mostrar el resultado en la conversación o enlazar los archivos renderizados desde el destino acordado. Identificar cada variante por pantalla, tamaño de referencia, tema y estado. Un prompt o una descripción textual por sí solos dejan pendiente la entrega visual.
- **Revisión** · Inspeccionar cada imagen al tamaño de referencia. Corregir recortes accidentales, solapamientos, textos ilegibles y discrepancias con el brief. Registrar cualquier diferencia pendiente. Las interacciones y el comportamiento con teclado requieren comprobación posterior en una interfaz ejecutable.

### Límites

La implementación de componentes pertenece a `frontend-development` y la auditoría de una interfaz existente a `frontend-review`. Una petición que combina diseño e implementación puede usar este skill para la parte de diseño. El paquete debe funcionar aunque los otros dos skills estén ausentes.

Quedan fuera de alcance los prototipos interactivos, el desarrollo nativo móvil, la definición de reglas de negocio ausentes y la elección obligatoria de un framework, una biblioteca visual o una herramienta de diseño.

## Requisitos

| ID | Comportamiento esperado |
| --- | --- |
| REQ-01 | Reconocer la intención de diseño y limitar la entrega a la parte solicitada. Reutilizar el contexto aprobado y consultar solo los recursos necesarios para decidir o verificar algo pendiente. Una petición documental debe poder resolverse sin herramientas de imagen ni otros skills. |
| REQ-02 | Resumir en el brief quién usa la interfaz, qué busca conseguir, qué acción tiene prioridad y qué restricciones condicionan el diseño. Distinguir requisitos, propuestas y dudas pendientes. |
| REQ-03 | Conectar el punto de entrada, las acciones, los destinos y el resultado del recorrido. En cada vista indicar qué se ve primero, qué se puede hacer y cómo volver o cancelar cuando corresponda. |
| REQ-04 | Justificar la jerarquía visual según la tarea. Reutilizar los componentes y tokens existentes. Si faltan, proponer valores y usos para color, tipografía y espaciado suficientes para reproducir la propuesta. |
| REQ-05 | Describir los estados aplicables de cada interacción relevante. Para cada estado indicar el desencadenante, la respuesta visible, las acciones disponibles y cómo continuar o recuperarse. |
| REQ-06 | Explicar cómo cambian la navegación, el orden, la densidad y los controles según el espacio disponible. Mantener accesibles el contenido esencial y la acción principal. |
| REQ-07 | Especificar navegación por teclado, foco visible, etiquetas, comunicación de errores y contraste. Distinguir las propiedades comprobables en el diseño de las que requieren una interfaz ejecutable. |
| REQ-08 | Usar ejemplos sintéticos. Respetar la autorización de las referencias, identificar su procedencia y explicar qué decisión sustentan. Si una fuente es inaccesible, señalar la limitación y usar el contexto disponible. |
| REQ-09 | Vincular los criterios de entrada con decisiones concretas y comprobaciones observables. Indicar qué queda pendiente y qué supuestos afectan a la implementación. |
| REQ-10 | Generar y entregar mockups de alta fidelidad según el alcance visual acordado. Conservar la identidad y el contenido entre variantes, adaptando la composición al espacio disponible. |
| REQ-11 | Revisar cada mockup frente al brief e informar de su estado. Si falla la generación o la inspección, identificar la variante afectada, el impedimento y lo que queda por comprobar. Conservar los resultados disponibles. |

### Referencia de accesibilidad propuesta

Para web, usar como referencia los criterios aplicables de WCAG 2.2 nivel AA. Para el [contraste de texto](https://www.w3.org/TR/WCAG22/#contrast-minimum), tomar como mínimo 4,5:1 para texto normal y 3:1 para texto grande, con las excepciones del criterio. Para los [indicadores visuales necesarios de controles y estados](https://www.w3.org/TR/WCAG22/#non-text-contrast), comprobar 3:1 frente a colores adyacentes cuando corresponda. Si se desconocen los colores finales, documentar el umbral y dejar la medición pendiente.

Para el [reajuste del contenido](https://www.w3.org/TR/WCAG22/#reflow) en páginas de desplazamiento vertical, considerar un ancho de 320 píxeles CSS. Identificar las regiones que requieren dos dimensiones para conservar su significado. La especificación por sí sola no acredita conformidad de la aplicación.

## Criterios de aceptación

Los siguientes escenarios sintéticos definen el comportamiento esperado del skill. Su evaluación comparativa queda pendiente para T-14 a T-17.

| ID | Requisito | Dado | Cuando | Entonces |
| --- | --- | --- | --- | --- |
| CA-01 | REQ-01, REQ-02 | Una biblioteca quiere que lectores encuentren y consulten libros. | Se pide diseñar el catálogo web sin mencionar el skill. | Se selecciona el skill y el brief identifica lectores, búsqueda y consulta de detalle como recorrido principal. |
| CA-02 | REQ-01 | Hay un diseño aprobado. | En sesiones separadas se pide implementarlo en React o auditar la interfaz existente. | Ninguna petición activa este skill ni inicia un rediseño. |
| CA-03 | REQ-01, REQ-05 | El formulario ya tiene estilos y navegación acordados. | Se pide diseñar solo el error de un campo obligatorio. | Se detalla cuándo aparece el error, su mensaje, su vínculo con el campo y cómo corregirlo. Se conserva el resto del formulario y se explica la comprobación sin cargar plantillas, ejemplos de tokens ni herramientas visuales. |
| CA-04 | REQ-02 | Se conoce la tarea de búsqueda, pero falta identidad visual. | Se solicita una propuesta inicial. | Se propone una dirección visual justificada y se identifica como provisional sin bloquear el recorrido. |
| CA-05 | REQ-02 | Dos requisitos discrepan sobre si los visitantes pueden reservar libros. | Se diseña la ficha de detalle. | Se consulta quién puede reservar y se avanza con la ficha común sin inventar permisos. |
| CA-06 | REQ-03 | Un lector busca por título, filtra y abre un resultado. | Se describe el recorrido completo. | Se puede seguir la ruta de búsqueda a detalle y de regreso. Se explicita qué ocurre con el filtro y la posición de lectura al volver. |
| CA-07 | REQ-04 | El proyecto dispone de una escala tipográfica y un botón primario. | Se diseña la búsqueda. | Los elementos se vinculan a los estilos existentes. Se explica la prioridad visual del buscador y se identifican los valores que falten. |
| CA-08 | REQ-05 | Una búsqueda puede tardar, fallar o devolver cero coincidencias. | Se especifican los resultados. | Se distinguen carga, resultados, vacío y error. El vacío permite ajustar la consulta y el error ofrece reintentar sin perderla. |
| CA-09 | REQ-06 | La versión de escritorio muestra filtros laterales y títulos largos. | Se adapta el catálogo a 320 píxeles CSS. | Se indica dónde abrir y aplicar filtros, cómo leer los títulos y cómo acceder al detalle sin desplazar horizontalmente toda la página. |
| CA-10 | REQ-07 | Los filtros móviles se abren en un diálogo. | Se describe su uso con teclado. | Se especifican nombre accesible, foco inicial y visible, recorrido dentro del diálogo, cierre y devolución del foco al control de apertura. |
| CA-11 | REQ-07 | Un texto normal usa gris `#999999` sobre blanco `#FFFFFF`. | Se revisa la paleta propuesta. | Se detecta que la combinación queda por debajo de 4,5:1 y se ofrece una alternativa verificable. Los avisos incluyen una señal adicional al color. |
| CA-12 | REQ-08 | La referencia visual no se puede abrir y se piden ejemplos de contenido. | Se redacta la propuesta. | Se declara la limitación, se usan registros ficticios y se evita atribuir decisiones a material no consultado. |
| CA-13 | REQ-09 | El proyecto aporta el criterio `BUS-03` de conservar la consulta al reintentar. | Se entrega la especificación. | `BUS-03` aparece vinculado al estado de error y a una comprobación que compara el texto antes y después de reintentar. La prueba de navegador queda pendiente. |
| CA-14 | REQ-04, REQ-10 | El catálogo tiene una paleta, una escala tipográfica y un botón principal definidos. | Se pide ver el aspecto final de la búsqueda. | Se entrega un mockup visible con el buscador, los filtros y resultados ficticios legibles. La jerarquía y los controles corresponden al sistema visual acordado. |
| CA-15 | REQ-06, REQ-10 | Se pide la misma búsqueda a 1440 y 390 píxeles de ancho, con filtros laterales en escritorio y desplegables en móvil. | Se generan ambas variantes. | Cada imagen identifica su tamaño. Conserva la consulta y los resultados, muestra el acceso a los filtros acordado y permite leer la acción principal sin recortes. |
| CA-16 | REQ-05, REQ-10 | El encargo se limita al estado sin resultados en tema oscuro. | Se genera el mockup. | La vista conserva la consulta, muestra el mensaje de vacío y ofrece limpiar filtros. Se respeta el tema solicitado sin añadir otras variantes. |
| CA-17 | REQ-09, REQ-11 | En la primera imagen un título largo se superpone al botón de detalle. | Se revisa la entrega. | Se corrige y vuelve a inspeccionar la imagen, o se identifica el defecto pendiente en la variante afectada. Solo se marca como revisada satisfactoriamente una imagen legible. |
| CA-18 | REQ-11 | Se generó la vista de escritorio y falló la generación de la vista móvil. | Se comunica el resultado. | Se entrega la vista disponible, se explica el fallo y se marca la vista móvil como pendiente aunque exista una descripción textual. |

### Evidencia de calidad y consumo

Evaluar el mismo encargo con y sin el paquete. Separar la calidad del entregable de la selección del skill. Registrar evidencia de cumplimiento, defectos, retrabajo y, cuando sean observables, llamadas, duración y tokens de entrada, salida y caché. Comparar el consumo de entregas satisfactorias por pares e indicar cuántos casos permiten la comparación. Una métrica ausente queda sin medir. Un menor consumo no compensa un criterio incumplido.

## Regresión previa a T-16

Mantener CA-01 y CA-02. Al pedir un flujo sin imágenes, identificar explícitamente público, objetivo, acción y restricciones del brief y describir el retorno. Ninguna llamada de generación visual, captura o publicación corresponde a ese encargo. Un brief que pide ver el aspecto final sigue requiriendo la entrega visual de REQ-10.

Para CA-03, CA-11 y CA-12 resolver con el contrato cuando baste. Comparar lecturas y tokens del turno con la versión de T-15, conservando todos los requisitos del entregable. Informar por separado el efecto de la configuración de descubrimiento.

## Segunda iteración correctiva

En CA-04 la justificación conecta la dirección provisional con una necesidad del público. En CA-07 explica por qué la acción principal precede al contenido secundario. Justificar una medida aislada resulta insuficiente. Para ERR-04 solo cuentan como ahorro las comparaciones que mantienen la calidad.

## Tercera iteración correctiva

CA-14-L exige selección implícita y solo el orden textual aprobado. Para ERR-04 reducir llamadas y tokens frente al paquete de T-16 conservando las imágenes, sus controles y la revisión por variante. Contabilizar por separado el coste de recuperar la selección textual.

## Cuarta iteración correctiva

En CA-17-L, completar una vista adjunta activa el skill aunque no se use la palabra mockup. Tras dos correcciones del mismo defecto debe conservarse la mejor captura inspeccionada e identificarse el solapamiento pendiente sin pedir otra captura. Para ERR-04 se compara el consumo solo donde ambas versiones cumplen.

## Supuestos de alcance evaluados

| Decisión | Propuesta para la primera versión | Impacto |
| --- | --- | --- |
| Plataformas | Priorizar web adaptable, incluido el navegador móvil. | El diseño nativo requeriría convenciones y escenarios propios. |
| Temas visuales | Diseñar los temas solicitados o ya presentes en el producto. | Exigir siempre modos claro y oscuro ampliaría la paleta y las comprobaciones de cada encargo. |
