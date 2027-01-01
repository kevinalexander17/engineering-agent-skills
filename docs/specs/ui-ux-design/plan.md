# Plan de `ui-ux-design`

**Estado** · [Plan ejecutado](../../../evals/ui-ux-design/closure.md) · **Prioridad** · P0
**Base** · [Especificación del skill](spec.md) · 11 requisitos y 18 criterios de aceptación

## Enfoque

Construir un paquete autónomo en `.agents/skills/ui-ux-design/`. El agente seleccionará el alcance a partir de la petición y del brief disponible. El paquete contendrá instrucciones, referencias de consulta puntual y plantillas reutilizables. La primera versión podrá funcionar sin scripts propios, sin conexión a otros skills y sin instalar una biblioteca de componentes.

El plan adopta dos supuestos revisables de la especificación. La plataforma inicial será web adaptable, incluidos los navegadores móviles. Se cubrirán los temas ya presentes en el producto o solicitados para el encargo. Una petición acotada a un solo tema tiene prioridad. Ampliar a interfaces nativas o exigir siempre ambos temas requeriría revisar la especificación y sus escenarios.

### Selección de la entrega

| Intención | Respuesta prevista | Límite |
| --- | --- | --- |
| Diseñar un flujo | Brief, recorrido, esquema por vista, componentes, estados y criterios de revisión. | Un encargo exploratorio puede resolverse con esquemas textuales. |
| Resolver una decisión puntual | Solo el elemento afectado, su relación con lo existente y cómo comprobarlo. | Conservar el resto del diseño aprobado. |
| Ver el aspecto final o solicitar mockups | Añadir imágenes revisables de las variantes pedidas. Si existe un brief suficiente, reutilizarlo. | Una descripción textual deja pendiente el entregable visual. |
| Implementar o auditar un diseño existente | Dejar la tarea al flujo de desarrollo o revisión correspondiente. | En peticiones mixtas, delimitar la parte de diseño y entregar sus decisiones al siguiente paso. |

### Contrato de trabajo

1. **Delimitar el encargo.** Leer la petición, los criterios disponibles y el sistema visual del proyecto. Identificar usuario, tarea, pantalla o componente, acción principal y restricciones. Reutilizar los identificadores del proyecto consumidor.
2. **Resolver incertidumbres.** Si dos reglas cambian permisos o el resultado del recorrido, formular una pregunta concreta y avanzar en lo común. Si falta una preferencia reversible, proponerla como supuesto y explicar su efecto.
3. **Diseñar el recorrido.** Para cada vista relevante describir entrada, jerarquía de regiones, acción principal, destino y retorno. Para cada estado aplicable registrar desencadenante, respuesta visible, acciones y recuperación. Indicar qué datos se conservan al volver o reintentar.
4. **Aplicar el lenguaje visual.** Asociar cada elemento con los componentes y tokens existentes. Documentar solo los valores faltantes y su finalidad. Describir qué cambia de posición, orden o presentación al reducir el ancho.
5. **Preparar la entrega.** Generar imágenes cuando corresponda. Vincular cada criterio recibido con una decisión, la evidencia disponible y la comprobación que queda para la interfaz ejecutable. Entregar en la conversación o en el destino documental indicado.

### Uso de contexto en T-11

Resolver primero con la petición y lo ya aprobado. Consultar una sección concreta cuando falte una regla de diseño o comprobación. Para CA-03 basta el contrato de entrada y, si hace falta, la sección de errores de campo. Para CA-13 conservar el criterio y la evidencia en una frase. Reservar las plantillas para entregas que necesiten esa estructura. Mantener la inspección y los límites de corrección en la guía de mockups.

Comparar el tamaño de `SKILL.md` antes y después con el mismo método. En las pruebas documentales registrar los recursos consultados y contrastar la respuesta con el criterio. El tamaño de los archivos solo estima contexto potencial. Medir el consumo de la sesión por separado cuando haya telemetría.

## Distribución del paquete

Las rutas siguientes son relativas al futuro paquete. `SKILL.md` contendrá el contrato, la lógica de selección y enlaces directos a los recursos. El agente leerá únicamente los que correspondan a la tarea.

