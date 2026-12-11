# Targeted nonwriter check of Quinn 3.3's corrected relative diagonal

Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode; Book V; archive_inventory. Status: completed post-exposure review of the defined parameter correction. This is not a new independent derivation or a certification of the entire finite induction.

## Material read

The complete `QUINN_3_3_LITERAL_CORRECTION.tex` authored by resolved_link_review and Part VII of the 1552-line whole-stratum publication were read. The publication SHA-256 is `3357a756654620f859a9ddd6f5f28b9388142e3fc4f2183d456cafc645363987`.

Primary source: Frank Quinn, *Homotopically stratified sets*, JAMS 1 (1988), 441–499, Definition 3.1 and Lemma 3.3, printed pp.469–471. These pages were read as text; p.470 was inspected as a page image. URL: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/quinn5.pdf . The read PDF SHA-256 is `abcd210d31d006a5f6da1d46f3ae10c760f0047259739e5356092043176e211e`.

## Domains and continuity

Set `D=(A×{0}) ∪ ({j<1}×I)` with its subspace topology, and let `λ:D→E` satisfy `pλ(a,u)=f(a,u)`. The corrected map is `g((a,u),v)=f(a,min(u+v,1))`. Its scalar argument belongs to I, its initial value is exactly `f(a,u)`, and its continuity follows from the minimum map and continuity of f.

For `s(a)=1−min(j(a),1)`, both coordinates `s(a)t` and `(1−s(a))t` belong to I. At `j<1` the first pair is in `{j<1}×I`; at `j≥1`, it is `(a,0)`. Thus `Δ(a,t)=((a,s(a)t),(1−s(a))t)` maps into D×I everywhere. Its ambient coordinate map is continuous, and factoring that map through the subspace D×I proves continuity, including at j=1. The proof does not require extending λ to the missing positive-time points with j=1.

## Six checked identities

The supplied nonrelative homotopy and final lift satisfy `g_0=g`, `g_ρ((a,u),0)=f(a,u)`, `pG=g_1`, and `G((a,u),0)=λ(a,u)`. Therefore:

1. `F_0(a,t)=g(Δ(a,t))=f(a,min(s(a)t+(1−s(a))t,1))=f(a,t)`.
2. `p F~(a,t)=pG(Δ(a,t))=g_1(Δ(a,t))=F_1(a,t)`.
3. `F_ρ(a,0)=g_ρ((a,0),0)=f(a,0)`.
4. `F~(a,0)=G((a,0),0)=λ(a,0)`.
5. At `j(a)=0`, `s(a)=1`, so `F_ρ(a,t)=g_ρ((a,t),0)=f(a,t)`.
6. At `j(a)=0`, `F~(a,t)=G((a,t),0)=λ(a,t)`.

These are exact equalities at the displayed maps. Joint continuity in the homotopy parameter follows by composing the joint homotopy `(d,v,ρ)↦g_ρ(d,v)` with `Δ×id`.

## Control and scope

For fixed `(a,u)`, the arc of g is the terminal subarc of the original arc of f, with its endpoint repeated. Whenever the new arc meets a skeleton, the original arc meets that skeleton; the source's whole-arc δ-neighborhood condition therefore restricts to the new arc. The subsequent displacement estimates restrict along Δ with the *same* original comparison value, because `gΔ=f`. No additional displacement or residual time change occurs.

The original maximum can leave I when u+v>1 and also fails the required initial value when u<1. The original choice `s=min(j,1)` places `(a,st)` outside D at j≥1 and t>0, and at j=0 does not supply equality with λ(a,t). The corrected formulas repair those precise defects.

Disposition: PASS for this defined correction. No mathematical change requested. The nonrelative controlled lifting construction remains the input supplied at this stage of Quinn's induction; this review does not certify the other induction steps by implication.
