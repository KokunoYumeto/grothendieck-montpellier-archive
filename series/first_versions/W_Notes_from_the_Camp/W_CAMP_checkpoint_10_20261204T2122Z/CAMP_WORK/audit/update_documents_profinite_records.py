"""Manually authored after the stated readings and calculations. Execute once."""
import csv
import hashlib
from pathlib import Path

r = Path(__file__).resolve().parents[1]
def add(name, rows):
    with (r / "records" / name).open("a", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)

add("SOURCES_READ_DOCUMENTS.tsv", [[
    "sec:profinite-representations",
    "W-R37: complete119/202,203,223,224 reread French beside English, then the corresponding existing READING119 notes and all four five-column page rows. The Chern-class strand on202/223 and its continuation on203/224 is retained alongside the qualified profinite representation statement; adjacent crystal/BT/zeta paragraphs belong to their separate sections.",
    "Grothendieck1970 all22pages375–396 read, with every original page visually inspected; Jang2611.01672v2 all16pages read, both complete main proofs. Grothendieck1968Dix ExposéVIII complete Sections0–3 and Section4 through Corollary4.11/Remark4.12(b), printed215–264, read visually in full. Bridson–Grunewald2004 introduction/Sections1–5 pp359–366, including full5.1/5.2 proof; Bridson2016 author-version introduction/Section2 pp1–2; Button2016 all5pages, full Proposition1/Theorem3 proof. Named deeper inputs and source-version limitations distinguished."
]])

add("LITERATURE_READ_DOCUMENTS.tsv", [
    ["Grothendieck, A. (1970). Représentations linéaires et compactification profinie des groupes discrets. Manuscripta Mathematica2(4),375–396.",
     "Theorem1.2(a,b), Lemma1.4.1 and full approximation/completion/descent proof; Corollary2.1 finite-residual kernel; Theorem4.2 proper stratified-coherent comparison, used for smooth proper flat bundles.",
     "sec:profinite-representations",
     "CAMP_WORK/literature_cache/Grothendieck_1970_Profinite.pdf SHA393fa791668c53b925d9950bf0a02bd0851e0ede4d3e81fade81ca0eb42837fc. All22pages read via full extracted text and original images profinite1970-01.png through22.png. Exact theorem concerns finitely PRESENTED modules, not only projective modules; groups finitely generated, not necessarily finitely presented. Sections2–4 other statements read but not all imported."],
    ["Grothendieck, A. (1968). Classes de Chern et représentations linéaires des groupes discrets. Dix exposés sur la cohomologie des schémas,215–305.",
     "Complete Kummer/projective-bundle mixed Chern construction and comparison; Proposition3.5 universal-coefficient divisibility; Theorem4.8 and Corollaries4.9–4.11 cyclotomic annihilator, rational vanishing and qualified integral torsion.",
     "sec:profinite-representations",
     "WEB_SOURCES_DOCUMENTS/Grothendieck1968Dix.pdf SHA2e0b653e149342384e952086e4bc4c25f08f1f81e4421d4731840167d9e7e915. Actual original printed215–264, PDF163–212, all visually read; this includes complete Sections0–3 and4.1–4.11/4.12(b). Pages266–267 also viewed while locating but their ensuing statement is not invoked. No reading of the full91-page exposé claimed. This is the programme's Dix exposés source, not SGA5 ExposéVIII."],
    ["Bridson, M. R., and Grunewald, F. J. (2004). Grothendieck's problems concerning profinite completions and representations of groups. Annals of Mathematics160(1),359–373.",
     "Theorem5.1 and Lemma5.2 complete fibre-product profinite proof: finite centralizer, superperfect quotient, split central extension and induced finite-index topology. Introductory nonisomorphic-group scope.",
     "sec:profinite-representations",
     "WEB_SOURCES_DOCUMENTS/BridsonGrunewald2004.pdf SHA84f1b496aebd01818dcb179b6ad4de299ea64a780b3fbbfc4ddb82581283bf1d. Complete introduction and Sections1–5 pp359–366 read from primary text, including all of Section5's proof; no complete reading of all15pages claimed. The argument is applied to two possibly different factors with its hypotheses checked."],
    ["Bridson, M. R. (2016). The strong profinite genus of a finitely presented group can be infinite. Journal of the European Mathematical Society18(9),1909–1918.",
     "Theorem2.2 asymmetric fibre-product criterion; finite-presentation hypothesis for fibre-product finite generation distinguished from the completion criterion.",
     "sec:profinite-representations",
     "WEB_SOURCES_DOCUMENTS/Bridson2016Genus.pdf SHA5db927978922df0cfa85de01a9e4019b0a17d1f696a8d4116212b842b50d58cf. Author version24July2013, complete introduction/Section2 pp1–2 read. Published2016 metadata and DOI10.4171/JEMS/633 checked at primary EMS page. Original proof read separately in Bridson–Grunewald2004 Section5; no independent proof is printed at this theorem in the2013 version."],
    ["Button, J. O. (2016). Mapping class groups are not linear in positive characteristic. arXiv1610.08464v1.",
     "Proposition1 p-power diagonalization and full Theorem3 centralizer-determinant obstruction, specialized to a central infinite-order commutator.",
     "sec:profinite-representations",
     "WEB_SOURCES_DOCUMENTS/Button2016Positive.pdf SHAe332234854d91ec920a3e8dd90a038f96743cef1301e21ed5fe29dc8a8e1e86d. All5pages read. Theorem3 proof pp3–4 reread from local text when drafting. No mapping-class-group theorem or current status is imported; only the fully read elementary linear-algebra obstruction is used."],
    ["Jang, W. (2026). A faithful representation and profinite completion. arXiv2611.01672v2, inspected PDF dated18November.",
     "Theorems1.3=3.1 and1.4=4.1: complex-linear/all-field-nonlinear Grothendieck pair; separate positive-characteristic pair. Complete Sections2–4 proof architecture, mixed-characteristic residual-finiteness device, Lemma3.4 amalgam, Proposition3.12 obstruction, Remark3.15 explicit lost kernel, Lemma4.10 central commutator.",
     "sec:profinite-representations",
     "CAMP_WORK/literature_cache/Jang_2026_Profinite.pdf SHA171c13032c5ecd21235c1d99b1cc7259eb3fc55c07e97e5c3b0cd1e6781917d5. All16pages read completely from local text, title/version and full statements reread before drafting. Centre-preserving embeddings, labelled-Thompson acyclicity, universal central extension, free-product linearity and surface-group linearity are explicitly named inputs; their full original proofs are not falsely claimed read. Button and the fibre-product input were separately proof-read."]
])

