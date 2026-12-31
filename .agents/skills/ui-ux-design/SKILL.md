---
name: ui-ux-design
description: "Diseña o rediseña interfaces web, flujos, componentes y sistemas visuales. Úsalo para definir interacciones, preparar wireframes o generar mockups de alta fidelidad. Excluye implementación de diseños aprobados y auditorías sin rediseño."
---

# Diseño de interfaces web

## Delimita la decisión

Identifica en la petición o especificación quién usa la interfaz, la tarea, la vista o componente y la acción principal. En encargos mixtos resuelve aquí solo el diseño pendiente y pasa las decisiones al resto del trabajo. Deja la implementación, las correcciones técnicas y la auditoría fuera del skill.

Reutiliza el brief, textos, criterios, componentes y tokens aprobados salvo cambios solicitados. Si una duda afecta permisos, acción principal o resultado, pregunta y avanza en lo independiente. Justifica las propuestas provisionales y señala los supuestos. Usa datos sintéticos.

## Elige la entrega

- **Decisión puntual.** Resuelve solo el elemento pedido y explica cómo comprobarlo. Para un error de campo especifica cuándo aparece, mensaje, asociación al campo, corrección y retirada del aviso. Conserva los demás datos. Responde directamente, sin cargar plantillas.
- **Flujo completo.** Resume objetivo y restricciones. Traza la ida y vuelta, prioriza regiones por vista y describe adaptación y accesibilidad. Para cada estado relevante indica causa, respuesta visible, acciones, recuperación y datos conservados. Usa la [plantilla de brief](assets/design-brief-template.md) solo si necesitas estructurar un documento nuevo o incompleto.
- **Esquema textual.** Si solo se pide la estructura, describe las regiones en orden. Resuelve los encargos documentales sin otros skills, maquetas HTML ni generación de imágenes.
- **Aspecto final.** Solo si la petición o el brief exige imágenes, sigue la [guía de mockups](references/mockups.md). Entrega una imagen de alta fidelidad por variante, identifícala por pantalla, ancho, tema y estado e inspecciónala al tamaño de referencia. Aplica el límite de correcciones de la guía. Si falla la generación o inspección, conserva lo disponible e indica el impedimento y lo pendiente por variante.

## Consulta selectiva

Lee solo la sección que resuelva una decisión o comprobación pendiente. Evita releer lo ya disponible o seguir enlaces por defecto.

- [Recorridos y jerarquía](references/design-principles.md) para ordenar regiones, destinos y retorno.
- [Diseño adaptable](references/responsive-design.md) para reorganizar controles entre anchos sin perder contexto.
- [Accesibilidad](references/accessibility.md) para etiquetas, errores, teclado, foco o cálculo de contraste.
- [Tipografía y espaciado](references/typography.md) para escalas y separaciones. [Color](references/color-system.md) para asignar roles y combinaciones por estado.
- [Ejemplo JSON](assets/design-tokens.example.json) solo si necesitas ilustrar o completar relaciones entre tokens y componentes que el proyecto no define.
- [Fuentes externas](references/external-resources.md) si se aporta una referencia o hace falta consultarla. Evita búsquedas adicionales si basta el contexto. Indica origen, uso autorizado y decisión sustentada. Si falta acceso, decláralo y continúa sin atribuir rasgos desconocidos.

## Comprueba y entrega

Verifica que se entiendan la acción, su efecto y la recuperación aplicable. Vincula cada criterio original, incluido su ID, con la decisión, la evidencia observada y la prueba pendiente. Una propuesta no demuestra la interacción real. Para un caso puntual basta un resumen. Usa la [lista de revisión](assets/review-checklist.md) para documentar varios criterios, variantes o correcciones cuando se necesite un registro detallado. Entrega en la conversación o en el destino acordado.
