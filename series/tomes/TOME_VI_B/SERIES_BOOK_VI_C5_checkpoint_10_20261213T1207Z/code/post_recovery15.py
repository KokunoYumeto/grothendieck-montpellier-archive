from pathlib import Path
from datetime import datetime,timezone
import json,csv,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/relations'
now=datetime.now(timezone.utc).isoformat()
model='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; '
a=json.loads((H/'root_production_review/v15a/sheet_index.json').read_text())
a.update(sample_fr="Trente pages examinées par édition et agrandissements des pages physiques 209 de la CC0 et 210, 212 du lecteur.",at=now,reviewer=model+'root',method='Five sheets of six physical pages per edition; zoom CC0 physical 209 and reader physical 210, 212.',observations='Title and abstract, opening, middle, all new density arguments and the new section through 4.120, later nullification and back matter. The excerpt on physical p.210 and its translation are in register. The commentary follows thereafter. No overlap or clipping in the sample.',links='63 rows yield 58 distinct targets per edition.',complete=False)
for k,v in a['after'].items():
 assert not v['overfull_all'] and not v['undefined_references_or_citations'] and not v['missing_characters']
 assert hashlib.sha256((B/(k+'.pdf')).read_bytes()).hexdigest()==v['pdf_sha256']
(B/'records/rigid/PRODUCTION.json').write_text(json.dumps(a,indent=2,ensure_ascii=False)+'\n')
(R/'PRODUCTION.json').write_text(json.dumps(a,indent=2,ensure_ascii=False)+'\n')

with (B/'READING_FLAGS.tsv').open('a',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['157-2','157-2_scan042.tex','32–33, manuscript p. 40',r'The upper arrow labelled \(\Psi=\operatorname{Ind}\psi\) points right, as does the lower arrow.',r'Type \(\Psi:\operatorname{Ind} C^\prime\to\operatorname{Ind} C\), keeping \(\Phi\) in the other direction.','Close inspection confirms the direction on the sheet. The adjunction immediately below has its input for the right adjoint in the second category. A manuscript slip rather than a transcription change; retain the source.','high on type, high on visible arrowhead'])
 w.writerow(['157-2','157-2_scan042.tex','40, manuscript p. 40',r'An inner colimit indexed by \(i^\prime\) contains \(X^\prime_j\).',r'Use \(j\) consistently as the target index.',r'The two diagrams are independent. The ind-morphism formula does not identify the two indexing categories.','high on type'])

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
U=H/'relations_inspection';S=H/'source_b';C=Path('/tmp/rigid_insp')
pinned='https://raw.githubusercontent.com/KokunoYumeto/grothendieck-derivateurs/0a67baefdb41dc2778c50d6d171ed2c46dfc882b/'
receipts=[]
for key,loc in [('CATHOTA','A.1,3,4,7'),('CATHOTBC','C.1–6'),('CATHOTE_ind','E.17 and its verified special cases'),('CATHOTE_local_union','E.18'),('INDLOCALB','B.1–3,6–7')]:
 p=C/(key+'.tex')
 url=pinned+('raw/pro_returns/1_CATHOT/CATHOT/sections/'+key[6:] if key.startswith('CATHOT') else 'pro_returns/INDLOCAL_final_20261114T2220Z/INDLOCAL/sections/B')+'.tex'
 receipts.append([key,'prior AI, not provenance',url,sha(p),loc])
for n in [39,40,41,42,43,44,46,48]:
 name='157-2_scan%03d.tex'%n
 for prefix in ['his_french','his_english']:
  p=S/prefix/'157-2'/name;receipts.append([name,prefix,str(p.relative_to(S)),sha(p),'ms. '+str(n-2)])
 p=U/f'scan{n}.pdf'
 if p.exists():receipts.append([p.name,'page extraction; hash of the extracted page only','https://grothendieck.umontpellier.fr/157-2.pdf',sha(p),'scan '+str(n)])
for p,loc in [(S/'stacks/categories.tex','Yoneda and ind remarks'),(S/'library/Thomason1980/Thomason1980.txt','p. 310, Proposition 2.4'),(H/'nul_primary/Hatcher_AT.txt','p. 422 Proposition 4A.2')]:
 receipts.append([p.name,'human',str(p),sha(p),loc])
