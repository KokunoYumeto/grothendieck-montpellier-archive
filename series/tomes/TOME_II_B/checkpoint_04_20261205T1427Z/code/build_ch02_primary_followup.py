#!/usr/bin/env python3
"""Build source-audit aids only. Never modifies the manuscript or master ledgers.

Source readings are human-readable observations entered by /root/inventory.
Running this program is not a mathematical validation event.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent
RECORDS = ROOT / "records"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_tsv(path):
    with Path(path).open(newline="", encoding="utf-8") as f:
        r = csv.DictReader(f, delimiter="\t")
        return r.fieldnames, list(r)


def write_tsv(path, fields, rows):
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        w.writeheader()
        w.writerows(rows)


FIELDS, prior_rows = read_tsv(RECORDS / "CH02_CLASSICAL_SOURCES.tsv")
prior_by_id = {r["source_record_id"]: r for r in prior_rows}
new_rows = []


def source(sid, authors, year, title, publication, locator, path, url,
           hypotheses, content, scope, destination, status, limit):
    data = [sid, authors, year, title, publication, locator, path,
            sha(WORK / path), url, hypotheses, content, scope, destination,
            status, limit]
    new_rows.append(dict(zip(FIELDS, data)))


source("CH02-CS-BLOCH-37-FOLLOWUP", "Bloch, S.", "1979",
       "Torsion algebraic cycles and a theorem of Roitman",
       "Compositio Mathematica,39(1),107–127",
       "Proposition3.7 and preceding domain/torus definition, printed pp.116–117",
       "tmp_sources/bloch1979.pdf", "https://www.numdam.org/article/CM_1979__39_1_107_0.pdf",
       "X smooth projective over C; l-primary torsion classes with zero integral homology class; compatible roots exp(2πi/l^ν).",
       "The Abel–Jacobi-induced torsion map ψ_l^i equals Bloch λ_l^i on CH^i(X)(l)_0.",
       "Fresh visual reading of printed pp.116–117, including the complete local proof; images bloch1979-index10.png and index11.png. Earlier reading is retained in CH02-CS-BLOCH-37.",
       "Required characteristic-zero Abel–Jacobi route for lem:bce-torsion-kernel, alongside the uniform specialization route",
       "Primary statement and complete local proof read; application is a separate deduction",
       "The earlier optional-branch designation is superseded. The torus torsion maps through the torsion-free odd integral lattice; it is not all H^(2i−1)(Q_l/Z_l(i)) when H^(2i)(Z_l(i)) has l-torsion. Restriction to algebraically trivial cycles lands in J_a, not necessarily the full J.")

source("CH02-CS-FGA-12", "Grothendieck, A.", "1961, May",
       "Techniques de construction et théorèmes d'existence en géométrie algébrique IV: Les schémas de Hilbert",
       "Séminaire Bourbaki,no.6,Exposé221,249–276",
       "Definition1.1 and Proposition1.2(i)–(ii), source pp.251–253; supplied lines98–194",
       "source/latex_sources/FGA_FR/current/fr/221.tex", "https://www.numdam.org/item/SB_1960-1961__6__249_0/",
       "Noetherian S, X proper over S; bounded classes of coherent sheaves on geometric extensions of fibres.",
       "Kernels, cokernels, images and extensions of morphisms between two bounded families form bounded families.",
       "Definition, full Proposition1.2 and its displayed local proof read in supplied TeX; no original scan read.",
       "prop:bce-bounded-k, bounded kernels in the common-translate step",
       "Primary supplied-text statement and local proof verified",
       "The proof imports flat stratification and relative Hom/Ext base-change results; no fresh audit of those foundations. Page locators are source pagination.")

source("CH02-CS-FGA-21", "Grothendieck, A.", "1961, May; corrected1962",
       "Techniques de construction et théorèmes d'existence en géométrie algébrique IV: Les schémas de Hilbert",
       "Séminaire Bourbaki,no.6,Exposé221,249–276",
       "Theorem2.1, source p.254, lines247–263; preceding context216–243; following sufficiency discussion265ff; Erratum p.302",
       "source/latex_sources/FGA_FR/current/fr/221.tex", "https://www.numdam.org/item/SB_1960-1961__6__249_0/",
       "X projective over Noetherian S with relatively very ample O(1); classes of coherent sheaves on fibres.",
       "Boundedness is equivalent to being quotients of one coherent source, which can be O(−n)^N, with finitely many Hilbert polynomials.",
       "Statement, preceding necessity argument and beginning of sufficiency discussion read; complete Theorem2.2 proof not claimed. Published correction separately read in supplied e221.tex.",
       "prop:bce-bounded-k, uniform quotient and finite-polynomial criterion",
       "Exact corrected statement verified; known erratum credited",
       "Original displayed 'il faut' is corrected by Grothendieck's 1962 erratum to 'il faut et il suffit'. A Hilbert-polynomial bound alone does not bound arbitrary bundles.")

source("CH02-CS-FGA-31-32", "Grothendieck, A.", "1961, May",
       "Techniques de construction et théorèmes d'existence en géométrie algébrique IV: Les schémas de Hilbert",
       "Séminaire Bourbaki,no.6,Exposé221,249–276",
       "Theorems3.1–3.2, source pp.259–260; supplied lines466–575",
       "source/latex_sources/FGA_FR/current/fr/221.tex", "https://www.numdam.org/item/SB_1960-1961__6__249_0/",
       "Projective X over Noetherian S; coherent source F; locally Noetherian S-schemes in the stated functor; flat coherent quotients; fixed Hilbert polynomial for3.2.",
       "Quot is represented by a disjoint sequence of projective schemes; the fixed-polynomial Quot is projective.",
       "Definitions, both statements and opening construction read through line575; full Quot construction proof not read.",
       "prop:bce-bounded-k, finite union of Quot parameter spaces",
       "Primary statement/hypothesis verification; bounded proof scope",
       "Locally free quotient families use a further open restriction. Theorems do not assert that every coherent quotient is a vector bundle.")

source("CH02-CS-FGA-ERRATUM", "Grothendieck, A.", "1962",
       "Erratum à l'exposé no.221", "Séminaire Bourbaki,no.7,p.302",
       "First correction: original p.6, Theorem2.1, third line; supplied e221.tex lines17–18",
       "source/latex_sources/FGA_FR/current/fr/e221.tex", "https://numdam.org/item/SB_1961-1962__7__302_1/",
       "Correction to the displayed statement of FGA221 Theorem2.1.",
       "The boundedness conditions are necessary and sufficient.",
       "Entire supplied one-page erratum read; Numdam bibliographic entry opened; original scan not read.",
       "Known source correction credited in bounded-K0 discussion and bibliography",
       "Published prior correction verified; no project priority claim",
       "Other corrections in the erratum are outside the present application. Source pagination, not a claim that the original scan was viewed.")

source("CH02-CS-BLOCH1984-41", "Bloch, S.", "1984",
       "Algebraic cycles and values of L-functions", "Journal für die reine und angewandte Mathematik,350,94–108",
       "Geometric algebraic-equivalence quotient pp.94–95; Theorem3.4 p.102; Theorem4.1 and entire local argument p.104",
       "tmp_sources/bloch1984_cycles_lfunctions.pdf", "https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0350/LOG_0009.pdf",
       "Fermat quartic C:T0^4+T1^4=T2^4 over Q; J=Jac(C); Ceresa difference for an embedding of C in J; geometric algebraic equivalence.",
       "The Fermat-quartic Ceresa class has infinite order modulo algebraic equivalence.",
       "Original scan visually read on pp.94–95,99,102–104. Complete local §4 proof read, but its earlier arithmetic and motivic inputs from §§1–3 were not completely audited.",
       "prop:bce-tau-counter; numerical-versus-usual-τ obstruction over Qbar and C",
       "Primary theorem/identity and local proof verified; imported arithmetic remains explicit",
       "The all-dimensions/codimensions extension uses a separate projective-space left inverse. Preservation under algebraically closed extension is a separate specialization deduction. Do not replace usual τ by an undefined historical relation.")

source("CH02-CS-BLOCH1984-31", "Bloch, S.", "1984",
       "Algebraic cycles and values of L-functions", "Journal für die reine und angewandte Mathematik,350,94–108",
       "Lemma3.1 and proof, printed p.99",
       "tmp_sources/bloch1984_cycles_lfunctions.pdf", "https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0350/LOG_0009.pdf",
       "Same Fermat quartic over Q; E:y²=x³−x and E′:y²=x³+x.",
       "The displayed map induces an isogeny J(C)→E×E×E′ of degree a power of2.",
       "Full lemma and proof visually read on printed p.99.",
       "Optional geometric description of the explicit numerical-versus-τ example",
       "Primary statement and local proof verified",
       "This isogeny is not needed for the bare projective-space propagation theorem. Its use does not certify the full CM arithmetic argument in the article.")

def stacks(sid, tag, title, locator, hypotheses, content, scope, destination, limit):
    source(sid, "The Stacks Project Authors", "accessed2026-12-05", title,
           "The Stacks Project", locator, f"tmp_sources/stacks_{tag}_ch02.html",
           f"https://stacks.math.columbia.edu/tag/{tag}", hypotheses, content,
           scope, destination, "Official primary page read; HTML receipt hashed", limit)


stacks("CH02-CS-STACKS-0DPC", "0DPC", "Quot and Hilbert spaces",
       "Lemma108.6.3, tag0DPC",
       "Proper finitely presented f:X→B of algebraic spaces; finitely presented F; relatively ample invertible L; fixed polynomial P.",
       "Quot^P is proper over B.", "Full statement and displayed proof read.",
       "Modern corroboration for prop:bce-bounded-k",
       "This lemma states properness; use FGA221 Theorem3.2 for projectivity in the projective scheme case. Linked Lemma108.6.2 proof not separately audited.")
stacks("CH02-CS-STACKS-0CZR", "0CZR", "Critère de platitude par fibres",
       "Lemma37.16.8, tag0CZR; preceding Lemma37.16.7 read in section039A",
       "X→S locally of finite presentation; F finitely presented and S-flat.",
       "The locus where F is locally free is open and compatible with arbitrary base change.",
       "Full37.16.8 statement/proof and37.16.7 proof read; preceding fibre-flatness criterion also inspected in039A.",
       "Open bundle locus in the Quot parameter spaces of prop:bce-bounded-k",
       "Properness of X×Q→Q then makes the bad-fibre image closed: this last parameter-open step is a separate immediate deduction. The current record does not claim a new named Quot theorem.")
stacks("CH02-CS-STACKS-0FED", "0FED", "Calculating some classes",
       "Section42.55, Lemmas42.55.1–42.55.4",
       "Regular closed immersion of constant codimension r in the relevant Chow setup; quasicompactness/component hypotheses as stated; apply to smooth projective X.",
       "The first nonzero localized Chern term is (−1)^(r−1)(r−1)! times the regular-immersion class; lower terms vanish.",
       "All four statements and their displayed proofs read on the official page.",
       "prop:bce-factorial",
       "The source itself leaves some deformation/Koszul details omitted. Extending from a regular open of an integral subvariety uses Chow localization; surjectivity of ρ is an additional devissage step.")
stacks("CH02-CS-STACKS-02RV", "02RV", "Rational equivalence",
       "Lemma42.19.3, section42.19, tag02RV",
       "Scheme locally of finite type in the stated Chow setup; closed reduced complement Y of an open U.",
       "CH_k(Y)→CH_k(X)→CH_k(U)→0 is exact.",
       "Definition42.19.1, Lemma42.19.3 and its complete displayed proof read.",
       "prop:bce-factorial and prop:bce-pencil; open complement and generic-fibre restriction",
       "The introductory 'coarsest' adequate-equivalence sentence is an acknowledged wording issue (comment11724,Aug30,2026); it is not used. No left injectivity is asserted.")
stacks("CH02-CS-STACKS-0FDQ", "0FDQ", "Chow groups and K-groups",
       "Lemmas42.23.2–42.23.4, section42.23, tag0FDQ",
       "Coherent support-dimension filtration in the stated Chow setup; smooth projective X permits passage from G0 to K0.",
       "Generic-length devissage identifies the cycle layer, and rational equivalences map to zero in the broader coherent K-group quotient.",
       "All displayed proofs of42.23.2–42.23.4 read, including denominator-ideal argument.",
       "ρ_i:CH^i→gr_F^i K0 in prop:bce-factorial",
       "The stated target is K0(Coh_≤k+1/Coh_≤k−1), not literally gr_F K0; compose to the support-filtration quotient. A sign-reversed divisor display in42.23.4 is separately flagged; its vanishing conclusion is unaffected.")
stacks("CH02-CS-STACKS-02TS", "02TS", "Affine bundles",
       "Lemmas42.32.1–42.32.2, section42.32, tag02TS",
       "Flat locally trivial affine-space bundle for42.32.1; associated line bundle for42.32.2.",
       "Affine-bundle pullback is surjective; line-bundle pullback is an isomorphism. Iteration gives CH(C)≅CH(C×A^j).",
       "Both statements and complete displayed proofs read.",
       "prop:bce-pencil, surjection CH(C)→CH(C_{k(S)}) when S is rational",
       "The generic-field surjection follows by closure over an affine open and localization. It does not apply to an arbitrary nonrational parameter base.")

source("CH02-CS-ACMV-PARAMETERS", "Achter, J. D.; Casalaina-Martin, S.; Vial, C.", "2023",
       "A functorial approach to regular homomorphisms", "Algebraic Geometry,10(1),87–129; DOI10.14231/AG-2023-003",
       "Proposition4.4,p.104; immediately preceding context and its full short proof; bibliography ACV19b,p.126",
       "tmp_sources/acmv_regular2023.pdf", "https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf",
       "Finite-type X over K; algebraically trivial class over K^sep. The abelian-parameter conclusion assumes that the curve parameter can be chosen smooth projective over K.",
       "Ordinary algebraic equivalence is represented by a smooth quasiprojective curve; a projective curve parameter can be replaced by an abelian variety parameter with a fibre difference from zero.",
       "Complete published statement and its short proof read; the proof cites the authors'2019 parameter-space paper rather than reproducing those arguments.",
       "Known ordinary Chow parameter input for algebraically trivial cycles; distinguish the new N-ideal restriction",
       "Exact opened modern primary statement verified; earlier theorem proof remains imported",
       "Credits ACV2019, Parameter spaces for algebraic equivalence, IMRN2019(6),1863–1893, DOI10.1093/imrn/rnx178, Theorem4.11/Proposition3.14. The original Prop3.14 is now separately read in CH02-CS-ACMV2019-PARAMETERS; Theorem4.11 is not added to this worker's read scope. Proposition4.4 alone does not prove preservation of N or the integral P^i multiplier theorem.")

source("CH02-CS-ACMV2019-PARAMETERS", "Achter, J. D.; Casalaina-Martin, S.; Vial, C.", "2019; arXivv3 stamp October16,PDF internal date October17",
       "Parameter spaces for algebraic equivalence", "International Mathematics Research Notices,2019(6),1863–1893; DOI10.1093/imrn/rnx178",
       "Theorem1,p.1; Proposition3.14 and local proof,pp.9–10; TheoremA.1 and local proof,pp.17–18; teammate also opened Proposition3.5,p.5 and Lemma3.8,p.6",
       "tmp_sources/ch02_acmv_parameter_spaces_1610.06586v3.pdf", "https://arxiv.org/pdf/1610.06586v3",
       "Finite-type X over a perfect field for equivalence of all ordinary integral algebraic-triviality parameter notions; projective-curve-to-abelian step itself over arbitrary K; marked curve interpolation has the distinct assumptions ofA.1.",
       "Known ordinary Chow algebraic equivalence admits smooth projective curve or abelian variety parameters over perfect fields.",
       "Current-run teammate receipt CH02_BASIC_ALB_PRIMARY_INPUTS.json read. Inventory then directly read PDFp.1,pp.9–10 and17–18, including complete displayed local proofs of3.14 andA.1; foundational cited theorems not re-proved.",
       "Known ordinary parameter reduction cited before the new N-ideal restriction",
       "Primary statement directly matched; named-worker wider bounded scope preserved",
       "Does not establish equality of the newly defined Albanese-kernel relation ideals. arXiv stamp16Oct2019 and internal date17Oct2019 are both retained. No full independent proof certification or priority claim.")

source("CH02-CS-WALKER-FOLLOWUP", "Walker, M. E.", "2007",
       "The morphic Abel–Jacobi map", "Compositio Mathematica,143(4),909–944; DOI10.1112/S0010437X07002278",
       "Definition3.1/Proposition3.3 and ensuing exact sequence,pp.915–917; Theorem4.22,pp.925–926; Proposition5.4/Example5.5,p.928; Theorem5.7,pp.930–931; Corollary5.9/Remark5.10,p.932",
       "tmp_sources/walker2007.pdf", "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4A44146CE680F4F3C857048FDEDD9F48/S0010437X07002278a.pdf/the-morphic-abel-jacobi-map.pdf",
       "Complex projective varieties; smoothness for all-Chow-correspondence functoriality and the final finite-dimensional abelian varieties; Walker's Lawson IMHS convention.",
       "Countable IMHS Jacobian, right exactness, Lawson weight range, algebraic-cycle surjectivity, arbitrary Chow-correspondence naturality, and the factorization through coniveau then ordinary algebraic Jacobian.",
       "Fresh selected text read on915–917,925–926,928,930–932; complete local5.7 proof read and931 visually inspected. Earlier teammate full listed local readings remain separately recorded.",
       "prop:bce-morphic; also exact AJ/Albanese correspondence bridge for the characteristic-zero torsion route",
       "Fresh bounded primary rereading plus preserved teammate receipts",
       "No extra Tate twist on L_rH_(2r+1). Only J_W→J_a is asserted to be an isogeny. General-family iff and nontorsion detection are separate deductions using strictness/countability, not the literal statement of5.7.")

source("CH02-CS-WALKER-RIGHT-EXACT", "Walker, M. E.", "2007",
       "The morphic Abel–Jacobi map", "Compositio Mathematica,143(4),909–944",
       "Printed p.917 six-term exact sequence; p.931 proof of Theorem5.7(1)",
       "tmp_sources/walker2007.pdf", "https://doi.org/10.1112/S0010437X07002278",
       "Short exact sequence of IMHSs; Ext^n_IMHS(Z(0),−)=0 for n≥2 as stated onp.916.",
       "J=Ext^1_IMHS(Z(0),−) is right exact; surjections induce quotient maps of the Jacobian topological groups.",
       "p.917 exact sequence and surrounding paragraph read; p.931 literal left-exact wording visually inspected.",
       "Correct justification of morphic-Jacobian surjectivity; REPORT source-error receipt",
       "Printed internal wording discrepancy verified; mathematical use repaired by source's own correct statement",
       "p.931 says left-exact while applying preservation of surjections; use p.917's right-exact statement. This audit makes no priority claim for noticing the slip.")

new_ids = {r["source_record_id"] for r in new_rows}
kept = [r for r in prior_rows if r["source_record_id"] not in new_ids]
for r in kept:
    if r["source_record_id"] == "CH02-CS-BLOCH-37":
        r["chapter_destination"] = "Characteristic-zero Abel–Jacobi branch in531–565; required alongside specialization by current task"
        r["correction_or_limit"] = "Historical initial-map note called this branch optional because specialization avoids the additional AJ input; current instruction supersedes that designation. Preserve both methods. Fresh full local rereading and exact target are in CH02-CS-BLOCH-37-FOLLOWUP."
write_tsv(RECORDS / "CH02_CLASSICAL_SOURCES.tsv", FIELDS, kept + new_rows)

FAMILY_FIELDS = ["statement_id", "source_label", "source_locator", "classical_input_ids", "exact_primary_locators", "verified_scope", "own_step_or_remaining_obligation", "omitted_or_unavailable_scope", "status"]
_, statement_rows = read_tsv(RECORDS / "STATEMENTS_ONLY_CH02.tsv")
statements = {r["source_label"]: r for r in statement_rows[:16]}
families = []


def family(label, ids, locators, verified, own, omitted, status):
    r = statements[label]
    families.append(dict(zip(FAMILY_FIELDS, [r["statement_id"], label, r["source_locator"], ids, locators, verified, own, omitted, status])))


family("prop:bce-ideal", "CH01 correspondence calculus; CH02-CS-ACMV-MINIVERSAL (scope aid)",
       "Already opened Chapter1 correspondence calculus; Albanese/Picard universal-property definitions; no dedicated external theorem for this newly defined quotient",
       "Projection/push-pull identities are classical; quotient N is defined by projective parameter Albanese kernels.",
       "Prove the ideal and correspondence stability, N⊂CH_alg, divisor endpoint and zero-cycle endpoint from the actual definition. Identity parameter gives the reverse top-degree inclusion.",
       "A source audit does not establish these formal quotient claims; no all-n nonproper Suslin theorem is imported.",
       "Formal reproof required; classical calculus already scoped")
family("prop:bce-squarezero", "CH02-CS-ACMV2019-PARAMETERS;CH02-CS-ACMV-PARAMETERS;CH02-CS-CP-18;CH02-CS-CP-19;CH01 abelian variety inputs",
       "ACMV2019 Theorem1,p.1/Proposition3.14,pp.9–10; ACMV2023 Proposition4.4,p.104, ordinary curve/abelian parameter theorem; divisibility of abelian-variety points; Charles–Poonen1.8/1.9 only for finite-field support step",
       "Multiplication on abelian varieties is surjective on points over an algebraically closed field, including the characteristic; images of curve Jacobians generate algebraically trivial cycles.",
       "Rectangle zero-cycles on products of parameters have zero Albanese; prove the product statement and cancel the τ multiplier using divisibility.",
       "No claim that Chow itself is torsion-free; no generic numerical=τ conclusion.",
       "Formal quotient reproof required; finite-field deduction separately scoped")
family("thm:bce-mumford", "CH02-CS-MUMFORD-BOUNDED",
       "Mumford1969,p.196 condition(2),p.200 unnumbered theorem/proof to203,corollary203",
       "Smooth complete complex surface with p_g>0 has no fixed-degree symmetric-power difference parametrization of CH0^0.",
       "For K3 invoke its q=0 separately and identify the parameter-kernel consequence; use ≤n in the isotropic bound.",
       "No complete-paper foundations audit; no assertion over arbitrary fields.",
       "Exact classical statement and local proof already read")
family("prop:bce-parameter", "CH02-CS-ACMV2019-PARAMETERS;CH02-CS-ACMV-PARAMETERS;CH02-CS-ACMV-MINIVERSAL (comparison only)",
       "Opened ACMV2023 Prop4.4/Lemma4.7,pp.104–106 concern regular maps; they are not the literal multiplier theorem for arbitrary P^i",
       "A projective parameter maps through its Albanese after the prescribed quotient; suitable curve correspondences supply an isogeny onto that Albanese.",
       "Construct the finite multiplier W and prove τ-invariance. Do not invoke a regular-representative theorem for an unproved regular structure on P^i.",
       "Precise curve/isogeny realization is a current proof obligation; no claim that m=1 or prime-to-p is automatic.",
       "Own construction required; external miniversal theorem not substituted")
family("prop:bce-regular", "CH02-CS-ACMV-MINIVERSAL;CH02-CS-ACMV-SAITO;CH02-CS-ACMV-EX49",
       "ACMV2023 Definitions4.1–4.2,pp.103–104; Lemma4.7/proof104–106; Cor4.8,106; Prop5.3/proof110",
       "Pointwise surjective regular homomorphism has a miniversal cycle giving positive multiplication; bounded dimensions of all such targets characterize representability.",
       "Use pointwise surjectivity and isogeny, not a functor epimorphism or universal identity cycle. Explain target-dimension criterion at this exact scope.",
       "Original Murre1985 Lemma1.6.2/Cor1.6.3/Prop2.1 and Saito1979Th2.2 are credited by opened ACMV, not independently opened here. Prop4.9 printed example has a codimension error.",
       "Modern primary proofs fully read locally; historical originals unavailable in this audit")
family("prop:bce-torsor", "CH02-CS-TWIST-A;CH02-CS-TWIST-21-25;CH02-CS-TWIST-32;CH02-CS-TWIST-33;CH02-CS-BW-45;CH02-CS-BW-311-47",
       "ACMVtwistv2,ThA,p.2/proof3–4; Props2.1,2.3,2.5/Remark2.4,pp.5–8; two-quadricsTh3.2/Remark3.3,pp.11–14; BWv5Th4.5,pp.40–42 and4.7,42–43",
       "Smooth proper X/K and Galois-equivariant regular map over K^s; smooth geometrically connected parameter gives a B-torsor and morphism; Baer sum.",
       "Keep left/right Galois action conventions consistent; distinguish the arbitrary-field BW theorem from the perfect-field alternate proof.",
       "No full audit of Chow-group-scheme/intermediate-Jacobian foundations. The alternate imperfect odd-characteristic extension does not cover imperfect characteristic2.",
       "Exact local classical statements/proofs previously read")
family("thm:bce-cylinder", "CH02-CS-BLOCH-35;CH02-CS-BLOCH-38;CH02-CS-BLOCH-39;CH02-CS-BLOCH-42;CH02-CS-ACMV-TORSION;CH02-CS-ACMV-KUMMER;CH02-CS-SGA-XV21;CH02-CS-SGA-XVI21",
       "Bloch1979Props3.5,p.115;3.8,117–118;3.9,118–119;Th4.2,119; SGA4XV2.1/source192 andXVI2.1/source213; ACMVblochmap P:Kummer/P:Rojtman",
       "Prime-to-characteristic torsion Bloch correspondence and zero-cycle/Albanese comparison; smooth proper finite-coefficient base change; H1 of an abelian variety is torsion-free.",
       "Use the actual integral u_Z=0 premise, prove torsion-kernel vanishing, take Tate modules modulo source cohomological torsion, and use duality plus torsion-free H1 target for integral transpose zero.",
       "No p-primary import; no assertion all odd integral cohomology is torsion-free; old Bloch4.1 is an announcement rather than the proved required prime-to-p input.",
       "Classical bridges verified; own cylinder proof and both supporting routes remain separately recorded")
family("lem:bce-torsion-kernel", "CH02-CS-BLOCH-37-FOLLOWUP;CH02-CS-BLOCH-38;CH02-CS-BLOCH-42;CH02-CS-CP-18;CH02-CS-CP-19;CH02-CS-WALKER-FOLLOWUP",
       "Bloch1979Prop3.7,pp.116–117;Prop3.8,117–118;Th4.2,119; Charles–PoonenTh1.8/Cor1.9,authorp.4; WalkerProp5.4/Ex5.5,p.928 andTh5.7(4),930–931",
       "AJ torsion comparison only for integral-homologically trivial l-primary torsion; specialization compares full Q_l/Z_l target; finite-field degree-zero cycles are torsion by normalized curve/Jacobian deduction.",
       "Retain both characteristic-zero AJ/Albanese functoriality route and uniform finite-field specialization of the entire finite relation and its annihilating witness.",
       "Generators of N need not be torsion before specialization. J_a is not all J and Jacobian torsion is not all torsion-coefficient cohomology. BlochTh4.2 full proof not freshly audited by this worker.",
       "Both proof routes required; exact primary targets and limits verified")
family("prop:bce-morphic", "CH02-CS-WALKER-IMHS;CH02-CS-WALKER-AJ;CH02-CS-WALKER-FOLLOWUP;CH02-CS-WALKER-RIGHT-EXACT",
       "WalkerDef3.1/Prop3.3,915–917;Th4.22,925–926;Def5.2/Th5.3,927;Ex5.5,928;Th5.7,930–931;Cor5.9/Remark5.10,932",
       "Full morphic Jacobian is a countable-inductive MHS quotient; correspondence naturality and surjections through J_W to J_a; finite last isogeny only.",
       "Prove descent through N and the general-family iff/nontorsion consequence using strictness/countability. Use right exactness fromp.917 in the surjectivity step.",
       "Full morphic target need not be finite dimensional. No extra Tate twist. Prior saved independent sixfold proof only covers a fixed elliptic case; later general-family comparison is disclosed.",
       "Primary input verified; general-family deduction requires its own current proof")
family("thm:bce-sixfold", "CH02-CS-FRIEDLANDER-34;CH02-CS-WALKER-61;CH02-CS-NAGEL-511;CH02-CS-NAGEL-313",
       "Friedlander2000Th3.4,p.1082/proof1093–1097; Walker2007Th6.1/6.2,933–934; Nagel2004Th5.11,authorp.35",
       "Existence and morphic suspension input; uniform effective connectivity at stated multidegree and c≤n hypotheses.",
       "Keep existential proof separate from effective d=14/d≥11 proof and prescribed-point transport; exact completed comparisons are in sixfold_comparison.md.",
       "WalkerFri00b4.5 locator is misnumbered; Nagel2002 omitted c≤n. No source receipt alone proves stronger degree/point clauses.",
       "Existing named-worker primary receipts reused; no broad duplicate source audit")
family("prop:bce-bounded-k", "CH02-CS-FGA-12;CH02-CS-FGA-21;CH02-CS-FGA-31-32;CH02-CS-FGA-ERRATUM;CH02-CS-STACKS-0CZR",
       "FGA221Def1.1/Prop1.2,source251–253;Th2.1,254 +1962Erratum302;Th3.1/3.2,259–260; Stacks37.16.7–8,tag0CZR",
       "Fixed quotient source plus finite Hilbert polynomials is bounded; bounded kernels remain bounded; fixed-polynomial Quot is projective; free-fibre locus is open.",
       "For H=O(−n)^N and kernel R of H→G, ξ+[H]=[F⊕R]; uniformly bound R and hence choose a fixed B. Local-free-locus open follows by proper image of the bad locus.",
       "No bound from Hilbert polynomial alone. Full Quot construction and all EGA flatness foundations not reread. FGA2.1 sufficiency is a known erratum.",
       "All named classical inputs now exactly located and read in bounded scope")
family("prop:bce-factorial", "CH02-CS-STACKS-0FED;CH02-CS-STACKS-0FDQ;CH02-CS-STACKS-02RV",
       "Stacks42.55.1–4/tag0FED;42.23.2–4/tag0FDQ;42.19.3/tag02RV",
       "Regular-immersion leading Chern coefficient, cycle-layer devissage and rational-relation killing, Chow localization.",
       "Extend from a regular open via codimension support; apply Whitney additivity; show ρ is surjective, then rational isomorphism and surface integral specialization.",
       "0FDQ intermediate K-group is not literally gr_F. Do not claim a general integral Chow/K0 isomorphism. Source proofs retain stated omitted details.",
       "Exact classical inputs read; filtered-Chern deduction separate")
family("prop:bce-pencil", "CH02-CS-STACKS-02RV;CH02-CS-STACKS-02TS",
       "Stacks42.19.3/tag02RV;42.32.1–2/tag02TS; already scoped proper/flat push-pull calculus",
       "Localization separates exceptional support; affine-space pullback and closure give the needed surjection over a purely transcendental field.",
       "Use E=C×S and rational j-fold S; in the generic fibre Cη is a divisor, so its Gysin shift is1, independently of j.",
       "Does not establish a formula for arbitrary fibrations or nonrational bases; does not complete the manuscript's cusp/node sketches.",
       "Exact classical ingredients read; typed source correction is a separate direct argument")
family("thm:bce-matsusaka", "CH02-CS-KLEIMAN-46;CH02-CS-KLEIMAN-313",
       "SGA6XIIITh4.6,printed645–647;Def4.4;Th3.13,source641–643",
       "Line bundles on a proper scheme over an algebraically closed field: usual τ-triviality, preservation of every coherent Euler characteristic, and numerical triviality are equivalent.",
       "Specialize to smooth projective X and keep extra hypotheses on stronger Hilbert-polynomial/intersection variants.",
       "Matsusaka's original was not read; credit the traditional theorem through the exact opened Kleiman source. No all-codimension extension.",
       "Exact statement/proof previously checked against original scan")
family("prop:bce-tau-counter", "CH02-CS-BLOCH1984-41;CH02-CS-BLOCH1984-31",
       "Bloch1984pp.94–95,Th3.4p.102,Th4.1/full local argumentp.104; optional Lemma3.1p.99",
       "Explicit Fermat-quartic Ceresa cycle is of infinite order modulo geometric algebraic equivalence.",
       "Inversion acts trivially in degree4, giving numerical triviality. Propagate with z·h^(i−2) on J×P^(n−3) and left inverse multiply h^(n−i−1),push. Explain algebraically closed-extension invariance separately.",
       "Earlier arithmetic proof of nonzero β5 remains imported. No claim over Fbar_p follows. Historical undefined τ is not silently assigned this modern meaning.",
       "Explicit primary input newly verified; formal propagation remains own proof")
family("thm:bce-quintic", "CH02-CS-CLEMENS-02;CH02-CS-CLEMENS-01;CH02-CS-GRIFFITHS-1969-UNAVAILABLE",
       "Clemens1983Th0.2,p.19;Eq0.1,p.19;generic definitionp.20;concluding argument36–37",
       "Very-general smooth complex quintic has infinite-dimensional rational AJ image; Eq0.1 attributes vanishing on algebraically trivial cycles to Griffiths.",
       "Deduce infinite rational Griffiths rank using0.1+0.2, then the algebraic-equivalence Lefschetz/Gysin/open quotient failures with stated coefficients.",
       "Cor0.3 non-finite generation alone is insufficient. Correct Griffiths1969 original was not obtained; IAS PDF is a different1968 work. Full Clemens degeneration proof not reread.",
       "Primary Clemens input checked; direct Griffiths-original verification unavailable")

write_tsv(RECORDS / "CH02_SIXTEEN_FAMILY_SOURCE_BRIDGES.tsv", FAMILY_FIELDS, families)

# The bibliography fragment is deliberately separate from the root bibliography.
entries = []


def bib(kind, key, **data):
    # Render readable notes while leaving keys, URLs and mathematical names intact.
    if "note" in data:
        note = data["note"]
        note = re.sub(r"\b(Theorems?|Lemmas?|Propositions?|Corollary|Definition|Remark|Example|Section|December|May|August|October|February)(?=[0-9A-Z])", r"\1 ", note)
        note = re.sub(r"\b(pp?\.)(?=[0-9])", r"\1 ", note)
        note = re.sub(r",(?=[A-Za-z0-9])", ", ", note)
        note = note.replace("and925", "and 925").replace("not4.5", "not 4.5").replace("with1962erratum", "with 1962 erratum").replace("arXivv2", "arXiv v2").replace("versionv5", "version v5").replace("of4.1", "of 4.1")
        data["note"] = note
    entries.append((kind, key, data))


bib("article", "BCE-Bloch1979", author="Bloch, Spencer", title="Torsion algebraic cycles and a theorem of {Roitman}", journal="Compositio Mathematica", volume="39", number="1", pages="107--127", year="1979", url="https://www.numdam.org/article/CM_1979__39_1_107_0.pdf", note=r"Propositions 3.5, 3.7--3.9 and Theorem 4.2; local source-reading scope in CH02\_CLASSICAL\_SOURCES.tsv. Theorem 4.1 is not substituted for the proved prime-to-characteristic input")
bib("article", "BCE-Walker2007", author="Walker, Mark E.", title="The morphic {Abel--Jacobi} map", journal="Compositio Mathematica", volume="143", number="4", pages="909--944", year="2007", doi="10.1112/S0010437X07002278", url="https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4A44146CE680F4F3C857048FDEDD9F48/S0010437X07002278a.pdf/the-morphic-abel-jacobi-map.pdf", note="Exact local passages: pp.915--917 and925--934. Use right exactness from p.917; p.931 has a left-exact wording slip. The existence citation in Theorem6.1 is Friedlander Theorem3.4, not4.5")
bib("article", "BCE-Friedlander2000", author="Friedlander, Eric M.", title="Relative {Chow} correspondences and the {Griffiths} group", journal="Annales de l'Institut Fourier", volume="50", number="4", pages="1073--1098", year="2000", doi="10.5802/aif.1785", url="https://www.numdam.org/article/AIF_2000__50_4_1073_0.pdf", note="Theorem3.4,p.1082; proof with Proposition5.1,pp.1093--1097. Bounded primary reading by the named sixfold worker; not a full-paper proof audit")
bib("article", "BCE-CharlesPoonen2016", author=r"Charles, Fran{\c c}ois and Poonen, Bjorn", title="Bertini irreducibility theorems over finite fields", journal="Journal of the American Mathematical Society", volume="29", number="1", pages="81--94", year="2016", url="https://math.mit.edu/~poonen/papers/bertini_irred.pdf", note="Inspected corrected author version dated May3,2017; Theorem1.8 and Corollary1.9, author p.4. The conclusion is geometric irreducibility, not smoothness of the embedded curve")
bib("article", "BCE-Bloch1984", author="Bloch, Spencer", title="Algebraic cycles and values of {L}-functions", journal=r"Journal f{\"u}r die reine und angewandte Mathematik", volume="350", pages="94--108", year="1984", url="https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0350/LOG_0009.pdf", note="Theorem4.1,p.104; definitions pp.94--95, Lemma3.1,p.99, Theorem3.4,p.102. Local proof of4.1 read; full earlier arithmetic not freshly audited")
bib("incollection", "BCE-FGA221", author="Grothendieck, Alexander", title=r"Techniques de construction et th{\'e}or{\`e}mes d'existence en g{\'e}om{\'e}trie alg{\'e}brique {IV}: Les sch{\'e}mas de {Hilbert}", booktitle=r"S{\'e}minaire Bourbaki: ann{\'e}es1960/61, expos{\'e}s205--222", series=r"S{\'e}minaire Bourbaki", number="6", pages="249--276", year="1961", publisher=r"Soci{\'e}t{\'e} math{\'e}matique de France", url="https://www.numdam.org/item/SB_1960-1961__6__249_0/", note=r"Expos{\'e}221,May1961; Definition1.1/Proposition1.2,pp.251--253; Theorem2.1,p.254, with1962erratum; Theorems3.1--3.2,pp.259--260. Supplied primary TeX read; source pagination, original scan not viewed")
bib("incollection", "BCE-FGA221Erratum", author="Grothendieck, Alexander", title=r"Erratum {\`a} l'expos{\'e} no.221", booktitle=r"S{\'e}minaire Bourbaki: ann{\'e}e1961/62, expos{\'e}s223--240", series=r"S{\'e}minaire Bourbaki", number="7", pages="302", year="1962", publisher=r"Soci{\'e}t{\'e} math{\'e}matique de France", url="https://numdam.org/item/SB_1961-1962__7__302_1/", note="Theorem2.1 is corrected to necessary and sufficient. Entire supplied one-page primary transcription read; metadata matched to Numdam")
for number, title, pages, loc in [
    ("XV", "Morphismes acycliques", "168--205", r"Th{\'e}or{\`e}me2.1,source p.192"),
    ("XVI", r"Th{\'e}or{\`e}me de changement de base par un morphisme lisse, et applications", "206--249", r"Th{\'e}or{\`e}me2.1,source p.213; locally constant constructible coefficients")]:
    bib("incollection", "BCE-SGA4"+number, author="Artin, Michael", title=title,
        booktitle=r"Th{\'e}orie des topos et cohomologie {\'e}tale des sch{\'e}mas ({SGA}4), Tome3",
        series="Lecture Notes in Mathematics", volume="305", pages=pages,
        year="1973", publisher="Springer", doi="10.1007/BFb0070714",
        note=r"Expos{\'e}"+number+"; "+loc+". Supplied primary TeX read; source pagination, no original scan viewed")
bib("article", "BCE-ACMVRegular2023", author="Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles", title="A functorial approach to regular homomorphisms", journal="Algebraic Geometry", volume="10", number="1", pages="87--129", year="2023", doi="10.14231/AG-2023-003", url="https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf", note="Published Proposition4.4,p.104, ordinary curve/abelian parameter theorem; Lemma4.7/proof,pp.104--106, Corollary4.8,p.106, and Proposition5.3/proof,p.110 read. Original Murre/Saito attributions are credited through this opened work; those originals were not separately read")
bib("article", "BCE-ACMVParameters2019", author="Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles", title="Parameter spaces for algebraic equivalence", journal="International Mathematics Research Notices", volume="2019", number="6", pages="1863--1893", year="2019", doi="10.1093/imrn/rnx178", url="https://arxiv.org/abs/1610.06586v3", note="Inspected arXivv3,stamp October16,2019; PDF internal date October17,2019. Theorem1,p.1; Proposition3.14,pp.9--10; TheoremA.1,pp.17--18. Known ordinary Chow parameter theorem, not the new Albanese-kernel N-ideal restriction")
bib("incollection", "BCE-Nagel2004", author="Nagel, Jan", title="Lectures on {Nori}'s connectivity theorem", booktitle="Transcendental Aspects of Algebraic Cycles", series="London Mathematical Society Lecture Note Series", volume="313", pages="235--275", year="2004", publisher="Cambridge University Press", url="https://nagel49.perso.math.cnrs.fr/grenoble.pdf", note=r"Inspected author version, Theorem5.11,author p.35; exact inequalities and c at most n retained. Bounded source scope in sixfold\_comparison.md")
bib("article", "BCE-Nagel2002", author="Nagel, Jan", title="Effective bounds for {Hodge}-theoretic connectivity", journal="Journal of Algebraic Geometry", volume="11", number="1", pages="1--32", year="2002", doi="10.1090/S1056-3911-01-00302-2", url="https://nagel49.perso.math.cnrs.fr/connect.pdf", note="Theorem3.13,author p.23; retain the c at most n hypothesis explicitly restored in Nagel2004. Earlier version is not used uncorrected")
bib("article", "BCE-Mumford1969", author="Mumford, David", title="Rational equivalence of 0-cycles on surfaces", journal="Journal of Mathematics of Kyoto University", volume="9", number="2", pages="195--204", year="1969", url="https://www.dam.brown.edu/people/mumford/alg_geom/papers/1969e--0-cycles-Euclid.pdf", note="Introduction condition(2),p.196; theorem and local proof,pp.200--203; original scan used to distinguish at most n from OCR less than n")
bib("incollection", "BCE-Kleiman1971", author="Kleiman, Steven L.", title=r"Les th{\'e}or{\`e}mes de finitude pour le foncteur de {Picard}", booktitle=r"Th{\'e}orie des intersections et th{\'e}or{\`e}me de {Riemann--Roch} ({SGA}6)", series="Lecture Notes in Mathematics", volume="225", pages="616--666", year="1971", publisher="Springer", url="https://library.slmath.org/books/sga/sga/pdf/sga6.pdf", note=r"Expos{\'e}XIII,Theorem4.6,original pp.645--647 and full proof inspected; Theorem3.13,source pp.641--643, read in supplied TeX. No separate reading of a Matsusaka original claimed")
bib("article", "BCE-Clemens1983", author="Clemens, Herbert", title="Homological equivalence, modulo algebraic equivalence, is not finitely generated", journal=r"Publications math{\'e}matiques de l'IH{\'E}S", volume="58", pages="19--38", year="1983", url="https://www.numdam.org/article/PMIHES_1983__58__19_0.pdf", note="Theorem0.2 and equation0.1,p.19; generic definition,p.20; concluding argument,pp.36--37. Griffiths1969 original not obtained; equation0.1 is credited through this opened source")
bib("article", "BCE-ACMVTwist2026", author="Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles", title="Regular homomorphisms, with a twist", journal="La Matematica", volume="5", pages="Article58", year="2026", doi="10.1007/s44007-026-00236-7", url="https://arxiv.org/abs/2506.17033v2", note="Inspected arXivv2,August5,2026; TheoremA and proof,pp.2--4; pp.5--8 and Theorem3.2/Remark3.3,pp.11--14. Published August24,2026; arbitrary-field two-quadric result distinguished from the alternate perfect-field proof")
bib("article", "BCE-BenoistWittenberg2023", author="Benoist, Olivier and Wittenberg, Olivier", title="Intermediate {Jacobians} and rationality over arbitrary fields", journal=r"Annales scientifiques de l'{\'E}cole normale sup{\'e}rieure", volume="56", number="4", pages="1029--1084", year="2023", doi="10.24033/asens.2549", url="https://arxiv.org/abs/1909.12668v5", note="Inspected corrected author versionv5,October2,2025; Theorems3.11(iii),4.5,4.7 and local proofs,author pp.35--43; includes the arbitrary-field two-quadric statement")
bib("misc", "BCE-ACMVBloch2021", author="Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles", title="On the image of the second l-adic {Bloch} map", year="2021", howpublished="arXiv:2007.07180v2", url="https://arxiv.org/abs/2007.07180v2", note="Version February18,2021; supplied TeX labels P:correspondences,E:BlSpe,P:Kummer,P:Rojtman. This is a version-specific source citation, not a claim about a later publication")
for tag, title, note in [
    ("0FED", "Calculating some classes", "Section42.55,Lemmas42.55.1--4 and displayed proofs; source's omitted details remain omitted"),
    ("0DPC", "Quot and Hilbert spaces", "Lemma108.6.3 states properness; projectivity in the present scheme setting is cited to FGA221 Theorem3.2"),
    ("0CZR", r"Crit{\`e}re de platitude par fibres", "Lemma37.16.8 and preceding37.16.7; free locus in a flat finitely presented family"),
    ("02RV", "Rational equivalence", "Lemma42.19.3,localization exact sequence and proof; no left injectivity asserted"),
    ("0FDQ", "Chow groups and K-groups", "Lemmas42.23.2--4; exact intermediate K-group target retained; divisor display sign issue recorded separately"),
    ("02TS", "Affine bundles", "Lemmas42.32.1--2 and displayed proofs; iterate the trivial line-bundle case for affine space")]:
    bib("misc", "BCE-Stacks"+tag, author="{The Stacks Project Authors}", title=title,
        year="2026", howpublished="The Stacks Project,tag"+tag,
        url="https://stacks.math.columbia.edu/tag/"+tag,
        note="Opened December5,2026. "+note)

bib_path = RECORDS / "CH02_REFERENCES_PROPOSED.bib"
with bib_path.open("w", encoding="utf-8") as f:
    f.write("% Proposed verified Chapter2 fragment. Not installed in the root bibliography.\n% Source-reading scopes do not certify every imported theorem's full foundations.\n\n")
    for kind, key, data in entries:
        f.write("@"+kind+"{"+key+",\n")
        f.write(",\n".join("  "+k+" = {"+v+"}" for k,v in data.items()))
        f.write("\n}\n\n")

lit_fields = ["identifier", "authors", "title", "date", "where_used", "how_used", "url", "verification"]
lit = []
for kind, key, data in entries:
    relevant = [r for r in kept+new_rows if (
        (key == "BCE-Bloch1979" and r["source_record_id"].startswith("CH02-CS-BLOCH-")) or
        (key == "BCE-Bloch1984" and "BLOCH1984" in r["source_record_id"]) or
        (key == "BCE-Walker2007" and "WALKER" in r["source_record_id"]) or
        (key == "BCE-Friedlander2000" and "FRIEDLANDER" in r["source_record_id"]) or
        (key == "BCE-CharlesPoonen2016" and r["source_record_id"].startswith("CH02-CS-CP-")) or
        (key == "BCE-FGA221" and r["source_record_id"].startswith("CH02-CS-FGA-") and "ERRATUM" not in r["source_record_id"]) or
        (key == "BCE-FGA221Erratum" and "FGA-ERRATUM" in r["source_record_id"]) or
        (key == "BCE-SGA4XV" and "SGA-XV21" in r["source_record_id"]) or
        (key == "BCE-SGA4XVI" and "SGA-XVI" in r["source_record_id"]) or
        (key == "BCE-ACMVRegular2023" and r["source_record_id"] in {"CH02-CS-ACMV-MINIVERSAL","CH02-CS-ACMV-SAITO","CH02-CS-ACMV-EX49","CH02-CS-ACMV-PARAMETERS"}) or
        (key == "BCE-ACMVParameters2019" and r["source_record_id"] == "CH02-CS-ACMV2019-PARAMETERS") or
        (key == "BCE-Nagel2004" and "NAGEL-511" in r["source_record_id"]) or
        (key == "BCE-Nagel2002" and "NAGEL-313" in r["source_record_id"]) or
        (key == "BCE-Mumford1969" and "MUMFORD" in r["source_record_id"]) or
        (key == "BCE-Kleiman1971" and "KLEIMAN" in r["source_record_id"]) or
        (key == "BCE-Clemens1983" and "CLEMENS" in r["source_record_id"]) or
        (key == "BCE-ACMVTwist2026" and "TWIST" in r["source_record_id"]) or
        (key == "BCE-BenoistWittenberg2023" and "CH02-CS-BW-" in r["source_record_id"]) or
        (key == "BCE-ACMVBloch2021" and r["source_record_id"] in {"CH02-CS-ACMV-TORSION","CH02-CS-ACMV-CORR","CH02-CS-ACMV-SPEC","CH02-CS-ACMV-KUMMER","CH02-CS-ACMV-ROITMAN"}) or
        (key.startswith("BCE-Stacks") and r["source_record_id"] == "CH02-CS-STACKS-"+key.removeprefix("BCE-Stacks"))
    )]
    assert relevant, key
    lit.append({"identifier":key,"authors":data["author"],"title":data["title"],"date":data["year"],
                "where_used":"Chapter2; "+"; ".join(dict.fromkeys(r["chapter_destination"] for r in relevant)),
                "how_used":data["note"],"url":data.get("url", "https://doi.org/"+data.get("doi","")),
                "verification":"Verified at exact opened scope, not full-foundation proof certification. Receipts: "+";".join(r["source_record_id"] for r in relevant)+". Hashes and exposure limits: records/CH02_CLASSICAL_SOURCES.tsv; records/CH02_PRIMARY_INPUT_FOLLOWUP.md."})
write_tsv(RECORDS / "CH02_LITERATURE_PROPOSED.tsv", lit_fields, lit)

receipt = {
    "generated_at_utc":datetime.now(timezone.utc).isoformat(),
    "worker":"/root/inventory; GPT-6 Astra Pro; inherited setting; no separately exposed reasoning-effort value",
    "scope":"Source reading and bibliographic aids only; no mathematical check event inferred from running this program",
    "source_rows":len(kept)+len(new_rows),"followup_source_rows":len(new_rows),
    "statement_families":len(families),"bibliography_entries":len(entries),"literature_rows":len(lit),
    "masters_and_chapter_edited":False,
    "superseded_editorial_note":"Initial CH02-CS-BLOCH-37 called the AJ branch optional. User condition requires both it and uniform specialization; original rationale is retained in that row's revision note.",
    "outputs":{}
}
for name in ["CH02_CLASSICAL_SOURCES.tsv","CH02_SIXTEEN_FAMILY_SOURCE_BRIDGES.tsv","CH02_REFERENCES_PROPOSED.bib","CH02_LITERATURE_PROPOSED.tsv"]:
    p=RECORDS/name;receipt["outputs"][name]={"bytes":p.stat().st_size,"sha256":sha(p)}
(RECORDS/"CH02_PRIMARY_FOLLOWUP_RECEIPT.json").write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(receipt,indent=2,ensure_ascii=False))
