"""Apply individually adjudicated Chapter 1 decisions, preserving source evidence.

This is a fixed list of mathematical decisions, not a classifier or a rule
promoting the rest of the inventory. Unlisted rows remain untouched.
"""
from pathlib import Path
import csv,json,hashlib,re

ROOT=Path(__file__).resolve().parents[1]
DATE='2026-12-05'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B/root'
csv.field_size_limit(10**9)

DECISIONS={
 'category':('prop:correspondence-category','known, cited','Stacks Project, Section 45.3, Tag 0FFZ', 'The graded Chow-kernel category is placed with the exact geometric composition and graph variance; its known associativity is cited, and no operator-faithfulness assertion is made.'),
 'trace-adjoint':('prop:trace-adjoint','proved under the printed finite-projective and perfect-trace hypotheses','Grothendieck manuscript, cote 11, pages 027–036; standard trace duality', 'The trace-adjoint statement is reconstructed by representing functionals. The weaker image criterion distinguishes injective uniqueness from projective lifting, with its precise scope stated after the proof.'),
 'exchange-scope':('ex:cartesian-trace-exchange','proved','ours; explicit counterexample already in the supplied correspondence exposition', 'The Cartesian-exchange claim is refuted by four rational traces of weights 2,1,1,1. Local source comparison finds the same example; Kock reconstruction and the inspected Stacks geometric composition do not assert abstract exchange. No novelty is claimed.'),
 'finite-set-reconstruction':('prop:finite-set-reconstruction','known, cited','Kock, theorem 3.3.11 and proposition 2.4.10; even-trace Koszul extension explained', 'The object-level finite-set reconstruction retains external-product isomorphisms, perfect product traces and even trace degrees. The additional categorical morphism statement is a separately pending inventory obligation.'),
 'partition-scope':('ex:partition-singleton','proved','ours; partition example in the supplied correspondence exposition', 'The identical-singleton claim is refuted by the partition-function trace system. Root reconstruction and exact finite restriction tests agree. The inspected monoidal literature retains external-product isomorphisms; no novelty claim is attached.'),
 'cech-comparison':('known:cech-comparison','known, cited','SGA 4, Exposé V, corollaries 3.3–3.4, source pp.26–27', 'The Cech-comparison record is printed with the filtered-cover interpretation and the higher-vanishing condition on presheaves, not merely their sheafifications.'),
 'acyclicity':('known:relative-acyclicity','known, cited','SGA 4, Exposé V, proposition 4.3 and corollary 4.5, source pp.29–30', 'The acyclicity record identifies the chosen-site representable family and distinguishes it from intrinsic flasqueness over every topos object; the C2 example proves the distinction.'),
 'module-cohomology':('known:module-cohomology','known, cited','SGA 4, Exposé V, corollary 3.5, source pp.27–28', 'The underlying-module cohomology comparison uses acyclicity of underlying injectives for sections, without claiming their injectivity as abelian sheaves.'),
 'acyclic-direct-image':('known:direct-image-acyclicity','known, cited','SGA 4, Exposé V, proposition 4.9, source pp.31–32', 'The direct-image record retains the inverse-image condition on generators and separates the flatness hypothesis for preserving injectives from preservation of flasqueness.'),
 'abelian-exterior':('eq:abelian-exterior','known, cited','Milne (2008), chapter I, theorem 12.1, pp.55–56', 'The abelian exterior theorem is cited integrally with ell invertible; the algebraically closed chapter setting is stronger than the source’s separably closed hypothesis.'),
 'abelian-push':('prop:abelian-exterior-push','proved under the printed abelian-variety and invertible-prime hypotheses','Milne exterior-cohomology theorem and standard Poincare duality; displayed consequence derived here', 'The pushforward calculation gives complementary exponent 2g−i and common twist −g. The short proof supplies the exact convention needed for the manuscript diagram, rather than a new exterior-cohomology theorem.'),
 'tate-faithfulness':('known:tate-injectivity','known, cited','Milne (2022), theorem 12.5 and lemma 12.6, pp.21–22', 'The graph-Tate-space record uses only Hom injectivity. The corrected author version replaces the original 2008 proof with known errata; no Tate surjectivity is inferred.'),
 'rational-image-scope':('prop:abelian-image-recognition','proved under the printed generically-finite-onto-image hypothesis; integral strengthening false as stated','ours; rational-image distinction and integral examples in the supplied correspondence exposition', 'The pushed fundamental class recovers a rational Plucker subspace. The two diagonal ell-isogenies distinguish integral lattices, and multiplication by 3 versus 5 distinguishes total degree from a 2-adic index; all claims have complete local proofs.'),
 'mixed-divisors':('eq:mixed-divisors','known, cited','Milne (2022), section 9 pp.15–16, corollary 2.2 p.3, and section 16 p.31', 'The mixed-divisor quotient is a short deduction from the normalized Poincare property and Pic0 product splitting. The text declares c1(L)=−e_L under the opened pairing convention; self-duality is not confused with alternating-form symmetry.'),
 'seed-extension':('thm:seed-extension','proved under the explicit morphism-category and parity hypotheses','ours; supplied correspondence construction with its hypotheses retained and clarified', 'The seed extension is proved by flattening disjoint tuples. The even-kernel case is ungraded for inhomogeneous seeds. A separate same-model statement-only derivation and adversarial odd-kernel control are recorded; unrestricted novelty is not asserted.'),
 'finite-structural-closure':('prop:coordinate-closure','proved','ours; elementary-coordinate reformulation of cote 11 page 040, present in supplied exposition', 'The finite structural criterion is proved using d*alpha=p_*(alpha d_*1), factorization of finite-set maps, and pull–multiply–push. A separate same-model derivation agrees and identifies the omitted-diagonal negative control.'),
}

