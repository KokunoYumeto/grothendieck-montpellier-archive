"""Rebuild original section metadata; the input manuscripts are not copied."""
from pathlib import Path
import csv
import json
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
DATE = "2026-12-03"
WHO = "GPT-6 Astra Pro (OpenAI); effort setting not exposed; run crystalline"
WB = "https://github.com/KokunoYumeto/schemes-and-moduli-workbench"
ARCHIVE = "https://github.com/KokunoYumeto/grothendieck-montpellier-archive"
papers = {}


def paper(key, title, identifier="", url=WB, locator="", status="proved", kind="supplied", file=""):
    papers[key] = dict(title=title, identifier=identifier, url=url, locator=locator,
                       status=status, kind=kind, file=file)


ownkeys = {
    "E_IIIB_01_LIFTING": "cLifting",
    "E_IIIB_02_REDUCED": "cReduced",
    "E_IIIB_03_LUBINTATE": "cLubinTate",
    "E_IIIB_04_DERIV": "cDerivatives",
    "E_IIIB_05_POINCARE": "cPoincare",
    "E_IIIB_06_WEAKLEF": "cWeakLefschetz",
    "E_IIIB_07_STABLE": "cStable",
    "E_IIIB_08_ORDINARY": "cOrdinary",
    "E_IIIB_09_WEAKFORMAL": "cWeak",
    "E_IIIB_10_NUMERICAL": "cNumerical",
}
with (ROOT / "sources/ours/PAPERS.tsv").open() as f:
    for row in csv.DictReader(f, delimiter="\t"):
        if row["key"] not in ownkeys:
            continue
        # The archive extraction uses canonical short folders; locate actual files.
        candidates = list((ROOT / "sources/ours").glob(row["key"] + "*/src/paper.tex"))
        path = str(candidates[0].relative_to(ROOT))
        st = "proved and independently checked"
        if row["key"] == "E_IIIB_06_WEAKLEF":
            st = "proved"
        public_url = "https://hexagonmath.org/" + row["hexagon_id"] if row["hexagon_id"] else WB
        paper(ownkeys[row["key"]], row["title"], row["hexagon_id"] or "in preparation",
              public_url, status=st, file=path)

volumes = {
    "cHypersurfaces": ("01_hypersurface", "Mod p monodromy and Frobenius distributions of ordinary hypersurfaces, after Grothendieck and Katz"),
    "cInertia": ("02_inertia", "The wild torsion index in Grothendieck's inertia question"),
    "cSmallPrimes": ("02b_small_primes", "Finite torsion and special inertia at two and three, after Grothendieck, Raynaud and Bondarko"),
    "cTheta": ("03a_theta_monodromy", "Frobenius monodromy of curves on abelian surfaces, after Grothendieck, Mumford and Cartier"),
    "cRanks": ("03b_frobenius_ranks", "Frobenius ranks of curves on abelian surfaces in characteristic two, after Grothendieck and Cartier"),
    "cNonordinary": ("03c_nonordinary_monodromy", "Frobenius monodromy of curves on nonordinary principally polarized abelian surfaces, after Grothendieck, Mumford and Cartier"),
    "cLefschetzVolume": ("04_lefschetz", "Counterexamples to integral weak Lefschetz in Grothendieck's Cristaux, after Raynaud and Mukai"),
    "cOrdinaryVolume": ("05a_ordinary_crystals", "Grothendieck's comparison of infinitesimal crystals and stratifications, after Jiang"),
    "cWeakVolume": ("05b_weak_formal", "Integral and rational cohomology of Grothendieck's weak-formal site"),
}
for key, (stem, title) in volumes.items():
    file = f"sources/volumes/VOL_III_B_CRYSTALS/papers/VOL_III_B_CRYSTALS_papers_{stem}.tex"
    paper(key, title, "in preparation; expanded volume manuscript", file=file)

