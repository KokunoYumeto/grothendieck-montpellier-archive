#!/usr/bin/env python3
"""Build the two annotated masters and four editions per archive book.

Usage: python scripts/build_readers.py --source ../source --book AR147 --compile
       python scripts/build_readers.py --source ../source --cote 152 --compile
The source directory is the separately supplied, unpacked ARCHIVE_READERS_6 archive.
The generated TeX files compile directly with LuaLaTeX and style.tex, without it.
"""
from __future__ import annotations
import argparse, csv, re, json, hashlib, datetime, os, subprocess, concurrent.futures, contextlib, fcntl, time, shutil
from zoneinfo import ZoneInfo
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BUILD_DATE=datetime.datetime.now(ZoneInfo('Europe/Berlin'))
DATE=BUILD_DATE.strftime('%-d %B %Y')
MARKS={'unsure':'U','illegible':'L','deleted':'D','inserted':'I','margin':'N','mspage':'P','scanpage':'S'}
VARIANTS={'unsure':'doubt','illegible':'illegible','deleted':'deletion','inserted':'insertion'}

def tsv(path):
    with Path(path).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def tex(s):
    return ''.join({'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in str(s))
def group_end(s,start):
    assert s[start]=='{',(s[start:start+30],start)
    d=1;i=start+1
    while i<len(s):
        if s[i]=='%':
            j=s.find('\n',i);i=len(s) if j<0 else j+1;continue
        if s[i]=='\\':
            if i+1<len(s) and not s[i+1].isalpha():i+=2;continue
            m=re.match(r'\\[A-Za-z@]+',s[i:]);i+=len(m[0]) if m else 1;continue
        if s[i]=='{':d+=1
        elif s[i]=='}':
            d-=1
            if not d:return i
        i+=1
    raise ValueError(f'Unbalanced group at {start}: {s[max(0,start-50):start+100]}')
def first_alternative(s):
    d=0;i=0;math=False
    while i<len(s):
        if s[i]=='\\':
            m=re.match(r'\\(?:[A-Za-z@]+|.)',s[i:],re.S);i+=len(m[0]);continue
        if s[i]=='{':d+=1
        elif s[i]=='}':d-=1
        elif s[i]=='|' and d==0:return s[:i]
        i+=1
    return s

def fix_tikz(s):
    def rep(m):
        t=m[0]
        return re.sub(r'(\\*)&',lambda a:a[1]+('\\&' if len(a[1])%2==0 else '&'),t)
    return re.sub(r'\\begin\{tikzcd\}.*?\\end\{tikzcd\}',rep,s,flags=re.S)

class Annotator:
    def __init__(self,page,language):
        self.page=page;self.language=language;self.counts={k:0 for k in MARKS};self.entries=[];self.marks=[]
    def parse(self,s,math=False,line0=1):
        out=[];i=0;envstack=[];delimiters=[]
        while i<len(s):
            if s[i]=='%':
                j=s.find('\n',i);j=len(s) if j<0 else j+1;out.append(s[i:j]);i=j;continue
            if s[i]=='$':
                n=2 if s[i:i+2]=='$$' else 1;token=s[i:i+n];out.append(token)
                if delimiters and delimiters[-1][0]==token:_,math=delimiters.pop()
                else:delimiters.append((token,math));math=True
                i+=n;continue
            if s[i]=='\\':
                m=re.match(r'\\([A-Za-z@]+|.)',s[i:],re.S)
                if not m:out.append(s[i]);i+=1;continue
                cmd=m[1];j=i+len(m[0]);arg=j
                if cmd in ['[','(']:delimiters.append((cmd,math));math=True
                elif cmd in [']',')']:
                    opener={']':'[',')':'('}[cmd]
                    if delimiters and delimiters[-1][0]==opener:_,math=delimiters.pop()
                if cmd=='\\':out.append(m[0]);i=j;continue
                while arg<len(s) and s[arg].isspace():arg+=1
                textcommands=['text','textrm','textit','textnormal','textbf','textsf','texttt','textsuperscript','textsubscript','textcircled','mbox','hbox']
                if arg<len(s) and s[arg]=='{' and (cmd in MARKS or cmd in textcommands+['handwritten','uline','uuline','mathrm','operatorname']):
                    end=group_end(s,arg);inside=s[arg+1:end]
                    lineno=line0+s[:i].count('\n')
                    sid=None
                    if cmd in MARKS:
                        self.counts[cmd]+=1;sid=f'{self.page}-{MARKS[cmd]}{self.counts[cmd]:04d}'
                        self.marks.append({'page':self.page,'language':self.language,'line':lineno,'kind':cmd,'source_id':sid})
                    submath=False if cmd in textcommands+['mspage'] else math
                    inner=self.parse(inside,submath,line0+s[:arg+1].count('\n')) if cmd not in ['scanpage','illegible'] else inside
                    full='\\'+cmd+s[j:arg]+'{'+inner+'}'
                    if cmd in VARIANTS:
                        if cmd=='unsure':reading=r'\unsure{'+first_alternative(inner)+'}'
                        elif cmd=='illegible':reading=r'\ARillegibleShort{}'
                        elif cmd=='deleted':reading=r'\ARvoid{}'
                        else:reading=inner
                        a=r'\ARsourceMark{'+sid+'}{'+full+'}'
                        b=(r'\ARsourceMark{'+sid+'}{'+reading+'}') if reading else ''
                        out.append(r'\var{'+a+'}{'+b+'}{'+VARIANTS[cmd]+'}{'+sid+'}')
                        self.entries.append({'id':sid,'kind':VARIANTS[cmd],'full':a,'reading':b,'math':math,'line':lineno})
                    elif sid:out.append(r'\ARsourceMark{'+sid+'}{'+full+'}')
                    else:out.append(full)
                    i=end+1;continue
                if cmd=='begin' and arg<len(s) and s[arg]=='{':
                    end=group_end(s,arg);env=s[arg+1:end]
                    envstack.append((env,math,delimiters));delimiters=[];out.append(s[i:end+1]);i=end+1
                    if env=='tikzcd':
                        k=i
                        while k<len(s) and s[k].isspace():k+=1
                        if k<len(s) and s[k]=='[':
                            depth=1;q=k+1
                            while q<len(s) and depth:
                                if s[q]=='\\':
                                    mm=re.match(r'\\(?:[A-Za-z@]+|.)',s[q:],re.S);q+=len(mm[0]);continue
                                if s[q]=='{':q=group_end(s,q)+1;continue
                                if s[q]=='[':depth+=1
                                elif s[q]==']':depth-=1
                                q+=1
                            out.append(self.parse(s[i:q],False,line0+s[:i].count('\n')));i=q
                        math=True
                    elif env in ['tikzpicture','tabular','tabular*','minipage']:math=False
                    elif env.rstrip('*') in ['aligned','gathered','array','cases','matrix','pmatrix','bmatrix','Bmatrix','vmatrix','Vmatrix','equation','align','gather','multline','split']:math=True
                    continue
                if cmd=='end' and arg<len(s) and s[arg]=='{':
                    end=group_end(s,arg);env=s[arg+1:end]
                    if envstack and envstack[-1][0]==env:_,math,delimiters=envstack.pop()
                    out.append(s[i:end+1]);i=end+1;continue
                out.append(m[0]);i=j;continue
            out.append(s[i]);i+=1
        return ''.join(out)
    def apparatus(self):
        rows=[]
        for e in sorted(self.entries,key=lambda x:(x['line'],x['id'])):
            a=e['full'];b=r'\ARempty{}' if e['kind']=='deletion' else e['reading'] or r'\ARempty{}'
            if e['math']:
                a=r'\('+a+r'\)'
                if e['reading'] and e['kind']!='deletion':b=r'\('+b+r'\)'
            kind={'doubt':'doute','illegible':'illisible','deletion':'suppression','insertion':'insertion'}.get(e['kind'],e['kind']) if self.language=='fr' else e['kind']
            rows.append(r'\ARentryrow{'+e['id']+'}{'+kind+'}{'+r'\ARfullselected{'+a+'}}{'+r'\ARreadingselected{'+b+'}}')
        if not rows:return ''
        return '\n\\ifnum\\ARform=0\n\\begin{ARapparatus}\n'+'\n'.join(rows)+'\n\\end{ARapparatus}\n\\fi\n'

RIGHTS_EN="The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down."
RIGHTS_FR="Les droits sur l'œuvre originale appartiennent à son auteur, à ses représentants ou à ses héritiers. Notre transcription, notre traduction, nos corrections et notre composition ont été produites par une IA. Elles n'ont pas d'auteur humain et, selon notre compréhension, ne sont pas protégées par le droit d'auteur ; si un droit nous appartient néanmoins, il est dédié au domaine public sous CC0 1.0. L'ensemble de ce travail reproduit ou traduit l'œuvre originale : rien ici n'accorde de licence ni n'autorise sa reproduction, sa traduction ou tout autre usage de cette œuvre. Cette édition est publiée à des fins pédagogiques et non lucratives, et nous ne revendiquons aucun droit que nous ne détenons pas. Si vous détenez des droits sur cette œuvre et vous opposez à sa publication ici, veuillez ouvrir une issue GitHub et nous la retirerons."
CREDIT1='AI-transcribed and AI-checked against the scans by OpenAI models; the second pass by GPT-6 Astra (ChatGPT Pro mode)'
CREDIT2='AI-translated by GPT-6.1 Sol at reasoning effort max (OpenAI API, Flex tier; pages of run 20261122) and GPT-6.2 Sol at reasoning effort max (OpenAI API, Batch; pages of run 20261126), some pages carried over from an earlier translation by Claude Opus 5.5 at effort high (run propagated); changes carried into the English and terms made one by GPT-6 Astra (ChatGPT Pro mode)'
CREDIT3='this edition built by GPT-6 Astra (ChatGPT Pro mode)'

def archive_dates(titles,fr):
    years=list(dict.fromkeys(re.findall(r'\b(?:18|19|20)\d{2}(?:[–-](?:18|19|20)\d{2})?\b',titles)))
    if 'Printemps 81' in titles:years.insert(0,'1981 (titre)' if fr else '1981 (title)')
    return '; '.join(years+[('autres pièces sans date' if fr else 'other pieces undated')]) if years else ('sans date indiquée (s.d.)' if fr else 'undated (s.d.)')

def build_date(fr):
    months=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
    return f'{BUILD_DATE.day} {months[BUILD_DATE.month-1]} {BUILD_DATE.year}' if fr else DATE

def front(book,lang):
    fr=lang=='fr';key=book['book'];titles=book["titles of the cotes (the archive's)"]
    count=book['pages'];cotes=book['cotes']
    guide=[('FR lecture','Le volume français de lecture suit le texte retenu, avec les ajouts intégrés et les suppressions retirées. Choisissez-le pour une lecture suivie, avec les doutes signalés discrètement.', 'The French reading volume follows the selected text, integrating insertions and omitting deletions. Choose it for continuous reading, with doubts marked discreetly.'),('FR complet','Le volume français complet conserve les alternatives, les suppressions, les ajouts et les notes marginales. Choisissez-le pour examiner la transcription et son apparat.', 'The French full volume retains alternatives, deletions, insertions and marginal notes. Choose it to inspect the transcription and its apparatus.'),('EN reading','Le volume anglais de lecture donne la traduction du texte retenu. Choisissez-le pour lire ces pages en anglais en consultant les scans aux endroits douteux.', 'The English reading volume gives the translation of the selected text. Choose it to read the pages in English and consult the scans at doubtful places.'),('EN full','Le volume anglais complet traduit aussi les alternatives et les passages supprimés. Choisissez-le pour comparer les états du texte et consulter leur apparat.', 'The English full volume also translates alternatives and deleted passages. Choose it to compare the states of the text and consult their apparatus.')]
    form=r'\ifnum\ARform=0 '+('Édition complète' if fr else 'Full edition')+r'\else '+('Édition de lecture' if fr else 'Reading edition')+r'\fi'
    s=r'\begin{document}'+'\n'+r'\begin{titlepage}\centering'+ '\n'+r'{\Large Alexander Grothendieck\par}\vspace{18mm}'+ '\n'+r'{\LARGE '+tex(titles)+r'\par}\vspace{12mm}'+'\n'+r'{\Large '+form+r'\par}\vspace{8mm}'+'\n'+tex('Cotes '+cotes)+r'\par'+ '\n'+tex('Dates: '+archive_dates(titles,fr))+r'\par'+ '\n'+tex(str(count)+(' scans répertoriés' if fr else ' recorded scans'))+r'\par\vfill'+ '\n'+tex('Université de Montpellier · Archives Grothendieck')+r'\par'+ '\n'+tex(build_date(fr))+r'\par\end{titlepage}'+'\n'
    s+=r'\section*{'+('Quel livre lire' if fr else 'Which book to read')+'}\n'
    for code,ft,et in guide:s+=r'\subsection*{'+tex(key+' '+code)+'}\n'+tex(ft if fr else et)+'\n\n'
    s+=r'\clearpage\section*{'+('À propos de cette édition' if fr else 'About this edition')+'}\n'
    if fr:s+='Les mots supprimés sont retirés du texte de lecture et les ajouts y sont intégrés ; un doute porte seulement un soulignement pointillé discret et une lacune est indiquée par [...]. Les marques et les numéros de scan sont des liens vers le manuscrit, y compris les doutes supprimés accessibles par le numéro du scan, et certaines lectures restent nos meilleures conjectures.\n\nLa mention \\emph{first reading} signale une première transcription qui n’a pas encore été relue sur le scan.\n\n'
    else:s+='Deleted words are omitted from the reading text and insertions are integrated; a doubt has only a faint dotted underline and an illegible place is shown as [...]. The marks and scan numbers link to the manuscript, including cancelled doubts accessible through the scan number, and some readings are our best guesses.\n\nThe label \\emph{first reading} identifies a first transcription that has not yet been checked a second time against its scan.\n\n'
    s+=tex('Les lectures et les formules de la transcription fournie sont conservées, y compris les erreurs possibles ; aucune nouvelle lecture du manuscrit n’a été décidée.' if fr else 'The supplied transcription’s readings and formulas are retained, including possible slips; no new manuscript reading has been decided.')+'\n\n'
    s+=tex('Les feuilles imprimées clairement étrangères à l’auteur sont représentées par une notice d’omission et un lien de scan.' if fr else 'Printed sheets clearly belonging to another author are represented by an omission notice and a scan link.')+'\n\n'
    s+=r'\subsection*{'+('Crédits' if fr else 'Credits')+'}\n'
    for c in [CREDIT1,CREDIT2,CREDIT3]:s+=tex(c)+r'\par\medskip'+'\n'
    s+=tex('Les traductions anglaises absentes ont été préparées dans ce travail par GPT-6 Astra (ChatGPT Pro mode). Le tableau final conserve la provenance fournie pour chaque page, y compris les secondes lectures attribuées à Claude ; les crédits généraux ci-dessus reprennent la formulation demandée pour cette édition.' if fr else 'Missing English translations in this package were prepared in the present run by GPT-6 Astra (ChatGPT Pro mode). The page-by-page table at the end preserves the supplied provenance, including Claude second-pass records; the global credits above are the wording requested for this edition.')+'\n\n'
    s+=tex('Le projet Commutator de Michel Hua est cité comme témoin d’une transcription antérieure dans le travail fourni ; il n’est pas reproduit ici. Aucun scan ni témoin externe n’a été consulté lors de la préparation de cette édition.' if fr else 'Michel Hua’s Commutator project is cited as an earlier transcription witness in the supplied workflow; it is not reproduced here. No scan or external witness was consulted in this edition-building run.')+'\n\n'
    s+=r'\subsection*{'+('Droits' if fr else 'Rights')+'}\n'+tex(RIGHTS_FR if fr else RIGHTS_EN)+'\n'
    s+=r'\clearpage\tableofcontents\clearpage'+'\n'
    return s

def appendix(rows,held,omitted,lang):
    fr=lang=='fr';s=r'\clearpage\section*{'+('Provenance de chaque page' if fr else 'Page-by-page provenance')+r'}\addcontentsline{toc}{section}{'+('Provenance des pages' if fr else 'Page provenance')+'}\n'
    s+=r'{\footnotesize\setlength\LTleft{0pt}\setlength\LTright{0pt}\begin{longtable}{@{}p{.20\linewidth}p{.42\linewidth}p{.31\linewidth}@{}}\toprule Scan & '+('Base du français & Traduction / état' if fr else 'French base & Translation / state')+r'\\\midrule\endhead'+'\n'
    for r in rows:
        state=('anglais préparé ici' if fr else 'English prepared here') if r['state of the English'].startswith('English missing') else (('anglais de l’auteur ; inchangé' if fr else 'author’s English; unchanged') if r['state of the English']=='already English' else r['English from'])
        s+=tex(r['page'])+' & '+tex(r['base of the French'])+' & '+tex(state)+r'\\'+'\n'
    s+=r'\bottomrule\end{longtable}}'+'\n'+r'\section*{'+('Pages absentes et omissions' if fr else 'Pages not included and omissions')+'}\n'
    if not held and not omitted:s+=tex('Aucune page n’est répertoriée comme retenue à part dans les données fournies.' if fr else 'No held page is listed for this book in the supplied records.')+'\n'
    else:
        s+=r'\begin{description}[style=nextline,leftmargin=0pt]'+'\n'
        for r in held:s+=r'\item['+tex(r['page'])+'] '+tex(r['why it is not in this package'])+'\n'
        for page,why in omitted.items():s+=r'\item['+tex(page)+'] '+tex('Texte d’un autre auteur ou feuille réemployée : non reproduit ; voir THIRD_PARTY.tsv.' if fr else 'Material by another author or a reused sheet: not reproduced; see THIRD_PARTY.tsv.')+'\n'
        s+=r'\end{description}'+'\n'
    return s+r'\end{document}'+'\n'

def load_omissions():
    result={}
    for p in ROOT.glob('review_*/THIRD_PARTY.tsv'):
        for row in tsv(p):
            page=row.get('page','')
            if page:result[page]=row.get('evidence') or row.get('reason') or 'Third-party printed or typed material identified in supplied text.'
    return result

def load_page_kinds():
    result={}
    for p in ROOT.glob('review_*/PAGE_KINDS.tsv'):
        for row in tsv(p):
            if row.get('page'):result[row['page']]=row
    return result

def presentation_fixes(page,lang,s):
    """Explicit, source-local layout/syntax patches. No semantic change is allowed."""
    for path in sorted((ROOT/'scripts').glob('*presentation_patches*.json')):
        data=json.loads(path.read_text())
        for p in data:
            if p['page']==page and p.get('language','both') in ['both',lang]:
                if p.get('regex'):s=re.sub(p['before'],p['after'],s,count=p.get('count',0),flags=re.M)
                else:
                    if p['before'] not in s:raise RuntimeError('Patch absent '+page+' '+str(p))
                    s=s.replace(p['before'],p['after'],p.get('count',-1))
    return fix_tikz(s)

def generate(source,book,lang,include_app=True):
    rows=[r for r in tsv(source/'records/PAGES.tsv') if r['cote'] in book['cotes'].split()]
    held=[r for r in tsv(source/'records/HELD.tsv') if r['page'].split('_scan')[0] in book['cotes'].split()]
    omit={p:w for p,w in load_omissions().items() if any(r['page']==p for r in rows)}
    kinds=load_page_kinds()
    chunks=[r'\providecommand\ARedition{full}'+'\n'+r'\def\ARlanguage{'+lang+'}\n'+r'\input{style.tex}'+'\n'+front(book,lang)]
    marks=[];mapping=[];variants=[]
    titles=book["titles of the cotes (the archive's)"].split(' | ')
    for ci,cote in enumerate(book['cotes'].split()):
        chunks.append(r'\ARchapter{'+cote+'}{'+tex(titles[ci] if ci<len(titles) else cote)+'}\n')
        for r in sorted([r for r in rows if r['cote']==cote],key=lambda x:int(x['scan'])):
            page=r['page'];p=(source/'french' if lang=='fr' else ROOT/'english_new')/cote/(page+'.tex')
            s=p.read_text();original=s
            s=presentation_fixes(page,lang,s)
            ann=Annotator(page,lang)
            first='firstreadingtrue' if 'a first reading' in r['state of the English'] else 'firstreadingfalse'
            chunks.append('\n% SOURCE '+page+' SHA256 '+hashlib.sha256(original.encode()).hexdigest()+'\n'+r'\AR'+first+'\n'+r'\ARsourcepage{'+page+'}\n')
            if page in omit:
                s=r'\scanpage{'+r['scan']+'}\n'+r'\ARheading{'+('Pièce d’un autre auteur ou feuille réemployée' if lang=='fr' else 'Material by another author or a reused sheet')+'}\n'+tex('Texte non reproduit. La notice de ce scan est conservée ; les éléments d’attribution figurent dans THIRD_PARTY.tsv.' if lang=='fr' else 'Text not reproduced. This scan remains represented; attribution evidence is recorded in THIRD_PARTY.tsv.')+'\n'
            parsed=ann.parse(s)
            if page in kinds and page not in omit:
                heading=kinds[page].get('heading_'+lang) or ('Texte dactylographié' if lang=='fr' else 'Typescript')
                scanpos=re.search(r'\\ARsourceMark\{[^}]+\}\{\\scanpage\{[^}]+\}\}',parsed)
                if scanpos:parsed=parsed[:scanpos.end()]+'\n'+r'\ARheading{'+tex(heading)+'}\n'+parsed[scanpos.end():]
            inventory=','.join(m['kind']+':'+m['source_id'] for m in ann.marks if m['kind'] in ['unsure','illegible'])
            chunks.append(r'\ARscanmarkinventory{'+inventory+'}\n')
            chunks.append(parsed+'\n'+r'\ARsourceend{}'+'\n')
            if include_app:chunks.append(ann.apparatus())
            marks+=ann.marks
            variants += [{'page':page,'language':lang,'source_id':e['id'],'kind':e['kind'],'line':e['line']} for e in ann.entries]
            mapping.append({'book':book['book'],'language':lang,'page':page,'cote':cote,'scan':r['scan'],'included_as':'omission notice' if page in omit else 'transcription','first_reading':str('a first reading' in r['state of the English']),'source_sha256':hashlib.sha256(original.encode()).hexdigest()})
    chunks.append(appendix(rows,held,omit,lang))
    master=''.join(chunks)
    key=book['book'];L=lang.upper();(ROOT/f'{key}_{L}_master.tex').write_text(master)
    for edition,suffix in [('reading','lecture' if lang=='fr' else 'reading'),('full','complet' if lang=='fr' else 'full')]:
        body=master.replace(r'\providecommand\ARedition{full}',r'\def\ARedition{'+edition+'}',1)
        (ROOT/f'{key}_{L}_{suffix}.tex').write_text(body)
    return marks,variants,mapping

def write_tsv(path,rows,cols):
    with Path(path).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols,delimiter='\t');w.writeheader();w.writerows(rows)

@contextlib.contextmanager
def compiler_slot():
    """A two-process gate shared by every independently launched book build."""
    folder=ROOT.parent/'work/compile_slots';folder.mkdir(parents=True,exist_ok=True)
    handles=[(folder/str(n)).open('a') for n in range(2)]
    active=None
    try:
        while active is None:
            for h in handles:
                try:fcntl.flock(h,fcntl.LOCK_EX|fcntl.LOCK_NB);active=h;break
                except BlockingIOError:pass
            if active is None:time.sleep(.25)
        yield
    finally:
        if active:fcntl.flock(active,fcntl.LOCK_UN)
        for h in handles:h.close()

def compile_file(p,passes=2):
    env=os.environ.copy();special=ROOT.parent/'work/tex_environment.json'
    if special.exists():env.update(json.loads(special.read_text()))
    stem=p.stem;out=ROOT/'logs';out.mkdir(exist_ok=True)
    env['TEXINPUTS']=str(ROOT)+':'+env.get('TEXINPUTS','')
    env['TEXMFCACHE']=str(out/'texcache');env['TEXMFVAR']=str(out/'texcache')
    (out/'texcache').mkdir(exist_ok=True)
    code=0
    receipt=out/(stem+'.success.json');receipt.unlink(missing_ok=True)
    with compiler_slot():
        source_hashes={x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [p,ROOT/'style.tex']}
        for run in range(passes):
            with (out/(stem+'.console.txt')).open('w') as f:
                c=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-output-directory='+str(out),str(p)],cwd=ROOT.parent,env=env,stdout=f,stderr=subprocess.STDOUT)
            code=c.returncode
            if code:break
        if any(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=value for name,value in source_hashes.items()):
            code=3
            with (out/(stem+'.console.txt')).open('a') as f:f.write('\nBuild inputs changed during compilation; no success receipt issued.\n')
        for suffix in ['.ar-links.tsv','.ar-scans.tsv','.ar-scales.tsv']:
            for base in [ROOT.parent,ROOT]:
                generated=base/(stem+suffix)
                if generated.exists():shutil.move(str(generated),out/(stem+suffix))
    if not code and (out/(stem+'.pdf')).exists():
        shutil.copyfile(out/(stem+'.pdf'),ROOT/(stem+'.pdf'))
        receipt.write_text(json.dumps({'stem':stem,'passes':passes,'date':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sha256':dict(source_hashes,**{stem+'.pdf':hashlib.sha256((ROOT/(stem+'.pdf')).read_bytes()).hexdigest()})},indent=2))
    return stem,code

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,default=ROOT.parent/'source');ap.add_argument('--book',action='append');ap.add_argument('--cote');ap.add_argument('--language',choices=['fr','en','both'],default='both');ap.add_argument('--compile',action='store_true');ap.add_argument('--compile-only',action='store_true');ap.add_argument('--no-apparatus',action='store_true');ap.add_argument('--jobs',type=int,default=1);ap.add_argument('--passes',type=int,default=2);args=ap.parse_args()
    books=tsv(args.source/'records/BOOKS.tsv')
    if args.book:books=[b for b in books if b['book'] in args.book]
    if args.cote:
        original=next(b for b in books if args.cote in b['cotes'].split());idx=original['cotes'].split().index(args.cote)
        books=[{'book':'COTE-'+args.cote,'cotes':args.cote,"titles of the cotes (the archive's)":original["titles of the cotes (the archive's)"].split(' | ')[idx],'pages':sum(r['cote']==args.cote for r in tsv(args.source/'records/PAGES.tsv'))}]
    langs=['fr','en'] if args.language=='both' else [args.language]
    if not args.compile_only:
        allmarks=[];allvars=[];allmaps=[]
        for b in books:
            for lang in langs:
                try:
                    m,v,p=generate(args.source,b,lang,not args.no_apparatus);allmarks+=m;allvars+=v;allmaps+=p;print('GENERATED',b['book'],lang,len(p),flush=True)
                except Exception as e:print('GENERATION FAILED',b['book'],lang,e,flush=True);raise
        suffix='all' if not args.book and not args.cote else '-'.join(b['book'] for b in books)
        write_tsv(ROOT/'qa'/('MARKS_'+suffix+'.tsv'),allmarks,['page','language','line','kind','source_id'])
        write_tsv(ROOT/'qa'/('VARIANTS_'+suffix+'.tsv'),allvars,['page','language','source_id','kind','line'])
        write_tsv(ROOT/'qa'/('PAGE_COVERAGE_'+suffix+'.tsv'),allmaps,['book','language','page','cote','scan','included_as','first_reading','source_sha256'])
    if args.compile:
        files=[]
        for b in books:
            for lang in langs:
                for suf in (['lecture','complet'] if lang=='fr' else ['reading','full']):files.append(ROOT/(b['book']+'_'+lang.upper()+'_'+suf+'.tex'))
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as ex:
            failures=0
            for stem,code in ex.map(lambda p:compile_file(p,args.passes),files):
                print('COMPILED',stem,'OK' if code==0 else 'FAILED',flush=True);failures+=bool(code)
        if failures:raise SystemExit(1)
if __name__=='__main__':main()
