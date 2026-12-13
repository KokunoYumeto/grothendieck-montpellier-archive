from c2_source48 import *
A=B/'records';D=A/'C2_F14_NEXT';K=A/'C2_RANK2_X';P=B/'chapters'
reg=['INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_TIERS','METHOD_CREDITS']
tables0=tables(*reg)
inv,ev,pr,ti,mc=tables0
assert len(ev)==8883
sizes=[len(x)for x in tables0]
F='E:POLES:F.14'
idx={x['source_id']:x for x in inv}
x=idx[F];lead=idx['prop:sa47-kernel']
def event(label,how,body,source=F,worker='coordinator'):
 ev.append(make(label,source,how,body,worker))
projs='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
current='2026-12-11'
check='targeted proof check';cpu='computation or formal certificate'
def tex(d,name):return (d/(name+'.tex')).read_text().strip()
def change(path,mark,stuff):
 value=files.get(path,path.read_text());assert value.count(mark)==1,mark
 files[path]=value.replace(mark,stuff)
files={}
g=tex(D,'delayed').replace('If detection always stabilizes on a finite spectrum','If detection stabilizes on every finite spectrum')
g=g.replace(r'Keep \(H,X,N,K_i,u_i\)',r'''We return to the question of Hovey and Palmieri
\cite[Conjecture~9.1 and Proposition~9.2, pp.~20--21]{HPpof}.
The proposal to detect arbitrary delay on one spectrum
by repeating a finite extension comes from the analysis of
11~December 2026 by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Keep \(H,X,N,K_i,u_i\)''')
g=g.replace(r'Right exactness gives \(\lim^1 D_i(F)=0\).',r'''Here we also use the sequence shifted by one degree.
To see that \(\lim^1 D_i(F)=0\), lift a sequence term by
term to \(N(C_{i,d}\wedge F)\), solve the equation for one
minus the shift there, and take images.''')
g+='\n\n'+tex(D,'delayed2').replace('since\nthe coset misses','since\nthe coset misses')+'\n\n'+tex(D,'closed_gate')
g+=r'''

For a comparison of the two lifting conditions, take the
inclusion of the direct sum of countably many copies of
\(\mathbb F_p\), discrete, into their product. On the target
use projections to the first \(i\) entries, on the source
the identity at each stage. The kernels of the resulting
surjections are the tails of the direct sum. The constant
sequence of ones in the product lifts at every finite
stage but has no lift to the direct sum. Equivalently,
choosing the finite initial segments as lifts gives, up
to sign, one basis vector at a time as their successive
differences. A solution of the shift equation in the tails
would force the first term to have infinitely many nonzero
coordinates. With the full product as source instead, one
can solve that equation by coordinatewise summation,
since the tails make each sum finite. This comparison uses
only abelian groups. It does not realize these towers by
the finite spectra of the question.
'''
ch=P/'stable_detection.tex'
target=r'\section{Open question on spectra}'
change(ch,target,g+'\n'+target)
change(ch,'in one of the groups.\n'+r'\end{enumerate}',r'''in one of the groups.
\item At a fixed depth, detecting all surviving classes at
a finite stage would allow repeated extension to a cellular
telescope. Failure to extend reduces the question to the
first derived limit in \S\ref{par:f14-closed-gate}.
\end{enumerate}''')
change(ch,'is control of the images in the\ntower for '+r'\(Z\) at cardinality \(\mathfrak c\).',r'''is control of the images in the
tower for \(Z\) at cardinality \(\mathfrak c\). More precisely,
it suffices to show that the coordinate kernels of
\S\ref{par:f14-closed-gate} have zero first derived limit,
at depth one alone. The finite-coordinate lifts exist.
Their compatibility in the inverse limit is the unresolved step.''')
sl='prop:f14-delayed cor:f14-nonclosed par:f14-closed-gate'.split()
for r in read(D/'CHECK_EVENTS.tsv'):
 if r['statement_id'] in sl:ev.append(r)
