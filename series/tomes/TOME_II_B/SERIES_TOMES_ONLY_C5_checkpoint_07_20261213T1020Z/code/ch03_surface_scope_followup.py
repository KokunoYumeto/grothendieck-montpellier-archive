#!/usr/bin/env python3
"""Add integral duality scope and retain a bounded fresh-reproof read receipt."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json

R=Path(__file__).resolve().parents[1]
H=R/'records/HISTORY_CH03_BEFORE_INTEGRAL_DUALITY_SCOPE'
O=R/'records/CH03_SURFACE_INTEGRAL_DUALITY_ROOT_FOLLOWUP.json'
K=R/'records/CH03_BLIND_KS_ROOT_FIRST_READ.json'
assert not H.exists() and not O.exists() and not K.exists()
def sha(b):return hashlib.sha256(b).hexdigest()
p=R/'chapters/03_surface_zero_cycles.tex'
before=p.read_bytes()
assert sha(before)=='02eb3418a365023a9dbf8ad007c46acd4287b3d1d1b73d6c0ff53826403e5cab'
s=before.decode()
old=r'''{BCE-Murre2010Lectures}. Its free intersection lattice is
unimodular of signature \((1,b)\), where \(b=9-k_0\), and
Riemann--Roch makes \(K_0\) characteristic:'''
new=r'''{BCE-Murre2010Lectures}. Integral Poincar\'e duality makes its
free intersection lattice unimodular
\cite[Chapter~IV, Theorem~16.13 and Proposition~16.17,
pp.~250--251]{CH03-Demailly2012}.
Hodge index gives signature \((1,b)\), where \(b=9-k_0\).
Riemann--Roch makes \(K_0\) characteristic:'''
assert s.count(old)==1
s=s.replace(old,new)
b=R/'TOME_references.bib'
bb=b.read_bytes()
bs=bb.decode()
changes=[]
for old,new in [
 ('read by /root/bivariant_reproof on 5 December 2026','read on 5 December 2026'),
 ('opened by /root/bivariant_reproof on 5 December 2026','opened on 5 December 2026'),
 ('The downloaded version is identified by its hash in the primary receipt; its V2 filename is not an arXiv-v2 claim. ','The cited pages refer to the author-hosted version, not an asserted second arXiv version. '),
 ('Verified: author prepublication K3Global.pdf,449pages, identified by SHA256 in the current receipt; the PDF itself carries a2015copyright notice.','Verified: 449-page author prepublication version carrying a 2015 copyright notice.'),
]:
    count=bs.count(old)
    assert count>0
    bs=bs.replace(old,new)
    changes.append({'old':old,'new':new,'count':count})
needle='Additional bounded opening: Chapter VII pp. 333--334,'
assert bs.count(needle)==1
extra='Additional bounded opening: Chapter IV, Lemma 16.5 through Theorem 16.13 and Proposition 16.17, pp. 248--251, including the displayed local arguments. Over the integers the free middle-cohomology cup pairing of a closed oriented four-manifold is unimodular; no torsion-freeness of all cohomology is asserted. '
bs=bs.replace(needle,extra+needle)
H.mkdir()
(H/p.name).write_bytes(before)
(H/b.name).write_bytes(bb)
p.write_text(s)
b.write_text(bs)
now=datetime.now(timezone.utc).isoformat()
O.write_text(json.dumps({
 'at_utc':now,'actor':'/root; TOME_II_B',
 'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
 'human_check':False,
 'global_before_sha256':sha(before),'global_after_sha256':sha(p.read_bytes()),
 'bib_before_sha256':sha(bb),'bib_after_sha256':sha(b.read_bytes()),
 'source':'Demailly, Complex Analytic and Differential Geometry, 21 June 2012 version, Chapter IV pp. 248--251',
 'primary_sha256':'d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1',
 'root_read':'Full physical/printed pages 248,249,250,251, including the exact sequence in Theorem 16.13 and cup-product identification in Proposition 16.17. This extends the independent bounded opening in CH03_CONSOLIDATED_PRIMARY_READINGS.json.',
 'deduction':'For real dimension four, R=Z and degree two, the exact sequence identifies H^2 modulo torsion with its integral dual; the cup-product pairing is therefore unimodular. The complex orientation supplies the orientation hypothesis.',
 'source_reread':'EGL arXiv math/9904095v1 full pp. 4--6 reread; Lemma 1.1 p.5 gives precisely c(U_1 dual)/c(U_0 dual), confirming the known-proof condensation in the preceding edit.',
 'printed_note_cleanup':changes,
 'status':'Source scope and presentation only; global surface draft still unintegrated/unadmitted, no master promotion.'
},indent=2,ensure_ascii=False)+'\n')
attempt=R/'records/derivations/ch03_blind_ks_final_first_attempt.md'
exposure=R/'records/derivations/ch03_blind_ks_final_exposure_2026-12-05.json'
assert sha(attempt.read_bytes())=='5b4816fc0993a3a8252e601a07fc5f50ff3427e70b7a68d60eb513687441cc60'
K.write_text(json.dumps({
 'at_utc':now,'actor':'/root; TOME_II_B',
 'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
 'attempt_sha256':sha(attempt.read_bytes()),'exposure_sha256':sha(exposure.read_bytes()),
 'root_read':'All 360 lines, in two bounded ranges 1--240 and 241--360; complete exposure receipt read.',
 'worker_report':'Complete conditional derivation from the supplied two main statements and enumerated recalled standard imports, frozen before any project or primary-source comparison.',
 'root_assessment':'The generic spin width and independent multiplicity-span arguments agree with the needed scope. The special-fibre proof adds a distinct full saturation argument via Zarhin real/CM classification; odd real multiplication uses independent anticommuting multiplicity matrices. The form comparison uses an invertible rational intertwiner of full modules. The analytic/algebraic propagation uses a global algebraic KS family import stronger than the previously checked local analytic construction.',
 'remaining_gate':'Verify the precise primary scope of Zarhin classification, algebraic inverse Lefschetz on abelian varieties, and the full-module algebraic KS family on a connected finite cover surjective onto the given moduli component. Until then this is conditional on those explicit imports, not a fully discharged independent reproof.',
 'followup':'Assigned a separate primary-import audit before any project-proof comparison. A distinct-method supplement may follow after that audit is frozen.',
 'human_check':False
},indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'at_utc':now,'global_sha256':sha(p.read_bytes()),'bib_sha256':sha(b.read_bytes()),'receipt':str(O)},indent=2))
