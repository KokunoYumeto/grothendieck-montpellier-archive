#!/usr/bin/env python3
"""Records written from the root reader's completed source readings."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1]
R=P/'records'
def add(name,rows):
    with (R/name).open() as f:z=list(csv.reader(f,delimiter='\t'))
    keys={r[0] for r in rows}
    with (R/name).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(z[0])
        w.writerows([r for r in z[1:] if r[0] not in keys]+rows)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['Guillot, P. (2014). An elementary approach to dessins d’enfants and the Grothendieck–Teichmüller group. Enseign.Math.60,293–375.',
 'Theorems2.8,2.17,4.8,5.4,5.17–5.21 and Lemma5.10; exact pages refer to59page author preprint.',
 'sec:anabelian-bridge','https://arxiv.org/pdf/1309.1968; pp26–30,32–33,42–57 read completely. Previously truncated p53 reread separately. Original publisher metadata verified.'],
['Köck, B. (2014). Belyi’s theorem revisited. arXivmath/0108222v2.',
 'Theorem2.2 pp7–8; Proposition3.1 pp9–10; Theorem3.3 and Lemmas3.5–3.6 pp10–11. Full Belyi construction and marked descent.',
 'sec:anabelian-bridge','https://arxiv.org/pdf/math/0108222; entire13pages read. The attempted Belyi1980 PDF download returned non-PDF content and was not read as the article.'],
['Carlson, M., Haine, P.J., & Wolf, S. (2024). Reconstruction of schemes from their étale topoi. Author preprint; published2025 Selecta31,65 with revised title.',
 'Theorem4.1, Proposition4.8, Proposition4.14 and Theorem4.18 pp19–25: h-descent and point-function reduction. Use preprint numbering.',
 'sec:anabelian-bridge','https://peterjhaine.github.io/files/reconstruction_of_schemes_from_etale_topoi.pdf; pp1–3 and19–25 fully read. Later main proof pp26–34 not claimed read.'],
['Carlson, M., & Stix, J. (2026, September20). The étale topos reconstructs varieties over sub-p-adic fields. arXiv2410.22474v2.',
 'TheoremsA–F; Proposition3.17 in its introductory hyperbolic scope; Theorem4.1; Corollary5.7; Propositions6.4,6.8,6.11,6.15–6.16 and Theorem6.12, full proofs.',
 'sec:anabelian-bridge','https://arxiv.org/pdf/2410.22474v2; all26pages read, including every proof continuation. Constructible exceptional locus and nonseparated-target gluing corrected using December source.'],
['GPT-6 Astra. (2026, December4). Étale reconstruction over Galois fixed fields, after Carlson, Haine, Wolf and Stix. Hexagon2612.00381v1.',
 'Theorem3.1 and Lemmas3.2–3.3 pp5–6; Theorem4.5 with Lemma4.1/Propositions4.2–4.3 pp7–10; Lemma4.7/Proposition4.8/Corollary4.9 pp10–11; relative Theorem1.5 via §§6–7 pp14–18. Claims, not refereed theorems.',
 'sec:anabelian-bridge','https://hexagonmath.org/pdf/2612.00381v1; pp1–18 and68–70 read completely. pp15–16 reread after truncated output. Subsequent henselian proofs pp19–67 not read or used.'],
['Asayama, T. (2026, January15). Kummer-faithful fields with finitely generated absolute Galois group. arXiv2601.10298v1.',
 'Theorem1.4 with entire §§2–3 proof pp3–16; toral powered-root estimate and affine abelian-division measure calculation. External independence and torsion inputs identified.',
 'sec:anabelian-bridge','https://arxiv.org/pdf/2601.10298v1; all18pages read. pp7–14 separately reread after the first output was truncated.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
['arXiv2410.22474v2','2026-09-20','Preprint; complete source proof read',
 'Include both field and arithmetic-base reconstruction at the precise pinned/chivalrous scope','sec:anabelian-bridge',
 'All26pages read; Jacobian dimension argument, open-image Hom input, quasi-sections and descent followed; constructible-locus repair from2612.00381 retained.'],
['2612.00381v1','2026-12-04','Posted on Hexagon without refereeing; GPT-6 Astra OpenAI ChatGPT Pro; Claude Opus5.5 effort max prepublication check; no human check',
 'Include one-class criterion, number-field random fixed fields and central obstruction; include relative proof repair; subsequent henselian results excluded from reliance',
 'sec:anabelian-bridge','Complete pp1–18 read with full selected proofs; external Asayama18page proof also read. No assertion of independently rebuilding the source programs or later henselian arguments.'],
['arXiv2601.10298v1','2026-01-15','Preprint; full proof read',
 'Include exact Kummer-faithfulness input and its measure-proof mechanism','sec:anabelian-bridge',
 'All18pages read; full affine representations, not just torsion linear parts, are used for independence; countability and finite-extension quantifiers checked.'],
['arXiv2608.21232v1','2026-08-21','Preprint; abstract-level consideration',
 'Exclude separate family-of-hyperbolic-curves theorem from reliance because the topos theorem already supplies the selected arithmetic-base bridge',
 'sec:anabelian-bridge','Primary arXiv abstract and author publication page inspected; no proof reading claimed.'],
['arXiv2604.24898','2026-04-27','Preprint; abstract-level consideration',
 'Exclude separate elementary-anabelian-variety and stable cohomological injection theorem from this concrete punctured-line/topos treatment',
 'sec:anabelian-bridge','Primary arXiv abstract inspected; no proof reliance.'],
['arXiv2609.19053','2026-09-20','Preprint; abstract-level consideration',
 'Exclude contemporary double-star enumeration and extremal Belyi degree claims; classical polynomial example suffices',
 'sec:anabelian-bridge','Abstract only; no enumeration or mass theorem used.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['ROOT:anabelian:faithfulness','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run',
 'Full relied Guillot and Köck proofs read. Degree-two permutation pair gives genus0; explicit j=alpha curve and nonzero discriminant computed. Outer-action faithfulness separated from image characterization.'],
['ROOT:anabelian:CS2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check',
 'Entire26page revision read. Hyperbolic curve dichotomy, generalized Jacobian point extension, Mochizuki interface, topos quasi-sections, codimension-one DVR extension, normality and descent checked. Chapter uses constructible bad locus and affine gluing exactly as corrected in December source.'],
['ROOT:anabelian:fixed-fields2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check',
 'Complete selected proof ranges pp5–18 read: norm transfer of integrality; boundary trace; Picard divisibility; independent finite radicals; powered conjugate towers; commutator infinite order; central structural-comparison obstruction. No main theorem inferred from abstract.'],
['ROOT:anabelian:Asayama2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check',
 'Full18pages read, including all toral and abelian arguments. Affine radical independence, fixed torsion-subspace partition and Zywina c/l loss followed. Publication remains preprint; source external inputs are named.']
])
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## Arithmetic reconstruction,4December2026\nRaw119/138–140,142–143 and208,230–232 reread in both available languages; no private passage chosen. Carlson–Stix26pages read completely, CHW2024pp1–3/19–25 fully read, Guillot59page version pp26–30,32–33,42–57 fully read with53 separately recovered, Köck13pages fully read. Belyi1980 URL returned non-PDF HTML; it is not counted as reading. Newly posted2612.00381v1 pp1–18 and68–70 read completely; pp15–16 recovered separately. Asayama18pages fully read, with pp7–14 recovered separately. Recent source scopes and unrefereed status preserved. Hazama2003 title-page metadata additionally rechecked against actualPDF:PRIMS39,625–655.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026, reconstruction follow-up\nQueries: Carlson Stix Etale Reconstruction Z September2026 2410.22474v2; Guillot elementary introduction dessins enfants Grothendieck Teichmuller group2014; site:hexagonmath.org/2612.00381 etale reconstruction (recency7); site:arxiv.org/abs/2410.22474 2026(recency120); site:arxiv.org anabelian2026November(recency45). Primary arXiv version confirmed20September; authorPDF dated22September. The search discovered2612.00381v1 posted today; full relied proofs were then fetched/read.2608.21232and2604.24898 considered at abstract level and excluded as adjacent separate theorems. Belyi1980original fetch was unusable; Köck primary proof replaced it. Source bytes/hashes and exact used pages are separately recorded.\n')
print('Anabelian records saved.')
