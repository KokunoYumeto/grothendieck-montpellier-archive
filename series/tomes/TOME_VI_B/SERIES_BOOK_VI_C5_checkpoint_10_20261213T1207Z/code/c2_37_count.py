"""One-time 36.25 and method correction after C2 checkpoint 04."""
from c2_ch36 import *
q=A/'C2_Q_MORE'
z=A/'C2_XIII_EXACT'
f=B/'chapters/36_lifting.tex'; c=f.read_text()
assert 'thm:xiii-countable' not in c
data=lambda name:(z/name).read_text().strip()
addenda=data('parity_credit.tex').replace("in degree zero.","in degree zero. We use the alternating class of the terms\nin the ring group, modulo the class of the regular module.").replace('above.\nThe two','above.\nThe two')
c=c.replace('For the finite limit and colimit convention the omission',r'''We use the reduced class test of Meier, who credits a
discussion with Karol Szumi{\l}o
\cite[answer of 27 September 2016]{MeierXIII}.
For the finite limit and colimit convention the omission''').replace('insertion on p.~27 as requiring arbitrary colimits.',r'''insertion on p.~27 as requiring arbitrary colimits.
See Theorem~\ref{thm:xiii-countable} below.

'''+addenda)
c=c.replace('For the preceding application with these hypotheses we\nrequire retract closure', 'For the preceding application with these hypotheses it\nsuffices to have retract closure')
t=data('countable_checked.tex')
t=r'''\section{Saturation and the size of the colimits}
\label{sec:xiii-shift}

At issue in XIII, pp.~27--29 (scans~034--036), is
whether the weak maps survive taking retracts. The parity
example on p.~\pageref{par:xiii-parity} uses finite limits
and colimits. For the other reading of p.~27 we use the
countable shift of Eilenberg
\cite[II, Example~9.1.4, p.~88 of the chapter text]{WeibelKBook}
with Quillen's relative lifting method
\cite[Lemma~1.5.1, pp.~67--68]{QuillenLinear33}.
Compare the infinite comparison arguments of Cisinski
\cite[\S6.1 and Proposition~6.2, pp.~378--379]{CisinskiSA42}
and R{\u a}dulescu-Banu
\cite[Lemma~7.2.2, p.~83]{RadulescuWk27}.
They compare even and odd subsystems of a tower or sequence
whose composites of length two are trivial. Their tower
axioms include stability of the trivial class. Here existence
alone of the countable sums will do. The model category
convention in \cite[Definition~2.2.2, p.~25, and
Theorem~7.2.4, p.~83]{RadulescuWk27} already includes
retract closure.

\begin{theorem}[Countable sums and strong saturation]
\label{thm:xiii-countable}
In a model category in Quillen's original sense
\cite[Definition~1.1.1, pp.~14--15]{QuillenLinear33},
allowing nonclosed structures, suppose countable
coproducts or countable products exist. Use ordinary
choice. Then \(W\) is precisely the class of maps inverted
by localization. Taking retract closures of the four
classes gives a closed model structure with the same \(W\).
In particular \(C=l(TF),F=r(TC)\) suffice for perfection
in the biexact setting of XIII under either size assumption.
\end{theorem}
\begin{proof}
'''+t[t.index('Here is the argument'):].replace('on each copy.', 'on each copy\nwith the same map on the common source.').replace('since the\nfirst copy is free.', 'since the\ncopy at zero and the tail form their coproduct under\n\\(A\\).')
t=t.replace('We record a relative',r'''Two variations clarify the choices. Instead of factoring
\(d\), choose \(A\to RA\) in \(TC\) with fibrant target.
Extend it along \(d\) by lifting against \(RA\to *\).
Pushing the shift out along this extension gives the
same argument with \(RA\) in place of \(T\).

One can also check the shift by a relative cylinder.
For any \(a:A\to U\) in \(l(F)\) and \(ta=a\),
write \(a=pc\) in \(C,TF\). Choose \(k:U\to Z\) in
\(TC\) with \(Z\) fibrant, and a path \(w:Z\to P\)
with fibration \((d_0,d_1):P\to Z^2\) as above. Lift
\(a\) to obtain \(H:U\to P\) with \(Ha=wka\) and
ends \(k,kt\). As \(Z\) is fibrant, \(d_0\in TF\).
For \(c:A\to V\) take the relative cylinder
\(V\amalg_A V\to I\xrightarrow{q}V\) in \(C,TF\).
Lift its boundary against \(d_0\) with top
\((wkp,Hp)\) and bottom \(kpq\). Composing with
\(d_1\) gives ends \(kp,ktp\). Both endpoint inclusions
are weak by cancellation with \(q\). Hence \(ktp\)
is weak and so is \(t\). Apply this to \(a=d,t=\sigma\).

We record a relative''')
t=t.replace('Finally take retract',data('alternate.tex')+'\n\nFinally take retract').replace('Duality proves the countable product case.',r'''If the exterior equalities hold, \(C'=C,F'=F\),
so even the intersections have stayed fixed. Duality
gives the product case.
\end{proof}''').replace(r'Proposition~\ref{prop:xiii-hom} with saturation, or',r'the homotopy argument in Proposition~\ref{prop:xiii-hom} with saturation, or').replace("Quillen's homotopy theorem directly.","Quillen's homotopy theorem and saturation\n\\cite[Theorem~1.1, pp.~26--29]{QuillenLinear33}.")
t=t.replace('Curien \\cite',r'''Curien \cite''')
t+='\n\n'+data('zero.tex').replace('A retractive object over',r'''In that definition, with \(i:A\to B,\ r:B\to A\),
the identity in WS3 is necessarily \(1_A\). Likewise for
\(g:A_1\to A_2,\ h:A_2\to A_1\) in the proof on p.~84
read \(hg=1_{A_1}\). The idempotent \(gh\) acts on \(A_2\).

A retractive object over''').replace('the parity\nfactorization above','the parity\nfactorization on p.~\\pageref{par:xiii-parity}').replace('Consider finite pointed sets',r'''Apply Meier's cone test
\cite[answer of 27 September 2016]{MeierXIII}, in
its matrix-ring form \cite[II, Example~2.1.2, p.~6]{WeibelKBook},
separately over the points of a finite set.
Consider finite pointed sets''').replace('The split-pair test','For the rest of the section we assume only finite limits\nand colimits in the original axioms. The split-pair test').replace('Lift \\(i\\) against a path','Use Quillen\'s path \\cite[Definition~1.1.4, p.~19]{QuillenLinear33}.\nLift \\(i\\) against a path').replace('C\\cap l(F)\\). Thus we','C\\cap l(F)\\). Thus we')
t+='\n\n'+data('additive.tex').replace('If the category is additive,','In the split-pair criterion of\n\\cite[Definition~7.2.6, p.~83]{RadulescuWk27},\nif the category is additive,')
c=c.replace(r'\section{Open questions on the lifting tests}',t+'\n\n'+r'\section{Open questions on the lifting tests}').replace(r'\item In a category of diagrams',r'''\item On a countable sum over a fixed source, the shift is
a single pushout. Making the shift weak by a path gives
saturation without a retract axiom.
\item In a category of diagrams''')
assert len(numbered(c))==25
n=['INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_TIERS','METHOD_CREDITS']
tab=tables(*n);inv,ev,pr,ti,mc=tab;orig=[len(u)for u in tab]
k='thm:xiii-countable'
for nm,rows in [('CHECK_EVENTS',ev),('PROVENANCE',pr),('METHOD_CREDITS',mc)]:
 for x in read(z/('COUNTABLE_'+nm+'.tsv')):
  rows.append({a:b.replace('par:xiii-countable',k)for a,b in x.items()})
