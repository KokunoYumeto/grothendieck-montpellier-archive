from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib,collections
B=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6');A=B/'TOME_III_A'
now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,fields,rows):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
s=(A/'chapters/01ah_cubic_eight_field.tex').read_text();statements={}
for m in re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}.*?\\end\{\1\}',s,re.S):
 label=re.search(r'\\label\{([^}]+)\}',m.group()).group(1);statements[label]=(m.group(1),m.group())
assert len(statements)==3
labels=list(statements)
ef,events=load('CHECK_EVENTS.tsv');created=[]
def event(cid,actor,typ,outcome,which,scope,record,date=now):
 assert not any(e['check_id']==cid for e in events)
 e=dict(statement_id='; '.join(which),date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid)
 events.append(e);created.append(e)
main=['lem:aq-cubic-eight-field']
event('C6-A-EIGHT-FIELD-INDEPENDENT','proof_programs','independent re-proof','PASS: separate same-model statement-led field derivation',main,
 r'The target statements and canonical arithmetic comparison in 01aa were permitted; original received target proofs, source context and other worker notes were excluded before freeze. Complete direct group-law derivation constructs an eighth-division basis, recovers both radicals, proves independence over \(\mathbb Q^{ab}\), computes the actual scalar table by secant addition, and retains the exact sign in the arithmetic Tate dictionary. The canonical arithmetic comparison is an input, not independently reproved.',
 'records/work_in_progress/C6_cubic_eight_field_fresh.tex; chapters/01ah_cubic_eight_field.tex',date='2026-12-13T17:42:00+00:00')
event('C6-A-EIGHT-FIELD-SOURCE','inspect_attachments','targeted proof check','PASS: complete source-aware derivation and primary interfaces',labels,
 r'Complete supplied proof read, then every halving root, inverse formula, field inclusion, infinite-base independence argument, scalar image and exact arithmetic sign reconstructed. Bounded actual CM inclusions are proved by finite endomorphism centralizers. Bekker–Zarhin Section2 and NTY arithmetic formulas read at the printed locators. Both full distinct methods are retained; no common-field GT map or global field-coordinate compatibility is inferred.',
 'records/work_in_progress/C6_cubic_eight_field_source_check.tex; chapters/01ah_cubic_eight_field.tex')
event('C6-A-EIGHT-FIELD-ROOT','root','targeted proof check','PASS: all steps in both complete methods checked',labels,
 r'Root read both entire derivations, checked every group-law sign, all six root phases, both field inclusions, independence over the infinite abelian base, actual existence of all four Galois scalars, the two distinct scalar-action arguments, and the origin-preserving rational Mordell isomorphism. The normalized Tate action retains its \(\kappa\) factor; scalar \([-1]\) fixes the specified radical. Canonical conversion and all added assertions checked. Human bounded primary passages actually read and source corrections retained.',
 'chapters/01ah_cubic_eight_field.tex; records/work_in_progress/C6_cubic_eight_field_fresh.tex; records/work_in_progress/C6_cubic_eight_field_source_check.tex')
event('C6-A-EIGHT-SOURCE-CONTROLS','root','computation or formal certificate','PASS: root rerun of40 exact checks',labels,
 r'Root read and executed the independently written source-aware program. All40 exact Sympy controls pass: general halving and inverse identities, four-division polynomial, all six radical phases, norm-one units modulo eight, sign correction, Gaussian three-torsion ordinate and two explicit halving-source counterexamples. Infinite-base degree and arithmetic representation identification are proved in prose, not inferred from computation.',
 'code/C6_cubic_eight_field_controls.py; records/work_in_progress/C6_cubic_eight_field_controls.json')
event('C6-A-EIGHT-FRESH-CONTROLS','root','computation or formal certificate','PASS: root rerun of44 exact checks',main,
 r'Root read and executed the separate worker program. All44 controls pass, including universal tangent factorization, exact inverse roots, secant translation, explicit basis coordinates, scalar enumeration and actual sign table. The deliberately incorrect ordinate sign and incorrect linear scalar character are rejected. The field-independence and accepted canonical comparison scopes remain separate.',
 'code/c6_cubic_eight_field_controls.py; code/c6_cubic_eight_field_controls.json')
