"""Freeze the exposed root Bloch audit scope reached before checkpoint09."""
from pathlib import Path
import datetime, hashlib, json
R=Path(__file__).resolve().parents[1]
W=R.parent
target=R/'records/CH03_BLOCH_ROOT_PARTIAL_AUDIT_09.json'
if target.exists(): raise SystemExit('Refusing to overwrite the chronological audit receipt')
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
sources=[]
for stem,url,scope in [
('ch03_bloch_egl9904095v1_primary','https://arxiv.org/pdf/math/9904095v1','Root opened primary first pages1–4 and beginning of the next page through web PDF extraction; exact nested-Hilbert lemma and Proposition3.1 still require bounded reading.'),
('ch03_bloch_kiem_li10073085v2_primary','https://arxiv.org/pdf/1007.3085v2','Root opened primary pages1–3, including Theorem1.1 and Proposition1.3 statements; localized Gysin definition/sign and relevant proof passages remain to read.'),
('ch03_bloch_manolache08052065v2_primary','https://arxiv.org/pdf/0805.2065v2','Downloaded and hashed only at this receipt; no primary proof reading claimed.'),
('ch03_bloch_stv11021150_primary','https://arxiv.org/pdf/1102.1150','Downloaded and hashed only at this receipt; exact version/locators and primary proof reading remain to verify.')]:
    p=W/'tmp_sources'/(stem+'.pdf')
    sources.append({'url':url,'bytes':p.stat().st_size,'sha256':sha(p),'opened_scope':scope,'packaged':False})
exposed=[
('relation.tex','215–670','Nested-Hilbert recursion, two-output diagonal expansion, formal universal coefficient, zero-length diagonal coefficient and final relation/action.'),
('derived.tex','1–428','Classical arrow moduli, tangent/trace complex, actual determinant fibre, obstruction-theory comparison and virtual dimension; remaining global-resolution/equivariant passages unread.'),
('fixed.tex','1–785','Relative rank-one factorization, fixed obstruction theory and Euler classes, auxiliary derived pullback, low-divisor cosection and high-divisor excess; any tail after785 remains unchecked.'),
('reductions.tex','entire','Birational reduction, non-general-type citation scope and numerical bounds.'),
('nonrank.tex','entire','Blowup/lattice reduction, orthogonal class, effective divisor inequalities, localization contributions and positivity; exact external classification input still a gate.'),
('rankone.tex','1–205','Nine-row fixed-component table, outer/middle coefficients, torsion choices and auxiliary irregular surface transfer. Local middle coefficient is separately reconstructed and compared; later global source passages still to audit.'),
('bibliography.tex','entire','Citation leads read as leads; unopened works are not thereby verified.')]
record={'saved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'who':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B root','before_source_attempt':'records/derivations/ch03_bloch_global_root_before_source.md','before_source_receipt':'records/CH03_BLOCH_GLOBAL_ROOT_FIRST_SAVE.json','exposure_type':'Targeted exposed source audit after a separately saved root attempt; not an independent full reproof','project_source_readings':[{'file_suffix':n,'read_lines':l,'scope':s,'sha256':sha(W/'tmp_sources'/('ch03_openai_bloch_'+n))} for n,l,s in exposed],'fetched_external_primaries':sources,'mathematical_status':'No global Bloch theorem is currently admitted. Initial exposed pass has not identified a fatal gap, but exact classical input gates, actual global obstruction-theory/resolution/localization constructions, coefficient universality, signs/multiplicities and independent same-model main-theorem reproof remain open. Local coefficient arithmetic does not close these gates.','next_actions':['Read all remaining derived/fixed/rankone/conclusion source passages.','Open exact EGL, Kiem–Li, Manolache, derived-moduli, BF/GP, Chang–Kiem, CKY and lattice-classification inputs.','Have a fresh same-model worker save a statement-only main-theorem attempt before exposure.','Reconstruct every accepted step in complete prose, record any remaining gap and attack it; do not promote the inherited claim by citation.']}
target.write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'saved':str(target),'sha256':sha(target),'status':record['mathematical_status']}))
