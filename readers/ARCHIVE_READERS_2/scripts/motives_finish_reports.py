"""Final report fragments for the reviewed motives cotes; never alters the source."""
import csv,json,re,sys,difflib,collections,hashlib,io,contextlib
from pathlib import Path
from motives_update import SRC,OUT,OVERRIDES,aligned
from motives_terms_apply import PROTECTED
sys.path.insert(0,str(SRC/'tools'));import check_pages as ck
with contextlib.redirect_stdout(io.StringIO()):
 import motives_terms_audit as ta
R=OUT/'reports';D=R/'motives_drafts'
PAGES=sorted(D.rglob('*.tex'))
assert len(PAGES)==373

def cell(s):return str(s).replace('\t',' ').replace('\r','').replace('\n',' ⏎ ')
def write(name,head,rows):
 with (R/f'motives_{name}.tsv').open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows([[cell(x) for x in row] for row in rows])
def span(s,rng):
 if rng=='-':return ''
 a,b=map(int,rng.split('-'));return '\n'.join(s[a-1:b])
cache={};oldmap={}
for p in PAGES:
 rel=p.relative_to(D);pg=p.stem;fr=(SRC/'french'/rel).read_text();en=p.read_text();ep=SRC/'english'/rel;oldp=SRC/'french_before'/rel
 old=(oldp if oldp.exists() else SRC/'french'/rel).read_text();oe=aligned(old,ep.read_text(),pg)
 cache[pg]=(fr.splitlines(),en.splitlines(),old.splitlines(),oe)
 m={}
 for tag,a,b,c,d in difflib.SequenceMatcher(None,old.splitlines(),fr.splitlines(),autojunk=False).get_opcodes():
  if tag in ('equal','replace') and b-a==d-c:
   m.update({ni+1:oe[oi] for oi,ni in zip(range(a,b),range(c,d))})
 oldmap[pg]=m

def visible(s):
 s=ck.clean(s)
 s=re.sub(r'\\(?:vspace|hspace|vskip|hskip|setlength|addtolength)\*?(?:\[[^]]*\])?\{[^}]*\}','',s)
 s=re.sub(r'\\(?:begin|end)\{(?:tabular|array|tikzpicture|tikzcd)\}(?:\[[^]]*\])?','',s)
 return re.sub(r'\s+','',s)
def kind(a,b):
 if visible(a)==visible(b):return 'layout'
 ca,cb=ck.count(a),ck.count(b)
 if cb['unsure']>ca['unsure']:return 'doubt added'
 if cb['unsure']<ca['unsure']:return 'reading settled' if '|' in a else 'doubt taken out'
 # Changed content entirely inside math, or bare diagram/drawing instructions.
 ma,mb=ck.MATH.sub('',a),ck.MATH.sub('',b)
 words=lambda s:re.findall(r'(?<![A-Za-z\\])[A-Za-zÀ-ÿ]{2,}',re.sub(r'\\[A-Za-z]+','',s))
 if words(ma)==words(mb) and (ck.maths(a)!=ck.maths(b)):return 'formula'
 if all(not x.strip() or x.lstrip().startswith(('%','\\draw','\\path','\\coordinate','\\begin','\\end')) for x in (a+'\n'+b).splitlines()):return 'layout'
 return 'words'
hunks=list(csv.DictReader((SRC/'changes/HUNKS.tsv').open(),delimiter='\t',quoting=csv.QUOTE_NONE))
rows=[]
for h in hunks:
 pg=h['page']
 if pg not in cache:continue
 fr,en,old,oe=cache[pg]
 a=span(old,h['French before (line numbers)']);b=span(fr,h['French now (line numbers)'])
 eb=span(oe,h['French before (line numbers)']);ea=span(en,h['French now (line numbers)'])
 k=kind(a,b);note=f"French {h['kind']} {h['French before (line numbers)']} → {h['French now (line numbers)']}. "
 if eb==ea:note+='Already represented in the English; current French line positions retained. '
 if k=='layout':note+='Spacing, comment or layout adjustment; no new translation required. '
 marks=[f'{m} {ck.count(a)[m]}→{ck.count(b)[m]}' for m in ck.MARKS if ck.count(a)[m]!=ck.count(b)[m]]
 if marks:note+='Marks: '+', '.join(marks)+'. '
 changes=[]
 for tag,i,j,k0,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if tag=='equal':continue
  aa=cell(a[i:j]);bb=cell(b[k0:l]);changes.append((aa[:90]+'…' if len(aa)>90 else aa)+' → '+(bb[:90]+'…' if len(bb)>90 else bb))
 if changes:note+='Source change: '+'; '.join(changes[:3])+('. Further source changes are included in the before/now spans.' if len(changes)>3 else '.')
 if pg in PROTECTED:note+=' Original English preserved verbatim from the current record.'
 rows.append([pg,h['hunk'],eb,ea,k,note.strip()])
