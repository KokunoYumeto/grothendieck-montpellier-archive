"""Focused replay of original check_external; unrelated models are excluded."""
import argparse
import ast
from datetime import datetime, timezone
import hashlib
from itertools import product
import json
from pathlib import Path


def run():
    here = Path(__file__).resolve().parent
    core_path = here / "sa21_core_models.py"
    checks_path = here / "sa21_check_supports.py"
    core = ast.parse(core_path.read_text())
    checks = ast.parse(checks_path.read_text())
    closure = next(n for n in core.body if isinstance(n, ast.FunctionDef) and n.name == "closure")
    magazine = next(n for n in core.body if isinstance(n, ast.ClassDef) and n.name == "Magasin")
    methods = {"__init__", "magaxioms", "fr", "core"}
    magazine.body = [n for n in magazine.body if isinstance(n, ast.FunctionDef) and n.name in methods]
    assert {n.name for n in magazine.body} == methods
    selected = next(n for n in checks.body if isinstance(n, ast.FunctionDef) and n.name == "check_external")
    namespace = {"product": product}
    module = ast.Module(body=[closure, magazine, selected], type_ignores=[])
    exec(compile(ast.fix_missing_locations(module), "focused_original_external_support", "exec"), namespace)
    result = namespace["check_external"]()
    assert result["faithful"] and result["normalized"] and not result["fully_faithful"]
    assert result["witness"] == [[], ["q"]]
    return dict(result="PASS", original_function_result=result,
                scope="Original check_external161--176; closure and Magasin constructor/magaxioms/fr/core only",
                excluded="run; main; every other witness; graph census; all unrelated imports/methods",
                original_function_explicitly_checks_point_separation=False,
                point_separation_checked_in="external_support_control.py and the complete printed proof",
                source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                               for p in (core_path, checks_path)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    result = run()
    result.update(executor=args.executor, exposure=args.exposure, started_at=started,
                  completed_at=datetime.now(timezone.utc).isoformat(),
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("result", "started_at", "completed_at",
                                            "original_function_result")}))
