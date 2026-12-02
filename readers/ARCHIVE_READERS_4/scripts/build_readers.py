#!/usr/bin/env python3
"""Generate both annotated masters and all four forms from the supplied page records.

Usage: python scripts/build_readers.py --source ../source [--book AR36 | --cote 36]
       python scripts/build_readers.py --compile [--book AR36] [--jobs 3]
On standard TeX Live, compile with lualatex directly as well.
"""
from __future__ import annotations
import argparse, csv, json, os, re, subprocess, sys, pathlib, hashlib, collections
from concurrent.futures import ThreadPoolExecutor
ROOT=pathlib.Path(__file__).resolve().parents[1]
MARKS={'unsure','illegible','deleted','inserted','margin','handwritten','uline','uuline','ARvisualcancel'}
KINDS={'unsure':'uncertain reading','illegible':'illegible place','deleted':'deletion','inserted':'insertion','margin':'marginal note','handwritten':'handwritten addition','uline':'underline','uuline':'double underline','ARvisualcancel':'graphical cancellation'}
SHORT={'unsure':'u','illegible':'g','deleted':'d','inserted':'i','margin':'m','handwritten':'h','uline':'l','uuline':'ll','ARvisualcancel':'c'}
MATHENVS={'aligned','array','gathered','cases','matrix','smallmatrix','equation','equation*','align','align*','gather','gather*','multline','multline*'}

