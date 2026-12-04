"""Manually authored after complete raw and stated primary-source readings.
Executed once on 2026-12-04; append operations are not idempotent.
"""
import csv
import hashlib
from pathlib import Path

r = Path(__file__).resolve().parents[1]
def add(name, rows):
    with (r / "records" / name).open("a", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)

add("SOURCES_READ_DOCUMENTS.tsv", [[
    "sec:analytic-moduli-bridge",
    "W-R34: cote119 scans200,201,202,220,221,222, all six complete leaves reread French beside English; only analytic subsections assigned here, adjacent Brauer/Lie/discrete-group material retains its chapters. W-M063: complete French66/002 reread; topic9 is analytic duality; no English file is supplied for this leaf.",
    "DemaillyComplexGeometry: complete IX Section5 pp429–448, complete VI Section7 pp309–310 and Section9.1 pp314–315. Douady1966Moduli: Introduction pp1–3, complete Section9 pp76–85; Section3.4 pp28–29, Section4.1 pp29–30, Section4.5 Proposition5 p39, Section7 introduction/Section7.1 pp53–55, Section7.4 pp62–63, Section7.5 Proposition7 pp63–64, Section8.6 p74. Douady1966Kuranishi: all seven mathematical pages7–13, with full visual check of pp9–13. EsnaultKerz2026Definable: complete ten-page arXiv2601.18711v3, 1Dec2026. PeterzilStarchenko2009: author July2005 PDF via primary web, complete Theorems3.1–3.2,4.1,4.4 and Corollary4.5, author pp9–12; Lemma2.10 also read."
]])

add("LITERATURE_READ_DOCUMENTS.tsv", [
    ["Demailly, J.-P. (2012). Complex analytic and differential geometry. Author monograph, 21 June version.",
     "Grauert direct-image TheoremIX5.1 with the full nuclear-complex proof and relative Schwartz/finite-free-complex Theorems5.42–5.44; product formula5.22. Serre dualityVI7.3 and Picard latticeVI9.4–9.7.",
     "sec:analytic-moduli-bridge",
     "Existing primary WEB_SOURCES_DOCUMENTS/DemaillyAuthor.pdf. Complete IX§5 pp429–448 and VI§7 pp309–310, VI§9.1 pp314–315 read. The first large output was truncated nearp434; all missing lines were subsequently reread in smaller complete batches. No claim that every proper direct image is perfect over a singular base."],
    ["Douady, A. (1966). Le problème des modules pour les sous-espaces analytiques compacts d'un espace analytique donné. Annales de l'Institut Fourier,16(1),1–95. https://doi.org/10.5802/aif.226",
     "Section9 represents proper flat compact-subspace/coherent-quotient functors, identifies tangent Hom(kernel,quotient), constructs the idempotent fixed locus and proves finite dimension by compact restriction. Supporting Banach-module and privileged-polydisc proofs read as listed.",
     "sec:analytic-moduli-bridge",
     "Primary WEB_SOURCES_DOCUMENTS/Douady1966.pdf, SHA2563c76bc2b8a1ec187d96a382bda7a282c06c8f1014e568511742cb480cfe9c67f. Complete Section9 pp76–85; supporting exact portions in SOURCES. Not a claim to have read all95pages."],
    ["Douady, A. (1966). Le problème des modules pour les variétés analytiques complexes, d'après Masatake Kuranishi. Séminaire Bourbaki,9,Exposé277,7–13.",
     "Complete finite-dimensional slice construction, semiuniversal property over analytic spaces including nonreduced bases, H0=0 uniqueness, and obstruction map H1(T)→H2(T) with quadratic cup-bracket.",
     "sec:analytic-moduli-bridge",
     "Primary https://www.numdam.org/article/SB_1964-1966__9__7_0.pdf; all seven mathematical pages7–13 read; pp9–13 visually inspected because extracted equations were incomplete. SHA25671b8940c77dbd5f0e10e2593980bbe5ee4231f371d8d99829e263cefc928eed8. TalkDecember1964, archive publication1966; standard one-half bracket convention is explicit in the book."],
    ["Peterzil, Y., & Starchenko, S. (2009). Complex analytic geometry and analytic-geometric categories. Journal für die reine und angewandte Mathematik,626,39–74. https://doi.org/10.1515/CRELLE.2009.002",
     "Definable analytic closures and definable Chow: full Theorems3.1–3.2,4.1,4.4 and Corollary4.5 read; projective closure is analytic by the frontier argument, then ordinary Chow makes it algebraic.",
     "sec:analytic-moduli-bridge",
     "Primary author July22,2005 PDF https://math.haifa.ac.il/kobi/analytic.pdf read through web retrieval, exact author pp9–12 plus Lemma2.10. Local binary fetch was an access-response HTML and is correctly renamed; no local PDF is claimed. Primary retrieval snapshot WEB_SOURCES_DOCUMENTS/PeterzilStarchenko2009_primary_proof_web.json. Shiffman and ordinary Chow are explicitly classical inputs, not recursively re-proved in this audit."],
    ["Esnault, H., & Kerz, M. (2026). There is no definable Grauert direct image theorem. arXiv:2601.18711v3. https://arxiv.org/abs/2601.18711v3",
     "Theorem1.1: for every fixed o-minimal expansion of R_an, smooth projective f can have a definable coherent sheaf with noncoherent definable f_*; specifically the family on Y×Gm with H1(Y,Q)≠0 has some positive twist failing. Complete proof through Picard/Quot, compact comparison, definable rank-one local systems and definable Chow.",
     "sec:analytic-moduli-bridge",
     "Complete10-page version3, 1December2026, read from primary arXivPDF, SHA256ef7c6be8637cba6b4141de9f0fcc3e42370201cb158741b4bdfe520199eb6278. Theorem1.1 pp1–2; §2definitions/Picardconstruction pp2–5; Proposition3.1 pp5–6; Lemmas3.3/3.5 andClaim3.4 p7; Proposition3.6 pp7–9; Claim3.7/final contradiction pp9–10. Referee acknowledgement is present; journal publication not verified, so dated preprint standing is retained."]
])

