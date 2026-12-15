"""Run in this record folder after merge. No book files modified."""
import re, csv
from pathlib import Path
from datetime import datetime,timezone
B=Path('../..')
def read(path):
    with open(path, encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(path, rows):
    with open(path+'_candidate.tsv','w',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]), delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
chapter=(B/'chapters/38_cells.tex').read_text()
pending={q['row_id']:q for q in read(B/'records/C2_production38b/AWAITING.tsv')}
forms={label: (i,ty,name,statement.strip()) for i,(ty,name,label,statement) in enumerate(re.findall(r'\\begin\{(theorem|proposition|counterexample|lemma|corollary)\}\[([^]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}',chapter,re.S),1)}
def par(label):
    return re.split(r'\n\\(?:paragraph|section|subsection|begin\{(?:theorem|proposition|counterexample))',chapter.split(r'\label{'+label+'}',1)[1])[0].strip()
def exact(label):
    if label in forms:
        i,ty,title,body=forms[label]; return f'{ty.title()} 38.{i} ({title}) [{label}]'
    return 'Chapter 38 ['+label+']'
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, ordinal38'
by='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
when=datetime.now(timezone.utc).isoformat()
rec='See records/C2_XV_ORD/COMPARISON.md, REPROOF.md, controls.out and adjudication.tsv.'
adjs,events,printed,credits,methods,tiers=[],[],[],[],[],[]
def event(key,src,note,typ='targeted proof check'):
    events.append(dict(statement_id=key,date=when,who=who,type=typ,outcome=note,original_statement_id=src))
for z in read('adjudication.tsv'):
    n=int(z['number']);q=pending[f'B-{n:05d}'].copy()
    key=z['primary']
    if key in forms:body=forms[key][3]
    else:body=par(key)
    if n==315: body=body.split('\n\n')[1]
    elif n==3311:body=body.split('\n\n')[0]
    elif n==3320:body=body.split('\n\n')[0]
    elif n==3304:body=body.split('\n\nThe following refinement')[0]
    elif n==3319:body=body.split('\n\n')[1]
    elif n==3335:body=body.split('\n\n')[0]
    assert body and body in chapter
    components=[key]+[k for k in z['other'].split(',') if k]
    assert all('\\label{'+k+'}' in chapter for k in components)
    status={'F':'false as stated, with the counterexample and the corrected statement','K':'known, cited','P':'proved'}[z['verdict']]
    src='A. Grothendieck, Montpellier 157-4, '+z['locator']+'. '
    if n in [315,317,318]:
        src+='M. Künzer, J. Malgoire and G. Maltsiniotis, 2010 edition. Editors comparison of 15 November 2026, '+q['source_id'].split(':')[-1]+'. '
    else:
        src+='SA32 agent b, 27 November 2026, '+q['source_id'].split(':')[-1]+'. '
    if n in [2594,3300,3319,3334,3335]:src+='B20, lines 228–256. '
    if n in [2592,2594,2595,3297,3302,3304,3311,3314,3320]:src+='DER XV part a, '+by+'. '
    q.update(statement=body,place='Chapter 38, '+key+', '+z['locator'],printed_label=key,printed_components='; '.join(components),status=status,checks=who+', '+when+'. '+rec,credited_to=src+'Present check by '+who+'.',reason=z['basis'],processing_state='Adjudicated at the printed scope.')
    event(key,q['source_id'],z['locator']+'. '+z['basis'])
    if z['verdict']=='F':event(key,q['source_id'],'Refined at '+', '.join(components)+'. '+z['basis'],"refuted, with the refined statement's id")
    adjs.append(q)
