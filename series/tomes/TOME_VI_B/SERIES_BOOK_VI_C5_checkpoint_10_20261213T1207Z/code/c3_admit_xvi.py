#!/usr/bin/env python3
"""One-time, asserted recovery of the reviewed XVI packet over verified CP10.

No CP11 restoration or independent verification is inferred from this merge.
The net packet is deliberately excluded. Historical checks retain their dates.
"""
from pathlib import Path
import csv, hashlib, json, re, shutil, zipfile
from datetime import datetime, timezone

B = Path(__file__).resolve().parents[1]
ROOT = B.parents[1]
STAGE = ROOT / 'candidate_cp11/TOME_VI_B'
DELTA = ROOT / 'restore_discovery/cp11_delta'
REC = B / 'records/C3_RECOVERY'
NOW = datetime.now(timezone.utc).isoformat()
ATTR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
assert not (REC / 'XVI_ADMISSION.json').exists(), 'One-time asserted migration.'

def read(p):
    with p.open(newline='') as f:
        q = csv.DictReader(f, delimiter='\t')
        return q.fieldnames, list(q)

def write(p, fields, rows):
    with p.open('w', newline='') as f:
        q = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        q.writeheader(); q.writerows(rows)

def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def backup(p):
    if p.exists():
        q = REC / 'cp10_before_xvi' / p.relative_to(B)
        q.parent.mkdir(parents=True, exist_ok=True)
        if not q.exists(): shutil.copy2(p, q)

def put(relative, data):
    p = B / relative
    backup(p); p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)

def is_net(r):
    keys = ('statement_id', 'printed_label', 'label', 'statement')
    return any(re.search(r'(?:thm|lem|prop|sec|par):net[-\]]', r.get(k,'')) for k in keys)

changes = json.loads((DELTA / 'INVENTORY_CHANGES.json').read_text())
admitted = [x for x in changes if x['row_id'] != 'B-02297' and not is_net(x['new'])]
fields, inventory = read(B / 'INVENTORY.tsv')
lookup = {r['row_id']: i for i,r in enumerate(inventory)}
for x in admitted:
    new = x['new'].copy()
    new['checks'] += ' C3 targeted recovery review and fresh controls: records/C3_RECOVERY/XVI_REVIEW.md and controls/RUN.json; historical checks remain separately identified.'
    if x['change'] == 'changed':
        assert inventory[lookup[x['row_id']]] == x['old'], x['row_id']
        inventory[lookup[x['row_id']]] = new
    else:
        assert x['row_id'] not in lookup
        inventory.append(new)
backup(B / 'INVENTORY.tsv'); write(B / 'INVENTORY.tsv', fields, inventory)

appended = {}
for name in ('CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS'):
    fields, old = read(B / (name+'.tsv'))
    nf, new = read(STAGE / (name+'.tsv'))
    assert fields == nf and new[:len(old)] == old, name
    suffix = [r for r in new[len(old):] if not is_net(r)]
    backup(B / (name+'.tsv')); write(B / (name+'.tsv'), fields, old+suffix)
    appended[name] = len(suffix)

# Bibliographic reading records can document a pending proof. They do not
# adjudicate that proof. Preserve all exact human-source metadata changes.
put('LITERATURE.tsv', (STAGE / 'LITERATURE.tsv').read_bytes())
put('TOME_references.bib', (STAGE / 'TOME_references.bib').read_bytes())
fields, links = read(B / 'LIBRARY_LINKS.tsv')
nf, later_links = read(STAGE / 'LIBRARY_LINKS.tsv')
assert fields == nf
seen = {r['eid'] for r in links}
for row in later_links:
    if row['eid'] not in seen:
        row = row.copy(); row['page'] = 'pending current C3 build'
        links.append(row); seen.add(row['eid'])
backup(B / 'LIBRARY_LINKS.tsv'); write(B / 'LIBRARY_LINKS.tsv',fields,links)

for name in ('reachability','33_slices','weak_localizers','pushout_recovery','weights_excision','46_exactness'):
    put('chapters/'+name+'.tex', (STAGE/'chapters'/(name+'.tex')).read_bytes())

master = (STAGE/'TOME.tex').read_text()
start = master.index("Two of the transporters in Grothendieck's Chapter II\n")
end = master.index('For a fundamental localizer an individual right extension\n',start)
master = master[:start] + master[end:]
master = master.replace('11 December 2026','12 December 2026')
master = master.replace('\\backmatter\n', '\\backmatter\n\\chapter*{Findings in published sources}\n\\addcontentsline{toc}{chapter}{Findings in published sources}\n\\input{SOURCE_FINDINGS_APPENDIX}\n\n', 1)
put('TOME.tex', master.encode())