add("FIELD_READ_DOCUMENTS.tsv", [
    ["Esnault–Kerz; arXiv2601.18711v3","2026-12-01",
     "dated preprint; full proof read; referee acknowledgement present; no journal publication verified",
     "in book as a dated theorem claim with exact category and twist quantifier",
     "sec:analytic-moduli-bridge",
     "Full10pages read. Ordinary Grauert theorem remains true; failure concerns the finite-cover definable site. Some positive twist fails, not all. Both author publication pages still list the work as a preprint; arXiv version/date checked directly. Imported definable-Oka/GAGA and uniform-Serre inputs remain identified classical dependencies; primary definable-Chow proof read."],
    ["Shen–Yu; arXiv2511.12211","2025-11-15",
     "preprint located; primary abstract read",
     "excluded from mathematical reliance",
     "Alternative superconnection proof of Grauert finiteness is not required for the selected nuclear-complex explanation.",
     "Primary arXiv abstract and54-page length checked; no proof reading claimed. Complete Demailly IX§5 is used instead."],
    ["Ortu, The analytic moduli space of holomorphic submersions; DOI10.1017/fms.2026.10252","2026-07-06",
     "published Forum of Mathematics Sigma14,e99; primary abstract/metadata read",
     "excluded from mathematical reliance",
     "Stable submersions over a fixed compact Kähler base with an optimal symplectic connection form a distinct metric/stability moduli problem.",
     "Official publisher metadata: published6July2026, accepted1June2026,31pages; arXiv2306.09137 identified. No full proof read or theorem used in the chapter."],
    ["Manetti, Lectures on deformations of complex manifolds; arXivmath/0507286","2005",
     "published lecture text in2004; fetched primary preprint; selected statement only read",
     "not used as a proof source",
     "Its SectionIV.7 expressly states Kuranishi without proof; the complete Douady Exposé277 proof was read and used instead.",
     "Read TheoremIV.36 and context pp63–64, plus the explicit introductory statement that analytic Kuranishi is not proved in these lectures. No claim to read the183-page work in full."],
    ["Verbal ideals and unobstructed complex parallelisable nilmanifolds; DOI10.1007/s00209-026-04035-2","2026",
     "published article located; primary indexed excerpt read",
     "excluded from mathematical reliance",
     "A special nilmanifold unobstructedness problem is outside the present general finiteness/moduli construction.",
     "No theorem from this article is used and its full proof was not read."]
])