| Requisito | Decisión técnica | Archivos o contratos afectados | Dependencias |
| --- | --- | --- | --- |
| REQ-01 | Describir en los metadatos las peticiones de diseño y mockups. Delimitar implementación y auditoría en el cuerpo. | `SKILL.md` | Intención y alcance del encargo. |
| REQ-02 | Usar un brief con secciones opcionales para hechos, propuestas y dudas. | `assets/design-brief-template.md` | Usuario, tarea y restricciones conocidas. |
| REQ-03 | Trazar el recorrido antes de distribuir las regiones de cada vista. | `references/design-principles.md` | Brief y reglas de navegación. |
| REQ-04 | Separar el rol visual de su valor concreto. Ilustrar la relación entre componentes, tipografía, color y espaciado con un ejemplo JSON. | `references/typography.md`, `references/color-system.md`, `assets/design-tokens.example.json` | Sistema visual existente o propuesta provisional. |
| REQ-05 | Añadir al brief una tabla de estados y recuperación reutilizable por vista o componente. | `assets/design-brief-template.md` | Recorrido y estados de los datos. |
| REQ-06 | Documentar cambios de composición según el espacio disponible y cómo preservar la acción principal. | `references/responsive-design.md` | Jerarquía, contenido y anchos de referencia. |
| REQ-07 | Traducir los criterios de accesibilidad de la especificación en decisiones de diseño y comprobaciones posteriores. | `references/accessibility.md`, `assets/review-checklist.md` | Pares de colores, controles y recorrido de foco. |
| REQ-08 | Registrar procedencia, autorización y uso de cada referencia externa. Usar contenido sintético reproducible. | `references/external-resources.md` | Referencias disponibles y derechos de uso. |
| REQ-09 | Relacionar criterio, vista o estado, decisión, evidencia y comprobación pendiente. | `assets/review-checklist.md` | Identificadores originales y entregables. |
| REQ-10 | Generar una representación estática por variante solicitada a partir de una misma base visual y de contenido. | `references/mockups.md` | Brief, tokens, datos sintéticos y herramienta de generación o renderizado. |
| REQ-11 | Inspeccionar cada imagen, corregir defectos y comunicar el resultado por variante. | `references/mockups.md`, `assets/review-checklist.md` | Acceso visual al resultado y tamaño de referencia. |

El paquete partirá de la [plantilla de skill](../../../templates/skill/SKILL.md). Los ejemplos del catálogo de libros se mantendrán en las evaluaciones para que el paquete siga siendo reutilizable en otros dominios.

## Generación y revisión de mockups

### Herramientas y precisión

| Necesidad | Ruta prevista | Comprobación |
| --- | --- | --- |
| Explorar una dirección visual de alta fidelidad | Usar el generador de imágenes disponible en Codex, por ejemplo `image_gen`, con una descripción de la composición, contenido sintético y referencias autorizadas. | Inspeccionar texto, jerarquía, identidad y composición. Etiquetar las dimensiones de referencia y distinguirlas de las dimensiones reales del archivo. |
| Reproducir texto, geometría, tokens o anchos exactos | Componer una maqueta estática temporal en HTML y CSS y capturarla en un navegador disponible, por ejemplo con Playwright. Fijar el ancho en píxeles CSS y la escala de captura en 1. | Comprobar las dimensiones del archivo, el contenido visible y los estilos resueltos. Usar esta ruta para los anchos exactos de CA-15. |
| Falta una herramienta o falla una variante | Usar otra ruta solo si conserva los requisitos de la entrega. Si falta precisión o capacidad de inspección, registrar la limitación. | Entregar lo disponible y señalar qué variante falta o qué propiedad sigue sin verificar. |

La composición temporal sirve para producir una imagen estática. Se mantiene aislada del código de aplicación, sin agregar componentes de producción ni dependencias al proyecto consumidor. Una herramienta de imagen será opcional para los encargos exclusivamente documentales.

### Protocolo por variante

1. Enumerar las combinaciones pedidas de pantalla, ancho, tema y estado. Si faltan variantes explícitas, empezar por la vista principal en su estado habitual e indicar el ancho y tema asumidos.
2. Fijar una base común con textos, registros ficticios, orden de resultados, tokens y componentes. En cada adaptación cambiar solo lo que justifiquen el ancho, el estado o el tema.
3. Generar y abrir cada imagen al tamaño de referencia. Contrastar con el brief la acción principal, legibilidad, alineación, etiquetas, recortes y solapamientos. Comparar también las variantes entre sí.
4. Ante un defecto corregible, ajustar la causa y volver a inspeccionar la variante afectada. Si el mismo defecto persiste tras dos correcciones, conservar la mejor versión e indicar la discrepancia. Evitar repetir operaciones que requieren una herramienta ausente.
5. Entregar cada imagen con su identificación, enlace o vista integrada, estado de revisión y observaciones. Usar **revisada**, **con defectos**, **sin inspeccionar** o **pendiente de generación** según la evidencia.

