#!/usr/bin/env python3
"""New full HW controls using root definitions, before opening reviewer16 code."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
from collections import Counter, defaultdict
from math import factorial
from hashlib import sha256
import ast
import json

B = Path(__file__).resolve().parents[1]
old = B / 'code/verify_gct_tail_candidate_root_01.py'
tree = ast.parse(old.read_text())
selected = []
active = False
for node in tree.body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'geom' for t in node.targets):
        active = True
    if active and isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'cases' for t in node.targets):
        break
    if active:
        selected.append(node)
environment = dict(globals())
exec(compile(ast.Module(body=selected, type_ignores=[]), str(old), 'exec'), environment)
controls = [environment['control'](5,5,(5,2,1),4), environment['control'](5,5,(6,2,1),4)]
assert [(x['HW_dimension'],x['restriction_rank']) for x in controls] == [(2,2),(3,3)]
out = B / 'records/GCT16_FOUR_ROW_ROOT_CONTROLS_01.json'
assert not out.exists()
record = {
    'recorded_at_utc': datetime.now(timezone.utc).isoformat(),
    'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; SERIES_BOOK_I / TOME_I_B',
    'reasoning_effort': 'not exposed; not inferred',
    'exposure': 'Reviewer16 INITIAL text and result/status messages are known, including the two selected partitions and expected dimensions. Reviewer16 FINAL proof and both CHECKS programs have not yet been opened. Old root raising-operator enumeration and rational elimination are reused. No independent choice or discovery of these two cases is claimed.',
    'status': 'PASS of two additional complete HW controls; no central admission',
    'controls': controls,
    'helpers': [{'path': str(p), 'sha256': sha256(p.read_bytes()).hexdigest()} for p in [old, environment['geom'], environment['elim']]],
    'code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
    'uniform_lemma_not_proved_by_finite_controls': True
}
with out.open('x') as stream:
    json.dump(record,stream,ensure_ascii=False,indent=2)
    stream.write('\n')
out.chmod(0o444)
print(json.dumps({'record':str(out), 'sha256':sha256(out.read_bytes()).hexdigest(), 'controls':[{k:x[k] for k in ['n','d','lambda','s','weight_dimension','HW_dimension','restriction_rank']} for x in controls]},ensure_ascii=False))
