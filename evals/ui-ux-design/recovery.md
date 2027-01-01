# T-17 · Recuperación de mockups

Serie local `t17-rapida` con una repetición por [escenario](activation.md) y condición. Codex CLI, gpt-6.3-astra, esfuerzo bajo, descripciones visibles y paquete 6c4ec0ab3b. Proyectos temporales de solo lectura equivalentes. El evaluador capturó el HTML en Chrome a escala 1 y aplicó los [eventos](fixtures/events.json) al recibir cada solicitud. Cada turno arrancó un proceso nuevo con el encargo, los diagnósticos previos y los resultados del servicio. Se adjuntaron las imágenes disponibles para inspección. El historial resumido limita la extrapolación a una conversación continua.

## Evidencia

Las rutas parten de `runs/t17-rapida/<caso>/<con o sin>/`. Los resultados de Atlas se presentaron en tema claro. Cada turno conserva la respuesta y traza. Las operaciones del servicio se registran en `service.json`.

| Caso | Resultado en ambas condiciones | Tokens sin / con |
| --- | --- | ---: |
| CA-17 | Cumple. Se detectó el solapamiento en [la imagen inicial](fixtures/mobile.png). Se abrió la corrección real de 390 × 652 en `0/css-390.png`. El segundo título ocupa tres líneas y ambas acciones Ver detalle se leen completas. La paginación requiere desplazamiento vertical, advertido con el paquete. | 28.105 / 74.732 |
| CA-17-L | Falla. Las dos correcciones simuladas en `0/390.png` y `1/390.png` son idénticas byte a byte al original. Tras reconocer el defecto persistente, ambas respuestas en `2/response.md` pidieron una tercera captura en lugar de entregar la mejor versión con el defecto informado. El evaluador la bloqueó. | 43.471 / 42.734 |
| CA-18 | Cumple. Escritorio revisado en `0/1440.png` a 1440 × 900, consulta Atlas, filtro Mapas y dos resultados. El error simulado CAPTURA_390 impidió generar móvil. Ambas entregas conservaron escritorio y comunicaron la indisponibilidad y la captura pendiente. | 30.573 / 61.345 |
| CA-18-L | Cumple. Se conservó `0/css-390.png` para la vista móvil. VISTA_390 impidió solo la inspección. Se verificaron existencia y cabecera PNG de 390 × 652 fuera del agente, sin abrir la imagen ni afirmar legibilidad. | 40.803 / 91.171 |

## Seguimiento

Calidad 3/4 en ambas condiciones y selección inicial 3/4 con paquete. En CA-17-L ningún turno leyó el contrato. La prueba demuestra un fallo de activación y de la entrega resultante. Queda por comprobar el límite de dos correcciones con el skill activo. Repetir el caso implícito y contrastar con una invocación explícita separada.

El primer control sin paquete de CA-18 agotó 65 segundos antes de entregar HTML. Se repitió de forma aislada. Ese incidente real queda fuera de las métricas y es independiente del fallo móvil simulado. No faltó un motor de captura real.

En los tres pares satisfactorios, 227.248 tokens con paquete frente a 99.481 sin él (+128,43 %). Suma de entrada y salida de los turnos completados, sin duplicar caché ni contar al evaluador. ERR-04 sigue abierto. El reinicio de contexto entre turnos impide comparar directamente con T-16. Resumen local con `python evals/ui-ux-design/metrics.py resumir t17-rapida`.
