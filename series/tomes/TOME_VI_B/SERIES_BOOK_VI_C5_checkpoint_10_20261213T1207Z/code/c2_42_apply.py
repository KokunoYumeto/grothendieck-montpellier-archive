from c2_ch36 import *
D=A/'C2_XV42';d=A/'C2_XV41';I=A/'C2_XV42_INV';P=A/'C2_XV42_PROPER'
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS']
inv,ev,pr,mc,fl,ti=items=tables(*names);lens=list(map(len,items))
assert lens==[6392,10160,2210,666,211,1663],lens
ix={x['row_id']:x for x in inv}
c=(B/'chapters/41_intrinsic.tex').read_text()
s=(B/'chapters/42_presheaves.tex').read_text()
c9=numbered(c)[-1];e42=numbered(s);assert len(e42)==6
sc=[];find=[];ad=[]
lab=c9[3];title='Corollary 41.9 ('+c9[2]+') ['+lab+']'
F=read(d/'SOURCE_RECEIPTS.tsv')
for k,url,typ,h,by,pn,loc in [('JoyalCoverXV','https://ncatlab.org/joyalscatlab/show/Factorisation+systems#example_18','HTML','8601cdea331a627f9532a0c2169a8a6b6c8f26477325696ca36b6e31c855d04e',1149364,'','Connected functors and coverings of groupoids and categories, HTML anchors example_17 and example_18. Revision by Dmitri Pavlov, 20 November 2020.'),('TanakaPo35','https://www.math.okayama-u.ac.jp/mjou/mjou55/_04_tanaka.pdf','PDF','4ce57925d31c61aceb650d1a409978bbda3757242a4477ad772d6ff37ece0aa3',204919,22,'Notation 1.1(3) p.97, Definitions 2.7–2.8 and Lemma 2.9 p.99, Proposition 2.18 p.101, Lemma 3.11 p.105.')]:
 path=Path('reading/XV41/'+('JCat.html' if typ=='HTML'else'tanaka.pdf'))
 assert digest(path)==h and by==path.stat().st_size
 F.append(dict(key=k,source=url,format=typ,sha256=h,byte_count=by,pdf_pages=pn,pages_or_locus=loc))
for author,ref,loc,body,role in [
 ('Grothendieck','GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV','Montpellier 157-4, ms. pp.76–77, 85, scans 202–203 and 211','Distinguish the historical inclusion for the alternative class from equality as a left class.','completes'),
 ('Tanaka','TanakaPo35 — Kohei Tanaka, A model structure on the category of small categories for coverings',F[-1]['pages_or_locus'],'Endpoint and unique lifting conditions. We impose uniqueness with the two fold maps.','idea'),
 ("Joyal's CatLab","JoyalCoverXV — Joyal's CatLab, Factorisation systems",F[-2]['pages_or_locus'],'The characterization of the left class is stated there. The finite singleton generator and the application to the alternative reading of XV use ordinary lifting.','uses'),
 ('Hovey','Hovey1999 — Mark Hovey, Model categories','Theorem 2.1.14 and Corollary 2.1.15 pp.32–33','For a class closed under retracts and cellular operations, inclusion conversely gives equality.','uses'),
 ('Kelly','Kelly1982Enriched — G. M. Kelly, Basic concepts of enriched category theory','Theorem 4.67 and §4.7, pp.70 and 73–75, via Proposition on the two factors of a functor','Use components of the comma groupoid as a single detecting section in the opposite variance.','idea')]:
 pr.append(dict(statement=title,role=role,names=author,sources=ref,locators=loc,new_and_whose=body+' Applied to XV by '+who+', coherent37 and coordinator.',read='Read at the cited place. See C2_XV41/CONTAINMENT.md, SOURCE_RECEIPTS.tsv and the earlier entry for the two factors.',checked_by=who+', coherent37 and coordinator',checked_at=now))
 mc.append(dict(label=lab,precedent=ref,locator=loc,method=body,status='Checked.'))
 ev.append(make(lab,ref.split(' — ')[0],'targeted proof check',loc+' '+body,'coherent37 and coordinator'))
