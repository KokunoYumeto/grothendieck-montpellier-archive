"""Rerun the separately authored exact controls without replacing their result."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
R=Path(__file__).resolve().parents[1]
script=R/'code/ch04_s2_source_comparison_rank_controls_2026-12-06.py'
original=R/'records/ch04_s2_source_comparison_rank_controls_2026-12-06.json'
rerun=R/'records/CH04_ROOT_S2_RANK_CONTROLS_RERUN.json'
receipt=R/'records/CH04_ROOT_S2_RANK_CONTROLS_COMPARISON.json'
assert not rerun.exists() and not receipt.exists()
before=original.read_bytes()
text=script.read_text()
needle="'records/ch04_s2_source_comparison_rank_controls_2026-12-06.json'"
assert text.count(needle)==1
text=text.replace(needle,"'records/CH04_ROOT_S2_RANK_CONTROLS_RERUN.json'")
exec(compile(text,str(script)+' (output redirected)','exec'),{'__name__':'__main__'})
assert original.read_bytes()==before
assert json.loads(before)==json.loads(rerun.read_bytes())
result={'utc':datetime.now(timezone.utc).isoformat(),
        'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),
        'original_sha256':hashlib.sha256(before).hexdigest(),
        'rerun_sha256':hashlib.sha256(rerun.read_bytes()).hexdigest(),
        'exact_parsed_equality':True,'original_unchanged':True,
        'scope':'Root full program reading and exact rerun of 2730 integer rank identities and the shared-input coupling example. This is a rerun, not a second independently written program. The separate from-definitions root exterior-algebra/inertia program is CH04_ROOT_BOUNDARY_INERTIA_CONTROL.json.'}
receipt.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
