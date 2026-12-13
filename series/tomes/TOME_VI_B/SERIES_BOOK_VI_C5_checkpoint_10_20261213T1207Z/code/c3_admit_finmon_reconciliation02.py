#!/usr/bin/env python3
"""Reconcile two exact FINMON assertions with existing printed proofs."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil

B = Path(__file__).resolve().parents[1]
S = B/'records/C3_FINMON_RECONCILIATION_02'
R = B/'records/C3_FINMON_RECONCILIATION_02_ADMISSION'
A = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
N = datetime.now(timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f, delimiter='\t'); return z.fieldnames, list(z)
def write(p, fields, rows):
    shutil.copy2(p,R/(p.name+'.before'))
    with p.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n'); z.writeheader(); z.writerows(rows)

assert not R.exists(), 'Preserve an already admitted record.'
seal=json.loads((S/'FINAL_SEAL.json').read_text())
assert sha(S/'MANIFEST.sha256')==seal['manifest_sha256']=='1c5186994b77929ed1c465ba9be409b6e68fbceba3ac771de4777a5f297cb5bb'
for line in (S/'MANIFEST.sha256').read_text().splitlines():
    h,name=line.split(None,1); assert sha(S/name.strip().lstrip('*'))==h, name
assert sha(B/'chapters/finite_models.tex')=='e4e9b0ddc26cd8086b3e020fc2195fa4f17f9ab1d35fdfec4ce11a214ae15db3'
fs,rows=read(B/'INVENTORY.tsv'); _,cand=read(S/'INVENTORY_CANDIDATE.tsv')
ef,events=read(B/'CHECK_EVENTS.tsv'); _,ce=read(S/'CHECK_EVENTS_CANDIDATE.tsv')
assert {r['row_id'] for r in cand}=={'B-01134','B-01156'} and len(ce)==2
byid={r['row_id']:r for r in rows}; diff=[]
for new in cand:
    old=byid[new['row_id']]
    assert old['source']=='index' and not old['status'] and old['source_id']==new['source_id']
    assert new['status']=='proved'
    assert new['printed_components']==new['printed_label']
    new['printed_label']='prop:finite-type-nerve'
    new['processing_state']='Admitted by exact reconciliation to existing complete printed proofs; all component labels retained; no new printed theorem.'
    new['checks']+=' Root read the complete archived F:Hot0 proof, compact_tests.tex418–545, finite_models.tex48–81 and110–243, historical finite.tex1–111 and197–201, and supplied human Theorem B/C statements and displayed proofs at176–193 and993–1081; earlier root detection/exclusion check explicitly reused. Check completed '+N+'.'
    diff.append({'before':old,'after':new}); rows[rows.index(old)]=new
source_to_row={x['source_id']:x['row_id'] for x in cand}
for e in ce:
    events.append(dict(statement_id=source_to_row[e['statement_id']],date=e['date_utc'],who=A+'; source_findings',type=e['type'],outcome=e['outcome']+' '+e['scope']+' Existing printed coverage: '+e['printed_labels']+'.',original_statement_id=e['statement_id']))
for new in cand:
    events.append(dict(statement_id=new['row_id'],date=N,who=A+'; root',type='targeted proof check',outcome='Complete original proposition and proof and every relevant printed proof read. Face-poset inclusion, strict projective-space example, finite-category exclusions, finite-support shift and exact ambient unpointed domain checked. For B-01156 only, complete cyclic obstruction and finite-monoid necessity checked, with exact cited human sufficiency and displayed induction read. No failure-of-fullness claim added; B-01134 is not expanded by the one-object classification. Existing component labels: '+new['printed_components']+'. No new independent derivation or human-review claim. Evidence: records/C3_FINMON_RECONCILIATION_02_ADMISSION/ROOT_REVIEW.tex.',original_statement_id=new['source_id']))
R.mkdir()
review=r'''\section*{Root verification of two FINMON composite source assertions}
The original proposition and complete proof in \texttt{F.tex}, 218--253, and the exact original index entries were read. The complete printed definitions and proofs at \texttt{compact\_tests.tex}, 418--545, and \texttt{finite\_models.tex}, 48--81 and 110--243, were read. The complete relevant historical proof at \texttt{independent\_next\_categorical/finite.tex}, 1--111 and 197--201, was read. The complete local-group detection and exclusion proofs were already checked by root in the immediately preceding admission and are explicitly reused, not relabelled independent.

Finite CW types have finite simplicial models and hence finite face-poset models. The finite group $C_2$ supplies a strict enlargement, since $BC_2$ has nonzero mod-two cohomology in every degree. The empty type is covered by the empty category. The three nonrealizability assertions have exactly the scope of the preceding checked corollaries.

For $G=\operatorname{Sym}_{\mathrm{fin}}(\mathbb N)$, the shift $s$ fixing zero is an injective homomorphism missing $(0\ 1)$. It is neither invertible nor conjugate to the identity. The image of each finite generating tuple is supported on some $\{0,\ldots,m\}$. Conjugation by $(0\ 1\ \cdots\ m+1)$ shifts every member of that image, including the boundary and the fixed complement. Thus $Bs$ acts as the identity on every free test from a space with finitely generated component fundamental groups. A finite category has a finite two-skeleton and finitely many components, so these tests include every $BC$. The target belongs to the ambient homotopy category; no finite categorical model for $BG$ is assumed. The assertions concern unpointed classes. The printed fullness counterexample was read but is not charged to either source entry.

For the one-object clause of the full proposition, the finite cyclic obstruction was checked in full. A nontrivial cyclic image gives a nontrivial character after passing to its covering and to a prime-power cyclic subgroup. A line-bundle class on a finite-dimensional CW complex is nilpotent. Its pullback to all finite lens spaces would make a fixed power of $(1+t)^r-1$ vanish in $\mathbb Z[t]/(t^{N+1},(1+t)^q-1)$. Evaluation at a primitive $q$-th root contradicts this, since a fixed nonzero algebraic integer cannot be divisible by unbounded powers of an element of norm the underlying prime. Eventual periodicity and the explicitly contracted idempotent-completion comma categories then make every finite-monoid fundamental-group element trivial. The component-collapse proof does not claim a higher-homotopy equivalence.

Ben-Bassat retains the human credit for positive finite aperiodic realization. Root freshly read the supplied exact Theorem B/C statements, the displayed complete Theorem B proof, the one-vertex reduction and complete Theorem C induction (\texttt{Fiedorowicz2.tex}, 176--193 and 993--1081). After removal of one-cells, all attaching spheres are connected; the finite aperiodic cofiber construction can therefore be iterated. Theorem A and its earlier construction lemmas remain cited inputs. This is not a new independent proof of the human theorem, nor a new verification of every part of that paper. The historical exact Hatcher, Quillen and $K$-theory locators remain the credited inputs to the current proof.

The summary row B-01134 states inclusion, strict enlargement, three exclusions and failure of faithfulness/conservativity. It does not contain the one-object classification. The full row B-01156 includes that classification only among connected finite CW types. These exact scopes are preserved. No new numbered theorem, source finding or repeated whole-chapter gate pass is introduced. Every claim of new checking here is an exposed proof comparison by the named AI worker, not a human review.
'''
(R/'ROOT_REVIEW.tex').write_text(review)
read_receipt={'attribution':A,'checked_by':A+'; root','at_utc':N,'exposed':True,'fresh_primary_ranges':[{'path':'inputs/TOME_VI_B/library/arXiv_2610.38760/Fiedorowicz2.tex','sha256':sha(B.parent.parent/'inputs/TOME_VI_B/library/arXiv_2610.38760/Fiedorowicz2.tex'),'lines':[[176,193],[993,1081]]}],'human_input_limit':'Theorem A and auxiliary construction lemmas remain cited theorem inputs; no whole-paper independent proof or human review claimed.','prior_root_check':'records/C3_FINMON_RECONCILIATION_ADMISSION/ROOT_REVIEW.tex'}
(R/'ROOT_READ_RECEIPT.json').write_text(json.dumps(read_receipt,indent=2)+'\n')
write(B/'INVENTORY.tsv',fs,rows); write(B/'CHECK_EVENTS.tsv',ef,events)
orig=[x for x in rows if x['source']=='index']; op=lambda x:any(s in x['status'].lower() for s in ('open','partial'))
counts={'determinate':sum(bool(x['status']) and not op(x) for x in orig),'open_or_partial':sum(op(x) for x in orig),'pending':sum(not x['status'] for x in orig)}
assert counts=={'determinate':2965,'open_or_partial':23,'pending':1635}
d={'at_utc':N,'attribution':A,'source_rows':[x['row_id'] for x in cand],'numbered_added':0,'scope':'Two exact source assertions reconciled to existing printed proofs; no new theorem or main TeX change.','source_packet_manifest_sha256':sha(S/'MANIFEST.sha256'),'counts':counts,'inventory_sha256':sha(B/'INVENTORY.tsv'),'check_events_sha256':sha(B/'CHECK_EVENTS.tsv'),'root_review_sha256':sha(R/'ROOT_REVIEW.tex'),'new_human_review':False,'new_independent_derivation':False}
(R/'ADMISSION.json').write_text(json.dumps(d,indent=2)+'\n'); (R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
entry='\n## Two FINMON finite-type and free-test entries reconciled — '+N+'\n\nB-01134 and B-01156 are proved at their exact assertions by existing printed results. The connected finite-CW monoid clause belongs only to B-01156; no fullness claim is added. Complete source and relevant printed proofs were read, with explicit human-input and inherited-check boundaries. No new theorem or core TeX edit. Current original counts: '+str(counts)+'. Evidence: records/C3_FINMON_RECONCILIATION_02 and C3_FINMON_RECONCILIATION_02_ADMISSION.\n'
for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md',B/'OPEN_DECISIONS.md'):
    with p.open('a') as f:f.write(entry)
for p in (B/'README.md',B/'REPORT.md',B/'TOME_PLAN.md'):
    s=p.read_text(); old='2963 determinate,23 open or partial, and 1637 pending'; new='2965 determinate,23 open or partial, and 1635 pending'
    assert old in s; p.write_text(s.replace(old,new,1))
files=sorted(p for p in R.iterdir() if p.is_file())
(R/'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.name}\n' for p in files))
print(json.dumps(d,indent=2))
