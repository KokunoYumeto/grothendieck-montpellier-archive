"""Replay only the original four L6 witness blocks, without the broad runner."""
import argparse
import ast
import contextlib
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path


def run(source, executor, exposure):
    raw = source.read_bytes()
    source_hash = hashlib.sha256(raw).hexdigest()
    assert source_hash == "47ae11874b015d5ebb56549f8635393435b017105c12f905bf030de2ff6bce52"
    tree = ast.parse(raw.decode(), filename=str(source))
    method_names = {"__init__", "magaxioms", "fr", "fc", "fd", "restriction",
                    "subdivision", "shadow", "core", "flags"}
    selected, helper_scopes = [], []
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "itertools":
            selected.append(node)
            helper_scopes.append([node.lineno, node.end_lineno])
        elif isinstance(node, ast.FunctionDef) and node.name == "closure":
            selected.append(node)
            helper_scopes.append([node.lineno, node.end_lineno])
        elif isinstance(node, ast.ClassDef) and node.name == "Magasin":
            node.body = [method for method in node.body
                         if isinstance(method, ast.FunctionDef) and method.name in method_names]
            assert {method.name for method in node.body} == method_names
            assert all(method.end_lineno <= 74 for method in node.body)
            helper_scopes.extend([method.lineno, method.end_lineno] for method in node.body)
            selected.append(node)
    body = next(node.body for node in tree.body
                if isinstance(node, ast.FunctionDef) and node.name == "run")
    ranges = [(119, 120), (132, 142)]
    targets = [node for node in body if any(a <= node.lineno and node.end_lineno <= b for a, b in ranges)]
    assert len(targets) == 23
    assert targets[0].lineno == 119 and targets[-1].end_lineno == 142
    module = ast.Module(body=selected + targets, type_ignores=[])
    ast.fix_missing_locations(module)
    namespace = {"__name__": "focused_l6_countermodels_source"}
    output = io.StringIO()
    started = datetime.now(timezone.utc).isoformat()
    with contextlib.redirect_stdout(output):
        exec(compile(module, str(source), "exec"), namespace)
    completed = datetime.now(timezone.utc).isoformat()
    summaries = {}
    for name in ("divlocal", "l2", "cl", "ext"):
        m = namespace[name]
        summaries[name] = dict(names=m.names, figure_count=len(m.F),
            figures=[[m.names[i] for i in sorted(f)] for f in m.F],
            flags=m.flags(), incidence_pairs=len(m.le), refinement_pairs=len(m.ref),
            internal_pairs=len(m.intern), primitive_directed_edges=len(m.orth))
    result = dict(attribution="GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6",
        executor=executor, exposure=exposure, started_utc=started, completed_utc=completed,
        source=str(source), source_sha256=source_hash,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        helper_line_scopes=helper_scopes, target_line_scopes=ranges,
        target_statement_nodes=len(targets), passed=True, stdout=output.getvalue(), models=summaries,
        limits="Only target blocks119-120/132-142 run. No broad run(), unrelated models, original timer, or two-object extension routine. Sigma/CD2 are supplied by the manual proof and separate definitions-based control.")
    Path(__file__).with_name("l6_countermodels_source_control_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ["started_utc", "completed_utc", "executor", "passed", "source_sha256", "runner_sha256", "target_statement_nodes"]}, indent=2))
    print(result["stdout"], end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=Path(__file__).with_name("sa21_core_models.py"))
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    args = parser.parse_args()
    run(args.source, args.executor, args.exposure)
