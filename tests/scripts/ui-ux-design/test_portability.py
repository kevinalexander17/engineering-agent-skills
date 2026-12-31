"""Prueba el paquete tal como lo recibiría un proyecto sin la biblioteca."""
import json
from pathlib import Path, PureWindowsPath
import posixpath
import re
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
PACKAGE = Path(".agents/skills/ui-ux-design")


def inventory(package):
    files = {}
    for path in package.rglob("*"):
        if path.is_symlink() or path.is_junction():
            raise ValueError(f"Enlace de sistema de archivos: {path.relative_to(package)}")
        if path.is_file():
            files[path.relative_to(package).as_posix()] = path.read_bytes()
    return files


def local_links(package, files):
    """Comprueba enlaces Markdown simples con distinción de mayúsculas incluso en Windows."""
    for name in files:
        if not name.endswith(".md"):
            continue
        text = (package / name).read_text(encoding="utf-8")
        for href in re.findall(r"\]\(([^()\s]+)\)", text):
            if href.startswith(("#", "https://", "http://", "mailto:")):
                continue
            path = href.split("#", 1)[0]
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), path))
            if PureWindowsPath(path).anchor or "\\" in path or target not in files:
                raise ValueError(f"{name} → {href} no resuelve dentro de la copia")
            yield name, target


def resolve_tokens(document):
    """Resuelve alias completos y referencias dentro de valores compuestos."""
    tokens = {}

    def collect(group, prefix=""):
        for key, item in group.items():
            if key.startswith("$"):
                continue
            name = prefix + key
            if "$value" in item:
                tokens[name] = item["$value"]
            else:
                collect(item, name + ".")

    def resolve(value, chain):
        if isinstance(value, dict):
            return {k: resolve(v, chain) for k, v in value.items()}
        if isinstance(value, list):
            return [resolve(v, chain) for v in value]
        if isinstance(value, str) and value.startswith("{") and value.endswith("}"):
            key = value[1:-1]
            if key not in tokens or key in chain:
                raise ValueError("Referencia ausente o circular: " + " → ".join((*chain, key)))
            return resolve(tokens[key], (*chain, key))
        return value

    collect(document)
    return {name: resolve(value, (name,)) for name, value in tokens.items()}


class PortabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temporary = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temporary.cleanup)
        cls.project = Path(temporary.name) / "Proyecto de prueba"
        cls.package = cls.project / PACKAGE
        cls.source = inventory(ROOT / PACKAGE)
        shutil.copytree(ROOT / PACKAGE, cls.package, symlinks=True)
        cls.files = inventory(cls.package)

    def test_only_package_copied(self):
        self.assertEqual(inventory(self.project), {
            (PACKAGE / name).as_posix(): data for name, data in self.source.items()
        })

    def test_links_in_copy(self):
        links = list(local_links(self.package, self.files))
        direct = {target for name, target in links if name == "SKILL.md"}
        self.assertEqual(direct, set(self.files) - {"SKILL.md"})
        self.assertEqual(sum(p.startswith("references/") for p in direct), 7)
        self.assertEqual(sum(p.startswith("assets/") for p in direct), 3)

    def test_reject_invalid_destinations(self):
        with tempfile.TemporaryDirectory() as folder:
            package = Path(folder)
            (package / "guide.md").touch()
            for target in ("Guide.md", "missing.md", "../guide.md"):
                with self.subTest(target=target), self.assertRaises(ValueError):
                    (package / "SKILL.md").write_text(f"[Guide]({target})", encoding="utf-8")
                    list(local_links(package, inventory(package)))

    def test_design_tokens_in_copy(self):
        path = self.package / "assets/design-tokens.example.json"
        values = resolve_tokens(json.loads(path.read_text(encoding="utf-8")))
        self.assertEqual(values["component.primary-button.background"]["hex"], "#1E40AF")
        self.assertEqual(values["component.search.control-gap"], {"value": 8, "unit": "px"})
        self.assertEqual(values["component.search.heading"]["fontFamily"], values["font.ui"])

    def test_reject_missing_and_circular_aliases(self):
        for target in ("{missing}", "{button}"):
            with self.subTest(target=target), self.assertRaises(ValueError):
                resolve_tokens({"button": {"$value": "{action}"}, "action": {"$value": target}})
