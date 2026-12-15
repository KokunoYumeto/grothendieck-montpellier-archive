"""Replay only the two exact classical correspondence cases of SA21-A22."""
import ast
from datetime import datetime, timezone
import hashlib
from itertools import combinations, product
import json
from pathlib import Path

root = Path(__file__).resolve().parent
core = root / 'sa21_supports_core.py'
source = root / 'sa21_check_supports.py'
start = datetime.now(timezone.utc).isoformat()
a = ast.parse(core.read_text())
b = ast.parse(source.read_text())
bits = next(n for n in a.body if isinstance(n, ast.FunctionDef) and n.name == 'bits')
check = next(n for n in b.body if isinstance(n, ast.FunctionDef) and n.name == 'check_correspondences')
namespace = {'combinations': combinations, 'product': product}
exec(compile(ast.Module(body=[bits, check], type_ignores=[]), 'exact_SA21_correspondence_cases', 'exec'), namespace)
cases = namespace['check_correspondences']()
assert len(cases) == 2
assert cases[0]['source'] == 1 and cases[0]['target'] == 2
assert not cases[0]['is_function'] and cases[0]['preserves_orthogonality']
assert cases[1]['source'] == 2 and cases[1]['target'] == 1
assert cases[1]['is_function'] and not cases[1]['preserves_orthogonality']
assert all(c['join_preserving'] for c in cases)
result = dict(result='PASS', executor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; /root',
 started_at=start, completed_at=datetime.now(timezone.utc).isoformat(),
 exposure='Complete199-line root derivation followed by full334-line worker/source/primary comparison; exact source179--191 and bits10--14 read before this replay',
 source_blocks={'sa21_supports_core.py':'bits10--14','sa21_check_supports.py':'check_correspondences179--191'},
 source_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (core,source)},
 program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 cases=cases, join_pair_inputs=sum((1 << c['source']) ** 2 for c in cases),
 excluded='main, graph census, all other witnesses and original top-level imports')
output=root.parent/'records/work_in_progress/correspondence_root_source_control_results.json'
output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['result','started_at','completed_at','join_pair_inputs','cases']}))
