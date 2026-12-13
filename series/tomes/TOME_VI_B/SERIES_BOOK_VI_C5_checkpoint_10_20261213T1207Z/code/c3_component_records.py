#!/usr/bin/env python3
"""Record Chapter49 integration and the exposed minimal-orbit proof check."""
from pathlib import Path
import csv,json,hashlib,shutil
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1];R=B/'records/C3_158_COMPONENT_COORD'
N=datetime.now(timezone.utc).isoformat();A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def write(p,fs,rows):
 with p.open('w',newline='') as f:z=csv.DictWriter(f,fieldnames=fs,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows)
assert not (R/'RECORDS_COMPLETED.json').exists()
fs,rows=read(B/'INVENTORY.tsv');old=sha(B/'INVENTORY.tsv');changes=[]
chapter=(B/'chapters/49_components.tex').read_text()
pointed=chapter.split('\\label{par:finite158-equivalence}',1)[1].split('\\paragraph{Which space',1)[0].strip().replace('\n',r'\n')
for x in rows:
 if x['row_id'] in ('B-03955','B-04217'):
  changes.append(dict(row_id=x['row_id'],old_statement=x['statement'],new_statement=pointed));x['statement']=pointed
 if x['row_id'] in {r['row_id'] for r in rows if r['place'].startswith('Chapter 49') and r['source']=='index'} and x['status']=='false as stated, with counterexample and corrected statement':
  x['status']='false as stated, with the counterexample and the corrected statement'
shutil.copy2(B/'INVENTORY.tsv',R/'INVENTORY_before_scope_metadata.tsv');write(B/'INVENTORY.tsv',fs,rows)
(R/'SCOPE_METADATA_REPAIR.json').write_text(json.dumps(dict(at_utc=N,before=old,after=sha(B/'INVENTORY.tsv'),reason='Bound the pointed-set inventory statement to its actual paragraph, excluding the following unrelated space-control and literature paragraphs; normalize condition6 status wording without altering conclusions.',changes=changes),indent=2)+'\n')
first=B/'records/C3_MINIMAL_ORBIT_INDEPENDENT/FIRST.tex'
assert sha(first)=='714d591286d6af9cf3f45728933bb2d1714a0f76c357e26a4c1114cfec61665f'
ef,events=read(B/'CHECK_EVENTS.tsv')
for ident,scope in [
 ('B-04219','DCC gives a least principal right orbit; postcomposition is onto by leastness and transitivity. Finite mutually reachable fibres give a local system; simple connectivity identifies parallel transports. The infinite opposite coinfinite-injection control retains DCC and simple connectivity while losing injectivity. Its factorization and universal-group proof were checked in full.'),
 ('B-04221','Doubling a representable along two disjoint connected image presheaves yields integral first homology of rank one if a cospan lacks a square. Finite connectedness gives weak initiality; its characteristic sieve presheaf forces simple connectivity of the weak-initial subcategory. The finite-End theorem then gives a coherent contraction. The disconnected and all-presheaf qualifiers are essential.')]:
 for at,who,kind,msg in [
  ('2026-12-12T08:32:31+00:00','minimal_orbit_independent','independent reproof','Immutable complete statement-only first derivation, sealed before source or project-proof exposure. '+scope),
  (N,'root','targeted proof check','Root read the entire sealed eleven-page derivation and checked its steps against the independently reasoned route, then read the complete supplied source scans51--54. '+scope+' Source admits the local-system conclusion; the deleted right-action equation is not reinstated.')]:
  events.append(dict(statement_id=ident,date=at,who=A+'; '+who,type=kind,outcome=msg+' Evidence: records/C3_MINIMAL_ORBIT_INDEPENDENT/FIRST.tex; SHA256 714d591286d6af9cf3f45728933bb2d1714a0f76c357e26a4c1114cfec61665f. Inventory admission remains pending the finished fragment and source comparison.',original_statement_id=ident))
