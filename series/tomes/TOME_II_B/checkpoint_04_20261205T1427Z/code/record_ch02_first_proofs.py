"""Append accurate checks for the first printed Chapter 2 proofs.

No inventory admission or whole-chapter completion is implied.
"""
from pathlib import Path
import csv, json, hashlib
from datetime import datetime, timezone
R=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
p=R/'CHECK_EVENTS.tsv'
with p.open() as f:
 rd=csv.DictReader(f,delimiter='\t'); fields=rd.fieldnames; old=list(rd)
when=datetime.now(timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B/root with the separately named same-model workers in each record'
checks=[
 ('prop:albanese-correspondence-ideal','independent re-proof and targeted proof comparison','Root and separate worker derived ideal/endpoints before inherited proof comparison; integral coefficients, reduced Picard identity component, and the projective parameter category retained.','records/derivations/ch02_picard_albanese_statement_only.md; records/derivations/ch02_picard_albanese_source_comparison.md','prop:bce-ideal'),
 ('prop:albanese-rectangle','independent re-proof and targeted proof comparison','Rectangle lies in the product Albanese kernel; division is made in CH_alg before multiplication, giving the tau-factor assertion without cancelling torsion.','records/derivations/ch02_picard_albanese_statement_only.md; records/derivations/ch02_root_statement_first.md','prop:bce-squarezero'),
 ('prop:albanese-parameter-multiplier','independent re-proof and targeted proof comparison','Product of Jacobian images and complete reducibility give one integral multiplier on the fixed Albanese; both direct tau-factor and divisible-domain proofs are retained.','records/derivations/ch02_picard_albanese_source_comparison.md','prop:bce-parameter'),
 ('known:regular-representative-dimension','used and rechecked in this run','Known result cited to opened ACMV2023 Lemma4.7 and Proposition5.3; own audit is not printed as a new long proof. Scheme-theoretic isogeny degrees bound the tower.','records/CH02_CLASSICAL_SOURCES.tsv; records/derivations/ch02_root_statement_first.md','prop:bce-regular'),
 ('ex:integral-point-division','targeted proof check','Exposed elementary check: applying 2v=id to nonzero two-torsion gives a contradiction. Not claimed as an unexposed separate-worker derivation.','records/derivations/ch02_picard_albanese_source_comparison.md','b_cycle_equivalence:280–294'),
 ('ex:zero-fibres-nonzero-family','targeted proof check','Exposed check by section pullback and fibre Chern class. Codimension-one example on T×P1; codimension-two variant multiplies by h on P2.','records/CH02_CLASSICAL_SOURCES.tsv','ACMV2023:Example4.9'),
 ('lem:bloch-kills-albanese-ideal','independent re-proof and source comparison','Same-model statement-only specialization proof saved before inherited proof; whole torsion relation specialized, specialized Albanese compatibility proved through H1, and actual Ql/Zl specialization isomorphism used. Separate characteristic-zero AJ proof retained with Bloch3.7 exact integral domain.','records/derivations/cylinder_independent.md; records/derivations/cylinder_comparison.md; records/derivations/ch02_root_statement_first.md','thm-albanese-torsion; lem:bce-torsion-kernel'),
 ('thm:integral-albanese-cylinder','independent re-proof and computation or formal certificate','Actual torsion zero-cycles lift Albanese torsion; zero on Ql/Zl detects the entire free lattice; perfect abelian pairing gives integral transpose vanishing. Root reran cylinder_controls.py with all intended positive and negative outcomes. Finite tests are not a formal cohomology proof.','records/derivations/cylinder_independent.md; code/cylinder_controls.py; code/cylinder_controls_output.json','E:VOL_III_A_MOTIVES_papers:thm-albanese-torsion'),
 ('ex:rationalized-albanese-cylinder','computation or formal certificate','Exact E/F5 point enumeration and lattice controls rerun: rationalized point identity is zero, but diagonal H1 action is identity; nonzero two-torsion makes the actual integral premise fail.','code/cylinder_controls.py; code/cylinder_controls_output.json','b_cycle_equivalence:rationalized-premise'),
 ('prop:morphic-albanese-detection','targeted proof check and source comparison','Walker naturality kills every defining N generator; pure-weight strictness and countable rational period span give the family iff and nontorsion assertion. Root compared inherited661–734 after its saved root derivation and full fresh sixfold derivation. Only final finite Walker-to-ordinary arrow is called an isogeny.','records/derivations/ch02_root_statement_first.md; records/derivations/sixfold_independent.md; records/CH02_CLASSICAL_SOURCES.tsv','E:VOL_III_A_MOTIVES:prop-morphic-family-test'),
 ('lem:elliptic-countable-periods','independent re-proof','Separate worker saved fixed-family countable-kernel proof before inherited sixfold comparison; strictness gives a complex-line injection, periods are countable, multiplication on E has finite fibres.','records/derivations/sixfold_independent.md','sixfold-fixed-family-lemma'),
 ('thm:albanese-sixfold-family','independent re-proof and computation or formal certificate','Existential theorem proved using Friedlander3.4 and Walker exact inputs; root reran sixfold_independent_controls.py. Integral class vanishing and nonzero suspension are separate premises. The effective degree14 and degree≥11 scope remains separately pending integration.','records/derivations/sixfold_independent.md; code/sixfold_independent_controls.py; code/sixfold_independent_controls_output.json','E:VOL_III_A_MOTIVES:thm-morphic-abel-counterexample'),
 ('ex:albanese-numerical-factor','targeted proof check','Projection factors alpha and beta have the stated algebraic/homological properties; their product is the nontorsion sixfold family value, refuting the numerical strengthening at cote14/030.','records/derivations/sixfold_comparison.md','cote14/030:numerical-strengthening'),
]
events=[]
for j,(label,kind,outcome,record,sources) in enumerate(checks,1):
 eid=f'TOME-II-B-CH02-FIRST-{j:02}'
 if any(x['event_id']==eid for x in old):continue
 events.append(dict(event_id=eid,statement_id=label,date=when,who=who,type=kind,outcome=outcome,record=record,provenance='current run',source_ids=sources))
with p.open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=fields,delimiter='\t');wr.writeheader();wr.writerows(old+events)
with p.open() as f:after=list(csv.DictReader(f,delimiter='\t'))
assert after[:len(old)]==old
receipt={'at_utc':when,'events_added':len(events),'old_events_preserved_exactly_in_order':True,'inherited_events_retained':sum(x['provenance'].startswith('inherited') for x in after),'current_events':sum(x['provenance']=='current run' for x in after),'inventory_mutated':False,'chapter2_admitted':False,'chapter_sha256':hashlib.sha256((R/'chapters/02_cycle_equivalence.tex').read_bytes()).hexdigest(),'labels':[x[0] for x in checks]}
(R/'records/CH02_FIRST_PROOFS_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
