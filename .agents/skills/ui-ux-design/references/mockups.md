# Mockups de alta fidelidad

Usa esta guía cuando se pida ver el aspecto final de la interfaz o el brief incluya una entrega visual. Para explorar navegación o estructura basta un esquema si el encargo se limita a eso.

## Fijar la base común

Antes de generar, recupera del brief las decisiones aprobadas. Mantén una única base para todas las imágenes de la misma vista.

| Elemento | Qué fijar |
| --- | --- |
| Tarea y jerarquía | Objetivo de la persona, acción principal, regiones en orden de lectura y controles necesarios. |
| Contenido | Idioma, textos visibles, consulta, filtros activos, orden, registros ficticios y recuentos coherentes. Evita fechas o valores aleatorios que cambien entre capturas. |
| Identidad visual | Componentes, iconos, familias y pesos tipográficos, espaciado y roles de color. Resuelve los tokens del proyecto para cada tema. |
| Recursos | Imágenes y fuentes autorizadas que estén disponibles. Usa contenido sintético para cualquier servicio externo. |

Reutiliza los estilos aprobados aun cuando difieran del ejemplo del paquete. Si faltan valores imprescindibles, documenta los supuestos una vez. Al comparar variantes cambia solo lo que justifiquen el ancho, el tema o el estado.

## Determinar las variantes

Enumera las combinaciones solicitadas de **vista, ancho de referencia, tema y estado**. Entrega una imagen independiente por combinación. Si el pedido deja las variantes abiertas, empieza por la vista principal en su estado habitual e indica el ancho y el tema asumidos.

- **Cambio de ancho.** Conserva la consulta, los filtros, los textos, el orden de resultados y la acción principal. Reorganiza las regiones según la [guía de diseño adaptable](responsive-design.md). Por ejemplo, a 1440 px se pueden mostrar filtros laterales y a 390 px un botón desplegable con el recuento activo.
- **Cambio de tema.** Conserva la jerarquía y usa los roles de superficie, texto, borde y acción del tema correspondiente. Revisa sus pares de contraste.
- **Cambio de estado.** Conserva los datos que siguen vigentes y actualiza los que dependen del estado. Si se pide únicamente una búsqueda sin resultados en tema oscuro, entrega una sola vista oscura. Muestra la consulta, los filtros activos, el mensaje de vacío y «Limpiar filtros». Retira los resultados anteriores y ajusta el recuento a cero.

## Elegir la herramienta según la precisión

| Necesidad | Ruta |
| --- | --- |
| Explorar composición, atmósfera o tratamiento visual con medidas orientativas | Generación de imágenes. |
| Reproducir textos literales, medidas, colores, espaciado o anchos verificables | Maqueta estática HTML/CSS y captura en navegador a escala 1. |
| Combinar ilustración original con controles y contenido precisos | Generar solo la ilustración y componer la interfaz en HTML/CSS para la captura final. |

Comprueba qué herramientas están disponibles. Si falta una, cambia de ruta únicamente si puedes conservar los requisitos. Si el único recurso disponible produce una aproximación, identifica qué precisión queda pendiente.

### Generación de imágenes

Usa el generador de imágenes disponible para la dirección visual. Describe la interfaz de frente, el formato de la vista, la jerarquía, los textos prioritarios, el estado y los elementos constantes. Pide mostrar la interfaz sin marcos de dispositivo ni ambientación salvo que el encargo los requiera.

Al producir una segunda variante, conserva la descripción base e indica los cambios concretos. Si la herramienta admite referencias y hay autorización, usa la primera imagen como apoyo visual. Revisa cada texto y control visible. Una instrucción al generador expresa una intención, no acredita una medida o un color.

### Captura exacta con HTML/CSS

