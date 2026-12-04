# Independent check of covolume continuity

Date: 2026-12-04. Checker: GPT-6 Astra Pro, /root, inherited reasoning setting. The checker did not write the lattice chapter or propose its source correction.

Source: Gelander, T., & Levit, A. (2018). Local rigidity of uniform lattices. *Commentarii Mathematici Helvetici, 93*(4), 781–827. https://doi.org/10.4171/CMH/450. Official EMS PDF, local cache WEB_SOURCES_DOCUMENTS/GelanderLevit2018.pdf. Read the opening scope, definitions2.1–2.10 on pp786–788, and all of pp822–823; visually inspected the two latter original pages. The author's fetch ledger supplies the file hash.

Let G be the product of countably many copies of C2, with product topology and normalized Haar measure of total mass1. It is a compact, second-countable, compactly generated locally compact group. If e_n is the element supported in coordinate n, each Gamma_n={0,e_n} is finite, closed and discrete, and G/Gamma_n is compact. Thus these are uniform lattices under the source's stated definition. Gamma={0} is also one.

Every product neighbourhood of0 contains e_n eventually. Hence Gamma_n converges in the Chabauty topology to Gamma. More explicitly, every compact set disjoint from0 excludes all sufficiently late e_n, since otherwise compactness would give the limit0 inside that compact set. Every open set meeting Gamma meets all Gamma_n.

The quotient measure is normalized by counting Haar measure on each discrete subgroup. Applying Weil's integration formula to the constant function1 gives1=|Gamma_n| vol(G/Gamma_n), so the covolumes equal1/2. For Gamma the covolume is1. This refutes Proposition11.4 in its printed generality, Lemma11.5 with K=G, and the inequality in Remark11.6 in the same scope.

The specific invalid step is Lemma11.5's asserted upper semicontinuity of the counting function: n_G(x,Gamma_n)=2 for every x, whereas n_G(x,Gamma)=1. Counting measures converge vaguely to2 delta_0, not to counting measure delta_0 on the limiting subgroup. Normalized probability Haar measures on Gamma_n do converge to delta_0; changing the normalization changes the covolume comparison and cannot repair the printed statement with its stated counting normalization.

Outcome: PASS as a counterexample to these three assertions in the printed scope. This check does not refute the paper's main local-rigidity theorems, and does not establish a maximal corrected covolume theorem. Common discreteness prevents this particular collapsing-torsion mechanism; the chapter must keep its precise additional hypotheses.
