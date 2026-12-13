from c2_ch36 import *
D=A/'C2_XVI_OPEN'
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS','HIS_PASSAGES']
iv,ev,pr,mc,fl,ti,h=t=tables(*names)
old=list(map(len,t))
ix={x['row_id']:x for x in iv}
main=B/'TOME.tex';path=B/'chapters/45_descent.tex';p44=B/'chapters/44_constants.tex'
bib=B/'TOME_references.bib';cc=p44.read_text();m=main.read_text()
intro=r'''\chapter{What the axioms of XVI determine}
\label{chap:xvi-descent}

Can a condition on descent distinguish ordinary equivalences
from the other choices of a weak localizer? The title page
of XVI proposes such a condition. To find out what work
remains for it, we must first put the earlier tests in their
new order.

\begin{enumerate}
\item The component and fibre conditions together already
select the ordinary equivalences. We check which version
of the fibre condition suffices.
\item Passing to the point brings out a distinction
between adjoining a summand and detecting the weak
arrows of a sum one by one.
\item For the gluing and fibration conditions the
comparison of an individual square must be distinguished
from the stability of a class of squares.
\end{enumerate}

'''
op=src('XVI_OPEN','opening.tex')
op=op.replace('His conclusion is maximality',r'''\hispassage{xvi-largest}
His conclusion is maximality''').replace('These two tests already determine',r'''Among weak localizers these two tests already determine''')
op=op.replace('Cisinski\'s minimum theorem',r'''We use Grothendieck's comparison by strict fibres
\cite[Theorem~6.1 and Lemma~6.2, pp.~44--45]{GrothendieckDerivateursXVI}
together with the lower bound, as in the commentary on
XVI, \S6, by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Cisinski's minimum theorem''')
op=op.replace(r'The upper list',r'The upper list')
su=src('XVI_SUMS','sums.tex').replace('In the forward direction',r'''The first Proposition~2.4 on scan~278 becomes
Proposition~2.1 in the edition, leaving the number
2.4 for the assertion on scan~280.
In the forward direction''').replace('The reference beside Lemma',r'''The reference on scan~291 to the adjunction lemma
means Lemma~2.6, as on p.~9 of the edition.
The reference beside Lemma''')
body=intro+op+'\n\n'+su+'\n'
h.append(dict(id='xvi-largest',cote='157-4',page_file='157-4_scan361.tex',first_line='14',last_line='14',why='What is asserted at the end of the argument on XVI, p. 85. Compared with the photograph and the 2019 edition.',commentary='The corollary asserts maximality. The result on the minimum class now turns that conclusion into uniqueness.'))
dec=[]
for folder in ('XVI_OPEN','XVI_SUMS'):
 folder=A/('C2_'+folder)
 for n,a in zip(names[:5],t):
  for x in read(folder/(n+'_candidate.tsv')):
   if n=='INVENTORY':
    y=ix[x['row_id']]
    assert not y['status'] and x['source_id']==y['source_id']
    y.update(x)
    k=y['printed_label']
    if k!='not printed':
     assert r'\label{'+k+'}' in body,k
     w=body[body.index(r'\label{'+k+'}'):]
     w=w[w.index('}')+1:].strip().split(r'\paragraph{')[0].strip()
     y['statement']=w
    y['checks']+=' Comparison in records/C2_XVI_OPEN/COORDINATOR.md. '+who+', '+now+'.'
    dec.append(y)
   else:
    if n=='PROVENANCE':
     x['names']=x['names'].split()[-1];x['checked_by']+=' and coordinator, '+who
    if n=='CHECK_EVENTS':x['type']='targeted proof check' if 'targeted' in x['type'] else x['type']
    if n=='READING_FLAGS'and x in a:continue
    a.append(x)
for k,r0,msg in [('par:xvi-descent','OPEN','Apply the fibre test only to the minimum. The inclusion is sufficient at each point. Totality fails on the empty category. The upper list has an unresolved deletion. The argument makes no use of its contents.'),('par:xvi-direction','OPEN','Coslice rather than slice by the terminal endpoint of the interval. The identity on Hom sets for opposition passed all 576 pairs. The adjunction uses left extension in the covariant convention, with evaluation conservative.'),('par:xvi-leaves','OPEN','Match P 30–31 and the call to the note at the preceding P 23. No personal or cancelled text quoted and no mathematical claim drawn from the deleted spelling.'),('par:xvi-sum-readings','SUMS','Use the map out of the initial object to test the operation of adjoining X. On a summand the marked map need not be detected by that one operation. The reference on 291 becomes 2.6.'),('par:xvi-points','SUMS','A marked map from the initial object reaches only the initial object by the first hypothesis. The map preceding it is then forced by strictness. No circular invocation of Corollary 2.12.')]:
 ev.append(make(k,'records/C2_XVI_'+r0+'/COMPARISON.md','targeted proof check',msg))
