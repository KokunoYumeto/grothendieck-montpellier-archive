#!/usr/bin/env python3
"""One-time guarded admission of the separately checked NET packet."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil

B = Path(__file__).resolve().parents[1]
ROOT = B.parents[1]
P = B / 'records/C2_NET'
R = B / 'records/C3_NET_ADMISSION'
S = ROOT / 'candidate_cp11/TOME_VI_B'
ATTR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
NOW = datetime.now(timezone.utc).isoformat()
LABELS = {'thm:net-mixed', 'lem:net-epi', 'thm:net-suspension', 'prop:net-empty'}
assert not (R/'ADMISSION.json').exists(), 'One-time migration already applied'
assert (R/'ROOT_REVIEW.md').exists()
seal = B/'records/C3_NET_SECOND_INDEPENDENT/independent_derivation_v1.md'
assert hashlib.sha256(seal.read_bytes()).hexdigest() == '4c1ad906993b13b556edb132d80a7fe5adcaa257dee3879909e922d7f931ba2f'

def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f, delimiter='\t')
        rows=list(z)
        assert all(None not in r and None not in r.values() for r in rows), p
        return z.fieldnames, rows

def backup(p):
    q=R/'before'/p.relative_to(B)
    q.parent.mkdir(parents=True,exist_ok=True)
    assert not q.exists(), q
    shutil.copy2(p,q)

def write(p,fields,rows):
    backup(p)
    with p.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=fields,delimiter='\t')
        z.writeheader(); z.writerows(rows)

# Validate every selection before the first central mutation.
fields,inventory=read(B/'INVENTORY.tsv')
old=next(r for r in inventory if r['row_id']=='B-02297')
change=next(r for r in json.loads((ROOT/'restore_discovery/cp11_delta/INVENTORY_CHANGES.json').read_text()) if r['row_id']=='B-02297')
assert old==change['old']
_,source_rows=read(P/'INVENTORY_candidate.tsv')
assert len(source_rows)==1
_,later=read(S/'INVENTORY.tsv')
printed=[r for r in later if r['source']=='printed statement' and r['printed_label'] in LABELS]
assert len(printed)==4
assert not any(r['source']=='printed statement' and r['printed_label'] in LABELS for r in inventory)
slice_path=B/'chapters/slices.tex'
assert '\\label{sec:net}' not in slice_path.read_text()
newsource=source_rows[0].copy()
newsource['checks'] += ' C3 current targeted proof review, fresh inherited controls, and a complete separately sealed statement-only reproof of the general suspension theorem: records/C3_NET_ADMISSION/ROOT_REVIEW.md; records/C3_NET_SECOND_INDEPENDENT. Earlier partial reproofs and exposed completions remain separately scoped.'
newsource['processing_state']='Admitted in C3 at the explicitly checked scope; no human expert review recorded.'
inventory[inventory.index(old)]=newsource
for r in printed:
    r=r.copy()
    r['checks'] += ' C3 targeted comparison and renewed controls; general suspension theorem independently rederived before proof exposure by net_second_statement_check. See records/C3_NET_ADMISSION/ROOT_REVIEW.md.'
    inventory.append(r)

registries={}
for name in ('CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS'):
    f,rs=read(B/(name+'.tsv'))
    nf,ns=read(P/(name+'_candidate.tsv'))
    assert f==nf, name
    additions=[]
    for r in ns:
        if r not in rs and r not in additions: additions.append(r)
    if name=='PROVENANCE':
        assert all(not re.search(r'GPT|OpenAI|Claude|ChatGPT',r['names']+' '+r['sources']) for r in additions)
    registries[name]=(f,rs,additions)

master=(B/'TOME.tex').read_text()
later_master=(S/'TOME.tex').read_text()
a=later_master.index("Two of the transporters in Grothendieck's Chapter II\n")
z=later_master.index('For a fundamental localizer an individual right extension\n',a)
paragraph=later_master[a:z]
anchor='For a fundamental localizer an individual right extension\n'
assert master.count(anchor)==1 and paragraph not in master

decisions={
'thm:net-mixed':'o|The initial and final vertex tests give the two mixed transporters. The simplex-boundary maximum functors defeat every fixed string-length bound. Earlier containments remain credited.',
'lem:net-epi':'r|The diagonal and fold test for epimorphisms is used with the exact class of local targets; the comma comparison is a homotopy-colimit calculation. No arbitrary pullback stability is asserted.',
'thm:net-suspension':'o|The strict factorization-lift suspension criterion answers the indexed stabilizer question. A complete C3 statement-only reproof supplies a comma and retract route; earlier incomplete checks remain accurately distinguished. No priority claim.',
'prop:net-empty':'o|At the nonemptiness localizer the free retract detects exactly lifting prescribed splittings of identities. The criterion is not the vacuous suspension condition.'}
status_script=B/'code/build_statement_status.py'
status_text=status_script.read_text()
assert all(('\n'+k+'|') not in status_text for k in LABELS)
assert status_text.count('\n"""\n\ndef read(path):')==1
status_text=status_text.replace('\n"""\n\ndef read(path):','\n'+'\n'.join(k+'|'+v for k,v in decisions.items())+'\n"""\n\ndef read(path):')

