# Contribuir

## Proponer un cambio

1. Revisa el catálogo y busca si un skill existente ya cubre el caso. Para una capacidad nueva, identifica una petición que deba activarla y otra parecida que quede fuera.
2. Aplica el [flujo SDD](docs/sdd-workflow.md) y acuerda el resultado observable antes de implementar. Para correcciones de redacción basta con describir y revisar el cambio.
3. Copia [la plantilla](templates/skill/SKILL.md) a `.agents/skills/<nombre>/SKILL.md`. Sustituye las indicaciones entre llaves. Sigue la [guía de desarrollo](docs/skill-development.md).
4. Añade los casos sintéticos en `evals/<nombre>/`. Si incorporas ejecutables, documenta los requisitos y sus pruebas en `tests/scripts/<nombre>/`.
5. Cuando el paquete esté listo, enlázalo desde el [catálogo](README.md) e indica su estado. Registra los cambios visibles en [Sin publicar](CHANGELOG.md).

## Validar en local

Usa Python 3.12 y un entorno virtual. En PowerShell, desde la raíz, prepara el entorno una vez.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tests/structure/requirements.txt
```

En cada cambio ejecuta el validador y revisa el estado de Git.

```powershell
.\.venv\Scripts\python.exe tests/structure/validate.py
git status --short
```

En Linux o macOS usa `python3` para crear el entorno y `.venv/bin/python` en los demás comandos. La [automatización](.github/workflows/validate-skills.yml) ejecuta el mismo validador. Es normal obtener cero paquetes en la fase inicial.

El validador revisa archivos base, metadatos, nombres y enlaces Markdown relativos simples. El [descubrimiento en Codex](docs/installation.md) y las [evaluaciones de comportamiento](docs/evaluation-strategy.md) requieren evidencia propia.

## Preparar la revisión

- Agrupa cambios por objetivo. Para commits usa un resumen breve, por ejemplo `docs(sdd): aclarar criterios de aceptación` o `feat(ui-ux-design): definir estados de formularios`.
- Describe qué cambia, qué criterios cubre, cómo lo comprobaste y qué queda pendiente. Señala si una actualización exige modificar proyectos consumidores.
- Revisa que los ejemplos sean sintéticos y que las capturas, rutas y logs estén libres de información privada.