who = "GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting"
checks = [
    ("W:ANALYTIC:raw-range","complete bilingual rereading",
     "All119/200–202,220–222 read completely French beside English before writing; analytic portions separated by actual headings, not old offset IDEA range. Complete66/002 French read, with no supplied English. Root authored W-R34 range corrected to actual pages."),
    ("W:ANALYTIC:proper-nuclear","full primary proof reading and scoped reconstruction",
     "Demailly IX§5 all20printedpages read. Proper finite nested Stein covers, nuclear restriction, finite-head/small-tail relative Schwartz argument and mapping-cone finite-free model explained. No unsupported perfectness over singular S or ordinary-base-change assertion."),
    ("W:ANALYTIC:all-degrees-P1","independent explicit calculation",
     "Frames e∞=z^d e0 give H0 basis1..z^d for d≥0 and H1 basisz^(d+1)..z^-1 for d≤−2. R0 andR1 product pushforwards are free of ranksd+1 and−d−1 in disjoint ranges, higher zero; arbitrary-base-change claim follows from explicit product calculation."),
    ("W:ANALYTIC:base-change","independent complex calculation",
     "O --t→O in degrees0,1 has sheafH0=0,H1=O/t; at0 derived fiber hasH0=H1=C. Distinguishes cohomology-sheaf tensor from derived tensor and shows Euler characteristic constant."),
    ("W:ANALYTIC:open-boundary","independent Nakayama/Laurent calculations",
     "Punctured-disc stalk M=zM≠0 cannot be finite. Hartogs bidisc integral extends functions, but negative-negative Laurent monomials remain independent in punctured-bidiscH1 after every shrink. Coherence with point support would imply finite length, contradiction. No general Frisch–Siu criterion is fabricated."),
    ("W:ANALYTIC:support-and-duality","primary proof and explicit pairing calculation",
     "Compact-support ∂bar exactness forces all entire-function moments to vanish; a nonnegative compact bump violates h=1. Demailly VI7 full Serre-duality proof read. P1 residue pairing z^j withz^ell is1 exactlyj+ell=−1; K=O(-2), cohomological dualizing shift[1] checked."),
    ("W:ANALYTIC:picard","primary proof and first-order cocycle calculation",
     "Exponential sequence plus Kähler Hodge splitting gives lattice H1Z inH1O and Pic0 torus. Transition perturbationsgij(1+εaij), cocycles and gauge coboundaries yieldH1O; H2 obstruction and H0 automorphisms explicitly distinguished. P1 no tangent; elliptic curve tangent1."),
    ("W:ANALYTIC:kuranishi","complete primary proof with visual equation check",
     "All Douady Exposé277 pp7–13 read; pp9–13 visually inspected. Slice and privileged-polydisc ideal argument preserve nonreduced bases. Standard normalized Maurer–Cartan convention givesφ=u−h[φ,φ]/2,κ=H[φ,φ]/2,F=κ+h[F,φ]; small-norm contraction provesκ=0 iff integrable. H0=0 gives marked local universality; otherwise semiuniversality retained."),
    ("W:ANALYTIC:douady","complete principal construction and supporting proofs",
     "All Section9 pp76–85 read: quotient tangent Hom, privileged finite charts, Banach-module graph equations, overlap equalizer, idempotent fixed locus, gluing and compact-identity finite-dimensionality. Supporting exact proof portions listed in SOURCES. Separated ambient analytic space explicit."),
    ("W:ANALYTIC:double-point","independent local family calculation",
     "Div2(P1)=P2 binary-quadratic parameters, local monic z²+bz+c quotient free withbasis1,z. AtI=(z²), Hom(I,O_Z)=O_Z is2dimensional. z²−s stays finite flat rank2 at the nonreduced central fiber and has discriminant4s."),
    ("EK2026:1.1","full current primary proof and hypothesis audit",
     "Completev3 all10pages read. Fixed o-minimal expansion containsR_an; direct image uses definable finite-cover site. Compact restriction proves analytic comparison; assuming all positive twists coherent forces definable Picard map via finite frames/Quot; character torus gives semialgebraic transitions and nonconstant unitary restriction; definable Chow forces algebraicGm→abelian, which must be constant. Some twist fails, not every twist. No contradiction to ordinary Grauert or claim of journal publication."),
    ("PS2009:4.5","primary proof reading",
     "Author2005 version full Theorems3.1–3.2,4.1,4.4 andCor4.5 read via primary web; boundary-dimension induction and projective closure followed. Shiffman/ordinary Chow are acknowledged classical inputs. Local failed PDF was renamedHTML, so no binary source-reading claim is made.")
]
add("CHECK_EVENTS_READ_DOCUMENTS.tsv",
    [[i,"2026-12-04",who,t,o] for i,t,o in checks])
