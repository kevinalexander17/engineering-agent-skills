# Evaluar un skill

## Tres comprobaciones complementarias

| Pregunta | Método |
| --- | --- |
| ¿El paquete tiene la estructura esperada? | Ejecutar el [validador](../tests/structure/validate.py). Para scripts, comprobar además entradas, salidas, errores y efectos repetidos. |
| ¿El agente encuentra y selecciona el paquete? | Verificar la ruta de origen y observar invocaciones explícitas e implícitas en sesiones nuevas. |
| ¿Mejora la tarea? | Comparar resultados con y sin el paquete, usando los mismos criterios de aceptación. |

## Comparación reproducible

1. Copia el [modelo de caso](../evals/README.md) a `evals/<nombre>/`. Define los criterios y el resultado esperado antes de observar la respuesta.
2. Mantén constantes petición, modelo, configuración, herramientas, datos sintéticos y revisión inicial del proyecto. La única diferencia entre condiciones debe ser la disponibilidad del skill. Comprueba que una copia global no contamine la línea base.
3. Usa sesiones independientes y restaura el estado inicial entre ejecuciones. Repite cuando sea viable e indica el número de observaciones.
4. Registra activación, cumplimiento por criterio, defectos y retrabajo. Añade tiempo, llamadas y tokens cuando estén disponibles. Marca las mediciones ausentes como tales.
5. Conserva las salidas de trabajo en `evals/<nombre>/runs/`, ignorado por Git. Versiona únicamente los casos sintéticos y un resumen revisado de evidencia reproducible. Si aparece un fallo, conserva el escenario que lo revela.

Una petición con invocación explícita mide la ejecución del paquete. Para evaluar selección automática, omite el nombre en ambas condiciones.
