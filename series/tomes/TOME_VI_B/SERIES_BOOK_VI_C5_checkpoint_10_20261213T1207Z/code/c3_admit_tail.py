#!/usr/bin/env python3
"""Admit the exactly reviewed Chapter50 candidate and source boundaries."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil
B=Path(__file__).resolve().parents[1]
R=B/'records/C3_158_TAIL_COORD/ADMISSION'
S=B/'records/C3_TAIL_INDEPENDENT'
A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
N=datetime.now(timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f,delimiter='\t'); return z.fieldnames,list(z)
def backup(p):
    q=R/'before'/p.relative_to(B);q.parent.mkdir(parents=True,exist_ok=True)
    assert not q.exists();shutil.copy2(p,q)
def write(p,fields,rows):
    backup(p)
    with p.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows)
def textwrite(p,t):
    if p.exists():backup(p)
    p.write_text(t)
def cell(s):return s.strip().replace('\n',r'\n')
approval=json.loads((B/'records/C3_158_TAIL_COORD/ADMISSION_APPROVAL.json').read_text())
assert approval['verdict']=='PASS_FOR_ADMISSION'
assert sha(S/'FIRST.tex')=='d872345572dd3c99eb0c720c91836a58a4fb5ed5854be4f992450eafbd86680a'
candidate=B/approval['candidate_path']
assert sha(candidate)==approval['candidate_sha256']
for x in approval['additional_first_proofs']:
    assert sha(B/x['path'])==x['sha256']
assert not R.exists();R.mkdir(parents=True)
chapter=candidate.read_text()
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|counterexample|remark)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}',re.S)
printed=[]
for n,m in enumerate(pat.finditer(chapter),1):
    lab=re.search(r'\\label\{([^}]+)\}',m[3]);assert lab
    printed.append(dict(label=lab[1],kind=m[1],title=m[2],number=f'50.{n}',body=re.sub(r'\\label\{[^}]+\}','',m[3]).strip()))
decisions={
 'thm:cofinal-principal-opens':('k','Grothendieck\'s principal-support assertion with its common-predecessor hypothesis made explicit; a complete path proof preserves the full-subcategory convention.'),
 'prop:cofinal-canonical-cone':('k','The explicit initial-cone pushout and the classical initial/discrete-opfibration factorization; the actual attaching category is the component action category.'),
 'thm:cofinal-two-copies':('r','The specified two-copy model gives a suspension and retains the old classifying-space summand in a one-cone attachment, including the empty-overlap case.'),
 'thm:cofinal-two-cones':('o','An explicit second source removes the old summand and proves the manuscript\'s constant-coefficient second-cohomology equality for every failed commuting span, with finiteness preserved.'),
 'cor:cofinal-two-cones-dual':('o','The opposite construction proves the ordinary-initial version with its precise cospan variance.')}
bylabel={p['label']:p for p in printed};assert len(printed)==5 and set(bylabel)==set(decisions)
fs,rows=read(B/'INVENTORY.tsv');oldbyid={x['row_id']:x for x in rows};diff=[]
mapping={
 'B-03940':('par:cofinal-scan19-boundary','open, with everything proved about it',r'The cancelled scan19 queries \(H_x\to[x]\), but does not define the \(H_{m,n}\), relation \(R_x\), quotient numerator, ambient category or comparison map. No unique isomorphism claim is recovered.','The whole sheet is crossed through. The exact missing definitions remain the gate; no theorem is substituted for the author\'s cancelled question.'),
 'B-04222':('thm:cofinal-principal-opens','proved',None,'The source\'s locally irreducible condition is normalized as common predecessors within each component. Full principal supports, their intersections and the simple-connectivity conclusion are proved; comma slices are explicitly distinguished.'),
 'B-04223':('par:cofinal-scan61-boundary','open, with everything proved about it',r'For specified \(j:S\to X\), the initial-cone pushout has \(\operatorname{Hom}(e,x)=\pi_0(j\downarrow x)\), with ordinary-initial component factor and discrete-opfibration projection. The original scan61 symbols \(\Psi,S\), ambient Hom and comparison maps remain undefined.','The canonical special construction is proved by prop:cofinal-canonical-cone. Identifying the original groupoid/stack diagram requires its missing objects and functors; classical local-system theory does not determine them.'),
 'B-04224':('par:cofinal-scan63-67-boundary','open, with everything proved about it',r'For \(F=X(a,-)\amalg_I X(a,-)\), \(T=\operatorname{El}(I)\ne\varnothing\), one has \(B\operatorname{El}(F)\simeq\Sigma BT\) and \(BX_F\simeq BX\vee_a\Sigma^2BT\). The explicitly added second source removes \(BX\). The original questioned comparisons are not uniquely identified by these models.','The precise model and attaching map are proved, including the empty overlap. The original asphericity and homotopy-pushout identifications on scans63/67 remain the gate; the different later three-stage construction is not imported.'),
 'B-04225':('thm:cofinal-two-cones','proved under hypotheses H',None,'H: the small category is nonempty and connected and has a span with no commuting completion; cofinality is the explicitly defined ordinary-final convention, and coefficients are constant abelian groups. The cohomology-equality alternative is proved for every such coefficient group. A general sphere homotopy target and arbitrary-localizer implications remain separate open questions; the dual variance is also proved.'),
 'B-04227':('par:cofinal-author-five-point-control','false as stated, with the counterexample and the corrected statement',r'The four-point square has classifying space \(S^1\). The five-point poset \(B,C<d<\beta,\gamma\) retains the four cross-comparabilities and lacks the specified common bounds, but its classifying space is the cone on that square and contracts. Thus those comparabilities do not obstruct simple connectivity in an arbitrary ambient category.','This is the author\'s already acknowledged correction, directly checked. The capital B in the original Hom term and the supplied transcription\'s beta are recorded separately; no new unacknowledged source error is claimed.')}
additional={
 'B-04223':['prop:cofinal-canonical-cone'],
 'B-04224':['thm:cofinal-two-copies','thm:cofinal-two-cones'],
 'B-04225':['cor:cofinal-two-cones-dual','par:cofinal-scan69-scope']}
for ident,(label,status,statement,reason) in mapping.items():
    old=oldbyid[ident];assert not old['status'];new=old.copy()
    labels=[label]+additional.get(ident,[])
    new.update(statement=cell(statement or bylabel[label]['body']),place='Chapter50; '+', '.join(labels),printed_label=label,status=status,checks='Exact source audit, immutable first derivations, full subsequent proof comparisons and root review; see C3_158_TAIL_COORD/ADMISSION_APPROVAL.json and CHECK_EVENTS.tsv.',credited_to='Alexandre Grothendieck, Montpellier cote158, precise scans in Chapter50; classical inputs at their printed locators. Current reconstruction and checks by '+A+'.',reason=reason,processing_state='Individually adjudicated at the exact printed scope; open source identifications remain open.',printed_components='; '.join(labels))
    rows[rows.index(old)]=new;diff.append(dict(old=old,new=new))
for p in printed:
    ident='B-PRINTED-C3-TAIL-'+p['number'].split('.')[1];assert ident not in oldbyid
    x={k:'' for k in fs};x.update(row_id=ident,source='printed statement',source_id=p['label'],kind=p['kind'],statement=cell(p['body']),place='Chapter50, '+p['number'],printed_label=p['label'],status='proved',checks='Separate statement-only first derivations at their exact scopes, post-seal source comparison and complete root proof review; C3_158_TAIL_COORD/ADMISSION_APPROVAL.json.',credited_to='Human inputs and exact locators in PROVENANCE.tsv. Current derivation and checks by '+A+'.',reason=decisions[p['label']][1],processing_state='Mathematical scope admitted; fresh matching production required.',source_title=p['title'],printed_components=p['label']);rows.append(x)
ef,events=read(B/'CHECK_EVENTS.tsv')
for ident,(_,_,_,reason) in mapping.items():
    events.append(dict(statement_id=ident,date=N,who=A+'; root',type='targeted proof check' if ident in ('B-04222','B-04223','B-04224','B-04225','B-04227') else 'targeted source-status check',outcome=reason+' Exact printed placement and evidence in C3_158_TAIL_COORD/ADMISSION.',original_statement_id=ident))
for p in printed:
    label=p['label'];family='general' if label in ('prop:cofinal-canonical-cone','thm:cofinal-two-copies') else 'tail'
    evidence=approval['independent_scopes'][family]
    events.append(dict(statement_id=label,date=evidence['sealed_at_utc'],who=A+'; '+evidence['worker'],type='independent reproof',outcome=evidence['scope']+' Immutable first proof: '+evidence['path']+'. '+decisions[label][1],original_statement_id=''))
    events.append(dict(statement_id=label,date=N,who=A+'; root',type='targeted proof check',outcome='Complete candidate and independent proof read; primary scopes and the historical companion variance correction checked. '+decisions[label][1]+' See C3_158_TAIL_COORD/ADMISSION_APPROVAL.json.',original_statement_id=''))
pf,prov=read(B/'PROVENANCE.tsv');tf,tiers=read(B/'SOURCE_TIERS.tsv');mf,methods=read(B/'METHOD_CREDITS.tsv')
for p in printed:
    label=p['label'];names='Alexandre Grothendieck; Daniel Quillen; Allen Hatcher';sources='Montpellier cote158, working manuscript; Higher algebraic K-theory I; Algebraic Topology'
    loc='Cote158 scans58,61--63,67,69--71,78 as individually cited; Quillen §1 pp90--92; Hatcher Propositions0.16--0.18 pp15--16, §4.G pp458--459, suspension homology pp149--150 and Theorem3.2 p195 with proof pp191--195.'
    if label=='prop:cofinal-canonical-cone':
        names+='; G. M. Kelly; Ross Street; R. F. C. Walters';sources+='; Basic Concepts of Enriched Category Theory';loc+=' Kelly Theorem4.67 p70 and §4.7 pp73--75; Street--Walters attribution via Kelly, original paper not directly consulted.'
    statement=p['kind'].capitalize()+' '+p['number']+' ('+p['title']+') ['+label+']'
    prov.append(dict(statement=statement,role='uses',names=names,sources=sources,locators=loc,new_and_whose='The source question and general topological/comprehensive-factorization tools retain these human credits. The proved source scope and present contribution are separately recorded below.',read='Primary scans inspected after first seal; precise reads in C3_TAIL_INDEPENDENT/POST_SEAL_COMPARISON.md, C3_158_TAIL_SOURCE, C3_158_TAIL_COORD/SOURCE_COMPARISON and KELLY_PRIMARY_READ.json. Existing action-collage and comprehensive-factorization proofs were read in full.',checked_by=A+'; root and the named independent workers at their actual recorded scopes; source audit by source_findings',checked_at=N))
    prov.append(dict(statement=statement,role='new',names='',sources='',locators='',new_and_whose=decisions[label][1]+' Current complete derivation, reconstruction and checks: '+A+'; root, tail_statement_independent, two_copy_independent and source_findings at the exact receipt scopes. Inherited action-collage and comprehensive-factorization proofs retain their own prior attribution. No priority claim.',read='Immutable first proofs followed by separately dated exposure and comparison records; candidate and exact hashes in the admission receipt.',checked_by=A+'; root',checked_at=N))
    tiers.append(dict(printed_label=label,tier='a' if decisions[label][0]=='k' else 'd',scope=p['title'],human_inputs_access='a. '+names+'; '+loc,basis=decisions[label][1],search_record='Bounded primary-source comparison in the tail packets and existing exact action-collage inputs; no exhaustive novelty claim.'))
    methods.append(dict(label=label,precedent=names,locator=loc,method=decisions[label][1],status='Complete proof checked at printed scope; source identification limits remain explicit.'))
assert all(not re.search(r'GPT|OpenAI|ChatGPT|Claude',r['names']+' '+r['sources']+' '+r['locators']) for r in prov[-10:])
statusp=B/'code/build_statement_status.py';status=statusp.read_text();assert status.count('\n"""\n\ndef read(path):')==1
status=status.replace('\n"""\n\ndef read(path):','\n'+'\n'.join(k+'|'+v[0]+'|'+v[1] for k,v in decisions.items())+'\n"""\n\ndef read(path):')
master=(B/'TOME.tex').read_text();assert master.count('\\input{chapters/49_components}')==1 and 'chapters/50_cofinal' not in master
master=master.replace('\\input{chapters/49_components}','\\input{chapters/49_components}\n\\input{chapters/50_cofinal}')
front=r'''
Grothendieck's cofinal-extension question has a precise positive answer
for constant second cohomology: a failed commuting span admits a full
ordinary-final extension by two objects with the second cohomology of
a sphere (\ref{thm:cofinal-two-cones}, p.~\pageref{thm:cofinal-two-cones}).
The principal-open theorem, the actual cone factorization and the
one-cone old summand specify the needed hypotheses
(\ref{thm:cofinal-principal-opens}--\ref{thm:cofinal-two-copies},
pp.~\pageref{thm:cofinal-principal-opens}--\pageref{thm:cofinal-two-copies}).
Finite controls distinguish this cohomology conclusion from a general
sphere homotopy type; the unresolved manuscript diagrams remain
explicitly placed in Chapter~\ref{chap:cofinal158}.

'''
master=master.replace('\\tableofcontents',front+'\\tableofcontents')
for filename,f,rs in [('INVENTORY.tsv',fs,rows),('CHECK_EVENTS.tsv',ef,events),('PROVENANCE.tsv',pf,prov),('SOURCE_TIERS.tsv',tf,tiers),('METHOD_CREDITS.tsv',mf,methods)]:
    assert all(set(x)==set(f) for x in rs),filename;write(B/filename,f,rs)
