#!/usr/bin/env python3
"""Create a complete FINAL from the immutable INITIAL, with checked supplements."""
from pathlib import Path
import hashlib,json,datetime,difflib
r=Path(__file__).resolve().parents[1]/'records/C2_INTEGRATION'
initial=(r/'INTEGER_RELATIVE_FIELD_INITIAL.md').read_text()
assert hashlib.sha256(initial.encode()).hexdigest()=='d69cc87a15354556ddcababf9372b1c61308f0c266ef0d35fca12dc39e728945'
body=initial[initial.index('## 1. Infinite fields'):initial.index('## Initial outcome')]
body=body.replace('A proof that translations preserve smoothness and the precise tangent-space criterion should be matched to primary sources after this seal. I have not used or claimed a read of a general theorem that all reduced group schemes are smooth.',
r'''The translation isomorphisms are the maps \(x\mapsto gx\), with inverse \(x\mapsto g^{-1}x\); their scheme structure follows directly from the group axioms. This is also the translation argument used in Stacks, Section39.7, proof of Lemma39.7.4 (Tag047J). The cotangent criterion is Stacks Lemmas10.140.1–2 (Section Tag00TQ), whose full proofs have been read. Here it applies after algebraic closure, exactly within its hypotheses.

For precision, after base change \(C\otimes_k\bar k\simeq\bar k^n\), and the coordinate projection to any factor gives an injective-dimensional branch of the curve. The polynomial algebra \(C[X]\) is finite as an \(A\)-module: a \(k\)-basis of \(C\) generates it, since \(k[X]\subset A\). It is integral over \(A\), and its branch point above \(a\) contracts to the stated maximal ideal. Chains in that branch give local dimension at least one; integrality over \(k[X]\) bounds it by one using incomparability. These are the integral-extension properties in Stacks Lemmas10.36.3,17,20,22 (Section Tag00GH). Thus the local dimension calculation is not inferred just from the global dimension.

There is a second valid source-based proof of the final contradiction. For finite étale \(C\), \(A\subset C[X]\) is reduced and finite type over the perfect field \(k\). If it carried any group scheme structure, Stacks Lemma39.8.4 (Tag047P) would make it smooth. Its proof uses the freeness of invariant differentials (Lemma39.6.3, Tag047I) and the reduced-perfect-field criterion (Lemma33.25.2, Tag04QP); these statements and their displayed proofs have been checked. Equation(3) contradicts smoothness. This is retained as a second proof of this obstruction, not as a separate proof of the whole biring classification.''')
body=body.replace('This semantic point must be settled explicitly in FINAL without consulting the target beforehand.','')
body=body.replace('This distinction must be recorded rather than guessed away.',
r'''For clarity, formula(6) is associative because the second coordinate of either bracketing of three factors \((a,e),(b,f),(c,g)\) is
\[
abg+acf+bce+\lambda(cef+afg+beg)+\lambda^2efg.
\]
It is distributive, commutative, has unit \((1,0)\), and has the specified scalar map by the same formulas. The square-zero condition on the second coordinate is preserved in characteristic two. Hence this is a universal algebraic counterexample to the universal reading, not merely a finite experimental one. The final theorem asserts the existence of the square-zero model(5) and does not assert uniqueness of compatible structures.''')
header=r'''# Independent FINAL: relative coefficients over a field

Checker: /root, GPT-6 Astra (OpenAI), ChatGPT Pro mode.
This complete proof is sealed after primary-source checking and before any target proof or target-review reading for this candidate.

## Verdict and precise statement

PASS for the existence classification, the explicitly exhibited square-zero represented-ring structure, the literal-substitution obstruction, the stronger compatible-additive-group obstruction, and the no-group-scheme statement for nontrivial finite extensions of finite fields. The exact candidate is the current `theorem-int-relative-field`, source hash6ba9f71f11acfa72a350b9e28e5976b626439f8526539a575b05428a15401dba, supplied in STATEMENT_INTEGER_RELATIVE_FIELD_CURRENT.md. Older occurrence variants still require their own identity comparison.

Let \(k\) be a field, \(C\ne0\) a commutative \(k\)-algebra, and
\[
A=\{f\in C[X]:f(k)\subseteq k\}.
\]
The inclusion \(k[X]\to A\) extends to a compatible \(k\)-\(k\)-biring precisely if \(k\) is infinite, or \(C=k\), or \(k\) is finite of characteristic two and \(C\simeq k[\epsilon]/(\epsilon^2)\). In the first two cases \(A=k[X]\). In the exceptional case one such structure represents the trivial square-zero extension of a test algebra \(D\) by its module \(S(D)=\{e\in D:e^2=0\}\). Compatible literal multiplicative substitution \(f\mapsto f(XY)\) in \(C[X,Y]\) is possible exactly in the first two cases. In every excluded case, even an additive group law on \(\operatorname{Spec}A\) with additive coordinate map is impossible. For finite \(k\) and any nontrivial finite field extension \(C/k\), its underlying affine scheme admits no group-scheme structure.

The phrase “one such structure” makes explicit the existential meaning of the square-zero-extension assertion. A universal assertion that every compatible multiplication has square-zero coordinate kernel is false; Section6 supplies a complete counterexample. No uniqueness assertion is needed for the classification.

## Exposure and chronology

INITIAL was sealed at2026-12-11T05:21:00.066970+00:00, SHA-256d69cc87a15354556ddcababf9372b1c61308f0c266ef0d35fca12dc39e728945. Before that seal, no new source research for this candidate had occurred. Root previously saw an unsolicited AI outline of an unrelated conductor/patching-freeness theorem, disclosed in INITIAL. The current statement-only packet contains no target proof. Root has not opened the integer-valued source proof or a proof-bearing review before this FINAL. The full proof below preserves the INITIAL strategy.

After INITIAL, general searches about group-scheme smoothness and tangent spaces returned some nonprimary/AI course snippets in addition to the requested Stacks sources. Those snippets were not opened or cited, did not concern the target biring classification, and did not change the already written translation argument. Every mathematical reference actually relied upon below is a primary Stacks text read at its displayed scope. The accidental proper-morphisms page was not used.

'''
tail=r'''
## 7. Executed finite controls

The script `code/C2_integer_relative_field_controls.py` was actually executed at05:28:07.589076UTC. It uses the16-element algebra \(D=\mathbf F_2[e,f]/(e^2,f^2)\), whose square-zero submodule has8elements. Each represented ring therefore has128elements. For each \(\lambda=0,1\), it checked all2,097,152associativity triples and all2,097,152distributivity triples, all16,384commutativity pairs, both unit identities and the coordinate ring-map identities, with zero failures. The product of the two chosen kernel elements is zero for \(\lambda=0\) and the nonzero element \((0,ef)\) for \(\lambda=1\).

These are exhaustive controls on one finite test algebra, not a proof for all test algebras and not a formal certificate. The universal formulas and proofs in Sections4–6 supply the general statements. The output and script hash are in `INTEGER_RELATIVE_FIELD_CONTROLS.json`; no computation is claimed beyond that record. The negative control directly tests the potentially misleading universal reading of the square-zero phrase.

## 8. Primary-source ledger and boundaries

The following primary passages were actually read after INITIAL and before this FINAL:

- Stacks, https://stacks.math.columbia.edu/tag/022R, Section39.4, Definition39.4.1, Lemma39.4.2 and Lemma39.4.4 with their displayed argument. These specify group schemes, base change and the subgroup condition. The zero fibre of a homomorphism is a subgroup by the functor-of-points kernel construction; its affine Hopf identities are written in Section2 above.
- Stacks, https://stacks.math.columbia.edu/tag/047J, Section39.7, Lemmas39.7.1 and39.7.4 and their complete displayed proofs. Used only for the standard translation mechanism, which is also explicitly constructed above. Other conclusions in that section are not new admissions here.
- Stacks, https://stacks.math.columbia.edu/tag/00TQ, Section10.140, Lemmas10.140.1–3 and complete displayed proofs. The required application is over the algebraic closure: equality of cotangent dimension and local dimension is necessary for smoothness. The field and finite-type hypotheses are both checked above.
- Stacks, https://stacks.math.columbia.edu/tag/00GH, Section10.36, Lemmas10.36.3,5,13,15,17,20,22 and the displayed proofs or explicitly omitted proofs. Used for finite-module integrality, localization/base-change compatibility, lying over, incomparability and going up in the local-dimension calculation. The finite generation needed here is given explicitly, so no unexplained finiteness theorem is imported.
- Stacks, https://stacks.math.columbia.edu/tag/047P, Lemma39.8.4, complete assertion and proof by the following two inputs. Its hypotheses are reduced, locally algebraic and perfect positive-characteristic ground field; all hold for the finite étale coefficient case.
- Stacks, https://stacks.math.columbia.edu/tag/047I, Lemma39.6.3, full shearing-map proof of freeness of differentials over a field.
- Stacks, https://stacks.math.columbia.edu/tag/04QP, Lemma33.25.2, full displayed proof of smoothness from reducedness, a perfect field and locally free differentials. These last three sources furnish the second obstruction method recorded in Section3.

Vandermonde inversion, the square-zero Hopf calculation, the classification of two-dimensional algebras over a finite field, the exceptional represented-ring law and the flip/diagonal substitution contradiction are fully proved in this record. Finite-field perfection follows because Frobenius is injective on a finite set, hence bijective. No target AI proof is used as a mathematical authority, and no human expert or proof assistant has certified this record.

## 9. Changes from INITIAL and final scope

The core algebraic argument, exceptional construction, substitution contradiction and lambda-family qualifier were already in INITIAL. The source pass supplied exact locators, expanded the local-dimension justification, and added the second reduced-group-smoothness proof of the same obstruction. The actual INITIAL/FINAL unified difference is generated separately after this seal; its execution and hash are recorded, not merely promised.

This FINAL is immutable. Only now may the current target and its older variants be released for comparison. A disagreement in the target, or a genuinely different valid proof method there, must go into a separate comparison and editorial derivative without altering this seal. No inventory row has been changed by creating this proof.
'''
final=header+body+tail
path=r/'INTEGER_RELATIVE_FIELD_FINAL.md'
with path.open('x') as f:f.write(final)
seal={'file':path.name,'bytes':len(final.encode()),'sha256':hashlib.sha256(final.encode()).hexdigest(),'sealed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'target_proof_reads_before_seal':0,'verdict':'PASS existence/classification and existential square-zero construction; universal square-zero interpretation refuted with explicit lambda family','immutable':True}
(r/'INTEGER_RELATIVE_FIELD_FINAL.seal.json').write_text(json.dumps(seal,indent=2)+'\n')
diff=''.join(difflib.unified_diff(initial.splitlines(keepends=True),final.splitlines(keepends=True),fromfile='INTEGER_RELATIVE_FIELD_INITIAL.md',tofile='INTEGER_RELATIVE_FIELD_FINAL.md'))
(r/'INTEGER_RELATIVE_FIELD_INITIAL_FINAL.actual.diff').write_text(diff)
(r/'INTEGER_RELATIVE_FIELD_DIFF_RECEIPT.json').write_text(json.dumps({'executed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'initial_sha256':hashlib.sha256(initial.encode()).hexdigest(),'final_sha256':seal['sha256'],'diff_sha256':hashlib.sha256(diff.encode()).hexdigest(),'diff_lines':len(diff.splitlines())},indent=2)+'\n')
print(json.dumps(seal,indent=2))
