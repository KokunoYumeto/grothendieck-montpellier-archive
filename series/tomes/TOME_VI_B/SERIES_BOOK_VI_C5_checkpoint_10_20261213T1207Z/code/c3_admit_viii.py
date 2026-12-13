#!/usr/bin/env python3
"""Guarded admission of Chapter 47 and its exact source findings."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil
B=Path(__file__).resolve().parents[1]
P=B/'records/C2_VII_GROUP'
S=B/'records/C3_VIII_SOURCE_REVIEW'
R=B/'records/C3_VIII_COORD'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
NOW=datetime.now(timezone.utc).isoformat()
assert not (R/'ADMISSION.json').exists()
assert (R/'COMPARISON.md').exists()
first=B/'records/C3_VIII_INDEPENDENT/FIRST_DERIVATION.tex'
assert hashlib.sha256(first.read_bytes()).hexdigest()=='d6be715eea970bcd10c55c0a47158f3bcb5f032dd477fa265bc1158f47349635'

def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f,delimiter='\t'); rows=list(z)
        assert all(None not in r and None not in r.values() for r in rows),p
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

# Prepare and validate the full inventory change before mutating it.
fields,inventory=read(B/'INVENTORY.tsv')
_,candidates=read(P/'INVENTORY_candidate.tsv')
_,patches=read(S/'INVENTORY_GUARDED_PATCH_candidate.tsv')
_,printed=read(P/'PRINTED_candidate.tsv')
assert len(candidates)==len(patches)==14 and len(printed)==9
byid={r['row_id']:r for r in inventory}
patchbyid={r['row_id']:r for r in patches}
before=[]
for candidate in candidates:
    old=byid[candidate['row_id']]
    assert not old['status'],old['row_id']
    assert all(old[k]==candidate[k] for k in ('source','source_id','kind','source_title'))
    change=patchbyid[candidate['row_id']]
    assert all(candidate[k]==change[k] for k in ('row_id','source_id','printed_label'))
    new=candidate.copy()
    for k in ('status','statement','reason'):new[k]=change['proposed_'+k]
    new['checks']+=' C3 targeted source/proof review: records/C3_VIII_SOURCE_REVIEW. Coordinator review and separate statement-only reproof of the section and second-homotopy criterion: records/C3_VIII_COORD and records/C3_VIII_INDEPENDENT. Earlier exposures remain explicit.'
    new['processing_state']='Admitted in C3 at the qualified printed scope; no human expert review recorded.'
    inventory[inventory.index(old)]=new
    before.append(dict(old=old,new=new))
for r in printed:
    assert r['row_id'] not in byid
    r=r.copy()
    r['checks']+=' C3 targeted source and proof checks; prop:viii-pointed and ce:viii-triangle have a separately sealed statement-only reproof. See records/C3_VIII_COORD/COMPARISON.md and records/C3_VIII_SOURCE_REVIEW/REVIEW.tex.'
    inventory.append(r)
labels={r['printed_label'] for r in printed}

tables={}
role_changes=[]
for name in ('CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS'):
    f,rs=read(B/(name+'.tsv'));nf,ns=read(P/(name+'_candidate.tsv'))
    assert f==nf,name
    additions=[]
    for r in ns:
        r=r.copy()
        if name=='PROVENANCE' and r['role']=='corrects':
            role_changes.append(dict(statement=r['statement'],old='corrects',new='uses'))
            r['role']='uses'
            r['new_and_whose']+=' The cited source assertion is examined here as the object of the correction, not used as a valid premise. The historical candidate role is preserved in its original record.'
        if r not in rs and r not in additions:additions.append(r)
    if name=='PROVENANCE':assert all(not re.search(r'GPT|OpenAI|Claude|ChatGPT',r['names']+' '+r['sources']) for r in additions)
    tables[name]=(f,rs,additions)

sf,findings=read(B/'SOURCE_FINDINGS.tsv');nf,newfindings=read(S/'SOURCE_FINDINGS.tsv')
assert sf==nf and len(newfindings)==10
assert not ({r['finding_id'] for r in findings}&{r['finding_id'] for r in newfindings})
newappendix=(S/'SOURCE_FINDINGS_APPENDIX.tex').read_text()
for r in newfindings:
    for key,value in r.items():assert '\\SourceFindingField{'+key+'}{'+value+'}' in newappendix,(r['finding_id'],key)
    ident=r['finding_id']
    newappendix=newappendix.replace('\\subsection*{'+ident+'}', '\\subsection*{'+ident+'}\\label{'+ident+'}')
newappendix=newappendix.replace('\\section{Source findings from the targeted Chapter VIII review}', '\\section*{Source findings from the targeted Chapter VIII review}')
oldappendix=(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()
oldappendix=oldappendix.replace('The following register records three atomic findings from two inherited candidates.','This first group records three atomic findings from two inherited candidates.')

chapter=(P/'groupoids.tex').read_text()
chapter=chapter.replace('\\chapter{When do groupoids descend?}',"\\chapter{Grothendieck's groupoid descent and the degree-two obstruction}")
methods=r'''The methods are cartesian factorization and fibrewise comparison from
SGA~1, Quillen's fundamental-groupoid presentation, Maltsiniotis's strict
base-change comparison, and the central cocycle with Hurewicz and universal
coefficients; their precise uses and locators are given below.

'''
chapter=chapter.replace('How much of a path survives in a relative \\(1\\)-type?',methods+'How much of a path survives in a relative \\(1\\)-type?')
chapter=chapter.replace('% Historical passage on loops goes here.','')
anchor='\\begin{theorem}[Change of base with the defining cell]'
addition=r'''For the canonical strict square, compare Maltsiniotis
\cite[Proposition~3.2.29, pp.~171--172]{Maltsiniotis2020}.
His covariant convention becomes the present contravariant one on
opposing the bases. The specified comparison cell remains part of
the square. The two index slips in the provisional proof are
\(A/B\) for \(A/b\), and \(B/b'\) for \(B'/b'\);
the corrected indices are fixed by their displayed pullbacks
(findings \ref{C3-SF-MALT20-001} and \ref{C3-SF-MALT20-002}).

'''
assert chapter.count(anchor)==1
chapter=chapter.replace(anchor,addition+anchor)
anchor="The earlier project commentary on VIII, pp.~6--7, applies\n"
qualification=r'''This is a counterexample to the reading that retains the underlying
strict pullback and chooses the invertible cell independently.
It does not refute the theorem when the specified cell exhibits a
pseudopullback. The source wording and the two readings are recorded
separately in finding \ref{C3-SF-VIII-004}.

'''
assert chapter.count(anchor)==1
chapter=chapter.replace(anchor,qualification+anchor)
anchor='\\section{Which cell gives change of base?}'
source_note=r'''The three source-level corrections in this construction concern the
unit comma \(f(s)\backslash_TG\), the inverse image \(H\times_T S\),
and the verification of the full Hom-groupoid equivalence. The second
was already corrected by the editors, and the source openly leaves the
last verification unfinished. Findings \ref{C3-SF-VIII-001},
\ref{C3-SF-VIII-002} and \ref{C3-SF-VIII-003} distinguish these cases.

'''
chapter=chapter.replace(anchor,source_note+anchor)
chapter=chapter.replace('The margin on scan~440, printed as note~2 on p.~7 of the\nedition, is repaired', 'The margin on scan~440, printed as note~2 on p.~7 of the\nedition (finding~\\ref{C3-SF-VIII-005}), is repaired')
chapter=chapter.replace('degree-two condition on \\(f^*\\). The underlying \\(f\\)', 'degree-two condition on \\(f^*\\) (finding~\\ref{C3-SF-VIII-006}). The underlying \\(f\\)')
chapter+=r'''
Findings \ref{C3-SF-VIII-007} and \ref{C3-SF-VIII-008} record the
two false transport-only assertions separately from the valid coherent
descent theorem. The componentwise section criterion and its universal
\(\pi_2\) boundary have been rederived from the statements in a separate
check by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
\texttt{SERIES\_BOOK\_VI\_C3}, \texttt{TOME\_VI\_B}.
That check also reconstructed the finite twisted category before comparison.
The earlier proof and source credits remain those stated above.
'''
assert '\\label{chap:viii-groupoids}' not in ''.join(p.read_text() for p in (B/'chapters').glob('*.tex'))

master=(B/'TOME.tex').read_text()
assert master.count('\\input{chapters/46_exactness}')==1
master=master.replace('\\input{chapters/46_exactness}','\\input{chapters/46_exactness}\n\\input{chapters/47_groupoids}')
intro=r'''
\noindent\textit{Grothendieck's groupoid descent and its obstruction.}
The full Hom-groupoid biadjunction and its canonical change of base are
established at \ref{prop:viii-integration} and \ref{thm:viii-change}
(pp.~\pageref{prop:viii-integration}--\pageref{thm:viii-change}).
Two-sided factorizations detect all three degrees of faithfulness
(\ref{thm:viii-degrees}, p.~\pageref{thm:viii-degrees}).
Coherent constancy on strict fibres characterizes descent
(\ref{thm:viii-descent}, p.~\pageref{thm:viii-descent}).
Over a simply connected base, sections in every component give exactly
constancy, and universal constancy is equivalent to vanishing of the
second homotopy group (\ref{prop:viii-pointed},
p.~\pageref{prop:viii-pointed}). The six-object example has identity
transports and a nonzero central cocycle
(\ref{ce:viii-triangle}, p.~\pageref{ce:viii-triangle}).

'''
assert master.count('\\tableofcontents')==1
master=master.replace('\\tableofcontents',intro+'\\tableofcontents')

decisions={
'prop:viii-integration':'r|Grothendieck gives the relative comma construction and adjunction data. The full Hom-groupoid proof supplies the omitted verification; its inherited project completion is credited.',
'thm:viii-change':'r|Canonical strict base change is covered by Maltsiniotis after opposition. The combined statement retains the actual defining comparison and adds the verified iso-comma passage.',
'ce:viii-cell':'o|The regular two-sheeted covering refutes only an independently specified cell on an underlying strict pullback. No unqualified source refutation is claimed.',
'thm:viii-degrees':'o|The combined three-level factorization criterion is already in the supplied project commentary. The direct arbitrary-coefficient counit proof and its cofree necessity test are checked here.',
'cor:viii-hypotheses':'k|Grothendieck states the two lift/asphericity sufficient conditions; the proof keeps their correct orientations and connectivity degrees.',
'ce:viii-sections':'r|The unchanged-base sections test in the margin fails on the final-endpoint inclusion. Allowing changed bases restores the all-Hom test.',
'thm:viii-descent':'k|The coherent strict-fibre constancy condition is Grothendieck\'s essential-image assertion. The proof uses left extension for smooth maps and right extension for proper maps.',
'prop:viii-pointed':'o|The componentwise section and universal second-homotopy criteria are categorical reconstructions with Hurewicz and universal coefficients. A close topological analogue is credited to Polesello and Waschkies; no priority claim.',
'ce:viii-triangle':'r|The inherited finite central-cocycle example refutes transport-only constancy and descent. A fresh statement-only derivation and independent finite controls confirm the exact witness.'}
statusp=B/'code/build_statement_status.py';statust=statusp.read_text()
assert all(('\n'+k+'|') not in statust for k in labels)
assert statust.count('\n"""\n\ndef read(path):')==1
statust=statust.replace('\n"""\n\ndef read(path):','\n'+'\n'.join(k+'|'+v for k,v in decisions.items())+'\n"""\n\ndef read(path):')

