from pathlib import Path
import difflib,re,csv,json,collections,sys
ROOT=Path('/workspace/scratch/11746215f628'); SRC=ROOT/'archive_work'; OUT=ROOT/'final_work'; COTES=['10','12','13']
PATCH=OUT/'reports/motives_patches.json'
OVERRIDES=json.loads(PATCH.read_text()) if PATCH.exists() else {}
# Phrase substitutions supplied after editorial reading, keyed by complete old/new line.

def aligned(old,en,page):
    a=old.splitlines(); b=en.splitlines()
    if len([x for x in a if x.strip()])!=len([x for x in b if x.strip()]):
        if page=='10_scan143':
            # Missing source comment line is restored independently of translated prose.
            pass
        if page not in OVERRIDES.get('aligned',{}):
            raise ValueError(f'ALIGN {page}')
        b=OVERRIDES['aligned'][page]
    it=iter(x for x in b if x.strip());return [next(it) if x.strip() else '' for x in a]

# Math-mode mask, including display spans and tikz environments; text macro contents
# are deliberately unmasked, because French prose there must be translated.
def mathmask(s):
    mask=[False]*len(s)
    pat=r'\$\$.*?\$\$|\$(?:\\.|[^$\\])*\$|\\\[.*?\\\]|\\\(.*?\\\)|\\begin\{(?:tikzpicture|tikzcd)\}.*?\\end\{(?:tikzpicture|tikzcd)\}'
    for m in re.finditer(pat,s,re.S): mask[m.start():m.end()]=[True]*(m.end()-m.start())
    if (s and not any(mask) and re.search(r'\\(?:frac|mathbb|operatorname|longrightarrow|simeq|longmapsto|quad|tag|begin\{array)',s) and not re.search(r'\b(?:pour|est|les|une|dans|Soit|soit|On|sur|avec|donc)\b',s)):
        mask=[True]*len(s)
    for m in re.finditer(r'\\(?:text|textrm|textit|mbox)\s*\{',s):
        d=1;j=m.end()
        while j<len(s) and d:
            if s[j]=='\\':j+=2;continue
            d+= (s[j]=='{')-(s[j]=='}');j+=1
        mask[m.end():j-1]=[False]*(j-m.end()-1)
    return mask

PROSE=re.compile(r'(?<![A-Za-z\\])[A-Za-zÀ-ÿ]{2,}')
ENGLISH_WORDS=set('the a an of in on for to from with and or is are be as by at if then that this these those its their not all every any each some only such let we it which who when where whose have has had same so into onto under over no one two three four five six zero first second third both given finite infinite group groups algebraic canonical total structure Hodge module modules form forms vector space spaces set sets point points field fields category categories tensor functor functors object objects morphism morphisms homomorphism homomorphisms isomorphism isomorphisms identity cohomology exact faithful fully compatible compatibility flat smooth proper rational linear abelian scheme prescheme sheaf sheaves fiber fibers fibered filtered inductive projective limit limits degree degrees grading bigrading weight weights homological theorem proof proposition corollary lemma remark note between quotient subobject subgroup normal invariant connected topology topological real complex analytic continuous positive symmetric alternating bilinear dimension rank representation representations'.split())
MAP={'si':'if','et':'and','ou':'or','de':'of','du':'of the','des':'of the','le':'the','la':'the','les':'the','un':'a','une':'a','dans':'in','sur':'on','par':'by','pour':'for','est':'is','sont':'are','avec':'with','sans':'without','à':'to','au':'to the','aux':'to the','On a':'We have','on a':'we have','on':'one','en':'in','Soit':'Let','soit':'let','donc':'therefore','Donc':'Therefore','groupe':'group','gr.pe':'group','grpe':'group','gpe':'group','ss-gr':'subgroup','s-gr':'subgroup','ss-gr.pe':'subgroup','s-gr.pe':'subgroup','ss-gpe':'subgroup','hom':'homomorphism','isom':'isomorphism','autom':'automorphism','endom':'endomorphism','formé':'formed','famille':'family','foncteurs':'functors','fonctions':'functions','continue':'continuous','autres':'other','connexe':'connected','fini':'finite','fin':'end','fidèle':'faithful','fidele':'faithful','relié':'related','relie':'relates','relé':'relé','composante':'component','compos. de':'component of','polarisables':'polarizable','polarisable':'polarizable','base':'base','poids':'weight','point':'point','p\\textsuperscript{t}':'point','rigidifiée':'rigidified','rigidifiées':'rigidified','rigidifiés':'rigidified','symetrique':'symmetric','symétrique':'symmetric','associée':'associated','associées':'associated','associé':'associated','associés':'associated','où':'where','Une':'A','lisse':'smooth','quelconque':'arbitrary','Noethérien':'noetherian','noethérien':'noetherian','rationnel':'rational','gr':'group','car':'because','car.':'characteristic','composé':'composite','composée':'composite','relatif':'relative','rel.':'relative','Norme':'Norm','Centre':'Center','dim':'dim','im':'im','en particulier':'in particular','c.q.f.d.':'q.e.d.','cqfd':'q.e.d.','oui':'yes','non':'no'}