primary = {
    "cJiang": ("Andy Jiang", "The derived ring of differential operators", "2023", "https://arxiv.org/abs/2303.16083", "arXiv:2303.16083v1", "jiang"),
    "cLau": ("Eike Lau", "Relations between Dieudonné displays and crystalline Dieudonné theory", "2014", "https://doi.org/10.2140/ant.2014.8.2201", "Algebra Number Theory 8 (2014), 2201–2262", "lau"),
    "cLauDivided": ("Eike Lau", "Divided Dieudonné crystals", "2018", "https://arxiv.org/abs/1811.09439", "arXiv:1811.09439v2", "lau_divided"),
    "cOgus": ("Arthur Ogus", "Cohomology of the infinitesimal site", "1975", "https://www.numdam.org/article/ASENS_1975_4_8_3_295_0.pdf", "Ann. Sci. ÉNS 8 (1975), 295–318", "ogus"),
    "cIllusie": ("Luc Illusie", "Grothendieck and differential calculus", "2025", "https://doi.org/10.5802/crmath.764", "C. R. Math. 363 (2025), 829–841", "illusie"),
    "cOda": ("Tadao Oda", "The first de Rham cohomology group and Dieudonné modules", "1969", "https://www.numdam.org/item/ASENS_1969_4_2_1_63_0.pdf", "Ann. Sci. ÉNS 2 (1969), 63–135", "oda"),
    "cKatzOda": ("Nicholas M. Katz and Tadao Oda", "On the differentiation of de Rham cohomology classes with respect to parameters", "1968", "https://www.its.caltech.edu/~matilde/GaussManinKatzOda.pdf", "J. Math. Kyoto Univ. 8 (1968), 199–213", "katzoda"),
    "cPrisms": ("Bhargav Bhatt and Peter Scholze", "Prisms and prismatic cohomology", "2022", "https://www.math.uni-bonn.de/people/scholze/prisms.pdf", "Theorem 1.8 in author PDF", "prisms"),
    "cKatzDerivatives": ("Nicholas M. Katz", "Divisibilities, congruences, and Cartier duality", "1981", "https://web.math.princeton.edu/~nmk/old/divcongCartier.pdf", "J. Fac. Sci. Univ. Tokyo IA 28 (1981), 667–678", "katz81"),
    "cZink": ("Thomas Zink", "The display of a formal p-divisible group", "2002", "https://www.numdam.org/article/AST_2002__278__127_0.pdf", "Astérisque 278 (2002), 127–248", "zink"),
    "cCaradotLin": ("Antoine Caradot and Zongzhu Lin", "Differential graded algebras with divided powers and homotopy Lie algebras", "2026", "https://arxiv.org/abs/2511.22614v4", "arXiv:2511.22614v4", "caradot"),
    "cZibrowius": ("Marcus Zibrowius", "The gamma-filtration on the Witt ring of a scheme", "2018", "https://arxiv.org/abs/1411.3198", "Q. J. Math. 69 (2018), 549–583", "zibrowius"),
    "cCartan": ("Henri Cartan", "Théories cohomologiques", "1976", "https://doi.org/10.1007/BF01390140", "Invent. Math. 35 (1976), 261–271", "cartan_correct"),
    "cKedlaya": ("Kiran S. Kedlaya", "Notes on isocrystals", "2022", "https://arxiv.org/abs/1606.01321v6", "arXiv:1606.01321v6; Remark 2.10", "kedlaya"),
    "cMilneGroups": ("J. S. Milne", "Algebraic Groups and Arithmetic Groups", "2006", "https://webusers.imj-prg.fr/~christophe.cornut/M2/Ref/Milne_AlgGroups.pdf", "Version 1.01, June 4, 2006; Section 2", "milne_groups"),
    "cSerre": ("Jean-Pierre Serre", "Sur les groupes de Galois attachés aux groupes p-divisibles", "1967", "https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/proc-local.pdf", "Proceedings of a Conference on Local Fields, pp. 118–131", "serre"),
}
for key, (author, title, year, url, ident, stem) in primary.items():
    paper(key, title, ident, url, kind="primary")
    papers[key].update(author=author, year=year, stem=stem)

sections = {
    "01": "Differentials, divided powers, and the choice of a site",
    "02": "The crystalline information in a p-divisible group",
    "03": "Invariant derivatives and the denominators of a pairing",
    "04": "Lefschetz restriction, stable Frobenius, and variation",
    "05": "Operations, quadratic forms, and integral cochains",
}
rows = []
checks = []


def add(id, statement, key, locator, section, status=None, note=""):
    keys = key.split(";")
    ps = [papers[x] for x in keys]
    st = status or ps[0]["status"]
    if not note:
        note = ("Statement and stated hypotheses matched to supplied manuscript; current-run reading is not a full independent proof check."
                if ps[0]["kind"] == "supplied" else
                "Primary source read at the listed locator; carried as established background with the scope stated in the exposition.")
    if st == "proved and independently checked":
        note += " Independent-reading status is reported in the supplied credits (Claude Opus 5.5, effort max); it does not assert a fresh independent review by this run."
    if any("Volume" in k or k in volumes for k in keys):
        note += " Later volume: detailed external referee reports were not bundled; report indexes and manuscript credits were inspected, not treated as formal certificates."
    rows.append(dict(id=id, statement=statement, status=st,
                     paper="; ".join(p["title"] for p in ps),
                     identifier="; ".join(p["identifier"] for p in ps),
                     locator=locator, source_url="; ".join(p["url"] for p in ps),
                     section=sections[section], check_note=note))
    checks.append(dict(statement_id=id, date=DATE, who=WHO,
                       type=("used and rechecked in this run" if st == "definition"
                             else "carried as background without fault found"),
                       outcome=note))


