from pathlib import Path
import hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI')
p=H/'independent_hopf_review/05_hopf_draft.tex'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8de4f2b541e3319be4e871d0c0101997847891d84f07b8159dfba052588fdf42'
body=p.read_text()
def repl(a,b):
 global body
 assert body.count(a)==1,a
 body=body.replace(a,b)
repl('We first fix\nthe integral normalization. We shall then give a geometric construction\nof the sphere and a second proof using the ordinary free bifibration.',r'''For the identity bifibration the projected sphere is nontrivial in
homotopy although its homology class vanishes since \(H_3(BC;\mathbb Z)=0\).''')
repl('The connecting map\n',r'''We can also compute the fundamental group directly from the nerve.
Its edges and triangles present the universal group of the monoid.
The idempotents \(W,Y_1,X_1\) have trivial image there.
The products \(Y_1 X_1=WT^{-1}\) and \(X_1Y_1=(e_{11},0)\)
kill \(T\) and the remaining generator. This yields the same
conclusion without abelianization.

The connecting map
''')
for src,tgt in [('Examples~4.45 and~4.51','Examples~4.45 and~4.51, pp.~377--378 and~380'),('Theorem~4.5]', 'Theorem~4.5, p.~346]'),('Theorem~4.32]','Theorem~4.32, p.~366]'),('Theorem~3.2]','Theorem~3.2, p.~195]'),('Theorem~4.57]','Theorem~4.57, pp.~393--394 and~402]')]:repl(src,tgt)
repl(r'\begin{remark}[Finiteness of the free hom sets]',r'\begin{proposition}[Finiteness of the free hom sets]')
repl('rem:strict-free-finite-homs','prop:strict-free-finite-homs')
repl('In the calculus of',r'''Moreover \(\phi\) vanishes on every vertical endomorphism.
\end{proposition}

\begin{proof}
In the calculus of''')
repl(r'\end{remark}',r'\end{proof}')
repl('by its composite\'s homotopy inverse gives the required retraction.',r'''by a homotopy inverse of \(BL\circ s_D\) gives the required retraction.
Alternatively \(Bq\circ BL\circ s_D=Bq\circ s_q\), and injectivity
of \(\pi_3(Bq)\) already gives \(BL\circ s_D\simeq s_q\).''')
repl(r'We use based homotopy fibres',r'We use based homotopy fibres')
repl('Indeed, for ', 'For ')
repl(r'In particular the calculations determine the maps on all higher'+
'\nhomotopy groups out of the two bases. They do not imply that\n'+r'\(\pi_n(Q_S)\) vanishes for \(n>3\).',r'''The vanishing of \(\pi_n(J_S)\) does not assert that
\(\pi_n(Q_S)=0\) for \(n>3\).''')
repl(r'This identifies \(Y\)'+ '\n'+r'with \(S^3\) together with its map to \(BC\).',r'''This identifies \(Y\)
with \(S^3\) together with its map to \(BC\).
Equivalently, for an equivalence \(v:S^2\to BC\), lift \(vH\)
directly into \(Y\), using \(\pi_3(K_2)=0\).
Its lift induces isomorphisms from degree three on, by the circle
fibre of \(H\). Both spaces are \(2\)-connected, so this is again
an equivalence.''')
(B/'records/strict_answer/05_hopf_projection.tex').write_text(body)
print(len(body),hashlib.sha256(body.encode()).hexdigest())

