#!/usr/bin/env python3
"""Admit the separately checked first sixteen component/order results.

No completion claim; no modification of the original completion checker.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil, sys

B=Path(__file__).resolve().parents[1]
R=B/'records/C3_158_COMPONENT_COORD'
S=B/'records/C3_158_COMPONENT_SOURCE'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
NOW=datetime.now(timezone.utc).isoformat()
DRY='--prepare' in sys.argv
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f,delimiter='\t'); rows=list(z)
    assert all(None not in row and None not in row.values() for row in rows),p
    return z.fieldnames,rows
def backup(p):
    q=R/'before_admission'/p.relative_to(B);q.parent.mkdir(parents=True,exist_ok=True)
    assert not q.exists(),q
    if p.exists():shutil.copy2(p,q)
def write(p,fields,rows):
    backup(p)
    with p.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows)
def textwrite(p,t):backup(p);p.write_text(t)
def cell(t):return t.strip().replace('\n',r'\n')

assert not (R/'ADMISSION.json').exists()
assert not (B/'chapters/49_components.tex').exists()
seals={
 'records/C3_158_COMPONENT_INDEPENDENT/FIRST.md':'567b0e9ce16708d0f69c10b937ec8844db6d946d3d4b906dbc326cec948f4d03',
 'records/C3_158_SUBSET_INDEPENDENT/FIRST_DERIVATION.tex':'8797c212fb111d93c28f35dd9e4c6cb71257191942a9acda02d403b524af715d',
 'records/C3_158_FINITE_ORDER_INDEPENDENT/FIRST.tex':'ae5304dda163385cab0135e641782ae4f966e14ad16593500b165e73d8628330',
 'records/C3_158_COMPONENT_INDEPENDENT/POSTSEAL_COMPARISON.md':'078f08f97440bc437fd33e80ed0cd3494132d845bdd7f326b44866c8ef625b16',
 'records/C3_158_SUBSET_INDEPENDENT/COMPARATIVE_VERDICT.md':'6e260fad660f1bf3df60e8168b00b4251423ee2305637afc0f69a5837c694f27',
 'records/C3_158_COMPONENT_COORD/WRAPPER_REPAIR_01/FINAL_REVIEW.json':'1ec941c85b33f7a1eb4ea47368d9f234e2f072d3c586cc8f5d11a21750e3d387',
 'records/C3_158_COMPONENT_SOURCE/SOURCE_FINDINGS.tsv':'b7ca25bd8b953e09610ac9389771ff98611cfca6be6b008b038d80d9083fa7e7',
 'records/C3_158_COMPONENT_COORD/COMPONENT_SECTION.tex':'dd3eb4d3c836b12f173d0d0623d0d8237e7abb3f877a307d0a90851bd7ca3396',
 'records/C3_158_COMPONENT_COORD/FINITE_ORE_SECTION.tex':'d706ca53f7402b638d3e1a6e4623694b6edeab3afdefce209e40291c7dc83e5e'}
for rel,h in seals.items():assert sha(B/rel)==h,rel
assert (B/'records/C3_158_TAIL_SOURCE/MACLANE_MOERDIJK_CREDIT.md').exists()
parts=['HEAD.tex','COMPONENT_SECTION.tex','SUBSET_SECTION.tex','FINITE_ORE_SECTION.tex']
chapter='\n\n'.join((R/n).read_text().strip() for n in parts)+'\n'
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|counterexample|remark)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}',re.S)
printed=[]
for n,m in enumerate(pat.finditer(chapter),1):
    lab=re.search(r'\\label\{([^}]+)\}',m[3]);assert lab,m[0][:200]
    printed.append(dict(label=lab[1],kind=m[1],title=m[2] or '',number=f'49.{n}',body=re.sub(r'\\label\{[^}]+\}','',m[3]).strip()))
bylabel={p['label']:p for p in printed}
assert len(printed)==len(bylabel)==16
decisions={
 'thm:component158-flat':('r','The tuple-index proof answers the manuscript left-exactness question without its extra connectivity hypothesis and gives the exact finite-value criterion for all small limits.'),
 'thm:component158-transfer':('r','The explicit triple category supplies the missing passage from representable components to arbitrary presheaves, with the precise connectedness, fundamental-group and weak-homotopy conclusions.'),
 'ce:component158-terminal':('o','The ordered-injection input and explicit preorder retraction refute the questioned terminality lemma and its conditional cofilteredness consequences.'),
 'prop:subset158-fibration':('k','The source construction is proved with the full-powerset and nonempty-powerset conventions distinguished, including the exact surjectivity condition.'),
 'prop:subset158-limits':('k','The source inverse-image intersection and direct-image union formulas are proved, with the empty-intersection obstruction retained.'),
 'cor:subset158-subterminal':('r','Two singleton labels give the exact obstruction and identify the nonempty construction with its support in the subterminal case.'),
 'prop:subset158-representables':('r','The explicit representable-sum calculation proves faithfulness, gives the precise fullness criterion, and separates actual image arrows from ambient arrows.'),
 'ce:subset158-image':('o','The two-label equalizer witnesses failure of closure of the full essential image; the mixed ambient arrow is not falsely represented as an image arrow.'),
 'prop:subset158-topos':('r','The selected-summand limit comparison answers the preliminary topos question under local connectedness, without assuming that the component functor preserves products.'),
 'thm:subset158-fibre-limits':('k','The fixed-shape form of the classical reindexing criterion is proved in both directions, including empty shape; the finite-limit precedent is credited to Bénabou as recorded by Streicher.'),
 'ce:subset158-fibre-limits':('r','The five-object product counterexample and three-object terminal-object control identify exactly the hypothesis omitted from the general source lemma.'),
 'lem:finite158-core':('k','The finite minimal-image permutation mechanism in the manuscript is expressed as the least right ideal, with its factorization through the universal group.'),
 'prop:finite158-zero':('k','The finite right-Ore and trivial-universal-group theorem is proved with a right zero, without the uniqueness and two-sidedness already deleted by the author.'),
 'prop:finite158-rational':('r','The torsion calculation and the stabilizers of every connected act of the group of order two refute the actual all-act rational weakening.'),
 'prop:finite158-endomorphism':('r','The finite endomorphism argument replaces the author-rejected one-object equivalence by the checked bracket comparison and yields a natural contraction under simple connectivity of the weak-initial subcategory.'),
 'prop:finite158-category':('k','The retained finite-category assertion follows at its exact weak-initial-open scope; the cancelled weak-terminal argument is not revived.')}
assert set(decisions)==set(bylabel)
mapping={
 'B-03929':(['prop:subset158-fibration'],'proved','Full and nonempty powersets have the distinct fibration conditions stated in the theorem.'),
 'B-03930':(['prop:subset158-limits'],'proved','The candidate product is valid exactly at the stated nonempty-intersection scope; full powersets allow the empty intersection.'),
 'B-03931':(['thm:component158-flat'],'proved','Density and the filtered tuple category give the unique colimit extension on the support.'),
 'B-03932':(['thm:component158-flat','prop:subset158-topos'],'proved','The component extension is left exact; the separately scoped selected-component topos construction has the stated limit comparison.'),
 'B-03933':(['thm:component158-transfer'],'proved','Both triple-category projections are checked and the transfer extends to all presheaves at the explicit homotopy scope.'),
 'B-03934':(['ce:component158-terminal'],'false as stated, with counterexample and corrected statement','The lemma was explicitly questioned by the source. Ordered injections give one component at cardinality one and three at cardinality two; finite component values and all connected-presheaf contractions do not imply terminality.'),
 'B-03935':(['ce:component158-terminal'],'false as stated, with counterexample and corrected statement','The same noncofiltered example refutes the conditional finite-power and local-cofilteredness consequences of the questioned lemma.'),
 'B-03936':(['prop:subset158-representables','ce:subset158-image','cor:subset158-subterminal'],'proved','The source already abandons full faithfulness. The precise full/faithful criterion and actual-arrow limit calculation replace that abandoned assertion.'),
 'B-03937':(['thm:subset158-fibre-limits','ce:subset158-fibre-limits'],'false as stated, with counterexample and corrected statement','Reindexing must preserve the specified limits. The five-object and empty-shape controls refute omission; the full-powerset application retains the required property.'),
 'B-03952':(['prop:finite158-rational'],'false as stated, with counterexample and corrected statement','The retained rational all-act weakening fails for the group of order two. The stronger simply-connected criterion remains the existing weak-terminal filtered theorem.'),
 'B-03953':(['lem:finite158-core','prop:finite158-zero'],'proved','The finite least right ideal is a permutation set; the trivial universal group makes every member a right zero.'),
 'B-03954':(['prop:finite158-zero'],'proved','The three-element right-zero example establishes nonuniqueness already acknowledged by the author; uniqueness is equivalent to a two-sided zero.'),
 'B-03955':(['par:finite158-equivalence'],'proved','The full pointed-set category of cardinalities one and two has two nonisomorphic weak initial objects, so the one-object inclusion is not an equivalence; the source itself rejects the step.'),
 'B-03956':(['prop:finite158-endomorphism','prop:finite158-category'],'proved','The retained finite-End formulation uses simple connectivity of the full weak-initial subcategory. Simple connectivity of the whole category alone is explicitly insufficient.'),
 'B-04216':(['prop:finite158-rational'],'false as stated, with counterexample and corrected statement','Every transitive act of the group of order two has stabilizer either trivial or of order two and hence zero rational first cohomology; distinct group arrows still cannot be right-equalized.'),
 'B-04217':(['par:finite158-equivalence'],'proved','The five-arrow pointed-set control verifies the source-acknowledged failure of essential surjectivity.'),
 'B-04218':(['prop:finite158-endomorphism','prop:finite158-category'],'proved','The finite-End weakening is proved with the surrounding pseudo-cofilteredness and simple connectivity of the weak-initial open retained.'),
 'B-04220':(['lem:finite158-core','prop:finite158-zero'],'proved','The actual finite right-Ore theorem gives a right zero; the intermediate terminology slip does not invalidate the final theorem.')}
fields,inventory=read(B/'INVENTORY.tsv');oldbyid={r['row_id']:r for r in inventory};diff=[]
paragraph=chapter.split('\\label{par:finite158-equivalence}',1)[1].split('\\begin{',1)[0].strip()
def body(label):return paragraph if label=='par:finite158-equivalence' else bylabel[label]['body']
for ident,(labels,status,reason) in mapping.items():
    old=oldbyid[ident];assert old['source']=='index' and not old['status'],ident
    new=old.copy();new.update(statement=cell('\n\n'.join(body(x) for x in labels)),place='Chapter 49; '+', '.join(labels),printed_label=labels[0],status=status,checks='Separate statement-only first derivations, subsequent source comparisons and root full-proof checks are recorded in C3_158_COMPONENT_COORD/FINAL_REVIEW.json and CHECK_EVENTS.tsv. The unnumbered pointed-set and all-act rational controls have their separate source-exposed scope.',credited_to='Human source and exact inputs in the chapter and PROVENANCE.tsv. Inherited component and subset calculations: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B. Current reconstruction and checks: '+ATTR+'.',reason=reason,processing_state='Admitted at the exact printed scope; no human expert review recorded.',printed_components='; '.join(labels))
    inventory[inventory.index(old)]=new;diff.append(dict(old=old,new=new))
for p in printed:
    ident='B-PRINTED-C3-COMP-'+p['number'].split('.')[1].zfill(2);assert ident not in oldbyid
    row={k:'' for k in fields};row.update(row_id=ident,source='printed statement',source_id=p['label'],kind=p['kind'],statement=cell(p['body']),place='Chapter 49, '+p['number'],printed_label=p['label'],status='proved',checks='The separate first derivation and full exposed comparison are identified in CHECK_EVENTS.tsv and C3_158_COMPONENT_COORD/FINAL_REVIEW.json.',credited_to='Human inputs at precise printed loci; current reconstruction and checks by '+ATTR+'. Inherited calculations are separately recorded in PROVENANCE.tsv.',reason=decisions[p['label']][1],processing_state='Mathematical scope admitted; fresh matching production required.',source_title=p['title'],printed_components=p['label']);inventory.append(row)

sf,findings=read(B/'SOURCE_FINDINGS.tsv');nf,newfindings=read(S/'SOURCE_FINDINGS.tsv')
assert sf==nf and len(newfindings)==8
assert not ({r['finding_id'] for r in findings}&{r['finding_id'] for r in newfindings})
appendix=(S/'SOURCE_FINDINGS_APPENDIX.tex').read_text()
for row in newfindings:
    for k,v in row.items():assert '\\SourceFindingField{'+k+'}{'+v+'}' in appendix,(row['finding_id'],k)
    ident=row['finding_id'];appendix=appendix.replace('\\subsection*{'+ident+'}','\\subsection*{'+ident+'}\\label{'+ident+'}')
appendix=appendix.replace('\\section{','\\section*{')
ef,events=read(B/'CHECK_EVENTS.tsv')
_,sourceevents=read(S/'REVIEW_CHECK_EVENTS.tsv')
for e in sourceevents:
    events.append(dict(statement_id=e['event_id'],date=e['recorded_utc'],who=e['attribution']+'; source_findings',type='targeted proof check',outcome=e['scope'],original_statement_id=''))
familydata={
 'component':('net_second_statement_check','2026-12-12T08:09:50.405854+00:00','records/C3_158_COMPONENT_INDEPENDENT/FIRST.md','records/C3_158_COMPONENT_INDEPENDENT/POSTSEAL_COMPARISON.md'),
 'subset':('intersection_independent','2026-12-12T08:12:02.180621+00:00','records/C3_158_SUBSET_INDEPENDENT/FIRST_DERIVATION.tex','records/C3_158_SUBSET_INDEPENDENT/COMPARATIVE_VERDICT.md'),
 'finite':('finite_witness_check','2026-12-12T07:52:09.571009+00:00','records/C3_158_FINITE_ORDER_INDEPENDENT/FIRST.tex','records/C3_158_COMPONENT_COORD/FINITE_INTEGRATION_REVIEW.json')}
def family(label):return 'component' if 'component158' in label else 'subset' if 'subset158' in label else 'finite'
for p in printed:
    worker,at,first,comparison=familydata[family(p['label'])]
    scopes='The initial finite rational calculation is in the first proof; the stronger all-connected-act comparison was checked only after source exposure.' if p['label']=='prop:finite158-rational' else 'The prescribed already-proved ordered-action theorem is an input, not a new independent derivation.' if p['label']=='ce:component158-terminal' else 'Exact scope and prior exposure are disclosed in the packet.'
    events.append(dict(statement_id=p['label'],date=at,who=ATTR+'; '+worker,type='independent reproof',outcome='Immutable statement-only first derivation: '+first+'. '+scopes,original_statement_id=''))
    events.append(dict(statement_id=p['label'],date=NOW,who=ATTR+'; root',type='targeted proof check',outcome='Full first derivation read and compared with the complete integrated proof; '+comparison+'. '+decisions[p['label']][1]+' '+scopes,original_statement_id=''))
for ident in ('B-03955','B-04217'):
    events.append(dict(statement_id='par:finite158-equivalence',date=NOW,who=ATTR+'; root',type='targeted proof check',outcome='The full pointed-set category has 1+1+1+2=5 arrows, maps in both directions, a zero object, and two distinct isomorphism classes. Source-exposed direct check of the author-acknowledged invalid equivalence; no independent first-proof claim.',original_statement_id=ident))

pf,provenance=read(B/'PROVENANCE.tsv');tf,tiers=read(B/'SOURCE_TIERS.tsv');mf,methods=read(B/'METHOD_CREDITS.tsv')
def human(label):
    if label=='thm:component158-flat':return ('Alexandre Grothendieck; Jean-Louis Verdier; Saunders Mac Lane; Ieke Moerdijk','Montpellier cote 158; SGA 4, Exposé I; Sheaves in Geometry and Logic','Cote 158 scans 7--10; SGA 4 I, Propositions 3.4, 5.1 and 5.4 and Theorem 8.3.3; Mac Lane--Moerdijk VII.6, Definition 2 and Theorem 3, pp. 386--390.','Density and the flat-functor criterion are human results; the particular tuple-index proof and exact all-limit boundary are proved here.')
    if label=='thm:component158-transfer':return ('Alexandre Grothendieck; Daniel Quillen','Montpellier cote 158; Higher algebraic K-theory I','Cote 158 scan 10; Quillen Section 1, Theorem A and its dual, p. 93.','The source proposes transfer. The explicit two projections and their comma retractions supply the required complete proof using Quillen.')
    if label=='ce:component158-terminal':return ('Alexandre Grothendieck; John Isbell; Barry Mitchell','Montpellier cote 158; Exact colimits, I; Exact colimits and fixed points','Cote 158 scan 11; Isbell 1974 pp. 633--636; Isbell--Mitchell 1976 Theorem 3.1 pp. 294--295 and Proposition 3.3 p. 295.','The ordered-injection exact-colimit example is credited to Isbell and Mitchell. The stronger all-action contraction is an existing theorem of this tome; the weak-order component count and explicit retraction are the present construction.')
    if label in ('thm:subset158-fibre-limits','ce:subset158-fibre-limits'):return ('Alexandre Grothendieck; Jean Bénabou; Thomas Streicher','Montpellier cote 158; Fibered Categories à la Jean Bénabou','Cote 158 scans 15--16; Streicher April 1999--April 2022, Section 8, Theorems 8.3 and 8.5, pp. 32--34.','The finite-limit fibration criterion is Bénabou theory recorded by Streicher. The fixed-shape proof and explicit finite failures identify the exact repair needed here.')
    if label=='prop:subset158-topos':return ('Alexandre Grothendieck; Jean Bénabou; Thomas Streicher','Montpellier cote 158; Fibered Categories à la Jean Bénabou','Cote 158 scan 2; Streicher Section 18.6, Theorem 18.7 and the following component-family interpretation, pp. 95--96.','The connected-component family decomposition is classical. Its selected-summand limit comparison is proved at the actual locally connected topos scope.')
    if 'subset158' in label:return ('Alexandre Grothendieck','Montpellier cote 158, working manuscript','Scans 3--5 and 12--16; full faithfulness is explicitly withdrawn on scan 13.','The ordered-subset construction and its revised questions are the source contribution. The explicit universal properties, full-faithfulness boundary and finite counterexamples distinguish the revised questions from abandoned claims.')
    return ('Alexandre Grothendieck; Jens Hemelaer; Morgan Rogers; Mojtaba Sedaghatjoo; Ahmad Khaksari','Montpellier cote 158; Monoid Properties as Invariants of Toposes of Monoid Actions; Monoids over which products of indecomposable acts are indecomposable','Cote 158 scans 40, 45--50; Hemelaer--Rogers Definitions 2.20, 2.31 and 2.48, Lemma 2.56 and Theorems 2.49 and 2.57; Sedaghatjoo--Khaksari Corollary 3.8, Theorem 3.9 p. 235 and Example 3.11 p. 236.','The finite minimal-image permutation proof is already in the manuscript. The cited monoid-action results give the checked modern boundary; the current proof clarifies the right-zero convention and repairs the invalid one-object equivalence.')
for p in printed:
    label=p['label'];names,sources,locators,scope=human(label);worker=familydata[family(label)][0]
    statement=p['kind'].capitalize()+' '+p['number']+' ('+p['title']+') ['+label+']'
    provenance.append(dict(statement=statement,role='uses',names=names,sources=sources,locators=locators,new_and_whose=scope,read='Full used primary passages and applicability checks recorded in C3_158_COMPONENT_COORD/LITERATURE_READ.md, C3_158_COMPONENT_INDEPENDENT/SOURCE_LITERATURE_CHECKS.md, C3_158_SUBSET_INDEPENDENT/COMPARATIVE_VERDICT.md, C3_158_FINITE_ORDER_INDEPENDENT/LITERATURE_SEARCH.md and C3_158_TAIL_SOURCE/MACLANE_MOERDIJK_CREDIT.md as applicable.',checked_by=ATTR+'; root and '+worker+' at their recorded scopes; source reading by source_findings',checked_at=NOW))
    provenance.append(dict(statement=statement,role='new',names='',sources='',locators='',new_and_whose=decisions[label][1]+' Inherited component/subset candidates: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B. Current authored derivation, reconstruction and comparison: '+ATTR+'; '+worker+' and root, with source checks by source_findings. This records authorship and checking, not priority.',read='Separate immutable first derivation and subsequent exposure record in '+familydata[family(label)][2]+'.',checked_by=ATTR+'; root',checked_at=NOW))
    tiers.append(dict(printed_label=label,tier='a' if decisions[label][0]=='k' else 'd',scope=p['title'],human_inputs_access='a. '+names+'; '+locators,basis=decisions[label][1],search_record='Bounded primary-source comparison in the family packet and C3_158_COMPONENT_COORD/LITERATURE_READ.md; no exhaustive novelty claim.'))
    methods.append(dict(label=label,precedent=names,locator=locators,method=scope,status='Exact scope checked; '+decisions[label][1]))
assert all(not re.search(r'GPT|OpenAI|ChatGPT|Claude',r['names']+' '+r['sources']+' '+r['locators']) for r in provenance[-32:])

bib=(B/'TOME_references.bib').read_text();extra=(R/'BIB_CANDIDATES.bib').read_text()+'\n'+(B/'records/C3_158_FINITE_ORDER_INDEPENDENT/BIB_CANDIDATES.bib').read_text()
keys=re.findall(r'@\w+\s*\{\s*([^,]+),',extra);assert len(keys)==len(set(keys))==4
assert all(not re.search(r'@\w+\s*\{\s*'+re.escape(k)+r'\s*,',bib) for k in keys)
allkeys=set(re.findall(r'@\w+\s*\{\s*([^,]+),',bib+extra));cited=set()
for z in re.finditer(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',chapter):cited.update(k.strip() for k in z[1].split(','))
assert cited<=allkeys,cited-allkeys
lf,literature=read(B/'LITERATURE.tsv')
litmeta={
 'MacLaneMoerdijk1992C3':('Saunders Mac Lane; Ieke Moerdijk','Sheaves in Geometry and Logic: A First Introduction to Topos Theory','1992','ISBN 0-387-97710-4','VII.6, Definition 2 and Theorem 3, pp. 386--390.','records/C3_158_COMPONENT_COORD/LITERATURE_READ.md; records/C3_158_TAIL_SOURCE/MACLANE_MOERDIJK_CREDIT.md','Classical flat-functor criterion; the precise finite-value result is proved separately.'),
 'Streicher2022C3':('Thomas Streicher','Fibered Categories à la Jean Bénabou','2022','https://www2.mathematik.tu-darmstadt.de/~streicher/FIBR/FiBo.pdf','Section 8 pp. 31--34, Theorems 8.3 and 8.5; Section 18.6 pp. 95--96, Theorem 18.7 and component-family interpretation.','records/C3_158_SUBSET_INDEPENDENT/COMPARATIVE_VERDICT.md; records/C3_158_COMPONENT_COORD/LITERATURE_READ.md','Bénabou fibration criterion and classical component decomposition; fixed-shape form proved in full.'),
 'HemelaerRogers2021':('Jens Hemelaer; Morgan Rogers','Monoid Properties as Invariants of Toposes of Monoid Actions','2021','doi:10.1007/s10485-020-09620-y','Definitions 2.20, 2.31 and 2.48; Lemma 2.56; Theorems 2.49 and 2.57.','records/C3_158_FINITE_ORDER_INDEPENDENT/LITERATURE_SEARCH.md','Modern right-zero and connected-act criteria compared with the source conventions.'),
 'SedaghatjooKhaksari2017':('Mojtaba Sedaghatjoo; Ahmad Khaksari','Monoids over which products of indecomposable acts are indecomposable','2017','doi:10.15672/HJMS.20164518617; arXiv:1607.00906v1','Corollary 3.8 and Theorem 3.9 p. 235; Example 3.11 p. 236.','records/C3_158_FINITE_ORDER_INDEPENDENT/LITERATURE_SEARCH.md','Exact modern limits on rational and Ore implications; no blanket priority claim.')}
for k in keys:
    a,t,d,i,s,r,h=litmeta[k];literature.append(dict(key=k,access_tier='a',source='TOME_references.bib',reading_record=r,scope=s,identifier=i,authors=a,title=t,date=d,used_in='chapters/49_components.tex',how_used=h))
statusp=B/'code/build_statement_status.py';status=statusp.read_text();assert status.count('\n"""\n\ndef read(path):')==1
status=status.replace('\n"""\n\ndef read(path):','\n'+'\n'.join(k+'|'+v[0]+'|'+v[1] for k,v in decisions.items())+'\n"""\n\ndef read(path):')
master=(B/'TOME.tex').read_text();assert master.count('\\input{chapters/48_monoids}')==1
master=master.replace('\\input{chapters/48_monoids}','\\input{chapters/48_monoids}\n\\input{chapters/49_components}')
intro=r'''
\noindent\textit{Grothendieck's component questions and finite categories.}
The component extension is always left exact on its support and preserves
all small limits precisely when the original presheaf is finite-valued
(\ref{thm:component158-flat}, p.~\pageref{thm:component158-flat}).
The explicit transfer of element-category homotopy and the ordered-injection
counterexample separate this exactness from the proposed terminality and
cofilteredness conclusions (\ref{thm:component158-transfer}--\ref{ce:component158-terminal},
pp.~\pageref{thm:component158-transfer}--\pageref{ce:component158-terminal}).
The subset construction has exact limit formulas; the generic fibration
lemma requires preservation by reindexing (\ref{thm:subset158-fibre-limits},
p.~\pageref{thm:subset158-fibre-limits}). The finite right-Ore argument yields
a right zero, while rational first cohomology cannot detect finite
stabilizers (\ref{prop:finite158-zero}--\ref{prop:finite158-rational},
pp.~\pageref{prop:finite158-zero}--\pageref{prop:finite158-rational}).

'''
master=master.replace('\\tableofcontents',intro+'\\tableofcontents')
final=dict(at_utc=NOW,ready=True,scope='First sixteen completed component, subset and finite-endomorphism statements. Minimal-orbit and further finite-category work remains separately pending.',attribution=ATTR,coordinator_exposure='Root previously read inherited C2 candidate proofs. The three fresh workers sealed statement-only derivations before reading current fragments; details and accepted inputs are disclosed in their packets.',checked_files={str((R/n).relative_to(B)):sha(R/n) for n in parts},first_and_comparison_seals=seals,source_scope='Eight field-identical findings retain the author-cancellation and qualified residual-wording boundaries. Scan 8 is a fixed-point equalizer and is not alleged to be a false exponential formula.',proof_check='Root read complete first derivations and all integrated proofs, not just worker summaries. Primary source and closest-literature checks have their separate receipts.',visual_scope='Two clean companions: 22 actual pages reviewed, final page and sheet pixels equal to the viewed originals; FINAL_REVIEW in WRAPPER_REPAIR_01.',human_review='none recorded')
receipt=dict(at_utc=NOW,attribution=ATTR,source_rows=list(mapping),source_decisions_added=len(mapping),printed_labels=[p['label'] for p in printed],numbered_results_added=len(printed),number_range='49.1--49.16',source_findings_added=[r['finding_id'] for r in newfindings],new_bibliography_keys=keys,pdf_state='Current accepted PDFs cover through Chapter 48; fresh matching production required.',scope=final['scope'])
for filename,fs,rows in [('INVENTORY.tsv',fields,inventory),('CHECK_EVENTS.tsv',ef,events),('PROVENANCE.tsv',pf,provenance),('SOURCE_FINDINGS.tsv',sf,findings+newfindings),('SOURCE_TIERS.tsv',tf,tiers),('METHOD_CREDITS.tsv',mf,methods),('LITERATURE.tsv',lf,literature)]:assert all(set(row)==set(fs) for row in rows),filename
if DRY:
    (R/'ADMISSION_PREFLIGHT.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2));sys.exit(0)
for filename,fs,rows in [('INVENTORY.tsv',fields,inventory),('CHECK_EVENTS.tsv',ef,events),('PROVENANCE.tsv',pf,provenance),('SOURCE_FINDINGS.tsv',sf,findings+newfindings),('SOURCE_TIERS.tsv',tf,tiers),('METHOD_CREDITS.tsv',mf,methods),('LITERATURE.tsv',lf,literature)]:write(B/filename,fs,rows)
textwrite(B/'SOURCE_FINDINGS_APPENDIX.tex',(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n'+appendix)
textwrite(B/'chapters/49_components.tex',chapter);textwrite(B/'TOME.tex',master)
textwrite(B/'TOME_references.bib',bib+'\n'+extra);textwrite(statusp,status)
(R/'INVENTORY_ADMISSION_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
(R/'PRINTED_STATEMENTS.json').write_text(json.dumps(printed,indent=2)+'\n')
(R/'FINAL_REVIEW.json').write_text(json.dumps(final,indent=2)+'\n')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
