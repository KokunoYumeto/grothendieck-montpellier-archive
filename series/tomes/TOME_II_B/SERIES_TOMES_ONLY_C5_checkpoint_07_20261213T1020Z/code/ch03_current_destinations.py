#!/usr/bin/env python3
"""An 80-family candidate map, never an admission or proof-status updater."""
import csv,json,re,hashlib
from pathlib import Path
from datetime import datetime,timezone
BOOK=Path(__file__).resolve().parents[1];R=BOOK/'records/research'
def rows(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
families=rows(R/'CH03_FAMILY_SCOPE_PLAN.tsv')
tail=rows(R/'CH03_REMAINING_STATEMENTS_ONLY.tsv')
labels={}
for p in sorted((BOOK/'chapters').glob('03*.tex')):
 for i,l in enumerate(p.read_text().splitlines(),1):
  for x in re.findall(r'\\label\{([^}]+)\}',l):labels[x]=f'{p.relative_to(BOOK)}:{i}'
updates={
 7:'lem:ch03-modified-diagonal',17:'rem:ch03-finite-bound-scope',18:'eq:ch03-super-coordinate-counts',
 27:'prop:ch03-products-parity',28:'prop:ch03-products-parity',
 29:'ex:ch03-fermat',30:'ex:ch03-fermat',31:'ex:ch03-fermat',
 35:'thm:ch03-k3-determinant',36:'thm:ch03-k3-determinant',
 37:'thm:ch03-k3-determinant',38:'cor:ch03-k3-transcendental',
 39:'cor:ch03-k3-stable-range',40:'cor:ch03-k3-transcendental',
 41:'sec:ch03-k3',71:'sec:ch03-parity-scope',
 73:'prop:ch03-graph-product;prop:ch03-coordinate-operations',
 77:'known:ch03-spink-relations;corr:ch03-spink-boundary',
 78:'known:ch03-modified-cohomology-threshold;known:ch03-modified-products-marks',
 79:'known:ch03-moonen-yin-bounds',
 80:'known:ch03-voisin-eventual-vanishing;known:ch03-hilbert-k3-modified-diagonal;rem:ch03-universal-cycle-proof-status'}
out=[]
for f in families:
 n=int(f['family_id'][-3:]);candidates=updates.get(n,f['current_tex_labels'])
 present=[x for x in candidates.split(';')if x in labels]
 t=[x for x in tail if x['family_id']==f['family_id']]
 proposed=[x['proposed_tex_label']for x in t]
 gate=f['retained_scope']
 if n in[78,79,80]:
  gate+=' Exact primary scope now recorded by proof_structure in CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md; no chapter admission.'
 if n==80:
  gate+=' Eventual vanishing survives the distinct universal-cycle proof-route correction. The specific Hilbert-K3 theorem uses the separately opened Negut–Oberdieck–Yin replacement; no whole-paper certification.'
 if n in[42,45]:
  gate+=' Exact primary closure assigned to proof_structure; this snapshot has not promoted the pending original-source gate.'
 if n in[43,44,55,56]:
  gate+=' Root and named worker are saving separate direct derivations; this map does not anticipate their outcomes.'
 if n in range(60,64):
  gate+=' Proposed OpenAI claim remains a full-proof/validation obligation, never cited-only because an earlier project manuscript exists.'
 out.append(dict(family_id=f['family_id'],title=f['title'],source_occurrence_links=f['occurrence_links'],
  exact_retained_scope=f['retained_scope'],mathematical_home=f['mathematical_home'],
  actual_candidate_anchor_labels=';'.join(present)or'not yet printed',
  exact_current_anchor_locators=';'.join(labels[x]for x in present),
  separately_proposed_tail_labels=';'.join(proposed),
  proof_or_source_gate=gate,
  statement_only_packet_ids=';'.join(x['packet_id']for x in t),
  available_evidence=f['evidence_available'],
  distinct_methods_or_limits=f['distinct_methods_or_limits'],
  admission='none; current label existence is only a locator, not a clause-scope proof pass'))
p=R/'CH03_CURRENT80_SCOPE_DESTINATIONS.tsv'
with p.open('w',newline='')as h:
 w=csv.DictWriter(h,fieldnames=list(out[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(out)
receipt={'saved_utc':datetime.now(timezone.utc).isoformat(),'family_count':len(out),
 'with_current_candidate_anchor':sum(x['actual_candidate_anchor_labels']!='not yet printed'for x in out),
 'with_proposed_tail_labels':sum(bool(x['separately_proposed_tail_labels'])for x in out),
 'output_sha256':sha(p),'source_plan_sha256':sha(R/'CH03_FAMILY_SCOPE_PLAN.tsv'),
 'statement_packet_sha256':sha(R/'CH03_REMAINING_STATEMENTS_ONLY.tsv'),
 'master_mutations':False,'mathematical_admissions':0,
 'scope':'80 analytical scope groups, not a distinct-result count. Row/source clause matching and root review remain necessary.'}
(R/'CH03_CURRENT80_SCOPE_DESTINATIONS_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))
