# Two current additive-combinatorics sources

Reader: root, GPT-6 Astra Pro, current run. Both primary LaTeX papers have been read completely, including the bibliographies. Copied sources and PDF figures remain outside deliverables. Source URLs and SHA-256 values are in `work/current_geometry_additional_fetch.json` and `work/root_background_fetch.json`. All five figures were subsequently visually inspected: Grynkiewicz–Wang PDF pages9–11 and Johnson–Ravi pages7–8. The Ferrers cut, hole/rectangle contributions, three-cycle overlap and layered construction were checked against the proof.

## Grynkiewicz–Wang, arXiv:2601.17922v1

The main source is *Pollard's theorem in general abelian groups*, 1,099 lines of `RunzePollard-017.tex`; the final portion was reread in a smaller batch after a combined output truncated. The three figure descriptions and surrounding proof were read, followed by actual PDF inspection of all three diagrams. The paper is a preprint; source reading does not make it refereed.

Write r_{A,B}(x) for the number of representations x=a+b and S_t(A,B)=sum_x min(t,r_{A,B}(x)). Theorem `new` assumes |A|,|B|>=t>=2 and

    S_t < t|A|+t|B|+ceil(-4t^2/3+2t/3).

It finds A' and B', with a total of ell<=t-1 deleted elements, for which A'+B'=A'+_t B'=A+_t B. If H stabilizes this sumset and rho counts the missing points in the two H-saturations, then

    S_t >= t|A|+t|B|-t^2-(t-ell)(|H|-rho-t)
        >= t|A|+t|B|-t|H|.

The core sets have at least t+1 elements and sum to a set smaller than |A'|+|B'|-t. This is a structural extension of Pollard, not a universal rearrangement theorem for every abelian group. In the cyclic prime-order setting, Pollard's lower bound is the appropriate sharp reference; in groups with nontrivial stabilizers, entire cosets can concentrate representations.

The proof uses lexicographic induction on t, S_t, the negative of the total size, and the smaller set. Its t=2 base and one terminal case are imported from earlier work. Proposition 2.1 is quoted with its proof omitted, referring to Proposition 12.1 of Grynkiewicz's *Structural Additive Theory*. Therefore this run has read the entire new argument but has not yet independently closed those external proof dependencies.

The first reductions promote a deficient level t-1 to a periodic core, and force every row of the representation table to contain only a small number of entries lying below the desired popular level. A Ferrers-diagram count rewrites S_t in terms of the high-multiplicity positions and the boundary error. These counts imply |B|>=2t-1 and rule out a large stabilizer unless the core conclusion already follows.

The Dyson transform replaces A,B by A union (z+B), A intersection (z+B), preserving total size and decreasing every representation count. An extremal nontrivial intersection must have size at least t: otherwise Kneser's theorem bounds the fully translated rows, a minimum boundary degree s supplies many escaped sums, and two independent estimates force simultaneously s>2t/3 and the opposite inequality. The transformed pair is then eligible for induction.

When the inducted core omits an element of the enlarged A, the corresponding high-multiplicity sums outside the periodic core yield a bound stronger than the assumed threshold. When A is intact but B loses elements, the proof splits the relevant H-coset into disjoint A and B slices. Three cases according to ell and |H|-rho produce the 4/3 coefficient. When both transformed sets equal their cores, the paper invokes the older book's proof (pp.168–174, Theorem 1.7, Case 2); that invocation must remain explicit in any account of the proof.

The proposed full Kneser–Pollard statement below the threshold t|A|+t|B|-t^2 is a conjecture. Writing t=s|H|+u, 1<=u<=|H|, it proposes a lower bound t|A|+t|B|-t^2-u(|H|-u), together with a more delicate popular-sum core. The older examples prevent the new theorem's strong conclusion above a 9t^2/8 threshold. The new numerical threshold is optimal for t=2,3,4, not proved optimal for arbitrary t.

The restricted-sum application assumes a finite abelian group, |A|+|B|>=|G|+1 and an injective forbidden-partner map tau. Put M=min(|A|,|B|). The stated bound is |A+^tau B|>=|G|+(1-4sqrt(3M))/3. The proof treats either a large S_t or the periodic core and then optimizes the integer t near sqrt(3M)/2. The injectivity of tau controls how many representations can be removed; omitting it changes the problem.

The informal examples in the conjecture discussion contain at least two apparent arithmetic transcription errors: an equality for A=-B lacks the term -t^2, and the first line of the arithmetic-progression computation lacks a factor t on (2s+1)|H|. These were noticed during this run and belong in NEW_FINDINGS, with elementary verification, not as new results in the book. A third example without the saturation-hole term needs separate checking. None of these observations is being used to refute the main theorem.

