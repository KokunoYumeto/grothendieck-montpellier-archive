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


V=R.parent/'ordinal_extension'
def add(p,s):
 p=B/p
 with p.open('a') as f:f.write('\n\n## §§3.17–19 and 4.30–31 · 10 December 2026 · '+NOW+'\n\n'+s.strip()+'\n')
check=json.loads((H/'root_production_review/v18/sheet_index.json').read_text())
check.update(at_review=NOW,reviewer=WHO,method='Direct visual inspection of 10 rendered sheets covering 50 pages from each edition, with the reader spread 307–308 enlarged.',sample_fr='100 pages rendues et vues, dont toutes les pages des sections nouvelles et un échantillon réparti sur les deux éditions ; agrandissement des pages physiques 307–308 de l’édition commentée.',observed='No protruding formulas, collisions, loss of glyphs or passage alignment defects seen in the inspected sample.')
js(V/'PRODUCTION.json',check)
add('TOME_PLAN.md','''After the ordinal-sieve theorem, §§3.17–19 now treat individual external replacements, extension classes at one boundary, ordinary localization at an endpoint, ordered stages, solution sets and definable classes, then restate the unsettled general inclusion. Chapter 4 §§4.30–31 separate the effect on constants from full mapping comparisons and distinguish actual weak equivalence from invertibility modulo natural transformations. The 14 originals are identified in records/cofinal/COFINAL_RECEIPT.json and records/separation/SEPARATION_RECEIPT.json. Next: the all-type mapping presheaf, finite paths and the specific hammock map, then the constant comparison and the finite tests. A separate poset calculation is under review.''')
add('NOTATION.md',r'''E:DER_LOCALIZERS:B1: $V$ is the least union of accessible stages, $D=C\cap V$ unless a specified $W$ is used. $E$ is an ambient replacement, $J=L_A$, $b$ is its double endpoint; $\mathcal E(m,v,x)$ is a relative extension set. $\mathcal L$ in §3.17 means ordinary localization, not the left path colimit $L$ of §4.31.

INDLOCAL C.20–23 and FINMON C20-paths, C21-sequences, C22-types: $H_{a,b}(X)$ is ordinary localization between constant diagrams with the pointwise marking. PATHS A.3–4 use the fibred variance $p_F$, so the comma test is $u/t$. INDLOCAL C.11 uses $D=\mathrm{Ty}^{op}$ with letter maps. PATHS C.P5 uses $P,L,q_L$ for the two-sided system, left system and actual inclusion. INDLOCAL C.5–6,10 use a block of length $d$ and the actual padding indices $n,p$.''')
add('DECISIVE_STEPS.md','''3.39–45. Never apply the small axiom to the ambient union. Track attaching dependencies of every selected point. Lifting through the second cylinder adjusts the end while fixing the entire boundary. Gluing the wrong object loses relative classes: the S3 control has 6 distinct relative extensions, 6 after adjoining the whole target, 3 for gluing to a point, and 1 if unrestricted. The fixed-retraction test passes 64 ordered products; reversal gives only 8. See code/groupoid_tracks.py. The folding map of two points shows why the original left lifting condition matters.

3.46–52. A single backwards map transports a larger lifting property, whereas an arbitrary forward map does not. The finite-depth negative reduction only applies one n at a time. The collapse proof requires bounded absoluteness and does not treat a general predicate as absolute. Detailed controls and credits in records/ordinal_extension/COMPARISON.md. These tests concern reductions, not a solution to B1.

4.157–161. For infinite test shapes use a finite word of diagrams. Unbounded crown windings prevent the false exchange of colimit and functor category. A bounded tail of rank k misses a fence of k+1 edges. Two type arrows with no completing square differ under either the separated or the unequal indicator; the affirmative filtered test is on the sequence, not all types. The two parallel lifts give failure of both base change tests. At a one-object group of order two the total space has fundamental group of order two while the sequential base is contractible. Independent controls in records/independent_cofinal_independence/{checks,action_check}.py with logs.

4.162–165. An inverse on the full category must have a fixed finite zigzag length. The grid lower bound and covering lower bound diverge with the height. For single-sign paths a two-step change of index works globally. See records/independent_separation/{controls,post_freeze_checks}.py and logs. Independently code/crown_lifts.py verifies 85 paths and 387 transformations with fixed ends. It tests paths first by lifting, rather than by enumerating all base transformations first.

Research not counted in this batch: code/support49.py checks 4,703 integral systems by support-antichain reduction; the known cube test returns a factor 2, one deleted rectangle or extremum gives none. See records/paths/MINIMAL_SUPPORT_ROOT.md and support49_root.tex for the proof and prior exposure; no original verdict taken from this draft.''')
add('REFEREE.md','''Independent work is same-model work, not human review. See records/ordinal_extension, records/cofinal and records/separation for statement scopes, original formula issues and dates. The B1 status is unchanged. Earlier independent C.5 calculated the weak comparison only; the full two-step formula was supplied after comparison. C.11 needs the final-image proof in addition to any calculation for common targets. No finite rank test purports to settle an unbounded quantifier without its reduction. The corrected C.20 and C.10 readings are in the report.''')

add('records/HOW_THE_RUN_WORKED.md','''GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B. Starting from the set-stage tests, a failed horn supplied both the strictly increasing chain and the weak-terminal-family question. Work on the ambient small-image idea by separation and on relative localizations by collar_methods suggested closing a small subpresheaf under extension classes, not under all lifts. The two-parameter correction then gave a strict retraction. The gluing argument of separation reduced the terminal version to ordinary local smallness. The extra assumption in the collapse approach is recorded in the text. See the sequence of frozen files in records/stage_tests and records/ordinal_extension. The unpublished nullification, WVP and higher-complexity drafts are investigations, not additional receipts.

For paths the original proof by effects and the cofinality comparison suggest two different inverse constructions. The two variants of the winding test arose from using either a point of a path or a whole diagram of paths. The independent finite control checked the lifted paths before comparing in the base. The project C.10 counter is incremented once after checking two squares. This explains why the statement has 16 in one unit and 32 in another. For the poset bound the independent worker’s rectangular equations suggested minimizing systems of rows and columns rather than simplicial complexes. Eliminating nested supports cuts the test down to two antichains. That method is saved for comparison, not counted here.''')
add('OPEN_DECISIONS.md','''The latest working records of independent workers are preserved as separate research drafts in records. They are not counted as new decisions until the chapter, provenance, source comparison and proof checks have been integrated. The seven outstanding checker findings use the original checker and the original mandatory result links. No rule is removed to make them disappear.''')
print(NOW,check['sample_fr'])

