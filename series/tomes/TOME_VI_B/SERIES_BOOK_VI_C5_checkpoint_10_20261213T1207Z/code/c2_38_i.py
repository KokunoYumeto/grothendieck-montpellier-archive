from c2_ch36 import *
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_TIERS','METHOD_CREDITS']
items=tables(*names);inv,ev,pr,ti,mc=items;orig=[len(x)for x in items]
ixr={x['row_id']:x for x in inv}
c=(B/'chapters/38_cells.tex').read_text();parts=[None]+[m.groups()for m in numbered(c)]
k=lambda i:parts[i][2] if isinstance(i,int)else i
scope=[];findings=[];new=[]
y='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
def check(i,src,body,worker='coordinator',typ='targeted proof check'):
 ev.append(make(k(i),src,typ,body,worker))
def exact(i):
 if isinstance(i,int):return parts[i][0].capitalize()+' 38.'+str(i)+' ('+parts[i][1]+') ['+k(i)+']'
 return 'Chapter 38 ['+i+']'
def credit(i,key,name,loc,why,role='uses'):
 pr.append(dict(statement=exact(i),role=role,names=name,sources=key,locators=loc,new_and_whose=why,read='Primary source. See records/C2_XV, C2_XV_SIZE and C2_XV_ORD and the printed passage.',checked_by=who+', coordinator',checked_at=now))
 mc.append(dict(label=k(i),precedent=key,locator=loc,method=why,status='Primary source, checked at this locus for Chapter 38.'))
 check(i,key.split(' — ')[0],'Comparison with '+name+', '+loc+'. '+why)
def ms(i,loc,why):credit(i,'GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV, edition of 5 November 2010','Grothendieck','Montpellier 157-4, '+loc,why)
def sga(i,loc,why):credit(i,'SGA4IAction — A. Grothendieck and J.-L. Verdier, SGA 4, I','Grothendieck;Verdier',loc,why)
def ai(i,loc,why):
 mc.append(dict(label=k(i),precedent=y,locator=loc,method=why,status='Project work. See Chapter 38 and records/C2_XV.'))
 check(i,loc,why)
def attach(i,reason,rec,level='o'):
 typ,title,label,stmt=parts[i];n='38.'+str(i)
 auth=' / '.join(dict.fromkeys(z['precedent']+' '+z['locator']for z in mc if z['label']==label and z['status'].startswith('Primary')))
 assert auth and not any(z['printed_label']==label for z in ti)
 inv.append(dict(row_id='B-PRINTED-C2-38-'+str(i),source='printed statement',source_id=label,kind=typ,statement=stmt.strip(),place='Chapter 38, '+n,printed_label=label,status='known, cited'if level=='k'else'proved',checks=who+' '+now+'. '+rec,credited_to=auth+'. '+y+'. '+reason,reason=reason,processing_state='Checked at stated scope.',source_title=title,printed_components=label))
 ti.append(dict(printed_label=label,tier='a' if level=='k' else 'd',scope=title,human_inputs_access='a. '+auth,basis=reason,search_record=rec))
 scope.append('|'.join([label,level,reason]))
 if level!='k':findings.append('- '+n+' ['+label+'] '+reason)
 check(i,label,reason+' '+rec)
def closed(n,i,why,more,state,rec,text=None):
 x=ixr['B-%05d'%n if isinstance(n,int)else 'B-IDEA-'+n];assert not x['status']
 where='Montpellier 157-4, scans '+', '.join(map(str,getentry(x)['scans']))if isinstance(n,int)else 'See source comparison in '+rec
 txt=text or parts[i][3].strip()
 assert txt in c
 refs='; '.join([k(i)]+[k(j)for j in more])
 x.update(statement=txt,place='Chapter 38, '+k(i)+', '+where,printed_label=k(i),printed_components=refs,status=state,checks=(x['checks']+' '+who+', coordinator, '+now+'. '+rec+' '+where+'.').strip(),credited_to='Alexander Grothendieck, '+where+'. Individual contributions at '+refs+' in METHOD_CREDITS.tsv. AI comparisons by '+y+'.',reason=why,processing_state='Adjudicated at the printed scope.')
 check(i,x['source_id'],where+'. '+why+' '+refs)
 if state.startswith('false'):check(i,x['source_id'],'See '+refs+'. '+why,typ="refuted, with the refined statement's id")
 new.append(x)
false='false as stated, with the counterexample and the corrected statement'
qual='proved under the hypotheses of the printed statement'
def commit(id):
 d=A/'C2_XV'
 for group in items:
  for z in group: assert set(z)==set(group[0]),z
 print(orig,[len(group)for group in items],len(new))
 if '--apply'in sys.argv:
  update(*zip(names,items))
  insert_scopes('\n'.join(scope))
  for nm,j,v in zip(names,orig,items):
   if len(v)>j:write(d/(id+'_'+nm+'.tsv'),v[j:])
  if new:write(d/(id+'_ADJUDICATIONS.tsv'),new)
  add('NEW_FINDINGS.md','## Chapter 38. '+id+'\n\n'+'\n'.join(findings))
