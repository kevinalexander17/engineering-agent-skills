"""Pruebas de las mediciones y recursos de evaluación, sin invocar modelos."""
import importlib.util
import json
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3] / "evals/ui-ux-design"
SPEC = importlib.util.spec_from_file_location("metrics", ROOT / "metrics.py")
metrics = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(metrics)


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.data = metrics.template()
        self.data.update(modelo="prueba", configuracion="fija", herramientas="local",
                         revision="prueba", fuente_tokens="sintética")
        self.pair = self.data["casos"]["CA-03"]

    def complete(self):
        for row in self.pair.values():
            row.update(estado="Cumple", evidencia="Prueba sintética", entrada=800,
                       salida=200, cache=100)
        self.pair["con"].update(entrada=650, activado=True)

    def test_matrix_and_exclusions(self):
        expected = metrics.cases()
        self.assertEqual(len(expected), 32)
        self.assertEqual({k for k, value in expected.items() if not value}, {"CA-02a", "CA-02b"})
        self.assertTrue(all(f"CA-{n:02}" in expected for n in range(1, 19) if n != 2))
        self.data["casos"]["CA-02a"]["con"]["activado"] = False
        self.data["casos"]["CA-02b"]["con"]["activado"] = True
        result = metrics.summary(self.data)
        self.assertEqual(result["seleccion_con_skill"]["porcentaje"], 50)
        self.assertIsNone(result["calidad"]["con"]["porcentaje"])

    def test_paired_cost_excludes_cache_double_count(self):
        self.complete()
        result = metrics.summary(self.data)
        self.assertEqual(result["tokens_en_pares_satisfactorios"],
                         {"pares": 1, "sin": 1000, "con": 850, "ahorro_pct": 15})
        self.assertEqual(result["calidad"]["con"]["n"], 1)
        self.pair["con"]["entrada"] = 900
        self.assertEqual(metrics.summary(self.data)["tokens_en_pares_satisfactorios"]["ahorro_pct"], -10)

    def test_regression_block_and_missing_measurement(self):
        self.complete()
        self.pair["con"]["estado"] = "Falla"
        result = metrics.summary(self.data)
        self.assertEqual(result["regresiones"], ["CA-03"])
        self.assertEqual(result["calidad"]["con"]["porcentaje"], 0)
        self.assertIsNone(result["tokens_en_pares_satisfactorios"]["ahorro_pct"])
        self.pair["con"]["estado"] = "Bloqueado"
        self.assertEqual(metrics.summary(self.data)["pares_evaluados"], 0)
        self.pair["con"].update(estado="Cumple", salida=None)
        self.assertEqual(metrics.summary(self.data)["tokens_en_pares_satisfactorios"]["pares"], 0)
        self.pair["sin"].update(entrada=0, salida=0, cache=0)
        self.pair["con"]["salida"] = 200
        self.assertIsNone(metrics.summary(self.data)["tokens_en_pares_satisfactorios"]["ahorro_pct"])

    def test_invalid_measurements_and_baseline(self):
        for field, value in [("cache", 801), ("entrada", -1), ("salida", True),
                             ("activado", True), ("evidencia", "")]:
            with self.subTest(field=field):
                self.complete()
                with patch.dict(self.pair["sin"], {field: value}), self.assertRaises(ValueError):
                    metrics.summary(self.data)
        self.data["fuente_tokens"] = None
        with self.assertRaises(ValueError):
            metrics.summary(self.data)

    def test_cli_creates_and_summarizes_a_pair(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "activation.md").write_bytes((ROOT / "activation.md").read_bytes())
            path = root / "runs/r01.json"
            with patch.object(metrics, "ROOT", root), patch("builtins.print") as output:
                with patch("sys.argv", ["metrics.py", "crear", "r01"]):
                    metrics.main()
                    self.assertEqual(json.loads(path.read_text(encoding="utf-8")), metrics.template())
                    self.complete()
                    path.write_text(json.dumps(self.data), encoding="utf-8")
                    with patch("sys.stderr"), self.assertRaises(SystemExit):
                        metrics.main()
                with patch("sys.argv", ["metrics.py", "resumir", "r01"]):
                    metrics.main()
                report = json.loads(output.call_args.args[0])
                self.assertEqual(report["pares_evaluados"], 1)
                self.assertEqual(report["tokens_en_pares_satisfactorios"]["ahorro_pct"], 15)

    def test_catalog_and_mobile_events(self):
        fixtures = ROOT / "fixtures"
        catalog = json.loads((fixtures / "catalog.json").read_text(encoding="utf-8"))
        books = catalog["resultados"]
        ids = {b["id"] for b in books}
        self.assertEqual(len(ids), len(books))
        self.assertEqual(books[catalog["por_pagina"] + 5]["id"], "L12")
        for sample in catalog["muestras"].values():
            self.assertTrue(set(sample) <= ids)
        self.assertEqual(catalog["muestras"]["CA-16"], [])
        self.assertEqual(catalog["muestras"]["CA-17"][1], "L03")
        png = (fixtures / "mobile.png").read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", png[16:24]), (390, 652))
        events = json.loads((fixtures / "events.json").read_text(encoding="utf-8"))
        self.assertEqual(set(events), {"CA-17-L", "CA-18", "CA-18-L"})
        self.assertEqual([e["intento"] for e in events["CA-17-L"]], [1, 2])
        for e in events["CA-17-L"]:
            self.assertEqual((fixtures / e["archivo"]).read_bytes(), png)
        for key, operation in [("CA-18", "generar"), ("CA-18-L", "inspeccionar")]:
            event, = events[key]
            self.assertEqual((event["operacion"], event["ancho"]), (operation, 390))
            self.assertTrue(event["error"])


if __name__ == "__main__":
    unittest.main()
