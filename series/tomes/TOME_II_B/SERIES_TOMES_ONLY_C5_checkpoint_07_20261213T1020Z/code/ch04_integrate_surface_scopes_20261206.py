"""Integrate the reviewed general surface tools and both strictness methods."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

R = Path(__file__).resolve().parents[1]
H = R / 'records/history/ch04_before_general_surface_scopes_20261206'
H.mkdir(exist_ok=False)
changes=[]
sha=lambda b:hashlib.sha256(b).hexdigest()

def write(rel,s):
    p=R/rel; old=p.read_bytes() if p.exists() else None
    if old is not None:
        q=H/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(old)
    p.write_text(s)
    changes.append({'path':rel,'before_sha256':sha(old) if old else None,
                    'after_sha256':sha(p.read_bytes()),'bytes':p.stat().st_size,
                    'written_utc':datetime.now(timezone.utc).isoformat()})

def load(name):
    s=(R/'records/derivations'/name).read_text()
    return '\n'.join(x for x in s.splitlines() if not x.startswith('%'))+'\n'

def flexible(s,old,new):
    pattern=r'\s+'.join(re.escape(x) for x in old.split())
    return re.sub(pattern,lambda m:new,s)

def citations(s):
    pairs=[
      (r'SGA~1, Exp.~X, Corollary~1.7; Exp.~XI, Proposition~1.1',
       r'\citep[X, Corollary~1.7, p.~265; XI, Proposition~1.1]{CH04-SGA1}'),
      (r'SGA~1, Exp.~V, Propositions~1.1 and~1.8 and Corollary~1.5',
       r'\citep[V, Propositions~1.1 and~1.8, Corollary~1.5]{CH04-SGA1}'),
      (r'SGA~1, Exp.~V, Corollary~2.3',r'\citep[V, Corollary~2.3]{CH04-SGA1}'),
      (r'SGA~1, Exp.~XI, Proposition~1.1',r'\citep[XI, Proposition~1.1]{CH04-SGA1}'),
      (r'SGA~1, Exp.~XI, Theorem~2.1',r'\citep[XI, Theorem~2.1, pp.~287--289]{CH04-SGA1}'),
      (r'SGA~1, Exp.~XI, Proposition~6.8 and Corollary~6.10',r'\citep[XI, Proposition~6.8 and Corollary~6.10]{CH04-SGA1}'),
      (r'SGA~1, Exp.~XI, Remark~6.11',r'\citep[XI, Remark~6.11]{CH04-SGA1}'),
      (r'SGA~1, Exp.~XI, Proposition~6.4 and Corollary~6.6',r'\citep[XI, Proposition~6.4 and Corollary~6.6, pp.~302--306]{CH04-SGA1}'),
      (r'SGA~6, Exp.~XIII, Theorem~5.1',r'\citep[XIII, Theorem~5.1, pp.~650--651]{CH03-BlochSGA6Core1971}'),
      (r'SGA~2, Exp.~XII, Corollary~1.4',r'\citep[XII, Corollary~1.4]{BCE-SGA2}'),
      (r'SGA~2, Exp.~XII, Corollary~3.5',r'\citep[XII, Corollary~3.5, original pp.~152--154]{BCE-SGA2}'),
      (r'Poonen, 2004, Theorem~1.3',r'\citep[Theorem~1.3, author p.~3]{CH04surfPoonen2004}'),
      (r'EGA~III, Theorems~2.2.1 and~2.5.3; EGA~IV, Proposition~5.3.1',
       r'\citep[III, Theorems~2.2.1 and~2.5.3, pp.~100, 109--110]{CH04surfEGAIII}; \citep[IV, Proposition~5.3.1, p.~92]{CH04-EGAIV2}'),
      (r'EGA~III, Proposition~2.1.12',r'\citep[III, Proposition~2.1.12, pp.~98--99]{CH04surfEGAIII}'),
      (r'EGA~III, Theorem~2.2.1',r'\citep[III, Theorem~2.2.1, p.~100]{CH04surfEGAIII}'),
      (r'EGA~IV, Theorem~9.7.7',r'\citep[IV, Theorem~9.7.7, pp.~79--80]{CH03-BlochEGAIV31966}'),
      (r'EGA~IV, Theorem~17.12.1',r'\citep[IV, Theorem~17.12.1, pp.~85--86]{CH04-EGAIV4}'),
      (r'EGA~IV, Proposition~4.8.13',r'\citep[IV, Proposition~4.8.13, p.~83]{CH04-EGAIV2}'),
    ]
    for old,new in pairs:s=flexible(s,old,new)
    s=re.sub(r'\((\\citep(?:\[[^]]*\])?\{[^}]*\})\)',r'\1',s)
    assert not re.search(r'(?:SGA|EGA)~[1-6IVX]+,',s)
    return s

A=load('surface_aux_a_second_public_candidate_20261206.tex')
B=load('surface_aux_b_second_public_candidate_20261206.tex')
C=load('surface_cyclic_strictness_second_public_candidate_20261206.tex')
maps={
 'surface-aux-a-section':'subsec:ch04-abelian-fibration-finite-group',
 'surface-aux-a-theorem':'prop:ch04-abelian-fibration-finite-group',
 'surface-aux-b-section':'subsec:ch04-surface-sections-prescribed-field',
 'surface-aux-b-theorem':'prop:ch04-surface-sections-prescribed-field',
 'surface-aux-b-bertini-pair':'lem:ch04-surface-transverse-fiber',
 'surface-cyclic-strictness-section':'subsec:ch04-surface-cyclic-quotients',
 'surface-cyclic-strictness-theorem':'prop:ch04-surface-cyclic-quotients',
}
for old,new in maps.items():A=A.replace(old,new);B=B.replace(old,new);C=C.replace(old,new)
for old,new in [(r'\begin{theorem}',r'\begin{proposition}'),(r'\end{theorem}',r'\end{proposition}'),('Proof of Theorem~','Proof of Proposition~')]:
    A=A.replace(old,new);B=B.replace(old,new);C=C.replace(old,new)

# The root initial proof used the extra projective line only in dimension two.
# The separate proof's cut induction applies unchanged in dimension >=3.
B=B.replace('Adjoin a projective-line factor and cut to a fixed threefold, preserving',
            'Adjoin a projective-line factor when the initial dimension is two,\nthen cut to a fixed threefold, preserving')
B=B.replace(r'\item Pass to \(P\times\mathbf P^1\), choose a very ample bundle, and',
            r'\item If needed, pass to \(P\times\mathbf P^1\); choose a very ample bundle and')
old=r'''Set
\[
W=P\times_k\mathbf P^1_k,\qquad g_W=f\circ\operatorname{pr}_P,
\]
and choose a very ample bundle \(H\) on \(W\).'''
new=r'''If \(d=2\), set
\[
W=P\times_k\mathbf P^1_k,\qquad g_W=f\circ\operatorname{pr}_P.
\]
If \(d\geq3\), set \(W=P\) and \(g_W=f\).
Put \(D=\dim W\geq3\), and choose a very ample bundle \(H\) on \(W\).
In the product case,'''
assert old in B;B=B.replace(old,new)
B=B.replace('The projective-line\nprojection', 'the projective-line\nprojection',1)
B=B.replace(r'\pi_1^{\mathrm{et}}(W_{\bar k})'+'\n'+r' \xrightarrow{\sim}\pi_1^{\mathrm{et}}(P_{\bar k}).'+'\n'+r'\]',
            r'\pi_1^{\mathrm{et}}(W_{\bar k})'+'\n'+r' \xrightarrow{\sim}\pi_1^{\mathrm{et}}(P_{\bar k}).'+'\n'+r'\]'+'\n'+r'For \(W=P\), these identifications are the identity maps.',1)
old=r'''Starting from \(\dim W=d+1\), apply this step \(d-2\) times, fixing
the chosen degrees and sections, to obtain a smooth threefold \(X\).
When \(d=2\), take \(X=W\).'''
new=r'''Starting from \(\dim W=D\), apply this step \(D-3\) times, fixing
the chosen degrees and sections, to obtain a smooth threefold \(X\).
When \(D=3\), take \(X=W\).'''
assert old in B;B=B.replace(old,new)
B=B.replace(r'\(Y_m\hookrightarrow W\to P\)',r'\(Y_m\hookrightarrow W\to P\)')

A=citations(A);B=citations(B);C=citations(C)

A+=r'''
\paragraph{The quotient map from the homotopy sequence.}
There is a second way to obtain the surjection used in
Proposition~\ref{prop:ch04-abelian-fibration-finite-group}.
After extending constants to \(\bar k\), restrict the abelian
fibration to a nonempty open \(U\subset\mathbf P^1_{\bar k}\)
where it is an abelian scheme. The smooth proper homotopy sequence
is exact and split by the section:
\[
\pi_1(P_{\overline\eta})\longrightarrow\pi_1(P_U)
\longrightarrow\pi_1(U)\longrightarrow1
\]
\citep[X, Theorem~1.3 and Corollary~1.4, pp.~262--263]{CH04-SGA1}.
The image of the first map is normal, and the section image together
with it generates the middle group. Since \(P_{\bar k}\) is normal,
restriction of a connected finite etale cover to its dense open
\(P_U\) remains connected. Thus \(\pi_1(P_U)\to\pi_1(P_{\bar k})\)
is surjective. The section subgroup maps trivially: the section
extends over the simply connected projective line. It follows that
\(\pi_1(P_{\overline\eta})\to\pi_1(P_{\bar k})\) is surjective.
The Picard and Artin--Schreier part of the proof then applies unchanged.
No injectivity on the left of the homotopy sequence is used.

'''

B+=r'''
\paragraph{The two-density choice of a smooth fiber.}
The simultaneous cut in
Proposition~\ref{prop:ch04-surface-sections-prescribed-field}
also follows from two separate applications of finite-field Bertini.
This is the method of \citet[\S4.2, Step~4, author pp.~35--36]{CH04surfYuan2021}.
Let \(V\) be the current smooth projective \(r\)-fold. Poonen's
Theorem~1.1 gives ambient smoothness density
\(\delta_V=\zeta_V(r+1)^{-1}>0\)
\citep[author p.~2]{CH04surfPoonen2004}.
Over the smooth proper locus of the fibration, the geometric Betti
numbers of the fibers are constant by smooth proper base change
\citep[XVI, Corollary~2.2]{BCE-SGA4XVI}.
Write \(B\) for their sum. For a closed base point \(s\) with residue
field of size \(Q\), the trace formula and the Weil bounds give
\[
\#V_s(\mathbf F_{Q^a})\leq
\sum_i b_i Q^{ai/2}\leq BQ^{a(r-1)}
\]
\citep[\S1.5 and Theorem~1.6, pp.~275--276]{CH04-DeligneWeilI}.
Consequently
\[
\log\zeta_{V_s}(r)
\leq B\sum_{a\geq1}\frac{Q^{-a}}{a}
=-B\log(1-Q^{-1}).
\]
The density \(\delta_s=\zeta_{V_s}(r)^{-1}\) is therefore at least
\((1-Q^{-1})^B\), which tends to one as the residue degree grows.
The nonempty open subset of the projective line has closed points
of arbitrarily large degree. Choose one for which
\(\delta_V+\delta_s>1\).

Regard \(V_s\) as a smooth \(k\)-scheme in the same projective
embedding as \(V\). Its closed-point norms, and hence its zeta
function in this density formula, agree with those calculated over
\(k(s)\). The two good sets of homogeneous equations thus lie in
one common polynomial space. Inclusion--exclusion gives their
intersection positive lower density at least
\(\delta_V+\delta_s-1\). Suitable equations exist in every
sufficiently large degree. The whole-fiber smoothness and
negative-twist arguments in the proof then give the same cut.

\paragraph{Genus growth from the Euler characteristic.}
On the fixed threefold \(X\), the divisor sequence gives a second
calculation of the geometric genus:
\[
\chi(\mathcal O_{Y_m})
=\chi(\mathcal O_X)-\chi(H_X^{-m})
=\frac{\alpha}{6}m^3+O(m^2).
\]
Here the Hilbert polynomial is valid also at negative integers
\citep[III, Theorem~2.5.3, pp.~109--110]{CH04surfEGAIII}.
Geometric connectedness, \(H^1(\mathcal O_{Y_m})=0\), and Serre
duality give \(p_g(Y_m)=\chi(\mathcal O_{Y_m})-1\).
This agrees with the canonical-section lower bound in the proof.

'''

write('chapters/04_surface_fibration_tools.tex',A.rstrip()+'\n\n'+B)

C+=r'''
\paragraph{A Fermat construction for the existence assertion.}
There is a second construction, with geometric group \(C_5\) when
\(p\ne5\) and \(C_7\) when \(p=5\). Its mechanism is a free diagonal
action on a Fermat surface, followed by one high surface section of
its product with the projective line. The proof has three steps.
\begin{enumerate}
\item Choose the degree prime to the characteristic and check every
nonidentity group element on the coordinate eigenlines.
\item Descend an ample line bundle and use the simply connected
cover and tame trace to identify the group and coherent cohomology.
\item Apply the fixed-field section construction on the product
threefold to impose all canonical and numerical conditions.
\end{enumerate}

\begin{proof}
Put \(r=5\) if \(p\ne5\), and \(r=7\) if \(p=5\). Choose a finite
field \(k\) containing a primitive \(r\)-th root \(\zeta\); one may
take \(k=\mathbf F_{p^f}\), where \(f\) is the multiplicative order
of \(p\) modulo \(r\). The Fermat surface
\[
F_r=\{x_0^r+x_1^r+x_2^r+x_3^r=0\}\subset\mathbf P^3_k
\]
is smooth, since \(p\nmid r\). Let a generator of \(C_r\) act by
\[
[x_0:x_1:x_2:x_3]\longmapsto
[x_0:\zeta x_1:\zeta^2x_2:\zeta^3x_3].
\]
For every \(a\ne0\) modulo \(r\), the residues
\(0,a,2a,3a\) are distinct. Its fixed projective points are therefore
exactly the four coordinate points. None lies on \(F_r\). Thus the
action is free, and the scheme quotient \(Z=F_r/C_r\) exists with
\(F_r\to Z\) a finite etale torsor
\citep[Tag~07S7]{CH04-StacksFreeQuotient}.

The linear action gives \(\mathcal O_{F_r}(1)\) a linearization,
so it descends to an invertible sheaf on \(Z\) by fpqc descent
\citep[Tag~023T]{CH04-StacksFpqcDescent}.
Its descent is ample by finite surjective descent of ampleness
\citep[Tag~0B5V]{CH04-StacksAmpleDescent}.
Smoothness and properness descend along the torsor. Hence \(Z\)
is smooth projective and geometrically integral.

The full ample-section theorem in projective three-space gives
\(\pi_1(F_{r,\bar k})=1\)
\citep[XII, Corollary~3.5, original pp.~152--154]{BCE-SGA2};
the projective space itself has trivial group
\citep[XI, Proposition~1.1]{CH04-SGA1}.
The exact sequence of the connected torsor gives
\(\pi_1(Z_{\bar k})=C_r\).
The hypersurface sequence on \(\mathbf P^3\), together with
\citep[III, Proposition~2.1.12, pp.~98--99]{CH04surfEGAIII}, gives
\(H^1(F_r,\mathcal O_{F_r})=0\). Since \(r\) is invertible, the
normalized trace is a retraction of
\(\mathcal O_Z\to(q_*)\mathcal O_{F_r}\); consequently
\(H^1(Z,\mathcal O_Z)=0\).

Apply Proposition~\ref{prop:ch04-surface-sections-prescribed-field}
to \(Z\times_k\mathbf P^1_k\) with its second projection. This is
already a threefold, so its construction uses one final high surface
section. It preserves the geometric group \(C_r\), and supplies
very ample canonical bundle, vanishing coherent \(H^1\), and all
the stated numerical inequalities over the same \(k\).
\end{proof}

The finite field in these examples may depend on the characteristic
and the construction. The surface reduction theorem itself preserves
each field initially prescribed in its hypotheses.
'''
write('chapters/04_surface_cyclic_quotients.tex',C)

path='chapters/04_surface_reduction.tex';s=(R/path).read_text()
marker=r'\subsection{A simply connected model for the ample-Hodge factor}'
assert s.count(marker)==1
s=s.replace(marker,r'\input{chapters/04_surface_fibration_tools}'+'\n\n'+marker)
start=s.index(r'\par\smallskip\noindent\textbf{The geometric fundamental group is finite and prime to \(p\).}')
end=s.index(r'\par\smallskip\noindent\textbf{A geometric universal cover over the same \(F\).}',start)
s=s[:start]+r'''\par\smallskip\noindent\textbf{The geometric fundamental group.}\enspace
Proposition~\ref{prop:ch04-abelian-fibration-finite-group}, applied
over \(F\), shows that \(G=\pi_1(P_{\overline F})\) is finite abelian
of order \(M\) prime to \(p\). All its hypotheses were just verified;
the proposition does not require the Hodge-bundle assumption.

'''+s[end:]
start=s.index(r'\par\smallskip\noindent\textbf{A complete-intersection surface and its generic curve.}')
end=s.index('The restriction homomorphism',start)
s=s[:start]+r'''\par\smallskip\noindent\textbf{A surface and its generic curve.}\enspace
Apply Proposition~\ref{prop:ch04-surface-sections-prescribed-field}
to \(Q\to\mathbf P^1_F\). It gives a surface \(Y\in\mathcal D(F)\)
over the same field, a smooth projective geometrically connected
generic curve \(C=Y_\eta\), and an injection
\[
H^1(D,\mathcal O_D)\hookrightarrow H^1(C,\mathcal O_C).
\]
The construction also permits all the desired numerical bounds.
'''+s[end:]
write(path,s)

path='chapters/04_standard_conjectures.tex';s=(R/path).read_text()
marker=r'\input{chapters/04_surface_geometric_tate}'
assert s.count(marker)==1
s=s.replace(marker,marker+'\n'+r'\input{chapters/04_surface_cyclic_quotients}')
write(path,s)

path='TOME_references.bib';s=(R/path).read_text()
newbib=r'''
@article{CH04-EGAIV2,
 author={Grothendieck, Alexander and Dieudonn{\'e}, Jean},
 title={{\'E}l{\'e}ments de g{\'e}om{\'e}trie alg{\'e}brique IV: {\'E}tude locale des sch{\'e}mas et des morphismes de sch{\'e}mas, Seconde partie},
 journal={Publications Math{\'e}matiques de l'IH{\'E}S},
 volume={24}, year={1965}, pages={5--231},
 note={verified: supplied primary LaTeX, Proposition 4.8.13 p.83 on finite-type fields of definition and Proposition 5.3.1 p.92 on the degree of the Hilbert polynomial. No scan was substituted for the supplied text.}
}
@article{CH04-DeligneWeilI,
 author={Deligne, Pierre}, title={La conjecture de Weil. I},
 journal={Publications Math{\'e}matiques de l'IH{\'E}S},
 volume={43}, year={1974}, pages={273--307},
 url={https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf},
 note={verified: Section 1.5, p.275, and Theorem 1.6, p.276; exact trace formula and absolute values of the Frobenius eigenvalues. The theorem on p.276 was also visually checked. The fiber estimate uses smooth proper constancy of Betti numbers separately.}
}
@misc{CH04-StacksFreeQuotient,
 author={{The Stacks Project Authors}}, title={Quotients by free finite locally free group actions},
 year={2026}, url={https://stacks.math.columbia.edu/tag/07S7},
 note={verified: Tag 07S7, full statement opened. Applied to the free constant finite group on a projective scheme; the quotient is a scheme and the map is an fppf torsor, etale for this etale group.}
}
@misc{CH04-StacksFpqcDescent,
 author={{The Stacks Project Authors}}, title={Descent of quasi-coherent sheaves},
 year={2026}, url={https://stacks.math.columbia.edu/tag/023T},
 note={verified: Tag 023T, full fpqc descent statement opened. Invertibility is fpqc local; a linearized invertible sheaf along the torsor therefore descends.}
}
@misc{CH04-StacksAmpleDescent,
 author={{The Stacks Project Authors}}, title={Descent of ampleness along a finite surjective morphism},
 year={2026}, url={https://stacks.math.columbia.edu/tag/0B5V},
 note={verified: Tag 0B5V, full statement opened; used with the finite etale quotient of the smooth proper Fermat surface.}
}
'''
for key in re.findall(r'@\w+\{([^,]+),',newbib):assert not re.search(r'@\w+\{'+re.escape(key)+',',s)
s+=newbib
def add_note(key,extra):
    global s
    a=re.search(r'@\w+\{'+re.escape(key)+',',s).start()
    nxt=re.search(r'\n@\w+\{',s[a+1:]);z=a+1+nxt.start() if nxt else len(s)
    b=s[a:z];m=re.search(r'\bnote\s*=\s*\{',b);assert m
    i=m.end();depth=1
    while depth:
        if b[i]=='{':depth+=1
        elif b[i]=='}':depth-=1
        i+=1
    b=b[:i-1]+' '+extra+b[i-1:];s=s[:a]+b+s[z:]
add_note('CH04-SGA1','General surface scopes: V.1.1--1.5, V.1.8 and V.2.3; X.1.3--1.4 pp.262--263; XI.1.1, XI.6.8, XI.6.10--6.11 were opened in the supplied primary LaTeX. Full groups are used, including the characteristic-p component before the Artin--Schreier argument.')
add_note('CH04surfEGAIII','General surface scopes: Proposition 2.1.12 pp.98--99 and Theorem 2.5.3 pp.109--110 were additionally opened in the supplied LaTeX, including validity of the Euler-characteristic polynomial at every integer.')
add_note('CH03-BlochEGAIV31966','Theorem 9.7.7, pp.79--80, was additionally opened for local constructibility of geometric-integrality of finite-presentation fibers.')
add_note('CH04-EGAIV4','Theorem 17.12.1, pp.85--86, was additionally opened for the conormal criterion for relative smoothness along the whole chosen closed fiber.')
write(path,s)

out=R/'records/CH04_GENERAL_SURFACE_SCOPE_INTEGRATION_20261206.json'
out.write_text(json.dumps({
 'completed_utc':datetime.now(timezone.utc).isoformat(),
 'review':'records/reproofs/ch04_root_surface_scope_and_auxiliary_review_20261206.md',
 'changes':changes,'source_candidates_unchanged':True,
 'consolidation':'General statements now precede the special Jacobian-factor proof, which invokes them. Both generic-cover and open homotopy methods are retained; both Poonen methods and both genus methods are retained; both cyclic constructions are printed.',
 'scope_adjustment':'The auxiliary projective-line factor is used only when dimension P=2. The same independently checked induction starts from W=P in higher dimension.',
 'deligne_primary':{'url':'https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf','sha256':'8392b345d4854e6dc55fb42cfc0b616d941935983723627237239a87348f42e5','bytes':3582172,'pages_used':[275,276],'actual_visual_page':276,'raw_source_outside_deliverable':True},
 'not_claimed':['Chapter admission','Master placement','Build or visual acceptance','Whole-tome completeness']
},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(changes),'receipt':str(out),'sha256':sha(out.read_bytes())}))
