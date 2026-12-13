#!/usr/bin/env python3
"""Guarded mathematical admission of the checked cote 158 chapter.

No build, completion claim, or change of the original completion checker.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil, sys

B=Path(__file__).resolve().parents[1]
R=B/'records/C3_158_COORD'
S=B/'records/C3_158_SOURCE_REVIEW/source_worker'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
NOW=datetime.now(timezone.utc).isoformat()
DRY='--prepare' in sys.argv

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f,delimiter='\t'); rows=list(z)
        assert all(None not in row and None not in row.values() for row in rows),p
        return z.fieldnames,rows
def backup(p):
    q=R/'before_admission'/p.relative_to(B)
    q.parent.mkdir(parents=True,exist_ok=True)
    assert not q.exists(),q
    if p.exists():shutil.copy2(p,q)
def write(p,fields,rows):
    backup(p)
    with p.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
        z.writeheader();z.writerows(rows)
def textwrite(p,t):backup(p);p.write_text(t)
def cell(t):return t.strip().replace('\n',r'\n')

assert not (R/'ADMISSION.json').exists()
assert not (B/'chapters/48_monoids.tex').exists()
assert sha(B/'records/C3_158_ORBIT_INDEPENDENT/independent_derivation_v1.md')=='75079d983c4e00ac85705acfca53f7cdcd6221ed0aad52563a9a54cf68fe839e'
assert sha(B/'records/C3_158_KERNEL_INDEPENDENT/FIRST_DERIVATION.tex')=='9603e4323ef0bc947727b2daa4194aaec0ab70576fec522fe6612f1580a651c7'
assert sha(B/'records/C3_158_EP_INDEPENDENT/FIRST.tex')=='aa2d3b7e06db9c7db0246d3d4751ce5b6da40d73f9e674e761f993fd0685ad52'
assert (R/'FINAL_REVIEW.json').exists(),'Separate final coordinator and bracket/source checks required'
final=json.loads((R/'FINAL_REVIEW.json').read_text())
assert final['ready'] is True
for rel,digest in final['checked_files'].items():assert sha(B/rel)==digest,rel

parts=['HEAD.tex','BRACKETS_SECTION.tex','ORBIT_SECTION.tex','PL_SECTION.tex','EP_SECTION.tex']
chapter='\n\n'.join((R/n).read_text().strip() for n in parts)+'\n'
anchor=r'\begin{lemma}[Explicit contractions]'
source59=r'''On the cancelled sheet~59, Grothendieck asks about left cancellation
and explicitly answers it negatively; he also observes the obstruction
to cofilteredness from right cancellation
\cite[scan~59, archive footer~58]{Montpellier158Working}.
The displayed infinite floor-map witness comes from the earlier project
calculation. It realizes the distinction inside one endomorphism monoid,
with the same domain and codomain throughout.

'''
assert chapter.count(anchor)==1
chapter=chapter.replace(anchor,source59+anchor)
anchor=r'\section{A stabilizer kernel detected by two exterior slopes}'
endpointcompletion=r'''The return case also recovers the source's stabilizer-group assertion.
Indeed, a minimal element gives the right Ore squares of
Proposition~\ref{prop:orbit158-ore}; the return makes its orbit both
weakly initial and weakly terminal. Theorem~\ref{thm:bracket158-kernel}
and Proposition~\ref{prop:orbit158-minimality} therefore give
\[
 U(M_0)\cong\pi_1(BX,[\psi])\cong\mathbb Z/D_\psi.
\]
Under aperiodicity this is \(\mathbb Z\), as asserted at the later
scope of the manuscript's Proposition~3. The next example explains
why the same stabilizer identification cannot follow from minimality
alone.

'''
assert chapter.count(anchor)==1
chapter=chapter.replace(anchor,endpointcompletion+anchor)
chapter=re.sub(r'\n{4,}','\n\n\n',chapter)
envs=r'theorem|proposition|lemma|corollary|counterexample|remark'
pat=re.compile(r'\\begin\{('+envs+r')\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}',re.S)
printed=[]
for n,m in enumerate(pat.finditer(chapter),1):
    lab=re.search(r'\\label\{([^}]+)\}',m[3]); assert lab,m[0][:200]
    printed.append(dict(label=lab[1],kind=m[1],title=m[2] or '',number=f'48.{n}',
                        body=re.sub(r'\\label\{[^}]+\}','',m[3]).strip()))
bylabel={p['label']:p for p in printed}
assert len(printed)==len(bylabel)==26,len(printed)

# Each origin and reason is a deliberate statement-level decision.
decisions={
'prop:bracket158-free':('k','The pair group','Grothendieck gives the pair presentation. A basis and splitting prove the finite, infinite and empty cases.'),
'thm:bracket158-endpoints':('k','Two weak endpoints','Grothendieck proposes the exact square presentation; the two explicitly inverse maps prove it using Quillen groupoid completion.'),
'thm:bracket158-kernel':('k','The bracket kernel','The source triangle presentation is proved with arbitrary chosen common multiples, and the return condition kills its entire normal kernel.'),
'prop:orbit158-ore':('k','Orbit endpoints and common right multiples','The source right-act conventions, endpoint condition and local common-source property are proved in their actual arrow directions.'),
'thm:orbit158-pi1':('r','The cyclic fundamental group','The exact period quotient works for every monoid; cancellation and an Ore hypothesis are not used in the groupoid calculation.'),
'lem:orbit158-filtered':('o','Filteredness of the telescope','The direct stage calculation proves filteredness of this particular telescope category before any periodicity assumption.'),
'lem:orbit158-free-bar':('k','The free-action comparison','The degreewise action-groupoid argument is the standard homotopy-quotient comparison, with the exact Dugger criteria cited.'),
'thm:orbit158-circle':('r','The orbit circle','The source integer-quotient construction is strengthened to the full circle homotopy type under global or weakly initial aperiodicity.'),
'prop:orbit158-uniform':('r','Uniform eventual stabilizers','The inherited period extension is proved with actual eventual stabilizers and separately checked after the first orbit seal.'),
'cor:orbit158-endpoints':('r','Two endpoint conditions','A return to the weakly initial orbit makes every pair mutually reachable and gives the full cyclic classifying-space type.'),
'prop:orbit158-degree':('r','The integer degree','The degree and nonzero group quotient are valid; the stronger cyclic universal-group identification separates monoid image from group image.'),
'prop:orbit158-counterexample':('r','Failure of monoid surjectivity','The free cyclic monoid refutes only the retained preliminary inference from degree one to monoid surjectivity.'),
'prop:orbit158-minimality':('r','Minimal elements and the return arrow','Minimality supplies both signs, while a return exists exactly when some power is minimal; its label may itself be chosen minimal.'),
'thm:pl158-kernel':('o','The rational PL example','The inherited rational embedding construction is fully reconstructed and its incoming comma computes the entire two-slope kernel.'),
'prop:ep158-minimal':('k','Minimal right ideals','The classical Baer--Levi and dual descriptions are proved with the required opposite composition and arbitrary infinite cardinality.'),
'prop:ep158-auxiliary':('k','Minimal auxiliary factors','The source auxiliary-factor assertion follows from full-sized fibre partitions and a reserved full-sized image complement.'),
'rem:ep158-baerlevi':('k','Classical algebraic identifications','The checked human minimal-ideal classifications are identified with their original multiplication conventions.'),
'cor:ep158-nonleft':('r','Cancellation and cofilteredness','The source non-left-cancellation example extends to both preferred variances, and right cancellation excludes cofilteredness.'),
'lem:ep158-contraction':('r','Explicit contractions','Strickland natural-transformation contraction is written in an abstract form that also contracts every ideal containing the designated map.'),
'thm:ep158-contractible':('r','Contractibility in the preferred variances','The countable contraction recorded by Schwede extends to arbitrary infinite cardinality and all nonempty right ideals in the specified variances.'),
'rem:ep158-strickland':('k','The countable contraction','Schwede Lemma 5.2 explicitly credits the countable injection-monoid proof to Neil Strickland.'),
'prop:ep158-permutations':('k','Permutation generation and universal groups','The source permutation argument is completed with two absorbed factors for surjections and at most four for opposite injections.'),
'lem:ep158-cover':('k','Covers by order ideals','The standard nerve-cover comparison is proved directly by Quillen commas without a finite-cover restriction.'),
'thm:ep158-realization':('o','Realization by right ideals','The inherited universal-realization result receives a simpler direct kernel-poset proof using a common point in the collapsed complements.'),
'rem:ep158-realization-scope':('r','Realization scope and poset comparison','The empty-realization boundary is explicit and the exact right PP comparison of Margolis, Saliola and Steinberg is distinguished from the construction.'),
'cor:ep158-circle':('r','The transformation orbit circle','Minimal noninvertible maps have aperiodic powers by right cancellation, so the separate orbit theorem gives the full circle type.')}
assert set(decisions)==set(bylabel),(set(decisions)-set(bylabel),set(bylabel)-set(decisions))
for p in printed:
    if not p['title']:p['title']=decisions[p['label']][1]

mapping={
'B-03938':(['prop:bracket158-free'],'proved','The pair presentation has the displayed free basis and split injection, including the empty-set case.'),
'B-03939':(['thm:bracket158-endpoints'],'proved','The square relations give mutually inverse maps between the proposed group and the based fundamental group.'),
'B-03941':(['thm:bracket158-kernel'],'proved','Common-source squares and weak initiality supply the bracket factors; return maps annihilate precisely the displayed kernel generators.'),
'B-03942':(['prop:orbit158-ore','prop:orbit158-minimality'],'proved','The right congruence and endpoint criterion are computed directly; a minimal element supplies the required weakly initial class.'),
'B-03943':(['prop:orbit158-ore'],'proved','Common right multiples refine each action-category cospan, and a finite connected zigzag gives a common ancestor.'),
'B-03944':(['prop:orbit158-degree','prop:orbit158-counterexample'],'proved degree; refuted preliminary monoid-surjectivity inference','The nonzero quotient concerns the universal group. The preliminary monoid claim fails on the free cyclic monoid; the source later adds minimality.'),
'B-03945':(['par:bracket158-source'],'corrected literal formula; degree conclusion retained','The three stabilizer-product brackets give the corrected conjugate relator; the inverse, multiplier names and selector are checked separately.'),
'B-03946':(['prop:ep158-minimal','prop:ep158-auxiliary'],'proved','Fibre cardinalities and image complements characterize minimality and permit minimal factors in the stated variances.'),
'B-03947':(['prop:ep158-permutations','thm:ep158-contractible'],'proved','The absorbed permutations give the source universal-group proof, while the independent contractions establish the stronger homotopy assertion.'),
'B-03948':(['prop:ep158-permutations'],'proved','Every permutation is a product of two involutions absorbed by minimal surjections; the explicit proof supplies the generation step.'),
'B-03949':(['cor:ep158-circle'],'proved, with full homotopy type','Right cancellation and noninvertibility make the minimal powers aperiodic; the orbit is a circle, strengthening the integer-quotient assertion.'),
'B-03950':(['thm:ep158-contractible'],'proved in the source variances','Every nonempty right ideal of the surjections or opposite injections is contractible, so in particular it is simply connected.'),
'B-03967':(['cor:ep158-nonleft'],'proved','The floor map and a transposition exhibit failure of left cancellation while surjectivity proves right cancellation.'),
'B-04211':(['prop:orbit158-ore','prop:orbit158-minimality'],'proved; minimal-label question answered','The source endpoint and Ore assertions hold, and a return exists exactly when a power is minimal; a minimal return label can be chosen.'),
'B-04212':(['prop:orbit158-degree','prop:orbit158-counterexample','par:bracket158-source'],'qualified degree theorem and corrected relator','The source nonzero-image quotient refers to the group extension, not a subgroup property of a monoid image. The corrected relator still has degree zero.'),
'B-04213':(['prop:ep158-minimal','prop:ep158-auxiliary','prop:ep158-permutations','cor:ep158-circle'],'proved','The combined source assertion is covered by the minimal-factor and absorbed-permutation proofs together with the separate orbit-circle theorem.'),
'B-04214':(['thm:ep158-contractible'],'proved with the nonempty condition','The original two preferred variances and infinite-cardinal hypothesis are retained; the empty ideal is explicitly outside simple connectivity.'),
'B-04215':(['par:bracket158-source'],'corrected literal formula; no false degree conclusion alleged','The exact source substitutions fix the two multipliers and the final selector; distinct noncommutative words are not identified by their equal degrees.'),
'B-04226':(['cor:ep158-nonleft'],'proved','The explicit natural-number surjection and swap of its first fibre give the source counterexample to left cancellation.')}
fields,inventory=read(B/'INVENTORY.tsv');oldbyid={r['row_id']:r for r in inventory}
diff=[]
paragraph=(R/'BRACKETS_SECTION.tex').read_text().split('\\label{par:bracket158-source}',1)[1].strip()
def body(label):return paragraph if label=='par:bracket158-source' else bylabel[label]['body']
for ident,(labels,status,reason) in mapping.items():
    old=oldbyid[ident];assert old['source']=='index' and not old['status'],ident
    new=old.copy();new.update(statement=cell('\n\n'.join(body(x) for x in labels)),
        place='Chapter 48; '+', '.join(labels),printed_label=labels[0],status=status,
        checks='Exact source and proof scope: '+', '.join(labels)+'. Coordinator comparison in records/C3_158_COORD; independent bracket, orbit, rational PL and transformation-monoid packets retain their distinct first-seal and exposure records. Exact events in CHECK_EVENTS.tsv.',
        credited_to='Alexandre Grothendieck, Montpellier cote 158, exact scans in the chapter; Daniel Quillen and the other human inputs at their cited loci. Inherited project calculations by GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B. Current reconstruction and checks by '+ATTR+'.',
        reason=reason,processing_state='Admitted at the exact printed scope; no human expert review recorded.',
        printed_components='; '.join(labels))
    inventory[inventory.index(old)]=new;diff.append(dict(old=old,new=new))
for p in printed:
    ident='B-PRINTED-C3-158-'+p['number'].split('.')[1].zfill(2)
    assert ident not in oldbyid
    row={k:'' for k in fields}
    row.update(row_id=ident,source='printed statement',source_id=p['label'],kind=p['kind'],
        statement=cell(p['body']),place='Chapter 48, '+p['number'],printed_label=p['label'],status='proved',
        checks='The complete proof and the statement-specific comparison are in records/C3_158_COORD. CHECK_EVENTS.tsv identifies the applicable independent first derivation, post-seal addition, primary-source check and exposed integration check.',
        credited_to='Human inputs at exact loci in the chapter and PROVENANCE.tsv. Inherited C2 calculations are separately credited. Current authored contribution: '+ATTR+'.',
        reason=decisions[p['label']][2],processing_state='Mathematical scope admitted; fresh matching production required.',
        source_title=p['title'],printed_components=p['label'])
    inventory.append(row)

sf,findings=read(B/'SOURCE_FINDINGS.tsv');nf,newfindings=read(S/'SOURCE_FINDINGS.tsv')
assert sf==nf and len(newfindings)==6
assert not ({r['finding_id'] for r in findings}&{r['finding_id'] for r in newfindings})
appendix=(S/'SOURCE_FINDINGS_APPENDIX.tex').read_text()
for row in newfindings:
    for k,v in row.items():assert '\\SourceFindingField{'+k+'}{'+v+'}' in appendix,(row['finding_id'],k)
    ident=row['finding_id'];appendix=appendix.replace('\\subsection*{'+ident+'}','\\subsection*{'+ident+'}\\label{'+ident+'}')
appendix=appendix.replace('\\section{','\\section*{')

ef,events=read(B/'CHECK_EVENTS.tsv')
_,sourceevents=read(S/'CHECK_EVENTS_candidate.tsv')
for x in sourceevents:
    x=x.copy();x['type']='targeted proof check';events.append(x)
_,reviewevents=read(S/'REVIEW_CHECK_EVENTS.tsv')
for x in reviewevents:
    events.append(dict(statement_id=x['event_id'],date=x['recorded_utc'],who=x['attribution']+'; source_findings',type='targeted proof check',outcome=x['scope'],original_statement_id=x['event_id']))
for p in printed:
    events.append(dict(statement_id=p['label'],date=NOW,who=ATTR+'; coordinator',type='targeted proof check',
        outcome=decisions[p['label']][2]+' Full exposed comparison in records/C3_158_COORD/COORDINATOR_REVIEW.md; distinct independent and post-seal checks are preserved in FINAL_REVIEW.json. No human expert review.',original_statement_id=p['label']))
for ev in final['check_events']:
    assert set(ev)==set(ef);events.append(ev)

pf,provenance=read(B/'PROVENANCE.tsv')
assert pf==['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at']
human={
'bracket':('Daniel Quillen; Alexandre Grothendieck','Higher algebraic K-theory I; Montpellier cote 158 working manuscript','Quillen Section 1, Proposition 1, p. 90; cote 158 scans 18, 20--21.',
            'The human source gives the brackets and proposed presentations; the explicit inverse-functor proofs complete their verification.'),
'orbit':('Daniel Quillen; Daniel Dugger; Alexandre Grothendieck','Higher algebraic K-theory I; A primer on homotopy colimits; Montpellier cote 158 working manuscript','Quillen Section 1, Proposition 1 p. 90, Proposition 3 Corollary 2 p. 93; Dugger Theorem 3.5 p. 10, Proposition 4.7 p. 17, Proposition 22.9 pp. 105--106; cote 158 scans 22--38.',
          'The groupoid, filtering and action-bar comparisons are the human inputs. The general cyclic normal form, full telescope homotopy calculation and exact degree scope are the authored reconstruction.'),
'pl':('Daniel Quillen; Robert Bieri; Ralph Strebel; Matthew G. Brin; Craig C. Squier','Higher algebraic K-theory I; On Groups of PL-homeomorphisms of the Real Line; Groups of piecewise linear homeomorphisms of the real line','Quillen Section 1, Proposition 2 p. 92 and Theorem A with its dual p. 93; Bieri--Strebel Section 3.2 pp. 15--16, Corollaries A5.3 and A5.5 pp. 22--23; Brin--Squier p. 493 following (2.14).',
       'The human group results identify endpoint characters. The explicit proper-embedding equalizer and comma proof are additionally required for the monoid homotopy equivalence.'),
'ep':('Alexandre Grothendieck; Daniel Quillen; Neil Strickland; Stefan Schwede; Janusz Konieczny; James East; Victoria Gould; Craig Miller; Thomas Quinn-Gregson; Nik Ruskuc; Stuart Margolis; Franco Saliola; Benjamin Steinberg','Montpellier cote 158; Higher algebraic K-theory I; On the homotopy groups of symmetric spectra; Centralizers in the semigroup of injective transformations on an infinite set; On the diameter of semigroups of transformations and partitions; Combinatorial topology and the global dimension of algebras arising in combinatorics','Cote 158 scans 33--34, 59; Quillen Proposition 2 p. 92 and Theorem A p. 93; Schwede Lemma 5.2 pp. 1339--1340 explicitly credits Strickland; Konieczny Proposition 2.2, Theorem 2.3 and Remark 2.4 pp. 307--308; East et al. pp. 8--9 of 34; Margolis--Saliola--Steinberg Theorem 6.15 and Corollary 6.18 pp. 3073--3074.',
       'The classical ideals, countable contraction and poset comparison are credited at their checked scopes. The arbitrary-cardinal ideal contraction and explicit realization in the two opposite variances are proved here.')}
def human_for(label,family):
    if label in ('prop:ep158-minimal','rem:ep158-baerlevi'):
        return ('Alexandre Grothendieck; Janusz Konieczny; James East; Victoria Gould; Craig Miller; Thomas Quinn-Gregson; Nik Ruskuc',
        'Montpellier cote 158; Centralizers in the semigroup of injective transformations on an infinite set; On the diameter of semigroups of transformations and partitions',
        'Cote 158 scan 33; Konieczny Proposition 2.2, Theorem 2.3 and Remark 2.4 pp. 307--308; East et al. pp. 8--9 of 34.',
        'The minimal-ideal classifications are human results. The direct cardinal proofs explicitly convert the composition convention.')
    if label in ('prop:ep158-auxiliary','prop:ep158-permutations','cor:ep158-nonleft','cor:ep158-circle'):
        return ('Alexandre Grothendieck','Montpellier cote 158, working manuscript','Scans 33--34 for minimal maps and the group argument; scan 59 for the cancelled cancellation question, answered negatively by the author. The specific infinite floor-map witness is inherited AI work, not attributed to the manuscript.',
        'The source transformation-monoid assertion is completed by the explicit proof. The circle assertion additionally uses the separately proved general orbit theorem, whose human inputs and AI assembly are recorded at that label.')
    if label in ('lem:ep158-contraction','thm:ep158-contractible','rem:ep158-strickland'):
        return ('Neil Strickland; Stefan Schwede; Daniel Quillen; Alexandre Grothendieck','On the homotopy groups of symmetric spectra; Higher algebraic K-theory I; Montpellier cote 158',
        'Schwede Lemma 5.2 pp. 1339--1340, explicitly credited to Strickland; Quillen Section 1 Proposition 2 p. 92; cote 158 scans 33--34.',
        'The countable injection contraction is Strickland\'s proof recorded by Schwede. Its arbitrary-cardinal and ideal forms use the displayed natural transformations; Quillen supplies their classifying-space homotopies.')
    if label=='lem:ep158-cover':
        return ('Daniel Quillen','Higher algebraic K-theory I','Section 1, Theorem A and its dual, p. 93.',
        'The two explicit comma comparisons prove the usual nerve-cover statement, including infinite covers.')
    if label in ('thm:ep158-realization','rem:ep158-realization-scope'):
        return ('Daniel Quillen; Stuart Margolis; Franco Saliola; Benjamin Steinberg','Higher algebraic K-theory I; Combinatorial topology and the global dimension of algebras arising in combinatorics',
        'Quillen Section 1 Theorem A p. 93; Margolis--Saliola--Steinberg Theorem 6.15 and Corollary 6.18 pp. 3073--3074.',
        'The human action-category comparison covers the poset reduction. The explicit image and joined-kernel realization in these fixed monoids is the authored construction; the empty-realization boundary is explicit.')
    if label in ('prop:orbit158-degree','prop:orbit158-counterexample','prop:orbit158-minimality','prop:orbit158-ore'):
        return ('Alexandre Grothendieck','Montpellier cote 158, working manuscript','Scans 22--38; the three atomic degree findings have exact separate loci.',
        'The source question and formulas are the human contribution. The algebraic proof retains their exact scope, answers the minimal-label question and separates the corrected preliminary claim from the later valid minimality theorem.')
    if label=='lem:orbit158-filtered':
        return ('Daniel Quillen','Higher algebraic K-theory I','Section 1, Proposition 3, Corollary 2, p. 93.',
        'Quillen supplies contractibility of filtered categories. The explicit equalization of this telescope is the authored verification.')
    if label=='lem:orbit158-free-bar':
        return ('Daniel Dugger','A primer on homotopy colimits','Theorem 3.5 p. 10; Proposition 4.7 p. 17; Proposition 22.9 and proof pp. 105--106 of the inspected 109-page author PDF.',
        'These human homotopy-invariance and fibre-category results justify the two distinct bar comparisons. The free orbit fibre is checked directly.')
    return human[family]
for p in printed:
    label=p['label'];family='bracket' if 'bracket158' in label else 'orbit' if 'orbit158' in label else 'pl' if 'pl158' in label else 'ep'
    name=p['kind'].capitalize()+' '+p['number']+' ('+p['title']+') ['+label+']'
    names,sources,locators,new=human_for(label,family)
    provenance.append(dict(statement=name,role='uses',names=names,sources=sources,locators=locators,
        new_and_whose=new,read='Exact primary versions and full used arguments read in the applicable C3_158 independent/source-review packet; scope and receipts retained there.',checked_by=ATTR,checked_at=NOW))
    provenance.append(dict(statement=name,role='new',names='',sources='',locators='',
        new_and_whose=decisions[label][2]+' Inherited project arguments: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, blind37 and coordinator, with EP work separately recorded. Current authored reconstruction and checks: '+ATTR+'. The current uniform-period and auxiliary-factor additions retain their post-seal status. No priority claim.',
        read='records/C3_158_COORD/FINAL_REVIEW.json and the individually sealed proof packets.',checked_by=ATTR,checked_at=NOW))
provenance.append(dict(statement="Chapter 48: Grothendieck's monoid questions and Quillen's comparisons",role='completes',names='Alexandre Grothendieck',sources='Montpellier cote 158, unpublished working manuscript',locators='Scans 18, 20--38.',new_and_whose='The exact bracket and orbit questions are completed with their hypotheses retained; the rational PL kernel and stronger ideal homotopy assertions are separately attributed authored constructions, not human source theorems.',read='Primary 86-leaf PDF and supplied corrected French; receipts and six atomic source findings in C3_158_SOURCE_REVIEW.',checked_by=ATTR,checked_at=NOW))
assert all(not re.search(r'GPT|OpenAI|ChatGPT|Claude',r['names']+' '+r['sources']) for r in provenance[-53:])

for label,role,names,sources,locators,scope in [
    ('prop:bracket158-free','uses','Friedrich Wehrung','Gcd-monoids arising from homotopy groupoids','arXiv:1712.02787v2, Definition 6.1 and Propositions 6.2--6.3, p. 15.','The full-simplex specialization is the pair-group free-basis result; cited as the closest checked human formulation, alongside the manuscript.'),
    ('thm:bracket158-kernel','question','Stefan Witzel','Classifying spaces from Ore categories with Garside families','arXiv:1710.02992, Section 1.3, Theorem 1.6, pp. 4--5; Algebraic and Geometric Topology 19 (2019), 1477--1524.','The cancellative Ore theorem is a bounded scope comparison. Its hypotheses are stronger and it is not substituted for the proved noncancellative chosen-bracket kernel formula.')]:
    provenance.append(dict(statement=label,role=role,names=names,sources=sources,locators=locators,new_and_whose=scope,read='Primary passages read and compared in records/C3_158_BRACKETS_INDEPENDENT/LITERATURE_SEARCH.md.',checked_by=ATTR,checked_at=NOW))

tf,tiers=read(B/'SOURCE_TIERS.tsv')
mf,methods=read(B/'METHOD_CREDITS.tsv')
for p in printed:
    label=p['label'];family='bracket' if 'bracket158' in label else 'orbit' if 'orbit158' in label else 'pl' if 'pl158' in label else 'ep'
    names,sources,locators,new=human_for(label,family)
    tiers.append(dict(printed_label=label,tier='a' if decisions[label][0]=='k' else 'd',scope=p['title'],human_inputs_access='a. '+names+'; '+sources+'; '+locators,basis=decisions[label][2],search_record='Bounded nearest-source search and precise applicability comparison in the corresponding C3_158 record; see FINAL_REVIEW.json.'))
    methods.append(dict(label=label,precedent=names,locator=locators,method=new,status='Exact statement-level scope checked; '+decisions[label][2]))

bib=(B/'TOME_references.bib').read_text()
extra=(R/'EXTRA_PL.bib').read_text()+'\n'+(R/'EXTRA_EP.bib').read_text()+r'''
@misc{Montpellier158Working,
 author={Alexandre Grothendieck},
 title={Working manuscript, Montpellier cote 158},
 howpublished={Montpellier archive, 86-leaf primary PDF},
 note={Undated working pages; supplied scan numbers agree with PDF leaves, archive footers are one less; consulted 12 December 2026},
 url={https://grothendieck.umontpellier.fr/158.pdf}
}
'''
if (R/'EXTRA_ORBIT.bib').exists():extra+='\n'+(R/'EXTRA_ORBIT.bib').read_text()
extra+='\n'+(R/'EXTRA_BRACKETS.bib').read_text()
keys=re.findall(r'@\w+\s*\{\s*([^,]+),',extra)
assert len(keys)==len(set(keys)),keys
assert all(not re.search(r'@\w+\s*\{\s*'+re.escape(k)+r'\s*,',bib) for k in keys)
allkeys=set(re.findall(r'@\w+\s*\{\s*([^,]+),',bib+extra))
cited=set()
for z in re.finditer(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',chapter):cited.update(k.strip() for k in z[1].split(','))
assert cited<=allkeys,cited-allkeys
lf,literature=read(B/'LITERATURE.tsv')
for key in keys:
    meta=final['literature'][key]
    literature.append(dict(key=key,access_tier='a',source='TOME_references.bib',reading_record=meta['reading_record'],scope=meta['scope'],identifier=meta['identifier'],authors=meta['authors'],title=meta['title'],date=meta['date'],used_in='chapters/48_monoids.tex',how_used=meta['how_used']))

statusp=B/'code/build_statement_status.py';status=statusp.read_text()
assert all(('\n'+p['label']+'|') not in status for p in printed)
assert status.count('\n"""\n\ndef read(path):')==1
status=status.replace('\n"""\n\ndef read(path):','\n'+'\n'.join(k+'|'+v[0]+'|'+v[2] for k,v in decisions.items())+'\n"""\n\ndef read(path):')
master=(B/'TOME.tex').read_text()
assert master.count('\\input{chapters/47_groupoids}')==1
master=master.replace('\\input{chapters/47_groupoids}','\\input{chapters/47_groupoids}\n\\input{chapters/48_monoids}')
intro=r'''
\noindent\textit{Grothendieck's monoid questions and Quillen's comparisons.}
The pair and bracket presentations compute the fundamental group at weak
endpoints, with the exact normal kernel and return condition
(\ref{thm:bracket158-endpoints}--\ref{thm:bracket158-kernel},
pp.~\pageref{thm:bracket158-endpoints}--\pageref{thm:bracket158-kernel}).
The filtered telescope and Dugger's action-bar comparison give the
cyclic period quotient and full circle homotopy type
(\ref{thm:orbit158-pi1}, \ref{thm:orbit158-circle},
pp.~\pageref{thm:orbit158-pi1}, \pageref{thm:orbit158-circle}).
A countable rational PL example has stabilizer kernel
\((\mathbb Q_{>0}^{\times})^2\)
(\ref{thm:pl158-kernel}, p.~\pageref{thm:pl158-kernel}).
Strickland's contraction, recorded by Schwede, extends to every
nonempty right ideal in the preferred infinite transformation monoids;
the other variances realize every nonempty simplicial homotopy type
within the stated cardinal bound
(\ref{thm:ep158-contractible}--\ref{thm:ep158-realization},
pp.~\pageref{thm:ep158-contractible}--\pageref{thm:ep158-realization}).

'''
master=master.replace('\\tableofcontents',intro+'\\tableofcontents')

