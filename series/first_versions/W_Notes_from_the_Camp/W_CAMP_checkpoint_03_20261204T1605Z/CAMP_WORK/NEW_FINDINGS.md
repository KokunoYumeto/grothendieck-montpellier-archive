# Findings reserved for separate research

This file records arguments noticed during the commissioned exposition. They are not new claims made by the monograph. Priority and independent-check status are stated separately from validity. The archival corrections already present in prior research notes will be listed as such rather than counted as discoveries of this run.

## NF-FF-1 — Existence of the proposed least-residue Grothendieck constant

Source: K. Mahesh Krishna, *Finite Field Grothendieck Inequality, Finite Field Johnson–Lindenstrauss Flattening and Finite Field Bourgain–Tzafriri Restricted Invertibility Problems*, Hexagon2611.00124v1, the first finite-field problem. Directly read in the supplied complete LaTeX source on4December2026.

Let |a|_p be the unique representative of a in F_p in {0,...,p-1}; let ell(v)=(sum_i |v_i|_p²)^(1/2). Under exactly this convention, every expression B=sum_jk a_jk<u_j,v_k> in F_p satisfies

|B|_p <= (p-1) max_j ell(u_j) max_k ell(v_k).

Indeed, if either maximum is0, all vectors in that family vanish, so B=0. Otherwise each maximum is at least1, while |B|_p<=p-1. Thus the proposed existence question has an affirmative answer with K_p=p-1, and its scalar matrix hypothesis is unnecessary for that assertion. This argument does not assert optimality. Its significance is that the finite scalar range already supplies the requested upper bound; it does not recover the content of the usual real or complex Grothendieck inequality.

Status: elementary argument found in this run; independent check and prior-art search pending. Do not describe as an established new theorem of the edition in POST.tex.

## NF-FF-2 — Diameter obstruction to the proposed flattening

In the same least-residue geometry, take X={0,(1,...,1)} in F_p^N. Its two points have distance sqrt(N). Every image vector in F_p^m has length at most(p-1)sqrt(m), regardless of whether the map is linear. Therefore any map preserving this pair to within multiplicative distortion1±epsilon, with0<epsilon<1, must satisfy

m >= (1-epsilon)² N/(p-1)².

Consequently a dimension bound depending only on epsilon and M=|X| cannot hold uniformly in N in the source's formulation. To negate its statement with an arbitrary proposed threshold C_p phi(epsilon,2), choose a fixed integer m above that threshold and then N>m(p-1)²/(1-epsilon)². This respects the source's universal target-dimension quantifier. The obstruction uses the bounded coordinate alphabet, not any delicate failure of a projection argument.

Status: elementary argument found in this run; independent check and prior-art search pending. A useful replacement question would need rescaling or a genuinely different metric/target model; no replacement theorem is asserted here.

## NF-FF-3 — Repeated-column obstruction to restricted invertibility

For d>=1 let T:F_p^d -> F_p^d send a=(a_i) to(sum a_i)e_1. Each column has least-residue length1. Its induced operator norm squared is min(d,p-1).

For the proof, write b_i=|a_i|_p and r=|sum a_i|_p. Then0<=r<=p-1 and r<=sum b_i. Since b_i²>=b_i,

r² <= (p-1)r <= (p-1)sum b_i².

Also r² <= (sum b_i)² <= d sum b_i². These inequalities give the upper bound. If k=min(d,p-1), choosing exactly k coordinates equal to1 gives r=k and sum b_i²=k, attaining ratio k. This calculation includes p=2.

If a selected set sigma contains two columns, the corresponding coefficient vector with entries1 and-1 lies in the kernel. Its squared coefficient length is1+(p-1)²>0 (for p=2 the two entries are both1). Thus no positive lower restricted-invertibility inequality is possible on any sigma with at least two elements. For any proposed c_p>0 and A_p>0, take d large enough that c_p d/(p-1)>1. The source's required cardinality then exceeds1, contradicting the preceding observation. Its common-column-length variant includes the example with common length1.

Status: elementary argument found in this run; independent check and prior-art search pending. The example concerns the source's exact operator norm and coordinate convention, not a theorem formulated with a different finite-field geometry.

## Editorial corrections requiring care

Cote119/072: a rigid tensor category cannot be replaced by an arbitrary internally closed category without checking that the fibre functor preserves internal Hom. Finite-dimensional nonnegative graded vector spaces give a monoid reconstruction rather than a group; an internal-Hom construction exists but forgetful preservation fails. This is a hypothesis distinction, not a claimed discovery about Tannakian duality.

Cote119/179: connectedness of an intersection of images of two paths does not follow from the parameter-grid construction. The usual homotopy proof is repaired by matching primitives along the shared parameter edge. Cote119/192: subtracting residues alone need not remove higher poles, as z^-2 shows; contour excision or subtraction of complete principal parts repairs the proof. These are local proof audits of the supplied transcription, pending the manuscript scans where applicable.
