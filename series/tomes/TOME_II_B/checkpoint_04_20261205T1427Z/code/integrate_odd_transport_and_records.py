"""Integrate the reviewed finite-perfect repair and its actual provenance.

Run once after checkpoint03. No master inventory/check-event mutation occurs.
The saved fragment remains unchanged as a chronological pre-integration record.
"""
from pathlib import Path
import datetime, hashlib, json

ROOT=Path(__file__).resolve().parents[1]
chapter=ROOT/'chapters/01_correspondences.tex'
s=chapter.read_text()
assert r'\label{prop:odd-trace-operator-normalization}' not in s
old_hash=hashlib.sha256(s.encode()).hexdigest()
section=s.index(r'\section{The remaining parity and universal-construction questions}')
counter=s.index(r'\begin{counterexample}[Odd trace dimension and the unchanged convention]',section)
diagonal=s.index(r'\subsection{The unspecified diagonal axioms in the degenerate case}',counter)
boundary=s[section:counter]
boundary=boundary.replace('% Proposed insertion only. No chapter or master file was edited.\n','').replace('% Derived before the current source comparison; see the companion record.\n','')
boundary=boundary.replace('This is a separate formulation\nquestion, not a missing step in the even-shift theorem.', 'Proposition~\\ref{prop:odd-trace-operator-normalization} supplies a changed\nconvention for finite perfect algebras. The nonperfect and addition-free\ncase still requires specified projection, tensor and exchange data.')
fragment=(ROOT/'records/derivations/odd_shift_operator_transport_proposed.tex').read_text()
fragment=fragment.replace('% Optional finite-perfect repair, separate from the abstract theorem.\n','')
fragment=fragment.replace('Let \\(H_X\\) be finite-dimensional graded-commutative algebras with', 'Let \\(H_X\\) be finite-dimensional graded-commutative algebras over\n\\(\\Q\\) with')
fragment=fragment.replace('ordinary scalar product traces and left-test trace adjoints.', 'ordinary scalar product traces and left-test trace adjoints.\nHere \\(\\Delta_{X!}\\) denotes the trace adjoint of the multiplication\n\\(H_X\\otimes H_X\\to H_X\\).')
fragment=fragment.replace('\\begin{proof}\nPut \\(S_K', '\\paragraph{Proof mechanism.}\nPerfectness identifies a kernel with its operator. We compare the two\ncompositions on simple tensors, where the trace-degree equations determine\nthe sign, and then transport the operator category through that\nidentification.\n\n\\begin{proof}\nPut \\(S_K',1)
fragment=fragment.replace('This is an operator-adjoint convention; it need not be an\ninvolutive transpose.', 'Applying the displayed formula twice gives\n\\[\n (K^\\dagger)^\\dagger=(P_X^r\\otimes P_Y^t)K.\n\\]\nThus this operator-adjoint convention need not be an involutive\ntranspose. If both trace dimensions are even and \\(r\\) is odd,\ndouble adjunction is \\(-K\\).')
new_section='\\section{Ordinary traces in odd dimension}\n\\label{sec:ordinary-odd-traces}\n\nEven trace dimensions allow the earlier kernel convention to retain\nits unsigned product squares. We now determine the failure of that\nconvention in the smallest odd-dimensional example and the correction\navailable when all pairings are perfect.\n\n'
s=s[:section]+new_section+s[counter:diagonal]+fragment+'\n'+boundary+'\n'+s[diagonal:]
s=s.replace('\\citep[Section~9, pp.~15--16, especially Proposition~9.5]{MilneAV2022}.','\\citep[Section~9, pp.~15--16, Proposition~9.5; Section~11, p.~17]{MilneAV2022}.')
needle='intersection matrix of two fibres of an abelian surface.}'
assert needle in s
s=s.replace(needle,'intersection matrix of two fibres of an abelian surface. The odd-trace\nexample shows why ordinary tensor traces require a different kernel\nnormalization; perfectness permits the explicit repair in\nProposition~\\ref{prop:odd-trace-operator-normalization}.}')
s=s.replace('so the adjoint exists uniquely with its stated degree.','so the adjoint exists uniquely with its stated degree. In odd trace\ndimension, a parity-normalized kernel/operator isomorphism transports\ncomposition and identifies the required sign.')
chapter.write_text(s)

fragment_record=(ROOT/'records/CH01_BIVARIANT_RECORD_INTEGRATION.md').read_text()
dec=fragment_record.split('## A. DECISIVE_STEPS.md — append the following four sections\n',1)[1].split('## B. NOTATION.md',1)[0].strip()
dec=dec.replace('### Finite-perfect repair — saved post-comparison addendum','### Finite-perfect repair — prop:odd-trace-operator-normalization')
dec=dec.replace('The proposed TeX is separate;\nits label is not present in the auxiliary files inspected for this\nfragment, so a printed admission must not yet be inferred.','The reviewed TeX was integrated after checkpoint03. The root reran the\nexact checker and obtained the same timestamp-free output; the separate\nexposed referee independently recalculated both composition and adjoint\nsigns. Neither event is called a blinded proof.')
with (ROOT/'DECISIVE_STEPS.md').open('a') as f:f.write('\n\n'+dec+'\n')
how=fragment_record.split('## D. records/HOW_THE_RUN_WORKED.md — append the following dated section\n',1)[1].split('## E. Exact evidence packets',1)[0].strip()
with (ROOT/'records/HOW_THE_RUN_WORKED.md').open('a') as f:
 f.write('\n\n'+how+'\n\nThe root read the complete operator addendum, checked its sign cancellation,\nreran the exact checker, and integrated the proof only after the exposed\nreferee independently obtained the same composition and dagger factors.\nThe statement explicitly fixes rational coefficients and identifies the\ndiagonal pushforward as the adjoint of multiplication. Proven obstructions\nand this repair now precede the separately headed formulation questions.\n')
