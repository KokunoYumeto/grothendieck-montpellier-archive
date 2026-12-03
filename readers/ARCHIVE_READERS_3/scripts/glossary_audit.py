#!/usr/bin/env python3
"""Exhaustive paired search over each archive glossary entry and its French forms.
The output is a concordance, not an assertion that literal English matching proves translation.
"""
from pathlib import Path
import re,csv,argparse,collections,json,unicodedata
ROOT=Path(__file__).resolve().parents[1]
def write(name,head,rows):
 with open(ROOT/name,'w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
OVERRIDES={
 'fibre (of a morphism, a functor)':r'\bfibres?\b',
 'fibré (adj.), catégorie fibrée':r'\bfibr[ée]es?\b|\bfibrés?\b|\bcatégories?\s+fibrées?\b',
 '$=$ (his sign for même): de $=$, le $=$, lui-$=$':r'\$=\$|\\(?:overline|bar)\s*\{?(?:\\mathrm\{?)?m|\\=\{m\}',
 'ssi; sss':r'\b(?:ssi|sss)\b|\bsi\s+et\s+seulement\s+si\b',
 'tt, tte, ts, tts, tjrs, tjs':r'\b(?:tt|tte|ttes|ts|tts|tjrs|tjs)\b',
 'pt, pts':r'\bpts?\.?\b',
 'élt, él.':r'\b(?:élts?|él[.])',
 'mb (membre)':r'\bm(?:b|br?)s?\.?\b|\bmembres?\b',
 'hom, isom, autom, endom (his abbreviations, lower case)':r'\b(?:hom|isom|autom|endom)\.?\b',
 "l'ens., ens.":r"\bens\.|\bl['’]ens\b",
 'rev.':r'\brev\.',
 'car.':r'\bcar\.',
 'néc., gén., loc., can., alg., géom., top.':r'\b(?:néc|gén|loc|can|alg|géom|top)\.',
 'syst., comp., conn., équiv., hyp., quelc., dém.':r'\b(?:syst|comp|conn|équiv|hyp|quelc|dém)\.',
 'th., cor., prop., lemme, scholie, rem.':r'\b(?:th\.|cor\.|prop\.|lemmes?\b|scholies?\b|rem\.)',
 'cqfd, c.q.f.d.':r'\b(?:cqfd|c\.q\.f\.d\.)',
 'N.B., NB':r'\b(?:N\.B\.|NB)\b',
 'i.e., cf., resp., e.g.':r'\b(?:i\.e\.|cf\.|resp\.|e\.g\.)',
 'p. ex., p.ex., par ex.':r'\b(?:p\.\s?ex\.|par\s+ex\.)',
 'p.r. (par rapport à)':r'\bp\.r\.|\bpar\s+rapport\s+à\b',
 'ss-, s-gr (sous-)':r'\b(?:ss-|s-gr|sous-)',
 '½ before a word':r'½|\\frac\s*\{?1\}?\s*\{?2\}?|\\frac12',
 'abbreviation endings written as superscripts (rel$^t$, mutuellem$^t$, p$^t$, biuniv.$^{\\mathrm t}$)':r'\w(?:\$|\\textsuperscript\{)[^\n]{0,20}\^|\w\\textsuperscript\{',
 'rat/K, rat./K':r'\brat\.?/',
 'topos (pl.)':r'\btopos\b',
 'faisceau, préfaisceau':r'\b(?:pré)?faisceaux?\b',
 'limite inductive, limite projective (stacks, Longue Marche, stratified, forms)':r'\blim(?:ites?|\.)\s+(?:inductiv(?:es?|ement)|projectiv(?:es?|ement)|ind\.?|proj\.?)',
 'limite inductive, limite projective (motives, EGA/SGA, groups)':r'\blim(?:ites?|\.)\s+(?:inductiv(?:es?|ement)|projectiv(?:es?|ement)|ind\.?|proj\.?)',
 'filtrant (stacks, Longue Marche, stratified, forms)':r'\bfiltrant(?:e?s?)\b',
 'filtrant (motives, EGA/SGA, groups)':r'\bfiltrant(?:e?s?)\b',
 'foncteur fibre':r'\bfoncteurs?\s+fibres?\b',
 'pleinement fidèle':r'\bpleinement\s+fidèles?\b',
 'ensemble ordonné':r'\bensembles?\s+ordonnés?\b',
 'somme amalgamée':r'\bsommes?\s+amalgamées?\b',
 'équivalence faible, fibration, cofibration, modèle fermé':r'\b(?:équivalences?\s+faibles?|(?:co)?fibrations?|modèles?\s+fermés?)\b',
 'Gr-catégorie, Gr-champ':r'\bGr[- ](?:catégories?|champs?)\b',
 'catégorie de Picard (stricte)':r'\bcatégories?\s+(?:de\s+)?Picard\b',
 '⊗-catégorie, catégorie tensorielle':r'⊗-catégories?|\\otimes[^\n]{0,8}catégories?|\bcatégories?\s+tensorielles?\b',
 'réseau (motives, Hodge theory)':r'\bréseaux?\b',
 'réseau (geometry of forms, topology)':r'\bréseaux?\b',
 'schéma en groupes':r'\bschémas?\s+en\s+groupes\b',
 'fpqc, fppf, fidèlement plat quasi-compact (topologie)':r'\b(?:fpqc|fppf)\b|\bfidèlement\s+plats?\s+quasi[- ]compacts?\b',
 'localement noethérien, loc. noeth.':r'\b(?:localement|loc\.)\s+(?:noethériens?|noeth\.)',
 'épinglage, épinglé':r'\bépingl(?:ages?|ées?|és?)\b',
 'sous-groupe distingué; sous-groupe invariant':r'\bsous[- ]groupes?\s+(?:distingués?|invariants?)\b',
 'variété abélienne':r'\bvariétés?\s+abéliennes?\b',
 'faisceau inversible':r'\bfaisceaux?\s+inversibles?\b',
 'groupe fondamental, groupoïde fondamental':r'\bgroupe(?:s?|oïdes?)\s+fondamenta(?:l|ux)\b',
 'lacet; groupe à lacets':r'\blacets?\b|\bgroupes?\s+à\s+lacets?\b',
 'action extérieure, groupe extérieur':r'\b(?:actions?\s+extérieures?|groupes?\s+extérieurs?)\b',
 'sommet, arête':r'\b(?:sommets?|arêtes?)\b',
 'MD-graphe, MD-courbe':r'\bMD[- ](?:graphes?|courbes?)\b',
 'm.graphe':r'\bm\.graphes?\b',
 'courbe stable, courbe standart':r'\bcourbes?\s+(?:stables?|standarts?)\b',
 'groupe de Teichmüller, tour de Teichmüller':r'\b(?:groupes?|tours?|groupoïdes?)\s+de\s+Teichmüller\b',
 'modéré, topologie modérée':r'\bmodér(?:é|ée|és|ées)\b|\btopologies?\s+modérées?\b',
 'espace stratifié, strate, stratification':r'\bespaces?\s+stratifiés?\b|\bstrat(?:es?|ifications?)\b',
 'voisinage cônique, conique':r'\b(?:voisinages?\s+)?c[oô]niques?\b',
 'tube, cylindrique, bord':r'\b(?:tubes?|cylindriques?|bords?)\b',
 'lieu (of a contrée)':r'\blieux?\b',
 'raffinement, raffiner':r'\braffin(?:ements?|er|e|es|ent|és?|ées?)\b',
 'pseudo-tronçon, ps.':r'\bpseudo[- ]tronçons?\b|\bps\.',
 'norme, convexe, suite croissante':r'\b(?:normes?|convexes?|suites?\s+croissantes?)\b',
 'espace de Hilbert, opérateur de Fredholm, classe de Schatten':r'\b(?:espaces?\s+de\s+Hilbert|opérateurs?\s+de\s+Fredholm|classes?\s+de\s+Schatten)\b',
}
OVERRIDES.update({
 'objet final':r'\bobjets?\s+fina(?:l|ux)\b',
 'structure de Hodge (mixte)':r'\bstructures?\s+de\s+Hodge\b',
 'groupe de Galois motivique':r'\bgroupes?\s+de\s+Galois\s+motiviques?\b',
 "structure à l'infini":r"\bstructures?\s+à\s+l['’]infini\b",
 'fidèlement plat':r'\bfidèlement\s+plat(?:e?s?)\b',
})
def pattern(term):
 if term in OVERRIDES:return OVERRIDES[term]
 base=re.sub(r'\s*\([^)]*\)','',term).strip()
 parts=re.split(r'\s*[,;]\s*',base)
 patterns=[]
 for part in parts:
  z=re.escape(part).replace(r'\ ',r'\s+')
  if part.endswith('al'):z=z[:-2]+r'(?:al|aux)'
  elif part.endswith('eau'):z+=r'x?'
  elif part.endswith('s'):pass
  else:z+=r's?'
  patterns.append(r'(?<!\w)'+z+r'(?!\w)')
 return '|'.join(patterns)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source',default=str(ROOT.parent/'source'));a=ap.parse_args();source=Path(a.source)
 entries=list(csv.DictReader(open(source/'terms/GLOSSARY_EN_ARCHIVE.tsv',encoding='utf-8'),delimiter='\t'))
 patterns=[re.compile(pattern(e['french']),re.I) for e in entries]
 patternrows=[];matches=[];counts=collections.Counter();pages=collections.defaultdict(set)
 states={r['page']:r for r in csv.DictReader(open(source/'records/PAGES.tsv'),delimiter='\t')}
 for i,(entry,rx) in enumerate(zip(entries,patterns),2):
  patternrows.append([i,entry['french'],entry['english'],entry['family or cotes'],rx.pattern])
 for fp in sorted((source/'french').rglob('*.tex')):
  ep=ROOT/'english_new'/fp.relative_to(source/'french');fr=fp.read_text().splitlines();en=ep.read_text().splitlines() if ep.exists() else []
  for ln,line in enumerate(fr,1):
   if line.lstrip().startswith('%'):continue
   for i,(entry,rx) in enumerate(zip(entries,patterns),2):
    hits=list(rx.finditer(line))
    if hits:
     counts[i]+=len(hits);pages[i].add(fp.stem)
     matches.append([i,fp.stem,ln,' | '.join(m.group() for m in hits),line,en[ln-1] if ln<=len(en) else '',entry['english'],'source English: preserve' if states[fp.stem]['state of the English']=='already English' else 'paired semantic review in PAGE_REVIEW.tsv'])
 coverage=[[i,e['french'],e['english'],counts[i],len(pages[i]),'searched: no occurrences' if not counts[i] else 'paired concordance available'] for i,e in enumerate(entries,2)]
 write('validation/GLOSSARY_SEARCH_PATTERNS.tsv',['glossary row','French entry','English rule','family','expanded French search regex'],patternrows)
 write('validation/GLOSSARY_CONCORDANCE.tsv',['glossary row','page','line','French form matched','French line','English line','glossary rule','review route'],matches)
 write('validation/GLOSSARY_COVERAGE.tsv',['glossary row','French entry','English rule','occurrences','pages','status'],coverage)
 familyrows=[]
 byterm={e['french']:i for i,e in enumerate(entries,2)}
 for gp in sorted((source/'terms').glob('glossary_of_family_*.txt')):
  for ln,line in enumerate(gp.read_text().splitlines(),1):
   if not line.startswith('- ') or ' -> ' not in line:continue
   fr,en=line[2:].split(' -> ',1);i=byterm.get(fr)
   if i is None:raise ValueError('Family term missing from archive concordance: '+fr)
   familyrows.append([gp.name,ln,fr,en,i,pattern(fr),counts[i],len(pages[i])])
 write('validation/GLOSSARY_FAMILY_CROSSWALK.tsv',['family glossary','source line','French entry','family English rule','archive glossary row','expanded French search regex','corpus occurrences','corpus pages'],familyrows)
 print(json.dumps({'entries':len(entries),'family_entries_verified':len(familyrows),'occurrences':sum(counts.values()),'paired_rows':len(matches),'pages':len({r[1] for r in matches})}))
if __name__=='__main__':main()
