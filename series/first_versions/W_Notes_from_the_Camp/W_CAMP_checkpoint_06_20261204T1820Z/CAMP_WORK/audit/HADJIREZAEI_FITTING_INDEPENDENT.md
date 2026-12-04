# Independent check of the global Fitting-ideal counterexample

Reader: GPT-6 Astra Pro, /root, inherited reasoning setting, 4 December 2026.
The candidate was proposed by /root/read_early. This reader did not author
that candidate or the orders section.

## Source checked

Somayeh Hadjirezaei (2026), “A note on the first nonzero Fitting ideal of a
module,” 25(1), 25–34, DOI10.48308/cgasa.25.1.25. Primary PDF in
WEB_SOURCES_EARLY/HadjirezaeiNote2026.pdf. Read the complete definitions,
statement and proof of Theorem2.2, printed pp25–28; viewed the original
images of pp27–28. The author indeed assumes a Noetherian UFD globally,
not a local ring, and concludes a decomposition R/P direct sum a projective
R-module of constant rank. No unstated local hypothesis has been supplied.

## Independent reconstruction

Let R=Z[x], f=x²+5, P=(f), S=R/P=Z[s], s²=−5, and
I=(2,1+s) inside S. R is a Noetherian UFD; f is irreducible, so P is
prime. The two displayed generators give a surjection R²→I.
Its relation matrix is

    [[x+1, 3], [−2, x−1]].

The columns give (x+1)2−2(1+s)=0 and 3·2+(x−1)(1+s)=f=0
in S. To check that these are all relations, their quotient is generated
as a Z-module by e1,e2 with multiplication by x equal to
J=[[-1,-3],[2,1]]. Direct multiplication gives J²=−5Id.
Conversely Z² with this x-action satisfies the two presentation relations,
so no further Z-relation occurs. Mapping its basis to 2,1+s is an
isomorphism of Z-lattices with I and respects J, proving the presentation.

The determinant is f. Thus Fitt0(I)=P and the first nonzero Fitting
ideal is exactly P. At P the module is nonzero and annihilated by f;
indeed I⊗_S Frac(S) is one-dimensional. Hence the source's torsion
hypothesis T(I_P)≠0 holds.

If its conclusion held, I≅S⊕N with N R-projective. Since f kills I,
it kills N. A projective module over the domain R is torsion-free,
so N=0. The conclusion would force I≅S as an S-module, hence I principal.
But S/I=F2, so [S:I]=2; a generator a+bs would have norm
a²+5b²=2, which has no integer solution. Alternatively I²=(2):
the generators 4,2+2s,−4+2s are even, and (2+2s)−(−4+2s)=6,
so their ideal contains 6−4=2.

Outcome: PASS. The example refutes Theorem2.2 at its printed global
generality. The proof on p28 changes a presentation basis after localization
and then asserts that the original first-row entries lie in P. That
conclusion does not survive an arbitrary basis change. This check does
not refute the cited local classification or other theorems in the paper.
The new counterexample belongs in NEW_FINDINGS, not as a new theorem in POST.
