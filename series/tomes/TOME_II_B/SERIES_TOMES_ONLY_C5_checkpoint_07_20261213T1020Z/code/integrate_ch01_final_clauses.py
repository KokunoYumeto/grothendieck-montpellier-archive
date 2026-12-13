from pathlib import Path
import hashlib,json,datetime
root=Path(__file__).resolve().parents[1]
p=root/'chapters/01_correspondences.tex'
s=p.read_text();before=hashlib.sha256(s.encode()).hexdigest()
s=s.replace('with $f^*$ unital,\n$f_!$ linear,','with $f^*$ a unital $k$-algebra homomorphism,\n$f_!$ linear,')
s=s.replace('pp.~24--27]{SGA4V}.','pp.~26--27]{SGA4V}.')
s=s.replace('\\begin{correction}[The target trace identification]','\\begin{corollary}[The target trace identification]')
s=s.replace('If $f_!:A\\to B$, the pairing diagram on cote~11, page~036 uses\n$\\phi_B(f_!a)$, rather than $\\phi_A(f_!a)$, where','If $f_!:A\\to B$, the target pairing identification is\n$\\phi_B(f_!a)$, where')
s=s.replace('For a pullback of degree $i$, the adjoint has degree\n$i+D_B-D_A$.\n\\end{correction}','For a pullback of degree $i$, the adjoint has degree\n$i+D_B-D_A$. This is the typing used on cote~11, page~036.\n\\end{corollary}')
s=s.replace('This determines the mathematical typing without deciding the\nreading of a handwritten letter.','The subscript is determined by the codomain of $f_!$.')
anchor='\\begin{counterexample}[Identical singleton, different finite-set system]'
text=r'''The special-target hypothesis cannot be omitted from this fullness
statement. Hua's constant-system counterexample shows that the
singleton isomorphism between a tensor-power system and a constant
system need not extend to a natural transformation
\citep[Counterexample~1.4, p.~22]{Hua2026}.
This disproves unrestricted fullness and reconstruction; it does
not, by itself, disprove faithfulness.

'''
assert s.count(anchor)==1;s=s.replace(anchor,text+anchor)
anchor='\\begin{example}[Dual numbers and the Euler element]'
text=r'''\begin{corollary}[A diagonal outside the tensor-product image]
\label{cor:partition-diagonal-not-tensor}
For the partition system, the pushforward of the unit under the
fold map is not in the image of
$B_{\{1\}}\otimes B_{\{1\}}\to B_{\{1,2\}}$.
Thus an unrestricted finite-set system does not automatically supply
a tensor-valued diagonal on its singleton algebra.
\end{corollary}

\begin{proof}
Order the two partitions of $\{1,2\}$ as discrete and indiscrete.
The fold induces $B_{\{1,2\}}\to B_{\{1\}}$ by evaluating the
indiscrete partition. Its adjoint for the coordinate-sum pairings
therefore sends $1$ to $(0,1)$. The external-product image consists
of $(r,r)$, so it does not contain this element.
\end{proof}

'''
assert s.count(anchor)==1;s=s.replace(anchor,text+anchor)
anchor='\\begin{proposition}[The opposite Tate twists]'
text=r'''Duality reverses the arrows of this additive category. For
$f:A\to B$, pullback of algebraically trivial line bundles defines
\[
 f^\vee:B^\vee\longrightarrow A^\vee.
\]
The Picard universal property makes this a homomorphism of abelian
varieties. Functoriality of pullback gives
$(gf)^\vee=f^\vee g^\vee$ and $(\mathrm{id}_A)^\vee=\mathrm{id}_{A^\vee}$;
the natural bidual identification is $A\simeq A^{\vee\vee}$
\citep[Section~9, pp.~15--16, especially Proposition~9.5]{MilneAV2022}.

'''
assert s.count(anchor)==1;s=s.replace(anchor,text+anchor)
anchor='\\begin{proposition}[Cycle classes and the two products]'
text=r'''For rational points $a,b\in A(k)$ this definition gives
\[
 [a]*[b]=[a+b].
\]
Indeed, their external product is the class of $(a,b)$, and addition
maps that rational point to $a+b$ with residue-field degree one.
This identity concerns point-cycle multiplication; it does not
identify the Pontryagin product with intersection.

'''
assert s.count(anchor)==1;s=s.replace(anchor,text+anchor)
# Place the addition-free extension after the graded trace corollary,
# before the next major algebra section.
fragment=(root/'records/derivations/graded_monoid_epsilon_proposed.tex').read_text()
anchor='\\section{Trace adjoints and gauged algebras}'
if anchor not in s:
    import re
    matches=list(re.finditer(r'\\section\{[^}]+\}',s))
    start=s.index('\\label{cor:abstract-terminal-trace-adjunction}')
    anchor=next(m.group() for m in matches if m.start()>start)