save('ADJUDICATIONS',adjs)
save('INVENTORY',adjs)
save('CHECK_EVENTS',events)
print(len(adjs),'input rows',len(events),'initial events', list(forms))
sources={
'XV':('Grothendieck','GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV, edition of 5 November 2010'),
'XIII':('Grothendieck','GrothendieckDerivateursXIII — Alexander Grothendieck, Les Dérivateurs XIII'),
'SGA':('Grothendieck;Verdier','SGA4IAction — A. Grothendieck and J.-L. Verdier, SGA 4, I'),
'Quillen':('Quillen','QuillenLinear33 — Daniel Quillen, Homotopical Algebra, 2022 retypesetting of 1967 text'),
'Riehl':('Riehl','RiehlBiloc33 — Emily Riehl, Categorical Homotopy Theory'),
'Hovey':('Hovey','Hovey1999 — Mark Hovey, Model Categories'),
'Low':('Low','Low2016Heart — Zhen Lin Low, The heart of a combinatorial model category, preprint version 4'),
'Ed':('Künzer;Malgoire;Maltsiniotis','GrothendieckDerivateursXVwk — editors of the 5 November 2010 edition')}
def source(key,short,locator,why):
    names,ref=sources[short]
    credits.append(dict(statement=exact(key),role='uses' if short!='Low' else 'idea',names=names,sources=ref,locators=locator,new_and_whose=why,read='Primary source read at cited locus. See records/C2_XV_ORD/COMPARISON.md.',checked_by=who,checked_at=when))
    methods.append(dict(label=key,precedent=ref,locator=locator,method=why,status='Primary source verified at the specified location.'))
    event(key,ref.split(' — ')[0],locator+'. '+why)
def record(key,why,ai,check,reproof=''):
    i,ty,title,body=forms[key]
    auth=' / '.join(e['precedent']+' '+e['locator'] for e in methods if e['label']==key)
    assert auth and body in chapter
    printed.append(dict(row_id=f'B-PRINTED-C2-38-{i}',source='printed statement',source_id=key,kind=ty,statement=body,place=f'Chapter 38, 38.{i}',printed_label=key,status='proved',checks=who+', '+when+'. '+rec,credited_to=auth+'. '+by+', '+ai+'.',reason=why,processing_state='Checked at stated scope.',source_title=title,printed_components=key))
    methods.append(dict(label=key,precedent=by,locator=ai,method=why,status='Project work compared at statement level.'))
    tiers.append(dict(printed_label=key,tier='d',scope=title,human_inputs_access='a. '+auth,basis=why,search_record=rec))
    event(key,key,why+' '+rec)
    event(key,'C2_XV_ORD/controls.py',check,'computation or formal certificate')
    if reproof:event(key,'C2_XV_ORD/REPROOF.md',reproof+' Separate worker, same-model re-proof. No independent certification.','independent re-proof')
