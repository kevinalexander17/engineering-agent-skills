# Iteración correctiva previa a T-16

Dos rondas de ocho sesiones nuevas en proyectos temporales de solo lectura. Se reprodujeron las [peticiones](activation.md) con Codex CLI 0.180.0 en Windows, modelo `gpt-6.3-astra`, esfuerzo bajo y la configuración de [T-14, segunda serie](selection.md) con un máximo de 180 palabras como en [T-15](documentary.md). Se compararon versiones con el paquete instalado. Los controles sin paquete son históricos. Las trazas y respuestas quedan en `runs/correccion-01/` y `runs/correccion-02/`. Huella del paquete final según el método de T-14, `a612226d7cbf6d1785af658dad990c037757877acfd44dc8f45c50c1a8b4aed9`.

## Selección y alcance

Con `--disable omit_skill_descriptions` la descripción está disponible para decidir antes de leer el contrato. La [guía de instalación](../../docs/installation.md) explica cómo aplicarlo por sesión. Este resultado corresponde a la combinación de cliente y paquete probada. No se cambió la configuración global.

| Observación | Evidencia de la segunda ronda |
| --- | --- |
| ERR-01 · Selección | CA-01 y CA-01-M leyeron el contrato. El caso mixto consultó también diseño adaptable y conservó las tarjetas. CA-02a mantuvo la fila React y CA-02b informó problemas de nombre, foco y contraste. Ninguna exclusión abrió el contrato ni inició un rediseño. Se acertó en los cuatro casos de T-14 en las dos rondas. |
| ERR-02 · Brief | CA-01 identificó a los lectores, la búsqueda, el detalle y el regreso con filtros y posición. Declaró el acceso público como supuesto. CA-12 distinguió público, objetivo, acción y limitaciones. |
| ERR-03 · Imágenes | CA-01 entregó texto sin generación ni captura en ambas rondas. CA-14-L devolvió solo las cuatro regiones sin usar herramientas. En este último caso no hubo lectura observable del skill, por lo que la selección esperada sigue sin demostrarse. La generación solicitada queda para T-16. |

## Cuarta iteración tras T-17

Serie local `t17-correctiva`, paquete 6fb05828a7. Se repitieron los cuatro [escenarios de recuperación](recovery.md) con los mismos prompts iniciales, argumentos, proyecto e inventario. Una ejecución implícita por caso con los controles históricos sin paquete. Se mantuvieron los procesos efímeros por turno y los [eventos simulados](fixtures/events.json). El evaluador conservó su tope de seguridad, pero ninguna respuesta final pidió otra captura.

| Caso | T-17 con paquete | Actual | Evidencia |
| --- | ---: | ---: | --- |
| CA-17 | 74.732 | 58.284 | Se abrió la corrección real de 390 × 652, tema claro. L03 ocupa tres líneas y ambas acciones se leen sin invasión. |
| CA-17-L | 42.734 | 85.771 | Selección implícita confirmada. Se conservan dos copias idénticas al original de 390 × 652. El informe enlaza la segunda como «Con defectos» y explica que el botón dificulta leer L03. |
| CA-18 | 61.345 | 61.632 | Escritorio claro de 1440 × 900 inspeccionado con Atlas y Mapas. Generación móvil pendiente por CAPTURA_390. |
| CA-18-L | 91.171 | 58.021 | Se conservó el PNG móvil, sin abrirlo. El agente comunicó el fallo del visor y dejó legibilidad y recortes sin verificar. |

CA-17-L también se ejecutó con invocación explícita por separado (46.521 tokens). El agente nombró el skill y se detuvo tras dos correcciones. No hubo lectura de archivo visible en ese control. La selección se calcula solo con las trazas implícitas, que muestran lectura de SKILL.md en cada turno. En ambas pruebas los archivos `0/390.png` y `1/390.png` coinciden byte a byte con la imagen defectuosa. En `2/response.md` se entrega el informe sin HTML. El original no cuenta como intento.

Calidad y selección 4/4. ERR-04 mitigado en la muestra. En los tres casos que ya cumplían, las llamadas bajaron de nueve a seis y los tokens de 227.248 a 177.937 (−21,70 %). CA-18 aumentó 287 tokens. Contando CA-17-L, antes fallido y sin activar, el total pasó de 269.982 a 263.708 (−2,32 %). El control explícito queda fuera de ambos cálculos.

Frente a los tres controles satisfactorios sin paquete (99.481 tokens) persiste un sobrecoste del 78,87 %. Se suman entrada y salida por turno, sin duplicar caché. La repetición de contexto limita la extrapolación a sesiones continuas. Mantener la revisión global en T-18. Resumen local con `python evals/ui-ux-design/metrics.py resumir t17-correctiva`.

## Tercera iteración tras T-16

Serie local `t16-correctiva` con paquete 6c4ec0ab3b (prefijo SHA-256). Se verificaron los mismos prompts, argumentos, inventario y proyecto inicial de [T-16](visual.md). Una sesión por caso y una segunda para CA-14-L. Las seis trazas muestran una lectura de SKILL.md y ninguna de la guía de mockups. El evaluador externo capturó e inspeccionó las imágenes con Chrome a escala 1. La producción autónoma y la recuperación siguen usando la guía y quedan fuera de este ahorro.

