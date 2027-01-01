# Engineering Agent Skills

Biblioteca de skills reutilizables para diseñar, implementar y revisar software con agentes. Cada paquete incluye sus instrucciones y los recursos que necesita para funcionar en otro repositorio. Los ejemplos usan datos sintéticos.

**Estado actual** · Fase 2. `ui-ux-design` está disponible para pruebas locales. La licencia se decidirá antes de publicar.

## Cómo empezar

- Para proponer un cambio, sigue el [flujo SDD](docs/sdd-workflow.md) y consulta las [convenciones de contribución](CONTRIBUTING.md).
- Para crear un paquete, parte de la [plantilla](templates/skill/SKILL.md) y revisa la [guía de desarrollo](docs/skill-development.md).
- Para reutilizar un skill, consulta la [instalación en otro proyecto](docs/installation.md).
- Para medir si mejora el resultado, sigue la [estrategia de evaluación](docs/evaluation-strategy.md).

## Catálogo

Los paquetes con enlace están disponibles. Las demás filas indican prioridades de desarrollo. Consulta el [informe de calidad y consumo](evals/ui-ux-design/closure.md) antes de adoptar el primer paquete. En los pares de calidad equivalente consumió un 55,2 % más de tokens.

| Prioridad | Skill | Resultado esperado |
| --- | --- | --- |
| P0 | [ui-ux-design](.agents/skills/ui-ux-design/SKILL.md) | Brief, navegación, tokens, estados y mockups de alta fidelidad |
| P0 | `frontend-development` | Interfaz React y TypeScript con datos simulados y pruebas |
| P0 | `frontend-review` | Hallazgos de UX y accesibilidad con evidencia |
| P1 | `api-design` | Contratos OpenAPI con ejemplos |
| P1 | `backend-architecture` | Límites de módulos y decisiones de arquitectura |
| P1 | `spring-boot-development` | Funcionalidades Java con pruebas |
| P1 | `database-design` | Esquema, integridad y migraciones |
| P2 | `ocr-processing` | Extracción de documentos con revisión humana |
| P2 | `security-review` | Hallazgos priorizados y acciones correctivas |
| P2 | `local-deployment` | Despliegue local reproducible |
| P3 | `mobile-development` | Interfaz móvil integrada con la API |

## Mapa del repositorio

| Ruta | Contenido |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Instrucciones para agentes que mantienen la colección |
| [.agents/skills/](.agents/skills/) | Paquetes instalables, uno por carpeta |
| [docs/](docs/) | [Principios](docs/principles.md), procedimientos y decisiones |
| [templates/](templates/) | Modelos de skill, especificación, plan y tareas |
| [evals/](evals/) | Escenarios sintéticos para observar el comportamiento |
| [tests/structure/](tests/structure/) | Comprobaciones automáticas de archivos y metadatos |
| [.github/workflows/](.github/workflows/) | Validación en GitHub Actions |
| [CHANGELOG.md](CHANGELOG.md) | Cambios de la colección |
