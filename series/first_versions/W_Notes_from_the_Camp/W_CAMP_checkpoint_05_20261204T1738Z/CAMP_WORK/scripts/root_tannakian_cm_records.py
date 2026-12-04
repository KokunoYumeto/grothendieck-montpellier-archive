#!/usr/bin/env python3
"""Persist explicitly authored source readings and decisions, without inferred reading."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1]
R=P/'records'
def read(name):
    with (R/name).open() as f:
        z=list(csv.reader(f,delimiter='\t'))
    return z[0],z[1:]
def put(name,head,rows):
    with (R/name).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(rows)
def add(name,rows):
    h,old=read(name)
    keys={r[0] for r in rows}
    put(name,h,[r for r in old if r[0] not in keys]+rows)
h,rows=read('LITERATURE_ROOT.tsv')
for r in rows:
    if r[0].startswith('Milne, J. S. (2026, November7)'):
        r[1]='Neutral reconstructionII3.1–3.30; II5.1; torsorsII8.1–8.7; IV10.2 proof10.5; gerbe reconstructionV2.1–3.16; polarizations and Tate triplesVI3–13.4. Compatibility and central-square neutrality assertions corrected as separately checked.'
        r[3]='https://www.jmilne.org/math/Books/tcbook.pdf; complete printed91–107,117–126,159–161,202–204,217–223,251–273. IV10.1/10.3 general proof not fully read; VI13.5 proof only begins on273. III5 isocrystal example and VI13.3–13.4 complete.'
    elif r[0].startswith('Deligne, P., & Milne'):
        r[1]='Proposition4.6 sign/compatibility issue; Proposition4.11, Lemma4.15, Theorems4.16–4.17,4.22–4.25: semisimplicity, compact descent, general polarization classification and Hodge elements.'
        r[3]='https://www.jmilne.org/math/xnotes/tc2022.pdf; printed39–49 read completely. Proposition4.27 statement read but its proof on50 not read; the corresponding Milne2026VI9.1 proof was read.'
    elif r[0].startswith('van Hoften'):
        r[1]='TheoremI; Lemma2.3.2 and Theorem2.3.4 pp7–8; Theorem3.1.11 p11; Proposition4.1.8 p15; Theorem4.0.2 p12; Lemmas4.2.7 pp17–18,4.2.9 pp20–21 and4.2.10 pp21–22, all full proofs.'
        r[3]='https://hexagonmath.org/2610.00259v2; all four mathematical TeX sources read completely. Author-hosted25pagePDF fetched and exact theorem numbering checked; proof pages18,20–22 reread in PDF.'
    elif r[0].startswith('Madapusi'):
        r[0]="ChatGPT, & Claude. (2026, October13). Milne's rationality conjecture. Hexagon2610.00226v1. Contributor: Keerthi Madapusi."
        r[1]='Theorem1.1; Lemmas3.1–3.2; Proposition4.1, Lemma4.2, Theorem4.3, Corollary4.4; Theorem5.1 and AppendixA.1: full marked-transport and simultaneous-lifting proof.'
        r[3]='https://hexagonmath.org/2610.00226v1; entire1200line source read. Detailed rereading of64–208,254–300,435–560,596–862 before exposition. Published external inputs are attributed, not claimed locally rebuilt.'
put('LITERATURE_ROOT.tsv',h,rows)
# Update the producing script so a later regeneration cannot restore stale scope.
s=P/'scripts/root_source_records.py'
t=s.read_text()
t=t.replace('printed pp.91–93,106–107,117–118,251–272 read completely. Proposition13.3 proof not yet read beyond its beginning.',
 'printed pp.91–107,117–126,159–161,202–204,217–223,251–273 read completely. VI13.3–13.4 full proofs read; VI13.5 only begins on273.')
t=t.replace('pp.40–42 read and checked with a one-dimensional Hermitian example.',
 'pp.39–49 read completely; general compact-form classification and Hodge-element proofs followed. Proposition4.27 proof on50 not read.')
s.write_text(t)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
('Saavedra Rivano, N. (1971). Représentations linéaires de schémas en groupes affines. CRAS272,258–261.',
 'Matrix-coefficient reconstruction and group-morphism criteria, full four-page public offprint.',
 'sec:tannakian-reconstruction','Supplied public offprint119/070–073, French and English read again before writing.'),
('Saavedra Rivano, N. (1971). Tensor-catégories et dualité de Tannaka. CRAS272,389–392.',
 'Gerbes of fibre functors, general-base ind construction, Tate quotient; full four-page public offprint.',
 'sec:fibre-gerbes;sec:tate-triples','Supplied public offprint119/074–077, both languages; isocrystal reference followed to Milne2026.'),
('Saavedra Rivano, N. (1971). Polarisations des catégories tannakiennes: cas homogène. CRAS273,1144–1147.',
 'Weil forms, compatible classes, connected-band theorem and later general classification comparison.',
 'sec:tannakian-polarizations','Supplied public offprint119/062–065, both languages reread completely.'),
('Saavedra Rivano, N. (1971). Polarisations des catégories tannakiennes: cas gradué. CRAS273,1246–1248.',
 'Tate triples, central quotient and graded polarizations; central-square neutrality necessity fails independent GL2 check.',
 'sec:tate-triples','Supplied public offprint119/066–068 and following material069, both languages reread. Independent original Milne PDF check recorded.'),
('Hazama, F. (2003). On the general Hodge conjecture for abelian varieties of CM-type. PRIMS39(4),625–655.',
 'Proposition6.5 p644; Theorem7.13 and Corollary7.14.1 p650; Theorem8.3 p655 with full §§7–8. Character coefficients repair the overstrong Lemmas7.11–7.12 already flagged in the2026 source.',
 'sec:abelian-motives-current','https://www.jstage.jst.go.jp/article/kyotoms1969/39/4/39_4_625/_pdf/-char/en; pp625–628,632–637,641–655 read; proof hypotheses and auxiliary-power contractions distinguished.')
])
# One row per work, including the two previously combined current works.
h,rows=read('FIELD_ROOT.tsv')
rows=[r for r in rows if not r[0].startswith('van Hoften–Sempliner')]
for r in rows:
    if r[0].startswith('Madapusi2610'):
        r[0]='2610.00226v1'
        r[1]='2026-10-13'
        r[2]='Posted on Hexagon without refereeing; ChatGPT and Claude authors, Keerthi Madapusi contributor'
        r[3]='Include as a preprint claim with complete proof explanation and explicit external lifting inputs'
    if r[0]=='Milne Tannakian categories':
        r[5]='Complete proof ranges expanded throughVI13.4; both compatibility and central-square assertions independently counterchecked against original PDF pages.'
rows += [
['2610.00259v2','2026-10-18','Posted on Hexagon without refereeing; human-written with extensive ChatGPT Pro assistance','Include CM Hodge claim and full proof mechanism; established implications remain separately conditional on this input','sec:abelian-motives-current','All four theorem-source files read completely; author-hosted PDF exact theorem numbers checked; external theta inputs explicitly identified.'],
['Milne2026HTS','2026-11-29','Author-hosted report; older1999/2002 implication theorems published after refereeing','Include current implication chain; retain the signed primitive form from original2002 source','sec:abelian-motives-current','All11pages read;1999pp1–3,19–30 and2002all11pages checked at the complete proof locators.']
]
put('FIELD_ROOT.tsv',h,rows)
add('FIELD_ROOT_ADDITIONS.tsv',[
['Hazama2003CM','2003-12-31','Published after refereeing','Use auxiliary CM arrangement and codimension-two reduction; qualify false intermediate formulas already identified in2026 source','sec:abelian-motives-current','Original primary PDF complete relied proof ranges read and character-support calculation checked.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['ROOT:CM:Hodge2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','All four van Hoften–Sempliner proof files read; transfer, projector pairing, compactness, balanced theta characters, two-step constant term, real approximation and finite Fourier extraction followed. Unrefereed status retained; external representation-theoretic inputs explicit.'],
['ROOT:CM:rationality2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Entire ChatGPT–Claude source with marked-transport appendix read. Rational Lefschetz projection, sum/pullback stability, balanced determinant projector, invertible Rosati endomorphism, symplectic centralizer, Newton inequalities, admissible filtration and simultaneous marking followed.'],
['ROOT:CM:classical-implications','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Milne1999 Theorems6.1,7.1 full relied proofs and Milne2002 all11pages read; intrinsic commutative bands avoid a false neutral-category assumption. Tate invariants and primitive-polarization descent explained with exact hypotheses.'],
['ROOT:CM:E2-example','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','computation or formal certificate','Four-divisor intersection matrix determinant−4; basisH,a,b,c has Gramdiag(2,−2,−2,−2), checked with exact symbolic arithmetic. Point counts8overF5 and4overF3, Frobenius eigenvalue multiplicities4and6, and operator Euler characters computed directly.'],
['ROOT:CM:Hazama-kernel','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Original pp645–655 read; even characters generated by antipodal pairs, each odd character of weight≥3 has coefficient4 on a four-label vector indexed by two support entries. This establishes the required span without the source’s overstrong intermediate Lemma7.12.']
])
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
    f.write('\n## Tannakian and CM reading completed4December2026\nMilne2026 printed91–107,117–126,159–161,202–204,217–223,251–273 were read in the exact complete ranges recorded in LITERATURE. In particular VI13.3–13.4 are now fully read; VI13.5 proof is not. Deligne–Milne2022 pp39–49 and all four1971public notes119/062–077 were reread. Two false positivity/neutrality implications were independently confirmed by the documents reader and reserved in NEW_FINDINGS.\nFor r20 the raw119/208,209,230,232 were reread in both languages and66/002 in French (no English file exists). All four van Hoften–Sempliner TeX sources had been read completely; Introduction, Reduction and Theta were reread at full proof ranges, and the author-hosted25pagePDF was fetched for theorem numbers. Its pages18,20–22 were reread completely. The entire Madapusi-contributed ChatGPT–Claude source was previously read, with the key mechanism reread before writing; source authorship is preserved. MilneHTS all11pages were read, including separately retrieved pages4–5 after one truncated output; the signed pairing was checked against2002original pp2,6,9. Hazama2003 printed625–628,632–637,641–655 were newly read, including all of §§7–8 and the exact reduction theorem. Fetching is not counted as reading uninspected pages.\n')
print('Tannakian and CM source records updated.')
