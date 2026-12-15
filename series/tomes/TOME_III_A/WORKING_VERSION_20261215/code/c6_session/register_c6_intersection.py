from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib,collections
B=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat();rel='chapters/01ai_radical_cm_intersection.tex'
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
s=(A/rel).read_text().replace('the accepted joint rational Kummer theorem','the joint rational Kummer theorem')
(A/rel).write_text(s)
statements={}
for m in re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}.*?\\end\{\1\}',s,re.S):
 label=re.search(r'\\label\{([^}]+)\}',m.group()).group(1);statements[label]=(m.group(1),m.group())
assert len(statements)==6
labels=list(statements); main='thm:c6rc-field';ef,ev=load('CHECK_EVENTS.tsv');created=[]
def event(cid,actor,typ,outcome,which,scope,record,date=now):
 assert not any(e['check_id']==cid for e in ev)
 e=dict(statement_id='; '.join(which),date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid);ev.append(e);created.append(e)
event('C6-A-RCM-FIELD-SOURCE','cubic_independent','targeted proof check','PASS: complete source-aware field derivation',labels,
 r'The full received field proof and its proposed CM quotient were exposed. The field intersection, simultaneous primewise commutators, both exceptional eighth-root inclusions, arithmetic CM intersection, infinite Galois fibre product and specified-map comparison were rederived. This note deliberately does not instantiate the actual GT CM map. No statement-only independence claimed.',
 'records/work_in_progress/C6_radical_cm_intersection.tex; '+rel)
event('C6-A-RCM-FIELD-INDEPENDENT','normalized_cubic_fresh','independent re-proof','PASS: separate same-model statement-led arithmetic derivation',[main,'cor:aq-rcm-commutator-width'],
 r'The target statements and the established complete joint Kummer interface were permitted. Earlier radical-quotient exposure is disclosed. Neither original target proof nor the other target derivation was read before the18:01:56UTC freeze. The full arithmetic intersection is proved by a two-commutator construction and elementary cyclic/abelian fields of degrees8,8,16. This is one procedure for the complete field theorem; it does not reprove the accepted Kummer input or construct a GT CM quotient.',
 'records/work_in_progress/C6_radical_CM_intersection_fresh.tex; '+rel,'2026-12-13T18:01:56+00:00')
event('C6-A-RCM-FIELD-POSTFREEZE','normalized_cubic_fresh','targeted proof check','PASS: full source-aware comparison and explicit auxiliary-field bridge',labels,
 r'After the independent freeze the complete916-line source-aware note was first read at18:05:59UTC; comparison completed18:09:49UTC. Both whole field proofs, the two extra arithmetic lemmas and the abstract comparison statement were checked. The comparison explicitly proves that the degree16 elementary field is the Gaussian three-division field with sqrt2 adjoined, with its exact cyclic octic quotient and restriction kernel. Milne bounded scalar-CM passages were actually read. No new independent-procedure claim is made for this comparison.',
 'records/work_in_progress/C6_radical_CM_intersection_postfreeze_comparison.tex; '+rel,'2026-12-13T18:09:49+00:00')
event('C6-A-RCM-FIELD-ROOT','root','targeted proof check','PASS: all steps in both complete proofs and comparison checked',labels,
 r'Root read all916 source-aware lines,646 separate-proof lines and344 comparison lines, and checked the full canonical conversion. The infinite-product commutator construction, finite-prime independence, closedness/width bound, all exceptional radical automorphisms, nonsquareness by an involution, degree16 group law, actual E4[3] coordinates and restriction kernel, infinite fibre product, and exact crossed-defect assumptions were rederived. The two native source statements were compared in full. No actual GT map is inferred at this stage.',
 rel+'; records/work_in_progress/C6_radical_CM_intersection_postfreeze_comparison.tex')
event('C6-A-RCM-FIELD-CONTROLS','root','computation or formal certificate','PASS: root rerun of the separate exact control program',[main,'cor:aq-rcm-commutator-width','prop:aq-rcm-auxiliary-torsion'],
 r'Root read all267 lines and reran the program; every assertion passes. Complete finite affine quotients at moduli48,72,120 have derived orders64,324,2500 equal to the full claimed products; the correlated-projection negative control has only half the product. Exact quotient-ring automorphisms verify the three fields with8,8,16 automorphisms. Infinite-product surjectivity and field degrees remain prose proofs, not computational inferences.',
 'code/C6_radical_CM_intersection_fresh_controls.py; code/C6_radical_CM_intersection_fresh_controls.json')
