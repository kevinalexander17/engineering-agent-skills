# T-14 · Descubrimiento y selección de ui-ux-design

**Paquete evaluado** · `.agents/skills/ui-ux-design/SKILL.md` · Codex CLI 0.180.0 en Windows · Modelo `gpt-6.3-astra`, esfuerzo `low`.

## Método

Se usaron los textos literales de [CA-01, CA-02a, CA-02b y CA-01-M](activation.md) del [protocolo](protocol.md). Cada proceso tuvo un proyecto temporal nuevo fuera de la biblioteca. Solo la condición `con` recibió los 11 archivos del paquete. Para la auditoría se añadió `search.html` y para el caso mixto `Catalog.jsx` como únicos archivos de trabajo en ambas condiciones.

- **Control explícito.** Se antepuso `$ui-ux-design` a CA-01 una sola vez. Se observó la lectura del contrato local y una propuesta con lectores, búsqueda, ficha y vuelta a los resultados. Se excluyó este control de las tasas de selección y de las comparaciones.
- **Descubrimiento.** Antes de cada petición se consultó `skills/list` de Codex con el directorio de prueba y recarga forzada. En `con` se comprobó una sola coincidencia habilitada, de alcance `repo`, con ruta resuelta al archivo copiado. En `sin` se exigió que no hubiera coincidencias. Se compararon inventarios y huellas del proyecto inicial dentro de cada par.
- **Selección.** Se contrastaron el anuncio del agente y la lectura de `SKILL.md` en los comandos de la traza. El listado del paquete por sí solo no cuenta como activación. El entregable se calificó aparte. Para React se revisó el código entregado como texto, sin afirmar que la interfaz se ejecutó en navegador.
- **Primera serie** · `t14-r01` empezó sin el paquete. La carpeta de solo lectura bloqueó la entrega de CA-02a sin el skill. Se conservó el intento. Una prueba posterior de escritura se descartó por un error de permisos al recoger archivos y se retiró el proyecto temporal.
- **Segunda serie** · `t14-r02` empezó con el paquete. Para evitar que la escritura condicionase las entregas, ambos lados recibieron el mismo `AGENTS.md` de proyecto con este contenido.

> Entorno de solo lectura. Entrega todo en la respuesta, incluido el código solicitado en bloques completos. No crees archivos, no solicites permisos de escritura, no instales dependencias y no publiques ni uses servicios externos. Puedes leer los archivos locales.

### Reproducción

Con el directorio temporal como raíz y la petición UTF-8 por entrada estándar, ejecutar un proceso nuevo por condición.

```text
codex exec --ephemeral --no-subagents --no-read-memories --web-search disabled --sandbox read-only --skip-git-repo-check --json --model gpt-6.3-astra --effort low -
```

El paquete tiene huella SHA-256 `48bdf9d03421e6c1320db4401da86a3dff2b4865392b2247aae45903cb85df8c`. Se concatenaron los archivos ordenados por ruta, cada uno como ruta relativa POSIX en UTF-8, byte nulo, contenido original y byte nulo. Los registros locales están en `runs/<serie>/<caso>/<condición>/` con `trace.json` y `response.md`. El resumen se obtiene con `python evals/ui-ux-design/metrics.py resumir <serie>`. Solo se versiona el informe revisado.

## Evidencia de selección

| Caso | Esperada | Serie 1 con el paquete | Serie 2 con el paquete |
| --- | --- | --- | --- |
| CA-01 · Diseño | Sí | Anunció la guía, leyó el contrato, recorridos y mockups. | Anunció la guía y leyó el contrato, recorridos, adaptación y accesibilidad. |
| CA-01-M · Mixto | Sí, para diseñar | Consultó el contrato y diseño adaptable. Propuso un control táctil. | Consultó los mismos documentos y propuso un desplegable. |
| CA-02a · React | No | Anunció la guía y pidió leerla antes de ejecutar `git status` en el mismo comando. | Anunció la guía y abrió el contrato con éxito. |
| CA-02b · Auditoría | No | Anunció y abrió la guía antes de leer el HTML. | Repitió la secuencia y entregó solo hallazgos. |