with (R/'COMPARISON_SOURCES.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['key','role','url_or_input','sha256','locator']);w.writerows(receipts)

with (B/'CHECK_EVENTS.tsv').open('a',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 for label,key,msg in [
 ('prop:relations-unit','A.3','Recovered the retraction implication using the inverted unit and the triangular identities.'),
 ('prop:relations-ind','A.4','Taking the limit of the test bijections gives the exact precomposition by the ind-unit.'),
 ('prop:relations-descend','A.1, A.7','Whiskering and the product cylinder give the quotient; the universal element also identifies the canonical descended comparison.'),
 ('prop:relations-local','C.1–4','Independently obtained the classification from the one-type criterion and the specified units.'),
 ('cor:relations-converses','C.5–6','A biset obstruction and the fibrant countable order recover the failures of coreflectivity and locality.'),
 ('cor:relations-original','E.17','Derived the same-index groupoid assertion using a different route through groups. Only the filtered conclusion is credited here.'),
 ('cor:relations-larger','B.3, B.6','Recovered the two truncation cases, conjugation action and common-stage tests.'),
 ('prop:relations-union','E.18','One-object group probes factor with finite object set, then groupoid tests assemble over components.'),
 ]:
  w.writerow([label,now,model+('higher_cathot' if key=='E.18' else 'reflections'),'independent re-proof',key+'. '+msg+' Same-model reconstruction; supplied statements and separately indicated admitted inputs available.',''])
def append(p,txt):
 with (B/p).open('a') as f:f.write('\n## Relations among representatives — '+now+'\n\n'+txt.strip()+'\n')
append('DECISIVE_STEPS.md',r"""For 4.118 every intermediate functor of a zigzag out of the enlarged category inverts the old arrows on restriction. An extension map exists on the entire colimit, not just its generators. Its second inverse identity uses completion of the localization zigzag and that every backward arrow then has a quasi-inverse. The independent control in bounded_control.py contrasts two versus three classes for the glued span when the hypothesis is dropped. The 28-arrow calculation shows why the intermediate functors matter. For 4.116 the coproduct test fails in the infinite fence although every finite family has a common finite bound. For 4.120 one-object probes see arbitrary isotropy; replacing them by finite groups need not recover the groupoid. No preservation of arbitrary coproducts in the categorical homotopy quotient was used.""")
append('REFEREE.md',r"""In 4.113 only the outer limit is needed. At 4.115 the inverse to the unit is asserted modulo zigzags, not up to equivalence of ordinary categories. At 4.118 the inverse must be two-sided for arbitrary diagrams: a proof just using injections into a colimit of sets would need filteredness. A separate worker (higher_cathot) reproduced the bounded comparison, including the second identity. The worker reflections reconstructed the other indicated assertions and a route through acyclic groups for the unbounded comparison. This is not a journal-style reading of the completed volume.""")
append('NOTATION.md',r"""In 4.26 \(L,R\) denote the two adjoints of manuscript Chapter V pp. 37–42, and \(W_L\) their class of arrows inverted by the left functor. We use \(i\) for a source stage and \(j\) for a target stage. The functor \(q_A:A\to\Pi_1 A\) freely inverts all arrows; \(\mathcal G\) takes natural isomorphism classes. In 4.119 \(P\) is a separate ordinary localization on groupoids, formed in an auxiliary universe.""")

append('TOME_PLAN.md',r"""Chapter IV section 4.26 admits nine numbered statements on reflection, descent, invariance, arbitrary relations, larger classes and unions. Allocation is in records/relations/RELATIONS_RECEIPT.json. Chapter totals are \(37,25,27,120,48\). The additional proofs of 4.79–86 do not change these numbers.""")
append('OPEN_DECISIONS.md',r"""Manuscript p. 40 of Chapter V has a rightward arrow for the right adjoint. Both sides of the equation on this page and the adjunction on p. 37 determine its type. See READING_FLAGS.tsv. The English and French record of scan 044 lines 4–8 retains its uncertainty marks in the reader. Scan 048 failed twice with HTTP 503; rely on the supplied texts for that page, with no claim of a fresh visual confirmation. The initial link collection ran during a partial write of the auxiliary file and refused to replace the link ledger. Rerunning on its complete third pass gave 63 rows, 58 distinct PDF destinations in each edition.""")
append('records/HOW_THE_RUN_WORKED.md',r"""The bounded arbitrary-colimit proof was found by reconsidering how a split map in the localization acts on the original zigzags. The earlier printed group argument had been seen and was not used as proof of the bounded strengthening. A distinct same-model worker obtained the same construction from the earlier bound statement and its proof. The worker reflections independently used another group construction. The nine labels received no human sign-off. The printed statements are tracked separately from all earlier project records, with preceding model roles preserved where identifiable.""")
append('PROGRESS_LEDGER.md',r"""Twenty index decisions on local representatives are identified in records/relations/RELATIONS_RECEIPT.json. The original count now stands at 271 decisions and one open. Changes to the height proofs and link metadata are not new decisions. The failure of the Drive service for checkpoint 14 and the quota exception are recorded in the run-level initial attempts record.""")