inf,inv=load('INVENTORY.tsv');byid={r['row_id']:r for r in inv}
native={'A-a9e85605f689ae23b159':main,'A-98acd606b208df636d66':main};received=set(native)
for rid in native:assert not byid[rid]['status']
for label in labels:
 if label==main:continue
 sid='C6:TOME_III_A:'+label;rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20];assert rid not in byid
 r={k:'' for k in inf};r.update(row_id=rid,source='ours',source_locator=rel,source_id=sid,id_namespace='C6',kind=statements[label][0],origin='ours',source_statement=statements[label][1],source_classification_as_received=json.dumps({'supporting_result':True,'exact_whole_result_human_attribution':False}),inherited_check_count='0',checks=json.dumps({'this_run':[]}));inv.append(r);byid[rid]=r;native[rid]=label
scopes={main:r'Complete common-field theorem, positive radical coordinates and full cyclotomic conjugation weight, with both full proofs. The actual CM quotient on GT remains a separate construction.',
'cor:aq-rcm-commutator-width':r'The ordinary derived subgroup over F12 equals the specified full product, is closed, and every element is a product of at most two commutators.',
'prop:aq-rcm-auxiliary-torsion':r'The explicit degree16 elementary field is exactly K4(E4[3],sqrt2); its cyclic octic subfield and order-two restriction kernel are computed, and sqrt2 is excluded from that subfield.',
'prop:c6rc-cm-intersection':r'The complete intersection of the two maximal abelian CM fields is k(3^(1/4)), by two abelian index-two subgroups and an explicit dihedral extension.',
'lem:c6rc-arithmetic-fibre':r'The simultaneous arithmetic fibre-product statement for possibly infinite Galois extensions, proved with closed normal kernels and a common lift.',
'lem:c6rc-abstract-defect':r'The exact crossed law and joint-image criterion for two specified maps; the actual arithmetic fibre-product hypothesis and conjugation action are stated. No unconstructed GT map is assumed.'}
for rid,label in native.items():
 r=byid[rid];r.update(statement=statements[label][1],printed_label=label,status='proved',place='Chapter1; '+rel+'; '+r'\pageref{'+label+'}; current313-page PDFs precede this integration.',credited_to='Human methods: Moree–Stevenhagen finite-rank quadratic entanglement, Palenstijn radical description, Milne classical class fields and integral scalar CM. GPT-6 Astra (OpenAI), ChatGPT Pro mode: cubic_independent source-aware proof, normalized_cubic_fresh separate statement-led proof and post-freeze comparison, root complete checking, at their recorded scopes.',reason=scopes[label],statement_faithfulness='Complete received statement covered; all original source_statement data retained. Added auxiliary claims are printed explicitly.',formal_or_ai_check='Two full methods, separate same-model main reproof, source-aware comparison and exact program rerun; no formal certificate of the infinite field theorem.',human_expert_review='No human expert review of the manuscript claimed.',processing_state='Integrated; PDF scope is recorded in records/current_build/BUILD_SCOPE.md.',publication_boundary=scopes[label])
 c=json.loads(r['checks']) if r['checks'] else {};own=c.setdefault('this_run',[]);have={e.get('check_id') for e in own}
 own.extend(e for e in created if label in e['statement_id'].split('; ') and e['check_id'] not in have);r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