assert s.count(anchor)==1
s=s.replace(anchor,fragment+'\n'+anchor)
old='''The abstract kernel theorem above settles the ungraded multiplicative
case with explicit product and exchange axioms. The graded refinement
settles graded rings with coherent even pushforward shifts. Neither
statement supplies the coherent parity operations needed for arbitrary
odd graded monoids, or the modified tensor and exchange conventions
needed for odd pushforward shifts. Those precise extensions remain open
in the formulation on that page.'''
new=r'''Proposition~\ref{prop:epsilon-monoid-kernel-calculus} supplies an
explicit sufficient signed axiom system, including odd components
and coherent parity involutions, when pushforward shifts are even.
Its global epsilon action is additional structure: unspecified
involutions alone do not determine it. Arbitrary odd pushforward
shifts require the residual left-projection sign and coordinated
tensor and exchange conventions. This is a separate formulation
question, not a missing step in the even-shift theorem.'''
assert old in s;s=s.replace(old,new)
s+=r'''

\subsection{The unspecified diagonal axioms in the degenerate case}
\label{sec:degenerate-diagonal-formulation}
On cote~11, page~042, Grothendieck also asks for a full-faithfulness
statement based on a gauged algebra with a diagonal element, leaving
the diagonal axioms to be specified. This differs from the unnamed
universal constructions on page~036. The same unresolved choice is
explicit in the modern statement \citep[p.~23]{Hua2026}.

Corollary~\ref{cor:partition-diagonal-not-tensor} gives the first
obstruction: without an external-product identification, the fold
pushforward need not be a tensor in the singleton algebra.
Requiring the two usual contraction identities makes a further
substantive choice. In the ungraded case, if
$\Delta=\sum_i u_i\otimes v_i$ satisfies
\[
 a=\sum_i\kappa(au_i)v_i
   =\sum_i u_i\kappa(v_i a)\qquad(a\in A),
\]
then the pairing map $\phi(a)(b)=\kappa(ba)$ is an isomorphism.
Its inverse sends a functional $\lambda$ to
$\sum_i\lambda(u_i)v_i$: the two displayed contractions verify the
two inverse identities. The first contraction is also a finite
dual-basis expression, so it makes the underlying module finitely
generated projective. Thus these axioms return the perfect-pairing
case; they do not classify genuinely degenerate gauges.

The geometric version of diagonal duality is stated under explicit
cohomological axioms in \citet[Lemma~45.14.5, Tag~0FIJ; Remark~45.14.6,
Tag~0FIK]{StacksDiagonalDuality}. The finite-projective perfect case
here is Corollary~\ref{cor:diagonal-coproduct}.
A broader proposed theorem must specify its ambient diagonal object,
its contraction or replacement axioms, and which morphisms preserve
that data. Without those choices, the manuscript gives a problem of
formulation rather than a fully quantified assertion awaiting proof.
'''
p.write_text(s)
b=root/'TOME_references.bib';btxt=b.read_text();btxt=btxt.replace("title={Annexe. {'E}nonc{'e}s des lectures modernis{'e}es d{'e}montr{'e}s},",r"title={Annexe. {\'E}nonc{\'e}s des lectures modernis{\'e}es d{\'e}montr{\'e}s},")
b.write_text(btxt)
receipt={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'chapter_before_sha256':before,'chapter_after_sha256':hashlib.sha256(s.encode()).hexdigest(),'epsilon_fragment_sha256':hashlib.sha256(fragment.encode()).hexdigest(),'scope':['Hua algebra-map hypothesis and fullness boundary','partition tensor-valued diagonal obstruction','Picard dual functor','point Pontryagin identity','epsilon-graded monoids','degenerate-diagonal formulation','SGA4V precise pages26--27','target pairing correct in supplied transcription; no reading flag'],'model':'GPT-6 Astra Pro; separate reasoning-effort setting not exposed','review':'Root read full epsilon derivation before source comparison and proposed fragment; mathematical review retains prior exposure'}
(root/'records/CH01_FINAL_CLAUSES_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