# Retain original later evidence, including pending work, without sources or
# historical production images. These are records, not automatically admissions.
groups = ('C2_NET','C2_NET_COORD','C2_XVI_SIMPLE','C2_XVI_OPEN','C2_XVI_INTER','C2_XVI_INTERSECTION','C2_XVI_SIZE','C2_XVI_END')
for group in groups:
    for p in (STAGE/'records'/group).rglob('*'):
        if p.is_file():
            rel=p.relative_to(STAGE)
            if not (B/rel).exists() or digest(p)!=digest(B/rel): put(rel,p.read_bytes())
with zipfile.ZipFile(ROOT/'restore_downloads/SERIES_BOOK_VI_C2_checkpoint_11.zip') as z:
    code_name = next(n for n in z.namelist() if n.endswith('/TOME_VI_B/code/build_statement_status.py'))
    prefix = code_name[:-len('code/build_statement_status.py')]
    for n in z.namelist():
        if not n.startswith(prefix+'records/') or n.endswith('/'):
            continue
        rel=Path(n).relative_to(prefix)
        if rel.parts[1].startswith('C2_production') or (B/rel).exists():
            continue
        if rel.suffix.lower() in ('.pdf','.png','.jpg','.jpeg'): continue
        put(rel,z.read(n))
    code = z.read(code_name).decode()
    code = '\n'.join(x for x in code.split('\n') if not re.match(r'(thm|lem|prop):net-',x))
    code = code.replace('Take the sign action on a dyadic group with two poles. The semidirect group comparison, the section cofibre and a strict untwisting isolate the obstruction at a single vertex. Current proof by coherent37 and independent telescope version after statement disclosure by the coordinator. See FIRST.md and ../C2_XVI_INTERSECTION/COORDINATOR_FIRST.md. No earlier answer to this pair found in the bounded comparison.',
        'The C3 finite reflection construction replaces the dyadic proof in the text. Two statement-only same-model derivations, explicit finite comma categories, a rational homology detector and strict untwisting verify the obstruction. The inherited dyadic proof remains in the recovery records. No priority claim.')
    put('code/build_statement_status.py', code.encode())

# Replace the inherited intersection proof by its independently derived finite
# proof. The statement and its printed number are unchanged.
p=B/'chapters/46_exactness.tex'; chapter=p.read_text()
label=chapter.index('\\label{thm:xvi-intersection}')
a=chapter.index('\\begin{proof}',label); e=chapter.index('\\end{proof}',a)+len('\\end{proof}')
comp=(B/'records/C3_INTERSECTION_INDEPENDENT/FINITE_WITNESS_COMPANION.tex').read_text()
proof=comp[comp.index('\\begin{proof}'):comp.index('\\end{proof}')+len('\\end{proof}')]
proof=proof.replace('C3Quillen1973','Quillen1973').replace('C3Cisinski2006','Cisinski2006')
proof=proof.replace('the supplied localizer axioms','the fundamental-localizer axioms')
chapter=chapter[:a]+proof+chapter[e:]
old='''The construction is a calculation for this volume by
GPT-6 Astra (OpenAI), ChatGPT Pro mode. Two derivations after
the pair of localizers was fixed used the same sign module.
One used a telescope of doubling maps on a sphere. The proof
above uses the two cones of Corollary~\\ref{cor:po35-range}
on a group nerve and computes the strict pullback directly.
Compare the use of homology after base change in
Section~\\ref{sec:xv-right}.'''
new=r'''Cisinski's earlier nonproper intersection uses \(W_n\)
and the rational-homology localizer; that second factor is itself
nonproper \cite[\S9.4.4 and Proposition~9.4.6,
pp.~373--374]{Cisinski2006}. The pair above has two proper factors.
This comparison makes no claim of priority.

The finite reflection construction and its comma proof are calculations
for this volume by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
\texttt{SERIES\_BOOK\_VI\_C3}, \texttt{TOME\_VI\_B}.
Two separate instances derived the finite proof from statements alone,
before comparison. The four-object crown was a subsequent refinement
of the first construction and was supplied in the second worker's statement.
The earlier dyadic suspension proof is preserved in the records.
Its strict-untwisting and retract mechanism is the same; the finite
comma calculation replaces its semidirect-product homology calculation.'''
assert old in chapter
chapter=chapter.replace(old,new)
chapter=chapter.replace('A sign action on a suspension gives two proper localizers', 'A finite reflection action gives two proper localizers')
chapter=chapter.replace('The cyclic action on a suspension removes a homology\nclass in the total category.', 'The orbit comparison on a finite suspension makes its\ntotal category aspherical for the selected localizer.')
p.write_text(chapter)