write(B/'CHECK_EVENTS.tsv',ef,events)
rootreview=r'''\section*{Exposed root comparison of the minimal-orbit first proof}
The immutable first derivation was read in full after its seal. The root
had previously seen the source statement and related finite-endomorphism
proof, so this is an exposed comparison, not another independent seal.
The decisive leastness argument uses \(hM\subseteq f_0M\cap gM\)
and minimality of \(f_0M\); finite intersections alone are not substituted
for DCC. The equivariant image of a least orbit is again a least orbit.
Mutual reachability and finite cardinality are used before invoking
the fundamental groupoid. Constancy concerns postcomposition,
\(u\mapsto fu\), and does not trivialize \(u\mapsto um\).

For the finite-category criterion, the nerve of a presheaf element
category has \(n\)-simplices indexed by a chain and its last element.
This verifies the exact nerve pushout used in the doubling argument.
The Mayer--Vietoris kernel is \(\ker(\mathbb Z^2\to\mathbb Z^2)
\cong\mathbb Z\), with map \((a,b)\mapsto(a+b,-a-b)\).
The full weak-initial subcategory is a sieve, so its characteristic
presheaf legitimately tests its own fundamental group. Simple
connectivity of the whole category is not substituted for that test.

The long infinite control was checked in full: opposite composition
of coinfinite injections gives exactly three right subsets;
extensions prove the onto maps, a two-factor decomposition with infinite
fixed sets kills every group image, and injectivity forbids equalizers.
This is a proof, not an enumerated computation or a claim about all higher
homotopy groups. The final fragment may cite the already proved
finite-endomorphism theorem and retain this control as a separate note.

The exact source reading covered supplied scans 51--54 in full. The
deleted right-action equation on scan 52 stays deleted. The general
fundamental-localizer parenthesis is not silently included in an
ordinary classifying-space theorem.
'''
(R/'MINIMAL_FIRST_ROOT_REVIEW.tex').write_text(rootreview)
(R/'MINIMAL_FIRST_ROOT_REVIEW.json').write_text(json.dumps(dict(at_utc=N,attribution=A,first_sha256=sha(first),ready_at_first_scope=True,scope='Complete root proof comparison, before finished fragment; not yet source-row admission.',record_sha256=sha(R/'MINIMAL_FIRST_ROOT_REVIEW.tex')),indent=2)+'\n')
note=r'''## C3 Chapter 49 sections integrated — 12 December 2026, 08:35:24 UTC

The component, subset and finite-endomorphism sections add \(16\) numbered
statements, \(49.1\)--\(49.16\), and decide \(18\) original rows. The
original inventory now has \(2{,}954\) determinate, \(20\) open and
\(1{,}649\) pending entries out of \(4{,}623\). The printed register has
\(1{,}766\) numbered statements and three separate open discussions.
The findings register has \(38\) atomic records; the eight new records
and appendix have identical fields, including qualifications concerning
author deletions. Idea placement remains \(54\) of \(106\).

The tuple category proves left exactness and the exact finite-value
criterion for all limits. The triple-category transfer and ordered-chain
counterexample decide the questioned terminality route. The powerset
formulas and fixed-shape fibration criterion identify the missing
reindexing hypothesis. The finite Ore theorem gives right zeros, while
the group of order two refutes the actual all-act rational weakening.
The invalid one-object equivalence is explicitly already rejected by
the manuscript; its replacement uses the weaker fundamental-group
comparison. Scan 8 is read as a fixed-point equalizer, not an arbitrary
exponential identity.

Three independent first derivations, subsequent source comparisons and
the root's complete exposed review are bound by
`records/C3_158_COMPONENT_COORD/FINAL_REVIEW.json`. The sixteen statements
are integrated immediately. The minimal-orbit and final finite-category
criterion remain in a separate checked first proof pending their finished
fragment. The undefined cancelled note and later collage questions retain
their pending exact scope.

Production04/build10 remains the accepted PDF pair for its frozen source
through Chapter48: \(2{,}044\) and \(2{,}072\) pages. The live source now
requires fresh matching production. The clean Chapter49 and source-finding
companions have \(22\) actually reviewed pages and exact final pixel
bindings, recorded under `WRAPPER_REPAIR_01`. No human expert review is
recorded. Tome B is incomplete; Tome A remains unopened. Older dated
blocks below describe historical states.

'''
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_FINDINGS.md']:
 p=B/name;p.write_text(note+p.read_text())