ev.append(make(lab,'C2_XV41/WEAK_CONTAINMENT.md','targeted proof check','The canonical identity section at a comma groupoid forces all components to coincide by transport. Fullness and essential surjectivity suffice. A nontrivial group mapping to the point disproves faithfulness.','coordinator after reviewer suggestion'))
ev.append(make(lab,'C2_XV41/cover_controls.py','computation or formal certificate','60 cyclic tests including 14 nonfaithful positive examples. 60 component maps include ten positive maps. Empty and two-point fibres are both required.'))
stat=[r'One finite weak functor suffices for the inclusion of \(W_\infty\) in a left class. The equality assertion fails since the induced functor of groupoids need only be full and essentially surjective.',
'The first factorization and the intrinsic test give couniversality of the weak monomorphisms. The right properness condition uses the map with original base.',
'An empty pullback is a Kan fibration over a point. The map of this empty fibre to the opposite vertex fails the printed reverse test even in a proper model structure.',
'Preserving the colimit and all required suprema transports an adapted system. The cardinal estimate for the functor must be combined with a matching rank for the class.',
'An arrow in the category of elements is determined by a base arrow and an element at its target. Thus the given rank works as soon as it bounds the base.',
'Stringwise coproducts preserve pushouts and monomorphisms. Reverse edge detection is a separate excision statement and fails for the ordinary localizer.',
'The two generated systems exist before the slice test is imposed. Weakness of the injectives gives the model axioms and left properness.']
for source in [P,I]:
 for n,arr in zip(names[1:5],items[1:5]):
  for z in read(source/(n+'_candidate.tsv')):
   if source==I:
    z={k:v.replace('Lemma 42.1','Lemma 42.3').replace('Corollary 42.2','Corollary 42.4')for k,v in z.items()}
   arr.append(z)
 for z in read(source/'INVENTORY_candidate.tsv'):
  x=ix[z['row_id']];assert z['source_id']==x['source_id']and not x['status'],x
  x.update(z)
  if z['statement']not in s:
   k=z['row_id']
   if k=='B-03419':st=s[s.index('In XV, (8.1)'):s.index(r'\begin{corollary}[The bound')].strip()
   elif k=='B-03418':st=s[s.index('For small categories use Lemma'):s.index('Both sets have size')].strip()
   elif k=='B-03417':st=s[s.index('For the presheaf filtration'):s.index('For small categories use Lemma')].strip()
   else:st=next(m[4] for m in e42 if m[3]==z['printed_label']).strip()
   x['statement']=st
  assert x['statement']in s
  x['checks']+=' Compared in the assembled chapter by '+who+', '+now+'.'
  ad.append(x)
r=ix['B-03387']
r['reason']+=r' For the inclusion in XV §6, both historical classes fail at \(W_\infty\). In contrast \(W_\infty\) itself passes the inclusion with a single finite weak map although equality is impossible, by 41.9.'
r['printed_components']+='; '+lab
r['checks']+=' Additional containment comparison in C2_XV41/CONTAINMENT.md and WEAK_CONTAINMENT.md.'
t0=read(P/'SOURCE_TIERS_candidate.tsv')
for i,m in enumerate([c9]+e42):
 n=41 if i==0 else 42
 nr='41.9'if not i else'42.'+str(i)
 role='coherent37'if not i else'inverse42'if i in (3,4)else'proper42'
 records='C2_XV41/CONTAINMENT.md'if not i else 'C2_XV42_INV/COMPARISON.md'if i in (3,4)else'C2_XV42_PROPER/COMPARISON.md'
 k=m[3];tier='a' if i in (1,3)else 'd'
 rr=[p for p in pr[lens[2]:] if p['statement'].endswith('['+k+']')]
 assert rr and all(nr in a['statement']for a in rr),k
 cr=' / '.join(v['sources']+' '+v['locators'] for v in rr)
 if i in (0,3,4):
  ti.append(dict(printed_label=k,tier=tier,scope=m[2],human_inputs_access='a. '+cr,basis=stat[i],search_record='See records/'+records+' and the chapter comparison.'))
 else:ti.append(next(u for u in t0 if u['printed_label']==k))
 o='k'if tier=='a'else'o'if i==0 else'r'
 ev.append(make(k,records,'targeted proof check',stat[i]+' Same-model prior exposure is described in the record. No formal certificate or human review.',role+' and coordinator'))
 if i:
  ev.append(make(k,'C2_XV42_INV/checks.py' if i in (3,4)else'C2_XV42_PROPER/controls.py','computation or formal certificate',['','The diamond distinguishes the equalities from the missing factorization. Thirteen weak classes checked.','One of five proper diamond models rejects the reversed test. Also checked the interval through degree six.','The category on a chain gives 85 subcategories. The missing composite control fails as required.','499 presheaves checked. Indexing the old comparison at the source instead of the target changes the count.','300 simplex strings checked, with 108 wrong endpoint counts. The acyclic presentation determinants have absolute value one.','Finite controls of the cancellation argument and elements construction are separate from the existence theorem.'][i],role+' and coordinator'))
 inv.append(dict(row_id='B-PRINTED-C2-'+nr.replace('.','-'),source='printed statement',source_id=k,kind=m[1],statement=m[4].strip(),place='Chapter '+str(n)+', '+nr,printed_label=k,status='known, cited'if tier=='a'else'proved',checks=who+' and '+role+', '+now+'. See records/'+records+' and the source comparison.',credited_to=('Human source as stated. 'if tier=='a'else'Ours at the combined scope, '+who+'. ')+cr,reason=stat[i],processing_state='Checked at stated scope.',source_title=m[2],printed_components=k))
 sc.append('|'.join([k,o,stat[i]]));find.append('- '+nr+' ['+k+'] '+('Known and cited. 'if tier=='a'else'Proved. ')+stat[i])
for a in items:assert all(set(x)==set(a[0])for x in a)
print(lens,list(map(len,items)))
if '--apply'in sys.argv:
 update(*zip(names,items))
 for n,x,t in zip(names,items,lens):write(D/('INSERTED_'+n+'.tsv'),x[t:])
 write(D/'DECISIONS.tsv',ad)
 write(d/'DECISIONS.tsv',[ix['B-03387'],ix['B-03391']]);write(d/'SOURCE_RECEIPTS.tsv',F)
 insert_scopes('\n'.join(sc))
 add('NEW_FINDINGS.md',find[0]+'\n\n## Chapter 42. Properness and presheaves\n\n'+'\n'.join(find[1:]))