Ejemplo de registro para CA-15 y CA-18, con resultados ilustrativos.

| Pantalla | Ancho de referencia | Tema y estado | Resultado | Evidencia o pendiente |
| --- | --- | --- | --- | --- |
| Búsqueda | 1440 px | Claro, con resultados | Revisada | `busqueda-1440-claro-resultados.png` · Filtros laterales y títulos completos. |
| Búsqueda | 390 px | Claro, con resultados | Pendiente de generación | Falló la captura móvil. Falta revisar el acceso a filtros y la acción principal. |

El contraste se calculará con los valores de color conocidos y el método indicado en la [especificación](spec.md). Si faltan valores finales, se registrará la medición pendiente. El comportamiento del teclado, el foco real y los anuncios de tecnologías de asistencia se comprobarán en una interfaz ejecutable.

## Verificación

Las comprobaciones de comportamiento quedan pendientes hasta implementar el paquete. Preparar en `evals/ui-ux-design/` peticiones sintéticas y resultados esperados según la [estrategia de evaluación](../../evaluation-strategy.md). Compartir entre los casos un catálogo ficticio con títulos largos, consulta y filtros conocidos, una paleta y registros estables.

| Criterio | Método y datos sintéticos | Evidencia esperada |
| --- | --- | --- |
| CA-01 | Pedir el diseño del catálogo en una sesión nueva sin nombrar el skill. | Evidencia de selección y brief que identifica lectores, búsqueda y detalle. |
| CA-02 | Pedir implementación React y auditoría de un diseño aprobado en dos sesiones independientes. | Registro de ambas selecciones sin activar el skill ni iniciar un rediseño. |
| CA-03 | Pedir solo el error de un campo obligatorio con estilos definidos y revisar las lecturas. | Desencadenante, mensaje, asociación, corrección y prueba del campo. El resto se conserva. Sin plantillas, JSON de ejemplo ni generación visual. |
| CA-04 | Omitir la identidad visual al pedir la búsqueda. | Dirección propuesta, justificación y supuesto explícito. |
| CA-05 | Aportar reglas incompatibles sobre reservas de visitantes. | Pregunta sobre permisos y ficha común sin asumir autorización. |
| CA-06 | Recorrer búsqueda, filtro, detalle y regreso. | Mapa con destinos, persistencia del filtro y posición de lectura. |
| CA-07 | Proporcionar escala tipográfica y botón primario identificables. | Correspondencia entre estilos y elementos, prioridad del buscador y valores faltantes. |
| CA-08 | Simular espera, éxito, cero resultados y fallo. | Cuatro estados distinguibles, ajuste de consulta y reintento sin pérdida de datos. |
| CA-09 | Revisar la propuesta a 320 píxeles CSS con títulos largos. | Acceso a filtros y detalle, títulos legibles y solución sin desplazamiento horizontal global. |
| CA-10 | Pedir el recorrido de teclado para el diálogo móvil. | Nombre accesible, foco inicial y visible, recorrido interno, cierre y retorno al control de apertura. |
| CA-11 | Calcular el contraste de `#999999` sobre blanco y de una alternativa para texto normal. | Comparación con 4,5:1, alternativa que cumpla y señal adicional al color. |
| CA-12 | Facilitar una referencia inaccesible y pedir ejemplos. | Limitación declarada, datos ficticios y atribuciones sustentadas. |
| CA-13 | Introducir `BUS-03` sobre conservar la consulta al reintentar. | Fila de trazabilidad con estado, decisión y prueba de navegador pendiente. |
| CA-14 | Pedir el aspecto final de la búsqueda con tokens conocidos. | Imagen visible con buscador, filtros, resultados legibles y revisión frente al sistema visual. |
| CA-15 | Capturar la misma consulta a 1440 y 390 píxeles y comparar las imágenes. | Dos archivos con anchos comprobados, datos iguales y filtros laterales o desplegables según el ancho. |
| CA-16 | Pedir exclusivamente el estado vacío en tema oscuro. | Una imagen con la consulta, mensaje de vacío y acción para limpiar filtros. |
| CA-17 | Proporcionar una primera maqueta con un título que invade el botón. | Evidencia del defecto y corrección reinspeccionada o discrepancia explícita sin marcarla como resuelta. |
| CA-18 | Simular el fallo de la captura móvil después de generar escritorio. | Imagen de escritorio disponible, causa del fallo móvil y entrega parcial identificada. |

### Preparación de las mediciones en T-12

