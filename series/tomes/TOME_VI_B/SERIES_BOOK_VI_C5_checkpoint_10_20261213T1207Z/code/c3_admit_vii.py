#!/usr/bin/env python3
"""Guarded admission of the checked VII path/subdivision packet, with comma repair."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil

B=Path(__file__).resolve().parents[1]
P=B/'records/C2_VII_LOOPS'
S=B/'records/C3_VII_SOURCE_REVIEW'
I=B/'records/C3_VII_INDEPENDENT'
R=B/'records/C3_VII_REVIEW'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
NOW=datetime.now(timezone.utc).isoformat()
assert not (R/'ADMISSION.json').exists()
assert hashlib.sha256((I/'FIRST_DERIVATION.tex').read_bytes()).hexdigest()=='7673f0b1a42ae166daf4805a22445f3422ef53b79fe4192b7f25f79c1264a4a6'
assert hashlib.sha256((I/'CUBE_COMMA_REPAIR.tex').read_bytes()).hexdigest()=='d29380ed2aac09fca496a36b6812e449047b49be439e468c5e863d7db6a934d4'
assert 'READY WITH THE SUPPLIED REPLACEMENT' in (I/'COMPARATIVE_VERDICT.md').read_text()
assert (R/'COORDINATOR_REVIEW.md').exists()

def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f,delimiter='\t'); rows=list(z)
        assert all(None not in x and None not in x.values() for x in rows),p
        return z.fieldnames,rows

def backup(p):
    if p.exists():
        q=R/'before_admission'/p.relative_to(B)
        q.parent.mkdir(parents=True,exist_ok=True)
        assert not q.exists(),q
        shutil.copy2(p,q)

def write(p,fields,rows):
    backup(p)
    with p.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=fields,delimiter='\t')
        z.writeheader();z.writerows(rows)

def textwrite(p,text):
    backup(p);p.write_text(text)

packet=(P/'path_localization.tex').read_text()
packet=packet.replace(r'\section{Strict paths and subdivisions of the test}',
    r"\section{Grothendieck's path tests and Kan subdivision}")
packet=packet.replace('Definition~1.1.4, p.~18 of the retypeset edition',
    'Definition~1.1.4, p.~19 of the currently retrieved retypeset edition')
start=packet.index('Use the Grothendieck construction of\n')
end=packet.index('Realizing the order of faces triangulates the cube',start)
oldcomma=packet[start:end]
repair=(I/'CUBE_COMMA_REPAIR.tex').read_text()
repair=repair[repair.index('Adjoin to '):]
packet=packet[:start]+repair+'\n'+packet[end:]
assert oldcomma not in packet
endmarker='Both functors and transformations are fixed at the point.\n'
assert packet.count(endmarker)==1
packet=packet.replace(endmarker,endmarker+r'''The displayed comparison is initially a bijection of pointed sets.
With grid concatenation on the left it is an isomorphism of groups.
''')
groupnote=r'''
For completeness, concatenate representatives at a common stage \(n\)
on a later grid \(m=Ln\), \(L\ge2\), splitting the first coordinate
after \(n\) edges. Use the first diagram on that block and pull the
second back along the refinement of the remaining \((L-1)n\) edges.
In the other coordinates use the common refinement. Their constant
boundary values agree on the joining face, so the diagrams glue
strictly. On realizations this is the usual cube concatenation,
up to an endpoint-preserving reparametrization. The proved injectivity
makes the operation independent of representatives and refinements.
Reflection in the first coordinate gives inverses. This construction
also works when every member of the divisibility chain is odd.

'''
anchor='The lower bound on \\(n\\) has content.'
assert packet.count(anchor)==1
packet=packet.replace(anchor,groupnote+anchor)
anchor='\\begin{proposition}[The diagonal and its strict fibres]'
note=r'''The fibrant-target consequence used here is the correctly typed
Goerss--Jardine I.5.3(2). The displayed SM7 codomain at I.11.5,
p.~64, instead has a misprinted last factor, and the map
\(K\to\operatorname{Ex}\operatorname{sd}K\) in III.4.7 is the
unit of the adjunction although called its counit
(findings \ref{C3-SF-VII-GJ-001} and \ref{C3-SF-VII-GJ-002}).
Neither slip changes the stated replacement theorem.

'''
packet=packet.replace(anchor,note+anchor)
packet+=r'''
The source distinctions in findings \ref{C3-SF-VII-001}--%
\ref{C3-SF-VII-009} are part of these comparisons. In particular,
the finite-category compactness assertion is retained and false,
whereas the fixed-circle degree bound is a conjectural proposal.
The conditional invariance requirement is already recognized in
the manuscript, and the one-arrow shortcut is withdrawn there.
The duality-type, odd-length and terminal-sign corrections were
already supplied by the editors of the electronic edition.

The relative subdivision and quotient-grid arguments have a separate
statement-only reproof by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
\texttt{SERIES\_BOOK\_VI\_C3}, \texttt{TOME\_VI\_B}. Its full-boundary
cone argument replaces a false smaller-comma description in the
inherited AI draft. That defect is not attributed to Grothendieck.
The earlier counterexamples and their project credits remain unchanged.
'''
labels=['prop:vii-raw-paths','prop:vii-sphere-degrees',
    'ce:vii-restricted-sphere','thm:vii-subdivision','thm:vii-cubes']
oldtex=(B/'chapters/path_localization.tex').read_text()
assert all('\\label{'+k+'}' not in oldtex for k in labels)
coretex=oldtex+'\n'+packet

fields,inventory=read(B/'INVENTORY.tsv')
_,candidates=read(S/'INVENTORY_candidate_qualified.tsv')
assert len(candidates)==20
byid={r['row_id']:r for r in inventory}
diff=[]
for c in candidates:
    old=byid[c['row_id']]
    assert not old['status'],old['row_id']
    assert all(old[k]==c[k] for k in ('source','source_id','kind'))
    if old['source_title']!=c['source_title']:
        assert (c['row_id'],old['source_title'],c['source_title'])==('B-04160','π₁ΩS²≅Z.',r'\(\pi_1\Omega S^2\cong\mathbb Z\).')
    new=c.copy();new['source_title']=old['source_title']
    new['checks']+=' C3 coordinator review and independent subdivision/grid first seal: records/C3_VII_REVIEW and C3_VII_INDEPENDENT. The inherited cube-comma proof has been replaced by the separately derived full-boundary cone proof. Exact source statuses and versions are retained.'
    new['processing_state']='Admitted in C3 at the qualified printed scope; no human expert review recorded.'
    inventory[inventory.index(old)]=new;diff.append(dict(old=old,new=new))

matches=list(re.finditer(r'\\begin\{(proposition|theorem|counterexample)\}\[([^\]]*)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',packet,re.S))
assert [m.group(3) for m in matches]==labels
summaries={
labels[0]:'Raw interval exponents compare on total spaces but need not have correct strict fibres. Pulling back the Kan replacement path object restores fibrant endpoint paths.',
labels[1]:'A four-object circle detects every integer degree on a six-object sphere by increasing word length, refuting the conjectural fixed-circle bound.',
labels[2]:'After subdividing the sphere once, the same strict circle sees only zero; subdividing the test in turn restores the degree-one class.',
labels[3]:'The subdivision colimit of natural-transformation components gives homotopy classes for arbitrary small targets, including the whole-subposet relative condition.',
labels[4]:'The canonical categorical boundary quotient is a sphere for grids of length at least two; an unbounded divisibility chain detects the full homotopy group.'}
newprinted=[]
for n,m in enumerate(matches,238):
    kind,title,label,body=m.groups()
    row=dict.fromkeys(fields,'')
    row.update(row_id='B-PRINTED-C3-VII-'+str(n),source='printed statement',
        source_id=label,kind=kind,statement=body.strip().replace('\n',r'\n'),
        place=f'Chapter 4, 4.{n}',printed_label=label,status='proved',
        checks='Historical checks in records/C2_VII_LOOPS; fresh targeted source review in C3_VII_SOURCE_REVIEW; coordinator review and finite rerun in C3_VII_REVIEW. The two approximation theorems have a separately sealed statement-only derivation and exposed comparison in C3_VII_INDEPENDENT. Exact scopes are in CHECK_EVENTS.tsv.',
        credited_to='Human inputs and Grothendieck source questions are recorded at exact loci in PROVENANCE.tsv. Inherited reconstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, right43 and coordinator. '+ATTR+': renewed checks, full-boundary comma repair and explicit grid group operation. No priority claim.',
        reason=summaries[label],
        processing_state='mathematical scope recorded; matching production required',
        source_title=title,printed_components=label)
    assert row['row_id'] not in byid
    inventory.append(row);newprinted.append(row)

tables={};normalizations=[]
allowed={'rests_on','question','completes','uses','idea','new'}
for name in ('CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS'):
    f,rs=read(B/(name+'.tsv'));nf,ns=read(P/(name+'_candidate.tsv'))
    assert f==nf,name
    additions=[]
    for old in ns:
        row=old.copy()
        if name=='PROVENANCE':
            if row['role']=='context':
                role='question' if 'sec:vii-probes' in row['statement'] else 'uses'
                normalizations.append(dict(statement=row['statement'],old='context',new=role))
                row['role']=role
                row['new_and_whose']+=' The historical context role is preserved in the immutable candidate; the live row states its precise use or question.'
            if 'ChacholskiScherer2001' in row['sources']:
                row['new_and_whose']+=' This records the valid human input used in the preserved historical tagged-span route. The current repaired proof instead uses a direct full-boundary cone and Quillen A; it does not use or endorse the old smaller-comma identification.'
                row['read']+=' The route change is checked in C3_VII_INDEPENDENT/COMPARATIVE_VERDICT.md.'
            if 'QuillenLinear33' in row['sources']:
                row['locators']='Definition 1.1.4, current 162-page retype p. 19; inherited p. 18 is retained only for its separately hashed 142-page historical version.'
                row['read']+=' Current version independently checked in records/C3_VII_SOURCE_REVIEW/PRINTED_TEXT_CORRECTIONS.tsv.'
            assert row['role'] in allowed
            assert not re.search(r'GPT|OpenAI|Claude|ChatGPT',row['names']+' '+row['sources']+' '+row['locators'])
        if row not in rs and row not in additions:additions.append(row)
    tables[name]=(f,rs,additions)

sf,findings=read(B/'SOURCE_FINDINGS.tsv');nf,newfindings=read(S/'SOURCE_FINDINGS.tsv')
assert sf==nf and len(newfindings)==11
assert not ({r['finding_id'] for r in findings}&{r['finding_id'] for r in newfindings})
appendix=(S/'SOURCE_FINDINGS_APPENDIX.tex').read_text()
for row in newfindings:
    for k,v in row.items():assert '\\SourceFindingField{'+k+'}{'+v+'}' in appendix,(row['finding_id'],k)
    ident=row['finding_id'];appendix=appendix.replace('\\subsection*{'+ident+'}','\\subsection*{'+ident+'}\\label{'+ident+'}')
appendix=appendix.replace(r'\section{Source findings from the targeted Chapter VII review}',r'\section*{Source findings from the targeted Chapter VII review}')

decisions={
labels[0]:'r|The diagonal comparison is separated from strict endpoint fibres. Kan replacement repairs the path object. The source asks for this comparison and does not assert raw endpoint fibrancy.',
labels[1]:'r|The fixed four-object circle realizes every degree by longer words on the six-object sphere. The source bound is a conjectural proposal, not a purported established theorem.',
labels[2]:'o|The inherited finite sphere and face-order comparison separate strict test invariance from homotopy invariance. The union construction and prior AI contributions are explicitly credited.',
labels[3]:'r|Kan subdivision and extension give finite factorization; the relative graph-switch proof supplies the whole-subposet natural-transformation comparison for arbitrary small targets. May proves the finite-poset-target surjectivity case.',
labels[4]:'r|Grothendieck proposes the actual categorical quotient grids with the lower bound. The full-boundary cone and actual canonical-map factorization repair the inherited AI comma error; relative carriers detect every homotopy class.'}
statusp=B/'code/build_statement_status.py';status=statusp.read_text()
assert all('\n'+k+'|' not in status for k in labels)
assert status.count('\n"""\n\ndef read(path):')==1
status=status.replace('\n"""\n\ndef read(path):','\n'+'\n'.join(k+'|'+v for k,v in decisions.items())+'\n"""\n\ndef read(path):')