for r in read(D/'PROVENANCE.tsv'):
 if r['statement'] in sl:
  k=r['statement'];r.update(statement='Finite probes ['+k+']',sources='HPpof',names='Mark Hovey; John H. Palmieri',checked_by=who+', coordinator after checking the cited comparison and the separate proof review',checked_at=now)
  pr.append(r)
for r in read(D/'METHOD_CREDITS.tsv'):
 if r['label'] in sl:
  r['status']='Project method. '+r['precedent']+'. See records/C2_F14_NEXT/SOURCES.md and GATE.md.'
  r['precedent']='SERIES_BOOK_VI'if r['label']==sl[0]else'SERIES_BOOK_VI_C2'
  mc.append(r)
event(sl[0],'independent re-proof','Same model. The sealed finite-probe argument precedes access to the proof. It uses eventual vanishing on B and kills d ghosts on the telescope. The alternate 2d phantom argument reduces to the earlier uniform bound. See records/C2_F14_BLIND/attempt.md and comparison.md.',worker='blind31')
event(sl[0],check,'Filtration of cofibres of iterated smash of the augmentation is by free H-modules. Termination starts at a nonzero map from a finite probe. Stabilization is needed at each enlarged probe, not just the starting one. The shift equation descends by choosing individual lifts. Explicitly distinguished stabilization at all probes.')
event(sl[1],check,'If the orthogonal object is p-inverted then the smash-kernel hypothesis forces zero. Its nonzero Moore test survives restriction by a chosen universal ghost whenever it survives any ghost at all, preserving the Moore factor. The failed extension coset in N(B) meets each D_i. Multiplication by p^d factors through a single fixed stage, which suffices on the whole tail. A nonzero element of order p in each open subgroup yields a closed product.')
event(sl[2],check,'Each source projection is surjective since every class modulo D_i comes from N(A). Attainment of finitely many coordinates follows from attainment of their maximum. The middle tower is surjective. This identifies closure modulo image with the cokernel of one minus shift on kernels and reduces the test to countable-source nullifications by cor:pof-count. No surjectivity of the kernel tower follows.')
event(sl[2],cpu,'Checked 134 first-disagreement pairs and 18 support controls over three fields. The comparison between discrete sums and products exhibits exactly the missing compatibility. See code/c2_f14_controls.py and records/C2_F14_NEXT/controls.json.')
notes=[];orig=[]
def printed(m,n,summary,why,author,search,level='o'):
 typ,title,label,statement=m.groups()
 inv.append(dict(row_id='B-PRINTED-C2-'+n.replace('.','-'),source='printed statement',source_id=label,kind=typ,statement=statement.strip(),place='Chapter '+n.split('.')[0]+', '+n,printed_label=label,status='proved',checks=who+' '+now+'. '+search,credited_to=author,reason=why,processing_state='Mathematical check at stated scope. See separate build records.',source_title=title,printed_components=label))
 ti.append(dict(printed_label=label,tier='d',scope=title,human_inputs_access='a. '+author,basis=why,search_record=search))
 orig.append('|'.join([label,level,summary]))
 notes.append('- '+n+' ['+label+'] '+summary+' '+why)
mm=numbered(g);assert [m[3] for m in mm]==sl[:2]
for i,m in enumerate(mm):
 printed(m,'29.'+str(23+i),['At every depth a nonzero obstruction has a finite probe on which no finite stage detects all strings.','A nonzero obstruction induces a nonclosed image on complete finite-probe quotients with a Moore factor.'][i],['Repeated extension along finite cofibres would produce a cellular telescope with a nonzero map to the orthogonal object.','Finite lifts of one coset need not give a lift through the intersection. The target contains a closed product of countably many prime fields.'][i],'Hovey and Palmieri, Conjecture 9.1 and Proposition 9.2, pp.20–21, question. Extension proposal by fibre49, SERIES_BOOK_VI. Argument by orbits_reader and coordinator, SERIES_BOOK_VI_C2. '+projs+'.','See records/C2_F14_NEXT/SOURCES.md, GATE.md, CHECK_EVENTS.tsv, DECISIVE_STEPS.md and C2_F14_BLIND/comparison.md.')