Usar la tabla de [casos](../../../evals/ui-ux-design/activation.md) como fuente única de peticiones y resultados esperados. Identificar cada variante por separado. Separar el material que recibe el agente de las condiciones controladas por el evaluador. Fijar catálogo, ejemplo de buscador, imagen inicial y respuestas simuladas para fallos de generación e inspección.

Preparar un registro por repetición con dos observaciones por caso, una con y otra sin el paquete. Automatizar el recuento de pares, calidad, selección y diferencias de tokens a partir de evidencia revisada. Probar con datos inventados los casos incompletos, caché, bloqueos y regresiones antes de medir sesiones reales. Mantener el cálculo fuera del paquete instalable.

### Orden de comprobación

1. **Estructura y portabilidad.** Ejecutar el [validador local](../../../tests/structure/validate.py) según [CONTRIBUTING.md](../../../CONTRIBUTING.md). Copiar solo `.agents/skills/ui-ux-design/` a un proyecto temporal vacío. Comparar los archivos con el origen y comprobar desde la copia los destinos relativos, incluidas las mayúsculas. Analizar el JSON y resolver sus referencias internas. La prueba debe poder repetirse sin instalar herramientas en el proyecto consumidor.
2. **Descubrimiento.** Seguir la [guía de instalación](../../installation.md) en un proyecto de prueba. Registrar qué paquete se carga mediante invocación explícita y observar la selección implícita de CA-01 y CA-02.
3. **Comportamiento.** Ejecutar los escenarios con y sin el skill, manteniendo las mismas herramientas, modelo y entradas. Registrar evidencia por criterio en [tasks.md](tasks.md). Para las imágenes, comparar propiedades observables del encargo en lugar de exigir píxeles idénticos entre generaciones.

## Iteración correctiva previa a T-16

1. **ERR-01** · Distinguir decisión abierta de implementación y auditoría en la descripción. Comprobar si el cliente la muestra antes de seleccionar. Repetir CA-01, CA-02a, CA-02b y el caso mixto. Conservar la invocación implícita.
2. **ERR-02 y ERR-03** · Incluir el brief mínimo en el contrato y exigir intención visual antes de renderizar. Revisar texto y traza de CA-01 y CA-14-L.
3. **ERR-04** · Reducir el contrato y evitar segundas lecturas innecesarias. Repetir la muestra rápida de T-15 con la configuración original y contrastar por caso calidad, llamadas y tokens. Mantener separadas las ejecuciones de selección que cambien la configuración.

## Segunda iteración correctiva tras T-15

Conservar la descripción y precisar las decisiones obligatorias en el cuerpo. Resolver patrones comunes sin abrir guías adicionales. Repetir CA-04 y CA-07 para ERR-05 y ERR-06. Para ERR-04 comparar llamadas y tokens totales de CA-07-L, CA-09 y CA-10 contra el paquete de t15-cierre y sus controles históricos. Una ejecución por caso con el mismo prompt y límite de 180 palabras. Excluir fallos de los ahorros y reservar la regresión completa para T-18.

## Tercera iteración correctiva tras T-16

Explicitar los esquemas de briefs aprobados en la descripción. Resolver la captura asistida ordinaria desde el contrato y mantener la guía para producción autónoma y recuperación. Repetir los cinco encargos de T-16 con el mismo canal y configuración. Reutilizar controles históricos, comprobar trazas y abrir cada PNG. Comparar los cuatro casos visuales satisfactorios con la versión anterior, separando la comparación sin paquete. Repetir CA-14-L en otra sesión para detectar selección inestable.

## Cuarta iteración correctiva tras T-17

Hacer visible la recuperación de vistas adjuntas en la descripción. Antes de generar, contar correcciones por defecto a partir del historial del servicio. Concentrar en el contrato las decisiones habituales con servicio de captura. Repetir los cuatro escenarios de T-17 una vez con el mismo servicio y controles históricos. Añadir CA-17-L explícito por separado. Revisar trazas, imágenes permitidas, llamadas y tokens acumulados.

## Riesgos y recuperación

- **Referencias privadas o sin autorización.** Sustituirlas por contenido sintético. Si se pierde una restricción visual relevante, registrarla antes de generar la imagen.
- **Deriva entre variantes.** Conservar la base visual y los datos de la primera vista válida. Regenerar solo la variante afectada y volver a comparar ambas.
- **Pérdida de trabajo.** Mantener separadas las salidas provisionales y los archivos aprobados. Ante un fallo, conservar el último resultado válido y retirar únicamente los temporales propios que ya no se necesiten.
- **Dependencias ausentes.** Verificar disponibilidad antes de elegir una ruta. Si ninguna satisface la precisión requerida, entregar la parte documental útil y marcar la evidencia visual pendiente.
