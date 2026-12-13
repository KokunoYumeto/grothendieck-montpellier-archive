from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'










V=B/'records/vector23';Y=B/'records/ideas24';W=B/'records/independent_vector23'
production=json.loads((H/'root_production_review/v24c/sheet_index.json').read_text())
production.update(at_check=NOW,who=WHO,review='All six contact sheets inspected for both titles, the cone examples, the truncation comparison, the vector section including the extra proof and two short tables, later chapters and bibliography. No visible collisions or clipping. The very short last page of Chapter 1 is followed by the opening of Chapter 2 and may reflow with additions. The zero-fault final logs concern layout and references. Six inventory problems remain.')
js(Y/'PRODUCTION.json',production)
def append(rel,s):
 p=B/rel
 with p.open('a') as f:f.write('\n\n'+s.strip()+'\n')
append('TOME_PLAN.md','''## Ordered vector spaces and two manuscript placements

Chapter 1, §1.23, 1.224–242. See records/vector23/VECTOR_RECEIPT.json for the nine index rows and VI-col-binary, and records/ideas24/IDEAS_RECEIPT.json for the two additional theorem labels, D30 and VI-col-trunc. The latter two ideas belong at the earlier excision and positive-truncation proofs. The two additional mass theorems do not move another original assignment. Keep the arithmetic proof, the proof using the lifting theorem and the small displayed witnesses. The placement of the general covering lemma B-01233 in §1.23 avoids printing it again with averaging. The supporting paper's countable replacement results require their own comparison.''')
append('NOTATION.md',r'''## Ordered vector spaces and covers

Use the label correspondence in records/independent_vector23/receipt.tsv and extra.tsv. Replace the first draft's sec:col-binary and proof:col-binary by sec:ov23-vectors through thm:ov24-natural-lift. The coefficient theorem is thm:ov23-criterion. The full Fano marginal problem is prop:ov23-fano. The former actual bounds are thm:ov23-small. Distinguish the reference order on nonzero vectors from a natural order given by a basis and read at the highest different bit. The binary digits are dot-product labels. An ordered list of forms is a word and composition deletes zero letters, whereas prop:ov23-padding retains them until the last operation. Mass means augmentation of a finitely supported integral combination. The word-completion algebra sets \(x_0=1\). Write \(\rho\) for restriction, \(u_v\) for a normalized Fourier generator, \(q\) for the field size, \(S=\mathbb Z[1/q]\), and \(L_d,D_d\) for bounds on length and binary denominator exponent.

The 157-4 portion of D30 maps sec:localizers to par:loc4-two-cones and the two directions to prop:forward-sieve-gluing and prop:finite-failure-reverse-excision. The type of equivalence is \(W_\infty\). For VI-col-trunc, sec:col-truncation becomes sec:limits-truncations. The universal covering category at \(a\) is \(C_a=a\downarrow\ell\), where \(\ell\) is groupoid completion. The comparison with filteredness is par:trunc-archival.''')
append('DECISIVE_STEPS.md',(W/'DECISIVE_STEPS.md').read_text()+'\n\n'+r'''### Supplementary tests in 1.241–242

The first bound depends on integral equality of all seven pushed measures, including signs. Reconstruct the supports by their incidence kernels. All 14,037 terms pass. Moving one unit between two different keys while preserving the mass destroys an equality in every case. The gcd of the explicit mass with 16 is one for two types and two for the other 28. This gives an upper bound. The lift depends on transporting the restriction through the unique order isomorphism of the source. All 7,056 finite identities hold, 5,880 fail if one drops that isomorphism and all fail if one retains the zero coordinates. The raw order on the list produces seven different marginals. See the exact human Ramsey input and the step which uses it in records/vector23/LIFT.md. Use code/shortcheck24.py for the two five-term tables. All 70 entries are correct and a mass-preserving change of one column fails the common-marginal test. The separate proof records in records/independent_lift_blind24 concern the theorem statements. The new worker took the earlier lemmas as premises and avoided numerical elimination. The elimination is checked by the independent integer verification in code/kernel_check.py.''')

append('records/HOW_THE_RUN_WORKED.md','''## 10 December 2026, work following the twenty-third save

GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_VI_B. The ordered-space results were reconstructed by deterministic22 in the vector23 dossier. Fields_blind24 re-proved the five main theorem statements, discovered the finite improvement and supplied a lifting proof. Lift_blind24 re-proved the two further assertions from the stated premises. Read their exposure records and comparisons separately. No human review took place. The root verified the certificates by kernels for the permutation lists and by incidence for the five-term tables, compared sources and tested failures. The session interrupted a TeX pass near 19:28 UTC. The working tree and prior dated notes persisted. A partial auxiliary label in TOME.aux caused the attempted restart to fail. The auxiliary files were set aside and the book recompiled. Averaging and reachability work resumed from the frozen records, with the original and recovery workers distinguished. Telegram 001 remained the only message at the restart.''')
append('OPEN_DECISIONS.md','''## Evidence when the worker sessions were interrupted

Only temporary execution state was lost in the interruption near 19:28 UTC. Chapter text, checks, sources, preceding saves and frozen records were still readable. Keep those records including the disclosed corrections, and continue each unfinished section in its existing work folder. No worker who received the draft is described as blind to that draft. No earlier archive was replaced. For the mixed row D30 place the 157-4 comparison here. Retain the other assignment for the appropriate subject.''')
append('REFEREE.md','''## Targeted checks before whole-book review

For 1.225 the inverse-image comparison needs the point stabilizer acting on the correct side. The printed formula is sound. Read the correction to the independent derivation in records/independent_fields_blind24/COMPARISON.md. For 1.235 the proof within the remark was missed by the structural check. It is now a separate proof and spells out the old powers as well as the new polynomial. For 1.241–242 the separate proof establishes the two conclusions in reverse order from independent premises. A proof of the stronger lifting theorem does not verify the numerical certificate. The latter has passed kernel checks separately. This targeted comparison is not the required final referee report.''')