# Translate only prose fragments inserted by source changes. The ambiguous cases
# are left for explicit editorial overrides, never silently accepted.
def translate_piece(s, mask=None):
    if s in MAP:return MAP[s],True
    if not s:return s,True
    # Strip LaTeX control words from lexical check, not their ordinary arguments.
    work=re.sub(r'\\[A-Za-z@]+','',s)
    words=re.findall(r'[A-Za-zÀ-ÿ]{2,}',work)
    if not words:return s,True
    # Allowed exact source identifiers and typography parameters.
    allow={'mathbb','mathcal','mathrm','mathscr','operatorname','mathbf','text','quad','tag','tikzpicture','tikzcd','array','aligned','equation','align','gather','matrix','center','small','footnotesize','scriptsize','pt','cm','em','ex','baseline','line','width','draw','controls','node','rectangle','circle','scale','overlay','remember','picture','ampersand','replacement','column','sep','row','label','above','below','right','left','anchor','south','north','east','west','at','end','execute','shape','rotate','shift','xshift','yshift','bend','shorten','densely','dotted','dashed','solid','no','head','edge','swap','start','stop','minimum','inner','outer','semithick','very','thin','thick','auto','pos','midway','near','x','y','d','c','l','r','s','math','font','name','path','fit','coordinate','arrow','arrows','phantom','Har','Hom','Isom','Aut','Spec','Ker','Im','Rep','Gal','Ext','Tor','Pic','Alb','End','Hodge','Tate','Weil','Frobenius','Kunneth','Künneth','Lefschetz','Poincare','Poincaré','Deligne','Saavedra','SGA','EGA','NB','VIII','VII','VI','IV','III','II','IX','ASCII'}
    # All words already English/notation: no new French introduced.
    if all(w in allow or w in ENGLISH_WORDS or w.isupper() for w in words):return s,True
    t=s
    for fr,ee in sorted(MAP.items(),key=lambda x:-len(x[0])):
        t=re.sub(r'(?<![A-Za-zÀ-ÿ\\])'+re.escape(fr)+r'(?![A-Za-zÀ-ÿ])',lambda m:ee,t)
    left=re.findall(r'[A-Za-zÀ-ÿ]{2,}',re.sub(r'\\[A-Za-z@]+','',t))
    ok=all(w in allow or w in ENGLISH_WORDS or w.isupper() for w in left)
    return t,ok

def controlwords(s):
    """Count complete TeX control words, consuming escaped symbols such as \\\\.

    In particular, never mistake the prose after a TeX line break for a
    control word.  Editorial wrappers are deliberately included: the page
    checker masks their contents, so it cannot detect damaged math there.
    """
    s=re.sub(r'(?<!\\)%[^\n]*','',s)
    return collections.Counter(m.group(0) for m in re.finditer(r'\\(?:[A-Za-z@]+|[^A-Za-z@])',s) if m.group(0)[1:2].isalpha())