x['place']+=' and 29.23–24, par:f14-closed-gate'
x['printed_components']+='; '+'; '.join(sl)
x['checks']+=' '+who+', orbits_reader, blind31 and coordinator, '+now+'. See records/C2_F14_NEXT and C2_F14_BLIND.'
x['credited_to']+=' '+projs+', fibre49 of SERIES_BOOK_VI, closing proposal line 811, and SERIES_BOOK_VI_C2, orbits_reader, completion and kernel argument.'
x['reason']+=' At depth one it suffices and is necessary that lim¹ of all the specified kernel sequences vanish for finite Moore-factor probes on countable-source nullifications. No such general vanishing has been shown.'
change(B/'TOME.tex',r'p.~\pageref{thm:f14-analytic}).',r'''p.~\pageref{thm:f14-analytic}).
There would also be a map of finite spectra inducing a
nonclosed image on complete quotients
(\ref{cor:f14-nonclosed}, p.~\pageref{cor:f14-nonclosed}).
The equality reduces to the first derived limits of the
coordinate kernels at depth one
(p.~\pageref{par:f14-closed-gate}).''')
roots=tex(K,'roots').replace(r'Write \(L_pF\)',r'''\label{par:sa47-roots}
Write \(L_pF\)''').replace('A retraction would preserve this subgroup.','A retraction would preserve this subgroup, contradicting\ninjectivity of multiplication by '+r'\(p\).').replace('of infinite rank. In fact','of infinite rank. In fact')
roots=roots.replace('Thus one can extend bases successively.',r'''Each grid has finite rectangular
subgraphs with arbitrarily large first Betti number.
Thus one can extend bases successively and obtain the
claimed infinite rank.''')
roots=roots.replace('For free\n'+r'\(F\) the map preserves homology with',r'''For free
\(F\) the homomorphism \(F\to L_pF\) preserves homology with''')
name='par:sa47-roots'
dest=r'\begin{proposition}[From a rank-two space to every ambient rank]'
change(P/'32_cocones.tex',dest,roots+'\n\n'+dest)
bib=B/'TOME_references.bib'
files[bib]=bib.read_text().rstrip()+'\n\n'+(K/'extra.bib').read_text()
change(B/'TOME.tex',r'(\ref{prop:sa47-kernel}, p.~\pageref{prop:sa47-kernel}).',r'''(\ref{prop:sa47-kernel}, p.~\pageref{prop:sa47-kernel}).
Adjoining unique roots to the free kernel of a lattice
construction fails on second homology of the cover
(p.~\pageref{par:sa47-roots}).''')
readings=[]
for key,hum,source,loc,meth in [
 ('BaumslagRoots1960','Gilbert Baumslag','5911-11511_2006_Article_BF02546390.pdf','Corollary 35.7 and Theorem 36.1 p.284, Lemma 37.1 and Theorems 37.2–37.3 pp.289–292','A divisible torsion summand in the abelianization persists under passage to a retract. The computed group is Baumslag’s, the application is to the cover.'),
 ('BastardasCasacuberta2001','Gemma Bastardas and Carles Casacuberta','basc.pdf','Author version, §1 pp.4–5 and Theorem 5.4 p.18','Fibrewise localization and homology after inverting p motivate the test. Preserving this localized homology need not kill second homology with coefficients of characteristic p.'),
 ('Hatcher2002','Allen Hatcher','','Propositions 1A.1–1A.2 pp.84–85','Use a spanning tree of a subgraph and extend the tree through the ambient graph to see a free factor.')]:
 if source:
  p=Path('reading/RANK2')/source
  url=next(u for u in re.findall(r'url=\{([^}]+)\}',(K/'extra.bib').read_text())if source in u)
  readings.append(dict(key=key,source=url,format='PDF',sha256=digest(p),byte_count=p.stat().st_size,pdf_pages=int(re.search(rb'Pages:\s+(\d+)',subprocess.check_output(['pdfinfo',p]))[1]),pages_or_locus=loc))
 mc.append(dict(label=name,precedent=key,locator=loc,method=meth,status='Read and checked for this application. See records/C2_RANK2_X/REVIEW.md.'))
 pr.append(dict(statement='Cover group ['+name+']',role='idea' if key=='BastardasCasacuberta2001'else 'uses',names=hum,sources=key,locators=loc,new_and_whose=meth,read='Checked December 2026 in the primary text named in C2_RANK2_X/REVIEW.md.',checked_by=who+', coordinator and blind31',checked_at=now))
