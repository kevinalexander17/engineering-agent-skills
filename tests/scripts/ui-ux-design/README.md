# Pruebas de evaluación y portabilidad

Usa Python 3.12 con la biblioteca estándar. Desde la raíz ejecuta el siguiente comando en PowerShell.

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s tests/scripts/ui-ux-design -v
```

Las pruebas comprueban la tabla de casos, el catálogo, las dimensiones de la imagen, los eventos simulados y los cálculos de [metrics.py](../../../evals/ui-ux-design/metrics.py). Emplean datos inventados y un directorio temporal para la escritura. La inspección visual y la evaluación del agente siguen el [protocolo](../../../evals/ui-ux-design/protocol.md).

## Portabilidad del paquete

Para repetir solo T-13, ejecuta desde la biblioteca el [validador de estructura](../../structure/validate.py) con las dependencias de [CONTRIBUTING.md](../../../CONTRIBUTING.md) y después la [prueba aislada](test_portability.py).

```powershell
.\.venv\Scripts\python.exe tests/structure/validate.py
.\.venv\Scripts\python.exe -B -m unittest discover -s tests/scripts/ui-ux-design -p test_portability.py -v
```

La prueba crea `Proyecto de prueba/.agents/skills/ui-ux-design/` en un directorio temporal. Compara rutas y bytes, verifica los enlaces Markdown locales simples y resuelve los alias del JSON de diseño, incluidos los valores compuestos. Comprueba también los errores de capitalización, las rutas ausentes o externas y los alias rotos o circulares. Al finalizar retira la copia temporal.

Estas comprobaciones se ejecutan en la biblioteca. El consumidor solo necesita el paquete. La selección en Codex requiere una [prueba independiente](../../../docs/installation.md).