def project(old,new,en):
    if old==new:return en,None
    if old.lstrip().startswith('%'):return new,None
    # Get French -> English boundary map from shared markup/mathematics. Entire
    # language spans are mapped only at their endpoints.
    mp={};sm=difflib.SequenceMatcher(None,old,en,autojunk=False)
    for tag,a,b,c,d in sm.get_opcodes():
        mp[a]=c;mp[b]=d
        if tag=='equal':
            for i in range(a,b+1):mp[i]=c+i-a
    changes=[]
    expected_controls=controlwords(en)
    expected_controls.subtract(controlwords(old))
    expected_controls.update(controlwords(new))
    for tag,a,b,c,d in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
        if tag=='equal':continue
        if a not in mp or b not in mp:return None,'boundary'
        piece=new[c:d]
        # If target changed token lies entirely in math, keep notation verbatim
        # except explicit textual macros handled by a small lexicon.
        om=mathmask(old);nm=mathmask(new)
        math=bool(piece) and all(nm[c:d])
        if math:
            piece2=piece
            for fr,ee in [('\\text{si','\\text{if'),('\\text{et','\\text{and'),('\\text{ou','\\text{or'),('\\text{poids','\\text{weight'),('\\mathrm{Norme','\\mathrm{Norm'),('\\mathrm{Centre','\\mathrm{Center')]:piece2=piece2.replace(fr,ee)
        else:
            piece2,ok=translate_piece(piece)
            if not ok:return None,'words'
        changes.append((mp[a],mp[b],piece2))
    for a,b,p in reversed(changes):en=en[:a]+p+en[b:]
    if controlwords(en) != +expected_controls:
        return None,'control-word preservation'
    return en,None

def run():
    pending=[];summ=collections.Counter(); outputs={}; alignment=[]
    pages=list(csv.DictReader((SRC/'records/PAGES.tsv').open(),delimiter='\t'))
    for p in pages:
        if p['cote'] not in COTES:continue
        page=p['page'];rel=Path(p['cote'])/(page+'.tex')
        # The parent wrote these 21 missing pages; never stage or overwrite them here.
        if p['cote']=='10' and int(p['scan']) in list(range(2,18))+list(range(19,24)):continue
        f=(SRC/'french'/rel).read_text();beforep=SRC/'french_before'/rel
        old=beforep.read_text() if beforep.exists() else f
        ep=SRC/'english'/rel
        if p['state of the English']=='already English':outputs[str(rel)]=f;continue
        if not ep.exists():
            if page in OVERRIDES.get('pages',{}):outputs[str(rel)]=OVERRIDES['pages'][page]
            else:pending.append({'page':page,'missing':True,'fr':f})
            continue
        if page in OVERRIDES.get('pages',{}):
            outputs[str(rel)]=OVERRIDES['pages'][page];continue
        orig=ep.read_text()
        try:elines=aligned(old,orig,page)
        except ValueError:
            pending.append({'page':page,'alignment':True,'fr':old,'en':orig});continue
        a=old.splitlines();b=f.splitlines();newlines=[]
        for tag,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
            if tag=='equal':newlines.extend(elines[i:j]);continue
            if tag=='delete':continue
            if j-i==l-k:
                for oi,ni in zip(range(i,j),range(k,l)):
                    key=f'{page}:{ni+1}'
                    if key in OVERRIDES.get('lines',{}):t=OVERRIDES['lines'][key];err=None;summ['manual']+=1
                    else:t,err=project(a[oi],b[ni],elines[oi]);summ['auto' if err is None else 'pending']+=1
                    if err:
                        pending.append({'key':key,'reason':err,'old':a[oi],'fr':b[ni],'en':elines[oi]});t=elines[oi]
                    newlines.append(t)
            else:
                key=f'{page}:{k+1}-{l}'
                if key in OVERRIDES.get('blocks',{}):newlines.extend(OVERRIDES['blocks'][key]);summ['manualblock']+=1
                else:
                    pending.append({'key':key,'reason':'block','old':a[i:j],'fr':b[k:l],'en':elines[i:j]});newlines.extend(elines[i:j]);summ['pendingblock']+=1
        # Apply explicit editorial line corrections even on unchanged source lines.
        for n in range(len(newlines)):
            key=f'{page}:{n+1}'
            if key in OVERRIDES.get('lines',{}):newlines[n]=OVERRIDES['lines'][key]
        # Apply full-page editorial overrides last.
        if page in OVERRIDES.get('pages',{}):text=OVERRIDES['pages'][page]
        else:text='\n'.join(newlines)+ ('\n' if f.endswith('\n') else '')
        outputs[str(rel)]=text
    # Never label unresolved mechanical drafts final. Drafts are staged separately.
    draft=OUT/'reports/motives_drafts'
    for rel,t in outputs.items():
        q=draft/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(t)
    (OUT/'reports/motives_pending.json').write_text(json.dumps(pending,ensure_ascii=False,indent=2))
    print(dict(summ),'pending',len(pending),'drafts',len(outputs))
if __name__=='__main__':run()
