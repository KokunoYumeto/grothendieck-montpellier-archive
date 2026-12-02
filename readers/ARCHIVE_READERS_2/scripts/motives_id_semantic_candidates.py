import json,re,collections,unicodedata,difflib,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from motives_update import MAP
R=Path('/workspace/scratch/11746215f628/final_work/reports');allpages=json.loads((R/'motives_ID_INVENTORY.json').read_text())
lex={**MAP}
lex.update(dict(x.split('=',1) for x in '''rationnel=rational;rationnelle=rational;rationnels=rational;rationnelles=rational;linéaire=linear;linéaires=linear;irréductible=irreducible;irréductibles=irreducible;corps=field;base=base;finie=finite;finies=finite;finis=finite;simple=simple;simples=simple;semi=semi;schéma=scheme;schémas=schemes;préschéma=prescheme;préschémas=preschemes;groupe=group;groupes=groups;composante=component;composantes=components;neutre=neutral;neutres=neutral;connexes=connected;commutatif=commutative;commutative=commutative;commutatifs=commutative;commutatives=commutative;variable=variable;variables=variables;voisinage=neighborhood;voisinages=neighborhoods;famille=family;familles=families;direct=direct;directe=direct;directs=direct;directes=direct;facteur=summand;facteurs=summands;graduation=grading;graduations=gradings;filtration=filtration;filtrations=filtrations;représentation=representation;représentations=representations;module=module;modules=modules;proj=projective;projectif=projective;projectifs=projective;projective=projective;rang=rank;dimension=dimension;dim=dimension;hom=homomorphism;homomorphisme=homomorphism;homomorphismes=homomorphisms;isom=isomorphism;isomorphisme=isomorphism;automorphisme=automorphism;automorphismes=automorphisms;endomorphisme=endomorphism;endomorphismes=endomorphisms;catégorie=category;catégories=categories;numérique=numerical;numériques=numerical;classiques=classical;algébrique=algebraic;algébriques=algebraic;abélien=abelian;abélienne=abelian;abéliennes=abelian;abelienne=abelian;abéliens=abelian;torsion=torsion;premier=prime;première=first;dernière=last;dernier=last;relatif=relative;relative=relative;relatifs=relative;relatives=relative;filtré=filtered;filtrés=filtered;filtrée=filtered;filtrant=filtered;filtrantes=filtered;borne=bound;inférieure=lower;supérieure=upper;inférieur=lower;supérieur=upper;strictement=strictly;positif=positive;positifs=positive;positive=positive;négatif=negative;négatifs=negative;négative=negative;motif=motive;motifs=motives;variété=variety;variétés=varieties;défini=defined;définie=defined;définis=defined;définies=defined;propre=proper;propres=proper;affine=affine;affines=affine;deux=two;tous=all;toutes=all;tout=every;toute=every;quelconque=arbitrary;quelconques=arbitrary;unique=unique;polarisable=polarizable;polarisables=polarizable;polarisation=polarization;inverse=inverse;inversible=invertible;sous=sub;objet=object;objets=objects;géométrique=geometric;géométriques=geometric;étale=etale;étales=etale;fermée=closed;fermé=closed;fermés=closed;ouverts=open;ouvert=open;ouverte=open;normal=normal;normale=normal;pl=fully;fidèle=faithful;fidèles=faithful;can=canonical;canoniquement=canonically;constant=constant;constante=constant;constants=constant;constantes=constant;dégénérée=degenerate;non=non;admissible=admissible;continu=continuous;continue=continuous;simplement=simply;leurs=their;leur=their;quelconque=arbitrary;chaque=each;elles=they;précédent=preceding;précédente=preceding;suivant=following;suivante=following;vecteurs=vectors;vecteur=vector;espace=space;espaces=spaces;scalaire=scalar;scalaires=scalar;surjective=surjective;surjectif=surjective;de=of;du=of the;des=of the;à=to;au=to the;par=by;pour=for;avec=with;dans=in;sur=over;et=and;ou=or;le=the;la=the;les=the;un=a;une=a;d=of;l=the'''.split(';')))
def tr(s):
 return re.sub(r'[A-Za-zÀ-ÿ]+',lambda m:lex.get(m[0].lower(),m[0].lower()),s)
def norm(s):
 s=tr(s);s=''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+',' ',s).strip()
# Learn whole-argument translations only from isolated same-kind occurrences.
learn=collections.defaultdict(collections.Counter)
for pg,rr in allpages.items():
 for kind in ['unsure','deleted','inserted','margin']:
  aa=[x for x in rr['fr'] if x['kind']==kind];bb=[x for x in rr['en'] if x['kind']==kind]
  al=collections.defaultdict(list);bl=collections.defaultdict(list)
  for x in aa:al[x['line']].append(x)
  for x in bb:bl[x['line']].append(x)
  for n,a in al.items():
   b=bl[n]
   if len(a)==len(b)==1 and len(a[0]['arg'])<150:learn[a[0]['arg']][b[0]['arg']]+=1
cands=[]
for pg,rr in allpages.items():
 for kind in ['unsure','deleted','inserted','margin']:
  aa=[x for x in rr['fr'] if x['kind']==kind];bb=[x for x in rr['en'] if x['kind']==kind]
  for ln in sorted({x['line'] for x in aa}):
   a=[x for x in aa if x['line']==ln];b=[x for x in bb if x['line']==ln];n=len(a)
   if n<2 or n!=len(b):continue
   def distance(x,y):
    fr=x['arg'];en=y['arg']
    if fr==en:return 0
    if learn.get(fr) and en in learn[fr]:return .01
    af=norm(fr);be=norm(en)
    if af==be:return .02
    return 1-difflib.SequenceMatcher(None,af,be,autojunk=False).ratio()
   cost=np.array([[distance(x,y)+.03*abs(i-j) for j,y in enumerate(b)] for i,x in enumerate(a)])
   ri,ci=linear_sum_assignment(cost);base=sum(cost[i,i] for i in range(n));new=sum(cost[i,j] for i,j in zip(ri,ci))
   moves=[(int(i),int(j)) for i,j in zip(ri,ci) if i!=j]
   if moves and base-new>.16:
    cands.append({'page':pg,'kind':kind,'line':ln,'gain':round(float(base-new),3),'permutation':{str(b[j]['n']):a[i]['n'] for i,j in zip(ri,ci) if i!=j},'fr':a,'en':b})
(R/'motives_ID_SEMANTIC_CANDIDATES.json').write_text(json.dumps(cands,ensure_ascii=False,indent=2))
print('CANDIDATES',len(cands))
for idx,r in enumerate(cands):
 print('\n',idx,r['page'],r['line'],r['kind'],r['gain'],r['permutation'])
 for side in ['fr','en']:print(side,'; '.join(str(t['n'])+':'+t['arg'][:140].replace('\n',' ') for t in r[side]))
