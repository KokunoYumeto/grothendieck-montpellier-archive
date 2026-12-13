"""Prepare scheduled checkpoint08 from exact current admitted evidence."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,hashlib,json
R=Path(__file__).resolve().parents[1]
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat()
review=json.loads((R/'records/progress/REVIEW_04.json').read_text())
a=json.loads((R/'records/PROFINITE_ADMISSION_RECEIPT.json').read_text())
changes=json.loads((R/'records/PROFINITE_ADMISSION_CHANGES.json').read_text())
states=Counter(v['status'] for v in rows(R/'INVENTORY.tsv'))
formal=rows(R/'records/STATEMENT_STATUS.tsv');tiers=Counter(v['access_tier'] for v in formal)
check=json.loads((R/'records/STRUCTURAL_CHECK_AFTER_CHAPTER_07_REQUIRED_COMMENTS.json').read_text())
assert len(changes)==84 and len(formal)==256 and review['row_decisions_since_previous_review']==274
note=R/'SERIES_BOOK_IV_checkpoint_08_out.md';assert not note.exists()
body=f'''# SERIES_BOOK_IV checkpoint 08 — outgoing note

Prepared {now}. Incoming messages001–005 are incorporated. The checkpoint folder check found no later incoming message. The fourth formal review records274 exact status decisions and two whole chapter admissions since review03. These changes establish mathematical movement under message005; the consecutive count without movement remains zero. No additional movement credit is claimed for unadmitted comparisons, source records, builds or packaging. Next formal review: 05:19:03 UTC.

## Chapter7 admitted

The profinite and cartographic chapter was admitted at {a['admitted_at']}. It contains26 formal statements and84 complete source-row decisions:68 proved,15 known and cited, and one false original assertion with its counterexample and replacement maps. Six broader rows retain their exact held scopes: IV-D-00203, IV-I-03622, IV-I-03659, IV-I-03663, IV-I-03666, IV-I-03670. The packet retains291 source occurrences and55 historical checking events. All90 selected complete assertions, the26 local statement contexts, the full prepared mathematical chapter and its bibliography were compared at their recorded access scopes. The independent reconstruction and its disclosed corrections remain separate from the later root comparison.

Newly decided IDs:

{', '.join(v['row_id'] for v in changes)}.

Every exact before/after assertion, printed label and reason appears in records/PROFINITE_ADMISSION_CHANGES.json. All original histories are preserved. The root audit is da1268ca521fdb5d3123b41e10dfb3b51e62ce675867bacf8d53ea47e139c870; the immutable admission receipt is {sha(R/'records/PROFINITE_ADMISSION_RECEIPT.json')}.

The chapter proves the discrete elementary-image indices and the full profinite closures with their actual inclusion maps. It gives the order256 class-three matrix test for the full-image question, preserves both commutator conventions by their explicit change of generators, and identifies all three tetrahedral quotient groups by explicit actions and conjugations. The elementary image of order110592, full image of order995328 and index9 are computed. The bare power subgroup maps onto the generated subgroup; adjoining its signed symmetric action maps onto the signed extension, whose quotient has order6. The finite graph construction supplies the center-free free-profinite step at its stated scope. No larger source assertion is inferred from a partial component.

## Other completed mathematics awaiting assembly

The arithmetic root comparison now covers the entire17-block core and9-block spherical supplement, with the corresponding independent reconstructions frozen before their comparisons. All13 canonical landing rows and all41 accepted Alpöge scope summaries were read by root; the worker's full41-file reading record remains separately credited. Ten exact whole-row landings are approved for later assembly, while IV-I-01402, IV-I-02319 and IV-I-01399 retain their missing component or documentary gate. No arithmetic inventory status is changed by this checkpoint.

The arithmetic checks retain the exact maps and source corrections. In Guillot's published formula, the two printed plus numerators are corrected by differentiating P/Q: at P=Q one obtains P(P'-Q'), and at P'=Q' one obtains (Q-P)P'. The polynomial (z²+z)/2 gives the explicit derivative test. For the cyclic cover y⁵=x(1−x), the third branch permutation is the inverse square of the first, and the smooth completion has genus2. The inverse-pair genus0 comparison is realized by u↦u⁵/(u⁵−1). Root actually viewed the relevant original published page and the original degree-five caption. The Elkies source repairs and accepted Alpöge theorem-file scopes remain explicit; no compositum bound or unconstructed Hom object is claimed.

The conformal review now has complete separate comparisons for the19 analytic items, eight collar items and eleven gamma/cubic items. The slit group82–88 has a newly frozen reconstruction and its comparison is in progress. The finite-graph/plumbing group70–74,78–80 is under fresh reconstruction with collateral exposure disclosed. Root's radius and finite-cap reconstructions are frozen; the remaining root reconstructions and full packet admission are pending.

The gamma/cubic reviewer checked both actual Fırat2021 definitions: equation(1.5) uses Γ(1−z)/Γ(z), while equation(3.22) uses Γ(z)/Γ(1−z). Their exact reciprocal transformation is recorded; the explicit gamma quotient in the target proof and the checked2023 convention remain consistent. The analytic plumbing calculation proves the cubic coefficient 9/16−(5/4)(β₁+β₂)+4β₁β₂, and the balanced/unbalanced example uses exact cap and plumbing coordinate maps. Its proper family is the compact marked family; the punctured family is its explicitly stated open complement. The original reconstruction, exposure ledger and postcomparison domain clarification are all preserved.

## Current authoritative state and checks

All7034 inventory rows remain. States: {json.dumps(dict(states),ensure_ascii=False)}. Seven admitted chapters contain256 formal statements: tiers(a){tiers.get('a',0)}, (b){tiers.get('b',0)}, (c){tiers.get('c',0)}, (d){tiers.get('d',0)}, and{tiers.get('definition',0)} definitions. Current totals are {len(rows(R/'LIBRARY_LINKS.tsv'))} library links, {len(rows(R/'records/INTEGRATION_LINKS.tsv'))} integration-label pairs, {len(rows(R/'PROVENANCE.tsv'))} provenance rows and {len(rows(R/'CHECK_EVENTS.tsv'))} actual checking events. No human expert review is recorded.

The Chapter6 per-EID link repair is complete. The Chapter7 display overflow was repaired by an exact layout-only wrapper and line break. The current CC0 PDF has262 pages and the reader PDF265. Both have clean references and citations, no missing characters and no overfull line above two points. Every page has actual visual coverage or exact rendered-pixel identity to the preceding complete view chain. The two literal authorial question marks remain measured, visible and intentionally in the margin. Two duplicate source comments were replaced by distinct nonempty comments required by the unchanged volume checker; the five changed reader pages were actually viewed. The mathematical chapter, CC0 PDF and immutable admission record are unchanged by that reader correction.

The unchanged checker reports {check['result']}: {check['empty_or_placeholder_statements']} rows still have an empty or placeholder statement, and {check['cc0_url_heuristic_matches']} lines match its CC0 URL heuristic. There are no missing printed-EID links and no missing passage comments. The required results-library links are retained; no checker alteration or false completion claim is made.

This complete checkpoint holds current own deliverables and working mathematics, with original inputs, downloaded human sources, earlier ZIPs and obsolete manuscript/build/candidate copies excluded. Exact identity, change and actual-view receipts are retained. A primary source for the exact Hinson GE2 function-ring assertion, a clearer original field qualifier at cote67 physical page86, and the missing algebra/Hom definitions for the held arithmetic clauses would move those entries. Work continues without awaiting a reply.
'''
note.write_text(body)
p=R/'records/CHECKPOINT_08_PREPARATION.json';assert not p.exists()
d={'prepared_at':now,'due_at':'2026-12-11T04:19:03+00:00','note_sha256':sha(note),'inventory_sha256':sha(R/'INVENTORY.tsv'),'states':dict(states),'tiers':dict(tiers),'admitted_chapters':7,'new_admitted_rows_since_checkpoint_07':84,'last_incoming_message':'005','formal_review_sha256':sha(R/'records/progress/REVIEW_04.json'),'next_formal_review_due':'2026-12-11T05:19:03+00:00'}
p.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