for key,person,loc,detail in [
 ('CisinskiSA42','Denis-Charles Cisinski','§6.1 and Proposition 6.2 pp.378–379','The infinite comparison uses the even and odd subtowers and D6. A single pushout and a lifting class replace the stability assumption here.'),
 ('RadulescuWk27','Andrei Rădulescu-Banu','Definition 2.2.2 p.25, Lemma 7.2.2 and Theorem 7.2.4 p.83','CF6 or F6 in the one-sided version. His Quillen convention includes retract closure.'),
 ('GrothendieckDerivateursXIII','Alexander Grothendieck','Montpellier 157-4, XIII pp.27–29, scans 034–036','The two equalities and the size of colimits. Resolution at the two indicated scopes.')]:
 pr.append(dict(statement='Chapter 36 ['+k+']',role='idea',names=person,sources=key,locators=loc,new_and_whose=detail,read='Primary reading, records/C2_Q_MORE/REVIEW.md',checked_by=who+', coordinator',checked_at=now))
 mc.append(dict(label=k,precedent=key,locator=loc,method=detail,status='Opened and compared.'))
 ev.append(make(k,key,'targeted proof check',loc+'. '+detail))
for label,item,how,msg,worker in [
 (k,k,'independent re-proof','C2_Q_BLIND/ATTEMPT.md sealed before comparison. Shift, extension to a fibrant base, relative cylinder, direct right polar test. Same model, fresh context.','blind37'),
 (k,k,'targeted proof check','C2_XIII/COUNTABLE_REVIEW.md, C2_XIII_EXACT/COUNTABLE_REVIEW.md and C2_Q_MORE/REVIEW.md. Explicit retract before lifting against p. Both proofs of the right polar statement and both descents from the shift agree.','coordinator'),
 ('par:xiii-zero','RadulescuWk27','targeted proof check','WS3 ri=1_A and p.84 hg=1_{A1} by typing. Evaluated over a fibrant replacement, then restricted to sections in the left lifting class.','coordinator'),
 ('par:xiii-parity','MeierXIII','targeted proof check','For R=M₂(k) use classes of finite projectives. Alternating length of the cone modulo [R] is the parity test in degree zero. Earlier text now credits this human method.','coordinator'),
 ('par:xiii-additive','par:xiii-additive','targeted proof check','The endomorphism 1-ir factors through the kernel, yielding the block inverse, and the inclusion of the complement is obtained by pushout.','coordinator'),
 ('par:xiii-pointed','par:xiii-pointed','targeted proof check','Checked sums over each nonbasepoint, collapsed fibres and both lift tests. Forgetting gives the pointed set after localization by the weak zero idempotents.','coordinator')]:
 ev.append(make(label,item,how,msg,worker))