textwrite(B/'chapters/50_cofinal.tex',chapter);textwrite(B/'TOME.tex',master);textwrite(statusp,status)
gates=(B/'records/C3_158_TAIL_COORD/CHAPTER50_GATES.md').read_text();textwrite(B/'GATES.md',(B/'GATES.md').read_text()+'\n'+gates)
for name in ['NOTATION.md','DECISIVE_STEPS.md']:
    add=(B/'records/C3_158_TAIL_COORD'/('CHAPTER50_'+name)).read_text();textwrite(B/name,(B/name).read_text()+'\n'+add)
original=[x for x in rows if x['source']=='index'];opened=lambda x:any(s in x['status'].lower() for s in ('open','partial'))
counts=dict(determinate=sum(bool(x['status']) and not opened(x) for x in original),open_or_partial=sum(opened(x) for x in original),pending=sum(not x['status'] for x in original),numbered=sum(x['source'] not in ('index','idea') and x['printed_label']!='not printed' and bool(x['status']) for x in rows))
summary=f'''## C3 Chapter50 integrated — 12 December 2026

Chapter50 adds five checked numbered statements,50.1--50.5, and places six original source rows at their precise scopes. Three source claims are determined; three source reconstructions remain open with their missing definitions or comparisons stated. The original inventory now has {counts['determinate']} determinate,{counts['open_or_partial']} open or partial, and {counts['pending']} pending entries out of4623. There are {counts['numbered']} numbered statements plus the three separately registered open discussions;55of106ideas remain placed;38source findings remain field-matched.

The two-source construction proves the constant-coefficient second-cohomology alternative of scan69 for a failed commuting span. The full principal-open assertion and canonical initial cone factorization are proved; the double-copy theorem retains the old summand until the second source removes it. Exact finite controls include the minimal three-morphism input and a finite target with extra third homology. The cancelled scan19 and undefined scan61/63/67 identifications remain explicitly open. The five-point counterexample is the author's already acknowledged correction.

Two distinct statement-only first proofs, subsequent source comparisons and complete root checks support the exact formal statements. The old source companion's final/initial error is preserved historically with a separate correction, not presented as a manuscript error. Fresh matching production is required: Production05/build11 remains the accepted historical pair through Chapter49. Tome B is incomplete; Tome A remains unopened. Earlier blocks below are historical states.

'''
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_FINDINGS.md']:textwrite(B/name,summary+(B/name).read_text())
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
    with p.open('a') as f:f.write('\n## Chapter50 admission — '+N+'\n\n'+summary)
receipt=dict(at_utc=N,attribution=A,source_rows=list(mapping),printed_labels=list(bylabel),numbered_added=5,chapter_number_range='50.1--50.5',scope='Six individually decided source rows, including three explicitly open reconstructions; five complete proved formal statements.',first_sha256=sha(S/'FIRST.tex'),candidate_sha256=sha(candidate),full_chapter_sha256=sha(B/'chapters/50_cofinal.tex'),additional_first_proofs=approval['additional_first_proofs'],counts=counts,human_review='none recorded',production='Fresh matching build required.')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n');(R/'PRINTED_STATEMENTS.json').write_text(json.dumps(printed,indent=2)+'\n');(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