ledger='\n## Chapter49 completed sections — '+N+'\n\n'+note.split('\n\n',1)[1]
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write(ledger)
notation=r'''
## C3 Chapters 48–49: monoids, components and fibres

Ordinary categorical composition is \(gf=g\circ f\). A right zero
satisfies \(mz=z\), without a claim about \(zm\); this is the element
called left absorbing by Hemelaer–Rogers. Right Ore means
\(ua=vb\) for some right multipliers. \(U(M)\) denotes the universal
group. For the transformation examples, the text explicitly marks
opposite composition; an ideal is always taken in that specified variance.

In Chapter49, \(D\) is the category of nonempty finite sets and all maps.
\(\pi(I)=\pi_0\operatorname{El}(F^I)\), \(C=\operatorname{El}_D(\pi)\)
and \(Z=C^{\mathrm{op}}\). The support \(Y\subseteq X\) contains exactly
the objects with \(F(x)\ne\varnothing\). Tuple-index colimits are filtered;
the corresponding category of elements has the opposite orientation.
For the ordered-chain counterexample, canonical tuples are initial in
the covariant element category and terminal after passing to the
presheaf variance. The symbol \(G^\Psi\) on manuscript scan8 is the
fixed-point equalizer of an endomorphism \(\Psi\).

\(\mathcal P_\pi\) admits every subset, including the empty subset;
\(\mathcal P^+_\pi\) admits only nonempty subsets. Direct images give
the opcartesian maps; inverse images give cartesian maps only when
they stay inside the selected convention. The selected-summand functor
uses connected components of a locally connected Grothendieck topos.
For a fibration, \(u^*\) is reindexing, and its limit preservation is
a separate hypothesis. The full weak-initial subcategory is denoted
\(W\); \(BW\), not \(BX\), is the space tested in the finite-End
criterion. All simple-connectivity hypotheses include nonempty
path connectedness.
'''
with (B/'NOTATION.md').open('a') as f:f.write(notation)
decisive=r'''
## Chapter49: component, subset and finite-End sections

| Result | Decisive step | Positive control | Control that fails | Check evidence |
|---|---|---|---|---|
| Component extension | At each supported object the finite-tuple index is filtered, and finite nonempty subsets are final. | Finite-valued presheaves have a final tuple and preserve all limits. | The identity function on an infinite value is absent from the finite-image comparison for an infinite power. | C3_158_COMPONENT_INDEPENDENT/FIRST.md and full post-seal comparison. |
| Component transfer | The triple-category projections have the stated cartesian and opcartesian lifts and comma retractions. | Contractible component fibres give Quillen A comparisons. | Connected fibres alone give only a fundamental-group surjection; no false equivalence is inferred. | Component first proof and root integrated proof. |
| Terminality question | Weak-order types give one and three components at cardinalities one and two, and the preorder reduction retracts every element category. | The established ordered-action theorem supplies all connected-action contractions. | Two distinct point inclusions cannot be postequalized by an injection. | The exact accepted input is disclosed; the new retraction is independently derived. |
| Subset limits and image | Limits use intersections of inverse images; full ambient arrows between representable sums need not arise from one base arrow. | Full powersets allow empty intersections. | Two singleton labels obstruct nonempty-power pullbacks; a mixed equalizer leaves the essential image. | C3_158_SUBSET_INDEPENDENT first and companion proofs. |
| Fibration limits | Reindexing must preserve the specified fibre limits to factor arbitrary cones. | Full powerset inverse images preserve intersections. | The five-object order has two incomparable lower bounds and no binary product; the three-object control has no terminal object. | Independent finite order check and source-worker six-object alternative. |
| Finite Ore theorem | The least right ideal is a finite permutation set, so its action factors through the universal group. | Trivial universal group makes every member a right zero. | The group of order two has zero rational first cohomology for every connected act but no right zero. | C3_158_FINITE_ORDER_INDEPENDENT first proof and post-seal all-act check. |
| Finite-End category theorem | The bracket comparison is made on the full weak-initial subcategory, after which a right zero gives a coherent natural cone. | A pointed-set zero object gives the expected contraction. | Adjoining a terminal point to a nontrivial group makes the whole nerve contractible while the weak-initial nerve retains its group. | Complete finite-End first proof and root comparison. |

These are mathematical controls. The separate PDF review is not counted
as another proof or as progress movement.
'''
with (B/'DECISIVE_STEPS.md').open('a') as f:f.write(decisive)
(R/'RECORDS_COMPLETED.json').write_text(json.dumps(dict(at_utc=N,attribution=A,source_inventory_sha256=sha(B/'INVENTORY.tsv'),root_minimal_check_recorded=True,mathematical_admission='18 original rows and 16 printed statements; minimal fragment still pending'),indent=2)+'\n')
print(json.dumps(dict(at_utc=N,records_completed=True,original_decisions=2954,open=20,pending=1649),indent=2))