def write_table(path,rows,cols):
 with path.open('w',newline='') as f:
  w=csv.DictWriter(f,cols,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)

def main():
 p=ROOT/'INVENTORY.tsv'
 with p.open() as f:
  rr=csv.DictReader(f,delimiter='\t');cols=rr.fieldnames;rows=list(rr)
 byid={r['source_id']:r for r in rows}
 events=[];amend=[]
 for key,(label,status,credit,reason) in DECISIONS.items():
  r=byid['B-COR:'+key]
  eid='TOME-II-B-CH01-'+key
  event={'event_id':eid,'statement_id':label,'date':DATE,'who':WHO,
   'type':'carried as background without fault found' if status=='known, cited' else 'targeted proof check',
   'outcome':reason,'record':'records/derivations/ch01_trace_and_finite_sets.md; records/derivations/ch01_comparison.md; records/CH01_CLASSICAL_SOURCES.md; records/CH01_REFEREE.md',
   'provenance':'current run','source_ids':r['source_id']}
  events.append(event)
  previous=r['checks']
  try:
   prev=json.loads(previous)
   if isinstance(prev,dict) and 'retained_previous_checks' in prev:previous=prev['retained_previous_checks']
  except json.JSONDecodeError:pass
  updates={'place':'Chapter 1: Correspondences, traces and algebraic classes','printed_label':label,
   'status':status,'credited_to':credit,'reason':reason,
   'checks':json.dumps({'retained_previous_checks':previous,'current_run_events':[eid]},ensure_ascii=False)}
  r.update(updates);amend.append({'source_id':r['source_id'],'set':updates})
 for label,record,worker,outcome in [
  ('thm:seed-extension','records/derivations/structural_closure_independent_first.md','recent_sources','Complete statement-only derivation before inherited/source exposure; even-kernel and homogeneous-seed regimes established. Later category/convention clarification separately recorded.'),
  ('prop:coordinate-closure','records/derivations/structural_closure_independent_first.md','recent_sources','Independent diagonal-class derivation and finite-set factorization; missing repeated-coordinate pushforward tested by constant classes.'),
  ('cor:primitive-intersection-sign','records/derivations/primitive_sign_independent.md','proof_structure','Statement-only elliptic-product derivation gives primitive square −2; signed form +2 and nonprimitive negative control. This proof check does not itself settle bibliographic version attribution.')]:
  events.append({'event_id':'TOME-II-B-INDEPENDENT-'+label,'statement_id':label,'date':DATE,
   'who':WHO.replace('/root','/'+worker),'type':'independent re-proof','outcome':outcome,
   'record':record,'provenance':'current run','source_ids':'current mathematical statement'})
 # Preserve previous inherited checks as historical events; do not rename a
 # historical “this run” as the current run or invent a printed-label join.
 inherited=[]
 for line in (ROOT/'records/SOURCE_RECORDS/inherited_checks.jsonl').open():
  x=json.loads(line);q=x['raw_record'];mapped=x.get('mapped_eids',[])
  inherited.append({'event_id':x['event_id'],'statement_id':q.get('statement_id') or q.get('statement') or ('; '.join(mapped) if mapped else x['event_id']),
   'date':q.get('date','not recorded in inherited event'),'who':q.get('who','not recorded in inherited event'),
   'type':q.get('type','not recorded in inherited event'),
   'outcome':q.get('outcome') or q.get('scope') or json.dumps(q,ensure_ascii=False),
   'record':'records/SOURCE_RECORDS/inherited_checks.jsonl#'+x['event_id'],
   'provenance':'inherited; original wording retained; not a new check',
   'source_ids':'; '.join(mapped) or 'no certain eid join'})
 eventcols=['event_id','statement_id','date','who','type','outcome','record','provenance','source_ids']
 eventpath=ROOT/'CHECK_EVENTS.tsv'
 oldcurrent=[]
 newids={e['event_id'] for e in events}
 if eventpath.exists():
  with eventpath.open() as stream:
   oldcurrent=[{k:r.get(k,'') for k in eventcols}
               for r in csv.DictReader(stream,delimiter='\t')
               if r.get('provenance')=='current run' and r.get('event_id') not in newids]
 write_table(eventpath,inherited+oldcurrent+events,eventcols)
 write_table(p,rows,cols)
 ap=ROOT/'records/INVENTORY_AMENDMENTS.jsonl'
 old=[json.loads(l) for l in ap.open()] if ap.exists() else []
 replaced={x['source_id'] for x in amend}
 ap.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in old if x.get('source_id') not in replaced)+''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in amend))
 (ROOT/'records/CH01_STATE_UPDATE.json').write_text(json.dumps({'date':DATE,'decisions':len(DECISIONS),'inherited_events_retained':len(inherited),'current_events':len(events),'inventory_rows':len(rows),'unlisted_rows':'unchanged; no mathematical promotion'},indent=2)+'\n')
 print({'decisions':len(DECISIONS),'inherited_events_retained':len(inherited),'current_events':len(events)})

if __name__=='__main__':main()