def rows(p):
    with open(p,encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def tsv(p,fields,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(fields);w.writerows(data)
def esc(t):
    return ''.join({'\\':r'\textbackslash{}','{':r'\{','}':r'\}','$':r'\$','&':r'\&','#':r'\#','_':r'\_','%':r'\%','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in str(t))
def group_end(t,i):
    assert t[i]=='{',(t[i:i+50],i)
    depth=1;j=i+1
    while j<len(t):
        if t[j]=='\\':j+=2;continue
        if t[j]=='%':
            k=t.find('\n',j);j=len(t) if k<0 else k+1;continue
        if t[j]=='{':depth+=1
        elif t[j]=='}':
            depth-=1
            if depth==0:return j
        j+=1
    raise ValueError(f'Unclosed brace at {i}: {t[i:i+100]}')
def split_alternatives(t):
    # A bar inside braces or mathematical delimiters is mathematical notation.
    out=[];start=0;depth=0;math=False;i=0
    while i<len(t):
        c=t[i]
        if c=='\\':i+=2;continue
        if c=='$':math=not math
        elif c=='{':depth+=1
        elif c=='}':depth-=1
        elif c=='|' and depth==0 and not math:out.append(t[start:i]);start=i+1
        i+=1
    out.append(t[start:]);return out

def select_vars(t,full=False):
    out=[];pos=0
    while True:
        m=re.search(r'\\var\s*\{',t[pos:])
        if not m:out.append(t[pos:]);break
        start=pos+m.start();b=pos+m.end()-1;args=[];end=b
        for _ in range(4):
            while end<len(t) and t[end].isspace():end+=1
            if end>=len(t) or t[end]!='{':raise ValueError('Malformed generated variant')
            e=group_end(t,end);args.append(t[end+1:e]);end=e+1
        out.append(t[pos:start]);out.append(select_vars(args[0 if full else 1],full));pos=end
    return ''.join(out)

class Transformer:
    def __init__(self,page,language,reorders=None):
        self.page=page;self.lang=language;self.counts=collections.Counter();self.inventory=[];self.entries=[];self.reorders=reorders or {}
    def transform(self,t,offset=0,inmath=False,visible=True,depth=0,mode='master'):
        out=[];i=0;math=inmath
        while i<len(t):
            if t[i]=='%':
                j=t.find('\n',i);j=len(t) if j<0 else j+1;out.append(t[i:j]);i=j;continue
            if t[i]=='$':
                if t[i:i+2]=='$$':out.append('$$');i+=2
                else:out.append('$');i+=1
                math=not math;continue
            if t.startswith(('\\[','\\('),i):out.append(t[i:i+2]);math=True;i+=2;continue
            if t.startswith(('\\]','\\)'),i):out.append(t[i:i+2]);math=False;i+=2;continue
            m=re.match(r'\\([A-Za-z@]+)\s*\{',t[i:])
            if m:
                name=m[1];b=i+m.end()-1;e=group_end(t,b);inner=t[b+1:e]
                if name in ('begin','end') and inner.rstrip('*') in {x.rstrip('*') for x in MATHENVS}:
                    math=name=='begin';out.append(t[i:e+1]);i=e+1;continue
                if name in MARKS:
                    self.counts[name]+=1;ordinal=self.counts[name]
                    sidord=self.reorders.get((self.page,name,ordinal),ordinal) if self.lang=='EN' else ordinal
                    sid=f'{self.page}-{SHORT[name]}{sidord:04d}'
                    line=1+self.original.count('\n',0,offset+i)
                    alt=split_alternatives(inner) if name=='unsure' else [inner]
                    # Traverse all children once, so bilingual IDs do not depend on edition.
                    before_counts=self.counts.copy()
                    a=self.transform(inner,offset+b+1,math,visible and name not in {'deleted','ARvisualcancel'},depth+1,mode)
                    after_counts=self.counts.copy()
                    if name=='unsure' and len(alt)>1:
                        self.counts=before_counts.copy();save_entries=self.entries;save_inventory=self.inventory
                        self.entries=[];self.inventory=[]
                        r=self.transform(alt[0],offset+b+1,math,visible,depth+1,mode)
                        self.entries=save_entries;self.inventory=save_inventory;self.counts=after_counts
                    else:r=a
                    full=a;reading=r
                    if name=='unsure':
                        if len(alt)>1:a=(r'\allowbreak{}|\allowbreak{}').join(split_alternatives(a))
                        full=f'\\ARdoubt{{{sid}}}{{{a}}}'
                        has_text=bool(re.sub(r'%[^\n]*|\s|[{}]','',select_vars(r)))
                        reading=f'\\ARdotted{{{sid}}}{{{r}}}' if has_text else ''
                    elif name=='illegible':full=f'\\ARillegible{{{sid}}}{{{a}}}';reading=f'\\ARgap{{{sid}}}'
                    elif name=='deleted':full=f'\\ARdeleted{{{a}}}';reading=''
                    elif name=='ARvisualcancel':full=a;reading=''
                    elif name=='inserted':full=f'\\ARinserted{{{a}}}';reading=a
                    elif name in ('uline','uuline'):full=reading=f'\\{name}{{{a}}}'
                    elif name=='margin':full=reading=f'\\margin{{{a}}}'
                    elif name=='handwritten':full=reading=a
                    self.inventory.append([self.page,line,name,ordinal,sid,visible and name!='deleted',inner,alt[0] if name=='unsure' else ('' if name=='deleted' else inner)])
                    if name in ('unsure','illegible','deleted','inserted','handwritten','ARvisualcancel'):
                        out.append('\\var{'+full+'}{'+reading+'}{'+name+'}{'+sid+'}')
                        # The apparatus is exact diplomatic LaTeX, separate from the typeset body.
                        # This avoids re-executing source layout instructions in an apparatus cell.
                        self.entries.append((sid,line,name,inner,alt[0] if name=='unsure' else ('[omitted]' if name in {'deleted','ARvisualcancel'} else ('[...]' if name=='illegible' else inner))))
                    else:out.append(full)
                    i=e+1;continue
                # Enter ordinary braced macro contents to locate nested annotations.
                childmath=False if name in {'text','textrm','textit','textbf','mbox','parbox','shortstack'} else math
                a=self.transform(inner,offset+b+1,childmath,visible,depth,mode)
                out.append(t[i:b+1]+a+'}');i=e+1;continue
            out.append(t[i]);i+=1
        return ''.join(out)
    def run(self,t):self.original=t;return self.transform(t)

def source_repairs(t,page,lang,log):
    # Pure TeX hygiene; all repairs are logged and leave page files untouched.
    def replace(old,new,why):
        nonlocal t
        if old in t:
            log.append((page,lang,1+t[:t.index(old)].count('\n'),why,old,new));t=t.replace(old,new)
    def amp(m):
        a=m[0];protected=[]
        def hold(x):
            protected.append(x[0]);return '\x01'+str(len(protected)-1)+'\x02'
        b=re.sub(r'\\begin\{(aligned|array|gathered|cases|matrix|smallmatrix|tabular)\}.*?\\end\{\1\}',hold,a,flags=re.S)
        b=re.sub(r'(?<!\\)((?:\\\\)*)&',lambda x:x[1]+r'\&',b)
        b=re.sub('\x01(\\d+)\x02',lambda x:protected[int(x[1])],b)
        b=re.sub(r'\n[ \t]*\n','\n%\n',b)
        if a!=b:log.append((page,lang,1+t[:m.start()].count('\n'),'Token-safe tikzcd ampersands inside annotated macros',a,b))
        return b
    t=re.sub(r'\\begin\{tikzcd\}.*?\\end\{tikzcd\}',amp,t,flags=re.S)
    # Annotation overlays referencing anchors absent from the source need local anchors.
    if page=='26_scan003':
        replace(r'\begin{tikzpicture}[remember picture,overlay]',r'\begin{tikzpicture}[remember picture,overlay]\coordinate (r) at (0,0);\coordinate (p) at (1,.4);\coordinate (q11) at (0,0);\coordinate (m11) at (1,0);','Supply local anchors for otherwise undefined editorial connector geometry; no words or mathematics changed')
    if page=='26_scan005':
        t=re.sub(r'(?m)^\\(?:draw|node)[^\n]*;',lambda m:r'\diagram{\begin{tikzpicture}'+m[0]+r'\end{tikzpicture}}',t)
        log.append((page,lang,42,'Wrap each orphan drawing instruction in its missing tikzpicture environment; intervening prose stays in reading order','',''))
    replace(r'\v{\phantom{C}}',r'\ensuremath{\check{\phantom{\mathrm C}}}','Typeset the isolated handwritten caron above a phantom C without the invalid text-accent box construction')
    t=re.sub(r'baseline=\(([^()]*)\)',lambda m:'baseline={('+m[1]+')}',t)
    def safe_alloc(m):
        command,name=m[1],m[2]
        new='\\ifcsname '+name+'\\endcsname\\else\\'+command+'{\\'+name+'}\\fi'
        log.append((page,lang,1+t[:m.start()].count('\n'),'Allocate a source-named register only once; margin measurement may typeset the note twice',m[0],new))
        return new
    t=re.sub(r'\\(newsavebox|newlength)\s*\{\\([A-Za-z]+)\}',safe_alloc,t)
    def freeze_units(m):
        opts=m[1];defs=[]
        def dimension(q):
            name='AR'+q[1]+'unit';defs.append('\\edef\\'+name+'{\\the\\'+q[2]+q[3]+'}')
            return q[1]+'=\\'+name
        new=re.sub(r'([xy])=\\(wd|dimen)\s*(\d+)',dimension,opts)
        if defs:log.append((page,lang,1+t[:m.start()].count('\n'),'Freeze dimensions before TikZ can reuse numeric scratch registers',m[0],''.join(defs)+r'\begin{tikzpicture}['+new+']'))
        return ''.join(defs)+r'\begin{tikzpicture}['+new+']'
    t=re.sub(r'\\begin\{tikzpicture\}\[([^\]]*)\]',freeze_units,t)
    if page=='53_scan024':
        pos=0
        while True:
            k=t.find(r'"{\tikz[',pos)
            if k<0:break
            start=k+2;b=t.find('{',t.find(']',start));e=group_end(t,b)
            old=t[start:e+1];new=r'\text{'+old+'}'
            log.append((page,lang,1+t[:k].count('\n'),'Put a nested arrow-label drawing in an explicit text box',old,new))
            t=t[:start]+new+t[e+1:];pos=start+len(new)
    if page=='75_scan003':
        replace("H'\\end{aligned}",r'H^{\prime}\end{aligned}','Explicit superscript preserves the prime glyph without a fragile alignment-boundary look-ahead')
        replace(r'\big/\qquad'+ '\n',r'\big/\qquad\\'+ '\n','Break the two equivalence criteria at their existing source line boundary')
    import importlib.util
    for plugin in sorted((ROOT/'scripts'/'layout_plugins').glob('*.py')):
        spec=importlib.util.spec_from_file_location('layout_'+plugin.stem,plugin);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        t=mod.repair(t,page,lang,log)
    return t

RIGHTS_EN="The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down."
RIGHTS_FR="Les droits sur l’œuvre originale appartiennent à son auteur ou aux représentants ou héritiers de l’auteur. Notre transcription, notre traduction, nos corrections et notre composition ont été produites par une IA. Elles n’ont pas d’auteur humain et, selon notre compréhension, ne sont pas protégées par le droit d’auteur ; si un droit nous appartient néanmoins, il est dédié au domaine public sous CC0 1.0. L’ensemble de ce travail reproduit ou traduit l’œuvre originale : rien ici n’accorde donc de licence ni d’autorisation de reproduction, de traduction ou d’autre utilisation de cette œuvre. Cette édition est publiée à des fins pédagogiques et non lucratives, et nous ne revendiquons aucun droit que nous ne détenons pas. Si vous détenez des droits sur cette œuvre et vous opposez à sa publication ici, veuillez ouvrir une issue GitHub et nous la retirerons."
CREDIT1='AI-transcribed and AI-checked against the scans by OpenAI models; the second pass by GPT-6 Astra (ChatGPT Pro mode)'
CREDIT2='AI-translated by GPT-6.1 Sol at reasoning effort max (OpenAI API, Flex tier; pages of run 20261122) and GPT-6.2 Sol at reasoning effort max (OpenAI API, Batch; pages of run 20261126), some pages carried over from an earlier translation by Claude Opus 5.5 at effort high (run propagated); changes carried into the English and terms made one by GPT-6 Astra (ChatGPT Pro mode)'

def front(book,lang):
    fr=lang=='FR';key=book['book'];titles=book["titles of the cotes (the archive's)"]
    choice=(r'''\chapter*{Quel livre lire}
\textbf{Français, édition de lecture.} Lisez celle-ci pour suivre le texte français avec les insertions intégrées et les passages biffés omis. Les lectures douteuses sont discrètement soulignées par des pointillés et reliées au scan.

\textbf{Français, édition complète.} Lisez celle-ci pour consulter toutes les variantes, les suppressions, les insertions et les notes marginales. L’apparatus donne la lecture du manuscrit, le texte de lecture et la nature de chaque différence, en LaTeX diplomatique exact.

\textbf{Anglais, édition de lecture.} Lisez celle-ci pour une traduction proche du texte, avec la même sélection des lectures que dans l’édition française de lecture. Les passages classés « already English » dans les données sont conservés sans changement.

\textbf{Anglais, édition complète.} Lisez celle-ci pour suivre la traduction en conservant toutes les variantes et toutes les marques. Les identifiants de source permettent de comparer l’apparatus avec le volume français.
''' if fr else r'''\chapter*{Which book to read}
\textbf{French reading edition.} Read this for the French text with insertions integrated and cancelled words omitted. Uncertain readings carry a faint dotted underline linked to the scan.

\textbf{French full edition.} Read this to see every alternative, deletion, insertion and marginal note. Its apparatus records the manuscript reading, the reading text and the kind of difference in exact diplomatic LaTeX.

\textbf{English reading edition.} Read this for a close translation with the same selection of readings as the French reading edition. Passages classified as “already English” in the supplied records remain unchanged.

\textbf{English full edition.} Read this to follow the translation with every alternative and transcription mark retained. The source identifiers let you compare its apparatus with the French volume.
''')
    preface=(r'''\chapter*{Préface}
Dans l’édition de lecture, un soulignement discret en pointillés signale une lecture douteuse, et un petit [\ldots] une lacune illisible ; chaque marque et chaque numéro de scan est un lien vers l’archive. Certaines lectures sont nos meilleures conjectures, et le texte du manuscrit n’est ni corrigé ni complété.

La mention \emph{première lecture}, à côté du numéro de scan, désigne une page dont l’état fourni indique qu’elle n’a pas encore été contrôlée une seconde fois sur le scan.

L’édition complète conserve les lectures alternatives, les suppressions, les insertions, les soulignements et les notes marginales. Son apparatus emploie le LaTeX diplomatique exact pour donner des lectures sans réinterpréter les signes et les commandes graphiques ; le corps du livre compose ces mêmes signes en notation mathématique.

Les scans n’ont pas été fournis pour cette édition. Les lectures ont donc été conservées telles quelles ; les endroits suspects sont consignés séparément pour une vérification ultérieure sur les scans.
''' if fr else r'''\chapter*{Preface}
In the reading edition, a faint dotted underline marks an uncertain reading and a small [\ldots] marks an illegible place; each mark and each scan number links to the archive. Some readings are our best guesses, and the manuscript text is neither corrected nor completed.

The label \emph{first reading} beside a scan number identifies a page whose supplied state says that it has not yet been checked a second time against its scan.

The full edition retains alternatives, deletions, insertions, underlines and marginal notes. Its apparatus uses exact diplomatic LaTeX to state readings without reinterpreting signs or graphical commands; the body of the book typesets the same material as mathematical notation.

The scans were not supplied for this edition. The readings have therefore been preserved; suspected misreadings are recorded separately for a later review against the scans.
''')
    credit='\n\\chapter*{'+('Crédits et droits' if fr else 'Credits and rights')+'}\n'+esc(CREDIT1)+'.\n\n'+esc(CREDIT2)+'.\n\n'+esc('this edition built by GPT-6 Astra (ChatGPT Pro mode)')+'.\n\n'
    credit+=esc('The wording above is the requested project credit. The page-by-page provenance at the end preserves the supplied records, including Claude second-pass entries and run labels not assigned a model in those records. Four previously untranslated pages, where present, were translated in this build.')+'\n\n'
    credit+=esc('Michel Hua’s Commutator project is acknowledged as a second-pass witness where used in the earlier work; it is not reproduced here. The supplied page records do not identify individual witness-use pages.')+'\n\n'
    credit+=esc(RIGHTS_FR if fr else RIGHTS_EN)+'\n'
    return '\n'.join([r'\begin{titlepage}\centering',r'{\Large Alexander Grothendieck\par}',r'\vspace{20mm}',r'{\LARGE '+esc(key)+r'\par}',r'\vspace{9mm}',r'{\large '+esc(titles)+r'\par}',r'\vspace{12mm}',r'Cotes '+esc(book['cotes'])+r'\par',r'\vfill',r'{\Large\ifARfull '+('Édition complète' if fr else 'Full edition')+r'\else '+('Édition de lecture' if fr else 'Reading edition')+r'\fi\par}',r'\bigskip '+('Français' if fr else 'English')+r'\par',r'\bigskip 2 '+('décembre' if fr else 'December')+r' 2026\par',r'\end{titlepage}',choice,preface,credit,r'\tableofcontents\clearpage'])

def provenance(book,pages,held,lang):
    fr=lang=='FR'
    out=[r'\chapter*{'+('Provenance de chaque page' if fr else 'Page provenance')+'}',r'\addcontentsline{toc}{chapter}{'+('Provenance' if fr else 'Provenance')+'}',r'{\small\setlength{\tabcolsep}{4pt}\begin{longtable}{@{}p{.17\linewidth}p{.35\linewidth}p{.18\linewidth}p{.23\linewidth}@{}}',r'\textbf{Scan} & \textbf{'+('Base du français' if fr else 'French base')+r'} & \textbf{'+('Traduction' if fr else 'Translation run')+r'} & \textbf{'+('État' if fr else 'State')+r'}\\\hline\endhead']
    for r in pages:
        state=r['state of the English'];st=('first reading' if 'first reading' in state else ('author/source English' if state=='already English' else 'current'))
        out.append(esc(r['cote']+'/'+r['scan'])+' & '+esc(r['base of the French'])+' & '+esc(r['English from'] or ('this build' if 'missing' in state else 'source'))+' & '+esc(st)+r'\\')
    out+=[r'\end{longtable}}',r'\chapter*{'+('Pages absentes' if fr else 'Pages not included')+'}']
    hs=[r for r in held if r['page'].split('_')[0] in book['cotes'].split()]
    if not hs:out.append(esc('Aucune page signalée dans records/HELD.tsv pour ces cotes.' if fr else 'No pages are listed in records/HELD.tsv for these cotes.'))
    else:
        out.append(r'{\small\begin{longtable}{@{}p{.22\linewidth}p{.73\linewidth}@{}}\textbf{Scan} & \textbf{'+('Motif fourni' if fr else 'Supplied reason')+r'}\\\hline\endhead')
        for r in hs:out.append(esc(r['page'])+' & '+esc(r['why it is not in this package'])+r'\\')
        out.append(r'\end{longtable}}')
    return '\n'.join(out)+'\n'

def code_text(t):
    # Literal notation with a permissible line break after every source character.
    # TeX commands are shown, never executed, in the diplomatic apparatus.
    chunks=[]
    for c in t:
        if c=='\n':chunks.append(r'\space\allowbreak ')
        elif c==' ':chunks.append(r'\space ')
        else:chunks.append(esc(c)+r'\allowbreak ')
    return r'{\ttfamily\footnotesize '+'\n'.join(''.join(chunks[i:i+48]) for i in range(0,len(chunks),48))+'}'

def generate(src,selected,cote=None):
    books=rows(src/'records/BOOKS.tsv');pages=rows(src/'records/PAGES.tsv');held=rows(src/'records/HELD.tsv')
    headingpath=ROOT/'records/page_headings.json';headings=json.loads(headingpath.read_text()) if headingpath.exists() else {}
    if cote:
        candidates=[b for b in books if cote in b['cotes'].split()]
        if not candidates:raise ValueError('Cote is not listed in BOOKS.tsv: '+cote)
        match=candidates[0].copy();cotes=match['cotes'].split();titles=match["titles of the cotes (the archive's)"].split(' | ')
        if len(titles)==len(cotes):match["titles of the cotes (the archive's)"]=titles[cotes.index(cote)]
        match['book']='COTE'+cote;match['cotes']=cote;books=[match]
    if selected:books=[b for b in books if b['book'] in selected]
    inv=[];repairs=[];bodycounts=[]
    reorders={}
    rp=ROOT/'records/mark_reorders.json'
    if rp.exists():
        for x in json.loads(rp.read_text()):reorders[(x['page'],x['kind'],x['en_ordinal'])]=x['fr_ordinal']
    for b in books:
        pp=[r for r in pages if r['cote'] in b['cotes'].split()]
        order={c:i for i,c in enumerate(b['cotes'].split())};pp.sort(key=lambda r:(order[r['cote']],int(r['scan'])))
        for lang in ['FR','EN']:
            texts=['% Annotated master; generated from page files. All edition switches use \\var.',front(b,lang)];current=None
            for r in pp:
                if current!=r['cote']:
                    current=r['cote'];title=b["titles of the cotes (the archive's)"].split(' | ')[order[current]] if len(b['cotes'].split())>1 else b["titles of the cotes (the archive's)"]
                    texts.append(r'\chapter{Cote '+esc(current)+r'}\noindent '+esc(title)+'\n')
                path=(src/'french' if lang=='FR' else ROOT/'english_new')/current/(r['page']+'.tex')
                if not path.exists():raise FileNotFoundError(path)
                t=path.read_text();t=source_repairs(t,r['page'],lang,repairs)
                heading=headings.get(r['page'],{}).get(lang)
                if heading:
                    t=re.sub(r'(\\scanpage\{[^}]*\})',lambda m:m[0]+r'\ARpageheading{'+esc(heading)+'}',t,count=1)
                tr=Transformer(r['page'],lang,reorders);body=tr.run(t)
                first='1' if 'first reading' in r['state of the English'] else '0'
                texts.append(r'\ARscanbegin{'+r['page']+'}{'+r["archive's viewer"]+'}{'+first+'}')
                texts.append(body);texts.append(r'\ARendScan')
                if tr.entries:
                    texts.append(r'\ifARfull\begin{ARapparatus}')
                    for sid,line,kind,a,z in sorted(tr.entries,key=lambda x:(x[1],x[0])):
                        texts.append(r'\ARentry{'+esc(sid)+r'}{'+esc(KINDS[kind])+f'; l. {line}'+'}{'+code_text(a)+'}{'+code_text(z)+'}')
                    texts.append(r'\end{ARapparatus}\fi')
                inv.extend([[b['book'],lang]+x for x in tr.inventory]);bodycounts.append((b['book'],lang,r['page']))
            texts.append(provenance(b,pp,held,lang))
            master=ROOT/f"{b['book']}_{lang}_master.tex";master.write_text('\n'.join(texts))
            for full,suffix in [(False,'lecture' if lang=='FR' else 'reading'),(True,'complet' if lang=='FR' else 'full')]:
                name=f"{b['book']}_{lang}_{suffix}"
                wrapper=r'\input{style.tex}'+'\n'+(r'\ARfulltrue' if full else r'\ARfullfalse')+'\n'+(r'\ARfrenchtrue' if lang=='FR' else r'\ARfrenchfalse')+'\n'+r'\hypersetup{pdftitle={'+esc(b['book']+' '+lang+' '+suffix)+r'},pdfauthor={Alexander Grothendieck}}'+'\n'+r'\begin{document}'+'\n'+r'\input{'+master.name+'}\n'+r'\end{document}'+'\n'
                (ROOT/(name+'.tex')).write_text(wrapper)
    # Save per-book inventories, safe for incremental generation.
    for b in books:
        key=b['book'];tsv(ROOT/'records'/f'{key}_marks.tsv',['book','language','page','line','kind','ordinal','source_id','reading_visible','source','reading'],[x for x in inv if x[0]==key])
        tsv(ROOT/'records'/f'{key}_coverage.tsv',['book','language','page'],[x for x in bodycounts if x[0]==key])
        tsv(ROOT/'records'/f'{key}_source_repairs.tsv',['page','language','line','reason','before','after'],[x for x in repairs if x[0].split('_')[0] in b['cotes'].split()])
    print('Generated:',', '.join(b['book'] for b in books))

def environment():
    env=os.environ.copy()
    if not subprocess.run(['kpsewhich','article.cls'],capture_output=True,text=True).stdout.strip():
        rt=ROOT/'.tex-runtime';rt.mkdir(exist_ok=True)
        env['TEXMF']='{'+str(rt/'texmf-var')+',/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
        env['TEXMFVAR']=str(rt/'texmf-var');env['TEXMFCONFIG']=str(rt/'texmf-config');env['TEXFORMATS']=str(rt)+'//:'
        if not (rt/'lualatex.fmt').exists():
            p=subprocess.run(['luahbtex','--ini','--jobname=lualatex','--progname=lualatex','lualatex.ini'],env=env,cwd=rt,capture_output=True,text=True)
            (ROOT/'logs/runtime-bootstrap.log').write_text(p.stdout+'\n'+p.stderr)
            if p.returncode:raise RuntimeError('Cannot bootstrap LuaLaTeX format')
    return env

def compile_one(p,env,passes=1):
    name=p.stem;logdir=ROOT/'logs';logdir.mkdir(exist_ok=True)
    for i in range(passes):
        cmd=['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error',p.name]
        r=subprocess.run(cmd,cwd=ROOT,env=env,capture_output=True,text=True)
        (logdir/(name+'.console.log')).write_text(r.stdout+'\n'+r.stderr)
        if (ROOT/(name+'.log')).exists():
            import shutil
            shutil.copyfile(ROOT/(name+'.log'),logdir/(name+'.log'))
            first=logdir/(name+'.initial.log')
            if not first.exists():shutil.copyfile(ROOT/(name+'.log'),first)
            baseline=logdir/(name+'.baseline.log')
            if r.returncode==0 and not baseline.exists():shutil.copyfile(ROOT/(name+'.log'),baseline)
        if r.returncode:break
    return name,r.returncode,'\n'.join(r.stdout.splitlines()[-18:])

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source',type=pathlib.Path);ap.add_argument('--book',action='append');ap.add_argument('--cote');ap.add_argument('--compile',action='store_true');ap.add_argument('--jobs',type=int,default=3);ap.add_argument('--passes',type=int,default=1);ap.add_argument('--form');args=ap.parse_args()
    if args.source:generate(args.source.resolve(),args.book,args.cote)
    if args.compile:
        env=environment();files=[p for p in ROOT.glob('*.tex') if re.search(r'_(lecture|complet|reading|full)\.tex$',p.name)]
        if args.book:files=[p for p in files if any(p.name.startswith(b+'_') for b in args.book)]
        if args.cote:files=[p for p in files if p.name.startswith('COTE'+args.cote+'_')]
        if args.form:files=[p for p in files if args.form in p.stem]
        failed=False
        with ThreadPoolExecutor(args.jobs) as ex:
            for name,code,tail in ex.map(lambda p:compile_one(p,env,args.passes),sorted(files)):
                print(name,'OK' if code==0 else 'FAILED',flush=True)
                if code:failed=True;print(tail,flush=True)
        if failed:raise SystemExit(1)
    if not args.source and not args.compile:ap.error('Specify --source to generate or --compile to build')
if __name__=='__main__':main()
