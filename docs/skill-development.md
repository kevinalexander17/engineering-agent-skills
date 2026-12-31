# Desarrollar un skill

## Definir el contrato

Parte de la [plantilla](../templates/skill/SKILL.md). El [formato Agent Skills](https://agentskills.io/specification) usa un encabezado YAML delimitado por `---` y un cuerpo Markdown. En esta biblioteca usamos las siguientes convenciones.

| Elemento | Convención |
| --- | --- |
| Ubicación | `.agents/skills/<nombre>/SKILL.md`. Usa un solo nivel de paquetes. |
| `name` | Igual al directorio. Entre 1 y 64 caracteres, letras inglesas minúsculas, dígitos y guiones simples internos. |
| `description` | Entre 1 y 1024 caracteres. Describe la acción, el resultado y cuándo usarla. Si puede confundirse con otro skill, delimita el alcance. |
| Instrucciones | Redacta en español. Explica entradas, salida, procedimiento, restricciones, criterios de aceptación y respuesta ante errores. |
| Ejemplos | Usa nombres, importes y documentos ficticios. Incluye solo los que aclaren una decisión. |

Ejemplo de distinción entre tareas cercanas. Diseñar el flujo de un formulario produce una especificación visual. Revisar un formulario ya implementado produce hallazgos con evidencia. La descripción debe permitir seleccionar el paquete correcto.

## Distribuir el contenido

- `references/` contiene guías o formatos extensos. Enlaza cada recurso desde el cuerpo indicando cuándo leerlo.
- `assets/` contiene material que se usa en el resultado, como una plantilla o un ejemplo de tokens.
- `scripts/` contiene operaciones ejecutables. Documenta dependencias, invocación y efectos. Para una CLI que modifica archivos incluye validación previa, simulación y límites de reintentos. Para consumo automático emite JSON en stdout, diagnósticos en stderr y códigos de salida documentados.

Crea estas carpetas solo si contienen recursos utilizados. El paquete debe seguir funcionando al copiarlo sin `AGENTS.md`, plantillas globales ni otros skills.

## Antes de integrar

Sigue [CONTRIBUTING.md](../CONTRIBUTING.md). Revisa procedencia y licencia de los recursos externos. Comprueba que las rutas funcionan al mover el paquete. Evalúa activación, exclusión y manejo de entradas incompletas.