findings=r'''The cover of XVI asks what descent could add to the tests
for components and fibrations. The two specified conditions
in Corollary~6.3 of XVI already select the ordinary
equivalences, by the minimum theorem of Cisinski
\cite[Theorem~6.1.18, p.~242]{Cisinski2006}.
Section~\ref{sec:xvi-open} compares the two lists and the
earlier numbering. No specification of descent is needed
for this implication.

'''
extra=src('XV44_CONST_BLIND','retracts.tex').replace('Theorem~', 'Theorem~',1)
extra=extra.replace('In the second proof replace',r'''The following extension of the second proof is due to
GPT-6 Astra (OpenAI), ChatGPT Pro mode, in this volume.
Replace''')
k='par:xv-constant-retracts'
for person,key,loc,verb in [('Hatcher','Hatcher2002','Theorem 4.5 pp. 346–347.','Whitehead for each component of a CW realization gives inverses up to homotopy. These preserve left invertibility of labels.'),('Quillen','Quillen1973','Formula (4) and Proposition 2 p. 92.','Natural transformations of the inclusions give the necessary homotopies.')]:
 pr.append(dict(statement='Extension of 44.4 to split maps ['+k+']',role='uses',names=person,sources=key,locators=loc,new_and_whose=verb,read='Read at the given passage and proof. See records/C2_XV44_CONST_BLIND/SOURCE_RECEIPTS.tsv.',checked_by=who+', coherent37 and coordinator',checked_at=now))
 mc.append(dict(label=k,precedent=person+' — '+key,locator=loc,method=verb,status='Applied with CW realizations.'))
ev.append(make(k,'records/C2_XV44_CONST_BLIND/RETRACTS.md','targeted proof check','Loss of a left inverse is permanent under postcomposition. The inclusion at z is split by projection. The previously established comparison is natural in shape, no functorial choice of a point in Y needed.'))
u=next(x for x in ti if x['printed_label']=='thm:xv-constant-labels')
u['human_inputs_access']+=' / a. Hatcher2002 Theorem 4.5 pp. 346–347 and Quillen1973 formula (4) and Proposition 2 p. 92 for the extension by split maps.'
u['basis']+=' A fixed nonempty space of the indicated form dominated by none of the ends suffices.'
v=r'\section{Which fibration axiom gives local constancy?}'
assert cc.count(v)==1 and k not in cc and len(dec)==21
cc=cc.replace(v,extra+'\n\n'+v)
k0=r'\input{chapters/44_constants}'
assert m.count(k0)==1 and not path.exists()
m=m.replace(k0,k0+'\n'+r'\input{chapters/45_descent}').replace('% C2 END FINDINGS',findings+'% C2 END FINDINGS')
for a in t:assert all(set(x)==set(a[0])for x in a)
print(old,list(map(len,t)),Counter(x['status']for x in dec))
if '--apply'in sys.argv:
 update(*zip(names,t))
 for n,a,l in zip(names,t,old):
  if len(a)>l:write(D/('APPLIED_'+n+'.tsv'),a[l:])
 write(D/'DECISIONS.tsv',dec)
 path.write_text(body);main.write_text(m);p44.write_text(cc)
 bib.write_text(bib.read_text().rstrip()+'\n\n'+src('XVI_OPEN','sources.bib')+'\n')
 add('NEW_FINDINGS.md','## The two lists in XVI\n\nThe pair of specified tests in Corollary 6.3 leaves a single choice, by the previously printed fibre criterion and the lower bound of Cisinski. See sec:xvi-open. The common retract obstruction also gives an extension of 44.4 at par:xv-constant-retracts.')
 add('DECISIVE_STEPS.md','## XVI. The test at a point\n\nSee records/C2_XVI_OPEN/DECISIVE.md and the rerun in that directory. Compare the empty-source map with the terminal vertex inclusion in the interval. For the initial object argument see records/C2_XVI_SUMS/COMPARISON.md. The retraction extension to 44.4 uses the split label check in records/C2_XV44_CONST_BLIND/RETRACTS.md.')