## Johnson–Ravi, arXiv:2611.37848v1

The whole 1,697-line `Additive_triples.tex`, both TikZ figures as source, all endpoint proofs, the interior-spectrum arguments and bibliography are read. The final 347 lines were reopened after a context-output truncation. The authors are Laura Johnson and Ananthakrishnan Ravi. The paper is a late-November 2026 preprint, *Additive triple spectrum in F_3^n*.

For A,B subsets of V=F_3^n, with |A|=s and |B|=t, put r(A,B,B)=sum_{a in A} N_a(B), where N_a(B)=|B intersection(B+a)|. Then N_0=t, N_a=N_{-a}, and sum_a N_a=t^2. Complementing A sends an attainable value r to t^2-r, exchanging the lower and upper endpoint problems.

The lower endpoint is f_n(s,t)=s c_n(t) for s<=2N/3, where N=3^n and c_n(t)=max(0,t-N/3,2t-N). A nonzero shift partitions V into directed 3-cycles. Occupancies 0,1,2,3 contribute 0,0,1,3 respectively; summing their elementary lower bounds proves N_a>=c_n(t). A layered set across the three cosets of a hyperplane attains that value simultaneously on all shifts outside the hyperplane. The zero shift is handled separately.

The upper endpoint equals st exactly when the smallest power h_s of three at least s divides t. Equality forces A to lie in the stabilizer of B, which is a vector subspace, and B is a union of its cosets. Conversely choose such a subspace and those cosets. Complement duality gives g_n(s,t)=t^2-(N-s)c_n(t) for s>=N/3. The paper also proves g_n(s,t)=st-(s-1)epsilon(t) for s<=3, with epsilon(t)=0 when 3 divides t and 1 otherwise. This comes from filling full shift cycles and then a partial one.

For 4<=s<N/3 and h_s not dividing t, write t=mh_s+r, 0<r<h_s. The construction with m full cosets and a final partial coset gives

    g_n(s,t) >= s(t-r)+r^2-(h_s-s)max(0,r-h_s/3,2r-h_s).

The stabilizer bound gives g_n(s,t)<=min(t^2,st-s+1). The lower bound is exact in several specified residue cases, but its universal exactness in the remaining range is an explicit open problem. It must not be presented as a solved spectrum.

For Schur triples, where A=B, the paper uses the same coset decomposition and complement identities to derive the quoted endpoint formulas. Its odd-prime extension replaces 3-cycles by p-cycles, p=2q+1, and uses min occupancy contribution max(0,2k-p), also bounded below by k-q. This yields c_p(t)=max(0,t-qM,2t-pM), with M=N/p. Filling the cosets in the order 0,2,...,2q,1,3,...,2q-1 realizes the lower overlap simultaneously for shifts in the two adjacent cosets. The claimed generalization therefore concerns the additive F_p-vector-space structure, including an F_{p^e} space viewed over its prime field.

The complete spectrum need not be an interval. In F_3^2 with s=2,t=3, a three-point line has overlaps 3 on its three stabilizing shifts and 0 elsewhere. A noncollinear three-set has zero-shift weight 3, six nonzero shifts of weight 1, and two of weight 0. Taking two distinct shifts gives exactly {0,1,2,3,4,6}; the value 5 is absent. This is an instructive contrast with a mere endpoint estimate.

Two general constructions describe interior values. For a subspace L of size t, the fixed-B spectrum consists of jt with max(0,s-(N-t))<=j<=min(s,t). For a Sidon B, the overlap weights are t at zero, 1 on t(t-1) distinct nonzero differences, and 0 on the remaining N-1-t(t-1) shifts. Selecting s weights gives two explicit intervals, according to whether zero is selected. A gap for this particular B is not automatically a gap after taking the union over all B.

When 3 divides t, the value t-1 cannot occur as one overlap: a deficit of one would mean exactly one partially occupied 3-cycle, contradicting divisibility of t by three. If s>=3 is a power of three, s divides t and 0<t<N, this expands into a block of s-1 holes immediately below st. Let ell be the size of Stab(B). If ell>=s, any positive deficit is at least s. If ell=1, all nonzero selected shifts have deficit at least two. If 1<ell<s, at most ell shifts stabilize and all others have deficits divisible by ell, giving total at least ell(s-ell)>=2s. A union of s-subspace cosets attains st, and replacing one selected stabilizing shift with a nonstabilizing one gives a value at most st-s, proving these missing counts lie between attained endpoints.

The new book section should use the nine-point example to connect the manuscript's finite-set geometry to the failure of a single interval model for all convolution statistics. It should retain the unresolved endpoint range and the authors' final question about spectra of unions of a bounded number of affine subspaces. Ravi declares AI assistance for literature searches and exposition; the source does not claim formal verification.
