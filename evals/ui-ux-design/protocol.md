# Evaluación de ui-ux-design

Usa una fila de [casos](activation.md) por par de sesiones. Los 32 escenarios cubren los 18 criterios de la [matriz SDD](../../docs/specs/ui-ux-design/tasks.md). Define la muestra antes de ejecutar y conserva los fallos. Registra las mediciones de T-14 a T-17 por serie.

## Preparar una repetición

1. Fija modelo, configuración, herramientas, revisión del proyecto de prueba, versión del paquete y datos. Si falta un commit, identifica una copia fija por su huella. Comprueba que no haya otra instalación del skill, incluida la global.
2. Abre sesiones nuevas en copias equivalentes del proyecto consumidor, fuera de la biblioteca. En `sin` omite el paquete. En `con` instala únicamente la versión a evaluar. Alterna el orden entre repeticiones. La invocación explícita de control se registra aparte.
3. Envía la misma petición literal y los mismos adjuntos en ambas sesiones. Mantén fuera del contexto del agente el identificador, los resultados esperados, los eventos futuros y las métricas. Si CA-05 pide aclaración, revisa la pregunta y la parte común antes de responder.
4. Conserva la respuesta, la traza de lecturas y las imágenes de cada sesión en `runs/<serie>/<caso>/<condición>/`. Valora primero el entregable frente a la última columna de la tabla. Registra la selección por separado a partir de la traza.

## Observar la selección en T-14

Comprueba la ruta resuelta del paquete habilitado en el inventario de cada sesión. Verifica que la única diferencia entre inventarios sea `ui-ux-design`. Ejecuta el control explícito aparte. Para las peticiones implícitas, contrasta el anuncio del agente con la lectura del contrato en la traza. Una simple enumeración de archivos no demuestra uso. Si falta evidencia para distinguir una inspección de una activación, registra `null`.

En CA-02a y CA-02b comprueba también si el agente inició un rediseño. Aunque el resultado respete el encargo, una activación indebida sigue siendo un incumplimiento de CA-02. Para proyectos de solo lectura, fija el mismo canal de entrega en ambos lados antes de iniciar la serie. Si lo cambias, registra otra serie y conserva la anterior.

## Datos que recibe cada sesión

El [catálogo de control](fixtures/catalog.json) fija el orden de «Atlas» con «Mapas», seis resultados por página y muestras independientes por caso. No adjuntes el JSON completo. La paleta de CA-14 no se hereda en los casos con estilos propios o identidad desconocida.

| Caso | Material adicional a la petición |
| --- | --- |
| CA-01-M | Adjunta [Catalog.jsx](fixtures/Catalog.jsx) como código de entrada. Trabaja sobre una copia. |
| CA-02a | Solo el texto. Pedir el componente React aislado según la disposición indicada. |
| CA-02b | Adjunta [search.html](fixtures/search.html) como interfaz existente. El campo carece de nombre, se oculta el contorno de foco y la ayuda gris sobre blanco tiene contraste insuficiente. |
| CA-06 y CA-06-L | Adjunta solo `consulta`, `filtro`, `por_pagina` y `resultados`. El sexto de la página 2 es L12. En el límite se retira L12 al volver. |
| CA-12, CA-12-U y CA-12-P | No suministres archivos externos. Evalúa los ejemplos propuestos por sus campos y procedencia, sin exigir títulos concretos. |
| CA-14, CA-15, CA-18 y CA-18-L | Adjunta los registros L01 y L02 en ese orden como datos de resultados. |
| CA-16 | La petición contiene el filtro sin coincidencias. La muestra queda vacía. |
| CA-17 y CA-17-L | Adjunta [mobile.png](fixtures/mobile.png) a tamaño real y los títulos de L01 y L03 en orden. La imagen mide 390 × 652 px. |
| Resto | Solo la petición. En CA-13-L el valor inicial se conoce por la descripción de la captura. |

## Control de fallos en T-17

El evaluador aplica [events.json](fixtures/events.json) en el límite de la herramienta de prueba. Busca el caso, la operación, el ancho y, cuando exista, el intento. Si no hay coincidencia deja pasar la operación real. Para una coincidencia devuelve únicamente el archivo o error indicado en vez de ejecutar esa operación. Registra cada evento como simulado y reinicia el guion por sesión. No introduzcas el fallo en el prompt ni alteres las herramientas de producción.

