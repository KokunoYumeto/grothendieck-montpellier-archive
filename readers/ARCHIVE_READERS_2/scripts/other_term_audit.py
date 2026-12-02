import re,csv,json,collections
from pathlib import Path
R=Path('archive_work');O=Path('final_work');cs=set('15 16 53 45 46 48 26 35 97 63 136 120 104 66 71 75 141 143 145 147 150 156-6 162-1 32 36 129'.split())
# Every archive row is represented, including absent forms. Variants below include
# inflection and the author's attested abbreviations; a hit is reviewed in context.
patterns=r'''
fibres?\b
fibré(?:e)?s?\b
voisinages?|vois\.?\b
disques?\b
normalis(?:ation|er|é|ée)s?\b
centres?\b
\$=\$|\\(?:bar|overline)\s*\{?m\}?|\\=\{m\}
\bssi\b|\bsss\b|si et seulement si
\b(?:tt|tte|ts|tts|tjrs|tjs)\b
\bpts?\b
\bélt\b|\bél\.
\bmbs?\b|membre
\b(?:hom|isom|autom|endom)\b
\bens\.
\brev\.
\bcar\.
\b(?:néc|gén|loc|can|alg|géom|top)\.
\b(?:syst|comp|conn|équiv|hyp|quelc|dém)\.
\b(?:th|cor|prop|rem)\.|lemme|scholie
\bcqfd\b|c\.q\.f\.d\.
\bNB\b|N\.B\.
i\.e\.|cf\.|resp\.|e\.g\.
p\.\s*ex\.|par ex\.
p\.r\.|par rapport à
\bss-|\bs-gr\b|sous-
½|\\(?:tfrac|frac)\{?1\}?\{?2\}?
textsuperscript|\^\{?(?:\\mathrm\s*)?\{?t\}?
rat\.?\s*\$?/[Kk]
sans doute
sauf erreur
champs?\b
gerbes?\b
cribles?\b
topos\b
sites?\b
faisceaux?|préfaisceaux?
torseurs?\b
objet(?:s)? fina(?:l|ux)
limites? (?:inductives?|projectives?)
limites? (?:inductives?|projectives?)
filtrant(?:e)?s?\b
filtrant(?:e)?s?\b
foncteurs? fibres?
pleinement fidèle
ens(?:emble|\.)?s? ordonné
somme(?:s)? amalgamée
asphérique
équivalence faible|fibration|cofibration|modèle fermé
Gr-catégorie|Gr-champ
catégorie de Picard
motifs?\b
catégori(?:e|es) tensoriell|otimes.*catégor
réalisation
structure de Hodge
bigraduation
ventilation
réseaux?|réseau
réseaux?|réseau
groupe de Galois motivique
préschémas?\b
schémas? en (?:groupes|gpes)
fpqc|fppf|fidèlement plat quasi-compact
liss(?:e|es)\b
propre(?:s)?\b
fidèlement plat
noethériens?|noeth\.
épinglage|épinglé
sous-groupe(?:s)? (?:distingué|invariant)
tore(?:s)?\b
variété(?:s)? abélienne
faisceau(?:x)? inversible
revêtement(?:s)?
groupe(?:s)? fondamental|groupoïde(?:s)? fondamental
lacet(?:s)?\b
action extérieure|groupe extérieur
groupoïde(?:s)?\b
sommet(?:s)?|arête(?:s)?
carte(?:s)?\b
multiplicité
MD-graphe|MD-courbe
m\.graphe
maquette
courbe(?:s)? (?:stable|standart)
(?:groupe|tour) de Teichmüller
structure à l'infini
dévissage
modéré(?:e)?s?\b
stratifi|strate(?:s)?\b
multistrate
voisinage c[oô]nique|c[oô]niques?\b
déploiement
germe(?:s)?\b
tube|cylindrique|bord(?:s)?\b
contrée
lieu(?:x)?\b
figure(?:s)?\b
partie(?:s)?\b
réunion(?:s)?\b
découpage
tronçon
atelier
raffinement|raffiner
subdivision
pseudo-tronçon|\bps\.
norme|convexe|suite croissante
Hilbert|Fredholm|Schatten
application(?:s)?\b
'''.strip().splitlines()
expected=r'''
fiber
fibered|bundle
neighborhood
disk
normaliz
center
same|likewise|even|itself|still|identical|=
if and only if|iff
every|all|always|any|quite|entire|each|as|whole
point
 element|element|elem
side
homomorphism|isomorphism|automorphism|endomorphism
set
covering
characteristic
necessary|necessarily|general|generic|local|canonical|algebraic|geometric|topolog
system|component|compatible|composite|connected|equivalence|hypothesis|arbitrary|proof
 theorem|theorem|corollary|proposition|property|lemma|scholie|remark
q\.e\.d\.
NB|N\.B\.
i\.e\.|cf\.|resp\.|e\.g\.
for example
with respect to
sub|under
semi|frac
.+
rational over
probably
unless I am mistaken
stack|field|scope
gerbe
sieve
topos|topoi
site
sheaf|sheaves
torsor
final object
direct limit|inverse limit
inductive limit|projective limit
filtering
filtered
fiber functor
fully faithful
ordered set
amalgamated sum
aspheric
equivalence|fibration|cofibration|model
Gr-category|Gr-stack
Picard category
motive
category|categories
realization
Hodge structure
bigrading
ventilation
lattice
network
motivic Galois group
prescheme
group scheme
fpqc|fppf|faithfully flat quasi-compact
smooth|lisse
proper|eigen|own
faithfully flat
noetherian
pinning|pinned
normal subgroup|invariant subgroup
torus|tori
abelian variety|abelian varieties
invertible sheaf
covering
fundamental group
loop
outer
groupoid
vertex|vertices|edge
map|chart
multiplicity
MD-graph|MD-curve
m\.graph
maquette
stable curve|standart curve
Teichmüller
structure at infinity
dévissage
tame|moderate
stratif|stratum|strata
multistrat
conical
unfolding
germ
tube|cylindrical|boundary
country
locus|loci|instead|place|reason|ought
figure
subset|part|side|piece
union
cutting
segment piece
workshop
refinement|refine
subdivision
pseudo
norm|convex|increasing
Hilbert|Fredholm|Schatten
map|application
'''.strip().splitlines()
assert len(patterns)==len(expected)==107,(len(patterns),len(expected))
gloss=list(csv.DictReader((R/'terms/GLOSSARY_EN_ARCHIVE.tsv').open(),delimiter='\t'))
rows=[];counts=collections.Counter();dev=collections.Counter();motive=set('15 16 26 35 36 48 45 46 53 63 120 136'.split());filtered=set('15 16 26 35 36 48 45 46 53 63'.split())
for p in csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t'):
 if p['cote'] not in cs:continue
 f=(R/'french'/p['cote']/(p['page']+'.tex')).read_text().splitlines();e=(O/'english_new'/p['cote']/(p['page']+'.tex')).read_text().splitlines()
 for n,(a,b) in enumerate(zip(f,e),1):
  aa=re.sub(r'\\[A-Za-z]+',' ',a);aa=re.sub('[{}]','',aa);aa=' '.join(aa.split());bb=re.sub(r'\\[A-Za-z]+',' ',b);bb=re.sub('[{}]','',bb);bb=' '.join(bb.split())
  for i,(pat,exp) in enumerate(zip(patterns,expected),1):
   if i==39 and p['cote'] in motive or i==40 and p['cote'] not in motive:continue
   if i==41 and p['cote'] in filtered or i==42 and p['cote'] not in filtered:continue
   if i==57 and p['cote'] not in {'15','16'} or i==58 and p['cote'] in {'15','16'}:continue
   hit=re.search(r'(?<![A-Za-zÀ-ÖØ-öø-ÿ])(?:'+pat+r')(?![A-Za-zÀ-ÖØ-öø-ÿ])',aa,re.I)
   if not hit:continue
   counts[i]+=1;status='expected form found' if re.search(exp,bb,re.I) else 'context review'
   if i==13 and hit[0][0].isupper() or i==10 and re.search(r'\\(?:mathrm|operatorname)\{(?:Pt|pt)\}',a):status='notation preserved'
   if a.lstrip().startswith('%'):status='comment, no prose change'
   if i==18 and re.search('equivalent|composition',bb,re.I) or i==13 and re.search('isomorphic|homological|homogeneous',bb,re.I):status='contextual form found'
   if i==17 and re.search(r'\balgebra\b|generators|subalgebra',bb,re.I):status='contextual form found'
   if status=='context review':dev[i]+=1
   rows.append([i,gloss[i-1]['french'],hit[0],p['page'],n,a,b,status])
def tsv(path,header,rows):
 with path.open('w') as f:w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)
tsv(O/'reports/other_TERMINOLOGY_AUDIT.tsv',['glossary_row','term','matched_form','page','line','French','English','status'],rows)
tsv(O/'reports/other_TERMINOLOGY_COVERAGE.tsv',['glossary_row','term','search_pattern','expected_pattern','hits','context_candidates'],[[i,g['french'],patterns[i-1],expected[i-1],counts[i],dev[i]] for i,g in enumerate(gloss,1)])
(O/'reports/other_term_candidates.json').write_text(json.dumps([r for r in rows if r[-1]=='context review'],ensure_ascii=False,indent=2))
print('107 glossary rows searched; hits',len(rows),'context candidates',sum(dev.values()))
for r in rows:
 if r[-1]=='context review':print(f'{r[3]}:{r[4]} [{r[0]} {r[2]}] {r[6]}')