inf,inv=load('INVENTORY.tsv');byid={r['row_id']:r for r in inv}
native={'A-49a411a97c39f8374330':'lem:aq-cubic-eight-field','A-9a87fd18751d3f12d0c2':'lem:aq-cubic-eight-field'}
for rid in native:assert not byid[rid]['status']
for label in labels:
 if label in native.values():continue
 sid='C6:TOME_III_A:'+label;rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20];assert rid not in byid
 row={k:'' for k in inf};kind,statement=statements[label]
 row.update(row_id=rid,source='ours',source_locator='chapters/01ah_cubic_eight_field.tex',source_id=sid,id_namespace='C6',kind=kind,origin='ours',source_statement=statement,source_classification_as_received=json.dumps({'supporting_result':True,'exact_whole_result_human_attribution':label=='lem:aq-complete-halving'}),inherited_check_count='0',checks=json.dumps({'this_run':[]}))
 inv.append(row);byid[rid]=row;native[rid]=label
scopes={
 'lem:aq-cubic-eight-field':r'Complete two native statements, strengthened by the four-division field and full scalar table. Both inclusions, degree four over \(\mathbb Q^{ab}\), scalar \([-1]\) fixing \(v\), and the actual prescribed arithmetic bit are proved.',
 'lem:aq-complete-halving':r'Classical full halving criterion and explicit formulas with recovered roots and equality of coordinate fields, including points of order two. Human attribution to Bekker–Zarhin at its printed scope.',
 'lem:aq-cubic-eight-CM-inclusions':r'Actual inclusions \(v\in K_3^{ab}\) and \(3^{1/8}\in K_3^{ab}K_4^{ab}\) from finite CM centralizers and an explicit three-torsion ordinate. No full intersection or GT quotient assertion.'}
for rid,label in native.items():
 row=byid[rid];kind,statement=statements[label]
 row.update(statement=statement,printed_label=label,status='proved',place='Chapter1; chapters/01ah_cubic_eight_field.tex; '+r'\pageref{'+label+'}; current274-page PDFs precede this integration.',credited_to='Bekker–Zarhin classical halving method, Milne torsion structure, Sutherland Weil pairing, NTY exact arithmetic frame; GPT-6 Astra (OpenAI), ChatGPT Pro mode: inspect_attachments source-aware derivation, proof_programs separate same-model field reproof, root complete checking and control reruns, each at the recorded scope.',reason=scopes[label],statement_faithfulness='Complete received statement covered; additional clauses are explicit. The arithmetic domain is retained.',formal_or_ai_check='Two full mathematical derivations and two separately written exact control programs; no formal proof certificate of the field argument claimed.',human_expert_review='No human expert review of the present manuscript claimed.',processing_state='Integrated; PDF scope is recorded in records/current_build/BUILD_SCOPE.md.',publication_boundary=scopes[label])
 c=json.loads(row['checks']) if row['checks'] else {};own=c.setdefault('this_run',[]);have={e.get('check_id') for e in own}
 for e in created:
  if label in e['statement_id'].split('; ') and e['check_id'] not in have:own.append(e)
 row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
