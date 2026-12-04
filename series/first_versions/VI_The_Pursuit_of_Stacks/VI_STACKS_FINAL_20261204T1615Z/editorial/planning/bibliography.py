"""Assemble work-level references. Preserve claim locators and distinguish editions."""
from pathlib import Path
import csv,re,unicodedata as ud,collections,hashlib
W=Path('work'); E=W/'editorial'
def read(p):
 with p.open(encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
def norm(value):
 return re.sub('[^a-z0-9]','',ud.normalize('NFKD',value).encode('ascii','ignore').decode().lower())
def esc(s):
 if '$' in s or r'\zeta_5' in s or 'Alp' in s and chr(92) in s:
  s = s.replace(r'\zeta_5', 'ζ₅').replace(r'\ell^2','ℓ²').replace(r'\mathbb{Q}(\sqrt{-3})','ℚ(√−3)').replace(r'Alp\"oge','Alpöge').replace('2^{o(n)}','2⁽ᵒ⁽ⁿ⁾⁾').replace('$','')
 s = s.replace('ℓ²','Ψ').replace('2⁽ᵒ⁽ⁿ⁾⁾','Ξ').replace('ζ₅','Φ').replace('ℚ(√−3)','Χ')

 # Render supplied inline math deliberately; all other title characters are text.
 tokens={'Ψ':r'\(\ell^2\)','Ξ':r'\(2^{o(n)}\)','Φ':r'\(\zeta_5\)','Χ':r'\(\mathbb{Q}(\sqrt{-3})\)','$L$':'L','$2^{o(n)}$':r'\(2^{o(n)}\)','ℓ²':r'\(\ell^2\)','Θ':r'\(\Theta\)','Γ':r'\(\Gamma\)','≠':r'\(\ne\)','²':r'\({}^2\)','³':r'\({}^3\)','&':r'\&','_':r'\_','%':r'\%','#':r'\#','∂':r'\(\partial\)','∞':r'\(\infty\)','−':'-'}
 s=s.replace('--','–').replace('$2^{o(n)}$','2^o(n)').replace('$2^{n/2}$','2^(n/2)').replace('$L$','L').replace('\\Omega','omega').replace('$','')
 return ''.join(tokens.get(c,c) if c not in '{}^~' else {'^':r'\textasciicircum{}','~':r'\textasciitilde{}','{':r'\{','}':r'\}'}[c] for c in s)
cat=read(Path('source/library/CATALOGUE.tsv'))
aliases={}
def unify(key,pattern,title):
 aliases[key]=(re.compile(pattern,re.I),title)
unify('sga4main',r'Grothendieck, Alexander and Verdier.*Topos|Théorie des topos et cohomologie étale.*Exposé IV|Exposé IX · 2|SGA 4, Exposé VI','M. Artin, A. Grothendieck and J.-L. Verdier (eds.), Théorie des topos et cohomologie étale des schémas (SGA 4), Exposés IV, VI and IX')
unify('stacks',r'^The Stacks Project','The Stacks Project Authors, The Stacks Project')
unify('quillenK',r'Higher algebraic K-theory:? I$','Daniel Quillen, Higher algebraic K-theory I')
unify('dold',r'Homology of symmetric products','Albrecht Dold, Homology of symmetric products and other functors of complexes')
unify('deriv',r'Derivators, pointed derivators','Moritz Groth, Derivators, pointed derivators and stable derivators')
unify('riehlcontext',r'Category Theory in Context','Emily Riehl, Category Theory in Context')
unify('kellybasic',r'Basic concepts of enriched','G. M. Kelly, Basic Concepts of Enriched Category Theory')
unify('cisinski2006',r'Les préfaisceaux comme modèles','Denis-Charles Cisinski, Les préfaisceaux comme modèles des types d’homotopie')
unify('maltbook',r'La théorie de l.homotopie de Grothendieck','Georges Maltsiniotis, La théorie de l’homotopie de Grothendieck')
unify('hua',r'Michel Hua,','Michel Hua, Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes')
unify('notebooks',r'Grothendieck, manuscript witness','Alexander Grothendieck, Montpellier working manuscripts')
unify('dernotes',r'Les Dérivateurs, Cahier','Alexander Grothendieck, Les Dérivateurs')
unify('linearproject',r'^Linearization project \(in preparation\)|Grothendieck.s linearization of homotopy types','Series VI project, Grothendieck’s linearization of homotopy types: all weak test categories, and a counterexample to the general statement')
unify('pdproject',r'^Grothendieck.s conjectures on divided-power de Rham theories|Series VI project, Grothendieck.s conjectures on divided-power de Rham theories','Series VI project, Grothendieck’s conjectures on divided-power de Rham theories')
unify('cp2project',r'Small finite models of the complex projective plane','Series VI project, Small finite models of the complex projective plane after Ben-Bassat')
unify('fundloc',r'Weak fundamental localizers that are not fundamental','Series VI project, Weak fundamental localizers that are not fundamental localizers, and Corollaire 7.7.2 of Grothendieck’s Les Dérivateurs')
unify('eucl',r'Euclidean prices for tensors and graphs','Tejasvi Singh Tomar, Euclidean prices for tensors and graphs')
unify('ISP',r'counterexample to the invariant subspace problem','Claude (Anthropic), A counterexample to the invariant subspace problem on ℓ²')
unify('Thom',r'Quelques propriétés globales','René Thom, Quelques propriétés globales des variétés différentiables')
unify('Beke',r'Sheafifiable homotopy model categories','Tibor Beke, Sheafifiable homotopy model categories')
unify('Banu',r'Cofibrations in homotopy theory','Andrei Rădulescu-Banu, Cofibrations in homotopy theory')
unify('DwyerKan',r'Function complexes in homotopical algebra','W. G. Dwyer and D. M. Kan, Function complexes in homotopical algebra')
unify('Hovey',r'^.*?, Model Categories$','Mark Hovey, Model Categories')
unify('Hatcher',r', Algebraic Topology$','Allen Hatcher, Algebraic Topology')
unify('mandell',r'Cochains and homotopy type','Michael A. Mandell, Cochains and homotopy type')
unify('milnorstasheff',r'Characteristic Classes','John W. Milnor and James D. Stasheff, Characteristic Classes')
unify('Brown1973',r'Abstract homotopy theory and generalized sheaf cohomology','Kenneth S. Brown, Abstract homotopy theory and generalized sheaf cohomology')
unify('thomason1979',r'Homotopy colimits in the category of small categories','R. W. Thomason, Homotopy colimits in the category of small categories')
unify('thomason1980',r'Cat as a closed model category','R. W. Thomason, Cat as a closed model category')
unify('Horel',r'Binomial rings and homotopy theory','Geoffroy Horel, Binomial rings and homotopy theory')
unify('sg1',r'Revêtements étales et groupe fondamental','Alexander Grothendieck et al., Revêtements étales et groupe fondamental (SGA 1)')
rows=[]
for p in [E/'LITERATURE_algebra.tsv',E/'LITERATURE_descent.tsv',E/'LITERATURE_topos.tsv',E/'records-by-author/R-literature.tsv',E/'LITERATURE_root-supplement.tsv',E/'LITERATURE_context.tsv']:
 rows.extend(read(p))
def add(work,statement_used,section,where_read):
 rows.append(dict(work=work,statement_used=statement_used,section=section,where_read=where_read))
# Named research manuscripts are grouped as works, while their theorem-specific
# locators and the archive entries are preserved in RESULTS_CITED and READING.
project=read(Path('source/ours/PAPERS.tsv'))
resultrows=read(W/'RESULTS_CITED.tsv')
labels=read(E/'result-sources/SOURCE_LOCATORS.tsv')
for k,w in [(x['key'],x['title']) for x in project]+[('VOL_II_HOMOTOPY_I_linearization','Grothendieck’s linearization conjecture for weak test categories'),('VOL_II_HOMOTOPY_II_colimits','Grothendieck’s total asphericity and exact colimits: Coefficient rings, finite substructures and truncated homotopy types')]:
 loc=[l for l in labels if l['manuscript']==k]
 rr=[l for l in resultrows if l['id'].startswith(k+'/') or (k=='VOL_II_HOMOTOPY_II_colimits' and (l['id'].startswith('COL-') or l['id'].startswith('thm-col-'))) or (k=='E_II_COTE136' and 'divided-power de Rham theories' in l['paper'])]
 if not rr:continue
 numbered='; '.join(dict.fromkeys(l['theorem'] for l in rr))
 sections=' '.join(dict.fromkeys(l['section'] for l in rr))
 files=' ; '.join(dict.fromkeys(l['source'].removeprefix('source/') for l in loc))
 if k=='VOL_II_HOMOTOPY_II_colimits':files='volumes/VOL_II_HOMOTOPY/papers/VOL_II_HOMOTOPY_II_colimits/ (numbered source chapters)'
 w=w.replace('S^2 v S^4','S² ∨ S⁴').replace(' v S',' ∨ S')
 add('Series VI project, '+w,numbered+'. Full statement, status and proof step for each numbered result in RESULTS_CITED.tsv.',sections,files)
fieldnotes=read(E/'records-by-author/R-field.tsv')+read(E/'FIELD_algebra.tsv')+read(E/'FIELD_topos.tsv')
for r in read(Path('source/field/HEXAGON.tsv')):
 no=r['id']; ff=[f for f in fieldnotes if f['source']==no]
 if not ff or no=='2611.00017':continue
 f=ff[0]; by=r['authors'].replace(';',' and ')
 if by.startswith('this project'):by='Series VI project'
 add(by+', '+r['title'],f['how_checked'],f['section_or_why'],'field/hexagon/'+no+'v'+r['version']+'/ ; https://hexagonmath.org/'+no)
use=collections.defaultdict(lambda:dict(names=[],stat=[],secs=[],where=[]))
def cleanname(s):
 replacements={'Grothendieck, Alexander,':'Alexander Grothendieck,','McCord, Michael C.,':'Michael C. McCord,','Spaltenstein, N.,':'N. Spaltenstein,','Milnor, John W.,':'John W. Milnor,','Maltsiniotis, Georges,':'Georges Maltsiniotis,','Dwyer, William G. and Kan, Daniel M.,':'William G. Dwyer and Daniel M. Kan,','Gabriel, Pierre and Zisman, Michel,':'Pierre Gabriel and Michel Zisman,'}
 for a,b in replacements.items():s=s.replace(a,b)
 return re.sub(r'\s+',' ',s.strip())
for row in rows:
 raw=cleanname(row['work']); canon=raw; key=None
 for alias,(pattern,name) in aliases.items():
  if pattern.search(raw):key,canon=alias,name;break
 if key is None:
  # Use the title rather than the spelling or initials of its authors.
  stem=raw.split(', ',1)[-1]
  if raw.startswith(('RiemannMasullo,','Anthropic,','OpenAI,','Google DeepMind,')):stem=raw
  key=norm(stem)
 bucket=use[key]
 for name,val in [('names',canon),('stat',row['statement_used']),('where',row['where_read'])]:
  if val and val not in bucket[name]:bucket[name].append(val)
 for sec in re.findall(r'sec:[\w-]+',row['section']):
  if sec not in bucket['secs']:bucket['secs'].append(sec)
def authors_title(name):
 mult={'Dean Cureton, Jesse Thorner':'Dean Cureton and Jesse Thorner','Christopher Frei, Wataru Kai':'Christopher Frei and Wataru Kai','Pol van Hoften, Jack Sempliner':'Pol van Hoften and Jack Sempliner','Josh Alman, Mateusz Michałek, Virginia Vassilevska Williams':'Josh Alman, Mateusz Michałek and Virginia Vassilevska Williams','Jiří Adámek, Václav Koubek and Jan Reiterman':'Jiří Adámek, Václav Koubek and Jan Reiterman','Alexander S. Kechris, Vladimir G. Pestov and Stevo Todorčević':'Alexander S. Kechris, Vladimir G. Pestov and Stevo Todorčević','M. Artin, A. Grothendieck and J.-L. Verdier (eds.)':'M. Artin, A. Grothendieck and J.-L. Verdier (eds.)','M. Lieberman, J. Rosický and S. Vasey':'M. Lieberman, J. Rosický and S. Vasey'}
 for a,display in mult.items():
  if name.startswith(a+', '):return display,name[len(a)+2:]
 if ', ' in name:return tuple(name.split(', ',1))
 return '',name
def keyinfo(k,b):
 name=b['names'][0]
 by,title=authors_title(name)
 year=''
 tag=re.search(r'\b(2[0-9]{3}\.\d{5})(?:v\d+)?',name+' '+b['where'][0])
 if tag:
  year='20'+tag.group(1)[:2]
  if 'Hexagon' in name:title=re.sub(r', Hexagon.*$','',title)
 if not year:
  match=re.search(r'library/([^/ ]+)',b['where'][0])
  if match:
   yy=re.search(r'(?:(?:18|19|20)\d{2})',match[1]);year=yy[0] if yy else ''
 years={'sga4main':'1972–1973','quillenK':'1973','dold':'1958','deriv':'2013','riehlcontext':'','kellybasic':'1982','cisinski2006':'2006','maltbook':'2005','hua':'2026','Thom':'1954','Beke':'2000','Banu':'2006','DwyerKan':'1980','Hovey':'1999','Hatcher':'2002','mandell':'2006','milnorstasheff':'1974','Brown1973':'1973','thomason1979':'1979','thomason1980':'1980','Horel':'2024','sg1':'1971','eucl':'2026'}
 year=years.get(k,year)
 if not year and ('sec:field-context' in b['secs'] or by=='Series VI project'):year='2026'
 if not year:
  checked={'Adámek, Václav Koubek': '1981','Hirschhorn':'2003','Charles A. Weibel, The K-book':'2013','Charles A. Weibel, An Introduction':'1994','George S. Rinehart':'1963','Huebschmann':'2013','Hubička and Jaroslav':'2019','Kechris, Vladimir':'2005','Isbell and Barry':'1974','Chachólski':'2002','Bhattacharya and Nitu':'2026','Friedlander, The Stable Adams':'2026'}
  year=next((value for token,value in checked.items() if token in name),'')

 prefix=norm((by or 'reference').split(' and ')[0].split()[-1])[:19]
 code=prefix+'-'+hashlib.sha256(k.encode()).hexdigest()[:7]
 return by,title,year,code
items=[]
for k,b in use.items():
 by,title,yr,code=keyinfo(k,b)
 sec=' '.join(b['secs']);assert sec and b['where'] and b['stat'],(k,b)
 public=next((u for w in b['where'] for u in re.findall(r'https?://[^ ;,|)]+',w)),None)
 if not public:
  for w in b['where']:
   key=re.search(r'library/([\w-]+)',w)
   if key:
    public=next((r['source_url'] for r in cat if r['key']==key[1] and r['source_url']),None)
   if public:break
 items.append((k,b,by,title,yr,code,public))
items.sort(key=lambda t:(norm((t[2].split(' and ')[0].split(',')[0].split() or [''])[ -1]),norm(t[3])))
with (W/'LITERATURE.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['work','statement_used','section','where_read'])
 for k,b,by,title,yr,code,url in items:
  w.writerow([b['names'][0],' | '.join(b['stat']),' '.join(b['secs']),' | '.join(b['where'])])
bib=[];tex=[r'\chapter{Bibliography}\label{sec:bibliography}',r'\begingroup\small\raggedright\setlength{\parindent}{0pt}\setlength{\parskip}{3.2pt}']
for k,b,by,title,yr,code,url in items:
 field='\n  title = {{'+esc(title)+'}}'
 if by:field+=',\n  author = {{'+esc(by)+'}}'
 if yr:field+=',\n  year = {'+yr+'}'
 if url:field+=',\n  url = {'+url+'}'
 bib.append('@misc{'+code+','+field+'\n}\n')
 cite=(esc(by).rstrip('.')+'. ' if by else '')+r'\emph{'+esc(title)+r'}.'
 if yr:cite+=' '+esc(yr)+'.'
 if url:
  cleaned=url.rstrip('.').replace('%',r'\%').replace('#',r'\#')
  cite+=' '+r'\href{'+cleaned+r'}{Source}.'
 tex.append(cite+r'\par')
tex.append(r'\endgroup')
(W/'POST.bib').write_text('\n'.join(bib))
(W/'bibliography.tex').write_text('\n'.join(tex)+'\n')
print('Work records:',len(items))
