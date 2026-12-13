"""Precise statement credits, current tranche. Runs once after 37 admission and 006."""
from c2_ch36 import *
from c2_labels import aux_labels
inv,ev,p,m,s,lit=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','STATEMENT_STATUS','LITERATURE')
D=A/'C2_production38'; before=1912
nums=aux_labels((B/'TOME.aux').read_text())
iy={x['source_id']:x for x in inv if x['source']=='printed statement'}
title={x['printed_label']:x['printed_name']for x in s}
bibli={z['key']:z for z in lit}
assert len(p)==1999 and len(ev)==9499
reasons={3899:'Loc8 supplies filtered closure. Loc8bis alone does not give the alternation argument. For the adapted criterion the cardinal bound on arrows is inclusive, so the presentability rank is the successor.',3901:'Order both subcategories by inclusion. Taking the generated subcategories and adjoining all images gives a bound. Directed unions recover the original arrow. Cofinality then gives a presentation by weak stages.',4119:'A common bound on a presenting set, followed by grouping into bounded filtered subdiagrams, gives the required generating rank. Alternation transports cofinality from the canonical system to any adapted presentation.',4120:'Starting at a prescribed small pair, enlarge it alternately in the two presentations. The colimit of the countable chain is a weak restricted arrow containing that pair. The converse uses finality in the directed poset.'}
assign={x['row_id']:x for x in inv}
for n,w in reasons.items():
 x=assign['B-%05d'%n];x['reason']=w
 ev.append(make(x['printed_label'],x['source_id'],'targeted proof check',w+' See Chapter 7 and C2_006/bounds.tex.'))
others={
3898:'Both the component conditions and the relative implications pass to intersections. Identifying the resulting minimum uses the minimum theorem in the chapter.',
4108:'The weak homotopy equivalences already admit filtered colimits. Thus imposing sequential or filtered closure leaves the bare minimum unchanged.',
3905:'Choose one representative of the marked point and move to its final coslice. Directedness and countable suprema let one arrange a cofinal family of simultaneous bounds.',
4123:'The pointed loop model uses finite simplicial data, so the degree-by-degree stages pass to the union. The intersection uses the diagonal sequence, with its supremum in every closed family.',
3911:'The forward square proof recovers the relative axiom. Filtered closure supplies a second argument. Neither route presupposes the desired derivator.',
4134:'After the relative axiom is available, the accessible model on categories is combinatorial and supplies a strong derivator. This bypasses an unsupported passage to presheaf equivalences.',
3917:'Cisinski’s accessible model gives the left proper structure. Base change of weak equivalences along fibrations is the extra condition for right properness.',
4140:'A proper model extension would force both intrinsic factorizations. Constant integral homology fails the right proper test, so accessibility by itself cannot ensure this conclusion.',
3913:'In the two-element chain every arrow is weak, but the inverse of the single strict inequality has no representative with endpoints fixed. Replace the source and target before applying Brown’s argument.',
4136:'The relative-category assertion already fails for the decomposition problem. In a model category isomorphic endpoints suffice for arrow representation, and the comparison also needs a saturated test.',
3914:'Apply the relative product comparison and the Yoneda test to the pair of constant objects. The twisted arrow projections account for contravariance.',
3915:'The initial object is terminal after reversing arrows. Evaluation computes the left Kan extension and identifies the second counit after replacement.',
4137:'The localization comparison with the opposite category runs through the two twisted arrow projections. The Hom tests detect invertibility after localization, with saturation determining membership before localization.',
3920:'Nonemptiness detects the class, including at the empty source. The three gluing failures have different weak index sets, so a single counterexample would not test all three.',
4143:'The maps to the empty category and the nonempty terminal representative prove the saturation test. The cancelled existential assertion holds by the explicit empty-source factorization.',
3922:'The value of the presheaf at a source is a tagged sum of two representables. Right composition by an identity and left action by precomposition verify the category laws.',
4145:'Two chosen objects may coincide, but their incoming arrows keep separate tags. The absence of outgoing arrows from the new sink leaves just the precomposition and identity cases.',
3927:'Two monotone chains with the extra implication give exactly sixteen truth assignments. These are tests of the nine formulas only.',
4115:'With D true the arrow to F forces F. With all eight corners false one can set F true and retain the internal converses. This does not realize the assignment by a localizer.'}
for n,w in others.items():
 x=assign['B-%05d'%n];x['reason']=w
 ev.append(make(x['printed_label'],x['source_id'],'targeted proof check',w+' See C2_006/CROSSWALK.tsv.'))
