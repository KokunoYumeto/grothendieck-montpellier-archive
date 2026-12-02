"""Reconcile term edits with the delivered baseline, not intermediate drafts.

Every row uses a current French line and the corresponding baseline English
line. Reflowed replacement blocks are matched by the French wording; the old
line locator is included in the rule column. New words with no earlier French
counterpart belong to CHANGES_EN rather than being called a term correction.
"""
from pathlib import Path
import csv,difflib,re,json
from topology_merge import SRC,OUT,PAGES,base_lines
D=OUT/'reports'
HEAD=['page','line','French','English before','English now','rule or glossary row']
# French pattern, English term pattern (inflections admitted), rule/source.
RULES=[
(r'fibr[eé]',r'fiber(?:s|ed|ing)?','GLOSSARY_EN_ARCHIVE rows2-3: American fiber/fibered'),
(r'voisinage',r'neighborhoods?','GLOSSARY_EN_ARCHIVE row4: neighborhood'),
(r'disqu',r'disks?','GLOSSARY_EN_ARCHIVE row5: disk'),
(r'centr',r'(?:center(?:s|ed)?|barycenter(?:s)?)','American spelling: center/barycenter'),
(r'normalis',r'normalization','GLOSSARY_EN_ARCHIVE row6: normalization'),
(r'programme',r'program','American spelling: program'),
(r'favoris',r'favored','American spelling: favored'),
(r'(?:ssi|sss|si et seulement si)',r'iff','GLOSSARY_EN_ARCHIVE row9: iff'),
(r'\b(?:tt|tte|tts|ts|tjrs|tjs)(?:\b|\.)',r'(?:every|all|always)','GLOSSARY_EN_ARCHIVE row10: written-out quantifier'),
(r'(?:\bpt\b|\bpts\b|point)',r'points?','GLOSSARY_EN_ARCHIVE row11: point(s)'),
(r'(?:élt|élément|\bél\.)',r'elements?','GLOSSARY_EN_ARCHIVE row12: element'),
(r'(?:\bmb\b|membre)',r'sides?','GLOSSARY_EN_ARCHIVE row13: side of an equation'),
(r'(?:\bhom\b|homomorph)',r'homomorphisms?','GLOSSARY_EN_ARCHIVE row14: homomorphism'),
(r'(?:\bisom\b|isomorph)',r'isomorphisms?','GLOSSARY_EN_ARCHIVE row14: isomorphism'),
(r'(?:\bautom\b|automorph)',r'automorphisms?','GLOSSARY_EN_ARCHIVE row14: automorphism'),
(r'(?:\bendom\b|endomorph)',r'endomorphisms?','GLOSSARY_EN_ARCHIVE row14: endomorphism'),
(r'(?:\bens\b|ensemble)',r'sets?','GLOSSARY_EN_ARCHIVE row15: set'),
(r'(?:\brev\.|revêtement)',r'coverings?','GLOSSARY_EN_ARCHIVE row16 / family H: covering'),
(r'(?:\bcar\.|caractéristique)',r'characteristic','GLOSSARY_EN_ARCHIVE row17: characteristic'),
(r'(?:\bnéc\b|nécessair)',r'necessarily','GLOSSARY_EN_ARCHIVE row18: necessarily'),
(r'(?:\bgén\b|général)',r'general(?:ly)?','GLOSSARY_EN_ARCHIVE row18: general/generally'),
(r'(?:\bloc\b|local)',r'local(?:ly)?','GLOSSARY_EN_ARCHIVE row18: local/locally'),
(r'(?:\bcan\b|canonique)',r'canonical(?:ly)?','GLOSSARY_EN_ARCHIVE row18: canonical/canonically'),
(r'(?:\balg\b|algébri)',r'algebraic(?:ally)?','GLOSSARY_EN_ARCHIVE row18: algebraic'),
(r'(?:\bgéom\b|géométr)',r'geometric(?:ally)?','GLOSSARY_EN_ARCHIVE row18: geometric'),
(r'(?:\btop\b|topologique)',r'topological(?:ly)?','GLOSSARY_EN_ARCHIVE row18: topological'),
(r'(?:\bsyst\b|système)',r'systems?','GLOSSARY_EN_ARCHIVE row19: system'),
(r'(?:\bconn\b|connex)',r'connected','GLOSSARY_EN_ARCHIVE row19: connected'),
(r'(?:\bcomp\b|composant)',r'components?','GLOSSARY_EN_ARCHIVE row19: component, by context'),
(r'(?:\bhyp\b|hypothèse)',r'hypotheses|hypothesis','GLOSSARY_EN_ARCHIVE row19: hypothesis'),
(r'(?:quelc|quelconque)',r'arbitrary','GLOSSARY_EN_ARCHIVE row19: arbitrary'),
(r'(?:\bdém\b|démonstration)',r'proofs?','GLOSSARY_EN_ARCHIVE row19: proof'),
(r'(?:\bth\b|théorème)',r'theorems?','GLOSSARY_EN_ARCHIVE row20: theorem'),
(r'(?:scholie)',r'scholies?','GLOSSARY_EN_ARCHIVE row20: scholie'),
(r'(?:c\.?q\.?f\.?d\.?)',r'q\.e\.d\.','GLOSSARY_EN_ARCHIVE row21: q.e.d.'),
(r'(?:p\.\s*ex\.|par ex\.)',r'for example','GLOSSARY_EN_ARCHIVE row24: for example'),
(r'p\.\s*r\.',r'with respect to','GLOSSARY_EN_ARCHIVE row25: with respect to'),
(r'(?:rat\.?/)',r'rational over','TRANSLATION_RULES / glossary: rat/K → rational over K'),
(r'sans doute',r'probably','TRANSLATION_RULES / glossary: sans doute → probably'),
(r'sauf erreur',r'unless I am mistaken','glossary: sauf erreur → unless I am mistaken'),
(r'gerbe',r'gerbes?','glossary: gerbe'),
(r'crible',r'sieves?','glossary: sieve'),
(r'topos',r'topoi','glossary: plural topoi'),
(r'préfaisceau',r'presheaves|presheaf','glossary: presheaf'),
(r'faisceau',r'sheaves|sheaf','glossary: sheaf'),
(r'torseur',r'torsors?','glossary: torsor'),
(r'objet final',r'final objects?','glossary: final object'),
(r'limite.{0,3}inductive',r'direct limits?','glossary: direct limit'),
(r'limite.{0,3}projective',r'inverse limits?','glossary: inverse limit'),
(r'filtrant',r'filtering','glossary: filtering'),
(r'ensemble ordonné',r'ordered sets?','glossary: ordered set'),
(r'somme amalgamée',r'amalgamated sums?','glossary: amalgamated sum'),
(r'asphérique',r'aspheric','glossary: aspheric'),
(r'réseau',r'networks?','family J: réseau → network'),
(r'préschéma',r'preschemes?','glossary: prescheme'),
(r'épingl',r'pinnings?|pinned','glossary: pinning/pinned'),
(r'distingué',r'normal','glossary: normal (subgroup)'),
(r'invariant',r'invariant','glossary: invariant (distinct from normal)'),
(r'(?:variété.{0,3}abélienne|\bVA\b)',r'abelian variet(?:y|ies)','family H: abelian variety'),
(r'(?:fondamental|fond\.)',r'fundamental','glossary: fundamental group/groupoid'),
(r'lacet',r'loops?','glossary: loop'),
(r'groupo[iï]de|gr\.-?[op]?o[ïi]de|gr\.po[ïi]de|gr\.o[ïi]de',r'groupoids?','glossary: groupoid'),
(r'sommet',r'vertices|vertex','glossary: vertex'),
(r'arête',r'edges?','glossary: edge'),
(r'dévissage',r'dévissage','glossary: dévissage retained'),
(r'modéré|\bmod\b',r'tame','family J/H: tame'),
(r'multistr',r'multistrat(?:um|a)','family J: multistratum/multistrata'),
(r'strate|str\.te',r'strat(?:um|a)','family J: stratum/strata'),
(r'contrée',r'countr(?:y|ies)|subcountry','family J / notation key142: country'),
(r'\blieu(?:x)?\b',r'loc(?:us|i)','family J / notation key142: locus/loci'),
(r'partie',r'subsets?','glossary: partie → subset'),
(r'réunion',r'unions?','glossary: union'),
(r'découpage',r'cuttings?','family J: cutting'),
(r'tronçon|tr\.',r'segment pieces?','family J: tronçon → segment piece'),
(r'ps\.|pseudo.tronçon',r'pseudo-segment pieces?','family J: pseudo-segment piece'),
(r'atelier',r'workshops?','family J: workshop'),
(r'raffin',r'refin(?:ement|ements|e|es|ed|ing)','glossary: refinement/refine'),
(r'application',r'maps?','glossary: map'),
(r'anneau.jauge|\bjauge\b',r'gauge(?: rings?)?','TERMS_ADDED: gauge ring/gauge, author’s coined term'),
(r'multi.?ombre',r'multishadows?','TERMS_ADDED: multishadow'),
(r'\bombre',r'shadows?','TERMS_ADDED: shadow'),
(r'finitiste',r'finitist','TERMS_ADDED: finitist, distinct from finitary'),
(r'ultra.?topolog|ultr\.?\s*topolog',r'ultratopolog(?:y|ies)','TERMS_ADDED: ultratopology'),
(r'coinscrit|co-inscrit',r'co-inscribed','TERMS_ADDED: co-inscribed'),
(r'pantaloni',r'bipants|pants','TERMS_ADDED: pants/bipants'),
(r'repère|repéré',r'frames?|framed|reference vert(?:ex|ices)','TERMS_ADDED: frame / reference vertex'),
(r'surmarquage',r'overmarking','TERMS_ADDED: overmarking'),
(r'dégommage',r'un-erasure','TERMS_ADDED: un-erasure'),
(r'gommage',r'erasure','TERMS_ADDED: erasure'),
(r'cercle.{0,4}raccord',r'joining circles?','TERMS_ADDED: joining circle'),
(r'cercle.{0,4}recol',r'gluing circles?','TERMS_ADDED: gluing circle'),
(r'bipondéré|\bbip\.',r'doubly weighted','TERMS_ADDED: doubly weighted'),
(r'dévissé',r'decomposed','TERMS_ADDED: decomposed (groupoid)'),
(r'anabéliq',r'anabelic','TERMS_ADDED: anabelic, distinct marked form from anabelian'),
(r'complétifi',r'completification','TERMS_ADDED: completification'),
(r'canonifié',r'canonified','TERMS_ADDED: canonified, author’s coined form'),
(r'compactifié',r'compactification','TERMS_ADDED: profinite compactification'),
(r'variété',r'manifolds?','standard contextual mathematical term: topological manifold'),
]
def matches(p,s):return len(re.findall(r'(?<![A-Za-z])(?:'+p+r')(?![A-Za-z])',s,re.I))
def flat(s):return re.sub(r'\\[A-Za-z]+\*?',' ',s).replace('{',' ').replace('}',' ')
def sources(p):
 rel=Path(p['cote'])/(p['page']+'.tex');fp=SRC/'french'/rel;oldp=SRC/'french_before'/rel;ep=SRC/'english'/rel
 if not ep.exists():return []
 f=fp.read_text().splitlines();new=(OUT/'english_new'/rel).read_text().splitlines();e=ep.read_text()
 old=oldp.read_text() if oldp.exists() else fp.read_text()
 try:oldfr=old.splitlines();oldeng=base_lines(old,e)
 except ValueError:return []
 result=[]
 for tag,a,b,c,d in difflib.SequenceMatcher(None,oldfr,f,autojunk=False).get_opcodes():
  if tag=='insert' or tag=='delete':continue
  for j in range(c,d):
   if tag=='equal':i=a+j-c
   else:
    options=[(difflib.SequenceMatcher(None,oldfr[k],f[j],autojunk=False).ratio(),k) for k in range(len(oldfr)) if oldfr[k].strip()]
    if not options:continue
    score,i=max(options)
    if score<.50:continue
   if oldeng[i]!=new[j]:result.append((j+1,f[j],oldfr[i],oldeng[i],new[j],i+1))
 return result
