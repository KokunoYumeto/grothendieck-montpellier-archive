"""Replay only SA21's Boolean-noncograph input and ortholattice checks.

The original main(), other witnesses, magazine constructor and graph census
are not executed. Exact original files are retained beside this runner.
"""
import argparse
import ast
from datetime import datetime, timezone
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


def run():
    here = Path(__file__).resolve().parent
    core_path = here / "sa21_supports_core.py"
    checks_path = here / "sa21_check_supports.py"
    core = ast.parse(core_path.read_text())
    checks = ast.parse(checks_path.read_text())
    namespace = {"combinations": combinations, "product": product}
    chosen = [node for node in core.body
              if isinstance(node, (ast.FunctionDef, ast.ClassDef))
              and node.name in {"bits", "Orthoset"}]
    assert {node.name for node in chosen} == {"bits", "Orthoset"}
    exec(compile(ast.Module(body=chosen, type_ignores=[]), str(core_path), "exec"), namespace)
    check = next(node for node in checks.body
                 if isinstance(node, ast.FunctionDef) and node.name == "check_ortholattice")
    exec(compile(ast.Module(body=[check], type_ignores=[]), str(checks_path), "exec"), namespace)
    main = next(node for node in checks.body
                if isinstance(node, ast.FunctionDef) and node.name == "main")
    inputs = [elt for node in main.body if isinstance(node, ast.For)
              and isinstance(node.iter, ast.List) for elt in node.iter.elts
              if isinstance(elt, ast.Tuple) and isinstance(elt.elts[0], ast.Constant)
              and elt.elts[0].value == "Boolean_noncograph"]
    assert len(inputs) == 1
    name, vertices, edges = ast.literal_eval(inputs[0])
    graph = namespace["Orthoset"](vertices, edges)
    lattice = namespace["check_ortholattice"](graph)
    assert lattice["Boolean"] and lattice["closed"] == 8
    return dict(result="PASS", original_model_name=name, original_model=graph.describe(),
                original_ortholattice_output=lattice,
                executed="bits; Orthoset methods called by check_ortholattice; exact Boolean_noncograph tuple",
                excluded="main; check_identity_magasin; other models; graph_census; all unrelated top-level imports",
                source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                               for p in (core_path, checks_path)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = datetime.now(timezone.utc).isoformat()
    result = run()
    result.update(executor=args.executor, exposure=args.exposure, started_at=start,
                  completed_at=datetime.now(timezone.utc).isoformat(),
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("result", "started_at", "completed_at",
                                            "original_ortholattice_output")}))
