"""Final prose reflow after the saved local emergency-stretch pass."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json

R=Path(__file__).resolve().parents[1]
p=R/'chapters/03_surface_zero_cycles.tex'
history=R/'records/history/ch03_before_surface_final_reflow'
assert not history.exists()
history.mkdir()
before=p.read_bytes();(history/p.name).write_bytes(before)
old='''For \\(\\kappa<2\\), the integral Bloch--Kas--Lieberman theorem
applies as in the initial reduction. Otherwise pass to a minimal
general-type model \\(X_0\\).'''
new='''When \\(\\kappa<2\\), we apply the integral theorem of Bloch,
Kas and Lieberman as in the initial reduction. Otherwise pass to a
minimal general-type model \\(X_0\\).'''
source=before.decode();assert source.count(old)==1
p.write_text(source.replace(old,new))
receipt={'created_utc':datetime.now(timezone.utc).isoformat(),
 'before_sha256':hashlib.sha256(before).hexdigest(),
 'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'change':'Reflow the first proposed-degree-proof sentence, spelling the three cited authors separately to permit a line break. Hypothesis and logical dependency unchanged.',
 'before':old,'after':new,'mathematical_change':False,
 'remaining_overflow_before':4.28282,'verification':'pending final dual build and page images'}
(R/'records/CH03_SURFACE_FINAL_REFLOW.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
