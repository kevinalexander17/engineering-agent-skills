# Desarrollo guiado por especificaciones

La especificación describe el comportamiento esperado y sirve de referencia para decidir si un cambio está completo. En la biblioteca se especifica lo que debe hacer un skill. En el proyecto consumidor se especifica lo que debe hacer el producto.

## Dónde trabajar

Guarda los cambios de comportamiento de la biblioteca en `docs/specs/<nombre-del-cambio>/`. Usa una carpeta por cambio y copia las plantillas de [especificación](../templates/specification/spec.md), [plan](../templates/specification/plan.md) y [tareas](../templates/specification/tasks.md). En un proyecto consumidor, respeta su ubicación habitual. Mantén allí sus especificaciones y evidencias.

Para un cambio pequeño basta con un único documento que reúna el alcance, el criterio, la tarea y su comprobación. Reutiliza los identificadores existentes y conserva el historial de requisitos retirados. Las correcciones editoriales no necesitan un expediente.

## Flujo

| Etapa | Trabajo | Cuándo avanzar |
| --- | --- | --- |
| Especificar | Define usuario, objetivo, entradas, salidas, exclusiones y escenarios observables en `spec.md`. Asigna identificadores `REQ-01` y `CA-01`. | Cada requisito tiene al menos un criterio comprobable y se han resuelto las dudas que cambian el alcance. |
| Planificar | En `plan.md`, vincula cada decisión con requisitos, archivos, dependencias y método de verificación. | El plan cubre los criterios y las interfaces afectadas. |
| Dividir | Desglosa el plan en `tasks.md`. Asocia cada tarea `T-01` con criterios y un resultado verificable. | Se conoce el orden, las dependencias y cómo comprobar cada tarea. |
| Implementar | Aplica los cambios acordados en incrementos revisables. Si surge un requisito nuevo, actualiza la especificación y revisa las tareas afectadas. | Los entregables están disponibles para revisión. |
| Validar | Compara resultado esperado y observado. Registra evidencia por criterio en `tasks.md`. | Cada criterio aplicable tiene evidencia satisfactoria. Explica cualquier discrepancia o falta de verificación. |

Si un requisito tiene dos interpretaciones que cambian el resultado, presenta la decisión al responsable y avanza con las tareas independientes. Registra los supuestos reversibles en el plan. Una implementación que diverge de la especificación requiere corregir el comportamiento o acordar el cambio de requisito.

## Ejemplo sintético de trazabilidad

Un equipo necesita una revisión de formularios que preserve los archivos de entrada.

| Elemento | Ejemplo |
| --- | --- |
| REQ-01 | El informe identifica campos obligatorios sin indicación visible. |
| CA-01 | Dado un formulario con correo obligatorio sin indicación, al revisarlo se informa del campo, su ubicación y una corrección. |
| CA-02 | Dado un formulario que ya indica todos los campos obligatorios, la revisión no incluye ese hallazgo. |
| Plan | Usar dos formularios sintéticos y comparar los informes con las diferencias conocidas. |
| T-01 | Documentar la regla y el formato de hallazgo. Cubre CA-01 y CA-02. |
| T-02 | Revisar ambos casos y comparar los originales antes y después. |
| Evidencia | Pendiente. Registrar el hallazgo observado, el control sin hallazgo y si se conservaron ambos archivos. |

## Uso en proyectos de interfaz

El flujo admite diseño y contratos tempranos. `ui-ux-design` puede convertir los criterios en navegación, estados y especificaciones visuales. Define el contrato mínimo de datos antes de integrar. `frontend-development` puede implementar el prototipo con datos sintéticos. `frontend-review` puede contrastarlo con el brief y los criterios usando evidencia de navegador.

Son responsabilidades previstas. El proceso se puede aplicar manualmente mientras se desarrollan los paquetes.