add("FIELD_READ_DOCUMENTS.tsv", [
    ["Grothendieck1970Profinite; Grothendieck1968Chern",
     "2026-12-04","classical published primary proofs, exact relied ranges read",
     "in book","sec:profinite-representations",
     "1970 all22pages and1968 printed215–264 visually read. Arbitrary-ring finitely presented modules retained. Twisted Kummer coefficients, inverse-limit meaning of ell-adic cohomology and integral-torsion finiteness hypothesis retained. No unqualified assertion that all representations factor through finite groups."],
    ["BridsonGrunewald2004; Bridson2016Genus; Button2016Positive",
     "2026-12-04","published fibre-product sources; Button primary2016preprint, elementary relied proof fully read",
     "in book","sec:profinite-representations",
     "Full original fibre-product proof read; asymmetric version statement read and proof checked with distinct factors. Button's proof read completely. No unverified journal status or mapping-class-group assertion used."],
    ["Jang, A faithful representation and profinite completion; arXiv2611.01672v2",
     "2026-11-18","current unrefereed preprint claim; inspected PDF version/date; all16pages and both main proofs read",
     "in book","sec:profinite-representations",
     "Primary arXiv search verifies title/author and initial1November posting. Direct version-history opens failed; a secondary indexed date disagreed, so18November is expressly the inspected PDF header, not a purported verified landing history. No journal publication verified. Human author attributes strategy to himself, discloses ChatGPT6.1Sol groups/references/grammar assistance. Main dependencies explicitly named; no full recursive audit or formal certification claimed."],
    ["Jaikin-Zapirain and Lubotzky, Some remarks on Grothendieck pairs; primary EMS2025 article",
     "2026-12-04","published primary abstract/current bibliographic lead read",
     "considered and excluded from separate mathematical reliance",
     "The full classical arbitrary-ring theorem and fully read Jang construction already provide the exact needed comparison.",
     "Primary current search and abstract only; no full proof reading or additional theorem claimed."],
    ["Dadarlat and Glebe, Almost representations and Chern classes; arXiv2509.23950",
     "2026-12-04","primary abstract and author-PDF opening dated6November2025 read; no full proof read",
     "considered and excluded from mathematical reliance",
     "Almost representations and stability differ from the ordinary discrete-group representations and exact Chern classes treated here.",
     "Primary arXiv/web current searches performed; October2026 seminar abstract is a topical lead, not a theorem source. No proof or newest-result adoption claimed."],
    ["Realizable Cohomology Classes of Dihedral and Generalized Quaternion Groups; arXiv2610.32680",
     "2026-10-23","primary indexed arXiv abstract read; no full proof read",
     "considered and excluded from mathematical reliance",
     "Specific irreducible-representation Chern calculations for dihedral/quaternion groups are outside the cyclic worked example and general construction.",
     "Actual arXiv-domain current search obtained the abstract. No author name guessed and no classification result imported."],
    ["Characteristic Classes Of Representations of Lie Groups; arXiv2602.02145",
     "2026-02-02","primary indexed arXiv abstract read; no full proof read",
     "considered and excluded from mathematical reliance",
     "Highest-weight Lie-group calculations concern a different representation category from the discrete-group arithmetic construction.",
     "Actual arXiv-domain current search and abstract only; no theorem imported."]
])