save('INVENTORY.tsv',inf,inv);save('CHECK_EVENTS.tsv',ef,events)
tf,tiers=load('HUMAN_ACCESS_TIERS.tsv');pf,prov=load('PROVENANCE.tsv')
for label in labels:
 human=label=='lem:aq-complete-halving';assert not any(r['statement_id']==label for r in tiers)
 tiers.append(dict(statement_id=label,tier='a' if human else 'd',scope='Openly read human statement and complete needed halving argument, including inverse recovery.' if human else 'Assembled arithmetic result with exact human inputs. No inspected human proof of the complete marked statement and no novelty claim.',evidence='chapters/01ah_cubic_eight_field.tex; exact primary scopes in LITERATURE.tsv',recorded_at=now))
 prov.append(dict(statement=label,role='Human result and method credits; complete AI reconstruction',names='Bekker; Zarhin; Milne; Sutherland; Nakamura; Tsunogai; Yasuda',sources='Bekker–Zarhin2017; Milne2021; Sutherland2025; NTY2010',locators='BZ Section2 Theorem2.1, formulas3–8 and inverse pp2–4; MilneEC2 III.3.12 pp97–98; Sutherland23.23 pp10–11, first four properties; NTY(1.1),(1.2)p432 and4.7–4.16 pp443–446',new_and_whose='The halving criterion and methods are human mathematics. The exact marked division-field calculation is reconstructed from the received AI statement with two complete methods; source-aware and separate statement-led scopes are distinguished in CHECK_EVENTS. No priority claim.',read='Root read both full current derivations and all needed bounded primary passages. Whole-result search inspected received references, exact halving sources, and arXiv division-field literature. González-Jiménez–Lozano-Robledo Corollary2.5 gives the classical four-division field, not the whole eight-division/GT-marked result. No human whole-proof attribution beyond actual reading.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root, inspect_attachments and proof_programs at distinct recorded scopes',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',tf,tiers);save('PROVENANCE.tsv',pf,prov)
lf,links=load('LIBRARY_LINKS.tsv')
for rid,num in [('A-49a411a97c39f8374330','101.104'),('A-9a87fd18751d3f12d0c2','152.244')]:
 row=byid[rid];assert not any(r['eid']==row['source_id'] for r in links)
 links.append(dict(eid=row['source_id'],library_number=num,tome='TOME_III_A',label=row['printed_label'],theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lf,links)

# Add catalogue links to their actual newly printed theorem headings.
catalog={r['eid']:r for r in csv.DictReader(open('/workspace/scratch/6b8fb456713c/inputs/TOME_III_A/index/LIBRARY.tsv'),delimiter='\t')}
for p in (A/'chapters').glob('01a*.tex'):
 text=p.read_text()
 for label in {r['label'] for r in links}:
  relevant=[r for r in links if r['label']==label]
  pattern=r'(\\begin\{(?:theorem|lemma|proposition|corollary)\})(\[[\s\S]*?\])?(\s*\\label\{'+re.escape(label)+r'\})'
  m=re.search(pattern,text)
  if not m:continue
  missing=[r for r in relevant if r['library_number'] not in m.group()]
  if not missing:continue
  additions=[]
  for j,r in enumerate(missing):
   url=catalog[r['eid']]['url'].replace('#',r'\#')
   additions.append(r'\href{'+url+'}{results library '+r['library_number']+'}')
  title=m.group(2)[1:-1] if m.group(2) else ''
  title=(title+'; ' if title else '')+'; '.join(additions)
  replacement=m.group(1)+'['+title+']'+m.group(3)
  text=text[:m.start()]+replacement+text[m.end():]
 p.write_text(text)
# Heading links are presentation only; keep the inventory's printed statement synchronized.
for row in inv:
 label=row['printed_label']
 if not label:continue
 for p in (A/'chapters').glob('01a*.tex'):
  text=p.read_text();m=re.search(r'\\begin\{(theorem|lemma|proposition|corollary)\}(?:(?!\\end\{\1\}).)*?\\label\{'+re.escape(label)+r'\}.*?\\end\{\1\}',text,re.S)
  if m:row['statement']=m.group();break
save('INVENTORY.tsv',inf,inv)

litf,lit=load('LITERATURE.tsv')
newlit=[
 ('C6ABekkerZarhin2017','Bekker, Boris M.; Zarhin, Yuri G.','The divisibility by 2 of rational points on elliptic curves','2017-02-09','Classical halving criterion, both coordinates, inverse roots; exact source repairs','Section2, Theorem2.1, formulas3–8, inverse and Example2.2 pp2–4; bounded Theorem2.3 proof corrections p5','https://arxiv.org/pdf/1702.02255v2','Root and inspect_attachments read and visually checked the required pages and repaired literal signs/subscripts. No whole-paper review.'),
 ('C6AMilneEC2021','Milne, James S.','Elliptic curves, second edition','2021','Characteristic-zero torsion structure','ChapterIII, Theorem3.12 and preceding torus calculation pp97–98','https://www.jmilne.org/math/Books/EC2.pdf','Root and proof_programs read the exact statement and preceding calculation; root also read the proof and its base-change argument. Used as bounded classical input.'),
 ('C6ASutherlandWeil2025','Sutherland, Andrew V.','Divisors and the Weil pairing, 18.783 Lecture23','2025-12-04','Bilinearity, alternation, nondegeneracy and Galois equivariance imply the determinant character','Theorem23.23 pp10–11, first four properties; bounded proof repairs in source appendix','https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec23.pdf','Root read the complete statement and proofs of the four used properties. The printed alternation calculation requires the composition/power repair recorded in SOURCE_FINDINGS. Later isogeny proof is not used.'),
 ('C6AHalbeisenHungerbuhler2023','Halbeisen, Lorenz; Hungerbühler, Norbert','Halving formulae for points on elliptic curves','2023-02-01','Ancillary source findings, not an uncorrected proof input','Introduction, Theorem1 and Corollary2, authorPDF pp1–4; versioned arXiv2302.00568v1 comparison','https://people.math.ethz.ch/~halorenz/publications/pdf/div2.pdf','Root and inspect_attachments actually viewed cited PDF pages, checked counterexamples and precise repairs. No whole-paper review; the true halving criterion is proved independently with Bekker–Zarhin method credit.'),
 ('C6AGonzalezLozano2021','González-Jiménez, Enrique; Lozano-Robledo, Álvaro','Elliptic curves with abelian division fields','2021-06-18','Bounded closest-literature search and classical four-division formula; no whole eight-division identification imported','arXiv1511.08578v2, Proposition2.4 and Corollary2.5 including proof pp3–4; abstract and CM statement read','https://arxiv.org/pdf/1511.08578v2','Root read the exact primary passages. This source gives the root-difference four-division field and studies abelian fields over Q; it is not credited with the complete current marked result.')]
for key,authors,title,date,how,loc,url,verification in newlit:
 assert not any(r['identifier']==key for r in lit)
 lit.append(dict(identifier=key,authors=authors,title=title,date=date,where_used='chapters/01ah_cubic_eight_field.tex; chapters/99_source_findings.tex; bounded literature audit',how_used=how,verification=verification,locator=loc,url=url))
save('LITERATURE.tsv',litf,lit)
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## C6 cubic eight-division field integrated — '+now+'\n\nTwo complete native occurrences,101.104 and152.244, are proved and printed in01ah, with two supporting lemmas. Both methods are complete: all halving radicals and an explicit torsion basis with pointwise scalar actions. The main field calculation has a separate statement-led same-model reproof; its accepted arithmetic comparison is disclosed as input. Root reran40 and44 exact controls. This one connected mathematical integration proves the actual arithmetic radical bit and bounded CM inclusions, not the full common-field GT map. Thirteen bounded halving-source findings are individually recorded and printed with checked repairs. Catalogue links omitted from several earlier C6 headings were inserted without changing their mathematical status.\n')
with (A/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Cubic eight-division field — '+now+'\n\n'+scopes['lem:aq-cubic-eight-field']+' '+scopes['lem:aq-cubic-eight-CM-inclusions']+' Both full proof methods are printed.\n')
with (A/'chapters/00_new_findings.tex').open('a') as f:f.write(r'''

\paragraph{The cubic eight-division field.}
Lemma~\ref{lem:aq-cubic-eight-field} identifies the complete field
\(\mathbb Q^{\mathrm{ab}}(E_3[8])\) with
\(\mathbb Q^{\mathrm{ab}}(3^{1/4},(2+\sqrt3)^{1/4})\),
proves its degree four, and calculates all four actual scalar actions.
The exact signed arithmetic comparison gives the action on the chosen
radical; the scalar \([-1]\) fixes it. Both the all-radicals proof
and the explicit-basis proof are printed in full.
Lemma~\ref{lem:aq-cubic-eight-CM-inclusions} supplies actual bounded
CM-field inclusions through a Gaussian three-torsion ordinate.
The complete halving criterion is credited to its human sources,
with the needed source corrections in the findings appendix.
''')
counts=collections.Counter(r['status'] for r in inv)
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(counts),'checks':len(events),'tiers':len(tiers),'provenance':len(prov),'links':len(links),'literature':len(lit)},indent=2))