receipt=dict(at_utc=NOW,attribution=ATTR,source_rows=list(mapping),source_decisions_added=len(mapping),
    printed_labels=[p['label'] for p in printed],numbered_results_added=len(printed),number_range='48.1--48.26',
    source_findings_added=[r['finding_id'] for r in newfindings],new_bibliography_keys=keys,
    first_proof_seals=final['first_proof_seals'],scope='Exact printed scopes with source errors and post-seal additions distinguished.',
    pdf_state='Fresh matching production required.',human_review='none recorded')
for filename,fs,rows in [('INVENTORY.tsv',fields,inventory),('CHECK_EVENTS.tsv',ef,events),('PROVENANCE.tsv',pf,provenance),('SOURCE_FINDINGS.tsv',sf,findings+newfindings),('SOURCE_TIERS.tsv',tf,tiers),('METHOD_CREDITS.tsv',mf,methods),('LITERATURE.tsv',lf,literature)]:
    assert all(set(row)==set(fs) for row in rows),filename+' field mismatch'
if DRY:
    (R/'ADMISSION_PREFLIGHT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(dict(preflight=True,source_rows=len(mapping),printed=len(printed),bibkeys=keys),indent=2));sys.exit(0)

# Every guard has passed. Only now change the authoritative work.
write(B/'INVENTORY.tsv',fields,inventory)
write(B/'CHECK_EVENTS.tsv',ef,events)
write(B/'PROVENANCE.tsv',pf,provenance)
write(B/'SOURCE_FINDINGS.tsv',sf,findings+newfindings)
write(B/'SOURCE_TIERS.tsv',tf,tiers)
write(B/'METHOD_CREDITS.tsv',mf,methods)
write(B/'LITERATURE.tsv',lf,literature)
textwrite(B/'SOURCE_FINDINGS_APPENDIX.tex',(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n'+appendix)
textwrite(B/'chapters/48_monoids.tex',chapter)
textwrite(B/'TOME.tex',master)
textwrite(B/'TOME_references.bib',bib+'\n'+extra)
textwrite(statusp,status)
(R/'INVENTORY_ADMISSION_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
(R/'PRINTED_STATEMENTS.json').write_text(json.dumps(printed,indent=2)+'\n')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
