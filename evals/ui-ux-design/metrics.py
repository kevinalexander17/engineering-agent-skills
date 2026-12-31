"""Registro local de evaluaciones pareadas. No ejecuta modelos ni puntúa textos."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONDITIONS = ("sin", "con")
COUNTERS = ("entrada", "salida", "cache", "duracion_ms", "llamadas", "reintentos", "defectos")


def cases():
    table = (ROOT / "activation.md").read_text(encoding="utf-8").split("| --- | --- | --- | --- |", 1)[1]
    result = {}
    for line in table.strip().splitlines():
        if not line.startswith("|"):
            break
        key, prompt, selection, expected = (s.strip() for s in line.strip("|").split("|"))
        if (not re.fullmatch(r"CA-\d\d(?:[ab]|-[A-Z])?", key) or key in result
                or not prompt or not expected or selection.split(",")[0] not in ("Sí", "No")):
            raise ValueError(f"Caso inválido o repetido: {key}")
        result[key] = selection.startswith("Sí")
    if {k[:5] for k in result} != {f"CA-{i:02}" for i in range(1, 19)}:
        raise ValueError("La tabla debe cubrir CA-01 a CA-18")
    return result


def template():
    def blank():
        return dict(estado="Pendiente", evidencia="", activado=None, lecturas=None,
                    **dict.fromkeys(COUNTERS))

    return {
        "modelo": "", "configuracion": "", "herramientas": "", "revision": "",
        "fuente_tokens": None,
        "casos": {key: {side: blank() for side in CONDITIONS} for key in cases()},
    }


def validate(row):
    if row["estado"] not in ("Pendiente", "Bloqueado", "Cumple", "Falla"):
        raise ValueError("Estado desconocido")
    if row["estado"] != "Pendiente" and not (row["evidencia"] or "").strip():
        raise ValueError("Falta evidencia o motivo de bloqueo")
    if row["activado"] is not None and type(row["activado"]) is not bool:
        raise ValueError("Activación inválida")
    for field in COUNTERS:
        n = row[field]
        if n is not None and (type(n) is not int or n < 0):
            raise ValueError(f"Medición inválida: {field}")
    if row["cache"] is not None and (row["entrada"] is None or row["cache"] > row["entrada"]):
        raise ValueError("La caché debe estar incluida en la entrada")


def summary(data):
    expected = cases()
    if set(data["casos"]) != set(expected):
        raise ValueError("Los casos no corresponden a esta versión de la tabla")
    if not all(data[k].strip() for k in ("modelo", "configuracion", "herramientas", "revision")):
        raise ValueError("Completa el entorno común de esta repetición")
    pairs, selected, blocked = [], [], []
    regressions, gains = [], []
    for key, sides in data["casos"].items():
        if set(sides) != set(CONDITIONS):
            raise ValueError(f"Falta una condición o hay una condición desconocida en {key}")
        base, skill = rows = tuple(sides[side] for side in CONDITIONS)
        for row in rows:
            validate(row)
            if any(row[k] is not None for k in ("entrada", "salida", "cache")) and not data["fuente_tokens"]:
                raise ValueError("Falta la fuente de telemetría")
        if base["activado"] is True:
            raise ValueError(f"{key}: línea base contaminada")
        if skill["activado"] is not None:
            selected.append(skill["activado"] == expected[key])
        if any(row["estado"] == "Bloqueado" for row in rows):
            blocked.append(key)
        if all(row["estado"] in ("Cumple", "Falla") for row in rows):
            pairs.append(rows)
            if base["estado"] != skill["estado"]:
                (gains if skill["estado"] == "Cumple" else regressions).append(key)

    def rate(flags):
        return {"aciertos": sum(flags), "n": len(flags),
                "porcentaje": round(100 * sum(flags) / len(flags), 2) if flags else None}

    def totals(group, fields):
        measured = [pair for pair in group if all(row[k] is not None for row in pair for k in fields)]
        return {"pares": len(measured), **{
            side: sum(pair[i][k] for pair in measured for k in fields) if measured else None
            for i, side in enumerate(CONDITIONS)
        }}

    passed = [pair for pair in pairs if all(r["estado"] == "Cumple" for r in pair)]
    cost = totals(passed, ("entrada", "salida"))
    cost["ahorro_pct"] = round(100 * (cost["sin"] - cost["con"]) / cost["sin"], 2) if cost["sin"] else None
    return {
        "casos": len(expected), "pares_evaluados": len(pairs), "bloqueados": blocked,
        "calidad": {s: rate([pair[i]["estado"] == "Cumple" for pair in pairs])
                    for i, s in enumerate(CONDITIONS)},
        "mejoras": gains, "regresiones": regressions,
        "seleccion_con_skill": rate(selected),
        "totales_por_metrica": {k: totals(pairs, (k,)) for k in COUNTERS},
        "tokens_en_pares_satisfactorios": cost,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accion", choices=("crear", "resumir"))
    parser.add_argument("serie", help="Nombre de repetición, por ejemplo r01")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", args.serie):
        parser.error("Usa letras, números, guion o guion bajo")
    path = ROOT / "runs" / f"{args.serie}.json"
    try:
        if args.accion == "crear":
            data = template()
            path.parent.mkdir(exist_ok=True)
            with path.open("x", encoding="utf-8") as stream:
                json.dump(data, stream, ensure_ascii=False, indent=2)
            print(path.name)
        else:
            data = json.loads(path.read_text(encoding="utf-8-sig"))
            print(json.dumps(summary(data), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