bib=(B/'TOME_references.bib').read_text();extra=(P/'extra.bib').read_text()
keys=re.findall(r'@\w+\s*\{\s*([^,]+),',extra)
assert set(keys)=={'DerVIIIgroup','HollanderVIII','HigherMonodromyVIII'}
assert all(not re.search(r'@\w+\s*\{\s*'+re.escape(k)+r'\s*,',bib) for k in keys)
lf,lit=read(B/'LITERATURE.tsv')
assert not ({r['key'] for r in lit}&set(keys))
meta={
'DerVIIIgroup':('Alexandre Grothendieck','Les Dérivateurs, chapitre VIII','2002','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChVIII-567.pdf','Edition pp. 1–8; manuscript pp. 1–9, Montpellier 157-2 PDF leaves 434–442.'),
'HollanderVIII':('Sharon Hollander','A Homotopy Theory for Stacks','2007','https://arxiv.org/pdf/math/0110247v2','Theorems 2.1 and 2.6 pp. 5–6; Lemma 3.3 and Propositions 3.4–3.5 pp. 9–10.'),
'HigherMonodromyVIII':('Pietro Polesello; Ingo Waschkies','Higher Monodromy','2004','https://arxiv.org/pdf/math/0407507v1','Corollary 2.2.4 and Theorem 2.2.5 pp. 26–27; Proposition 2.3.6, Lemma 2.3.7 and Corollary 2.3.8 pp. 33–34.')}
for key,(authors,title,date,url,scope) in meta.items():
    lit.append(dict(key=key,access_tier='a',source='TOME_references.bib',reading_record='records/C3_VIII_SOURCE_REVIEW/SOURCE_RECEIPTS.tsv and HUMAN_SOURCE_COVERAGE.tsv; fresh source hashes match historical receipts.',scope=scope,identifier=url,authors=authors,title=title,date=date,used_in='chapters/47_groupoids.tex',how_used='Exact theorem coverage and limitations recorded in HUMAN_SOURCE_COVERAGE.tsv. Human input is not conflated with the full categorical reconstruction.'))