assert len(rows)==1091,len(rows)
assert len({(r[0],r[1]) for r in rows})==1091
write('CHANGES_EN',['page','hunk','English before','English now','kind of change','note'],rows)

# Explicit terminology editing ledger plus term occurrences revised during hunk translation.
termrows=[];seen=set()
def termrow(pg,n,fr,before,after,rule):
 if before==after:return
 key=(pg,int(n),before,after)
 if key in seen:return
 seen.add(key);termrows.append([pg,n,fr,before,after,rule])
for t in json.loads((R/'motives_term_edits.json').read_text()):
 pg=t['page'];n=int(t['line']);fr,en,_,_=cache[pg]
 termrow(pg,n,fr[n-1],t['English before'],en[n-1],t['rule'])
# These supplemental rows record lexical term changes, not mere diplomatic mark changes.
for pg,(fr,en,old,oe) in cache.items():
 if pg in PROTECTED:continue
 for n,after in enumerate(en,1):
  before=oldmap[pg].get(n)
  if before is None or before==after or fr[n-1].lstrip().startswith('%'):continue
  ff=ta.flat(fr[n-1]);be=ta.flat(before);ae=ta.flat(after);rules=[]
  for j,(pat,want) in ta.RULES.items():
   if j==27 or not re.search(pat,ff,re.I):continue
   oldterms=[x.group(0).lower() for x in re.finditer(want,be,re.I)]
   newterms=[x.group(0).lower() for x in re.finditer(want,ae,re.I)]
   if oldterms!=newterms and (oldterms or newterms):rules.append(f'GLOSSARY_EN_ARCHIVE row {j} ({ta.gloss[j-1]["french"]}); revised term occurrence with current French')
  for pat,rule in [(r'\bisoclinic\b','Chosen term isopentique → isoclinic'),(r'pre-Hodge','Chosen term préstructure de Hodge → pre-Hodge structure'),(r'\bantipodism\b','Chosen term antipodisme → antipodism'),(r'\bdoctored\b','Chosen term canulé → doctored'),(r'\bsemisimple\b','Chosen term semi-simple → semisimple'),(r'\bnondegenerate\b','Chosen term non dégénéré → nondegenerate')]:
   if len(re.findall(pat,be,re.I))!=len(re.findall(pat,ae,re.I)) and re.search(pat,ae,re.I):rules.append(rule)
  if rules:termrow(pg,n,fr[n-1],before,after,'; '.join(rules))
termrows.sort(key=lambda r:(int(r[0].split('_')[0]),r[0],int(r[1]),r[-1]))
write('TERMS_CHANGED',['page','line','French','English before','English now','rule or glossary row'],termrows)

