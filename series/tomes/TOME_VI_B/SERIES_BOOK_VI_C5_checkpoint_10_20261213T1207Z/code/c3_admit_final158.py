#!/usr/bin/env python3
"""Admit four checked source results, twelve exact rows and two local slips."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil
B=Path(__file__).resolve().parents[1]
D=B/'records/C3_158_FINAL_COORD'; S=B/'records/C3_158_FINAL_SOURCE'
R=D/'ADMISSION'; A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
N=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def cell(s):return s.strip().replace('\n',r'\n')
assert not R.exists(),'Preserve earlier admissions.'
assert sha(D/'TERMINAL_COVER_CANDIDATE.tex')=='dc8751e449df84c52ab0f0e7ec6c16455d237847e078c70283cca8846af07b02'
assert sha(S/'CHAPTER50_SUBSECTION.tex')=='efc507e764bfeabcd512baa88434423bb6efafe479a9ae527b493788bd176251'
for name,h in json.loads((S/'PACKET_READY.json').read_text())['files'].items():assert sha(S/name)==h,name
firsts={
 'cover':dict(path='records/C3_COVER_INDEPENDENT/FIRST.tex',sha256='762f27033567290206971addc4e654f1b74004bae61e03eadf52933004572367',worker='cover_statement_independent',sealed_at_utc='2026-12-12T09:42:33Z'),
 'criteria':dict(path='records/C3_COFILTERED_CRITERION_INDEPENDENT/FIRST.tex',sha256='b162a9638f146dd65201265af851d3bbb0ca13ad2d5462569bf9a71cd4e9f013',worker='cofiltered_criterion_independent',sealed_at_utc='2026-12-12T09:41:49Z')}
for x in firsts.values():assert sha(B/x['path'])==x['sha256']
assert sha(B/'records/C3_COVER_INDEPENDENT/POST_SEAL_COMPARISON.md')=='96ad248fd49d3e0f53545b4b353b791391fcb4dee373cbbec16dc03c3530dcb7'
assert sha(B/'records/C3_COFILTERED_CRITERION_INDEPENDENT/POSTSEAL_COMPARISON.md')=='62b1479569bae573667a9b14df729dd44e558ac5641781f5feaadbe33432cc55'
for name in ('ROOT_COVER_SOURCE_REVIEW.json','ROOT_SCAN84_READ.json','ROOT_COVER_FIRST_REVIEW.json','ROOT_CRITERIA_FIRST_REVIEW.json'):assert (D/name).exists()
oldchapter=(B/'chapters/50_cofinal.tex').read_text()
assert sha(B/'chapters/50_cofinal.tex')=='38d1f47ac2285fbffe52c5dc0c4a217f2b5d773096a2f57cd3828fb2cf879e4f'
cover=(D/'TERMINAL_COVER_CANDIDATE.tex').read_text()
criteria=(S/'CHAPTER50_SUBSECTION.tex').read_text()
criteria=re.sub(r'^%.*\n','',criteria,flags=re.M)
criteria+=r'''
The exact retained formula and its local repair are recorded in
finding~\ref{C3-SF-158-FINAL-001}.

'''
needle='\\section{Two copies of a representable and the old summand}'
assert oldchapter.count(needle)==1
chapter=oldchapter.replace(needle,cover+criteria+needle)
opening=r'''
The terminal-cone calculation also gives an exact cover and intersection
formula. The represented-element and simultaneous-square criteria clarify
which common predecessors provide strict commutation. A separate
parallel-pair construction is ordinary final, while a finite control shows
why the quotient congruence does not complete both squares.

'''
chapter=chapter.replace('Throughout, \\(BC=|NC|\\)',opening+'Throughout, \\(BC=|NC|\\)',1)
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|counterexample|remark)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}',re.S)
printed=[]
for i,m in enumerate(pat.finditer(chapter),1):
    lab=re.search(r'\\label\{([^}]+)\}',m[3]);assert lab
    printed.append(dict(label=lab[1],kind=m[1],title=m[2],number=f'50.{i}',body=re.sub(r'\\label\{[^}]+\}','',m[3]).strip()))
bylabel={p['label']:p for p in printed};assert len(printed)==9
newlabels={
 'prop:cofinal-terminal-cover':('cover','Grothendieck\'s tagged terminal-cone quotient and first-link argument give the actual support and nerve unions; formal diagram slots may coincide in the base.'),
 'prop:cofinal-presheaf-ancestors':('criteria','Grothendieck\'s represented-element criterion is the pointwise fibre-product characterization of nonempty common predecessors, with noninitiality explicit.'),
 'prop:cofinal-double-square':('criteria','Grothendieck\'s two-square test is equivalent to componentwise cofilteredness; equal target objects suffice, including all degeneracies and the empty category.'),
 'cor:cofinal-parallel-cone':('criteria','Grothendieck\'s parallel-pair source calculation is the canonical covariant coequalizer collage and is ordinary final; its walking-pair control is not homotopy final.')}
assert set(newlabels)<=set(bylabel)
fs,rows=read(B/'INVENTORY.tsv');oldbyid={r['row_id']:r for r in rows};diff=[]
mapping={
 'B-03962':dict(alias='B-04222',status='proved',reason='The exact principal-support and simple-connectivity assertion is already proved. The source\'s local irreducibility is componentwise, as normalized on scan58.'),
 'B-03963':dict(alias='B-04223',status='open, with everything proved about it',reason='The exact statement identifies missing objects and comparison maps on scan61. The canonical specified cone is proved; it does not determine the original undefined groupoid/stack sketch.'),
 'B-03964':dict(label='par:cofinal-author-five-point-control',status='proved',statement=r'The four-object absence-of-common-source/target criterion does not force non-simple-connectedness in an ambient category: the author\'s five-point poset \(B,C<d<\beta,\gamma\) has the specified comparabilities and contractible classifying space.',reason='This C-row is the true negative synopsis. The distinct positive manuscript lemma/item B-04227 remains false as stated. The author\'s five-point correction is proved in the existing paragraph; no new unacknowledged error is claimed.'),
 'B-03965':dict(alias='B-04224',status='open, with everything proved about it',reason='The specified two-copy and two-source constructions are proved, but the original questioned asphericity and homotopy-pushout identifications on scans63/67 remain unresolved. The cancelled scan68 is not silently reinstated.'),
 'B-03966':dict(alias='B-04225',status='proved under hypotheses H',reason='H: a small nonempty connected category with a failed commuting span, ordinary-final variance and constant abelian coefficients. The second-cohomology equality alternative is proved. A general sphere homotopy target and arbitrary-localizer consequence remain open.'),
 'B-03971':dict(label='prop:cofinal-terminal-cover',status='proved',reason='The exact terminal-cone quotient, support cover and intersection are proved. The retained scan79 membership subject is corrected separately. No asphericity or simultaneous strict completion follows.'),
 'B-04231':dict(label='prop:cofinal-terminal-cover',status='proved',reason='The original item\'s generating-relation computation and first-link argument are complete with tagged summands and the old-domain comma. Its earlier recognition of the variable subject is retained, without a novelty claim.'),
 'B-03970':dict(label='prop:cofinal-double-square',components=['prop:cofinal-presheaf-ancestors'],status='proved',statement=r'For a presheaf \(F\), \(\operatorname{El}_X(F)\) is nonempty with common predecessors exactly when \(F\) and all the represented fibre products \(h_a\times_Fh_b\) are noninitial. A small category is componentwise cofiltered exactly when every displayed pair of squares admits a simultaneous completion; it suffices to take \(\xi=\xi\prime\).',reason='Both precise criteria on scan73 are fully proved, including the inserted nonemptiness and the repeated-target restriction. No implication from unspecified totality hypotheses is added.'),
 'B-03972':dict(label='cor:cofinal-parallel-cone',status='proved',reason='The coequalizer is covariant, its identity class is weakly initial, and all inclusion commas are connected and nonempty. The actual source pushout is proved. Ordinary finality is not strengthened to homotopy finality.'),
 'B-03974':dict(label='par:cofinal-congruence-control',status='open, with everything proved about it',statement=r'The primed equality \(\lambda\prime v=\mu\prime w\) gives \((\lambda v)_0\sim(\lambda\prime v)_1=(\mu\prime w)_1\sim(\mu w)_0\). It gives equality of quotient classes, not simultaneous strict equality of both base-category composites. The source\'s proposed converse under additional hypotheses retains its unfinished step.',reason='The exact congruence and its limitation are proved with a five-object fourteen-arrow control. The author\'s acknowledged simultaneous-commutation goal remains open at unspecified additional hypotheses; the control has no asserted totality property.'),
 'B-04229':dict(label='par:cofinal-congruence-control',components=['prop:cofinal-presheaf-ancestors','prop:cofinal-double-square'],status='open, with everything proved about it',statement=r'The represented-element criterion and the componentwise-cofilteredness double-square criterion are proved, including \(\xi=\xi\prime\). This compound item also asks for a converse from totality under additional suitable hypotheses which the leaf does not specify.',reason='Both extracted criteria have complete proofs. The separate converse sought in the compound source item is retained with its missing hypotheses, rather than replaced by the criteria.'),
 'B-04232':dict(label='par:cofinal-congruence-control',components=['cor:cofinal-parallel-cone','par:cofinal-scan84-boundary'],status='open, with everything proved about it',statement=r'One commuting square gives the generated tagged congruence; it does not give the second strict equality or a simultaneous completion. The five-object control proves this exact logical limitation. The separate source collage is ordinary final, while the original attempted converse remains unfinished.',reason='The congruence implication and finite limitation are proved. The source itself stops at the additional simultaneous-commutation step. The local missing prime is corrected without claiming that it solves that step.')}
assert len(mapping)==12
for ident,d in mapping.items():
    old=oldbyid[ident];assert old['source']=='index' and not old['status'],ident
    if 'alias' in d:
        exemplar=oldbyid[d['alias']];label=exemplar['printed_label'];statement=exemplar['statement'];components=exemplar['printed_components']
    else:
        label=d['label'];statement=cell(d.get('statement',bylabel[label]['body'] if label in bylabel else ''));components='; '.join([label]+d.get('components',[]))
    statement=statement.replace(r"\prime", "'").replace("\\'", "'")
    assert statement
    new=old.copy();new.update(statement=statement,place='Chapter50; '+components,printed_label=label,status=d['status'],checks='Exact original index and primary scopes checked; two new immutable statement-only proofs and subsequent comparisons read in full by root, with preceding Chapter50 proofs reused at their exact recorded scope. See records/C3_158_FINAL_COORD/ADMISSION and CHECK_EVENTS.tsv.',credited_to='Alexandre Grothendieck, Montpellier cote158, the individually printed loci. Existing classical inputs retain their original human credits. Current reconstruction and checking: '+A+'.',reason=d['reason'],processing_state='Individually adjudicated; all extracted positive results printed, original undefined or stronger goals retained explicitly.',printed_components=components)
    rows[rows.index(old)]=new;diff.append(dict(before=old,after=new))
renumber=[]
for row in rows:
    if row['source']=='printed statement' and row['printed_label'] in bylabel:
        old=row.copy();row['place']='Chapter50, '+bylabel[row['printed_label']]['number']
        if old!=row:renumber.append({'before':old,'after':row.copy()})
for label,(family,reason) in newlabels.items():
    p=bylabel[label];ident='B-PRINTED-C3-FINAL158-'+p['number'].split('.')[1];assert ident not in oldbyid
    r={k:'' for k in fs};r.update(row_id=ident,source='printed statement',source_id=label,kind=p['kind'],statement=cell(p['body']),place='Chapter50, '+p['number'],printed_label=label,status='proved',checks='Complete statement-only first derivation, separately dated candidate comparison and full root check; exact hashes and primary-read boundaries in C3_158_FINAL_COORD/ADMISSION.',credited_to='Human inputs and exact locators in PROVENANCE.tsv; current derivation and checks by '+A+'.',reason=reason,processing_state='Admitted mathematical scope; matching production required.',source_title=p['title'],printed_components=label);rows.append(r)
ef,events=read(B/'CHECK_EVENTS.tsv')
for ident,d in mapping.items():
    events.append(dict(statement_id=ident,date=N,who=A+'; root',type='targeted proof and source-status check',outcome=d['reason']+' Exact source and complete printed proofs were read. New firsts and comparisons are separately scoped; no human review or broad priority claim. Evidence: records/C3_158_FINAL_COORD/ADMISSION.',original_statement_id=oldbyid[ident]['source_id']))
for label,(family,reason) in newlabels.items():
    x=firsts[family]
    events.append(dict(statement_id=label,date=x['sealed_at_utc'],who=A+'; '+x['worker'],type='independent reproof',outcome='Complete statement-only derivation sealed before project-proof comparison. '+reason+' First: '+x['path']+'.',original_statement_id=''))
    events.append(dict(statement_id=label,date=N,who=A+'; root',type='targeted proof check',outcome='Complete first derivation, complete candidate and complete subsequent comparison read; source claims and exact limits checked. '+reason+' No human review claimed.',original_statement_id=''))
pf,prov=read(B/'PROVENANCE.tsv');tf,tiers=read(B/'SOURCE_TIERS.tsv');mf,methods=read(B/'METHOD_CREDITS.tsv')
for row in prov:
    for label in ('thm:cofinal-two-copies','thm:cofinal-two-cones','cor:cofinal-two-cones-dual'):
        if '['+label+']' in row['statement']:row['statement']=re.sub(r'50\.\d+',bylabel[label]['number'],row['statement'],count=1)
locators={'prop:cofinal-terminal-cover':'Cote158 scans75,77,79, manuscript pp8--10, archive footers74,76,78; precise first-link proof on scan79.', 'prop:cofinal-presheaf-ancestors':'Cote158 scan73, manuscript p7, archive footer72; lemma with inserted nonemptiness.', 'prop:cofinal-double-square':'Cote158 scan73, manuscript p7, archive footer72; criterion and repeated-target margin.', 'cor:cofinal-parallel-cone':'Cote158 scan78, circled manuscript p6, archive footer77; coequalizer and ordinary-finality calculation.'}
for label,(family,reason) in newlabels.items():
    p=bylabel[label];st=p['kind'].capitalize()+' '+p['number']+' ('+p['title']+') ['+label+']'
    common=dict(statement=st,read='Exact primary leaves inspected by the source worker; root read complete supplied transcripts and the separately recorded scan79/84 enlargements. Fresh mathematical firsts preceded candidate exposure. Exact scopes in C3_158_FINAL_SOURCE and C3_158_FINAL_COORD.',checked_by=A+'; two_copy_independent and root at their actual source scopes; '+firsts[family]['worker']+' at the independent mathematical and post-seal comparison scopes',checked_at=N)
    prov.append(dict(common,role='uses',names='Alexandre Grothendieck',sources='Montpellier cote158, unpublished working manuscript',locators=locators[label],new_and_whose='The exact source assertion and its retained argument belong to Grothendieck. No historical novelty claim.'))
    prov.append(dict(common,role='new',names='',sources='',locators='',new_and_whose=reason+' Complete present proof expansion, variance and edge-case checks, and finite controls: '+A+'; root, two_copy_independent and '+firsts[family]['worker']+'. Earlier canonical-cone inputs retain their own attribution.'))
    tiers.append(dict(printed_label=label,tier='a',scope=p['title'],human_inputs_access='a. Alexandre Grothendieck; '+locators[label],basis=reason,search_record='Bounded primary-source reconciliation and full mathematical checks; no new wide literature or priority claim.'))
    methods.append(dict(label=label,precedent='Alexandre Grothendieck',locator=locators[label],method=reason,status='Complete checked source reconstruction with retained open boundaries.'))
assert all(not re.search(r'GPT|OpenAI|ChatGPT|Claude',r['names']+' '+r['sources']+' '+r['locators']) for r in prov[-8:])
sff,sf=read(B/'SOURCE_FINDINGS.tsv');assert len(sf)==38
newfindings=[]
for p in (B/'records/C3_TWO_COPY_INDEPENDENT/SOURCE_FINDING_79_CANDIDATE.tsv',S/'SOURCE_FINDING_84_CANDIDATE.tsv'):
    f,rs=read(p);assert f==sff and len(rs)==1;r=rs[0].copy();assert r['finding_id'] not in {x['finding_id'] for x in sf}
    r['kind_and_status']=r['kind_and_status'].replace('Candidate for central registration;','Centrally registered after source and mathematical checks;').replace('candidate for central registration,','centrally registered after source and mathematical checks,')
    r['check_events']='CHECK\\_EVENTS.tsv, rows keyed by '+r['finding_id']+'; exact source and root receipts in records/C3\\_158\\_FINAL\\_COORD and the source packet.'
    if r['finding_id']=='C3-SF-158-TAIL-001':r['scope']='Source-exposed model worker and separate exposed root primary-image check. Both read the retained glyph against the supplied transcript. The fresh statement-only cover proof and later mathematical comparison separately verify the finite crown, not the glyph or its history. No human review, source-blind discovery or novelty claim.'
    newfindings.append(r);sf.append(r)
    events.append(dict(statement_id=r['finding_id'],date=N,who=A+'; root',type='targeted primary-source and mathematical check',outcome=r['source_claim']+' '+r['evidence']+' Repair: '+r['repair']+' Retained scope: '+r['remaining_valid_results']+' Exact candidate and root-image records are preserved; no human review or novelty claim.',original_statement_id=r['finding_id']))
assert len(sf)==40
appendix=(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n\\section*{Two retained variables in the final cone leaves}\n'
for r in newfindings:
    appendix+='\\subsection*{'+r['finding_id']+'}\\label{'+r['finding_id']+'}\n'
    for k in sff:appendix+='\\SourceFindingField{'+k+'}{'+r[k]+'}\n'
statusp=B/'code/build_statement_status.py';status=statusp.read_text();needle='\n"""\n\ndef read(path):';assert status.count(needle)==1
status=status.replace(needle,'\n'+'\n'.join(k+'|k|'+v[1] for k,v in newlabels.items())+needle)
master=(B/'TOME.tex').read_text();needle='\\tableofcontents';assert master.count(needle)==1
master=master.replace(needle,r'''The terminal-cone support cover and the exact simultaneous-square
criterion distinguish represented common predecessors from strict
commutation (\ref{prop:cofinal-terminal-cover}--\ref{cor:cofinal-parallel-cone},
pp.~\pageref{prop:cofinal-terminal-cover}--\pageref{cor:cofinal-parallel-cone}).
The parallel-pair example is ordinary final and explicitly fails the
stronger homotopy-final conclusion.

'''+needle)
gates=(B/'GATES.md').read_text();cut=gates.index('## Chapter50 —');gp=gates[cut:]
gp=gp.replace('\\(50.1\\)--\\(50.5\\)','\\(50.1\\)--\\(50.9\\)',1)
gp=gp.replace('The admission receipt binds the candidate, both first\nderivations, full root checks and exact source-reading scopes.','The original admission receipt preserves the first five results at their original numbering. The present scope extension adds four finished source results after two further statement-only first derivations and full comparisons; the previous mathematical decisions are preserved. Exact versions and renumbering are bound in C3_158_FINAL_COORD/ADMISSION.')
gp=gp.replace('Five formal results form one continuous construction.','Nine formal results form one continuous construction. The four added results connect the canonical cone to its exact cover, common-predecessor test, strict-square criterion and parallel-pair specialization.')
gp+=r'''
The scope extension was checked at the same gates: the human assertions
and retained first-link proof are Grothendieck's on scans73,75,77--79;
the new derivations and finite controls have their separate contribution
fields. The empty and coincident-slot cases, opposite functor variances,
fourteen-arrow control, and ordinary versus homotopy finality are explicit.
The two retained variable slips on scans79 and84 are field-matched in the
central appendix; they do not solve the acknowledged strictification step.
This amends the single chapter record for the added scope and does not
repeat the earlier whole-chapter proof audit.
'''
gates=gates[:cut]+gp
notation=r'''
## Chapter50: terminal-cone and strict-square notation

\(h_z=X(-,z)\) is contravariant; the tagged quotient \(P\) has
\(\operatorname{El}_X(P)=(i\downarrow e)\). A full support \(U_z\)
forgets the chosen arrow to \(z\). The parallel-pair quotient \(Q\)
is covariant, and its element category is \((e\downarrow i)\).
The two target slots remain formal even when \(\xi=\xi'\).
'''
decisive=r'''
## Chapter50: the last cone leaves

The first cross-tag link of an equality chain supplies a factorization
through \(\widetilde a\) or \(\widetilde b\); sieve closure makes the
object cover an actual nerve cover. Repeating the target in the two-square
test supplies both cospan cones and parallel equalizers. A class represented
by \(1_a\) proves weak initiality for the covariant parallel-pair quotient.
The five-object control has \(14\) arrows and only one common-source pair;
its equality \(\lambda'v=\mu'w\) gives a quotient congruence while
\(\lambda v\ne\mu w\). These checks preserve the unresolved converse
under unspecified totality hypotheses.
'''
orig=[r for r in rows if r['source']=='index'];op=lambda r:any(x in r['status'].lower() for x in ('open','partial'))
counts=dict(determinate=sum(bool(r['status']) and not op(r) for r in orig),open_or_partial=sum(op(r) for r in orig),pending=sum(not r['status'] for r in orig),numbered=sum(r['source'] not in ('index','idea') and r['printed_label']!='not printed' and bool(r['status']) for r in rows),findings=len(sf))
assert counts==dict(determinate=2972,open_or_partial=28,pending=1623,numbered=1783,findings=40),counts
for fields,rs in ((fs,rows),(ef,events),(pf,prov),(tf,tiers),(mf,methods),(sff,sf)):assert all(set(r)==set(fields) for r in rs)
R.mkdir()
def backup(p):
    q=R/'before'/p.relative_to(B);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