who = "GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting"
checks = [
    ("W:PROFINITE:raw","raw bilingual rereading",
     "All119/202,203,223,224 read French beside English before their notes and rows. Both Chern and profinite strands retained; earlier shifted205/228 range rejected."),
    ("W:PROFINITE:classical","full primary proof reading and exact statement check",
     "All22pages of Grothendieck1970, text and original images, read. Theorem1.2(a) only needs G finitely generated and hat-u surjective; (b) both groups finitely generated and hat-u isomorphism. Objects are finitely presented modules over arbitrary commutative A. Finite-ring, Noetherian relation-submodule, Krull intersection, faithful-flat completion and gluing steps given."),
    ("W:PROFINITE:scope","explicit counterexamples and corollary",
     "Z→C* by2^n has infinite image and no continuous extension to profinite Z with discrete C*. Q additive has no finite quotient but q→exp(2pi iq) is nontrivial, showing finite-generation requirement. Finite-residual kernel statement checked against Corollary2.1."),
    ("W:PROFINITE:proper","primary proof and algebraic calculation",
     "Theorem4.2 read, used only for smooth proper complex varieties: topological local systems, proper GAGA and finite-cover comparison. On A1, d-dz is analytically trivial via exp(z), but polynomial units are constant and give no algebraic trivialization; properness cannot be dropped."),
    ("W:PROFINITE:chern","complete original construction/comparison reading",
     "Dix exposésVIII printed215–264 all visually read. Kummer boundary for determinant, twist mu_m tensor i, projective-bundle/flag construction, mixed group/etale spectral sequence, Whitney sum, and exponential-sequence comparison recorded. Inverse-limit ell-adic notation not replaced by discrete constant coefficients."),
    ("W:PROFINITE:cyclic","explicit cohomology and characteristic-class calculation",
     "Periodic C_m resolution alternates g-1 and norm; H*=Z[u]/(m u), degreeu2. Normalized Bockstein gives c(sum chi^a)=product(1+a u). ForC5 chi plus chi^-1, c1=0,c2=-u² order5. Transfer kills positive finite-group cohomology by group order."),
    ("W:PROFINITE:chern-bound","full original arithmetic proof and numerical calculation",
     "Galois naturality plus Tate twist gives(lambda^i-1)c_i=0. Infimum valuation yields ell-adic annihilator. Q i1 exponents1at2,0else =>2; i2 exponents3at2,1at3,0else=>24. Integral comparison requires stated finite H_(2i-1) hypothesis; rational vanishing alone is not integral torsion. Full Prop3.5 and Cor4.11 proof read."),
    ("W:PROFINITE:fibre","complete primary proof with asymmetric check",
     "Bridson–Grunewald Section5 proof and Bridson2016Th2.2 read. Quotient no finite images makes fg Q perfect; H2=0 splits central extensions arising from finite normal kernel quotients. Construct finite-index S_i and show P intersection(S1xS2)subsetR. Q finite presentation used separately for P finite generation."),
    ("W:PROFINITE:Jang1","full current main proof and matrix verification",
     "Jang all16pages read. L=UT3(Z[t,t^-1]) semidirect Z, H=L/2ZL is3generated, centre R/2R infinitely generated. B=H/C torsion-free and not virtually abelian. H embeds B times mod2 L only over different-characteristic fields; char≠2 involution bound and char2 solvable triangularization rule out linearity over any single field. Centre-preserving/labelled-Thompson inputs identified."),
    ("W:PROFINITE:lost-kernel","full current construction and kernel calculation",
     "P1=H*_C(CxF_m) embeds HxGamma via retraction/projection, so fg/RF. P2=P1x_MF_n embeds GammaxF_n after eliminating M, is fg by M fp and has same completion as P1xF_n. Composed faithful sigma on GammaxF_n has exact kernelC on larger group and faithful restriction toP2. Groth theorem gives unique extension."),
    ("W:PROFINITE:Jang2","full current main proof and independent elementary step",
     "Universal central extension E of T has centreZ² and is superperfect/fp; finite images abelian/perfect hence trivial. Surface pullback A has product commutators=z infinite central. Presentation gives A=C_gxZ, and C_g→Sigma_gxUT3Z injects by detecting central z. This supplies real linearity directly. Second fibre product embeds Sigma_gxF_n; exact Fisher et al input char≥5,trdeg≥2 named."),
    ("W:PROFINITE:central-commutator","fully read primary linear algebra proof",
     "Button Prop1/Th3 completely read. On each generalized eigenblock of central z, determinant of the commutator product is1, so eigenvalues roots of unity; unipotent part has finite p-power order. Infinite central commutator therefore obstructs faithful positive-characteristic representation. No claim for positive embedding at p2or3.")
]
add("CHECK_EVENTS_READ_DOCUMENTS.tsv", [[a,"2026-12-04",who,b,c] for a,b,c in checks])