write(K/'SOURCE_RECEIPTS.tsv',readings)
assert readings[0]['byte_count']==3799989 and readings[1]['byte_count']==185338
event(name,check,'A free group kernel is preserved in the lattice colimit before localization, since in diagonal bases one subdivided grid includes as a subgraph of the other. A maximal tree can be extended. Baumslag’s Theorem 37.3 precludes the proposed replacement by the universally uniquely p-divisible group. A retract, not just a quotient, is required. No nonexistence of the space follows.',source='prop:sa47-kernel',worker='blind31')
event(name,check,'The coefficient sequence gives injectivity on integral H1 from vanishing of mod p H2, and surjectivity from mod p H1. Applied to a possible retraction, the image of the Prüfer subgroup contradicts the first condition. The homology isomorphism in the cited localization comparison has the other coefficient ring. This removes only that attempted construction.',source='prop:sa47-kernel')
event(name,cpu,'Replayed 108 Smith tests and 625 grid tests in C2_RANK2_X. An independent 216 exponent checks by counting allowed deepest-root images are in C2_F14_NEXT/controls.json. Survival at the infinite stage uses the cited theorem.',source='prop:sa47-kernel')
lead['printed_components']+='; '+name
lead['checks']+=' '+who+' '+now+'. C2_RANK2_X. Free root obstruction to the proposed realization by lattices. The existence question remains open.'
change(B/'code/c2_sync.py',"B/'records/C2_LATE'):","B/'records/C2_LATE',B/'records/C2_RANK2_X',B/'records/C2_F14_NEXT',B/'records/C2_R26_28',B/'records/C2_R26_28/R29'):")
print(sizes,[len(y)for y in tables0],len(orig))
if '--apply' in sys.argv:
 for p,v in files.items():p.write_text(v)
 update(*zip(reg,tables0))
 insert_scopes('\n'.join(orig))
 for name0,v,n0 in zip(reg,tables0,sizes):
  write(D/('INSERTED_'+name0+'.tsv'),v[n0:])
 add('NEW_FINDINGS.md','## Orthogonal targets and the proposed rank-two cover\n\n'+'\n'.join(notes)+'\n\nThe first derived limit of kernels for depth one at par:f14-closed-gate is the remaining obstruction. The rank-two construction at par:sa47-roots is excluded by the abelianization theorem of Baumslag. The question about the existence of the space remains open.')
 add('DECISIVE_STEPS.md',(D/'DECISIVE_STEPS.md').read_text().split('## Brown')[0]+'\n\nAt par:sa47-roots the decisive test is the injectivity of p on integral first homology forced by vanishing of mod p second homology. The primitive-generator control has trivial torsion. See records/C2_RANK2_X and code/c2_f14_controls.py.')
 add('NOTATION.md',r'''## Chapter 29, late detection and Chapter 32, roots

For fixed depth d, \(D_i(F)\) is the kernel at the ith finite test, \(S_d(F)\) their intersection, \(Q_d(F)\) the quotient by that intersection and \(L_i(b)\) the kernel on the two ith quotients. In the group calculation \(L_pF\) inverts the single prime p. This uses the convention of unique p-th roots. In the notation of Bastardas and Casacuberta the set of retained primes is the complement of \(\{p\}\).''')
