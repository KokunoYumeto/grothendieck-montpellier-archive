"""Run only the three inherited weak-primed target blocks, without the broad suite.

The original input remains unchanged and outside the checkpoint. Its exact
SHA-256 and the selected original line scopes are recorded in the result.
Only audited helper methods actually needed by these blocks are loaded.
"""
import ast
import contextlib
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import sys


def run(source):
    raw = source.read_bytes()
    expected = "47ae11874b015d5ebb56549f8635393435b017105c12f905bf030de2ff6bce52"
    assert hashlib.sha256(raw).hexdigest() == expected
    tree = ast.parse(raw.decode(), filename=str(source))
    helpers = {"__init__", "magaxioms", "primed_axioms", "fr", "fc", "fd",
               "restriction", "shadow", "flags"}
    nodes = []
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "itertools":
            nodes.append(node)
        elif isinstance(node, ast.FunctionDef) and node.name == "closure":
            nodes.append(node)
        elif isinstance(node, ast.ClassDef) and node.name == "Magasin":
            node.body = [method for method in node.body
                         if isinstance(method, ast.FunctionDef) and method.name in helpers]
            assert {method.name for method in node.body} == helpers
            assert all(method.end_lineno <= 74 for method in node.body)
            nodes.append(node)
    run_function = next(node for node in tree.body
                        if isinstance(node, ast.FunctionDef) and node.name == "run")
    target_nodes = [node for node in run_function.body
                    if node.lineno >= 121 and node.end_lineno <= 131]
    assert target_nodes[0].lineno == 121 and target_nodes[-1].end_lineno == 131
    selected = ast.Module(body=nodes + target_nodes, type_ignores=[])
    ast.fix_missing_locations(selected)
    namespace = {"__name__": "focused_weak_primed_source"}
    output = io.StringIO()
    started = datetime.now(timezone.utc).isoformat()
    with contextlib.redirect_stdout(output):
        exec(compile(selected, str(source), "exec"), namespace)
    completed = datetime.now(timezone.utc).isoformat()
    models = {}
    for name in ("weak", "negative", "div"):
        model = namespace[name]
        models[name] = {"names": model.names, "incidence_pairs": len(model.le),
                        "refinement_pairs": len(model.ref), "internal_pairs": len(model.intern),
                        "primitive_pairs": len(model.orth), "figures": len(model.F)}
    result = {"source": str(source), "source_sha256": expected,
              "helper_scope": "itertools, closure7–12 and selected Magasin methods within15–74",
              "target_scope": "run statements121–131 only; no other model or broad runner",
              "executor": "root", "started_utc": started, "completed_utc": completed,
              "passed": True, "stdout": output.getvalue(), "models": models,
              "runner_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    Path(__file__).with_name("weak_primed_source_control_results.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run(Path(sys.argv[1]))