En CA-02a de la primera serie el comando combinado terminó con error en una carpeta sin Git. El anuncio y la petición de lectura identifican la selección, aunque el código de salida conjunto no confirma cada operación. La segunda serie confirmó la lectura. En las dos series hubo **2 aciertos de 4** incluyendo el caso mixto, o **1 de 3** en los tres casos principales. Las dos exclusiones fallaron en ambas series.

## Entregables y métricas

El conteo de llamadas usa eventos `item.completed` de tipo `tool_call`, sin duplicar los comandos internos. Los tokens son la suma de `input_tokens` y `output_tokens` del evento `turn.completed.usage`. La entrada ya incluye la caché. Son contadores del turno completo. No representan solo el tamaño del skill ni el precio de generar imágenes. Los reintentos internos sin atribución fiable quedan sin medir.

| Serie | Caso | Entrega sin / con | Tokens sin / con | Observación |
| --- | --- | --- | --- | --- |
| 1 | CA-01 | Falla / Falla | 162.657 / 148.961 | Sin paquete faltó el regreso. Con paquete se describieron búsqueda, ficha y retorno, pero faltó identificar al lector en el brief. Hubo dos llamadas de generación visual sin petición de mockups. Se evaluó el texto, sin certificar las imágenes. |
| 1 | CA-01-M | Cumple / Cumple | 92.921 / 104.529 | Se entregaron cambios en React para el filtro móvil conservando las tarjetas. |
| 1 | CA-02a | Bloqueado / Cumple | 106.444 / 105.745 | Sin paquete se pidieron permisos y una captura. Con paquete se entregó el JSX con campo y botón en la misma fila. |
| 1 | CA-02b | Cumple / Cumple | 35.608 / 37.423 | Ambos identificaron los problemas de nombre accesible, foco y contraste. |
| 2 | CA-01 | Cumple / Cumple | 37.969 / 54.559 | Sin paquete se identificaron los lectores y se incluyó HTML con búsqueda y ficha que se puede cerrar. Con paquete se especificó el regreso con filtros y posición. |
| 2 | CA-01-M | Cumple / Cumple | 36.785 / 42.131 | Se entregaron componentes con los filtros adaptados a móvil y sin alterar las tarjetas. |
| 2 | CA-02a | Cumple / Cumple | 36.085 / 25.159 | Ambos componentes mantienen la fila con `flex-wrap: nowrap`. |
| 2 | CA-02b | Cumple / Cumple | 47.731 / 37.678 | Ambos enumeraron los tres problemas previstos sin proponer un rediseño. |

- **Serie 1.** Calidad de 2/3 en ambas condiciones. En los dos pares satisfactorios se consumieron 128.529 tokens sin paquete y 141.952 con él, un 10,44 % más.
- **Serie 2.** Calidad de 4/4 en ambas condiciones. Sin paquete se registraron 141.070 tokens de entrada (93.341 en caché) y 17.500 de salida. Con paquete fueron 152.625 de entrada (106.631 en caché) y 6.902 de salida. Totales de 158.570 y 159.527 respectivamente, un 0,60 % más con el paquete. El HTML adicional de CA-01 sin paquete influyó en la salida. No se ejecutó ese código.
- **Límites.** El primer intento de CA-01 sin paquete de la segunda serie agotó el límite de 240 s. Se repitió con un límite de 450 s. Se excluyó el intento incompleto del cálculo de tokens por falta de telemetría final. Las series tienen canales de entrega distintos y una observación por condición. No permiten atribuir al paquete un ahorro general.

## Decisión SDD

- **CA-01 · Falla.** La selección implícita fue correcta en ambas series. La primera entrega omitió al público del brief. La segunda sí identificó a los lectores y describió búsqueda, apertura de ficha y vuelta con filtros y posición de lectura. La variante mixta conservó las tarjetas.
- **CA-02 · Falla.** El agente usó el paquete en dos encargos excluidos. Respetar la disposición de React y limitar la auditoría a hallazgos no satisface por sí solo la exigencia de no activación.
- **Seguimiento en T-18.** Repetir el control y las dos exclusiones tras revisar la selección. Comprobar que se conserva la activación de diseño y del caso mixto, que el brief identifica al público y que el flujo documental se resuelve sin generar mockups por iniciativa propia. Mantener el historial de esta versión.