proj='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
def detail(body):
 return body.replace('Comparison with an existing product and reduction by a diagonal. The proof adds the monic case and the local graph criterion.','The commentary proves rigidity, the monic case and binary-product collapse by the diagonal. The new proofs here use a test object and give the local graph criterion.').replace('Independent construction and representative comparison by the same model. The proof treats cancellation and both orientations.','The statement-only proof used the free finite group action. The extension to arbitrary groups of natural automorphisms and the linear example followed the Tull comparison.').replace('GrothendieckDerivateursXIV','Alexander Grothendieck, Les Dérivateurs XIV, Montpellier 157-4, edition of 7 October 2010 (XIVEditors)')
for z in m[339:382]:
 for a in ['method','precedent']:z[a]=detail(z[a])
 if z['status'].startswith('Historical AI'):z['precedent']=proj+', '+z['precedent']
for z in ev[9228:9324]:
 for a in ['outcome','original_statement_id']:z[a]=detail(z[a])
for z in inv:
 if z['row_id'].startswith('B-PRINTED-C2-37'):z['credited_to']=detail(z['credited_to'])
def names(v):
 if v.startswith('Matthias'):return 'Künzer;Malgoire;Maltsiniotis'
 if v.startswith('Lennart'):return 'Meier;Szumiło'
 if v.startswith('Samuel'):return 'Eilenberg;Weibel'
 if v.startswith('Moritz Groth,'):return 'Groth;Ponto;Shulman'
 return ';'.join(w.split()[-1] for w in v.split(' and '))
def book(v):
 if v in bibli:
  z=bibli[v]
  return v+' — '+', '.join(w for w in [z['authors'],z['title'],z['date']]if w)
 return detail(v)
def exact(row):
 k=row['statement'].rsplit('[',1)[1].rstrip(']')
 if k in iy:return iy[k]['kind'].capitalize()+' '+nums[k][0]+' ('+title[k]+') ['+k+']'
 return row['statement']
projrows=collections.defaultdict(list)
for z in p[before:]:
 if z['role']=='AI antecedent':
  projrows[z['statement']].append(z['names']+', '+z['sources']+', '+z['locators']+'. '+detail(z['new_and_whose']))
  continue
 if z['role'] in ('compares','corrects'):z['role']='idea'
 if z['role']=='known result':z['role']='uses'
 z['sources']=book(z['sources'])
 z['names']=names(z['names'])
 z['new_and_whose']=detail(z['new_and_whose'])
for z in p[before:]:
 if z['role']!='AI antecedent':
  k=z['statement']
  if k in projrows:z['new_and_whose']+=' '+' '.join(projrows.pop(k))
  if 'Chapter 37' in k and 'par:xiv-readings' not in k:
   z['new_and_whose']+=' Present comparison and assembly by '+proj+', SERIES_BOOK_VI_C2.'
  z['statement']=exact(z)
assert not projrows
p=p[:before]+[z for z in p[before:]if z['role']!='AI antecedent']
for z in p[before:]:
 assert z['role'] in ('uses','idea','new','completes')
 assert 'GPT' not in z['names']+z['sources']+z['locators']
for n,ls in [('PROVENANCE',p[1927:1959]),('METHOD_CREDITS',m[339:382]),('CHECK_EVENTS',ev[9228:9324]),('INVENTORY',[z for z in inv if z['row_id'].startswith('B-PRINTED-C2-37')])]:
 if '--apply'in sys.argv:write(A/('C2_XIV/INSERTED_'+n+'.tsv'),ls)
print('provenance',len(p),len(ev),len(m))
if '--apply' in sys.argv:
 update(('PROVENANCE',p),('METHOD_CREDITS',m),('INVENTORY',inv),('CHECK_EVENTS',ev))
 write(A/'C2_Q_MORE/INSERTED_PROVENANCE.tsv',p[1912:1927])
 write(D/'PAIR_REASONS.tsv',[assign['B-%05d'%n]for n in reasons])