notation=r'''

## Central signs and the finite-perfect odd-trace convention

| Concept | Tome convention | Source reconciliation |
|---|---|---|
| Global epsilon action | Central degree-zero epsilon with square one, acting in every degree | Extra sufficient data for cote11/019; the balanced central-C2 tensor category is credited to Bertram (2021) |
| Parity involution | sigma(a)=epsilon to the degree of a, times a | It fixes even components; global epsilon need not fix an even output |
| Homogeneous zeros | A zero retains its degree tag in the disjoint-union graded monoid | Zero tags in different degrees are distinct elements |
| Point unit | u_X=1 in A(X)=Hom(e,X) | It differs from the identity kernel delta_X in A(X times X); the generator theorem requires point units explicitly |
| Trace and correspondence degrees | Trace degree is -d_X; raw kernel degree is deg K; correspondence degree r=deg K-d_X | Odd kernels are already allowed in the even-shift theorem; an odd trace dimension is a separate condition |
| Normalized action | U_K(a)=(-1) to the power d_X deg(a), times T_K(a) | Finite perfect rational algebras with ordinary tensor traces |
| Normalized composition | L diamond K=(-1) to the power d_Y r+d_X d_Z, times L star K | Transports ordinary operator composition; reduces to star when all trace dimensions are even |
| Ordinary operator adjoint | K-dagger=(-1) to the power r+d_Y, times (P_Y to the power t tensor id_X)(tau K), where t=r+d_X-d_Y | P_X is parity. Dagger represents the left-test operator adjoint and need not be involutive; it differs from the factor flip |
'''
with (ROOT/'NOTATION.md').open('a') as f:f.write(notation)
findings=ROOT/'NEW_FINDINGS.md';nf=findings.read_text()
nf=nf.replace('No separately identified Hua source or formal certificate is asserted.','The opened Hua2026 Theorem1.2 and Counterexample1.4 are credited at their distinct ungraded scopes; this partition-indexed model is a separate construction. No local formal replay is asserted.')
rows=fragment_record.split('## C. NEW_FINDINGS.md',1)[1].split('Add separately unless',1)[0]
rows='\n'.join(x for x in rows.splitlines() if x.startswith('|'))
rows+='\n| prop:odd-trace-operator-normalization | An explicit parity normalization gives associative kernels and diagonal units for finite perfect rational graded algebras of arbitrary trace dimensions. | Complete post-comparison proof integrated, exposed referee recalculation and exact mixed-dimension controls passed. | Changed action, composition and ordinary operator adjoint; no general nonperfect monoid claim or priority assertion. |'
nf+='\n\n## Additional checked constructions and obstructions\n\n'+rows+'\n'
findings.write_text(nf)

master=ROOT/'TOME.tex';m=master.read_text();marker='\\input{chapters/01_correspondences}'
new_findings=r'''
Forward graphs and transposed diagonals need not generate point-unit
kernels. A one-element kernel theory on finite sets proves the failure;
adjoining the point units makes the cup-and-cap argument apply.
See Counterexample~\ref{ex:abstract-diagonal-transposes-insufficient}
and Proposition~\ref{prop:abstract-minimal-generators-with-units},
page~\pageref{ex:abstract-diagonal-transposes-insufficient}.

A central sign action supplies a sufficient multiplicative formulation
with odd homogeneous components and even pushforward shifts.
Proposition~\ref{prop:epsilon-monoid-kernel-calculus},
page~\pageref{prop:epsilon-monoid-kernel-calculus}, proves its kernel
identities within the graded central-sign framework of Bertram.
The exterior model separates the parity involution from the global sign
action.

For ordinary product traces, the unchanged kernel convention can fail
associativity in odd trace dimension. The one-generator exterior algebra
gives the explicit associator in
Counterexample~\ref{ex:odd-trace-kernel-obstruction},
page~\pageref{ex:odd-trace-kernel-obstruction}.
Proposition~\ref{prop:odd-trace-operator-normalization},
page~\pageref{prop:odd-trace-operator-normalization}, proves a changed
normalization for finite perfect algebras by identifying kernels with
operators. Its hypotheses do not include a general nonperfect monoid
theory.

'''
assert marker in m
master.write_text(m.replace(marker,new_findings+marker))
receipt={'integrated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'chapter_before_sha256':old_hash,'chapter_after_sha256':hashlib.sha256(s.encode()).hexdigest(),'proof_label':'prop:odd-trace-operator-normalization','coefficient_scope':'Q','chronology':'Post-comparison derivation; root full read and rerun; same-model exposed referee14; no blind reproof claim','aggregate_records_updated':['DECISIVE_STEPS.md','NOTATION.md','NEW_FINDINGS.md','records/HOW_THE_RUN_WORKED.md'],'status_separation':'Proved odd-trace obstruction and repair precede the remaining formulation-question section','root_test_output_sha256':hashlib.sha256((ROOT/'records/ODD_SHIFT_OPERATOR_TRANSPORT_CHECKS.json').read_bytes()).hexdigest()}
(ROOT/'records/ODD_TRANSPORT_ROOT_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
