from pathlib import Path
import csv,re,json
from topology_merge import PAGES,SRC,OUT
P=OUT/'reports/topology_TERMS_CHANGED.tsv'
HEAD=['page','line','French','English before','English now','rule or glossary row']
rows=list(csv.DictReader(P.open(),delimiter='\t')) if P.exists() else []
SPELL={'fibre':'fiber','fibres':'fibers','fibred':'fibered','fibring':'fibering','neighbourhood':'neighborhood','neighbourhoods':'neighborhoods','centre':'center','centres':'centers','centred':'centered','disc':'disk','discs':'disks','normalisation':'normalization','normalisations':'normalizations','realisation':'realization','realizations':'realizations','factorisation':'factorization','factorisations':'factorizations','generalisation':'generalization','generalisation':'generalization','generalised':'generalized','parametrisation':'parametrization','localisation':'localization','localisations':'localizations','toposes':'topoi','programme':'program','barycentre':'barycenter','favoured':'favored'}
EXACT={'finitistic':'finitist','Scholium':'Scholie','scholium':'scholie','scholia':'scholies','if and only if':'iff','projective limit':'inverse limit','inductive limit':'direct limit','terminal object':'final object',r'poin\textsuperscript{t}':'point',r'morall\textsuperscript{y}':'morally',r'great\textsuperscript{est}':'greatest',r'relativel\textsuperscript{t}':'relatively','ps. segment pieces':'pseudo-segment pieces','ps-segment pieces':'pseudo-segment pieces','ps.segment pieces':'pseudo-segment pieces','ps. tr.':'pseudo-segment pieces','in mod. position':'in tame position',' mod. and ':' tame and ',' is mod in ':' is tame in ',' mod and':' tame and','} mod ': '} tame '}
for p in PAGES:
 if p['state of the English']=='already English':continue
 rel=Path(p['cote'])/(p['page']+'.tex');ep=OUT/'english_new'/rel
 if not ep.exists():continue
 e=ep.read_text();el=e.splitlines();fl=(SRC/'french'/rel).read_text().splitlines();new=[]
 for i,l in enumerate(el):
  b=l;rules=[]
  # Authorial notation in font/operator arguments is not prose spelling.
  # In particular E_{\mathrm{disc.}} means E with the discrete topology.
  protected=[]
  def protect(m):
   protected.append(m.group());return '@@PROTECTEDMATH'+str(len(protected)-1)+'@@'
  l=re.sub(r'\\(?:mathrm|mathit|mathbf|mathsf|mathbb|mathcal|mathfrak|mathscr|operatorname)\{[^{}]*\}',protect,l)
  for a,z in SPELL.items():
   ll=re.sub(r'\b'+re.escape(a)+r'\b',z,l)
   if ll!=l:l=ll;rules.append('American spelling / topos plural')
  for a,z in EXACT.items():
   if a in l:l=l.replace(a,z);rules.append('glossary H/J or notation key')
  fr=fl[i] if i<len(fl) else ''
  if (p['cote'].startswith('156-') or p['cote']=='142') and re.search(r'\blieu[x]?\b',fr) and not re.search(r'(au lieu|a lieu|ont lieu|avoir lieu|y a lieu)',fr):
   ll=re.sub(r'\bplaces\b','loci',l);ll=re.sub(r'\bplace\b','locus',ll)
   if ll!=l:l=ll;rules.append('lieu (of a contrée) → locus')
  if (p['cote'].startswith('156-') or p['cote']=='142') and re.search(r'contrée',fr):
   ll=re.sub(r'\bregions\b','countries',l);ll=re.sub(r'\bregion\b','country',ll)
   if ll!=l:l=ll;rules.append('contrée → country')
  if re.search(r'\bp\.r\.',fr):
   ll=l.replace('relative to','with respect to')
   if ll!=l:l=ll;rules.append('p.r. → with respect to')
  ll=re.sub(r'\bqed\.?','q.e.d.',l)
  if ll!=l:l=ll;rules.append('cqfd / qed → q.e.d. per glossary')
  # Remove full stops belonging only to spelled-out abbreviations, where the source has that abbreviated word.
  for fpat,epat in [(r'\b(?:ps\.\s*tr\.|ps\.tronçons|ps-tronçons)\b','pseudo-segment pieces.'),(r'\bp\.\s*ex\.','for example.'),(r'\bt\.q\.','such that.'),(r'\brel\.','relative.'),(r'\bconn\.','knowledge.'),(r'\bél\.','elementary open set.'),(r'\btop\.\s*can\.','canonical topology.')]:
   if re.search(fpat,fr) and epat in l:l=l.replace(epat,epat[:-1]);rules.append('abbreviation written out without its abbreviation stop')
  for j,arg in enumerate(protected):l=l.replace('@@PROTECTEDMATH'+str(j)+'@@',arg)
  if b!=l:rows.append(dict(zip(HEAD,[p['page'],i+1,fr,b,l,'; '.join(dict.fromkeys(rules))])))
  new.append(l)
 ep.write_text('\n'.join(new)+ ('\n' if e.endswith('\n') else ''))
seen={tuple(str(r[k]) for k in HEAD):r for r in rows}
with P.open('w') as f:w=csv.DictWriter(f,fieldnames=HEAD,delimiter='\t');w.writeheader();w.writerows(seen.values())
print('term changes',len(seen))
