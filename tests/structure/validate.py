"""Validate repository conventions, without running any skill code."""

from pathlib import Path
import re
import sys

import yaml


ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / ".agents/skills"
TEMPLATE = ROOT / "templates/skill/SKILL.md"
REQUIRED = (
    "AGENTS.md", "README.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "docs/sdd-workflow.md", "docs/principles.md", "docs/skill-development.md",
    "docs/installation.md", "docs/evaluation-strategy.md", "evals/README.md",
    "templates/specification/spec.md", "templates/specification/plan.md",
    "templates/specification/tasks.md", "templates/skill/SKILL.md",
)


def skill_errors(text, expected_name=None):
    match = re.fullmatch(r"---\n(.*?)\n---[ \t]*\n(.*)", text, re.DOTALL)
    if not match:
        return ["se esperaba un encabezado YAML entre dos líneas --- y un cuerpo"]
    try:
        meta = yaml.safe_load(match[1])
    except yaml.YAMLError as exc:
        return [f"YAML inválido en el encabezado ({type(exc).__name__})"]
    if not isinstance(meta, dict):
        return ["el encabezado debe ser un mapa YAML"]

    errors = []
    name = meta.get("name")
    description = meta.get("description")
    if not isinstance(name, str) or len(name) > 64 or not re.fullmatch(
        r"[a-z0-9]+(?:-[a-z0-9]+)*", name
    ):
        errors.append("name debe usar kebab-case y tener entre 1 y 64 caracteres")
    if expected_name is not None and name != expected_name:
        errors.append("name debe coincidir con el directorio")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        errors.append("description debe tener entre 1 y 1024 caracteres")
    if not match[2].strip():
        errors.append("faltan instrucciones")
    if expected_name and (name == "nombre-del-skill" or "{Acción concreta," in text):
        errors.append("quedan indicaciones de la plantilla")
    return errors


def link_errors(path, text):
    # Only simple inline Markdown links outside fenced and inline code.
    text = re.sub(r"```.*?```|`[^`\n]+`", "", text, flags=re.DOTALL)
    for href in re.findall(r"\]\(([^()\s]+)\)", text):
        if href.startswith(("#", "https://", "http://", "mailto:")):
            continue
        target = (path.parent / href.split("#", 1)[0]).resolve()
        base = SKILLS / path.relative_to(SKILLS).parts[0] if path.is_relative_to(SKILLS) else ROOT
        if not target.is_relative_to(base) or not target.exists():
            yield f"enlace inexistente o fuera del paquete: {href}"


def main():
    errors = []
    workflow = ROOT / ".github/workflows/validate-skills.yml"
    try:
        yaml.load(workflow.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    except (OSError, yaml.YAMLError) as exc:
        errors.append(f"{workflow.name}: {exc}")
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            errors.append(f"falta {name}")
    packages = []
    if not SKILLS.is_dir():
        errors.append("falta .agents/skills/")
    else:
        for entry in SKILLS.iterdir():
            if entry.name == ".gitkeep":
                continue
            if entry.is_symlink() or not entry.is_dir() or not (entry / "SKILL.md").is_file():
                errors.append(f"{entry.relative_to(ROOT)} debe ser un paquete con SKILL.md")
            else:
                packages.append(entry)

    docs = list(ROOT.glob("*.md"))
    for folder in ("docs", "templates", "evals", ".agents/skills"):
        docs.extend((ROOT / folder).rglob("*.md"))
    for path in sorted(docs):
        rel = path.relative_to(ROOT)
        if rel.parts[0] == "evals" and "runs" in rel.parts:
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            errors.append(f"{rel}: se esperaba un archivo local")
            continue
        text = path.read_text(encoding="utf-8")
        if path == TEMPLATE:
            issues = skill_errors(text)
        elif path.is_relative_to(SKILLS) and path.name == "SKILL.md":
            issues = skill_errors(text, path.parent.name)
            if path.parent not in packages:
                issues.append("el paquete debe estar directamente en .agents/skills/")
        else:
            issues = []
        issues.extend(link_errors(path, text))
        errors.extend(f"{rel}: {issue}" for issue in issues)

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Estructura correcta. Plantilla validada. Paquetes encontrados: {len(packages)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