add("C001", "Affine-line de Rham monomial calculation in characteristic p; over W(k) for perfect k the class x^(p-1)dx is nonzero and killed by p, also in integral MW cohomology.", "cWeak", "Theorem A; direct monomial calculation", "01", status="proved")
add("C002", "Definitions of divided powers, crystalline tests, and quasi-coherent crystals with specified pullback isomorphisms.", "cLauDivided", "Section 3, pp. 8–9; standard PD identities", "01", status="definition")
add("C003", "Smooth proper W(k)-lift de Rham cohomology canonically computes crystalline cohomology of its special fiber.", "cIllusie", "Section 3, pp. 834–835", "01")
add("C004", "Cartier isomorphism for a smooth morphism in characteristic p, including inverse Cartier's coordinate formula.", "cIllusie", "Theorem 2 and local calculation", "01")
add("C005", "For a bounded prism and smooth p-adic formal X, Frobenius-twisted completed derived specializations give de Rham cohomology and, for I=(p), crystalline cohomology.", "cPrisms", "Theorem 1.8(1),(3)", "01")
add("C006", "Katz–Oda's Gauss–Manin connection from the base-form filtration is integrable and compatible with cup products.", "cKatzOda", "Theorem 1, p. 204; Theorem 2, pp. 209–210", "01")
add("C007", "Ordinary stratification is compatible diagonal-neighborhood transport with its cocycle identity.", "cOrdinary", "Section 2", "01", status="definition")
add("C008", "For flat lfp X/S over locally Noetherian S, ordinary infinitesimal crystals and ordinary stratifications are equivalent for coherent coefficients and separately for arbitrary-rank flat coefficients, on small/big arbitrary classical tests.", "cOrdinary", "Theorems A and B", "01")
add("C009", "Failure of faithful restriction over a non-Noetherian base even for structure-crystal automorphisms, and over F_p[t] with noncoherent nonflat target O_T tensor (R[t^-1]/R).", "cOrdinary", "Theorems C and D", "01")
add("C010", "Jiang's derived comparison under underived Noetherian base, separated finite-type finite-Tor-amplitude morphism hypotheses.", "cJiang", "Theorem 0.7 (=Theorem 6.3), Appendix B", "01")
add("C011", "The chosen weak-formal site has W-flat weakly complete finite-type tests B with B/pB surjecting to O_X(U) for an affine open U in X, with nilpotent kernel; nilpotence alone does not force W-flatness.", "cWeak", "Definition 1.1 and following flatness clarification", "01", status="definition")
add("C012", "Integral weak-formal H1 vanishes on A1 and Gm; integral MW comparison fails on A1 and rationalized-cohomology comparison fails on Gm.", "cWeak", "Theorem A", "01")
add("C013", "Rational weak-formal H1 canonically equals rigid H1 for smooth separated finite-type X; exact constants at integral/finite/rational levels; integral H1 injects into rational H1.", "cWeak", "Theorems B and C", "01")
add("C014", "Integral weak-formal H1 is finite free and p-complete on every smooth separated finite-type X, with rank bounded by rigid H1 dimension.", "cWeak", "Theorem D", "01")
add("C015", "Affine-line finite-level H1 equals product/direct-sum quotient L_n; connecting map identifies H2[p^n]; full H2 torsion is (K/W)^(|k|^aleph0); exact coefficient-limit sequence.", "cWeakVolume;cWeak", "Expanded Theorem E and corollary following Theorem D; posted Theorem E gives a countable-sum injection", "01", status="proved")
add("C016", "Proper integral weak-formal H1 equals ordinary infinitesimal inverse limit and the integral Frobenius-stable crystalline lattice; over algebraically closed k equals constant-W_n étale inverse limit without lift; supersingular elliptic example.", "cWeakVolume;cWeak", "Expanded Theorem F and Corollary 1.7; posted Theorem F", "01", status="proved")
add("C017", "Integral weak-formal additive torsors and H1 are invariant under every dense open in smooth separated finite-type X; prior theorem covered smooth-component divisors.", "cWeakVolume;cWeak", "Expanded Theorem H; posted Theorem G", "01", status="proved")
add("C018", "Rational comparison with rigid cohomology in degrees at least two for this exact flat weak-formal site remains open.", "cWeakVolume", "Section 'Scope and remaining questions'", "01", status="open")
add("C019", "Exact stable extraction on finite-length semilinear modules and Ogus's finite-level ordinary-infinitesimal to stable-crystalline comparison in the stated smooth proper embeddable setting.", "cOgus", "Lemma 4.8, Theorem 4.9, Remark 4.10, pp. 314–316", "01")
add("C020", "Definitions and conventions for p-divisible groups, Cartier duals, Dieudonné operators and crystalline realization.", "cLau;cLauDivided", "Introduction and Section 1; Divided Dieudonné crystals Section 3", "02", status="definition")
add("C021", "For an abelian variety over perfect k, the contravariant module of A[p] is H1_dR(A/k), with F,V and its Hodge exact sequence.", "cOda", "Theorem 5.10 and Corollary 5.11, pp. 126–131", "02")
add("C022", "Over reduced F_p[a,b,c,d]/(ac,ad,bc,bd), a nonzero p-torsion filtered crystalline map D(mu)→D(Qp/Zp) has no originating group morphism; persists over R[t1,t2,...].", "cReduced", "Theorem A; filtered corollary; scalar tau and finite detector in Sections 2–4; archive cote 129 scan 114", "02")
add("C023", "Normalized special-fiber/de Rham Lubin–Tate lattices, with Z_p-dual trace lattice and identity-normalized rational comparison.", "cLubinTate", "Section 1 setup; Section 3 normalization", "02", status="definition")
add("C024", "Lubin–Tate tangent lattice equals Omega^vee; full lattices agree iff e<=p; all elementary exponents are paired ±d_ij with zeros; sharp mutual containment max(0,e-p).", "cLubinTate;cLau", "Theorems A–C and sharp-containment corollary; Lau Corollary 6.7 and Proposition 7.1", "02")
add("C025", "For p=2, f=1, e=3, the explicit 3x3 comparison matrix has relative exponents -1,0,1.", "cLubinTate", "Theorem C and binomial Eisenstein example", "02", status="proved")
add("C026", "Height-bound hypothesis H_h, normalized invariant derivation, slope c_h and floor-sum E_h.", "cDerivatives", "Section 1 setup and hypothesis H_h", "03", status="definition")
add("C027", "Optimal invariant-derivative floor and affine bounds over p-torsion-free Z_(p)-algebras satisfying H_h, exact digit identity and sharp values at exact height.", "cDerivatives", "Theorem A", "03")
add("C028", "Height-two derivative bound, D^p divisibility, and exact factorial endpoint loss at n=p^2-1.", "cDerivatives", "Theorem B", "03")
add("C029", "Honda dual is integral and actually Cartier dual over W(F_q); directional, digit, compositional and mixed loss-one derivative bounds over every Z_p-algebra, with sharp witnesses.", "cDerivatives", "Theorem C", "03")
add("C030", "Arbitrary-unit cyclic displays and actual complementary duals have sharp directional and mixed derivative bounds with affine loss equal to codimension.", "cDerivatives", "Theorem D", "03")
add("C031", "Exact total slope formula and balanced dual sums; sharp inequalities S<=4m(h-m)c2/h<=hc2, equality exactly for even alternating type.", "cDerivatives", "Theorem E", "03")
add("C032", "Mumford–Zink construction of the display-pairing to biextension map, duality and isomorphism under the stated nilpotence/F-nilpotence hypotheses.", "cZink", "Proposition 106; equations 216–218; Proposition 121; Theorem 122", "03")
add("C033", "Normalized primitive Honda Poincaré kernel, invariant frame, rational splitting and weighted coefficient valuations.", "cPoincare", "Section 1 conventions", "03", status="definition")
add("C034", "Every-prime first Poincaré poles, unit mixed derivatives, unbounded denominators, explicit isotropic radius obstruction and persistence for nonzero integer/odd-prime half-integer powers.", "cPoincare", "Theorem A", "03")
add("C035", "Odd-prime exact full multivariate threshold p*r, noncancellation under nonzero integral prefactors and complete primitive logarithm formula.", "cPoincare", "Theorem B", "03")
add("C036", "Odd-prime height>=3 arbitrary-unit model: primitive mixed-line detector, exact w_k radius and factorial slope c_k for nonzero integral prefactors, with specified frame/CM invariances.", "cPoincare", "Theorem C", "03")
add("C037", "For scalar p^a lambda with a>=1, exact pure-kernel radius r_j, detecting sequence and factorial slope p^j/(q-1); only uniform lower bound asserted for all integral prefactors.", "cPoincare", "Theorem D", "03")
add("C038", "Rational quadratic gauge changes the exact line threshold to max(w_k,(s-v_p(c))/2) and factorial slope accordingly over the unramified coefficient ring.", "cPoincare", "Theorem E", "03")
add("C039", "For two scalar Honda copies at odd p and h>2, specified invariant no-XY correction with integral coboundaries is integral in group coordinates and yields sharp mixed factorial bounds.", "cPoincare", "Theorem F", "03")
add("C040", "Special inertia character of the potentially-good filtration class is well-defined independently of choices; definition of the uniform torsion index.", "cInertia", "Section 1; Lemma 1.1", "02")
add("C041", "For p>=5 and e=(p-1)p^v k, p∤k, sharp uniform height-two torsion index v+ceil((1+log_p((p-1)k))/2), including all fields of that ramification.", "cInertia", "Theorem 1.3 and Corollary 1.4", "02")
add("C042", "Sharp height-two indices are 2 at (p,e)=(3,1),(3,2) and 3 at (2,1); prescribed-field elliptic failures; dyadic potentially supersingular pairs need only 8-torsion.", "cSmallPrimes", "Theorem 1.1", "02")
add("C043", "Katz's stronger height-two floor estimate assumes the p-torsion translate-sum condition on the function.", "cKatzDerivatives", "Main Theorem 3.11, p. 672; distribution/logarithm formulas Theorem 1.6 and Corollary 1.8", "03")
add("C050", "Explicit characteristic-two Raynaud-type surface and root cover with dimensions 2,4,6,556; coherent degree threshold; product threefold has injective restriction with torsion cokernel exactly in degree one.", "cWeakLefschetz", "Definition 1.1 and Theorem A", "04")
add("C051", "In every positive characteristic, specified very ample surface failure and product threefold with integral restriction injective in every degree and saturated exactly from degree two.", "cWeakLefschetz", "Theorem B (2 December current revision)", "04")
add("C052", "Characteristic-two threefold restriction injective exactly from degree three; killed-by-two crystalline kernels dimensions 2602,1 and coherent kernels 1203,1 in degrees one,two.", "cWeakLefschetz", "Theorem C", "04")
add("C053", "Later full kernels in the previous example are exactly (W/2)^2602 and W/2.", "cLefschetzVolume", "Theorem C", "04")
add("C054", "Finite-level and inverse-limit definitions of Frobenius-stable extraction retain stable torsion.", "cStable", "Section 2", "04", status="definition")
add("C055", "Stable Lefschetz for every smooth ample divisor: stable isomorphism/injective saturated range and exact correction 0→T^n(X)[p]_st→(E/pE)_st→(E_O)_st→0.", "cStable", "Theorem A", "04")
add("C056", "Stable vanishing module is finite free; its rank counts p-adic unit reciprocal roots of the integral ell-independent vanishing Frobenius polynomial.", "cStable", "Theorem B", "04")
add("C057", "All geometric/arithmetic finite Frobenius monodromy groups of ordinary projective hypersurfaces, including the characteristic-two covector stabilizer; sharp degree n+2 residue threshold.", "cHypersurfaces", "Theorems 1.1, 1.3, 1.5, 1.6; independent cubic-boundary input Theorem 1.2", "04")
add("C058", "Exact limiting projective hypersurface residue frequencies and plane-curve rational p-torsion distributions from the computed groups, with O(q^-1/2) errors.", "cHypersurfaces", "Theorems 1.7 and 1.8", "04")
add("C059", "Every-degree theta-curve monodromy on fixed ordinary principally polarized characteristic-two surfaces; canonical even-degree covectors and arithmetic permutation quotient; integral Hasse divisor and normal GL8 block.", "cTheta", "Theorem 1.1", "04")
add("C060", "Generic stable ranks in odd-degree polarizations, rank-one indexed systems, all rectangular products and primitive odd-prime systems; radical-map degrees and Euler-divisor stable rank.", "cRanks", "Theorem 1.1", "04")
add("C061", "Exact full permitted nonordinary theta-curve images in the stated product/generic/fixed-degree ranges; universal odd-degree GL8 block.", "cNonordinary", "Theorem 1.1", "04")
add("C062", "Full-image problem for remaining fixed nonordinary surfaces/degrees, including vanishing of the residual odd-degree subspace, remains unresolved in the supplied work.", "cNonordinary", "Scope following Theorems 1.1–1.2 and residual-action discussion", "04", status="open")
add("C063", "Projective finite-monodromy realization and co-Lie splitting equivalent to lifting the representation modulo p^2 in dimension>=2; sharp minimum ranks 4,3,2 for p=2,3,>=5.", "cLefschetzVolume", "Theorem D; theorems 'Surface realization' and 'Sharp minimum rank'", "04")
add("C064", "Fixed odd-degree nonordinary geometric image has specified residual parabolic form; full GL iff residual R=0, with odd-prime dimension bound.", "cNonordinary", "Theorem 1.2", "04")
add("C070", "Grothendieck–Witt and Witt rings with hyperbolic quotient K0→GW→W→0.", "cZibrowius", "Introduction, p. 2", "05", status="definition")
add("C071", "Exterior powers give GW(X) a special lambda-ring; first gamma-filtration steps and possibly strict third inclusion; hyperbolic plane over R shows exterior-square operation fails to descend to W.", "cZibrowius", "Theorems 1 and 2, pp. 2–3; determinant calculation of the hyperbolic plane", "05")
paper("cArchive", "Grothendieck Montpellier archive: page-by-page edition", "cotes 93, 133, 153", ARCHIVE, kind="archive")
add("C072", "Finite-set injection decomposition gives binomial disjoint-union identity; arbitrary maps decompose by fiber partitions with n!/prod(alpha_i! (i!)^alpha_i) multiplicity.", "cArchive", "Cote 133 scans 20–23; fresh elementary combinatorial proofs", "05", status="proved")
add("C073", "Definition of strict PD dg algebras with odd-square and differential/divided-power compatibilities.", "cLifting", "Section 1", "05", status="definition")
add("C074", "Every nonzero ring admits the square-zero nonpositive finite-free-complex counterexample to unrestricted PD lifting.", "cLifting", "Theorem A and Section 2", "05")
add("C075", "Exact H1 Hom obstruction to chain lifting; torsor of lifts; unrestricted universal surjections characterize contractibility and acyclic-kernel surjections characterize K-projectivity.", "cLifting", "Proposition 1.1 and Example 1.2", "05")
add("C076", "Free strict PD algebra injects into signed invariant tensors with one k[2] summand for each odd-repeated multiset; F2 counterexample to uniqueness.", "cLifting", "Theorem B and Section 3", "05")
add("C077", "Integer-valued polynomial binomial basis and degree-associated-graded divided-power ring, with tails I_i.", "cNumerical", "Section 1 coefficient algebra", "05", status="definition")
add("C078", "Definition of weighted divided-power cochains by Gamma(Phi) tensor exterior(Psi), differential and coefficient map.", "cNumerical", "Definition 1.1", "05", status="definition")
add("C079", "Cartan weighted comparison identifies degree q cohomology with H^q(X,Z) for q<=w and has binomial product factor.", "cCartan", "Section 7, pp. 269–271, visually read from the GDZ scan", "05")
add("C080", "Every filtered Int(Z)-bilinear pairing between arbitrary exhaustive lifts of I1,I1 and I2 with zero negative filtration is zero.", "cNumerical", "Theorem A; Section 3 denominator/root proof", "05")
add("C081", "No natural exhaustive filtered derived cochain algebra with the specified Int(Z) coefficient map and Cartan weighted associated graded preserving products exists.", "cNumerical", "Theorem B; circle/torus proof", "05")
add("C082", "Caradot–Lin v4 Proposition 3.10 unrestricted lifting assertion is false over every nonzero base ring.", "cCaradotLin;cLifting", "Caradot–Lin Proposition 3.10; corrected by Lifting Theorem A (C074)", "05", status="refuted")
add("C083", "Caradot–Lin v4 Theorem 3.9 signed-tensor free strict PD uniqueness assertion is false with 2-torsion.", "cCaradotLin;cLifting", "Caradot–Lin Theorem 3.9; corrected by Lifting Theorem B (C076)", "05", status="refuted")
add("C084", "Unrestricted integral crystalline hyperplane restriction injectivity and torsion-saturation assertions admitted in cote 4 are refuted by specified smooth very ample examples.", "cWeakLefschetz", "Cote 4 scans 4–5, sections 8.3 and equation 8.3.3; Theorems A–C (C050–C052)", "04", status="refuted")
add("C085", "Perfect-field F-isocrystals have the displayed Frobenius dual, exact faithful K-valued tensor functor, Qp scalar unit, and Tate twists clearing lattice denominators.", "cKedlaya", "Remark 2.10, p. 4; direct semilinear calculation; cote 10 scans 67–72", "01", status="definition")
add("C086", "Finite commutative group schemes over a field have Hopf-linear Cartier duality and biduality; continuous duals of inverse sequences of finite-dimensional algebras equal the direct limit of finite duals.", "cMilneGroups", "Section 2, Cartier duality, pp. 23–24; explicit continuity calculation; cote 43 scans 185–190", "02", status="proved")
add("C087", "For compact G in GL(V/Qp) with V semisimple, its algebraic envelope has reductive identity component and is the stabilizer of every invariant mixed tensor, on all Qp-algebras.", "cSerre", "Section 1, Propositions 2–3 and Lemma 1, pp. 120–121; printed excerpt cote 161-5 scans 4–7", "02", status="proved")
add("C088", "Local Gauss–Manin matrix equations give horizontal columns, dual period rows, and scalar Picard–Fuchs equations by finite-dimensional elimination over a curve's function field.", "cKatzOda", "p. 212, equation (17) and Remark (i); explicit matrix/elimination calculation; cote 93 scans 222–223", "01", status="proved")
add("C089", "On a smooth separated finite-type scheme over a field, line-bundle integrable connections satisfy alpha_j-alpha_i=dlog(g_ij) and d alpha_i=0; the truncated-de-Rham hypercohomology class vanishes exactly when these equations admit a solution.", "cArchive", "Cote 93 scans 214–215; direct Cech-de-Rham calculation", "01", status="proved", note="Supplied archive transcription read as a mathematical anchor. The displayed gluing and curvature equations were directly rederived; no archival wording is reproduced and no new result is claimed.")