add("RESULTS_READ_DOCUMENTS.tsv", [[
    "EK2026:1.1",
    "For every fixed o-minimal expansion of R_an, there is a smooth projective definable morphism and a definable coherent sheaf whose direct image is not definable coherent; the Picard-family example has some positive twist failing.",
    "dated preprint theorem claim; complete proof read and checked at its identified classical inputs; referee acknowledgement present; no journal publication verified",
    "There is no definable Grauert direct image theorem",
    "arXiv2601.18711v3, 1December2026",
    "Theorem1.1",
    "sec:analytic-moduli-bridge; thm:analytic-definable-obstruction",
    "All-twist coherence would construct a definable nonconstant Gm→Pic0 map from a family of rank-one local systems; definable Chow makes it algebraic, whereas any algebraic Gm→abelian map is constant."
]])
add("SEARCH_DOCUMENTS.tsv", [
    ["2026-12-04","W-R34;W-M063","arXiv-domain current search; system2",
     'site:arxiv.org "analytic" "Picard" "deformation" 2026 2025',
     "Located current analytic-moduli and direct-image leads; arXiv2601.18711 and2511.12211 subsequently verified on primary abstracts.",
     "Include Esnault–Kerz after fullproof; exclude alternative Shen–Yu proof from reliance."],
    ["2026-12-04","W-R34;W-M063","web current search; system2",
     "complex analytic moduli proper direct image Grauert theorem 2026 2025",
     "Located Esnault–Kerz definable countertheorem and Ortu2026 published holomorphic-submersion moduli paper.",
     "Include exact definable-scope countertheorem; Ortu abstract/metadata considered and excluded as a separate stability/metric problem."],
    ["2026-12-04","W-R34;W-M063","arXiv and primary-publication verification; system1; recency365",
     'site:arxiv.org/abs/2601.18711 "Definable" Grauert; Esnault Kerz There is no Definable Grauert publication',
     "Primary arXiv page confirmsv3 dated1December2026; author publication pages list preprint, with no journal publication verified. Complete10-pagev3 read.",
     "Use dated preprint status and exact some-positive-twist quantifier; ordinary analytic theorem remains unchanged."]
])

ledger = r/"records/DOCUMENTS_FETCHED.tsv"
with ledger.open(newline="") as f:
    rows = list(csv.reader(f, delimiter="\t"))
for row in rows[1:]:
    if "Manetti2004Deformations.pdf" in row[0]:
        row[2] = "not recorded; request URL retained"
        row[-1] = "2026-12-04"
with ledger.open("w", newline="") as f:
    csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)
p = r.parent/"WEB_SOURCES_DOCUMENTS/PeterzilStarchenko2009_primary_proof_web.json"
add("DOCUMENTS_FETCHED.tsv", [[
    str(p.relative_to(r.parent)),
    "https://math.haifa.ac.il/kobi/analytic.pdf",
    "primary web retrieval, not a local PDF",
    hashlib.sha256(p.read_bytes()).hexdigest(),
    p.stat().st_size,"2026-12-04"
]])
with (r/"audit/DOCUMENTS_RECENT_RESULT_LABELS.md").open("a") as f:
    f.write("\n| EK2026:1.1 | Esnault–Kerz, arXiv2601.18711v3, Theorem1.1, 1December2026 | thm:analytic-definable-obstruction | sec:analytic-moduli-bridge | Some positive twist has a noncoherent definable direct image; ordinary Grauert remains true. Full10-page proof read; dated preprint, journal publication not verified. |\n")
with (r/"OPEN_DECISIONS.md").open("a") as f:
    f.write("\n### Analytic programme bridge: actual ranges and current theorem scope (4 December 2026)\n\nW-R34 belongs to the analytic portions of119/200–202,220–222, not the older offset range. All six complete leaves were reread beside English; topic9 of66/002 was reread in the complete French leaf, with no supplied English. The chapter treats proper coherent direct images, open-boundary/depth examples, compact supports, precise curve duality, Picard parameters, Kuranishi local deformations and Douady embedded-subspace existence. Riemann–Roch/deRham/rigid programme lines cross their actual chapters. Esnault–Kerz2601.18711v3, revised1December2026, is included only with its definable-site and some-positive-twist quantifiers; all10pages were read. It contains a referee acknowledgement but no journal publication was verified. Failed Peterzil–Starchenko binary retrieval was HTML and renamed; its exact relied proof portions were read through the primary web PDF instead. Manetti's stated Kuranishi theorem is not a proof source; complete Douady Exposé277 is used.\n")
print("Analytic bridge records appended.")