rows=[]
for p in PAGES:
 if p['state of the English']=='already English':continue
 for line,fr,oldfr,old,new,oldline in sources(p):
  rules=[]
  for fre,enr,rule in RULES:
   if re.search(fre,fr,re.I) and re.search(fre,oldfr,re.I) and matches(enr,new)>0 and matches(enr,old)==0:rules.append(rule)
  for bad,good,rule in [(r'\bplace(?:s)?\b',r'loc(?:us|i)','family J: locus/loci'),(r'\b[Cc]ontrie\b',r'countr(?:y|ies)','family J: country'),(r'\b(?:fibre|fibres|fibred)\b',r'fiber','American fiber/fibered'),(r'\bcentres?\b',r'center','American center'),(r'\bbarycentres?\b',r'barycenter','American barycenter'),(r'\bprogramme\b',r'program','American program'),(r'\bif and only if\b',r'iff','glossary: iff'),(r'\b(?:ps\.segment|ps\. segment|ps-segment|ps\. tr\.)',r'pseudo-segment','family J: pseudo-segment piece'),(r'\bmultistratified\b',r'multistrat(?:um|a)','family J: multistratum/multistrata'),(r'\bfinitistic\b',r'finitist','TERMS_ADDED: finitist')]:
   if re.search(bad,old) and not re.search(bad,new) and re.search(good,new):rules.append(rule)
  # Word-sign translation and raised endings are independent of lexical terms.
  if re.search(r'\$=\$|\\overline|\\bar.?m',fr) and (old.count('$=$')>new.count('$=$') or (old.count('\\overline')>new.count('\\overline'))) and re.search(r'\b(?:same|even|likewise|similarly|itself|themselves)\b',new):rules.append('TRANSLATION_RULES: verbal même-sign written out')
  if re.search(r'\\textsuperscript|\^\{?\\mathrm|\$\^[a-z]',old) and len(re.findall(r'\\textsuperscript|\^\{?\\mathrm|\$\^[a-z]',old))>len(re.findall(r'\\textsuperscript|\^\{?\\mathrm|\$\^[a-z]',new)) and re.search(r'[A-Za-zÀ-ÿ](?:\$\^|\\textsuperscript)',old):rules.append('TRANSLATION_RULES: abbreviation ending written out')
  if rules:rows.append([p['page'],line,fr,old,new,'; '.join(dict.fromkeys(rules))+f'; baseline French/English line {oldline}'])
