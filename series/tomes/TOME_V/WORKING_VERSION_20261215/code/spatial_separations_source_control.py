"""Replay only the original two spatial-separation certificate blocks.

No broad run(), unrelated model, performance timer or repeated two-object
extension calculation is executed.  The first model's full extension
package is already proved in extension-objects:full-model.
"""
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
                    "shadow", "core", "flags"}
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
    tiny_assignment = [node for node in body if node.lineno == node.end_lineno == 118
                       and isinstance(node, ast.Assign)
                       and any(isinstance(target, ast.Name) and target.id == "tiny"
                               for target in node.targets)]
    assert len(tiny_assignment) == 1
    spatial_nodes = [node for node in body if node.lineno >= 160 and node.end_lineno <= 181]
    assert spatial_nodes[0].lineno == 160 and spatial_nodes[-1].end_lineno == 181
    assert isinstance(spatial_nodes[0], ast.FunctionDef)
    assert spatial_nodes[0].name == "spatial_data"
    module = ast.Module(body=selected + tiny_assignment + spatial_nodes, type_ignores=[])
    ast.fix_missing_locations(module)
    namespace = {"__name__": "focused_spatial_separations_source"}
    output = io.StringIO()
    started = datetime.now(timezone.utc).isoformat()
    with contextlib.redirect_stdout(output):
        exec(compile(module, str(source), "exec"), namespace)
    completed = datetime.now(timezone.utc).isoformat()
    summaries = {}
    for name in ("tiny", "spatial"):
        model = namespace[name]
        labels, deployments = namespace["spatial_data"](model)
        summaries[name] = {
            "names": model.names,
            "labels": {model.names[x]: sorted(label) for x, label in labels.items()},
            "deployment_cardinalities": {model.names[x]: len(deployment[0])
                                         for x, deployment in deployments.items()},
            "distinct_deployments": len(set(deployments.values())),
            "lieux": [model.names[x] for x in model.lieux],
            "internal_pairs": sorted([model.names[x], model.names[y]] for x, y in model.intern),
        }
    result = {
        "author_model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "project": "TOME_V", "session": "SERIES_BOOK_V_C6",
        "executor": executor, "exposure": exposure,
        "started_utc": started, "completed_utc": completed,
        "source": str(source), "source_sha256": source_hash,
        "runner_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "helper_line_scopes": helper_scopes,
        "constructor_scope": "Only tiny assignment at original line118; same-line checks and all_later_for_two_point are not executed.",
        "target_scope": "Original spatial_data and target statements160–181, inclusive; no broad run, other model blocks or timing.",
        "passed": True, "stdout": output.getvalue(), "models": summaries,
        "spatial_internal": sorted([namespace["spatial"].names[x], namespace["spatial"].names[y]]
                                   for x, y in namespace["spatial_internal"]),
    }
    Path(__file__).with_name("spatial_separations_source_control_results.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "started_utc", "completed_utc", "executor", "passed", "source_sha256", "runner_sha256")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path,
                        default=Path(__file__).with_name("sa21_core_models.py"))
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    args = parser.parse_args()
    run(args.source, args.executor, args.exposure)
