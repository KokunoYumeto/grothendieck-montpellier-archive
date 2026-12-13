"""Freeze root's current exposed readings without rewriting first attempts."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

root = Path(__file__).resolve().parents[1]
base = root.parent
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

files = [
    "chapters/03_diagonal_graphs.tex",
    "chapters/03_chow_finite_criteria.tex",
    "chapters/03_parity_mixed_tensors.tex",
    "chapters/03_even_and_finite_field.tex",
    "chapters/03_abelian_markings.tex",
    "chapters/03_abelian_quotients.tex",
    "chapters/03_geometric_criteria.tex",
    "chapters/03_k3.tex",
    "chapters/03_products_parity.tex",
    "chapters/03_spink_fermat.tex",
]
record = {
    "saved_utc": datetime.now(timezone.utc).isoformat(),
    "actor": "TOME_II_B/root, GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
    "review_kind": "Exposed prose review and post-freeze comparison, not another blind reproof",
    "chapter_hashes": {p: sha(root / p) for p in files},
    "earlier_independent_boundary": {
        "geometric": "records/research/CH03_GEOMETRIC_ROOT_FIRST_SAVE.json",
        "graph": "records/research/CH03_GRAPH_ROOT_FIRST_SAVE.json",
        "explicit_matrices": "records/research/CH03_EXPLICIT_MATRICES_FIRST_SAVE.json",
        "known_exposure_exception": "General contraction-matrix proof and fragments of Fermat proof were exposed before the explicit-matrix freeze. A separate worker froze their derivation before reading those proofs. No root blind check is claimed for those two scopes.",
    },
    "canonical_post_freeze_ranges": [
        "graph multiplication and full contraction matrix, 200--234 and717--763",
        "projective and abelian coefficient matrices, 764--799",
        "abelian, curve and surface criteria, 811--918",
        "product/parity, 919--979",
        "Fermat example, 980--1027 (exposed status retained)",
        "quotient Albanese, 1048--1110",
        "K3 determinants and unresolved premises, 1111--1230",
    ],
    "method_comparison": [
        "Curves retain both source Jacobian polarization and independently derived Kimura/partial-trace matching argument.",
        "Abelian markings retain primitive Fourier weight and finite Pic0 exponential/logarithm arguments.",
        "Quotient Albanese retains invariant affine-sum descent and Picard norm methods; no extra isogeny scalar M is introduced into S=vq.",
        "K3 sufficiency retains direct narrow pairing theorem and restriction of Yin's larger-ring theorem.",
        "Product parity retains the inherited three-dimensional correspondence span and the root's independent odd Frobenius derivation.",
        "Pure-even full-motive and parity-assisted mixed-tensor constructions are distinct retained routes, reviewed after their authors' frozen attempts.",
    ],
    "mixed_and_even_review": [
        "Ordinary complete reducibility is used only for the ordinary reductive group; stabilizer reductivity is unnecessary.",
        "Inverse pairing and Tate-line weights are included in the affine tensor tuple.",
        "Induction/coinduction twists cancel for gl(a|b); the odd dimension2ab is even and its determinant character is trivial.",
        "Parity-compatible category is specified; the involution intrinsic-parity times epsilon removes shifted generators.",
        "Finite projectivity extends to locally finite targets by selecting a finite stable preimage.",
        "External parity cancellation takes trace of e*u_T*e; it does not assume that u is Chow-idempotent or commutes with e in Chow.",
        "Projective lift gives F tensor identity_P0; ordinary dimension2^(2ab) appears only after inserting parity.",
        "The scalar loop a-b and line loop1 are explicit, alongside the full-motive rectangle.",
        "The rational contracted orbit ideal remains distinct from extension-field linear relations; finite existence is separate from effective discovery of coefficient equations.",
        "Finite-field CRT uses characteristic polynomials, not just distinct eigenvalues, so nonsemisimple Frobenius is covered.",
        "The minimal-rectangle equivalence uses C_H^+ and the precise rectangle of Del Padrone--Mazza, not arbitrary Schur-finiteness.",
    ],
    "specific_revisions": [
        "Regular-surface theorem now explicitly says smooth projective connected surface.",
        "Mixed criterion sign hypothesis normalized to C_H^+.",
        "Graph coefficient displays use aligned rather than split for multiple alignment columns.",
        "No mathematical gap found in these exposed reviews at the stated scopes; complete Chapter3 admission remains pending.",
    ],
    "human_review": False,
}
(root / "records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json").write_text(
    json.dumps(record, indent=2) + "\n"
)

primary = {
    "saved_utc": record["saved_utc"],
    "read_by": record["actor"],
    "sources": [
        {
            "citation": "Spink(2018), Modified diagonals and linear relations between small diagonals, arXiv1810.00951v1,1October2018",
            "url": "https://arxiv.org/pdf/1810.00951v1",
            "path_outside_deliverable": "tmp_sources/spink1810.00951v1.pdf",
            "sha256": sha(base / "tmp_sources/spink1810.00951v1.pdf"),
            "opened": "PDF pp1,4,5,7,8; supplied primary TeX201--245 and297--349",
            "scope": "Theorem2.5/Corollary2.6 statements and complete geometric proof; combinatorial theorem is known input, not a fresh audit of its complete proof",
            "correction": "Corollary2.6 p5 final ell=0 no-relations boundary conflicts with G0=whole lattice on p4. Theorem2.5 with k=m gives G_(m+1)=0.",
        },
        {
            "citation": "Beauville(1986), Sur l'anneau de Chow d'une variété abélienne, Math.Ann.273,647--651",
            "url": "https://math.univ-cotedazur.fr/u/beauvill/pubs/Chow.pdf",
            "path_outside_deliverable": "tmp_sources/beauville1986_chow_primary.pdf",
            "sha256": sha(base / "tmp_sources/beauville1986_chow_primary.pdf"),
            "opened": "Actual scan images of printed647--649, including decomposition theorem, F1--F3, Proposition1/full local proof, Proposition2, Proposition3(a), and adjacent Proposition4",
            "limits": "Base C; no conjectural general negative-grade vanishing imported. No fresh opening of the earlier Fourier proof cited by Beauville.",
        },
        {
            "citation": "Gross--Schoen(1995), Proposition5.3",
            "url": "https://www.numdam.org/article/AIF_1995__45_3_649_0.pdf",
            "path_outside_deliverable": "tmp_sources/gross_schoen1995_primary_bivariant.pdf",
            "sha256": sha(base / "tmp_sources/gross_schoen1995_primary_bivariant.pdf"),
            "opened": "Physical12, printed659: all page text, Proposition5.3 and setup5.1--5.2",
            "scope": "Pushforward of the modified diagonal under addition; not an independent arithmetic non-torsion proof.",
        },
        {
            "citation": "Hua(2026), section11, pinned15November2026",
            "url": "https://raw.githubusercontent.com/Commutator-IO/grothendieck-project/b59e1c7dd680e01764435b4a917c73f4bb98e3d1/docs/lean/sections/11.tex",
            "path_outside_deliverable": "tmp_sources/hua11_b59e1c7.tex",
            "sha256": sha(base / "tmp_sources/hua11_b59e1c7.tex"),
            "opened": "Lines1--80, six formal graph/model/join/projection statements and local proofs plus adjacent bivariant setup",
            "limits": "The first six results are ungraded commutative. Root did not compile or audit the Lean program. Historical queried chi is an editorial restoration, not an unequivocal archival reading.",
        },
    ],
}
(root / "records/CH03_ROOT_EXTRA_PRIMARY_RECEIPTS.json").write_text(
    json.dumps(primary, indent=2) + "\n"
)
print(record["saved_utc"], len(files), "chapter hashes;", len(primary["sources"]), "primary receipts")
