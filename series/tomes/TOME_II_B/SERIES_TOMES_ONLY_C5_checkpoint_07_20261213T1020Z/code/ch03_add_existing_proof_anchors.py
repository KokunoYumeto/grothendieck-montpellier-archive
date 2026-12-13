"""Name seven already-written proofs; do not change a mathematical token."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re
r=Path(__file__).resolve().parents[1]
changes={
 'chapters/03_chow_finite_criteria.tex':[
  ('Indeed, an invariant even endomorphism is a scalar multiple of','ex:ch03-mixed-supertrace'),
  ('In one coordinate the sequence is strictly descending from an','ex:ch03-controlled-sequence-values'),
  ('For the projective line, $(n,a,b)=(1,2,0)$, so','ex:ch03-orbit-coordinate-counts')],
 'chapters/03_incidence_repair.tex':[
  ('Then $\\beta_2=\\beta_3=0$ and','ex:ch03-incidence-divisor-square')],
 'chapters/03_parity_mixed_tensors.tex':[
  ('For \\(G=\\operatorname{GL}(1|1)\\), the chosen induced object \\(P_0\\) has','ex:parity-trace-zero-control')],
 'chapters/03_conditional_kuga_satake.tex':[
  ('There is a second explicit construction in the cover-to-cycle','rem:ch03-ks-poincare-degree-adjustment'),
  ('\\phantomsection\\label{proof:ch03-kuga-satake-recovery}','conditional:ch03-kuga-satake-recovery')]
}
history=r/'records/history/ch03_before_existing_proof_anchor_bindings';history.mkdir(exist_ok=False)
details=[]
for name,items in changes.items():
 p=r/name;old=p.read_text();new=old;insertions=[]
 for needle,label in items:
  marker='\\label{'+label+':proof}\n'
  assert new.count(needle)==1 and marker not in new,(name,label)
  new=new.replace(needle,marker+needle,1);insertions.append(marker)
 restored=new
 for marker in insertions:restored=restored.replace(marker,'',1)
 assert restored==old,'A non-label source byte would change'
 (history/p.name).write_text(old)
 p.write_text(new)
 details.append({'file':name,'old_sha256':hashlib.sha256(old.encode()).hexdigest(),'new_sha256':hashlib.sha256(new.encode()).hexdigest(),'labels':[x[1] for x in items],'nonlabel_bytes_exactly_preserved':True})
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','changes':details,'proof_anchors_added':7,'mathematical_statement_or_proof_tokens_changed':0,'review_scope':'Root reread the complete existing mixed-supertrace, two controlled-sequence, orbit-size, incidence-divisor-square and parity examples, the degree-adjustment calculation and the named later recovery proof location. The examples already contain their derivations; the theorem already has its separately headed later proof. These labels point to actual proof text; no marker substitutes for a missing argument.','mechanical_checker_unchanged':True,'build_required_before_chapter_admission':True,'prior_build_visual_receipt':'records/layout/ch03_checkpoint15/VISUAL_REVIEW.json'}
out=r/'records/CH03_EXISTING_PROOF_ANCHOR_BINDINGS.json'
with out.open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