def write(p,fields,rs):
    backup(p)
    with p.open('w',newline='') as f:z=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rs)
def textwrite(p,t):backup(p);p.write_text(t)
for fn,fields,rs in [('INVENTORY.tsv',fs,rows),('CHECK_EVENTS.tsv',ef,events),('PROVENANCE.tsv',pf,prov),('SOURCE_TIERS.tsv',tf,tiers),('METHOD_CREDITS.tsv',mf,methods),('SOURCE_FINDINGS.tsv',sff,sf)]:write(B/fn,fields,rs)
for p,t in [(B/'chapters/50_cofinal.tex',chapter),(B/'TOME.tex',master),(statusp,status),(B/'SOURCE_FINDINGS_APPENDIX.tex',appendix),(B/'GATES.md',gates),(B/'NOTATION.md',(B/'NOTATION.md').read_text()+notation),(B/'DECISIVE_STEPS.md',(B/'DECISIVE_STEPS.md').read_text()+decisive)]:textwrite(p,t)
summary=f'''## C3 Chapter50 final-cone leaves integrated — {N}

Four checked formal results are now printed in Chapter50, bringing its range to50.1--50.9. Twelve original entries have individual decisions: seven determinate and five open at explicit missing reconstructions or hypotheses. The original inventory now has {counts['determinate']} determinate, {counts['open_or_partial']} open or partial, and {counts['pending']} pending entries out of4623. There are {counts['numbered']} numbered statements plus three separately registered open discussions;55of106ideas remain placed. The central source-findings table and appendix have40field-matched rows.

The tagged terminal-cone cover, represented-element criterion, simultaneous-square criterion (including equal targets) and ordinary-final parallel-pair construction have complete proofs, two new sealed statement-only derivations, subsequent comparisons and full root checks. The walking parallel pair and the five-object fourteen-arrow control separate ordinary finality and quotient congruence from their stronger homotopy and strict-equality conclusions. The missing scan79 subject and scan84 prime are repaired locally; neither repair settles the source's unfinished converse. The true negative synopsis B-03964 is proved, while the distinct positive manuscript lemma B-04227 remains false as stated.

Fresh matching production is required: Production06/build12 remains the accepted historical pair before this insertion. Tome B is incomplete; Tome A remains unopened. Earlier blocks below are historical states. Exact records: C3_158_FINAL_COORD/ADMISSION, C3_158_FINAL_SOURCE, C3_COVER_INDEPENDENT and C3_COFILTERED_CRITERION_INDEPENDENT.

'''
for name in ('README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_FINDINGS.md'):textwrite(B/name,summary+(B/name).read_text())
for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
    with p.open('a') as f:f.write('\n'+summary)