save('INVENTORY.tsv',inf,inv);save('CHECK_EVENTS.tsv',ef,ev)
tf,tiers=load('HUMAN_ACCESS_TIERS.tsv');pf,prov=load('PROVENANCE.tsv')
for label in labels:
 assert not any(r['statement_id']==label for r in tiers)
 tiers.append(dict(statement_id=label,tier='d',scope='Assembled arithmetic or group-theoretic result with bounded classical inputs; no inspected human proof of this entire printed statement, and no absence or priority claim.',evidence=rel+'; bounded primary reading in LITERATURE.tsv',recorded_at=now))
 prov.append(dict(statement=label,role='Human method credits; complete source-aware and separate AI derivations',names='Moree; Stevenhagen; Palenstijn; Milne',sources='Moree–Stevenhagen2013; Palenstijn2014; MilneCFT2020; MilneMF1997',locators='Moree–Stevenhagen Section2 equations2.1–2.4 and Theorem2.5 complete finite-rank proof; Palenstijn Theorem3.1/Example3.4 pp47–48 at inherited reading scope; MilneCFT I.4.16 pp49–50; MilneMF Remark12.12/Proposition12.13 p119',new_and_whose='Classical quadratic-entanglement, Galois-theoretic and CM methods are credited to humans. The exact simultaneous intersection and two explicit complete derivations are AI reconstructions of the received statements, with the commutator-width and explicit field-comparison refinements stated separately. No novelty or human-review claim.',read='Root read complete needed Moree–Stevenhagen Section2 finite-rank argument and bounded Milne passages. Closest literature was compared at these exact scopes; a human whole-proof attribution beyond them is not made. Root read both entire current proofs and complete post-freeze comparison.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root, cubic_independent, normalized_cubic_fresh, at distinct recorded scopes',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',tf,tiers);save('PROVENANCE.tsv',pf,prov)
lf,links=load('LIBRARY_LINKS.tsv')
for rid,num in [('A-a9e85605f689ae23b159','152.48'),('A-98acd606b208df636d66','101.18')]:
 assert not any(r['eid']==byid[rid]['source_id'] for r in links)
 links.append(dict(eid=byid[rid]['source_id'],library_number=num,tome='TOME_III_A',label=main,theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lf,links)
b=(A/'TOME_BODY.tex').read_text();target='\\input{'+rel+'}'
assert target not in b;b=b.replace('\\input{chapters/02_relation_IV_outer_reduction.tex}',target+'\n\\input{chapters/02_relation_IV_outer_reduction.tex}');(A/'TOME_BODY.tex').write_text(b)
bib=(A/'TOME_references.bib').read_text();assert 'C6AMoreeStevenhagen2013,' not in bib
bib+=r'''

@misc{C6AMoreeStevenhagen2013,
 author = {Moree, Pieter and Stevenhagen, Peter},
 title = {Computing Higher Rank Primitive Root Densities},
 year = {2013},
 howpublished = {arXiv:1203.4313v2},
 url = {https://arxiv.org/abs/1203.4313v2},
 note = {Version dated 28 October 2013 in the primary source; arXiv v2 posted 29 December 2013. Section 2, equations (2.1)--(2.4), Theorem 2.5 and its proof},
 annote = {The complete needed finite-rank quadratic-entanglement argument was actually read. Its infinite-prime compactness extension and the precise radical--CM intersection are proved in this tome; no whole-result attribution or priority claim is made.}
}

@misc{C6AGhateCM2000,
 author = {Ghate, Eknath},
 title = {Complex Multiplication},
 year = {2000},
 howpublished = {Winter School on Elliptic Curves, Harish-Chandra Research Institute, 8--25 November 2000},
 url = {https://mathweb.tifr.res.in/~eghate/cm.pdf},
 note = {Lemma 7.2, p.14; Proposition 8.1, p.15; Theorem 8.3, p.16, proof pp.18--20; Proposition 8.4 with proof, pp.16--18},
 annote = {The bounded Weber-fibre, full-torsion abelianness and ray-class arguments were read completely at their stated scopes. The full-torsion assertion is over the Hilbert class field; for the two class-number-one models this is the CM field. The adelic main theorem in Section 9 is stated with a reference, and its proof is not claimed to have been read here.}
}
''';(A/'TOME_references.bib').write_text(bib)
lh,lit=load('LITERATURE.tsv')
newlit=[('C6AMoreeStevenhagen2013','Moree, Pieter; Stevenhagen, Peter','Computing higher rank primitive root densities','2013-12-29','Finite-rank simultaneous radical image and quadratic entanglement method','Section2 equations2.1–2.4, Theorem2.5 and complete proof; primary TeX version28October2013, arXiv1203.4313v2','https://arxiv.org/abs/1203.4313v2','Root read the entire needed finite-rank argument and title/version. Infinite-rank compactness and the complete intersection are proved separately; no whole-result attribution.'),('C6AMilneMF1997','Milne, James S.','Modular Functions and Modular Forms','1997','Integral CM scalar action and finite ray-class statement','Corollary12.11, Remark12.12, Proposition12.13 p119 and proofs; Theorem12.27 setup/statement and accompanying outline p124','https://www.jmilne.org/math/CourseNotes/MF110.pdf','Root read the bounded text, checked p119 image, and read the complete statement plus short outline at12.27. No full CM-theorem proof reading is claimed; local corrections are printed.'),('C6AGhateCM2000','Ghate, Eknath','Complex Multiplication','2000-11','Weber fibres, actual torsion abelianness over H, every ray field in full torsion','Lemma7.2 p14; Proposition8.1 p15; caveat p16; Theorem8.3 p16/proof pp18–20; Proposition8.4 pp16–18','https://mathweb.tifr.res.in/~eghate/cm.pdf','Root read the complete bounded statements and proofs in primary text. inspect_attachments separately read class-field preliminaries pp5–6, Sections7–8 and the exact theorem proofs, and visually checked pp14–16,18–20. No full proof of Section9 adelic reciprocity read.')]
for key,authors,title,date,how,loc,url,verification in newlit:
 assert not any(r['identifier']==key for r in lit)
 lit.append(dict(identifier=key,authors=authors,title=title,date=date,where_used=rel+'; CM-frame derivations; findings appendix',how_used=how,verification=verification,locator=loc,url=url))
for r in lit:
 if r['identifier']=='MilneCFT':
  r['locator']+='; new C6 bounded scope: V Theorem1.7 pp150–151; Theorems3.5–3.6 and Remark3.8 p158'
  r['verification']+=' Root read complete V.1.7 statement/proof and actual p151 image, plus V.3.5–3.6 statements and Remark3.8. No complete class-field existence/reciprocity proof reading is claimed.'
save('LITERATURE.tsv',lh,lit)
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## C6 common radical–CM field integrated — '+now+'\n\nTwo complete native occurrences,152.48 and101.18, are decided and printed in01ai with five supporting statements. Both whole methods are retained, including the separate statement-led two-commutator proof and explicit elementary degree16 field. The post-freeze comparison proves its exact relation to Gaussian three-torsion. Root read every proof and reran the exact controls. This one connected mathematical integration identifies the actual arithmetic common field; the full GT CM quotient and discrepancy specialization are still separate current work. The current313-page PDFs precede01ai; the next scheduled build is18:52UTC.\n')
with (A/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Exact common radical–CM field — '+now+'\n\n'+scopes[main]+' '+scopes['cor:aq-rcm-commutator-width']+' '+scopes['prop:aq-rcm-auxiliary-torsion']+'\n')
with (A/'chapters/00_new_findings.tex').open('a') as f:f.write(r'''

\paragraph{The complete radical--CM intersection.}
Theorem~\ref{thm:c6rc-field} identifies the actual common field as
\(k(q^{1/12}:q\text{ prime},2^{1/8},3^{1/8})\), with all positive
radical coordinates and their cyclotomic conjugation action.
Both complete methods are printed. The second proves that the ordinary
commutator subgroup over \(F_{12}\) is closed and has commutator width
at most two. Proposition~\ref{prop:aq-rcm-auxiliary-torsion} identifies
its explicit auxiliary degree-sixteen field with the Gaussian
three-division field after adjoining \(\sqrt2\).
The arithmetic CM intersection and infinite Galois fibre-product
argument are also proved in full. The comparison lemma states all
hypotheses on the two maps before deriving its crossed discrepancy.
''')
counts=collections.Counter(r['status'] for r in inv)
rr=(B/'README.md').read_text().replace('10,528 inventory rows:145 proved,23 known and cited, and10,360','10,533 inventory rows:152 proved,23 known and cited, and10,358').replace('19 newly decided native occurrences in C6 and17 new supporting rows','21 newly decided native occurrences in C6 and22 new supporting rows').replace('The new radical–CM intersection and CM-quotient derivations are retained as ongoing work outside this build.','The complete radical–CM intersection is integrated in01ai after this build; the actual GT CM quotient remains under final checking.')
(B/'README.md').write_text(rr)
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(counts),'checks':len(ev),'tiers':len(tiers),'provenance':len(prov),'links':len(links),'literature':len(lit)},indent=2))