write(B/'INVENTORY.tsv',fields,inventory)
counts={}
for name,(f,rs,additions) in registries.items():
    counts[name]=len(additions)
    rs+=additions
    if name=='CHECK_EVENTS':
        for label in sorted(LABELS):
            rs.append(dict(statement_id=label,date=NOW,who=ATTR,type='targeted proof check',outcome='Coordinator reread the full candidate, its hypotheses, exact comma directions, both exceptional localizers, and the historical exposure records. Fresh inherited controls agree. See records/C3_NET_ADMISSION/ROOT_REVIEW.md. This event is exposed checking, not an independent reproof.',original_statement_id=label))
        rs.append(dict(statement_id='thm:net-suspension',date='2026-12-12T06:20:21+00:00',who=ATTR+'; net_second_statement_check',type='independent re-proof',outcome='Complete statement-only derivation sealed before project-proof exposure, SHA256 4c1ad906993b13b556edb132d80a7fe5adcaa257dee3879909e922d7f931ba2f. General sufficiency uses explicit comma categories, propagation of constants, a homotopy limit of contractible fibres, and the genuine one-sided retract equation. Standard local-space detection inputs explicitly stated; no human or proof-assistant verification.',original_statement_id='thm:net-suspension'))
        rs.append(dict(statement_id='thm:net-suspension',date=NOW,who=ATTR,type='computation or formal certificate',outcome='C2 NET control program inspected and freshly rerun with byte-identical output. Finite suspension checks, split-idempotent controls, source digests and seals only; no machine proof of the general criterion. Receipt records/C3_RECOVERY/controls/RUN.json.',original_statement_id='thm:net-suspension'))
    if name=='PROVENANCE':
        for label in sorted(LABELS):
            rs.append(dict(statement='Recovered NET result ['+label+']',role='new',names='',sources='',locators='',new_and_whose='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, right43 and coordinator: the authored statement and proof, recovered and checked in C3. '+ATTR+': current rechecking and the separate alternative proof of the general suspension theorem. No historical priority claim; human inputs are the separate uses rows.',read='records/C2_NET/COMPARISON.md; records/C3_NET_ADMISSION/ROOT_REVIEW.md; records/C3_NET_SECOND_INDEPENDENT',checked_by=ATTR,checked_at=NOW))
    write(B/(name+'.tsv'),f,rs)

backup(slice_path)
net=P.joinpath('net.tex').read_text()
credit=r'''
The general sufficiency argument has also been independently reconstructed
in this continuation using the comma categories of the projection of
factorization categories. In that proof a fibre with an initial object
starts the propagation of constants; a genuine one-sided retract reduces
the remaining sources to this case. This alternative derivation is due to
GPT-6 Astra (OpenAI), ChatGPT Pro mode,
\texttt{SERIES\_BOOK\_VI\_C3}, \texttt{TOME\_VI\_B}.
The earlier proof above and the alternative agree without assuming that
the other composite of a retract is an identity.

'''
assert net.count('For example, adjoin a new initial and a new terminal object')==1
net=net.replace('For example, adjoin a new initial and a new terminal object',credit+'For example, adjoin a new initial and a new terminal object')
slice_path.write_text(slice_path.read_text()+'\n'+net)
backup(B/'TOME.tex'); (B/'TOME.tex').write_text(master.replace(anchor,paragraph+anchor))
backup(status_script); status_script.write_text(status_text)
receipt=dict(at_utc=NOW,base='verified C2 checkpoint10 plus reviewed C3 admissions',source_row='B-02297',printed_labels=sorted(LABELS),printed_numbers=['12.68','12.69','12.70','12.71'],registry_rows_recovered=counts,source_decisions_added=1,numbered_results_added=4,independent_scope='Complete general suspension theorem; standard foundations explicitly permitted and separately cited.',prior_partial_checks='Preserved as partial and exposed; not retroactively made independent.',pdf_state='Sources changed; new matching PDFs required before promotion.')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