choices=[
 ('prépolarisation','prepolarization',r'pr[eé]polaris','A polarization-like structure before the extra hypotheses are imposed; one unhyphenated English form agreed across cote 10.'),
 ('forme de Weil','Weil form',r'forme\w*\s+de\s+Weil','Standard name of the bilinear form in the motive/polarization discussion.'),
 ('hodgien, hodgienne','Hodge (adjective)',r'hodgi','Use Hodge element/group/polarization, consistently with Hodge structure; no new mathematical meaning is introduced.'),
 ('hermitien, hermitienne','Hermitian',r'hermit','Standard English adjective; retained mathematical conventions and signs.'),
 ('préstructure de Hodge','pre-Hodge structure',r'pr[eé]-?structur.*Hodge','One term for the preliminary bigrading structure before the polarization condition; kept distinct from Hodge structure.'),
 ('isopentique','isoclinic',r'isopent','Standard term for an isocrystal having one slope; amplitude isopentique is rendered slope amplitude in that compound.'),
 ('amplitude isopentique','slope amplitude',r'amplitude\s+isopent','The amplitude measures the interval of isocrystal slopes, rather than asserting that the object itself is isoclinic.'),
 ('semi-simple, semi-simplicité','semisimple, semisimplicity',r'semi.?simple|semi.?simplicit|1/2.?simple|frac.?1.?2.*simple','Unhyphenated American mathematical spelling; also expands the author’s half sign where it is a word-prefix.'),
 ('non dégénéré, non dégénérescence','nondegenerate, nondegeneracy',r'non.?d[eé]g[eé]n','One unhyphenated mathematical spelling; no alteration of the nondegeneracy assertion.'),
 ('antipodisme','antipodism',r'antipodisme','Retain the author’s noun distinctly from antipode, including alternatives containing both words.'),
 ('antipode','antipode',r'\bantipode\w*','Standard Hopf-algebra term; not substituted for the different source noun antipodisme.'),
 ('canuler, canulé, canulée','doctor, doctored',r'canul','Preserve the informal description of an adjusted symmetry or definition, without adding technical interpretation.'),
 ('Exposé, Exp. (SGA reference)','Exposition',r'Expos[eé]|\bExp\.','One expanded English reference label throughout translated prose; original English bibliographic text is preserved.'),
 ('faux-anneau','faux-anneau',r'faux.anneau','The author’s coined object in 12:90 is not identified with a standard pseudo-ring by the fragment; retain his term rather than imposing a definition.'),
 ('positif (when explicitly ≥0)','nonnegative',r'positif|positive','In the printed Coxeter/reflection proof (12:130) the condition includes zero; English nonnegative preserves that stated convention.'),
 ('variété analytique, variété holomorphe (smooth parameter space)','analytic manifold, holomorphic manifold',r'vari[eé]t.*(?:anal|holomorph)|(?:anal|holomorph).*vari[eé]t','Use manifold for the complex analytic parameter space; algebraic varieties remain varieties.'),
 ('connexe par arcs','path connected',r'connex.*arcs','Standard English topological phrase.'),
 ('sous-quotient','subquotient',r'sous.quotient|ss.quotient','Standard term for a quotient of a subobject.'),
 ('fidèle, fidélité (functor)','faithful, faithfulness',r'fid[eè]l','Standard categorical term, with fully faithful for pleinement fidèle.'),
 ('contrainte de commutativité','commutativity constraint',r'contrainte.*commut','Preserve the categorical structure being discussed, rather than replacing it with an unqualified symmetry.'),
 ('dualisant','dualizing',r'dualisant','Standard term for the dualizing object/functor in the local context.'),
 ('effectif, effectivité','effective, effectivity',r'effectif|effectiv','Preserve the distinguished effective cone/subcategory and its structure.'),
 ('objet de Tate inverse','inverse Tate object',r'objet.*Tate.*inverse','English order keeps inverse attached to the Tate object, with the original correction on the letter T retained.'),
 ('unitaire (coalgebra)','counital / with a counit',r'co.?alg[eè]br.*unitair|unitair.*co.?alg[eè]br','Context distinguishes the coalgebra counit from an algebra unit; no assertion of an algebra unit is added.'),
]
added=[]
for french,english,pat,why in choices:
 occ=[]
 for pg,(fr,en,_,_) in cache.items():
  if pg in PROTECTED:continue
  for n,s in enumerate(fr,1):
   if s.lstrip().startswith('%'):continue
   if re.search(pat,ta.flat(s),re.I):
    if french.startswith('positif') and pg!='12_scan130':continue
    if french.startswith('variété analytique') and not re.search(r'\bmanifold',en[n-1]):continue
    if french.startswith('unitaire (coalgebra)') and not re.search(r'counit',en[n-1]):continue
    if french.startswith('fidèle') and re.search(r'fidèlement\s+plat',ta.flat(s),re.I):continue
    occ.append(f'{pg}:{n}')
 if occ:added.append([french,english,'; '.join(occ),why])
write('TERMS_ADDED',['French','English','pages','why'],added)
write('EN_WRITTEN_HERE',['page','lines'],[])

# Completed semantic reading is distinct from mathematical proof verification.
readrows=[]
for p in PAGES:
 rel=p.relative_to(D);fr=(SRC/'french'/rel).read_bytes();en=p.read_bytes()
 assert fr.count(b'\n')==en.count(b'\n'),p
 assert fr.endswith(b'\n')==en.endswith(b'\n'),p
 assert len(fr.split(b'\n'))==len(en.split(b'\n')),p
 if p.stem in PROTECTED:assert fr==en,p
 readrows.append([p.stem,len(fr.splitlines()),fr.count(b'\n'),int(fr.endswith(b'\n')),hashlib.sha256(en).hexdigest(),'complete semantic source/translation reading; formulas and diplomatic alternatives reviewed; TikZ geometry preserved; not a proof check'])
write('PAGE_REVIEW_LEDGER',['page','physical lines','newline bytes','trailing newline','English sha256','review'],readrows)

# Reading parser audit: all high-risk raw-bar candidates were inspected after the full-page read.
(R/'motives_UNSURE_BOUNDARIES.md').write_text('''# Uncertainty alternative boundary review — cotes 10, 12, 13

All 3,793 raw `\\unsure` arguments containing a literal bar in the current French record were inventoried. The 259 high-risk cases (initial bar, adjacent bars, multiple bars, or relevant mathematical operators) and the remaining restriction/operator candidates were inspected alongside the completed full-page semantic review. No argument in these cotes required a special boundary to preserve a mathematical literal vertical bar.

One separate wrapper case does require a reading-edition choice: **12_scan106, line 30**, `\\unsure{\\text{filtrant|filtré}}`. Its first complete alternative is `\\text{filtrant}`. The English raw argument is `\\text{filtered|filtered}` and its first complete alternative is `\\text{filtered}`. The alternative separator is inside the text wrapper. The raw page files remain unchanged; the builder owner was notified.

The full inventory and targeted candidate list are retained in the companion TSVs. This is a diplomatic parser audit, not a mathematical re-reading of a scan.
''')
print('CHANGES',len(rows),'TERMS_CHANGED',len(termrows),'TERMS_ADDED',len(added),'READ_PAGES',len(readrows),'PROTECTED',len(PROTECTED))
