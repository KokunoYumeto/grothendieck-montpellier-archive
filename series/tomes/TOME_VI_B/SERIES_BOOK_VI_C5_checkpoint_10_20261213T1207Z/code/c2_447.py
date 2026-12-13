from c2_ch36 import *
D=A/'C2_XV44_CONST_BLIND';via='records/'+D.name
p=B/'chapters/44_constants.tex';mp=B/'TOME.tex'
v=src('XV44_CONST_BLIND','converse.tex')
v=v.replace('pp.~93--95','pp.~93--96').replace('Proposition~1.33, pp.~61--62','Proposition~1.33, pp.~61--62, and Example~1B.7, pp.~89--90')
v=v.replace(r'of groupoid completion with the fundamental groupoid, and',r'of the automorphism groups in the groupoid completion with the fundamental groups, and')
s=p.read_text();main=mp.read_text();k='ce:xv-constant-posets'
s=s.replace(r'\end{enumerate}',r'''\item Even an ordinary equivalence of finite posets may fail
the test. We recover the faces of a sphere by divisibility
and detect a loop by evaluating it on a torus.
\end{enumerate}''',1).replace('shall see this for a degree-two map between finite posets.',r'''shall see this for a degree-two map and even for a map
of degree one between finite models of the circle.''')
assert k not in s
s=s.rstrip()+'\n\n'+v+'\n';ms=numbered(s);assert len(ms)==7 and ms[-1][3]==k
f=r'''An ordinary nerve equivalence can fail to induce a full
functor on constants even for a marking generated over the
ordinary equivalences by finitely many functors between
countable groupoids. In Counterexample~\ref{ce:xv-constant-posets},
p.~\pageref{ce:xv-constant-posets}, two finite posets present
the same circle, but only one supports the required loop
of diagrams of faces.

'''
main=main.replace('% C2 END FINDINGS',f+'% C2 END FINDINGS')
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','SOURCE_TIERS']
iv,ev,pr,mc,ti=t=tables(*names);old=list(map(len,t));assert k not in [x['printed_label']for x in ti]
scope='Counterexample 44.7 (Two posets of height one) ['+k+']'
loc=[('Grothendieck','GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV','Theorem 10.1, 3°(a), Montpellier 157-4 p. 135, edition pp. 74–75 and note 60.','Question being examined and conventions for the shifted test.'),
 ('Quillen','Quillen1973 — Daniel Quillen, Higher algebraic K-theory I','§1, p. 89. Proposition 1 p. 90, formula (4) and Proposition 2 p. 92. Theorem A pp. 93–96.','Face posets and classifying spaces of groups. Use the automorphism groups of the groupoid completion to test the loop, and products to evaluate. Ordinary asphericity supplies the absolute comma axiom.'),
 ('Hatcher','Hatcher2002 — Allen Hatcher, Algebraic Topology','Proposition 1.33 pp. 61–62 and Example 1B.7 pp. 89–90. Theorem 2.27 pp. 128–129, Theorem 2A.1 pp. 166–167, Theorem 4.5 pp. 346–347.','Use the lifting criterion to contract the mapping set to each marked groupoid, simplicial homology on the two-sphere to detect the loop, abelianization on the coefficient groups and Whitehead on CW realizations.')]
for author,key,where,how in loc:
 pr.append(dict(statement=scope,role='uses',names=author,sources=key,locators=where,new_and_whose=how,read='See '+via+'/CONVERSE.md and SOURCE_RECEIPTS.tsv. Full proof comparisons, 11 December 2026. See also C2_XV44_SYN.',checked_by=who+', coherent37 and coordinator',checked_at=now))
 mc.append(dict(label=k,precedent=key,locator=where,method=how,status='Checked at the indicated scope.'))
mc.append(dict(label=k,precedent=who+', preceding run and this continuation.',locator='Chapter 13 ce:rect33-sphere and thm:rect33-zero, project results library 592.381. Chapter 44, 44.2–4.',method='Recover a torus sweep in a category of faces by retaining sections that return to themselves through a localization word. Use different odd primes in the coefficient groupoids and grade the resulting supports.',status='Project precedent and extension compared separately in '+via+'/CONVERSE.md.'))
basis='A finite extension of the marking can obstruct fullness even on an ordinary nerve equivalence. The proof transfers the project torus obstruction of Chapter 13 to categories by a grading on integral first homology modulo two.'
search='Compared the assertion with the text of XV, Chapter 13, project paper 2611.01424 and the searches recorded in records/C2_XVI_OPEN/PRIOR.md. No assertion of priority.'
ti.append(dict(printed_label=k,tier='d',scope=scope,human_inputs_access=' / '.join('a. '+r+' '+j for a,r,j,h in loc),basis=basis,search_record=search))
iv.append(dict(row_id='B-PRINTED-C2-44-7',source='printed statement',source_id=k,kind='counterexample',statement=ms[-1][4].strip(),place='Chapter 44, 44.7',printed_label=k,status='proved',checks=who+', coherent37 and coordinator, '+now+'. '+search,credited_to=who+' with the results at '+', '.join(r+' '+j for a,r,j,h in loc),reason=basis,processing_state='Checked at stated scope.',source_title=ms[-1][2],printed_components=k))
for z,kind,msg in [('CONVERSE.md','targeted proof check','The identity of BX is trivial by the representable test. Every intermediate label in an endomorphism returning to its starting section is a face. Inverse steps in the word traverse the corresponding inequalities in reverse.'),('SECOND.md','targeted proof check','Separate derivation from the assertion and prime divisibility hint. Uses a larger sphere and mesh bound. Author version uses explicit posets and modulo two. See comparison in C2_XVI_OPEN/PRIOR.md.'),('converse_control.py','computation or formal certificate','Reran and confirmed 26 faces, 98 order relations, 48 signed triangles, 1,442 diagrams.'),('../C2_XVI_OPEN/checks.py','computation or formal certificate','Independent cochain evaluation, all 48 coefficients have absolute value one. Reversed loop negates each and the concatenated traversal vanishes. 936 prime support controls.')]:
 ev.append(make(k,via+'/'+z,kind,msg,'coordinator and coherent37'))
print(old,list(map(len,t)))
if '--apply'in sys.argv:
 update(*zip(names,t));p.write_text(s);mp.write_text(main)
 for n,a,l in zip(names,t,old):write(D/('APPLIED_447_'+n+'.tsv'),a[l:])
 add('NEW_FINDINGS.md','### Counterexample 44.7\n\n'+basis)
 add('DECISIVE_STEPS.md','## 44.7. The support test\n\nSee records/C2_XV44_CONST_BLIND/CONVERSE.md, SECOND.md and records/C2_XVI_OPEN/checks.py. Odd denominators distinguish the class of 1 from zero. Allowing an even prime would kill it. The label must return since the shape map hits every object. A torus sweep is nonzero on a single flag and reversing the sweep reverses the sign. The four-point target contracts in the diagram variable to a sphere, so no such sweep extends.')
 insert_scopes(k+'|o|'+basis)
