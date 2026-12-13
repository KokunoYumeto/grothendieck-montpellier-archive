"""Statements and definitions only: this artifact contains no proof bodies."""
from pathlib import Path
import csv
import hashlib
import json

OUT = Path(__file__).resolve().parents[1]
packet = json.loads((OUT / "records/CH01_PREPARATORY_INPUTS.json").read_text())
assert packet["schema"] == "ch01-preparatory-inputs-v1"
index = {int(n): row for n, row in packet["index_entries"].items()}
locs = packet["locators"]

data = [
    {
        "topic": "Tensor product as a product, including degenerate source cones",
        "definitions": r"""Let R be a commutative ring. A commutative gauged R-algebra is a commutative unital R-algebra E with an R-linear functional κ_E:E→R; its trace pairing need not be nondegenerate. In the paired bivariant category, an arrow f:E→A consists of a unital R-algebra map f*:A→E and an R-linear map f!:E→A satisfying κ_A(a f!e)=κ_E(f*a·e), together with f!(f*a·e)=a f!e. Composition reverses the order of the pullbacks and composes pushforwards covariantly. A Poincaré object A is finite projective over R and a↦(x↦κ_A(xa)) is an isomorphism A→Hom_R(A,R). This is an ungraded commutative formulation; the graded version must retain Koszul multiplication and explicitly chosen trace conventions.""",
        "precise_statement": r"""If A and B are Poincaré objects, P=A⊗_R B with κ_P(a⊗b)=κ_A(a)κ_B(b) is again Poincaré and is the categorical product of A and B in the larger paired category of commutative gauged R-algebras. Its projection to A has pullback a↦a⊗1 and pushforward a⊗b↦aκ_B(b); its projection to B has pullback b↦1⊗b and pushforward a⊗b↦κ_A(a)b. For every possibly non-finite-projective, possibly degenerate gauged E and every pair of arrows E→A, E→B, there is exactly one arrow E→P whose compositions with these projections are the given arrows. Its pullback is the multiplicative map a⊗b↦f*a·g*b and its pushforward is its trace adjoint. No perfectness of E is assumed.""",
        "scope_notes": "This retains the stronger degenerate-cone quantifier in SA05-1024/C1030. If noncommutative E is admitted, the two factor images must commute; that is an additional condition, not an unrestricted noncommutative product theorem. A theorem restricted to Poincaré source cones is weaker.",
        "nums": [2660, 2930, 2192],
    },
    {
        "topic": "Gauge-isomorphism criterion and the meaning of good",
        "definitions": r"""Use the ungraded paired category just defined. Let f:A→B be a bivariant morphism whose pullback f*:B→A is an algebra isomorphism, and put c=f!(1_A)∈B. A unit-preserving pushforward means f!(1_A)=1_B. Trace-preserving pullback means κ_A∘f*=κ_B. These are distinct notions for a degenerate trace pairing. A Poincaré specialization imposes finite projectivity and perfect trace pairings.""",
        "precise_statement": r"""For every a∈A, f!a=c·(f*)^{-1}(a). The arrow f is invertible in the paired category if and only if c is a unit of B. Its inverse then has pullback (f*)^{-1}:A→B and pushforward b↦f*(c^{-1}b). The pushforward is unital if and only if c=1. The pullback preserves trace if and only if κ_B(b(c−1))=0 for every b∈B; if the trace pairing on B is injective, this is equivalent to c=1. Thus on Poincaré objects the source's good/gauge-preserving isomorphisms are exactly those with f!1=1. For a fixed commutative Poincaré A and a unit σ∈A, the gauge κ_B(y)=κ_A(yσ^{-1}) on the same underlying algebra makes identity pullback have pushforward a↦σa. In a graded version of this example, σ is central, invertible and of degree zero.""",
        "scope_notes": "The general paired-isomorphism criterion uses the projection formula. Equivalence of trace-preserving pullback with c=1 additionally uses an injective target trace pairing. The stronger Poincaré hypothesis is explicit in SA05-1021 but abbreviated in C1027; a final printed theorem must not drop it when defining good by trace preservation. If good is instead defined operationally by f!1=1, say so.",
        "nums": [2657, 2926],
    },
    {
        "topic": "Nonadditivity of complete graph classes and additivity on H1",
        "definitions": r"""Let k be separably closed, let ℓ≠char(k), and let A,B be abelian varieties of dimensions g,h. For a homomorphism u:A→B, let Γ_u⊂A×B be its graph and [Γ_u]∈CH^h(A×B) its full graph cycle, with any of the integral or rational coefficients under discussion. The transposed graph acts on H^1_et(B,Z_ℓ) by u*. The H1 correspondence component means the Künneth/Poincaré-duality component of the graph class that induces this map; for h>0 it has bidegree (1,2h−1) in H^{2h}(A×B,Z_ℓ(h)), not necessarily bidegree (1,1).""",
        "precise_statement": r"""The maps u↦T_ℓu and u↦u*|H^1 are additive, with the latter contravariant: (u+v)*|H^1=u*|H^1+v*|H^1. Equivalently, the graph's H1 correspondence component is additive. In contrast, u↦[Γ_u] is not additive as a map from the abelian group Hom(A,B) to the full Chow group CH^h(A×B), and its full cohomology class is not additive either. The full graph class nevertheless determines u: its realization determines the graph of T_ℓu, and Tate realization is faithful.""",
        "scope_notes": "Do not identify a general graph's H1 component with a mixed divisor class on A×B: the graph has codimension h, and the H1-action Künneth component uses complementary degree on B. The mixed-divisor/Hom(A,B∨) theorem is a different statement. When h=0, H1(B)=0 and the additive H1 assertion is vacuous.",
        "nums": [462, 3308, 2285],
    },
    {
        "topic": "Weil-pairing Tate twist +1 and induced H1 pairing twist -1",
        "definitions": r"""Let A/k be an abelian variety over a separably closed field and let ℓ≠char(k). Write A∨ for its dual, T_ℓA=lim←A[ℓ^n](k), and Z_ℓ(1)=lim←μ_{ℓ^n}. Use the standard canonical identification H^1_et(A,Z_ℓ)=Hom_Zℓ(T_ℓA,Z_ℓ). For a line bundle L, put φ_L(a)=t_a^*L⊗L^{-1} and define e_ℓ^{φ_L}(a,b)=e_ℓ(a,T_ℓ(φ_L)b), fixing this order of the Tate pairing.""",
        "precise_statement": r"""The Weil pairing is a perfect Z_ℓ-bilinear pairing e_ℓ:T_ℓA×T_ℓA∨→Z_ℓ(1). The corresponding pairing on the dual first-cohomology lattices is perfect and has type H^1_et(A,Z_ℓ)×H^1_et(A∨,Z_ℓ)→Z_ℓ(-1). Tensoring with Q_ℓ gives the same respective twists +1 and -1. Under biduality φ_L∨=φ_L, while e_ℓ^{φ_L} is alternating; under the chosen exterior-algebra convention c1(L)=-e_ℓ^{φ_L}. Self-duality of φ_L and alternation of its Tate form concern different identifications and are not conflicting symmetry assertions.""",
        "scope_notes": "The target Tate twists are part of the mathematical types, not choices of a manuscript glyph. The c1=-e sign is relative to the explicitly stated order e(a,Tφ b); changing that convention changes the displayed sign. No statement about Hodge standard positivity is included.",
        "nums": [464, 3310, 2342],
    },
    {
        "topic": "Additive category of abelian varieties and the two realizations",
        "definitions": r"""Fix a separably closed field k and a prime ℓ≠char(k). Let AV_k be the category of abelian varieties and group-homomorphism morphisms, with Hom(A,B) added pointwise using the group law on B. Its zero object is the zero-dimensional trivial abelian variety. For A,B the standard inclusions and projections of A×B are those sending/forgetting the other zero coordinate.""",
        "precise_statement": r"""AV_k is an additive category: each Hom(A,B) is an abelian group, composition is bilinear, and A×B with the standard inclusions and projections is simultaneously product and coproduct, hence a biproduct. The Tate realization T_ℓ:AV_k→(finite free Z_ℓ-modules) is covariant, additive and faithful, and takes A×B to T_ℓA⊕T_ℓB. The realization H^1_et(-,Z_ℓ) is contravariant, additive and faithful, with H^1(A×B)=H^1(A)⊕H^1(B); it is canonically the Z_ℓ-linear dual of T_ℓ. In particular Hom(A,B)⊗Z_ℓ→Hom_Zℓ(T_ℓA,T_ℓB) is injective in the stated setting.""",
        "scope_notes": "Additive does not mean abelian: this statement does not assert that every categorical kernel or cokernel is represented by an abelian variety with the exactness properties of an abelian category. Faithfulness/injectivity is not fullness or algebraicity of all Tate-module maps.",
        "nums": [542, 543, 462],
    },
]

path = OUT / "records/CH01_REMAINING_STATEMENTS_ONLY.tsv"
with path.open("w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["topic", "definitions", "precise_statement", "scope_notes", "row_ids", "eids", "source_locators"])
    for row in data:
        ids = [f"IDX-{n:05d}" for n in row["nums"]]
        eids = [index[n]["eid"] for n in row["nums"]]
        loc = []
        for n, key in zip(row["nums"], ids):
            item = locs[key]
            loc.append(f"source/index/ENTRIES_TOME.tsv:{n+1} ({key}; full statement read); inherited={item['statement_locator']} [{item['statement_resolution']}]")
        vals = [row["topic"], row["definitions"], row["precise_statement"], row["scope_notes"],
                "; ".join(ids), "; ".join(eids), " | ".join(loc)]
        w.writerow([str(v).replace("\t", " ").replace("\r", " ").replace("\n", " ") for v in vals])
print("wrote", path)
print("rows", len(data))
print("sha256", hashlib.sha256(path.read_bytes()).hexdigest())