bib=(B/'TOME_references.bib').read_text();extra=(P/'sources.bib').read_text()
assert not re.search(r'@\w+\s*\{\s*MayVIIProbes\s*,',bib)
lf,lit=read(B/'LITERATURE.tsv');assert not any(x['key']=='MayVIIProbes' for x in lit)
lit.append(dict(key='MayVIIProbes',access_tier='a',source='TOME_references.bib',
    reading_record='Fresh primary PDF hash matches inherited receipt; records/C3_VII_SOURCE_REVIEW/SOURCE_RECEIPTS.tsv and HUMAN_SOURCE_COVERAGE.tsv.',
    scope='Definition 8.2, Proposition 8.3 and Theorem 8.4, p. 11; finite-poset-target surjectivity only.',
    identifier='https://www.math.uchicago.edu/~may/MISC/SimpCxes.pdf',
    authors='J. Peter May',title='Finite spaces and simplicial complexes',
    date='2008',used_in='chapters/path_localization.tex',
    how_used='Nearest finite-poset approximation result; does not by itself prove the relative arbitrary-category-target bijection.'))

master=(B/'TOME.tex').read_text()
intro=r'''
\noindent\textit{Grothendieck's path tests and Kan subdivision.}
A fixed four-object circle can realize every degree in the eventual
loop model, while the same strict test loses those degrees after
subdividing its target (\ref{prop:vii-sphere-degrees} and
\ref{ce:vii-restricted-sphere}, pp.~\pageref{prop:vii-sphere-degrees}--%
\pageref{ce:vii-restricted-sphere}). Subdividing the test recovers
ordinary and relative homotopy classes for every small category target
(\ref{thm:vii-subdivision}, p.~\pageref{thm:vii-subdivision}).
The actual quotient grids detect the full homotopy groups
(\ref{thm:vii-cubes}, p.~\pageref{thm:vii-cubes}).
The raw interval's total-space comparison is separated from
its strict fibres (\ref{prop:vii-raw-paths}, p.~\pageref{prop:vii-raw-paths}).

'''
assert master.count('\\tableofcontents')==1
master=master.replace('\\tableofcontents',intro+'\\tableofcontents')

