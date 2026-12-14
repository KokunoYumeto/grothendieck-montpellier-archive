"""Replay only the supplied finite Cont-counterexample block and its witness.

The two unchanged source programs are retained once beside this runner.
Only the selected AST nodes execute; no original broad runner is called.
"""
import argparse
import ast
import contextlib
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path


def run(executor, exposure):
    folder = Path(__file__).parent
    core_path = folder / "sa21_core_models.py"
    literal_path = folder / "sa21_literal_systems.py"
    core = core_path.read_bytes()
    literal = literal_path.read_bytes()
    assert hashlib.sha256(core).hexdigest() == "47ae11874b015d5ebb56549f8635393435b017105c12f905bf030de2ff6bce52"
    core_tree = ast.parse(core.decode(), filename=str(core_path))
    literal_tree = ast.parse(literal.decode(), filename=str(literal_path))
    methods = {"__init__", "fr", "fc", "fd", "restriction", "shadow", "flags"}
    nodes, helper_scopes = [], []
    for node in core_tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "itertools":
            nodes.append(node)
            helper_scopes.append([node.lineno, node.end_lineno])
        elif isinstance(node, ast.FunctionDef) and node.name == "closure":
            nodes.append(node)
            helper_scopes.append([node.lineno, node.end_lineno])
        elif isinstance(node, ast.ClassDef) and node.name == "Magasin":
            node.body = [method for method in node.body
                         if isinstance(method, ast.FunctionDef) and method.name in methods]
            assert {method.name for method in node.body} == methods
            assert all(method.end_lineno <= 74 for method in node.body)
            helper_scopes.extend([method.lineno, method.end_lineno] for method in node.body)
            nodes.append(node)
    body = next(node.body for node in literal_tree.body
                if isinstance(node, ast.FunctionDef) and node.name == "nontransitive_internal")
    constructor = [node for node in body if node.lineno == node.end_lineno == 72
                   and isinstance(node, ast.Assign)]
    failure_assertion = [node for node in body if node.lineno == node.end_lineno == 81
                         and isinstance(node, ast.Assert)]
    target = [node for node in body if node.lineno >= 88 and node.end_lineno <= 102]
    assert len(constructor) == len(failure_assertion) == 1
    assert target[0].lineno == 88 and target[-1].end_lineno == 102
    helpers = ast.fix_missing_locations(ast.Module(body=nodes, type_ignores=[]))
    selected = ast.fix_missing_locations(ast.Module(
        body=constructor + failure_assertion + target, type_ignores=[]))
    namespace = {"__name__": "focused_cont_source"}
    output = io.StringIO()
    started = datetime.now(timezone.utc).isoformat()
    with contextlib.redirect_stdout(output):
        exec(compile(helpers, str(core_path), "exec"), namespace)
        exec(compile(selected, str(literal_path), "exec"), namespace)
    completed = datetime.now(timezone.utc).isoformat()
    model = namespace["m"]
    result = dict(
        author_model="GPT-6 Astra (OpenAI), ChatGPT Pro mode", project="TOME_V",
        session="SERIES_BOOK_V_C6", executor=executor, exposure=exposure,
        started_utc=started, completed_utc=completed, passed=True,
        core_source_sha256=hashlib.sha256(core).hexdigest(),
        literal_source_sha256=hashlib.sha256(literal).hexdigest(),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        core_helper_line_scopes=helper_scopes,
        literal_scope="Constructor72, actual At7-failure assertion81 and Cont target88–102 only; no other models or broad runner.",
        stdout=output.getvalue(), original_names=model.names,
        name_identification=dict(x="p", y="q", Z="z", Xp="u", X="t"),
        figures=[[model.names[i] for i in sorted(f)] for f in model.F],
        incidence_pair_count=len(model.le), refinement_pair_count=len(model.ref),
        internal_pair_count=len(model.intern), flags=namespace["flags"],
    )
    Path(__file__).with_name("cont_bridge_source_control_results.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ["started_utc", "completed_utc",
        "executor", "passed", "literal_source_sha256", "runner_sha256", "stdout"]}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    args = parser.parse_args()
    run(args.executor, args.exposure)