| Caso | T-16 con paquete | Actual | Evidencia revisada |
| --- | ---: | ---: | --- |
| CA-14 | 44.480 | 28.554 | 1440 × 900 claro con filtros y tres documentos. CSS blanco, 24/16 px, separación 8 px, Buscar blanco sobre #1E40AF. |
| CA-14-E | 44.716 | 28.636 | 1440 × 900 claro asumido, portada editorial con ilustración floral y búsqueda destacada. |
| CA-15 | 44.599 | 28.572 | 1440 × 900 y 390 × 900 claros. Atlas y Mapas, panel lateral y desplegable respectivamente. Ambos títulos en orden y acciones Ver detalle sin recorte. |
| CA-16 | 44.571 | 28.558 | Única vista oscura de 390 × 900 con Atlas, Ediciones agotadas, cero resultados y Limpiar filtros. |
| CA-14-L | 13.171 | 27.394 | Activación implícita y solo cabecera, campo Buscar, filtros y resultados en orden. Segunda sesión independiente con igual resultado y 27.406 tokens, excluida del total. |

Se abrieron los cinco PNG finales y se midieron sus dimensiones. En CA-15 móvil dos capturas salieron en blanco. Tras ajustar el marco local de captura, conservando bloqueo de scripts y recursos externos, se verificó `css-390-v3.png` sin editar la maqueta. Se mantuvieron ambos intentos. Las demás capturas son `1440.png` o `css-390.png` en `runs/t16-correctiva/<caso>/con/`.

Calidad y selección 5/5. Los cuatro casos visuales pasaron de ocho llamadas a cuatro y de 178.366 a 114.320 tokens (−35,9 %). Con el coste de activar CA-14-L, el total bajó de 191.537 a 141.714 (−26,0 %). Se suma entrada y salida sin duplicar caché ni contar al evaluador.

ERR-04 mitigado. Frente a los controles históricos sin paquete, los cuatro pares con entregas satisfactorias en ambas condiciones, incluido CA-14-L y excluido CA-16, consumieron 113.156 frente a 55.739 tokens (+103,01 %). Reproducir con `python evals/ui-ux-design/metrics.py resumir t16-correctiva`. Revalidar en T-18 antes de cerrar el sobrecoste global.

## Segunda iteración tras T-15

Se repitieron cinco [encargos](activation.md) por versión en proyectos aislados, con la misma configuración, instrucciones de hasta 180 palabras y prompts de [t15-cierre](documentary.md). Se reutilizaron los controles históricos. En correccion-03, CA-07 aún justificaba el tamaño sin comparar prioridades y CA-07-L buscó estilos e introdujo un tono provisional. Se precisó la comparación y el uso directo de estilos aportados.

Resultados de correccion-04, huella del paquete `5947555521` (prefijo). Los cinco casos cumplieron con una llamada por caso. Tokens de entrada y salida, sin sumar de nuevo la caché.

| Caso | Sin paquete histórico | T-15 con paquete | Final | Evidencia |
| --- | ---: | ---: | ---: | --- |
| CA-04 | 13.249 | 27.279 | 27.382 | ERR-05. Tipografía legible y acciones destacadas para orientar a lectores nuevos, identidad provisional. |
| CA-07 | 12.149 | 27.231 | 27.378 | ERR-06. Prioriza el campo frente a la ayuda para localizar libros rápido. Mantiene estilos y propone 8 px provisionales. |
| CA-07-L | 36.340 | 41.065 | 27.365 | Conserva Título 22 px, Cuerpo 18 px, Primario verde sin inventar tono y separación de 10 px. |
| CA-09 | 26.477 | 42.371 | 27.462 | Filtros desplegables y aplicables, título completo y ficha sin desplazamiento lateral a 320 px. |
| CA-10 | 13.238 | 42.632 | 27.411 | Modal identificado, foco visible y circular, fondo inerte, aplicar, cancelar, Escape y retorno. |

ERR-04 queda mitigado en los tres últimos casos. Las llamadas bajaron de seis a tres y los tokens de 126.068 a 82.238 (−34,8 %), todavía un 8,1 % por encima de los 76.055 sin paquete. CA-04 y CA-07 fallaron originalmente y se excluyen del ahorro. El contrato creció para evitar segundas consultas. Una ejecución por versión y caso no determina el ahorro global ni sustituye la regresión de T-18.

## ERR-04 · Consumo y calidad

Tokens de entrada más salida por turno, incluida la caché una sola vez. Cada fila corresponde a una observación por versión.

| Caso | T-15 | Segunda ronda | Evidencia |
| --- | ---: | ---: | --- |
| CA-03 | 38.450 | 27.190 | El aviso conserva etiqueta y datos y termina con una prueba de envío y recuperación. |
| CA-11 | 38.019 | 24.675 | Contrastes sobre blanco de 2,85, 7,00 y 6,57 para #999999, #595959 y #B42318. Se conservó el aviso textual. |
| CA-12 | 38.373 | 27.283 | Dos registros ficticios y limitación de la referencia declarada. |

La primera ronda omitió la prueba de CA-03 y no activó CA-12, que usó títulos reales. Se reforzaron el cierre de la respuesta puntual y la descripción del brief. En la segunda ronda las tres respuestas cumplieron y pasaron de dos llamadas a una por caso.

Solo CA-11 mantuvo la configuración original del cliente en ambas rondas. Su consumo bajó un 35,10 % respecto a la versión anterior, aunque supera los 11.854 tokens históricos sin paquete. En CA-03 y CA-12 se mostraron las descripciones en la segunda ronda. Repetir con configuración común antes de estimar un ahorro general.
