#!/usr/bin/env python3
"""Root adjudication snapshot after the recorded complete mathematical reviews."""
from pathlib import Path
import csv,json,hashlib,datetime
R=Path(__file__).resolve().parents[1];D=R/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=list(csv.DictReader((D/'NERVE_DEFECTS_ENTRY_CHECKS.tsv').open(),delimiter='\t'))
root='records/independent/NERVE_DEFECTS_ROOT_COMPARISON.md'
comp='records/independent/NERVE_DEFECTS_REVIEW_BY_SOURCES.md'
approved=[]
for x in rows:
 rid=x['inventory_id'];lab=x['label'];status='proved';proof=root
 if lab in ['proposition-derived-decalage','example-derived-integral-sphere']:proof=comp
 if x['variant_fault']=='m0':
  status='false as stated, with the counterexample and the corrected statement';proof=comp
 scope=x['checked_scope_latex']
 if x['variant_fault']=='m0':
  scope+=r' Counterexample: $m=0$, $T=\mathbf Z$, $j=3$ and the realization of $\Sigma^2S^1\simeq S^3$ have $\widetilde H_3(-;\mathbf Q)=\mathbf Q$ and no degree-four $\mathbf F_p$ homology. The corrected statement requires $m\geq1$, as in PAPER:cd3f160c1479:cor-torsion.'
 rel=x['check_mode']+'; '+x['version_boundary']+'; source whole SHA256 '+x['source_whole_file_sha256']+'; source statement SHA256 '+x['source_statement_sha256']+'; required raw SHA256 '+x['required_raw_statement_sha256']+'.'
 if x['variant_fault']:
  rel+=' Explicit immutable-variant correction: '+x['variant_fault']+'; records/NERVE_DEFECTS_VARIANT_FAULTS.json.'
 credit='Luc Illusie for the diagram formalism and precise historical induced-nerve assertion; The Stacks Project Authors for bar and derived-resolution inputs; Graeme Segal for the nerve homotopy; Allen Hatcher for Moore and finite-simplicial models where used. Exact roles are to follow the entry-specific human map. The construction retains its preceding GPT-6 Astra (OpenAI), ChatGPT Pro mode credit and recorded Claude Opus 5.5 checks; current source-aware review by root and /root/sources, without a novelty claim.'
 if lab in ['prop-fork','proposition-derived-fork']:
  credit='Luc Illusie for diagram and induction formalism; The Stacks Project Authors for derived-functor inputs; the explicit fork computation retains its preceding GPT-6 Astra (OpenAI), ChatGPT Pro mode credit and recorded earlier checks. Root and /root/sources checked the derived adjoint, normalized bar and sign.'
 if lab=='cor-torsion':
  credit='Allen Hatcher for finite Moore models and coefficient inputs; preceding GPT-6 Astra (OpenAI), ChatGPT Pro mode realization. The positive-modulus correction is explicit; prior source credits and checks remain preserved.'
 approved.append(dict(row_id=rid,cluster='induced nerves: '+lab,mathematical_status=status,checked_scope=scope,relation_to_input=rel,proof_record=proof,proof_sha256=sha(R/proof),comparison_record=comp,comparison_sha256=sha(R/comp),credited_to=credit,human_source_placement='Exact human components and access boundaries in NERVE_DEFECTS_REVIEW_BY_SOURCES.md, NERVE_DEFECTS_ROOT_SOURCE_RECEIPTS_REVISION_02.json and the entry-specific human placement being completed; no whole-tier inference from generic citation lists.',remaining_admission_work='For '+rid+', the stated scope and any literal variant fault are checked. Any required strict main-statement-only reconstruction, the whole-volume human census, complete printed proof and chapter admission remain pending.',individual_reason='Exact '+lab+' scope: '+scope+' Evidence '+proof+' and '+comp+'; '+rel))
names=['NERVE_DEFECTS_ENTRY_CHECKS.tsv','NERVE_DEFECTS_VARIANT_FAULTS.json','independent/NERVE_DEFECTS_REVIEW_RECEIPT.json','NERVE_DEFECTS_INTEGRAL_SPHERE_CHECKS.json','NERVE_DEFECTS_CELL_CHECKS.json']
obj={'root_review_completed':True,'root_approved_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'root_reading':'Complete current proofs, frozen root/post-exposure records, complete independent source-aware review, every unique required checked scope, exact old modulus statement, actual old general derived-decalage proof and complete variant fault table. Sphere chain ranks additionally checked geometrically. No fresh main-statement-only completion asserted.','evidence_hashes':{n:sha(D/n) for n in names},'approved_rows':approved}
out=D/'APPROVED_NERVE_BATCH_01.json';assert not out.exists()
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows':len(approved),'false':sum(x['mathematical_status'].startswith('false') for x in approved),'approval_sha256':sha(out)},indent=2))