# Explicit fresh checks, with their actual scope.
targeted = {
    "C001": "Recomputed d(x^n)=n*x^(n-1)dx and the coefficient-of-x^p obstruction to an integral primitive; argument works in the weak completion.",
    "C022": "Checked reducedness via the intersection (a,b)∩(c,d), reduced-ring root-of-unity argument, and nonzero detector monomial uv. Did not independently certify all PD-extension and crystalline descent steps.",
    "C024": "Read Lau's Proposition 7.1 including its Frobenius pullback; compared with the supplied normalization. This checks the convention, not all elementary-divisor arguments.",
    "C071": "Computed exterior-square determinant of the real hyperbolic plane as -1; signature detects the nonzero Witt class. Did not reprove the general lambda-ring theorem.",
    "C072": "Reconstructed the injection/disjoint-union bijection and counted set partitions by block sizes; no unrestricted tensor-separation assertion made.",
    "C074": "Reworked the full square-zero lifting counterexample and PD compatibilities. The only possible lift of epsilon is u and du=v is nonzero.",
    "C075": "Verified the Hom-cocycle defect and change-of-lift boundary calculation; checked why the unrestricted grading qualification is needed. General K-projectivity characterization carried from the supplied proof.",
    "C076": "Reworked the permutation-orbit sign argument for the graded cokernel; no splitting of complexes claimed.",
    "C079": "Read the actual Cartan scan §7 pp. 269–271, checked the coefficient tails and the factor (r+s)!/(r!s!) against the weighted definition.",
    "C080": "Reworked the adapted-basis recursion and both auxiliary-prime congruences in the source proof. The two lower-term factorial valuations vanish modulo p; the monic degree p-1 root contradiction proves the assertion.",
    "C081": "Followed the circle/torus reduction using finite filtration cofiber sequences, the I1/I2 modules and nonzero weight-two product; module theorem C080 is an explicit input.",
    "C085": "Checked semilinearity of sigma composed with ell composed with Phi inverse, Frobenius-equivariance of evaluation, scalar fixed field, and basis denominator-clearing for Tate twists.",
    "C086": "Checked the two transposed Hopf maps, finite biduality, the pairing zeta^a, and the factorization of continuous linear forms through one finite quotient of an inverse sequence.",
    "C088": "Checked the column/row sign convention, curvature matrix, and the N+1 derivatives in a rank-N differential module giving scalar period equations.",
    "C089": "Recomputed the change of connection form from e_j=g_ij e_i, its curvature, and the total-degree-one coboundary criterion in the affine Cech complex of Omega>=1.",
}
for id, outcome in targeted.items():
    checks.append(dict(statement_id=id, date=DATE, who=WHO,
                       type="targeted proof check", outcome=outcome))
