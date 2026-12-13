#!/usr/bin/env python3
"""Rebuild the post-statement Chapter 2 primary-reading receipt.

Original PDFs are deliberately outside the deliverable. This script validates
them if present; --fetch downloads only into the explicit external directory.
It records reading attestations, not machine proofs of the cited theorems.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_EXTERNAL = ROOT.parent / "tmp_sources"

SOURCES = [
    dict(id="CH02-PRIMARY-SGA2", author="Grothendieck, A.", title="Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA2)", version="arXiv:math/0511279v1; supplied SGA2_EN LaTeX", url="https://arxiv.org/pdf/math/0511279v1", filename="sga2_math0511279v1.pdf", sha256="41ad02c57321a8d2200ff32a929bc93adbc3de0d59dcd5a284d28d859fb87a90", locators="Exposé XII, Corollaries 3.5 and 3.6; original pp.152–154; recomposed pp.120–121", read_scope="Statements and adjacent proofs on the relevant recomposed pages; supplied LaTeX lines7813–7885, including exact integral hypotheses.", supplied_path="source/latex_sources/SGA2_EN/02_SGA2_EN_COMPLETE_READER.tex", supplied_sha256="dd4c7483c1ed9cfbde1a614452cbbf6473fc09e9b530b22eaad1d1a01fb0a774", application="Integral high-degree Picard/Albanese section proof, with separate Serre/tangent arguments.", chronology="Official PDF opened first; supplied primary LaTeX was then located and read. That order is retained honestly."),
    dict(id="CH02-PRIMARY-ACMV-WALKER", author="Achter, J. D.; Casalaina-Martin, S.; Vial, C.", title="The Walker Abel–Jacobi map descends", version="arXiv:2101.07506v2", url="https://arxiv.org/pdf/2101.07506v2", filename="acmv_walker_descends_2101.07506v2.pdf", sha256="9a98f1111ccf741e7e3783438a9ea9e91333f2e5d64ce69e7d535560fc96fa55", locators="Theorem2.3, preprint p.12; introduction pp.1–2", read_scope="Full statement and proof of Theorem2.3; introductory finite-isogeny and endpoint scope; incidental section1/3 search snippets.", application="Divisibility of the Walker kernel, hence the maximal-divisible defect and Saito product conclusions."),
    dict(id="CH02-PRIMARY-SPIESS-SZAMUELY", author="Spieß, M.; Szamuely, T.", title="On the Albanese map for smooth quasi-projective varieties", version="arXiv:math/0009017v1", url="https://arxiv.org/pdf/math/0009017v1", filename="spiess_szamuely_math0009017v1.pdf", sha256="41844e2c52b48d8b0c90a113bfec455aa29966969cfd4fa48b8672d95a62144b", locators="Section3 pp.4–5; Section4 pp.7–9, Proposition4.1 and Corollary4.2; Remark5.3 pp.13–14", read_scope="Norm/symmetric-product construction, boundary-torus character lattice and cited statements/proofs; introduction and bibliography. Remark5.3 only supplies the stated prime-to-p argument.", application="Norm compatibility and semiabelian boundary torus; not used as an all-p torsion-surjectivity theorem."),
    dict(id="CH02-PRIMARY-SAITO1992", author="Saito, H.", title="Generalization of Abel's theorem and some finiteness property of zero-cycles on surfaces", version="Compositio Mathematica84(1992),289–332", url="https://www.numdam.org/article/CM_1992__84_3_289_0.pdf", filename="saito1992_abel_surfaces.pdf", sha256="e800d08b401168d958bc44185193d75c803d1820dc3b137ea073e6be9616615e", locators="Section1.1 and1.6–1.11, pp.296–298; Theorem6.2, Lemma6.2.1 and proof, Corollary6.3, Remark6.4, pp.321–325", read_scope="Full relevant definitions, theorem/lemma and proof passages; p.326 opening of Lemma7.1.1 also exposed. No full section3 countability audit.", application="Distinguishes unprimed Gr1=A/(A∩H²) from primed quotient A/(A*H); finite kerAJ/(A*H), and top-degree Albanese relation."),
    dict(id="CH02-PRIMARY-ABV", author="Ayoub, J.; Barbieri-Viale, L.", title="1-motivic sheaves and the Albanese functor", version="arXiv:math/0607738v2", url="https://arxiv.org/pdf/math/0607738v2", filename="ayoub_barbieri_viale_math0607738v2.pdf", sha256="35ef1fb6aa9d028e8f049326b23fb2dda8e0678367b59ce80edcf1c52c280d9d", locators="Corollary1.1.3 p.7; Corollary1.1.24 p.12; Corollary1.2.5 p.14; Section1.3.1–1.3.5 pp.16–18; Proposition1.3.8 p.19; Proposition1.3.11 and Lemma1.3.12 pp.24–25; Theorem3.1.4 p.49", read_scope="Full relevant coefficient, Albanese-unit, exactness, colimit and reflection statements/proofs. Theorem3.1.4 and proof additionally read after canonical comparison.", application="Large one-motivic reflector and component quotient after inverting exponential characteristic; no finite representability claim."),
    dict(id="CH02-PRIMARY-OTTEM-SUZUKI", author="Ottem, J. C.; Suzuki, F.", title="A pencil of Enriques surfaces with non-algebraic integral Hodge classes", version="arXiv:1906.08994v2; Math.Ann.377(2020),183–197", url="https://arxiv.org/pdf/1906.08994v2", filename="ottem_suzuki_1906.08994v2.pdf", sha256="f321f68fa4f928f25d67e749086ee39044c23cf5fdeb2bd21bbe9808c7cde7ca", locators="Lemmas2.3–2.7 pp.4–6; Theorem3.1 proof pp.6–8; Corollary4.2 p.10", read_scope="Statements and complete relevant proof passages for general model, CH0, topology, rational special model, parity and topological witness. Adjacent remarks and application were also exposed.", application="Primary rational W0 and generic-family geometric inputs. The 72-coefficient specialization bridge and exact order-two lattice calculation were checked separately after source exposure."),
    dict(id="CH02-PRIMARY-SUZUKI2020", author="Suzuki, F.", title="A remark on a 3-fold constructed by Colliot-Thélène and Voisin", version="arXiv:1805.01067v3; Math.Res.Lett.27(2020),301–317", url="https://arxiv.org/pdf/1805.01067v3", filename="suzuki_remark_1805.01067v3.pdf", sha256="c7040867f78bcd30fd753b23cd5ab71818d0e7e95ee2b0f8b18b820236eb50ba", locators="Theorem1.1 p.2 and proof p.5; Proposition3.1 and proof pp.5–6; Lemma4.1 pp.6–7", read_scope="Relevant theorem/proposition statements and proof passages, plus finite-kernel stable-invariance proof.", application="Walker isomorphism on torsion for p∈{3,dimY−1} with CH0 supported in dimension≤3; nonprimitive-lattice product mechanism. This is the torsion theorem, distinct from Suzuki2021."),
    dict(id="CH02-PRIMARY-SUZUKI2021", author="Suzuki, F.", title="Factorization of the Abel–Jacobi maps", version="Épijournal de Géométrie Algébrique5(2021),Article20, published PDF", url="https://epiga.episciences.org/8881/pdf", filename="suzuki_factorization_epiga_2021.pdf", sha256="e6f28b7b36b50341683db2c816bb839a70947e46ae4ccea91e757ef02bcceb1e", locators="Theorem1.1 pp.2–3; Lemma2.4 p.7; Corollaries2.5–2.6 pp.7–8; Remark2.7 p.8", read_scope="The stated finite-isogeny factorization and relevant correspondence/surjectivity/regularity proof passages; not a reproof of the whole construction.", application="Functorial regular surjective Walker map; the published theorem cites Walker Corollary5.9. No torsion support bound is attributed to this paper."),
    dict(id="CH02-PRIMARY-SCHOEN2000", author="Schoen, C.", title="On certain exterior product maps of Chow groups", version="Mathematical Research Letters7(2000),177–194", url="https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2000/0007/0002/MRL-2000-0007-0002-a004.pdf", filename="schoen_exterior_products_2000.pdf", sha256="bb6aba1d21fd89d901a4e1ed93d6fc56702ae82d85d4489a9fc8fad60791fc07", locators="Theorem0.2 p.177; Proposition2.1 p.181", read_scope="Exact primary theorem statement and context; selected surrounding snippets exposed. Entire theorem proof not independently audited.", application="Injectivity of exterior product with elliptic torsion when j is transcendental over the algebraically closed definition field."),
    dict(id="CH02-PRIMARY-SV1996", author="Suslin, A.; Voevodsky, V.", title="Singular homology of abstract algebraic varieties", version="Invent.Math.123(1996),61–94", url="https://www.math.ias.edu/vladimir/sites/math.ias.edu.vladimir/files/singular_homology_published.pdf", filename=None, sha256=None, locators="Section3 Theorem3.1 and proof pp.65–66; relative Picard definitions and Lemmas2.3,2.5 p.64", read_scope="Opened via web retrieval; direct local download returned403, so no local hash is claimed.", application="Integral Suslin homology/generalized Jacobian of a smooth affine curve with reduced boundary, all characteristics."),
    dict(id="CH02-PRIMARY-DEJONG1996", author="de Jong, A. J.", title="Smoothness, semi-stability and alterations", version="Publ.Math.IHES83(1996),51–93", url="https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf", filename=None, sha256=None, locators="Theorem4.1 and Remark4.2, printed p.66", read_scope="Primary statement and adjacent remark opened through web retrieval; no local PDF hash or full proof audit claimed.", application="Projective regular alteration, generically étale over a perfect field; smoothness over the algebraically closed base."),
    dict(id="CH02-PRIMARY-STACKS-BERTINI", author="The Stacks Project Authors", title="Bertini theorems and geometric irreducibility", version="Opened2026-12-05", url="https://stacks.math.columbia.edu/tag/0G4F", filename=None, sha256=None, locators="Tags0G4F (Lemma37.32.3),0FD6 (Lemma33.47.3),0FD4/0FD5 (Section33.47, Lemma33.47.1)", read_scope="Full relevant statements and proofs opened on the primary project site.", application="One finite étale pullback preserved by an affine curve, and high-degree smooth sections through finite support."),
    dict(id="CH02-PRIMARY-STACKS-PROJBUNDLE", author="The Stacks Project Authors", title="Projective space bundle formula", version="Opened2026-12-05", url="https://stacks.math.columbia.edu/tag/02TX", filename=None, sha256=None, locators="Tag02TX, Lemma42.36.2", read_scope="Full statement and proof opened on the primary project site.", application="Integral Chow projective-bundle decomposition used before descending the correspondence maps to P."),
]

SOURCES.extend([
    dict(id="CH02-PRIMARY-MILNE-WEIL", author="Milne, J. S.", title="Abelian Varieties", version="In Arithmetic Geometry (1986), pp.103–150", url="https://jmilne.org/math/articles/1986b.pdf", filename="milne_abelian_varieties_1986.pdf", sha256="86259344a576e4ef75a9d81e9bf43143f872a72b14cf8fcc2703f3aea6349136", locators="Theorem3.1 p.106, proof pp.106–107", read_scope="The exact statement and complete proof were visually opened on the author-hosted published scan, after the earlier textless PDF open.", application="Weil extension of a rational map from a nonsingular variety to an abelian variety; ordinary Albanese invariance under dense open restriction."),
    dict(id="CH02-PRIMARY-MILNE-QUOTIENT", author="Milne, J. S.", title="Algebraic Groups: The theory of group schemes of finite type over a field", version="Author manuscript v2.00,20December2015", url="https://www.jmilne.org/math/CourseNotes/iAG200.pdf", filename="milne_algebraic_groups_iAG200.pdf", sha256="385dd0d5a65db056b5b1e5b15ec799245991b934ed308035dbe95375de8a0069", locators="Theorem7.35 and proof pp.123–124; Proposition7.38 p.124; Theorem7.24 pp.116–118 and Proposition7.26 p.118; Proposition5.8 p.82; Proposition5.51 p.94", read_scope="Exact quoted theorem version and relevant proof passages opened; finite locally free quotient, group structure and connected-etale discussion read. Current2022book opened only to distinguish numbering.", application="fppf quotient A/A[n]^0, finite locally free torsor, quotient group scheme, and connected-etale kernel; numbering belongs to2015manuscript, not2017or2022book.")
])
SOURCES.append(dict(id="CH02-PRIMARY-STACKS-DESCENT", author="The Stacks Project Authors", title="Fpqc coverings are universal effective epimorphisms", version="Opened2026-12-05", url="https://stacks.math.columbia.edu/tag/023Q", filename=None, sha256=None, locators="Tag023Q,Lemma35.13.7", read_scope="Full statement and both displayed proofs opened on the primary project site.", application="Descent of the map from a connected finite étale pullback quotient to the original parameter."))
for _source in SOURCES:
    if _source["id"]=="CH02-PRIMARY-DEJONG1996":
        _source.update(filename="dejong_alterations_1996.pdf",sha256="9e4e7dab2525e9a0fb0820752434c5a168914873b6118f5a967fcccae257ffb7")
        _source["read_scope"]="Theorem4.1 and Remark4.2 printedp.66 opened through primary web retrieval; original PDF subsequently downloaded and hashed. Full proof not independently audited."

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--external", type=Path, default=DEFAULT_EXTERNAL)
    parser.add_argument("--fetch", action="store_true", help="Download originals only into --external, which must be outside deliverable")
    args = parser.parse_args()
    external = args.external.resolve()
    if external == ROOT or ROOT in external.parents:
        raise SystemExit("Original primary files must remain outside the deliverable")
    rows=[]
    for source in SOURCES:
        row=dict(source)
        filename=source.get("filename")
        if filename:
            path=external/filename
            if args.fetch and not path.exists():
                external.mkdir(parents=True,exist_ok=True)
                request=urllib.request.Request(source["url"],headers={"User-Agent":"Mozilla/5.0"})
                path.write_bytes(urllib.request.urlopen(request,timeout=60).read())
            row["original_external_path"]=str(path)
            row["local_available_at_rebuild"]=path.exists()
            if path.exists():
                actual=hashlib.sha256(path.read_bytes()).hexdigest()
                if actual!=source["sha256"]:
                    raise SystemExit(f"Primary hash mismatch: {path}")
        rows.append(row)
    out={"date":"2026-12-05", "worker":"/root/proof_structure", "reading_character":"Post-statement primary verification; exposures are described per source", "original_files_included":False, "sources":rows}
    target=ROOT/"records/CH02_NEW_PRIMARY_RECEIPTS.json"
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(f"Wrote {len(rows)} receipts: {target}")

if __name__=="__main__":
    main()
