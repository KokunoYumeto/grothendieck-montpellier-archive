"""Manually authored after complete raw and stated primary readings. Execute once."""
import csv
import hashlib
from pathlib import Path
r = Path(__file__).resolve().parents[1]
def add(name, rows):
    with (r / "records" / name).open("a", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)
add("SOURCES_READ_DOCUMENTS.tsv", [[
    "sec:representability-bridge",
    "W-R39:119/205 and227–228, construction subsection only; all three supplied French pages reread beside English before writing. Scan228 first four lines complete the construction subsection; its subsequent cohomology/crystal material belongs elsewhere. W-M070: complete66/003 reread French beside English, topic17 cancelled relative-curve Picard question and later Raynaud annotation. Corresponding prior READING notes and five page rows read after raw.",
    "Grothendieck1961: full introduction and Sections1–3, printed249–266; Section7/addendum275–276 also read but not separately invoked. Published1962 erratum complete mathematical p302 read and visually inspected. Stacks full exact proofs and sections recorded below; source snapshots saved. No uninspected general current representability theorem used."
]])
add("LITERATURE_READ_DOCUMENTS.tsv", [
    ["Grothendieck, A. (1961). Techniques de construction et théorèmes d'existence en géométrie algébrique IV: Les schémas de Hilbert. Séminaire Bourbaki6, exposé221,249–276; and1962 erratum,7,302.",
     "Theorems2.1 and3.2: bounded quotients with fixed polynomial; Grassmannian, flattening and valuative construction of projective Quot. Erratum corrects necessary to necessary-and-sufficient in2.1 and the polynomial inequalities of Lemma3.5.",
     "sec:representability-bridge",
     "WEB_SOURCES_DOCUMENTS/Grothendieck1961Hilbert.pdf SHAabbf37780fdc514bebd2f1811bfc94e706e44fa8751402ce171510a3f1520968; all pp249–266 read, p254 and260–261 visually checked; Sections4–6 not claimed read. Grothendieck1962HilbertErratum.pdf SHA007990d289e767a54a273ca45e8491f0052f9f015820ddb451d1e2b2d0fe27f9; complete mathematical page302 read and visually inspected. No reliance on its added nonreduced-Hilbert-component announcement."],
    ["The Stacks Project Authors. (2026). Quot functors and deformations of quotients.",
     "Remarks99.7.9–10 exact obstruction extension and Hom torsor, Proposition99.8.4 algebraic-space Quot and Remark99.8.5 Artin-axiom proof architecture. Theorem99.6.1 coherent-stack algebraicity, with its supporting results named as inputs.",
     "sec:representability-bridge",
     "Complete primary Tags0CZU,0CZV,09TQ,09DS read, including all mathematical proof text. Snapshots StacksRepresentability2026_primary_web.json. Formula for V=pi^-1(K)/(K tensor J) and flatness converse recalculated."],
    ["The Stacks Project Authors. (2026). Grothendieck's existence theorem.",
     "Lemmas30.24.1–3 and Theorem76.42.11: coherent completion equivalence over a complete Noetherian ring, projective presentation construction, proper case by Chow modification and supported dévissage.",
     "sec:representability-bridge",
     "Complete Tags0883,0884,0885,08BE and setting08B7 read at primary source, saved in the main snapshot. Formal-functions, graded-coherence and Chow inputs identified; their entire dependency tree is not claimed reread."],
    ["The Stacks Project Authors. (2026). Artin's axioms and algebraic spaces.",
     "Sections98.15–16 exact six substantive axioms plus size/diagonal/G-ring hypotheses. Lemmas98.10.1,98.12.7,98.13.8: syzygy-controlled approximation, algebraization and smooth local models.",
     "sec:representability-bridge",
     "Complete primary07XZ,07Y0,07XB,07XH,07XY proofs read. The full Artin-approximation theorem and Schlessinger formal-existence theorem are explicitly identified classical inputs rather than claimed independently proof-audited here."],
    ["The Stacks Project Authors. (2026). Picard schemes of curves and the relative Picard space.",
     "Complete44.4 and44.6: rigidification, open Hilbert divisor chart, translated chart coverage and curve Picard geometry. Proposition44.3.6 smooth proper divisor Hilbert scheme. Lemma99.10.1/Proposition99.10.2 Picard stack; complete99.11 rigidification/descent and locally separated Picard algebraic space.",
     "sec:representability-bridge",
     "Primary0B9K,0B9R,0B9I,0D03,0D04,0D24 read completely, mathematical content only, including proofs. Main and supplement primary_web.json snapshots saved. Coherent-stack proof09DS also read. Fixed-curve scheme theorem is not extended to arbitrary relative curves without hypotheses."]
])
add("FIELD_READ_DOCUMENTS.tsv", [
    ["Grothendieck1961Hilbert; Grothendieck1962HilbertErratum; StacksQuotDeformations2026; StacksFormalExistence2026; StacksArtinRepresentability2026; StacksPicardRepresentability2026",
     "2026-12-04","classical published construction and maintained primary proofs; used portions read",
     "in book","sec:representability-bridge",
     "Exact hypotheses retained: projective fixed-polynomial Quot versus general algebraic-space Quot; coherent effectivity on a fixed proper space; diagonal, G-ring, limit, RS, tangent, effectivity and openness assumptions in Artin's criterion; universal H0 condition in relative Picard theorem. Published erratum explicitly applied."],
    ["Rosengarten, The Restricted Picard Functor; arXiv2404.07040v6",
     "2026-07-19","preprint; primary arXiv abstract and version history read; no journal publication verified",
     "considered and excluded from mathematical reliance",
     "The restriction to smooth test schemes changes the functor and permits nonproper situations; this chapter retains all test schemes.",
     "Primary arXiv landing page read,36pages,v1 dated10April2024 andv6 dated19July2026. No PDF or proof reading claimed; no (almost-)representability theorem imported."],
    ["Takaya, Relative representability and parahoric level structures; DOI10.1007/s00208-026-03469-7",
     "2026-05-11","published Mathematische Annalen395,article59; primary publisher abstract and introductory excerpt read",
     "considered and excluded from mathematical reliance",
     "Relative v-sheaf/formal-adic representability and local Shimura applications concern a different test category.",
     "Publication metadata and stated scope verified at primary publisher. No full proof reading, and no theorem transferred to ordinary scheme functors."],
    ["Savage, A Bornological Perspective on the Representability of Derived Moduli Stacks of Solutions to PDEs; arXiv2604.24164",
     "2026-04-27","preprint; primary arXiv abstract read",
     "considered and excluded from mathematical reliance",
     "Derived bornological/C-infinity Artin–Lurie criteria concern a different deformation category.",
     "Abstract and date only read; no proof or derived theorem adopted in the classical scheme/space chapter."]
])
who="GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting"
checks=[
    ("W:REPR:raw","raw bilingual rereading",
     "Complete119/205,227,228 and66/003 read French beside English before notes and drafting. W-R39 corrected from older shifted ranges to construction subsection205,227 and opening228; W-M070 cancelled topic17 and later Raynaud annotation distinguished."),
    ("W:REPR:quot","classical primary proof and erratum reading",
     "All1961 introduction/Sections1–3 read with published1962 erratum. Fixed coherent quotient plus finitely many Hilbert polynomials gives boundedness; O(n) plus O(-n) on P1 has constant polynomial but unbounded regularity. Grassmann kernel generation, flattening and saturated DVR extension give projective Quot."),
    ("W:REPR:hilbert-one","explicit family and infinitesimal calculation",
     "Every flat proper length-one subscheme is finite locally free rank1 with unit algebra isomorphism, hence a graph; Hilb1(P1)=P1 over every base. Ideal(z-a-epsilon b) computes tangent k; Ext1(O(-1),O_p)=0."),
    ("W:REPR:quot-obstruction","complete primary proof and extension calculation",
     "Read0CZU/0CZV completely. Flat E and Q identify extension0→Q tensor J→pi^-1(K)/(K tensor J)→K→0. Its splitting exactly supplies a flat lift; Hom(K,Q tensor J) acts simply transitively on lifts. Nonzero Ext group is not itself an obstruction value."),
    ("W:REPR:formal","complete primary proofs with input scope",
     "Read0883–0885 and08BE with setting08B7. Uniform associated-graded vanishing lifts finite generators and relations in projective case; proper case uses Chow modification and support induction. The theorem concerns coherent sheaves on fixed proper X, not all formal schemes."),
    ("W:REPR:Artin","complete exact criterion and approximation proof reading",
     "Read07XZ/07Y0/07XB/07XH/07XY. Preserved diagonal and set-size assumptions, G-rings, six substantive axioms, approximation of syzygies and graded dimensions, and smooth-model cover. Finite tangent does not suffice: nilpotent-element functor has compatible t mod t^n but no effective t in reduced k[[t]]."),
    ("W:REPR:Picard","complete classical Picard proof reading",
     "Read44.4,44.6,44.3.6,99.10.1–2 and99.11 in full plus coherent-stack99.6.1. Rigidification kills units only under universal f_*O=O. Curve Picard is glued from translated h0=1,h1=0 divisor charts; Abel maps and RR give dimension g, proper components and tangent H1(O). General relative theorem gives locally separated algebraic space, not automatic separated scheme."),
    ("W:REPR:conic","explicit relative counterexample calculation",
     "For regular X:XY=tZ² over k[[t]], hypersurface sequence gives universal f_*O=O and R1f_*O=0. L=O_X(L1) is generic-trivial and has special multidegree(-1,1), using L1+L2=div(t) and transverse intersection1. Two Picard R-sections agree generically and differ specially, so full relative Picard (even total-degree-zero locus) is nonseparated. No assertion about its identity component is made.")
]
add("CHECK_EVENTS_READ_DOCUMENTS.tsv",[[a,"2026-12-04",who,b,c]for a,b,c in checks])
add("SEARCH_DOCUMENTS.tsv",[
    ["2026-12-04","W-R39;W-M070","arXiv-domain current search; system2",
     'site:arxiv.org "Artin" "representability" 2026 2025',
     "Derived/bornological and restricted-test-category results found, including Savage2604.24164.",
     "Considered/excluded from classical all-test-scheme theorem; abstract-only status explicit."],
    ["2026-12-04","W-R39;W-M070","web current search; system2",
     "Picard functor representability separatedness curves Raynaud 2026 2025",
     "Rosengarten restricted Picard lead and current relative representability/Neron-model literature.",
     "Primary Rosengartenv6 abstract verified; changed test category excluded. Relative separation explained by a complete explicit conic calculation and exact classical theorem."],
    ["2026-12-04","W-R39;W-M070","arXiv/web current verification; system1; recency365days",
     'site:arxiv.org "Artin representability" 2026; "The Restricted Picard Functor" 2026 representability',
     "Primary Rosengarten version6 dated19July2026; Takaya publisher metadata11May2026, MathematischeAnnalen395:59; Savage primary abstract27April2026.",
     "No recent theorem is adopted without proof reading. Different test-category statements are recorded as considered/excluded."],
    ["2026-12-04","W-R39;W-M070","primary proof searches; system2",
     "site:stacks.math.columbia.edu Artin axioms algebraic spaces representability theorem effective formal versal; site:numdam.org Grothendieck Hilbert Picard techniques construction existence IV 221",
     "Original1961 exposé, published1962 erratum, complete relied Stacks criterion/approximation, formal-existence and Picard proofs obtained.",
     "Exact primary proof portions read and used; no recursive full-dependency-tree reading claimed."]
])
for filename,url in [
    ("StacksRepresentability2026_primary_web.json","https://stacks.math.columbia.edu/tag/07Y0 ; /tag/09TQ ; /tag/08BE ; /tag/0B9R ; /tag/0D24"),
    ("StacksRepresentability2026_supplement_web.json","https://stacks.math.columbia.edu/tag/0B9I ; /tag/0D03")]:
    p=r.parent/"WEB_SOURCES_DOCUMENTS"/filename
    b=p.read_bytes()
    add("DOCUMENTS_FETCHED.tsv",[[filename,url,"primary web retrieval snapshot",hashlib.sha256(b).hexdigest(),len(b),"2026-12-04"]])
with(r/"OPEN_DECISIONS.md").open("a")as f:
    f.write("\n### Representability programme bridge (4 December 2026)\n\n"
     "The actual construction range is119/205,227 and opening228, confirmed by bilingual rereading; the older206–207/229–231 ranges were shifted. Section136 gives projective Quot/Hilbert construction with the published erratum, complete Hilb1(P1) and deformation examples, coherent formal existence, exact Artin criterion, and Picard construction. The degenerating conic shows nonseparated full relative Picard, including total degree zero, without claiming nonseparated identity component. The cancelled66/003topic17 annotation is not treated as an unconditional theorem. Recent restricted-Picard, v-sheaf and derived-PDE representability sources were considered only at abstract/metadata level and excluded as different test categories; no uninspected current result is imported.\n")
print("Representability records appended once.")