t='thm:xv-iteration'
source(t,'XV','Montpellier 157-4, XV pp. 1–16, scans 127–142, Theorem 1 and Section 2','Simultaneous functoriality in the arrow and the generating set. The omitted transition comparison is expanded.')
source(t,'XIII','Montpellier 157-4, XIII Proposition 2 p. 4, scan 006','Closure of the left class under the operations used in the attachment chain.')
source(t,'Quillen','Lemma 2.3.3 and following remark, pp. 96–97','The small object method solves each square at the next stage.')
source(t,'Riehl','Definition 12.1.1 p. 151, Theorem 12.2.2 and Corollary 12.2.4 pp. 153–154','Sections of composition, iteration for compact domains and the retract characterization.')
source(t,'Hovey','Theorem 2.1.14 and Corollary 2.1.15 pp. 32–33','Transfinite attachment for a fixed set in a cocomplete category and retraction with source fixed.')
record(t,'The universal map is determined on all cells and on the old source. Respect for the point gives the cocone at limits.','DER XV part a, pp. 10–16 and SA32 agent b, 200663, 27 November 2026','Two successors and 6427 composable pairs of finite squares pass the point and comparison equations.','Recursion, lifted squares and both functorial variables re-derived before source comparison for cocomplete categories. The weakening to filtered colimits and generator pushouts was checked separately.')
t='prop:xv-monic'
source(t,'XV','Montpellier 157-4, XV pp. 8–10 and 13–16, scans 134–136 and 139–142','The indexing squares determine the comparison. The presheaf monomorphism assertion is an additional calculation.')
record(t,'At each object the free complements occupy different summands by cancellation on both components. Equality at limits is witnessed at one stage.','DER XV part a, comparison of presheaves, p. 16','The monic finite tests pass. Collapsing targets or adding the fold to an empty generating set destroys injectivity.')
t='ce:xv-ordinal'
source(t,'XV','Montpellier 157-4, XV pp. 7, 9, 11, 27, scans 133, 135, 137, 153','The proof needs continuity at a limit, and the first larger arbitrary cardinal need not have sufficient cofinality.')
source(t,'SGA','I 9.1–3 pp. 139–141','A predecessor poset with maximum is large over every cardinal.')
source(t,'Hovey','Definitions 2.1.1–3, pp. 28–29','Filtered ordinals in the small object argument are required to be limits.')
record(t,'A later cone must have a vertex born strictly later than every listed vertex. A tuple of cofinally many ages precludes any such cone.','DER XV part a, p. 7 for the set test, SERIES_BOOK_VI_C2 for the graph test','The fold fails at the first step. For one and two entries all earlier tuples lift, and the newest vertex fails the next test.','The actual graph iteration and its exact cofinality criterion were proved from the statements before comparison.')
t='ce:xv-field'
source(t,'XV','Montpellier 157-4, XV Proposition 3.1 pp. 19–21 and Lemma 3.3 pp. 25–26','The constant counts orbits while each actual endomorphism contributes one cell.')
source(t,'SGA','I Definition 9.12 pp. 149–150','Basis subsets verify the filtration independently of field size.')
record(t,'Ordinary arrow classes depend only on three dimensions. Distinct lines are still distinct in a fixed slice and each scalar contributes a separate cell.','SA32 agent b B20 lines 228–256, 27 November 2026, with the slice test by SERIES_BOOK_VI_C2','All 81 two by two matrices over the field of three elements form three orbits. Three scalars form two orbits, and the three displayed slope lines are distinct.','The all-squares vector-space attachment and the three-dimension classification were re-derived before comparison. The slice obstruction was added after consulting the full proposition.')
t='prop:xv-hom'
source(t,'XV','Montpellier 157-4, XV pp. 19–24, 27, scans 145–150, 153','Replace the initial number by an actual count on representatives, and multiply choices independently over the diagram.')
source(t,'SGA','I Definition 9.12(c), pp. 149–150','Present the source at the initial level and the target at its common accessibility rank.')
record(t,'Accessibility bounds the maps out of each source term. The product over the presentation gives the stated exponent. Simultaneous arrows are counted before imposing compatibility.','DER XV part a, pp. 19 and 22, SA32 B20','Choosing one of three values at three positions gives 27 choices, exceeding the erroneous product of 9. The finite orbit controls test the distinction from maps.')
t='thm:xv-bound'
source(t,'XV','Montpellier 157-4, XV pp. 17–18, 24–28, Theorem 2','The fixed exponent absorbs the costs of all successors. Bounded filtered colimits handle limits.')
source(t,'SGA','I Proposition 9.16, pp. 155–156','The initial presentation bounds accessibility of every generator domain.')
source(t,'Low','Theorem 4.4(iii), pp. 22–23','The modern comparison separately bounds generators and Hom sets for locally presentable categories. The explicit cardinal formula for arbitrary repetitions is additional.')
record(t,'Retain the actual number of chosen generators. The indicated power is a fixed point and all the predecessor posets fit inside it.','DER XV part a, pp. 26–27','Finite direct sums retain independent coordinates and empty attachments are included. Infinite cardinal absorption is proved in the text.','The bounded colimit induction and the need for actual multiplicities were proved before comparison. The exact exponent of the manuscript uses the subsequent targeted check of the presentation estimates.')
source('par:xv-empty','Ed','Edition p. 7, manuscript p. 8 following (1.18)','The amalgam is the pushout of a coproduct, with the empty case made explicit.')
source('par:xv-indices','Ed','Edition pp. 8, 14, 16–17','The left class, the deleted introductory phrase, and the doubled labels have distinct locations.')
source('par:xv-powers','XV','Montpellier 157-4, XV pp. 19–20, 23','Count the choices of fibre types in the distinguished-subset example and state the infinite-exponent hypotheses.')
source('par:xv-readings','XIII','Montpellier 157-4, scan 012 and scans 046–051','The factorization proof is explicitly deferred on p. 44.')
source('par:xv-two-counts','XV','Montpellier 157-4, scans 145 and 153','The changed constant permits the actual-map argument where the entire collection is small.')
event('par:xv-powers','controls.py','Checked the classification against 1222 coloured maps by relabelling both endpoints. Enumerating maps gives 27 and 8 for the two finite powers.','computation or formal certificate')
save('PRINTED',printed);save('CHECK_EVENTS',events);save('PROVENANCE',credits);save('METHOD_CREDITS',methods);save('SOURCE_TIERS',tiers)
print(len(printed),'printed,',len(events),'events,',len(credits),'human credits')