1. Prepara una maqueta temporal aislada del código de producción. Reutiliza el mismo contenido y estilos para todas las variantes. Expresa los cambios de ancho mediante la distribución de la interfaz. Mantén el tema y el estado explícitos, sin depender del reloj o de una API real.
2. Configura el área visible del navegador en píxeles CSS. En Playwright usa [`viewport` y `deviceScaleFactor: 1`](https://playwright.dev/docs/api/class-browser#browser-new-context). Si la altura es libre, elige una que muestre el contenido solicitado. Para una página completa usa `fullPage: true` solo si corresponde al encargo.
3. Espera a que el contenido esté listo. Comprueba la disponibilidad de las fuentes previstas tras [`document.fonts.ready`](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/ready) y que las imágenes relevantes estén cargadas. Verifica textos, anchos, estilos calculados y separaciones en los elementos afectados.
4. En [`page.screenshot`](https://playwright.dev/docs/api/class-page#page-screenshot) selecciona PNG, `scale: "css"` y `animations: "disabled"`. A escala 1 cada píxel CSS corresponde a un píxel del archivo. Para una vista de tamaño fijo captura el área visible sin recortarla.
5. Lee las dimensiones del PNG y abre el archivo. Para 1440 y 390 píxeles de ancho deben existir dos composiciones con esos anchos reales. Reducir una captura de escritorio a 390 píxeles mantiene la distribución de escritorio y no demuestra la adaptación.

## Inspeccionar y corregir cada variante

Abre la imagen que vas a entregar al tamaño de referencia. Si solo puedes ver una miniatura, deja pendiente la inspección a tamaño real. Compara el resultado con el brief y las variantes equivalentes. Vincula cada discrepancia con la vista, el ancho, el tema, el estado y el criterio afectado.

| Qué observar | Si hay un defecto |
| --- | --- |
| Títulos completos, etiquetas legibles y acciones sin recortes ni solapamientos | Permite que el texto ocupe varias líneas, ajusta el espacio o desplaza la acción. Conserva el texto acordado y el ancho solicitado. |
| Jerarquía, alineación, componentes, colores y espaciado | Contrasta los estilos con los tokens aprobados y corrige el elemento que se desvía. Si se exige precisión, mide de nuevo la propiedad. |
| Consulta, filtros, cantidad y orden de resultados, mensajes y tema | Recupera los datos y roles de la base común. Respeta los cambios previstos para cada estado. |

### Límite de correcciones

1. Guarda la versión inicial y conserva las vistas válidas. Registra qué esperabas y qué observaste, por ejemplo «A 390 px, el título del segundo resultado cubre “Ver detalle”».
2. Corrige la causa en la variante afectada. Guarda el resultado por separado y vuelve a abrirlo al mismo tamaño. La generación inicial no consume un intento. Cada corrección del mismo defecto en esa variante cuenta aunque cambies de herramienta.
3. Comprueba el elemento afectado y su entorno. Si ahora se lee el título pero el botón quedó fuera de la imagen, el problema sigue abierto. Si cambiaste estilos compartidos, comprueba también las vistas que puedan verse afectadas antes de sustituirlas.
4. Detente en cuanto se resuelva el defecto o falte un medio para comprobarlo. Si persiste tras **dos correcciones**, conserva la versión inspeccionada que mejor cumpla el brief, identifica el defecto pendiente y explica su impacto. No reinicies el contador al cambiar el nombre del archivo.

### Fallos de generación o de inspección

Si una herramienta falla, identifica la operación y la variante afectadas. Guarda los archivos que sí se obtuvieron. Evita repetir una operación con una dependencia ausente. Si desconoces la causa, informa del síntoma observado. Una alternativa solo sirve si satisface el encargo y puedes comprobarlo.

Asigna un estado a cada variante solicitada según la evidencia del archivo entregado.

| Estado | Cuándo usarlo | Qué comunicar |
| --- | --- | --- |
| Revisada | Se abrió al tamaño de referencia y se comprobaron los criterios visuales aplicables sin defectos pendientes. | Resultado observado y, si hubo corrección, qué se verificó después. |
| Con defectos | La inspección confirmó una discrepancia que persiste en la versión entregada. | Ubicación, efecto, correcciones realizadas y qué falta resolver. |
| Sin inspeccionar | Se generó el archivo, pero no fue posible abrirlo al tamaño requerido o completar una comprobación visual necesaria. | Archivo disponible, impedimento y comprobación pendiente. Conserva cualquier defecto conocido en el informe. |
| Pendiente de generación | Falta la imagen solicitada. | Qué falló, qué variante falta y qué se necesita para producirla. |

Si se obtuvo una imagen nueva que no pudiste inspeccionar, conserva la última versión comprobada y distingue ambas al informar. Una corrección solo queda resuelta tras verificar el resultado.

## Entrega

Muestra cada imagen o enlaza su archivo en el destino acordado. Identifica la pantalla, ancho CSS de referencia, dimensiones reales conocidas, tema y estado. Distingue las propiedades medidas de las apreciaciones visuales y señala las que faltan por verificar.

Si la entrega es parcial, incluye las imágenes disponibles y el estado de cada variante. Por ejemplo, si la captura de 1440 px está revisada y falló la de 390 px, entrega la de escritorio e identifica la móvil como pendiente de generación. Una descripción de la vista móvil no cubre esa entrega.