# Every prepared selection passed; now perform the guarded admission.
write(B/'INVENTORY.tsv',fields,inventory)
counts={}
for name,(f,rs,additions) in tables.items():
    counts[name]=len(additions);rs+=additions
    if name=='CHECK_EVENTS':
        _,events=read(S/'CHECK_EVENTS_candidate.tsv')
        for row in events:
            row=row.copy();row['outcome']=row['type']+'. '+row['outcome']
            row['type']='targeted proof check';rs.append(row)
        _,source_events=read(S/'REVIEW_CHECK_EVENTS.tsv')
        for row in source_events:
            rs.append(dict(statement_id=row['event_id'],date=row['recorded_utc'],who=row['attribution']+'; source_findings',type='targeted proof check',outcome=row['event_type']+'. '+row['scope']+' Timestamp scope: '+row['timestamp_scope'],original_statement_id=row['event_id']))
        for label in labels:
            rs.append(dict(statement_id=label,date=NOW,who=ATTR+'; coordinator',type='targeted proof check',outcome='Admitted after full candidate/historical comparison, qualified source audit and finite controls. For the approximation results the separate first derivation and final comparison are preserved. The cube proof now uses the checked full-boundary cone; a finite comma control detects the old omission. No human expert review. See records/C3_VII_REVIEW/ADMISSION.json.',original_statement_id=label))
        rs.append(dict(statement_id='thm:vii-cubes',date='2026-12-12T06:36:56.044344+00:00',who=ATTR+'; intersection_independent',type='independent re-proof',outcome='Complete first derivation, SHA256 7673f0b1a42ae166daf4805a22445f3422ef53b79fe4192b7f25f79c1264a4a6; before VII project-proof and new primary-source exposure. The canonical quotient map, relative grid carriers and both colimit directions are proved. Later comparison and explicit group-law elaboration separately recorded.',original_statement_id='B-04161; B-04305'))
        rs.append(dict(statement_id='thm:vii-cubes',date='2026-12-12T06:46:21.722400+00:00',who=ATTR+'; intersection_independent',type='computation or formal certificate',outcome=r'For \(n=2,k=1\), the actual tagged-span comma has \(7\) objects and \(14\) arrows; the asserted smaller one has \(5\) and \(10\). Exact independently written enumeration in C3_VII_INDEPENDENT/COMMA_DEFECT_CHECK.json. This tests the omitted objects; it is not a proof-assistant certificate.',original_statement_id='B-04161; B-04305'))
    if name=='PROVENANCE':
        for label in labels:
            rs.append(dict(statement='Chapter 4 ['+label+']',role='new',names='',sources='',locators='',
                new_and_whose='Inherited authored reconstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, right43 and coordinator, with earlier supplied AI work credited in the text. '+ATTR+': renewed source/proof checks, independent relative approximation reproof and full-boundary comma repair, plus explicit grid group operation. No priority claim.',
                read='records/C2_VII_LOOPS; C3_VII_SOURCE_REVIEW; C3_VII_INDEPENDENT/COMPARATIVE_VERDICT.md',
                checked_by=ATTR+'; source_findings and intersection_independent at their stated scopes',checked_at=NOW))
        rs.append(dict(statement="Section: Grothendieck's path tests and Kan subdivision",role='new',names='',sources='',locators='',
            new_and_whose=ATTR+': assembly of qualified source decisions and the checked repaired section; inherited AI proofs and all human inputs remain separately credited.',
            read='records/C3_VII_REVIEW/COORDINATOR_REVIEW.md and ADMISSION.json',
            checked_by=ATTR+'; source_findings and intersection_independent at their stated scopes',checked_at=NOW))
    write(B/(name+'.tsv'),f,rs)

