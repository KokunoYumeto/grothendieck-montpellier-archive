"""Correct only the annotation cardinality gate; a wrapped link has two rectangles."""
from pathlib import Path
import datetime,hashlib,json
R=Path(__file__).resolve().parents[1]
p=R/'code/ch04_quaternionic_public_visual_accept_v1_20261206.py'
s=p.read_text()
assert s.count("assert len(hits)==1,(stem,hits)")==1
s=s.replace("assert len(hits)==1,(stem,hits)","assert hits and {h['printed_page'] for h in hits} == {placement['thm:ch04-quaternionic-boundary']['page']}, (stem,hits)")
s=s.replace('CH04_QUATERNIONIC_PUBLIC_BUILD3_ACCEPTANCE_20261206','CH04_QUATERNIONIC_PUBLIC_BUILD3_ACCEPTANCE_V2_20261206')
q=R/'code/ch04_quaternionic_public_visual_accept_v2_20261206.py'
with q.open('x') as f:f.write(s)
record={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'failed_gate':'The v1 review logger required exactly one PDF link annotation. The correctly wrapped 465.38 link has two rectangles on the same printed theorem page421, with the same exact URL.','failed_source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'actual_observation':{'edition':'TOME','annotations':[{'physical_page':432,'printed_page':'421'},{'physical_page':432,'printed_page':'421'}]},'scope':'The failure occurred before the acceptance receipt, report, plan, notation or BUILD_REPORT writes. Its empty destination remains. All image viewing had actually occurred. V2 checks a nonempty annotation set entirely on the compiled theorem page, retaining all annotation rectangles. No PDF or mathematical source is changed.','replacement_source_sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
out=R/'records/CH04_QUATERNIONIC_PUBLIC_BUILD3_ACCEPTANCE_20261206/LINK_RECTANGLE_PREFLIGHT_CORRECTION.json'
with out.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
print(json.dumps(record,indent=2))
