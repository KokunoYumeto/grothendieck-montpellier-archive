# Minimal generators: root exposure and verification

## Chronology and attribution

The abstract derivation and proposed TeX fragment had already been saved
with hashes recorded in abstract_kernel_before_source.md and
ABSTRACT_KERNEL_COMPARISON_PROVENANCE.json.

During the authorized source comparison, the comparison agent read the
supplied French transcription of scan 11:021. At line 14 its margin
lists forward graphs and their transposes, and then suggests that
transposed diagonals suffice. The agent told the root that this literal
weak package need not contain the point unit arrows e -> X, and that
the safe theorem already proved uses all graph transposes.

The root then sent the explicit FinSet-op counterexample below and
reported that it had derived it from that margin summary, before reading
the inherited proof. This record reports that exposure statement; it is
not a separate audit of the root's unseen reading history.

The comparison agent received the explicit example and independently
verified each axiom from the definitions. The verification is therefore
**after exposure to the root's proposed example**, not a fresh blind
discovery. No new literature-priority or facsimile claim is made.

## Counterexample verification

Let C be the opposite of the category of finite sets, using its skeleton
with objects n >= 0. Its terminal object is 0 and its categorical product
is addition. A map n -> m is a function [m] -> [n]. Consequently a map
0 -> m exists exactly when m = 0, whereas for n > 0 a map n -> m exists
for every m.

Set A(n) = {1} with its unique unital commutative-monoid structure.
All pullbacks and pushforwards are the unique map. Functoriality,
projection formula, product exchange and graph exchange are identities
between unique maps. Taking all maps as allowed pushforwards is valid.
The kernel Hom set A(n + m) is a singleton for every pair, so the kernel
category is indiscrete.

Define D(n,m) to be that singleton if n > 0 or n = m = 0, and empty
otherwise.

* Every identity belongs.
* Composition is closed. If the first source is positive, the composite
  has an allowed source. If it is zero, the first arrow forces the
  intermediate object to be zero, and the second forces the target to be
  zero.
* Tensor products are closed. A sum of sources is positive unless both
  sources vanish. In the latter case the existence of the two arrows
  forces both targets to vanish.
* Every forward graph of a map in C belongs, by the existence condition
  for maps n -> m above.
* A transposed diagonal graph has source 2n and target n. For n > 0
  its source is positive; for n = 0 it is the identity. Thus all such
  arrows belong.
* D is also closed under the factor-isomorphism graphs already among
  the forward graphs.
* For m > 0, D(0,m) is empty. The recovered B(m) consequently omits the
  sole element 1 of A(m), so it is not unital.

This verifies the counterexample without a finite enumeration standing
in for the general argument.

## Repair verification

Add the unit point kernels u_X = 1_X:e -> X, as well as all forward
graphs, transposed diagonal graphs, and tensor closure.
Then eta_X = G_Delta_X composed with u_X is a coevaluation.
The evaluation epsilon_X is G_pi_X composed with G_Delta_X^t.
Both are present as arrows of the subcategory.

For any K:X -> Y, the saved abstract diagonal-bending identities turn K
into its literal point kernel in A(X x Y). The forward swap graph puts
that point kernel in A(Y x X). Bending back with epsilon_Y produces
K^t. Therefore every transpose is present.

The repaired package implies the earlier graph/transpose/tensor theorem.
Conversely, the earlier package already contains the unit point kernels
and transposed diagonals. Thus it is an equivalent sufficient package,
with the missing unit condition now explicit.

The print-ready statement and proof are saved separately as
abstract_kernel_minimal_generators_correction.tex. Neither the chapter
nor the master was edited.