for computation in json.loads((HERE / "computation_results.json").read_text()):
    for id in computation["statement_ids"]:
        checks.append(dict(statement_id=id, date=DATE, who=WHO,
                           type="computation or formal certificate",
                           outcome=f"{computation['kind']}: {computation['scope']} {computation['outcome']}. Exact replay: targeted_checks.py and computation_results.json; no formal certificate claimed."))
for id, refined in [("C082", "C074"), ("C083", "C076"), ("C084", "C050–C053")]:
    checks.append(dict(statement_id=id, date=DATE, who=WHO,
                       type=f"refuted, with the refined statement's id {refined}",
                       outcome="Matched the precisely scoped original assertion to its explicit counterexample and replacement."))

used_ids = set()
used_keys = set()
for path in HERE.glob("[0-9][0-9]_*.tex"):
    tex = path.read_text()
    used_ids.update(re.findall(r"\\Result\{(C\d+)\}", tex))
    for keys in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", tex):
        used_keys.update(keys.split(","))
assert used_ids == {r["id"] for r in rows}, (used_ids - {r["id"] for r in rows}, {r["id"] for r in rows} - used_ids)
assert used_keys <= papers.keys(), used_keys - papers.keys()
(HERE / "results.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
(HERE / "checks.json").write_text(json.dumps(checks, indent=2, ensure_ascii=False) + "\n")
(HERE / "paper_metadata.json").write_text(json.dumps(papers, indent=2, ensure_ascii=False) + "\n")

def texescape(s):
    return s.replace("&", r"\&").replace("_", r"\_")

bib = []
for key in sorted(used_keys):
    p = papers[key]
    if p["kind"] == "primary":
        author, year, note = p["author"], p["year"], p["identifier"]
    elif p["kind"] == "archive":
        author, year, note = "{Alexander Grothendieck}", "n.d.", p["identifier"] + "; Montpellier manuscripts, page-by-page edition"
    else:
        author, year = "{GPT-6 Astra (OpenAI)}", "2026"
        note = ("Hexagon " + p["identifier"] if re.match(r"\d{4}\.", p["identifier"])
                else p["identifier"].capitalize())
        if key == "cDerivatives":
            note += "; supplied current version 3; predecessor cited in source as Hexagon 2611.00938"
        if key == "cTheta":
            note += "; expands Full Frobenius Monodromy of Theta Curves, Hexagon 2611.01461v1"
    bib.append("@misc{" + key + ",\n"
               + "  author = {" + texescape(author) + "},\n"
               + "  title = {{" + texescape(p["title"]) + "}},\n"
               + "  year = {" + year + "},\n"
               + "  note = {" + texescape(note) + "},\n"
               + "  url = {" + p["url"] + "}\n}\n")
(HERE / "literature.bib").write_text("\n".join(bib))

source_rows = []
def src(section, cote, scans, paperkeys, notes):
    source_rows.append(dict(section=sections[section], cote=cote, scans=scans,
                            archive_url=f"https://grothendieck.umontpellier.fr/{cote}.pdf",
                            papers="; ".join(papers[k]["title"] for k in paperkeys),
                            notes=notes + " Transcription pointer: " + ARCHIVE))
src("01","5","3 selectively read; 4 inspected as reused printed material",["cIllusie"],"The site/connection/stratification diagram on scan 3 supplies orientation. Scan 4 is reused printed material and supplies no manuscript theorem here.")
src("01","6","6–7",["cOrdinary","cJiang"],"Ordinary infinitesimal crystals and coherent stratification comparison; exact maps and hypotheses.")
src("01","7","18–19",["cWeak","cWeakVolume"],"Weak-formal proposal and affine/proper tests; flat test condition is expressly a choice of the supplied paper.")
src("01","93","161–187 (mapped unit); 161–168 selectively read",["cKatzOda","cIllusie"],"Gauss–Manin construction and Cartier operator; surrounding scans are represented by the supplied source notes.")
src("01","10","67–87 (mapped unit); 67–72 and 86–87 selectively read",["cKedlaya"],"The crystalline tensor construction is anchored at 67–72. Scans 86–87 were inspected as classifying-topos and group-list material; no crystalline theorem is inferred from those later leaves.")
src("01","93","188–236 (mapped unit); 188–190, 200, 204, 213–215, 221–223 and 236 selectively read",["cKatzOda","cArchive"],"Connection/Picard/Chern/period bridge; the actual mathematical anchors are 214–215 for the gluing obstruction and 222–223 for periods. No universal comparison is inferred from the remaining programme.")
src("02","54","3, 5, 7",["cOda"],"Universal-extension/de Rham sequence and the finite A[p] question; reused printed leaves distinguished.")
src("02","8","48, 50",["cLubinTate","cLau"],"Printed pages 47,49: normalized tangent and full-lattice questions.")
src("02","9","2–14 (mapped unit); 11–14 selectively read",["cOda","cInertia","cSmallPrimes"],"Inertia definition scans 11–12 and finite-torsion test 13–14. The mod-p Dieudonné discussion in the mapped unit is not the reduced-base full-faithfulness question at cote 129 scan 114.")
src("02","93","37–54 (mapped unit); 37–38 selectively read",["cLau","cLauDivided"],"BT crystalline programme and F,V functor supply orientation; published statements carry their own exact locators.")
src("02","100","2–3 selectively read; remaining cote mapped for Book III",["cInertia","cSmallPrimes"],"Good-reduction cross-reference only; the tentative edited statement on scan 3 is not promoted to a theorem here.")
src("02","129","77–115 (mapped lecture unit); 93–94 and 114 selectively read",["cLau","cLauDivided"],"Classical background and conventions; the exact full-faithfulness and co-Lie anchors have separate rows.")
src("02","129","114, item II",["cReduced"],"Exact full-faithfulness question addressed by the reduced counterexample; tentative question, not a purported proved theorem.")
src("02","43","171–202 (mapped unit); 171–174, 176, 185–190 and 202 selectively read",["cMilneGroups"],"Affine/formal Cartier duality; the finite Hopf and continuous-linear dual constructions supply explicit maps, without asserting a general equivalence for every proposed category on these leaves.")
src("02","161-5","4–7 selectively read (printed Serre pp. 118–121)",["cSerre"],"Reused printed Serre article, separately fetched and read in the original proceedings. Credited to Serre, not presented as an unpublished Grothendieck result.")
src("03","8","formal-group context; 48, 50 for the lattice connection",["cDerivatives","cPoincare","cZink","cKatzDerivatives"],"The derivative/Poincaré papers develop the surrounding formal-group line; their theorems are not attributed to an archive leaf.")
src("04","4","3–5",["cWeakLefschetz","cLefschetzVolume"],"Integral weak Lefschetz assertions: deleted sufficiently-large-degree qualification scan 3; torsion scan 4; injectivity scan 5.")
src("04","4","7–9",["cStable","cTheta","cRanks","cNonordinary"],"Stable sequence and relative-system/generic-rank questions.")
src("04","4","12",["cHypersurfaces"],"Point-count residue question, manuscript section 8.6.")
src("04","8","78 selectively read",["cLefschetzVolume"],"Multiplicative-type co-Lie construction; exact finite-monodromy splitting theorem comes from the later supplied volume.")
src("04","129","93–94 selectively read",["cLefschetzVolume"],"Co-Lie complexes and their Dieudonné connection; uncertain indices and proposed general-base extensions are not promoted to proved assertions.")
src("05","133","6–9 and 18–29 (mapped units); 3–6, 20–21 and 23 selectively read",["cZibrowius"],"GW/W operations and finite-set/symmetric-group operations; reprinted Laborde pages are not attributed as Grothendieck manuscript results.")
src("05","136","2–5",["cCartan","cNumerical"],"Divided-power integral de Rham direction, freshly expressed mathematics.")
src("05","137","2–5 (mapped cochain unit); 2 selectively read and 3 inspected as reused print",["cLifting","cNumerical"],"Simplicial integral multiplicative-cochain direction; no statement is attributed to the reused printed page.")
src("05","153","2–4, 6, 8, 10",["cNumerical"],"Integer-valued operations and composition; no unrestricted tensor-separation theorem attributed to the manuscript.")
(HERE / "sources.json").write_text(json.dumps(source_rows, indent=2, ensure_ascii=False) + "\n")
to_post = []
for key in sorted(used_keys):
    p = papers[key]
    if p["kind"] == "supplied" and p["identifier"].startswith("in preparation"):
        to_post.append(dict(title=p["title"], identifier=p["identifier"],
                            citation_key=key, source=p["file"],
                            action="Post/version the exact cited manuscript or remove the citation before permanent publication.",
                            reason="The current cited statement is in an unposted manuscript or an expanded later version."))
(HERE / "to_post.json").write_text(json.dumps(to_post, indent=2, ensure_ascii=False) + "\n")
print(f"{len(rows)} results, {len(checks)} checks, {len(used_keys)} bibliography entries, {len(source_rows)} source rows")