write(B/'SOURCE_FINDINGS.tsv',sf,findings+newfindings)
textwrite(B/'SOURCE_FINDINGS_APPENDIX.tex',(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n'+appendix)
textwrite(B/'chapters/path_localization.tex',coretex)
textwrite(B/'TOME.tex',master)
textwrite(statusp,status)
textwrite(B/'TOME_references.bib',bib+'\n'+extra)
write(B/'LITERATURE.tsv',lf,lit)
(R/'OLD_COMMA_PARAGRAPH.tex').write_text(oldcomma)
(R/'INVENTORY_ADMISSION_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
receipt=dict(at_utc=NOW,source_rows=[r['row_id'] for r in candidates],
    source_decisions_added=len(candidates),printed_labels=labels,
    numbered_results_added=5,number_range='4.238--4.242',
    source_findings_added=[r['finding_id'] for r in newfindings],
    historical_registry_rows_added=counts,
    provenance_role_normalizations=normalizations,
    inherited_proof_defect='The literal incoming-comma identification omitted boundary objects. The full-boundary cone proof replaces it and proves the canonical quotient comparison.',
    scope='Qualified exact source statements; source questions and withdrawn attempts are not reclassified as retained false assertions. No human expert review.',
    pdf_state='Fresh matching production required.')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
