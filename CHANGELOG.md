# Historial de cambios

## Sin publicar

### Añadido

- Prueba de portabilidad de `ui-ux-design` que comprueba los archivos, enlaces internos y referencias del JSON de diseño en una copia aislada.
- Casos reproducibles de `ui-ux-design` con catálogo sintético, imagen con solapamiento y eventos de fallo. El registro local compara calidad, selección y consumo de tokens con y sin el paquete.
- Lista de revisión de `ui-ux-design` para vincular cada criterio con su evidencia, registrar las variantes y documentar las correcciones pendientes.
- Protocolo de revisión y recuperación de mockups de `ui-ux-design` con un límite de dos correcciones por defecto y variante, conservación de vistas válidas y entrega parcial.
- Guía de mockups de `ui-ux-design` para conservar datos y estilos entre variantes, explorar direcciones visuales y capturar maquetas HTML/CSS con anchos exactos.
- Guía de accesibilidad de `ui-ux-design` con ejemplos de errores de formulario, navegación por teclado en diálogos y comprobación de contraste.
- Guía de diseño adaptable de `ui-ux-design` para reorganizar la navegación y las acciones sin perder filtros, ediciones ni posición de lectura al cambiar de ancho.
- Guías de tipografía, espaciado y contraste de `ui-ux-design` y ejemplo JSON que vincula los estilos de un buscador con sus tokens.
- Guía de referencias externas de `ui-ux-design` con registro de procedencia, uso autorizado y decisiones de diseño ante fuentes incompletas o inaccesibles.
- Guía de recorridos y jerarquía visual de `ui-ux-design` con criterios para conservar el contexto al volver o cancelar.
- Plantilla de brief de `ui-ux-design` para flujos completos y decisiones puntuales, con estados y recuperación opcionales.
- Contrato inicial de activación de `ui-ux-design` y escenarios sintéticos de selección, exclusión y alcance limitado.
- Estructura de la biblioteca, reglas de contribución y catálogo previsto.
- Plantillas para definir un skill y documentar requisitos, plan y tareas.
- Flujo de desarrollo guiado por especificaciones y guía de evaluación con ejemplos sintéticos.
- Validación de estructura para uso local y GitHub Actions.

### Cambiado

- `ui-ux-design` reutiliza el brief y consulta los recursos según la decisión pendiente. Las respuestas puntuales conservan los criterios y su comprobación sin exigir plantillas completas.
- Los paquetes instalables se alojan en `.agents/skills/`. Las plantillas se mantienen en `templates/`.
