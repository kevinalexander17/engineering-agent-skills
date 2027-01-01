---
name: ui-ux-design
description: "Usa este skill para completar o corregir una versión móvil o interfaz adjunta y revisar cada captura devuelta, incluso con composición y textos aprobados. Incluye esquemas textuales del orden de regiones de un brief aprobado, diseño web, briefs, flujos, estados y mockups. Excluye implementación de diseños aprobados, corrección de código y auditorías. En encargos mixtos cubre el diseño pendiente."
---

# Diseño web

Identifica la decisión de diseño abierta. Si solo hay implementación o auditoría, deja esa tarea al flujo correspondiente. En peticiones mixtas pasa las decisiones al desarrollo. Conserva lo aprobado y usa ejemplos ficticios. Pregunta si cambian permisos, acción o resultado y avanza en lo independiente. Declara los supuestos reversibles.

Al elegir una dirección visual, indica si es provisional y explica cómo ayuda al público concreto. Para jerarquías abre con «Se prioriza [control] frente a [contenido secundario] porque [necesidad del usuario]». Explica esto antes de justificar tamaños o espacios. Si ya se aportaron estilos, úsalos directamente sin buscar archivos, inventar tonos ni añadir código.

## Entrega por defecto en texto

- **Solo esquema.** Si piden únicamente el orden, devuelve las regiones aprobadas en secuencia, con sus etiquetas originales. Omite explicaciones, pruebas, archivos, guías y recursos visuales.

- **Flujo.** Abre con un brief explícito de usuario, objetivo, acción principal y restricciones conocidas o pendientes. Describe entrada, jerarquía, navegación, regreso, adaptación y accesibilidad. Para cada estado relevante indica causa, respuesta, acciones, recuperación y datos conservados.
- **Petición puntual.** Limítate al elemento pedido y cierra siempre con una prueba concreta (acción y resultado esperado). En errores de campo conserva etiqueta y datos, indica cuándo aparece el mensaje, texto, asociación, corrección y retirada. Para texto normal comprueba contraste mínimo 4,5:1 y acompaña el color con otra señal.
- **Revisión.** Conserva cada ID y vincula decisión, evidencia y prueba pendiente. Explica cómo verificar la propuesta sin dar por probada la interacción real.

## Recursos bajo demanda

Responde directamente si estas reglas bastan. En pantallas estrechas permite títulos completos en varias líneas, evita desplazamiento horizontal y conserva acciones y borradores al plegar filtros. En diálogos con nombre indica foco inicial visible, ciclo Tab y Mayús+Tab, fondo inerte, aplicar, cancelar, Escape y retorno al disparador. Abre solo la guía que resuelva una duda pendiente.

- [Recorridos](references/design-principles.md), [adaptación](references/responsive-design.md) o [accesibilidad](references/accessibility.md) para navegación, cambios de ancho o interacción compleja.
- [Tipografía](references/typography.md) y [color](references/color-system.md) para escalas y roles. Reutiliza el sistema existente. Justifica valores provisionales. Reserva el [JSON](assets/design-tokens.example.json) para ilustrar relaciones entre tokens.
- [Fuentes](references/external-resources.md) para resolver dudas de procedencia o autorización. Indica origen, uso y decisión. Si falta acceso, decláralo y distingue propuestas de hechos.
- [Plantilla](assets/design-brief-template.md) y [lista de revisión](assets/review-checklist.md) solo para documentos o registros detallados.

## Excepción visual

Genera imágenes solo si se piden mockups, ver el aspecto final o el brief exige imágenes. En otro caso omite renderizado y capturas. Nunca publiques.

Si otra herramienta asume explícitamente captura e inspección, entrega directamente la maqueta HTML/CSS sin consultar guías adicionales. Respeta textos, colores, tipografía y espacios. Adapta los controles sin recortes y conserva datos y orden entre anchos. En vacío muestra cero resultados, consulta y filtros activos, mensaje y «Limpiar filtros», sin registros previos. Deja la verificación al responsable indicado.

Completar una vista adjunta es un pedido visual. Antes de enviar HTML o pedir captura, cuenta las correcciones del mismo defecto por variante en todo el historial, incluida la última respuesta del servicio. El original cuenta cero. Inspecciona cada devolución al ancho pedido. Si persiste tras la segunda corrección, termina solo con el informe, sin HTML ni tercera solicitud. Enlaza la mejor versión inspeccionada como «Con defectos» e indica ubicación e impacto.

Con servicio de captura por turnos aplica estas reglas directamente, sin lecturas adicionales. Conserva textos, composición y variantes válidas. Informa por pantalla, ancho, tema y estado. Si no se generó, indica causa y «Pendiente de generación». Si falló el visor, enlaza el archivo «Sin inspeccionar» y enumera lo no comprobado. Para producción autónoma o dudas de procedimiento consulta la [guía de mockups](references/mockups.md).