bykey={(r[0],int(r[1])):r for r in rows}
sp=D/'topology_other_terms_changed.tsv'
if sp.exists():
 for r in csv.DictReader(sp.open(),delimiter='\t'):
  key=(r['page'],int(r['line']));new=(OUT/'english_new'/r['page'].split('_')[0]/(r['page']+'.tex')).read_text().splitlines()[key[1]-1]
  if key not in bykey:bykey[key]=[r['page'],r['line'],r['French'],r['English before'],new,r['rule or glossary row']]
  else:bykey[key][5]+='; '+r['rule or glossary row']
manual={('142_scan036',25):'TRANSLATION_RULES: numeric ordinal ending written out as second'}
for key,rule in manual.items():
 pp=next(p for p in PAGES if p['page']==key[0]);rec=next(x for x in sources(pp) if x[0]==key[1]);line,fr,oldfr,old,new,oldline=rec
 if key not in bykey:bykey[key]=[key[0],line,fr,old,new,rule+f'; baseline French/English line {oldline}']
 else:bykey[key][5]+='; '+rule
rows=list(bykey.values())
with (D/'topology_TERMS_CHANGED.tsv').open('w') as f:w=csv.writer(f,delimiter='\t');w.writerow(HEAD);w.writerows(rows)
print('baseline-to-final term rows',len(rows))