for row in inv:
 if row['row_id'] in ('B-02571','B-03177'):
  msg='Adjacent assertion XIII p.29 separated from closed exactness. With only the exterior polar equalities the parity failure and countable remedy have different scopes.'
  row['checks']+=' '+msg;row['printed_components']+=' '+k
  ev.append(make(k,row['source_id'],'targeted proof check',msg))
ty,title,label,stmt=numbered(c)[-1].groups();assert label==k
why='The shift is weak by a path and in C by one pushout. Its pushout across an extension recovers the original map. No tower stability is assumed.'
rec='C2_XIII_EXACT/COUNTABLE_REVIEW.md, C2_Q_BLIND/ATTEMPT.md and C2_Q_MORE/REVIEW.md. The earlier tower and split-pair statements have different hypotheses. Search described there.'
authors=' / '.join(x['precedent']+' '+x['locator'] for x in mc if x['label']==k)
inv.append(dict(row_id='B-PRINTED-C2-36-25',source='printed statement',source_id=k,kind=ty,statement=stmt.strip(),place='Chapter 36, 36.25',printed_label=k,status='proved',checks=who+' '+now+'. '+rec,credited_to=authors+'. GPT-6 Astra (OpenAI), ChatGPT Pro mode. '+why,reason=why,processing_state='Checked at printed scope.',source_title=title,printed_components=k))
ti.append(dict(printed_label=k,tier='d',scope=title,human_inputs_access='a. '+authors,basis=why,search_record=rec))
x=read(z/'COUNTABLE_SOURCE_RECEIPTS.tsv')
p=Path('reading/Q37/rb.pdf')
x.append(dict(key='RadulescuWk27',source='https://arxiv.org/pdf/math/0610009v4',format='PDF',sha256=digest(p),byte_count=p.stat().st_size,pdf_pages=len(Path('reading/Q37/rb.txt').read_text().split('\f'))-1,pages_or_locus='Definition 2.2.2 p.25, Lemma 7.2.2, Theorem 7.2.4 and Definition 7.2.6 p.83, Theorem 7.2.7 p.84.'))
write(q/'SOURCE_RECEIPTS.tsv',x)
(q/'shift.tex').write_text(t+'\n')
print(orig,[len(y)for y in tab],len(numbered(c)))
if '--apply'in sys.argv:
 f.write_text(c)
 p=B/'TOME.tex';tex=p.read_text().replace('The graph example separates the path conventions',r'''The finite test specializes Meier's cone obstruction.
Countable sums or products suffice for saturation even in
Quillen's nonclosed convention (p.~\pageref{thm:xiii-countable}).
Testing the zero object works over fibrant bases
(p.~\pageref{par:xiii-zero}). A single base suffices
in the additive case but can fail for pointed categories
(pp.~\pageref{par:xiii-additive}, \pageref{par:xiii-pointed}).
The graph example separates the path conventions''')
 p.write_text(tex)
 update(*zip(n,tab))
 insert_scopes(k+'|r|'+why)
 for nm,i,v in zip(n,orig,tab): write(q/('INSERTED_'+nm+'.tsv'),v[i:])
 add('TOME_references.bib',data('countable.bib')+'\n'+data('precedent.bib'))
 add('NEW_FINDINGS.md','## Chapter 36, supplement on retracts\n\n- 36.25 ['+k+'] '+why+' The proper finite example uses Meier’s test. The zero-object check suffices on fibrant bases. It suffices over zero in additive categories, and can fail for pointed categories.')
