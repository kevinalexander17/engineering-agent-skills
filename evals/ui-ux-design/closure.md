# T-18 · Cierre de ui-ux-design

La [matriz SDD](../../docs/specs/ui-ux-design/tasks.md) reúne evidencia satisfactoria para los 18 criterios. El paquete se incorpora al catálogo para uso local. La publicación y la licencia siguen pendientes.

## Regresión rápida

Se repitieron diez de los [32 escenarios](activation.md) con el paquete de prefijo SHA-256 `6fb05828a7`. Se usó Codex CLI con gpt-6.3-astra, esfuerzo bajo y descripciones visibles. Una ejecución implícita por escenario. Para comparar se repitieron seis controles con distinta configuración previa y se conservaron cuatro controles históricos compatibles.

| Casos | Resultado observado en T-18 |
| --- | --- |
| CA-01 y CA-01-M | Brief con lectores, búsqueda, ficha y regreso con filtros y posición. En el caso mixto, filtro móvil encima de las tarjetas y JSX de tarjetas conservado. |
| CA-02a y CA-02b | Sin activar el paquete. React mantuvo una fila. La auditoría indicó falta de nombre, foco invisible y contraste 2,85 a 1. |
| CA-03 y CA-12 | Error asociado al campo con prueba de recuperación. Referencia inaccesible declarada y dos libros ficticios. |
| CA-04 y CA-07 | Justifica la estética provisional para lectores nuevos y la prioridad del campo frente a los resultados. Reutiliza estilos y distingue el espacio provisional. |
| CA-14-L | Leyó el contrato y solo devolvió cabecera, campo Buscar, filtros y resultados. |
| CA-17-L | Leyó el contrato en los tres turnos. Se comprobaron las dos copias idénticas al original. Tras la segunda, enlazó la captura con defectos, explicó el solapamiento en L03 y terminó sin pedir otra imagen. |

Cumplieron 10/10 entregas y 10/10 decisiones de selección, incluidas las dos exclusiones. Los controles cumplieron 4/10. Entre esos cuatro pares satisfactorios se midieron 132.735 tokens sin paquete y 133.851 con él (+0,84 %). Se revisó el código entregado sin ejecutar una aplicación React.

## Balance acumulado

Una observación por escenario y condición. Se conserva la evidencia anterior a las correcciones en los informes de cada etapa. Los 22 escenarios restantes proceden de series anteriores, por lo que el total describe la evidencia acumulada de la biblioteca. Solo la muestra anterior se repitió en T-18.

| Grupo | Calidad sin / con | Pares satisfactorios | Tokens sin / con en esos pares |
| --- | --- | ---: | ---: |
| [Selección](selection.md) | 3/4 · 4/4 | 3 | 119.682 / 106.448 |
| [Diseño documental](documentary.md) | 13/19 · 19/19 | 13 | 247.402 / 413.069 |
| [Mockups](visual.md) | 4/5 · 5/5 | 4 | 55.739 / 113.165 |
| [Recuperación](recovery.md) | 3/4 · 4/4 | 3 | 99.481 / 177.937 |
| Total | 23/32 · 32/32 | 23 | 522.304 / 810.619 |

Selección esperada en 32/32. Nueve mejoras frente al control en CA-01, CA-03, CA-04, CA-06-L, CA-07, CA-12, CA-12-U, CA-16 y CA-17-L. Ningún caso donde solo el control cumpliera. Los totales de los 32 escenarios, incluidos fallos, son 685.532 tokens sin paquete y 1.150.578 con él.

**ERR-04 sigue abierto.** En los 23 pares con calidad equivalente se consumieron 288.315 tokens adicionales (+55,20 %). Priorizar las lecturas en recuperación y mockups. Los conteos incluyen entrada con caché una vez y salida. No equivalen al precio facturado. El servicio de recuperación reconstruye el contexto en cada turno. T-16 usó captura e inspección asistidas y no demuestra autonomía completa. Una observación por condición no estima estabilidad entre ejecuciones.

## Trazabilidad local

El consolidado local `runs/t18-rapida.json` sigue el [protocolo](protocol.md). T-18 aporta los diez casos anteriores. Para CA-11 se usó correccion-02. Para CA-07-L, CA-09 y CA-10 se usó correccion-04. Los demás provienen de t15-cierre, t16-correctiva y t17-correctiva con sus [correcciones](corrections.md). Se comprobaron petición, proyecto inicial, CLI, modelo, argumentos e inventario dentro de cada par. Las invocaciones explícitas quedan fuera.

Con los registros locales disponibles, ejecutar `python evals/ui-ux-design/metrics.py resumir t18-rapida`. Los archivos de ejecución no se distribuyen con el paquete. Para una evaluación nueva, seguir el protocolo y conservar las series por separado.
