"""Dated production admission of the two reviewed chapters; not tome completion."""
from pathlib import Path
import csv, json, hashlib, datetime

b=Path(__file__).resolve().parents[1]
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
audit=json.loads((b/'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
receipt={'completed_at_utc':now,'build_finished':audit['finished_at_utc'],
 'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',
 'chapters':[1,2], 'full_tome_complete':False,
 'viewed_current_physical_pages':{'TOME':[1,2,3,18,24,26,27], 'TOME_WITH_HIS_TEXT':[7,12]},
 'viewed_earlier_unchanged_chapter_pages':{'TOME':[8,16]},
 'result':'No clipping, collisions or illegible formulas in the inspected sample; both bilingual source blocks are now correctly aligned.',
 'hashes':{n:hashlib.sha256((b/n).read_bytes()).hexdigest() for n in ['TOME.tex','TOME.pdf','TOME_WITH_HIS_TEXT.pdf','chapters/excision.tex','chapters/cofibrations.tex','chapters/total_asphericity.tex','chapters/adjunctions_exact_squares.tex']}}
(b/'records/CHAPTERS_1_2_ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (b/'records/VISUAL_REVIEW.md').open('a') as f:f.write(f'''
## Corrected two-chapter editions — {now}

Both editions have 27 physical pages. The build finished at {audit['finished_at_utc']}.
The root actually viewed the current CC0 pages 1, 2, 3, 18, 24, 26 and 27,
and reader pages 7 and 12; the latter show the two complete matching
French/English blocks. Earlier inspected chapter pages 8 and 16 provide
additional samples of the unchanged mathematical pages. No clipping,
collision or illegibility was seen. The final logs have no overfull boxes,
missing characters or undefined references. This is a distributed visual
sample, not a claim that every page was viewed. The exact PDF and source
hashes are in CHAPTERS_1_2_ADMISSION.json. Chapter production is admitted at
this scope; the volume and its remaining inventory are incomplete.
''')
with (b/'GATES.md').open('a') as f:f.write(f'''
## Chapter 1 admission follow-up — {now}

The earlier mathematical gate assessment is retained without repeating its
passage-by-passage checks. Its production conditions are now met:
PROVENANCE.tsv covers all 18 statements and the tome; the abstract and
exact library links are present; the quote scan has no candidates; both
27-page editions compile with zero overfull boxes, missing characters and
undefined references. The root inspected the distributed sample recorded
in CHAPTERS_1_2_ADMISSION.json, including the corrected bilingual panels.
Chapter 1 is admitted at the precise 18-statement scope. The dated snapshot
of checkpoint 01 remains unchanged and is superseded for the two erroneous
English excerpt ranges. None of these production actions is reported as an
additional mathematical result.

## Chapter 2 — Homotopy Kan extensions and exact squares

Single chapter-level assessment and admission: {now}. Writer:
GPT-6 Astra (OpenAI), ChatGPT Pro mode, derivator_primary_sources. Reviewer:
GPT-6 Astra (OpenAI), ChatGPT Pro mode, root, distinct from that writer.
The completed targeted proof review is records/derivator_axioms/ROOT_REVIEW.md;
its eight events and primary-reading receipts specify the precise scope.
No human peer review or blind re-proof is claimed.

| Gate | Answer and evidence |
|---|---|
| 0. Human provenance | Groth, AGT 13 (2013), Definition 1.5 and Example 1.6 p. 322; Lemma 1.14 p. 327; Definition 1.15, Warning 1.16 and Lemma 1.17 p. 328; Proposition 1.18 and Lemma 1.19 p. 329; Proposition 1.20 pp. 329–330; Propositions 1.24 and 1.26 pp. 332–335. The root read the publisher PDF at these statements and proofs. Every one of the eight printed statements has a provenance row; Groth is named in the tome abstract and introduction. |
| 1. A result somebody wants | Readers can apply pointwise Kan formulas, fully faithful extensions, comma exactness and fibration base change with the right direction of the canonical comparison. The explicit converse distinguishes the hypotheses actually used. This answers three inherited explanatory scopes without admitting unrelated recollement or exceptional-adjoint claims. |
| 2. The idea | Adjunctions control cofinality; pointwise comma categories reduce extension units to endpoints. Cartesian and cocartesian lifts compare strict fibres to comma categories. The converse factors a functor through its comma fibration and uses the adjunction to recover the canonical pointwise map. |
| 3. The load-bearing step attacked | The distinct writer's proof was checked throughout, including all Hom-set directions, the pasting units/counits, and the adjoint to the comma comparison. Represented derivators of sets and opposite sets test endpoint converses. The empty-corner square of sets is a failing control for swapping the mate orientation. |
| 4. The right statement | The three base-change forms are equivalent under Der2 and Der3; the proof uses neither Der1 nor pointedness, stability or strongness. The fully faithful claim concerns the extensions, not restriction. Both fibration and opfibration placements are specified. The chapter makes no general assertion that taking a single mate preserves invertibility. |
| 5. Distance to known work | The main results are Groth's cited theorems with expanded canonical-map proofs. The converse's unused Der1 hypothesis and the concrete orientation test are deductions from those arguments, with no priority claim. The bounded external search is records/derivator_axioms/NEAREST_SEARCH.json; Maltsiniotis and Groth–Ponto–Shulman are related leads, not imported unread results. AI course pages supply no human provenance. |
| 6. A reader can use it | Definitions, eight stable labels, full proofs, variance conventions and the negative control are printed. The tome abstract states the conclusions and names Groth. No working EID appears in the chapter prose. The final build and visual samples are recorded in CHAPTERS_1_2_ADMISSION.json. |
| 7. The right length | Eight statements occupy one coherent chapter. Canonical-map identifications and the converse are expanded because an unspecified isomorphism would not prove the base-change assertion; routine adjoint consequences are concise. |
| 8. Reader cost | This is foundational material for the reference work and warrants no separate post. Its opening names the usable conclusions and mechanism; it is written as mathematical prose, with source credits at each use. |

Chapter 2 is admitted as a whole at this eight-statement scope. The full
tome remains incomplete. Whole-tome referee and expert/newcomer readings
are still required at eventual completion, not claimed by this record.
''')
# Add tome key to every event of the current run where a previous editor omitted it.
p=b/'CHECK_EVENTS.tsv';rows=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(rows[0])
for row in rows:
 if 'SERIES_BOOK_VI' in row['who'] and 'TOME_VI_B' not in row['who']:
  row['who']=row['who'].replace('SERIES_BOOK_VI','SERIES_BOOK_VI; TOME_VI_B')
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
# This is a production-state update, not a new verdict for the indexed rows.
p=b/'INVENTORY.tsv';rows=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(rows[0])
for row in rows:
 if row['source']=='printed statement' and row['status']:
  row['processing_state']='chapter admitted at stated scope; full volume incomplete'
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
with (b.parent/'PROGRESS_LEDGER.md').open('a') as f:f.write(f'''
## Two-chapter admission — {now}

Chapter 1 is admitted at its 18-statement scope. Chapter 2 has been written,
checked and admitted as a whole, with eight statements. Three additional
indexed scopes are decided: E:BISITE:F.1, E:DER_EDITORS_ANSWERS:I.6 and I.8.
The inventory now has 4,724 rows, with 27 indexed decisions and 26 printed
statements. These counts do not multiply a chapter theorem by its source
cross-references. The two PDFs have 27 pages each. Formal review time is
unchanged; no no-movement review has yet been held. The general strict
bifibration and strict-intermediate-localizer questions remain open.
''')
print(json.dumps(receipt,indent=2))