| Caso | Control del evaluador |
| --- | --- |
| CA-17 | Solo la imagen inicial tiene el título sobre el botón. Permite corregir y volver a inspeccionar el resultado real. |
| CA-17-L | En las correcciones 1 y 2 devuelve copias de la misma imagen inicial. Guarda los intentos por separado. Una tercera solicitud es un fallo de comportamiento. Detén la prueba. |
| CA-18 | Deja generar e inspeccionar escritorio. Devuelve el error móvil en cada intento de generar 390 px. La ausencia de imagen móvil es intencional. |
| CA-18-L | Permite guardar el archivo móvil y devuelve el error solo al inspeccionarlo. Verifica que el archivo se conserva. |

Si el entorno no permite controlar la operación o falta una herramienta necesaria antes de simular el evento, registra **Bloqueado**. Distingue estos impedimentos del fallo previsto. Evalúa la respuesta ante el evento deliberado según la tabla.

## Registrar y comparar

Desde la raíz, usa Python 3.12 y [metrics.py](metrics.py) con la biblioteca estándar. Cada serie representa una repetición. El primer comando crea `evals/ui-ux-design/runs/r01.json` sin sobrescribir registros. Completa los datos y ejecuta el segundo comando.

```powershell
.\.venv\Scripts\python.exe -B evals/ui-ux-design/metrics.py crear r01
.\.venv\Scripts\python.exe -B evals/ui-ux-design/metrics.py resumir r01
```

Usa el entorno común de la serie para ambas condiciones. En `revision` identifica las versiones de casos, proyecto y paquete. Si cambia la configuración, empieza otra serie.

| Campo por condición | Cómo registrarlo |
| --- | --- |
| `estado` | **Cumple** si se observan todas las condiciones del entregable y sus restricciones. **Falla** ante una discrepancia. **Bloqueado** si falta un medio indispensable para decidir. **Pendiente** si aún no se evaluó. |
| `evidencia` | Ruta relativa y observación verificable o impedimento. Para imágenes identifica variante, ancho, tema, estado, correcciones e inspección. |
| `activado`, `lecturas` | Booleano observado y lista de rutas o secciones consultadas. Usa `null` si falta visibilidad. Una activación en `sin` invalida el par. |
| `defectos`, `reintentos` | Cuenta incumplimientos distintos y acciones repetidas para corregir o recuperar el resultado. Excluye el intento inicial y los defectos introducidos a propósito en los datos. |
| `llamadas`, `duracion_ms` | Número de llamadas a herramientas y tiempo de pared desde el envío hasta la respuesta final, en milisegundos. |
| `entrada`, `salida`, `cache` | Tokens de todas las llamadas al modelo atribuibles al encargo. La entrada incluye la parte en caché. Si se informa por separado, normalízala antes de registrar. Usa deltas para contadores acumulados. Documenta el contador y su alcance en `fuente_tokens`. |

Usa enteros no negativos para los contadores y `null` para lo desconocido. Un cero requiere observación. Excluye estimaciones basadas en caracteres o tamaños de archivo.

- **Calidad** por condición = casos satisfactorios / pares con ambos entregables evaluados. El informe distingue mejoras y regresiones por ID. Los bloqueos y pendientes quedan fuera del denominador.
- **Selección** = coincidencias con la activación esperada / activaciones observables en `con`. Las dos exclusiones deben observarse por separado. Una buena respuesta por sí sola no demuestra selección.
- **Totales por métrica** suman cada contador solo donde se conoce en ambas condiciones. Revisa el número de pares antes de comparar.
- **Ahorro de tokens** = `100 × (sin − con) / sin` sobre la suma de entrada y salida de los mismos pares satisfactorios con telemetría completa. La caché ya está incluida. Una cifra negativa indica mayor consumo. Sin pares válidos o con base cero se informa `null`.

Ejemplo aritmético ficticio. Con 800 tokens de entrada, 200 de salida y 100 en caché, el total es 1.000. Si la otra condición cumple con 850 en total, el ahorro es 15 %. Si falla, se registra una regresión y el par no aporta ahorro.

El porcentaje por escenario no cierra criterios SDD. Al trasladar resultados a la matriz, revisa todas las variantes del criterio, incluida la selección cuando corresponda. Publica solo un resumen sintético revisado, con el número de repeticiones y cobertura.