add("RESULTS_READ_DOCUMENTS.tsv", [
    ["JANG2026:3.1",
     "There is a Grothendieck pair G1<G2 of finitely generated residually finite groups with G1 complex linear and G2 nonlinear over every field; faithful complex representations extend uniquely but nonfaithfully.",
     "claimed in unrefereed human-authored preprint; full main proof read with named external inputs",
     "Wonyong Jang, A faithful representation and profinite completion",
     "arXiv2611.01672v2; inspected PDF18November2026",
     "Theorems1.3=3.1; Remark3.15",
     "sec:profinite-representations; thm:profinite-linearity; eq:profinite-lost-kernel",
     "Iterated fibre products hide nonlinear H=L/2Z(L) with centre direct-sum C2 in the larger group; smaller group embeds Gamma x free group. Exact extension kernel C computed."],
    ["JANG2026:4.1",
     "A separate Grothendieck pair H1<H2 has H1 linear over every field of characteristic≥5 and transcendence degree≥2, while H2 has no faithful representation over any positive-characteristic field; both are real linear.",
     "claimed in unrefereed human-authored preprint; full main proof read with named external inputs",
     "Wonyong Jang, A faithful representation and profinite completion",
     "arXiv2611.01672v2; inspected PDF18November2026",
     "Theorems1.4=4.1; Lemma4.10",
     "sec:profinite-representations; thm:profinite-positive-characteristic",
     "Pull back universal central extension of Thompson T along a surface-group surjection; infinite central commutator obstructs positive-characteristic linearity. Second fibre product lies in surface group x free group."]
])