rootreview=r'''\section*{Root check of the final cone leaves}
Root read both complete independent first proofs, both complete post-seal comparisons, the complete terminal-cover candidate and all 228 lines of the source subsection. The exact twelve original index records and complete supplied transcripts at scans73,75,77--79,82,84 were read in the current comparison. Earlier Chapter50 source decisions retain their individually recorded reading scopes; enlarged primary scans79 and84 were actually viewed. No whole-cote or human-review claim is made.

The mixed-tag relation, full sieve closure and explicit normal-form pushout verify the terminal-cover result. The represented-element formula is the pointwise pullback condition. Two successive equalizers prove the forward square criterion; the repeated-target specializations supply cospan cones and parallel equalizers for the reverse. All domains remain in their component. The covariant quotient is the exact component action of the walking parallel pair, with weakly initial identity class; its walking-pair example has a circle comma and a contractible augmented category.

The finite strictification category has five objects, six generating arrows and three distinct nonidentity composites. There is only one possible common-source pair and its unprimed composites differ. The tagged congruence nevertheless identifies their quotient classes. This proves the claimed logical limitation without any totality hypothesis. The separate variable slips do not alter this open boundary. The original negative claim-row polarity is kept distinct from its false positive manuscript lemma.

Known source assertions and methods remain credited to Grothendieck. Current proof expansions, reconstruction, controls and checks retain the named AI attribution only in the proper contribution fields. No additional human theorem, wide priority claim, main theorem hidden in a source alias, or new whole-chapter gate pass is inferred.
'''
(R/'ROOT_REVIEW.tex').write_text(rootreview)
(R/'PRINTED_STATEMENTS.json').write_text(json.dumps(printed,indent=2)+'\n')
(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
(R/'RENUMBERING.json').write_text(json.dumps(renumber,indent=2)+'\n')
receipt=dict(at_utc=N,attribution=A,source_rows=list(mapping),printed_labels=list(newlabels),numbered_added=4,chapter_number_range='50.1--50.9',first_proofs=firsts,source_packet_sha256=sha(S/'PACKET_READY.json'),candidate_hashes={'cover':sha(D/'TERMINAL_COVER_CANDIDATE.tex'),'criteria':sha(S/'CHAPTER50_SUBSECTION.tex')},full_chapter_sha256=sha(B/'chapters/50_cofinal.tex'),source_findings_added=[r['finding_id'] for r in newfindings],source_findings_sha256=sha(B/'SOURCE_FINDINGS.tsv'),source_appendix_sha256=sha(B/'SOURCE_FINDINGS_APPENDIX.tex'),counts=counts,inventory_sha256=sha(B/'INVENTORY.tsv'),check_events_sha256=sha(B/'CHECK_EVENTS.tsv'),human_review=False,production='Fresh matching build required.')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