# The source findings keep exactly the reviewed TSV field contents.
sf=B/'records/C3_SOURCE_FINDINGS'
put('SOURCE_FINDINGS.tsv',(sf/'SOURCE_FINDINGS.tsv').read_bytes())
appendix=(sf/'SOURCE_FINDINGS_APPENDIX.tex').read_text()
for ident in ('C3-SF-DK-001','C3-SF-DK-002','C3-SF-CIS-001'):
    appendix=appendix.replace('\\subsection*{'+ident+'}', '\\subsection*{'+ident+'}\\label{'+ident+'}')
put('SOURCE_FINDINGS_APPENDIX.tex',appendix.encode())
fields,events=read(B/'CHECK_EVENTS.tsv')
_,sf_events=read(sf/'CHECK_EVENTS_candidate.tsv')
events.extend(sf_events)
labels=sorted({x['new']['printed_label'] for x in admitted})
for label in labels:
    events.append(dict(statement_id=label,date=NOW,who=ATTR,type='targeted proof check',
        outcome='Current C3 recovery review of the printed argument and its hypotheses, after exposure to the candidate proof. Fresh packet controls agree with historical outputs. This is not a statement-only reproof; exact scope in records/C3_RECOVERY/XVI_REVIEW.md.',
        original_statement_id=label))
events.append(dict(statement_id='thm:xvi-intersection',date=NOW,who=ATTR+'; intersection_independent and finite_witness_check',type='independent re-proof',outcome='Two separately sealed statement-only derivations of the finite reflection construction; the first used a larger circle poset before the crown refinement. See both C3 intersection exposure records. Subsequent comparison is separately exposed. No human or proof-assistant verification.',original_statement_id='thm:xvi-intersection'))
events.append(dict(statement_id='thm:xvi-intersection',date=NOW,who=ATTR,type='computation or formal certificate',outcome='Exact finite category laws, comma terminal objects and rational chains checked by separate programs. No proof-assistant certificate. C2 controls freshly rerun with byte-identical output. records/C3_INTERSECTION_INDEPENDENT and C3_FINITE_INTERSECTION_CHECK.',original_statement_id='thm:xvi-intersection'))
write(B/'CHECK_EVENTS.tsv',fields,events)

fields,provenance=read(B/'PROVENANCE.tsv')
provenance.append(dict(statement='A vertex without an intrinsic replacement [thm:xvi-intersection]',role='new',names='',sources='',locators='',new_and_whose=ATTR+'. Finite reflection construction, explicit orbit comma proof and crown refinement; independently rederived by two same-model instances at their recorded exposure scopes. Earlier dyadic proof preserved. No priority claim.',read='records/C3_INTERSECTION_INDEPENDENT/EXPOSURE_RECORD.md; records/C3_FINITE_INTERSECTION_CHECK/exposure_record.md',checked_by=ATTR,checked_at=NOW))
provenance.append(dict(statement='A vertex without an intrinsic replacement [thm:xvi-intersection]',role='uses',names='Denis-Charles Cisinski; Daniel Quillen',sources='Cisinski2006; Quillen1973',locators='Cisinski: Corollary 1.4.21 p. 61; Theorem 4.2.15 p. 186; Corollary 4.3.28 p. 199; Theorem 5.2.15 p. 225; section 9.2.1 p. 364 and Corollary 9.2.15 p. 369; Corollary 9.4.3 and Proposition 9.4.6 pp. 373–374. Quillen: Proposition 1 p. 90.',new_and_whose=ATTR+'. These primary results supply accessibility, properness, the rational homology detector, groupoid completion and the nearest inspected comparison. The finite construction is separately credited.',read='Exact sources inspected by the statement-only worker after sealing; root targeted review of Cisinski; see C3_INTERSECTION_INDEPENDENT.',checked_by=ATTR,checked_at=NOW))
write(B/'PROVENANCE.tsv',fields,provenance)

shutil.copytree(DELTA, REC/'transport_delta_analysis', dirs_exist_ok=True)
receipt=dict(at_utc=NOW,base='verified C2 checkpoint10',later_carrier='C2 checkpoint11; original whole-file manifest unavailable',admitted_inventory_rows=[x['row_id'] for x in admitted],source_decisions=sum(x['source']=='index' for x in admitted),idea_placements=sum(x['source']=='idea' for x in admitted),printed_statements=sum(x['source']=='printed statement' for x in admitted),excluded='B-02297 and all four net printed results remain pending a complete coherence check.',historical_suffix_rows=appended,proof_replacement='Finite independent proof replaces the inherited dyadic proof; theorem statement and numbering unchanged.',current_pdf='Not yet rebuilt by this migration.')
(REC/'XVI_ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