add("SEARCH_DOCUMENTS.tsv", [
    ["2026-12-04","W-R37","arXiv-domain current search; system1; recency365days",
     "site:arxiv.org/abs/2611.01672 faithful representation profinite completion Jang",
     "Primary indexed title/author/initial1November2026 abstract obtained; full localv2 inspectedPDF18November available and read.",
     "Jang3.1/4.1 included with exact version, claim standing and complete proof architecture. Version-history open failure and secondary-date discrepancy explicit."],
    ["2026-12-04","W-R37","web current search; system1; recency365days",
     "Grothendieck pairs profinite completions faithful linear representations 2026 Jang",
     "Jang current preprint and2025Jaikin-Zapirain–Lubotzky primary EMS article lead; AI-review sites not used as verification.",
     "Jang adopted after full reading;2025abstract only considered/excluded from separate reliance. Classical theorem read from original."],
    ["2026-12-04","W-R37","arXiv-domain current search; system2 and system1verification",
     'site:arxiv.org "Chern classes" "representations" 2026; "Chern classes" "discrete" "representations" 2026 2025 site:arxiv.org',
     "Dadarlat–Glebe2509.23950, dihedral/quaternion2610.32680 and Lie-group2602.02145 primary abstracts located.",
     "Specific current works considered/excluded with abstract-only status; exact ordinary arithmetic construction follows fully read original and explicit cyclic calculation."],
    ["2026-12-04","W-R37","web current search; system2",
     "Chern classes discrete group representations 2026 2025 almost representations Dadarlat Glebe",
     "Primary author-PDF opening6November2025 and October2026seminar scope show almost-representation/stability direction.",
     "No almost-representation theorem transferred to exact ordinary representations; source standing recorded."],
    ["2026-12-04","W-R37","primary proof retrieval; system2",
     "Bridson Grunewald profinite fibre product Theorem5.1 Lemma5.2; Button centralizer linear positive characteristic Theorem3; Grothendieck Dix exposes Chern representations",
     "Original2004proof, asymmetric2016statement, complete2016Buttonproof and original1968scan recovered and read in specified ranges.",
     "Relied proofs read; external construction/acyclicity/surface-linearity dependencies are named inputs, not falsely recorded as fully read."],
    ["2026-12-04","W-R37","final primary/current verification; system1; recency365days for Jang",
     '"A faithful representation and profinite completion" Jang2026; "Mapping class groups are not linear in positive characteristic" Button journal',
     "Jang primary indexed1November posting confirmed; no journal publication verified. Button primary2016arXiv retained without guessed journal metadata.",
     "Exact source status unchanged; all current main claims remain dated preprint claims."]
])

for path,url in [
    (r/"literature_cache"/"Grothendieck_1970_Profinite.pdf",
     "https://repo-archives.ihes.fr/FONDS_GROTHENDIECK_ILLUSIE/2ILL_Papiers_Grothendieck/2ILL/2ILL4/2ILL4_web.pdf"),
    (r/"literature_cache"/"Jang_2026_Profinite.pdf","https://arxiv.org/pdf/2611.01672v2"),
    (r.parent/"WEB_SOURCES_DOCUMENTS"/"Profinite2026_primary_web.json",
     "Primary arXiv/EMS/Annals/IHES/author-page web retrieval snapshot")]:
    b=path.read_bytes()
    add("DOCUMENTS_FETCHED.tsv", [[str(path.relative_to(r.parent)),url,
        "shared original cache reread" if path.suffix==".pdf" else "primary web retrieval snapshot",
        hashlib.sha256(b).hexdigest(),len(b),"2026-12-04"]])

with (r/"OPEN_DECISIONS.md").open("a") as f:
    f.write("\n\n### Profinite representation and Chern-class scope, 4 December 2026\n\n"
            "Section147 uses Grothendieck1970 Theorem1.2 for finitely presented modules over arbitrary commutative rings; restricting silently to projective modules would lose part of the actual theorem. It is induced by a specified homomorphism of finitely generated groups, and does not make all representations continuous representations of a profinite group with discrete coefficients.\n\n"
            "The raw Chern line refers to Dix exposés ExposéVIII. Original pp.215–264 were visually read completely. Twists, inverse-limit coefficients, and the distinction between rational vanishing and integral torsion are preserved. Q's bounds2 and24 are stated with the integral-detection hypotheses rather than asserted for all integral group cohomology.\n\n"
            "The Jang PDF itself reads arXiv2611.01672v2,18November2026; indexed arXiv results establish the1November first posting but a direct version-history retrieval failed. The book therefore identifies the inspected PDF date explicitly. All16pages and both main proofs were read, with centre-preserving/labelled-Thompson/acyclicity and surface-linearity inputs named as inputs. H=L/2Z(L) is finitely generated; only its centre is infinitely generated. Its residual-finiteness embedding uses a product of fields of different characteristic and is not single-field linearity.\n")

with (r/"audit"/"DOCUMENTS_RECENT_RESULT_LABELS.md").open("a") as f:
    f.write("\n\n## Section147: profinite representations\n\n"
            "- JANG2026:3.1 — thm:profinite-linearity, with explicit lost kernel at eq:profinite-lost-kernel. Fully read current preprint claim, inspected arXiv2611.01672v2,18November2026; no independent refereeing claimed.\n"
            "- JANG2026:4.1 — thm:profinite-positive-characteristic. Separate pair, exact range characteristic≥5/transcendence degree≥2 for the smaller group; larger group excludes every positive characteristic, and both are real linear.\n")