if __name__=='__main__':
 rec='See records/C2_XV_SIZE/DIAGRAM_SOURCES.md and controls_xv_size.out, C2_XV/FIRST.md and C2_XV_SIZE/blind.md.'
 ms(4,'XV pp.16–17 and 73–75, scans 142–143, 199–201','Endpoint filtration and the proposed application to diagrams. The threshold is reduced under the full colimit assumption by '+y+'.')
 sga(4,'I, Definition 9.12 pp.149–150, Lemma 9.21.10 pp.162–163, Theorem 9.22 and Corollary 9.24 pp.175–178','Section category and the historical exponential threshold. Compare the bound on the cardinality of the presenting poset.')
 hen='HenryIndXV — Simon Henry, When does Ind commute with diagram formation?, arXiv:2307.06664v2'
 credit(4,hen,'Henry','§2.2 pp.7–8','Free diagrams are left adjoints to the evaluations. The new partial presentation uses equations only on the jointly epic family from the initial level.','idea')
 p='par:xv-diagram-rank'
 credit(p,hen,'Henry','Proposition 2.1 pp.4–5, Theorem 1.2 pp.2–3','End calculation and converse at matching presentability ranks.')
 credit(p,'PositselskiLimitsXV — Leonid Positselski, Notes on limits of accessible categories, arXiv:2310.16773v3','Positselski','Theorem 6.1 pp.19–20','Comparison for a fixed chain length below the rank. Identity and composition are imposed jointly.')
 sga(p,'I, (9.21.2)–(9.21.4) and Lemma 9.21.9(i) pp.160–163','The discrete shape of size d⁺ disproves the fixed-rank clause without the bound on arrows. The corrected proof imposes the inverse image bound as well.')
 ms('par:xv-diagram-images','XV, p.75, scan 201','Free diagrams detect monicity. Pullback of least images gives coherent transitions without assuming that all monomorphisms are regular.')
 ms(5,'XV pp.17, 44–46, scans 143, 170–172','The proposed original rank and strict generation fail. The example of '+y+' adjoins a point on reaching full support.')
 sga(5,'I, Proposition 7.2(i) p.47, proof pp.49–50','Fullness of restricted Yoneda would realize a transposition by a point-preserving map.')
 check(4,k(4),'Separate derivation of the rank test in C2_XV_SIZE/blind.md. Free diagram count checked by two constructions after source statements.','size38','independent re-proof')
 check(5,k(5),'The new point has a forced value. An arrow from an old singleton cannot land on this fresh point in a colimit of small arrows. The set image need not contain the new point when the source support is proper. Cross-checked with ordinal38.')
 attach(4,'Use an initial-level presentation of each chosen stage. Lifting just its generators gives the reduced rank and the number of indices simultaneously.',rec)
 attach(5,'A new point appears on reaching full support. All objects are accessible individually, but strict generation and the arrow filtration at the starting rank fail.',rec)
 closed(2593,4,'The historical bound follows from SGA 4 I, Corollary 9.24. At the smaller bound, present by partial lists of equations.',[p,5,'par:xv-diagram-images'],qual,rec)
 closed(3299,5,'The proposed filtration need not work at the original starting rank. The point at full support obstructs the colimit of arrows. The enlarged thresholds suffice.',[4,p],false,rec)
 closed(3381,4,'The historical statement at the exponential threshold is Corollary 9.24. The smaller threshold uses all bounded colimits. Images are computed using inverse images of the component subobjects.',[p,'par:xv-diagram-images'],'known, cited',rec,c[c.index('In XV, (3.3)'):c.index('With all the bounded colimits')].strip())
 rec='See records/C2_XV/ORBIT_FIRST.md, SOURCE_RECEIPTS.tsv and check_orbits.out, C2_XV_ORD/ORBIT_BLIND.md and ORBIT_COMPARE.md.'
 ms(7,'XV, Proposition 3.1 (3.7) p.19, scan 145, proof pp.20–22','The earlier commentary XV3-014 challenged the proof. '+y+' now disproves the bound itself by torsor systems. The full-skeleton repair is in prop:xv-hom.')
 sga(7,'I, Definition 9.12 pp.149–150','Initial segments provide the cardinal filtration with the required quantitative bound on the presentations.')
 for i in [7,'par:xv-translations']:
  credit(i,'TodorXV — Stevo Todorčević, Coherent Sequences','Todorčević','I, Definition 2.1 and Lemma 2.2 pp.9–10','Finite fibres and mod-finite compatibility of the maximal weights supply the local classes.')
  credit(i,'BergfalkXV — Jeffrey Bergfalk and Chris Lambie-Hanson, The cohomology of the ordinals I, version 2','Bergfalk;Lambie-Hanson','Theorem 2.4 p.6, Lemma 2.20 p.12','No global function can be finite-to-one on every countable initial segment. Distinct basis labels force this obstruction for the difference of two systems.','idea')
 ai('par:xv-translations','C2_XV_ORD/ORBIT_BLIND.md','The direct function presentation uses subtraction after common comparison and decoding over the binary field.')
 check(7,'XV3-014','The compatible class construction was sealed before reading the torsor proof. The statement and earlier refusal to decide were seen. See ORBIT_COMPARE.md.','ordinal38','independent re-proof')
 check(7,'XV3-014','Finite diamond tests give 224 consistent and 754 inconsistent diagrams. They check translations and the effect of a missing equality. Failure of the global comparison uses uncountability.',typ='targeted proof check')
 check(7,'XV3-014','Correct the threshold by counting actual arrows of a small full skeleton at prop:xv-hom.',typ="refuted, with the refined statement's id")
 attach(7,'Countable systems have compatible origins. Full systems can have arbitrarily many types because a translation between distinct labels would be a global representative.',rec)
 commit('Diagrams and orbits'.replace(' ','_'))