# All guarded selections passed; apply the prepared changes.
write(B/'INVENTORY.tsv',fields,inventory)
counts={}
for name,(f,rs,additions) in tables.items():
    counts[name]=len(additions);rs+=additions
    if name=='CHECK_EVENTS':
        _,extraevents=read(S/'CHECK_EVENTS_candidate.tsv');rs+=extraevents
        for label in sorted(labels):
            rs.append(dict(statement_id=label,date=NOW,who=ATTR+'; coordinator',type='targeted proof check',outcome='Read the full printed argument and historical first derivations, including the pre-comparison correction of left/right extension orientation. Source-status distinctions and source findings independently checked by source_findings; see records/C3_VIII_COORD and C3_VIII_SOURCE_REVIEW. This is exposed comparison.',original_statement_id=label))
        for label in ('prop:viii-pointed','ce:viii-triangle'):
            rs.append(dict(statement_id=label,date='2026-12-12T06:16:58.102173+00:00',who=ATTR+'; intersection_independent',type='independent re-proof',outcome='Complete statement-only derivation before project-proof and new primary-source exposure, SHA256 d6be715eea970bcd10c55c0a47158f3bcb5f032dd477fa265bc1158f47349635. Exact conventions, empty case, central cocycle, Hurewicz/UCT converse, and finite witness proved. Subsequent comparison/source reads separately logged.',original_statement_id=label))
        rs.append(dict(statement_id='ce:viii-triangle',date='2026-12-12T06:15:56.704056+00:00',who=ATTR+'; coordinator',type='computation or formal certificate',outcome='Independently written finite checker: all 528 associativity triples, 72 identities and 152 individual cartesian cases pass; exhaustive 4096 normalized sections give 0 for the twist and 32 for the zero control. records/C3_VIII_COORD/FINITE_GROUPoid_CONTROL.json. Exact computation, not a proof-assistant certificate.',original_statement_id='ce:viii-triangle'))
    if name=='PROVENANCE':
        for label in sorted(labels):
            rs.append(dict(statement='Chapter 47 ['+label+']',role='new',names='',sources='',locators='',new_and_whose='Authored reconstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, coherent37 and coordinator, with the supplied earlier project results credited separately. '+ATTR+': renewed checking and the separately sealed section/second-homotopy reproof at its recorded scope. No historical priority claim.',read='records/C2_VII_GROUP/COMPARISON.md; records/C3_VIII_SOURCE_REVIEW; records/C3_VIII_INDEPENDENT/EXPOSURE_AND_COMPARISON.md',checked_by=ATTR,checked_at=NOW))
        rs.append(dict(statement='Chapter 47 canonical base change [thm:viii-change]',role='uses',names='Georges Maltsiniotis',sources='La théorie de l’homotopie de Grothendieck, enlarged provisional text of March 2020',locators='Proposition 3.2.29, pp. 171–172; paragraph 3.2.35, p. 177.',new_and_whose='Canonical covariant comparison is the human result. Opposing bases gives the contravariant convention; the defining-cell pseudopullback passage is the separate categorical argument. The two source index slips are recorded without changing the theorem.',read='Fresh author PDF, exact version/hash and visible pages in records/C3_VIII_SOURCE_REVIEW.',checked_by=ATTR+'; source_findings',checked_at=NOW))
    write(B/(name+'.tsv'),f,rs)
write(B/'SOURCE_FINDINGS.tsv',sf,findings+newfindings)
textwrite(B/'SOURCE_FINDINGS_APPENDIX.tex',oldappendix+'\n'+newappendix)
textwrite(B/'chapters/47_groupoids.tex',chapter)
textwrite(B/'TOME.tex',master)
textwrite(statusp,statust)
textwrite(B/'TOME_references.bib',bib+'\n'+extra)
write(B/'LITERATURE.tsv',lf,lit)
(R/'INVENTORY_ADMISSION_DIFF.json').write_text(json.dumps(before,indent=2)+'\n')
receipt=dict(at_utc=NOW,source_rows=[r['row_id'] for r in candidates],source_decisions_added=14,printed_labels=sorted(labels),numbered_results_added=9,chapter=47,source_findings_added=[r['finding_id'] for r in newfindings],historical_registry_rows_added=counts,provenance_role_normalizations=role_changes,scope='Qualified exact statements; original source claims remain separately identified. No human expert review.',pdf_state='Fresh matching production required.')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
