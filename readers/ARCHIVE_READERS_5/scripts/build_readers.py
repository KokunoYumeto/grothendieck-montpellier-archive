#!/usr/bin/env python3
"""Build both annotated masters and four editions per archive book.

Inputs are the supplied archive directory and english_new. The input archive is
never changed. All presentation repairs are explicit in layout_patches.json.
Run with --generate, --compile, --book AR55, or --cote 55.
"""
from __future__ import annotations
import argparse, collections, csv, hashlib, json, os, re, subprocess, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT=Path(__file__).resolve().parents[1]
EDITORIAL=json.loads((ROOT/'scripts/editorial_labels.json').read_text()) if (ROOT/'scripts/editorial_labels.json').exists() else {'headings':{},'exclusions':{}}
MARKS={'unsure':'U','illegible':'I','deleted':'D','inserted':'A'}
KINDS={'unsure':'doubt','illegible':'illegible','deleted':'deletion','inserted':'insertion'}
TEXTMACROS={'text','textrm','textit','textbf','mbox','parbox','texttt','operatorname','mathrm','tag','textcircled','rlap','llap','hbox'}
MATHENVS={'aligned','gathered','array','matrix','pmatrix','bmatrix','smallmatrix','cases','tikzcd'}

def rows(path):
    with Path(path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def tsv(path,headers,data):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    with Path(path).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(headers);w.writerows(data)
def esc(s):
    return ''.join({'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','→':r'\ensuremath{\to}'}.get(c,c) for c in s)
def uncomment(t):return re.sub(r'(?<!\\)%[^\n]*',lambda m:' '*(len(m[0])),t)
def group_end(t,i):
    assert t[i]=='{',(i,t[max(0,i-20):i+60])
    d=1;j=i+1
    while j<len(t):
        if t[j]=='\\':j+=2;continue
        if t[j]=='{':d+=1
        if t[j]=='}':
            d-=1
            if not d:return j
        j+=1
    raise ValueError('Unclosed brace at '+str(i))

def mode_map(t):
    """Lexical math context for apparatus excerpts; does not parse mathematics."""
    modes=[False]*(len(t)+1);math=False;stack=[];env=[];i=0
    while i<len(t):
        modes[i]=math
        if t.startswith('\\[',i) or t.startswith('\\(',i):
            math=True;modes[i+1]=math;i+=2;continue
        if t.startswith('\\]',i) or t.startswith('\\)',i):
            modes[i+1]=math;math=False;i+=2;continue
        if t[i]=='$':
            if t.startswith('$$',i):modes[i+1]=math;i+=1
            math=not math;i+=1;continue
        if t[i]=='\\':
            m=re.match(r'\\([A-Za-z]+)',t[i:])
            if m:
                cmd=m[1];j=i+len(m[0]);modes[i:j]=[math]*(j-i)
                if cmd in ('begin','end') and j<len(t) and t[j]=='{':
                    k=group_end(t,j);name=t[j+1:k]
                    modes[j:k+1]=[math]*(k+1-j)
                    if cmd=='begin':
                        env.append((name,math))
                        if name in MATHENVS:math=True
                        elif name in {'tikzpicture','tabular'}:math=False
                    elif env:
                        for z in range(len(env)-1,-1,-1):
                            if env[z][0]==name:math=env[z][1];env=env[:z];break
                    i=k+1;continue
                if cmd=='tag' and j<len(t) and t[j]=='*':modes[j]=math;j+=1
                if cmd in TEXTMACROS and j<len(t) and t[j]=='{':
                    stack.append(math);modes[j]=math;math=False;i=j+1;continue
                i=j;continue
            if i+1<len(t):modes[i+1]=math
            i+=2;continue
        if t[i]=='{':stack.append(math)
        elif t[i]=='}' and stack:math=stack.pop()
        i+=1
    return modes

class Annotator:
    def __init__(self,text,page):
        self.text=uncomment(text);self.page=page;self.counts=collections.Counter();self.nodes=[]
        self.modes=mode_map(self.text)
        self.tree=self.parse(0,len(self.text))
    def parse(self,a,b):
        out=[];pos=a;i=a
        while i<b:
            if self.text[i]!='\\':i+=1;continue
            m=re.match(r'\\(unsure|illegible|deleted|inserted)\s*\{',self.text[i:b])
            if not m:i+=2;continue
            name=m[1];q=i+len(m[0])-1;k=group_end(self.text,q)
            if k>=b:raise ValueError((self.page,i,'mark crosses group'))
            out.append(self.text[pos:i]);self.counts[name]+=1
            n={'name':name,'id':f'{self.page}-{MARKS[name]}{self.counts[name]:04d}',
               'line':self.text.count('\n',0,i)+1,'math':self.modes[i],
               'raw':self.text[q+1:k],'children':None}
            self.nodes.append(n);n['children']=self.parse(q+1,k);out.append(n);pos=k+1;i=k+1
        out.append(self.text[pos:b]);return out
    def render(self,tree=None,mode='master'):
        out=[]
        for n in self.tree if tree is None else tree:
            if isinstance(n,str):out.append(n);continue
            sid=n['id'];name=n['name'];inner=self.render(n['children'],mode)
            if name=='unsure':
                first=self.first(n['children'],mode)
                full=r'\ARdoubtfull{'+sid+'}{'+inner+'}'
                read=r'\ARdotted{'+sid+'}{'+first+'}'
            elif name=='illegible':
                full=r'\ARillegiblefull{'+sid+'}{'+inner+'}';read=r'\ARillegibleread{'+sid+'}'
            elif name=='deleted':full=r'\ARdeleted{'+sid+'}{'+inner+'}';read=r'\ARomission{}'
            else:full=r'\ARinserted{'+sid+'}{'+inner+'}';read=inner
            if mode=='master':out.append(r'\var{'+full+'}{'+read+'}{'+KINDS[name]+'}{'+sid+'}')
            else:out.append(full if mode=='full' else read)
        return ''.join(out)
    def first(self,tree,mode):
        # A top-level pipe separates readings. Braces in literal pieces protect
        # pipes belonging to a nested mathematical/text construction.
        out=[];depth=0;dollars=0
        for n in tree:
            if isinstance(n,dict):out.append(self.render([n],mode));continue
            i=0
            while i<len(n):
                c=n[i]
                if c=='\\' and i+1<len(n):out.append(n[i:i+2]);i+=2;continue
                if c=='{':depth+=1
                if c=='}':depth-=1
                if c=='$':dollars+=1
                if c=='|' and depth==0:
                    return ''.join(out)+('$' if dollars%2 else '')
                out.append(c);i+=1
        return ''.join(out)
    def apparatus(self):
        out=[]
        for n in self.nodes:
            if n['name']=='illegible':
                full=r'\ARillegiblefull{'+n['id']+'}{'+self.render(n['children'],'full')+'}'
                read=r'\ARillegibleread{'+n['id']+'}'
                out.append(r'\ARentry{'+n['id']+'}{illegible}{'+full+'}{'+read+'}')
                continue
            full=self.render(n['children'],'full')
            read='' if n['name']=='deleted' else self.first(n['children'],'reading') if n['name']=='unsure' else self.render(n['children'],'reading')
            if n['math']:
                full=appmath(full);read=appmath(read) if read.strip() else r'\ARomitted'
            else:
                full=full or r'\ARempty';read=read or r'\ARomitted'
            out.append(r'\ARentry{'+n['id']+'}{'+KINDS[n['name']]+'}{'+full+'}{'+read+'}')
        if not out:return ''
        return '\n\\ifARreading\\else\n\\begin{ARapparatus}\n'+'\n'.join(out)+'\n\\end{ARapparatus}\n\\fi\n'

def appmath(s):
    # A fragment inherits its math setting. Empty delimiters only make that
    # fragment independently printable; they add no manuscript characters.
    l=len(re.findall(r'\\left(?![A-Za-z])',s));r=len(re.findall(r'\\right(?![A-Za-z])',s))
    if r>l:s=r'\left.'*(r-l)+s
    if l>r:s+=r'\right.'*(l-r)
    return r'\ARappmath{'+s+'}'

def apply_patches(t,page,lang,patches,events):
    for p in patches:
        if p.get('page')!=page or p.get('language','both') not in ('both',lang):continue
        old,new=p['before'],p['after'];count=t.count(old)
        if count:
            t=t.replace(old,new,p.get('count',-1));events.append((page,lang,p.get('line',''),old,new,p['reason'],count))
        elif p.get('required',True):raise ValueError(f'Unmatched patch {page} {lang}: {old[:80]}')
    return t

def normalize_tikz(t,page,lang,events):
    pat=re.compile(r'\\begin\{tikzcd\}(?:\[[^\n]*?\])?.*?\\end\{tikzcd\}',re.S)
    def fix(m):
        old=m[0]
        # A one-column multicolumn is redundant in a TikZ matrix of math
        # nodes and invokes text-mode array machinery. Keep its exact label.
        pieces=[];pos=0
        for mc in re.finditer(r'\\multicolumn\{1\}\{c\}\{',old):
            q=mc.end()-1;k=group_end(old,q)
            pieces.extend([old[pos:mc.start()],'{'+old[q+1:k]+'}']);pos=k+1
        if pieces:
            new=''.join(pieces)+old[pos:]
            events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Use the same centered label as a TikZ math node instead of a redundant one-column array wrapper.',1));old=new
        # Two double quotes are legal TikZ syntax for an empty named label.
        # Only the two supplied pages with doubled nonempty label delimiters
        # use the transcription error repaired here.
        cleaned=re.sub(r'"{2,}','"',old) if page in {'83_scan025','83_scan027'} else old
        if cleaned!=old:
            events.append((page,lang,t.count('\n',0,m.start())+1,old,cleaned,'Remove duplicated TikZ quote delimiters in labels; printed label content unchanged.',1))
        old=cleaned
        head=re.match(r'\\begin\{tikzcd\}(?:\[([^\]]*)\])?',old)
        if 'ampersand replacement' in (head[1] or ''):return old
        content=old[head.end():-len(r'\end{tikzcd}')]
        out=[];depth=0;env=[];i=0
        while i<len(content):
            em=re.match(r'\\(begin|end)\{([^}]+)\}',content[i:])
            if em:
                if em[1]=='begin':env.append(em[2])
                elif env:env.pop()
                out.append(em[0]);i+=len(em[0]);continue
            c=content[i]
            if c=='\\' and i+1<len(content):out.append(content[i:i+2]);i+=2;continue
            if c=='{':depth+=1
            if c=='}':depth-=1
            out.append(r'\&' if c=='&' and not env and depth==0 else c);i+=1
        opts='ampersand replacement=\\&'+(','+head[1] if head[1] else '')
        new=r'\begin{tikzcd}['+opts+']'+''.join(out)+r'\end{tikzcd}'
        events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Token-safe TikZ cell separators inside annotated macro arguments; drawing unchanged.',1))
        return new
    return pat.sub(fix,t)

def normalize_boxes(t,page,lang,events):
    def ellipse(m):
        new='ellipse ('+m[1]+' and '+m[2]+')'
        events.append((page,lang,t.count('\n',0,m.start())+1,m[0],new,'Use TikZ ellipse radius syntax; both numerical radii are unchanged.',1));return new
    t=re.sub(r'ellipse\s*\(\s*([.0-9]+(?:cm|mm|pt)?)\s*,\s*([.0-9]+(?:cm|mm|pt)?)\s*\)',ellipse,t)
    pat=re.compile(r'\\tikz\[baseline=-\.5ex\]\{\\node\[rotate=(-?\d+)\] \{\$(.*?)\$\};\}')
    def rot(m):
        new=r'\rotatebox{'+m[1]+r'}{\('+m[2]+r'\)}'
        events.append((page,lang,t.count('\n',0,m.start())+1,m[0],new,'Render the same rotated math glyph without a nested TikZ picture inside a label.',1));return new
    t=pat.sub(rot,t);out=[];pos=0
    for m in re.finditer(r'\\diagram\s*\{',t):
        if m.start()<pos:continue
        q=m.end()-1;k=group_end(t,q);inner=t[q+1:k]
        if inner.lstrip().startswith(r'\begin{array}'):
            old=t[m.start():k+1];new=r'\diagram{\(\displaystyle '+inner+r'\)}'
            out.extend([t[pos:m.start()],new]);pos=k+1
            events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Supply math mode for a bare array in a diagram; mathematical content unchanged.',1))
    return ''.join(out)+t[pos:]

def normalize_bare_marks(t,page,lang,events):
    out=[];pos=0
    for m in re.finditer(r'\\(unsure|illegible|deleted|inserted)(?![A-Za-z])',uncomment(t)):
        if m.start()<pos:continue
        j=m.end()
        while j<len(t) and t[j].isspace():j+=1
        if j==len(t) or t[j]=='{':continue
        token=re.match(r'\\[A-Za-z]+|\\.|.',t[j:],re.S)[0]
        old=t[m.start():j+len(token)];new='\\'+m[1]+'{'+token+'}'
        out.extend([t[pos:m.start()],new]);pos=j+len(token)
        events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Brace a single-token mark argument; its printed content and mark are unchanged.',1))
    return ''.join(out)+t[pos:]

def normalize_math_syntax(t,page,lang,events):
    out=[];pos=0
    for m in re.finditer(r'\\(?:underline|overline|widehat|widetilde|bar|vec|hat|tilde)\s*(?=\\(?:unsure|deleted|inserted|illegible)\s*\{)',t):
        q=t.index('{',m.end());k=group_end(t,q)+1
        old=t[m.start():k];new=t[m.start():m.end()]+'{'+t[m.end():k]+'}'
        out.extend([t[pos:m.start()],new]);pos=k
        events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Group a marked argument of a math accent before expanding its full/reading forms; content unchanged.',1))
    t=''.join(out)+t[pos:]
    # Explicit empty alignment cells avoid amsmath lookahead crossing a cell
    # boundary. This does not add a glyph or mathematical expression.
    def fix(m):
        old=m[0];new=old[:-1]+'{}&'
        events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Explicit empty first alignment cell; no visible change.',1))
        return new
    t=re.sub(r'\\begin\{aligned\}\s*&|(?<!\\)\\\\(?:\[[^\]]*\])?\s*&',fix,t)
    # A TeX command with an argument must be grouped when it is a script.
    pat=re.compile(r'([_^])\s*(\\(?:mathbb|mathcal|mathfrak|mathscr|mathrm|text|operatorname|overline|underline|widehat|widetilde|bar|vec|hat|tilde|unsure|deleted|inserted)\s*)')
    out=[];pos=0
    for m in pat.finditer(t):
        if m.start()<pos:continue
        j=m.end()
        if j>=len(t):continue
        if t[j]=='{':k=group_end(t,j)+1
        else:k=j+len(re.match(r'\\[A-Za-z]+|\\.|.',t[j:],re.S)[0])
        old=t[m.start():k];new=m[1]+'{'+t[m.start(2):k]+'}'
        out.extend([t[pos:m.start()],new]);pos=k
        events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Group a command and its argument in a script; visible mathematical characters unchanged.',1))
    t=''.join(out)+t[pos:]
    # Accented prose accidentally placed in math is a textual label, and needs
    # its text font so that no character disappears.
    modes=mode_map(uncomment(t));out=[];pos=0
    for m in re.finditer(r'(?<![A-Za-z\\])[A-Za-zÀ-ÿ]*[À-ÿ][A-Za-zÀ-ÿ]*(?![A-Za-z])',t):
        if modes[m.start()]:
            old=m[0];new=r'\text{'+old+'}';out.extend([t[pos:m.start()],new]);pos=m.end()
            events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Set an accented prose label in text font to retain its glyphs; wording unchanged.',1))
    t=''.join(out)+t[pos:]
    modes=mode_map(uncomment(t));out=[];pos=0
    symbols='alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega simeq'.split()
    for m in re.finditer(r'\\(?:'+'|'.join(symbols)+r')(?![A-Za-z])',uncomment(t)):
        if not modes[m.start()]:
            old=m[0];new=r'\ensuremath{'+old+'}';out.extend([t[pos:m.start()],new]);pos=m.end()
            events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Use the math font for a mathematical symbol transcribed outside math delimiters; character unchanged.',1))
    return ''.join(out)+t[pos:]

def remove_source_scaling(t,page,lang,events):
    def minimum(m):
        value=float(m[1])
        if value>=.7:return m[0]
        new='scale=0.7'
        events.append((page,lang,t.count('\n',0,m.start())+1,m[0],new,'Raise a pre-existing drawing scale below the required 70 percent minimum; coordinates, labels and edges unchanged.',1));return new
    t=re.sub(r'(?<![A-Za-z])scale\s*=\s*(0?\.\d+)',minimum,t)
    out=[];pos=0
    for m in re.finditer(r'\\resizebox\s*\{',t):
        if m.start()<pos:continue
        q=m.end()-1;e1=group_end(t,q);q2=e1+1
        while t[q2].isspace():q2+=1
        if t[q2]!='{':continue
        e2=group_end(t,q2);q3=e2+1
        while t[q3].isspace():q3+=1
        if t[q3]!='{':continue
        e3=group_end(t,q3);old=t[m.start():e3+1];new=t[q3+1:e3]
        out.extend([t[pos:m.start()],new]);pos=e3+1
        events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Remove pre-existing unchecked scaling; fit only this drawing by audited source-local layout if required.',1))
    return ''.join(out)+t[pos:]

def pad_tikz_rows(t,page,lang,events):
    pat=re.compile(r'\\begin\{tikzcd\}(?:\[[^\n]*?\])?.*?\\end\{tikzcd\}',re.S)
    def fix(m):
        old=m[0];head=re.match(r'\\begin\{tikzcd\}(?:\[([^\]]*)\])?',old)
        s=old[head.end():-len(r'\end{tikzcd}')];rows_=[];start=0;cols=1;depth=0;env=[];i=0
        while i<len(s):
            em=re.match(r'\\(begin|end)\{([^}]+)\}',s[i:])
            if em:
                if em[1]=='begin':env.append(em[2])
                elif env:env.pop()
                i+=len(em[0]);continue
            if s[i]=='\\' and i+1<len(s):
                if depth==0 and not env:
                    if s[i:i+2]==r'\&':cols+=1
                    elif s[i:i+2]==r'\\':rows_.append((s[start:i],cols));start=i+2;cols=1
                i+=2;continue
            if s[i]=='{':depth+=1
            if s[i]=='}':depth-=1
            i+=1
        rows_.append((s[start:],cols));width=max(c for row,c in rows_)
        newrows=[];changed=False
        for row,c in rows_:
            if row.strip() and c<width:row+=r' \& {}'*(width-c);changed=True
            newrows.append(row)
        if not changed:return old
        new=old[:head.end()]+r'\\'.join(newrows)+r'\end{tikzcd}'
        events.append((page,lang,t.count('\n',0,m.start())+1,old,new,'Explicit blank cells at existing diagram grid intersections so arrows to empty positions compile; no label or edge changed.',1))
        return new
    return pat.sub(fix,t)

RIGHTS_EN="The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down."
RIGHTS_FR="Les droits sur l’œuvre originale appartiennent à son auteur ou à ses représentants ou ayants droit. Notre transcription, notre traduction, nos corrections et notre composition ont été produites par une IA. Elles n’ont pas d’auteur humain et, selon notre compréhension, ne sont pas protégées par le droit d’auteur ; si un droit nous appartient néanmoins, il est dédié au domaine public sous CC0 1.0. Tout ce travail reproduit ou traduit l’œuvre originale : rien ici n’accorde donc de licence ni n’autorise la reproduction, la traduction ou toute autre utilisation de cette œuvre. Cette édition est publiée à des fins éducatives et non lucratives, et nous ne revendiquons aucun droit que nous ne détenons pas. Si vous détenez des droits sur cette œuvre et vous opposez à sa publication ici, veuillez ouvrir une issue GitHub et nous la retirerons."
CREDITS=["AI-transcribed and AI-checked against the scans by OpenAI models; the second pass by GPT-6 Astra (ChatGPT Pro mode)","AI-translated by GPT-6.1 Sol at reasoning effort max (OpenAI API, Flex tier; pages of run 20261122) and GPT-6.2 Sol at reasoning effort max (OpenAI API, Batch; pages of run 20261126), some pages carried over from an earlier translation by Claude Opus 5.5 at effort high (run propagated); changes carried into the English and terms made one by GPT-6 Astra (ChatGPT Pro mode)","this edition built by GPT-6 Astra (ChatGPT Pro mode)"]

def front(book,lang,form,pages,builddate):
    fr=lang=='FR';reading=form in ('lecture','reading');titles=book["titles of the cotes (the archive's)"].split(' | ')
    label=('Édition de lecture' if reading else 'Édition complète') if fr else ('Reading edition' if reading else 'Full edition')
    which='Quel livre lire' if fr else 'Which book to read'
    choices=[('FR lecture','Le texte français dans sa forme de lecture. Les suppressions sont omises et les ajouts intégrés.'),('FR complet','Le texte français avec toutes les marques et les variantes. À lire pour examiner les choix de transcription.'),('EN reading','La traduction anglaise dans sa forme de lecture. À lire pour suivre le texte avec les doutes discrets.'),('EN full','La traduction anglaise avec toutes les marques et les variantes. À lire pour examiner les passages incertains et les interventions manuscrites.')] if fr else [('FR lecture','The French text in its reading form. Read it for a continuous French text with insertions integrated and deletions omitted.'),('FR complet','The French text with all marks and variants. Read it to examine the transcription and its uncertain readings.'),('EN reading','The English translation in its reading form. Read it for a continuous English text with unobtrusive doubt marks.'),('EN full','The English translation with all marks and variants. Read it to examine uncertain readings and manuscript interventions in English.')]
    out=[r'\begin{titlepage}\thispagestyle{empty}',r'\vspace*{15mm}\noindent{\Large Alexander Grothendieck}\par\vspace{14mm}',r'{\LARGE\bfseries '+esc(book['book'])+r'\par}\vspace{8mm}']
    for t in titles:out.append(r'{\large '+esc(t)+r'\par}\medskip')
    out.extend([r'\vfill\noindent '+esc('Cotes : ' if fr else 'Cotes: ')+esc(book['cotes'])+r'\par',r'\medskip\noindent{\Large '+label+r'}\par',r'\medskip\noindent '+('Date de composition : ' if fr else 'Build date: ')+builddate+r'\par',r'\end{titlepage}',r'\chapter*{'+which+'}'])
    for name,desc in choices:out.append(r'\noindent\textbf{'+esc(book['book']+' '+name)+r'.} '+desc+r'\par\medskip')
    out.append(r'\chapter*{'+('Préface et crédits' if fr else 'Preface and credits')+'}')
    out.append(('Les suppressions disparaissent du texte de lecture et les ajouts y sont intégrés ; un soulignement pointillé discret signale un mot douteux et un petit [...] une place illisible, avec un lien vers le scan. Certaines lectures sont nos meilleures conjectures, et les numéros du scan et du manuscrit dans la marge ouvrent le scan.' if fr else 'The reading text omits deletions and integrates insertions; a faint dotted underline marks a doubtful word and a small [...] an illegible place, each linked to the scan. Some readings are our best guesses, and the scan and manuscript page numbers in the margin open the scan.')+r'\par\medskip')
    out.append(('La mention « première lecture » signifie que cette page n’a pas encore été vérifiée une seconde fois sur le scan.' if fr else 'The label “first reading” means that the page has not yet been checked a second time against its scan.')+r'\par\medskip')
    out.append(('L’édition complète conserve les alternatives, les suppressions, les ajouts et les notes marginales ; ses entrées donnent la lecture du manuscrit, le texte de lecture et le genre de marque. Aucune faute présumée de l’auteur n’est corrigée.' if fr else 'The full edition retains alternatives, deletions, insertions and marginal notes; its entries give the manuscript reading, the reading text and the kind of mark. No presumed slip by the author is corrected.')+r'\par\medskip')
    out.append(('Les doutes contenus dans un passage omis sont accessibles par le lien du numéro de scan ; ils n’ajoutent aucun signe au texte de lecture.' if fr else 'Doubts within an omitted passage are covered by the scan-number link; they add no sign to the reading text.')+r'\par\medskip')
    for c in CREDITS:out.append(esc(c)+r'.\par\medskip')
    out.append(('Les traductions manquantes ont également été rédigées dans cette édition par GPT-6 Astra (ChatGPT Pro mode). Les crédits de la seconde passe décrivent le travail antérieur ; les pages marquées « première lecture » en sont explicitement exceptées.' if fr else 'The missing English translations were also written for this edition by GPT-6 Astra (ChatGPT Pro mode). The second-pass credit describes prior work; pages marked “first reading” are explicitly excepted.')+r'\par\medskip')
    if any('hua' in x['base of the French'].lower() or 'commutator' in x['base of the French'].lower() for x in pages):
        out.append(('Le projet Commutator de Michel Hua a été consulté comme témoin lors de la seconde passe, aux pages indiquées dans le tableau de provenance ; cette transcription témoin n’est pas reproduite.' if fr else 'Michel Hua’s Commutator project was consulted as a witness in the second pass on the pages identified in the provenance table; that witness transcription is not reproduced.')+r'\par\medskip')
    out.extend([r'\chapter*{'+('Droits' if fr else 'Rights')+'}',esc(RIGHTS_FR if fr else RIGHTS_EN),r'\clearpage\tableofcontents\clearpage'])
    return '\n'.join(out)+'\n'

def backmatter(pages,lang,excluded,held):
    fr=lang=='FR';out=[r'\chapter*{'+('Pages et imprimés omis' if fr else 'Omitted pages and printed material')+'}']
    omitted=[(x['page'],excluded[x['page']]) for x in pages if x['page'] in excluded]
    omitted.extend((x.get('page',''),x.get('why it is not in this package','')) for x in held if any(x.get('page','').startswith(p['cote']+'_') for p in pages))
    if omitted:
        out.append(('Les entrées suivantes indiquent les pages ou supports imprimés omis. Les annotations et le texte manuscrit identifiés sont conservés aux endroits indiqués.' if fr else 'The entries below identify omitted pages or printed substrates. Identified annotations and manuscript text are retained where indicated.')+r'\par\medskip')
        for page,why in omitted:
            why=EDITORIAL['exclusions'].get(page,{}).get(lang,why)
            out.append(r'\noindent\texttt{'+esc(page)+r'}: '+esc(why)+r'\par\medskip')
    else:out.append('Aucune page signalée comme retenue dans les documents fournis.' if fr else 'No pages are listed as held in the supplied records.')
    out.append(r'\chapter*{'+('Provenance de chaque page' if fr else 'Page provenance')+'}')
    out.append(r'\small\begin{longtable}{@{}p{.17\linewidth}p{.49\linewidth}p{.27\linewidth}@{}}')
    out.append(('Scan & Base du français & État / traduction' if fr else 'Scan & French base & State / translation')+r'\\\hline\endhead')
    for p in pages:
        provenance=p['base of the French'];state=p['state of the English'];run=p['English from']
        if state.startswith('English missing'):run='Written in this edition; first reading'
        out.append(esc(p['page'])+' & '+esc(provenance)+' & '+esc(run or state)+r'\\')
    out.append(r'\end{longtable}\normalsize')
    return '\n'.join(out)+'\n'

def generate(args):
    source=Path(args.source).resolve();allpages=rows(source/'records/PAGES.tsv');books=rows(source/'records/BOOKS.tsv');held=rows(source/'records/HELD.tsv')
    patches=json.loads((ROOT/'scripts/layout_patches.json').read_text()) if (ROOT/'scripts/layout_patches.json').exists() else []
    local_layout=json.loads((ROOT/'scripts/page_layout.json').read_text()) if (ROOT/'scripts/page_layout.json').exists() else {}
    excluded={};types={};retained={}
    for f in (ROOT/'audit').glob('*/excluded_pages.tsv'):
        for p in rows(f):excluded[p['page']]=p.get('reason',p.get('why',p.get('evidence','Third-party printed sheet.')))
    for f in (ROOT/'audit').glob('*/retained_annotations.tsv'):
        for p in rows(f):retained[p['page']]=p
    for f in (ROOT/'audit').glob('*/page_types.tsv'):
        for p in rows(f):types[p['page']]=p.get('type',p.get('heading',''))
    variants=[];coverage=[];events=[]
    selected=[b for b in books if not args.book or b['book'] in args.book]
    if args.cote:
        selected=[]
        for b in books:
            for c in args.cote:
                if c in b['cotes'].split():
                    i=b['cotes'].split().index(c);selected.append({'book':'AR'+c,'cotes':c,"titles of the cotes (the archive's)":b["titles of the cotes (the archive's)"].split(' | ')[i]})
    for b in selected:
        pages=[p for c in b['cotes'].split() for p in allpages if p['cote']==c]
        for lang in args.language:
            body=[];lastc=None
            for p in pages:
                page=p['page'];cote=p['cote'];scan=p['scan'];first='a first reading' in p['state of the English']
                if cote!=lastc:
                    i=b['cotes'].split().index(cote);title=b["titles of the cotes (the archive's)"].split(' | ')[i]
                    body.append(r'\chapter{'+esc('Cote '+cote)+r'}\noindent\textit{'+esc(title)+r'}\par\medskip');lastc=cote
                path=source/'french'/cote/(page+'.tex') if lang=='FR' else ROOT/'english_new'/cote/(page+'.tex')
                if not path.exists():
                    if args.allow_missing:continue
                    raise FileNotFoundError(path)
                raw=path.read_text();work=raw
                if page in retained:work=retained[page]['French LaTeX' if lang=='FR' else 'English LaTeX']
                text=apply_patches(work,page,lang,patches,events)
                text=normalize_tikz(text,page,lang,events)
                text=normalize_boxes(text,page,lang,events)
                text=normalize_bare_marks(text,page,lang,events)
                text=normalize_math_syntax(text,page,lang,events)
                text=remove_source_scaling(text,page,lang,events)
                text=pad_tikz_rows(text,page,lang,events)
                a=Annotator(text,page);master=a.render()
                # The original scan/cote marks are represented once, with the
                # authoritative viewer URL and first-reading status.
                master=re.sub(r'\\(?:scanpage|cotefile)\{[^}]*\}','',master)
                hidden=[];rendered=a.render(mode='reading')
                allmarks=[]
                for n in a.nodes:
                    if n['name'] in ('unsure','illegible'):allmarks.append(n['id']+':'+n['name'])
                    if n['name'] in ('unsure','illegible') and n['id'] not in rendered:hidden.append(n['id']+':'+n['name'])
                    variants.append((b['book'],lang,page,n['line'],n['id'],KINDS[n['name']],n['raw'],n['math']))
                body.append('% SOURCE '+page+' '+hashlib.sha256(raw.encode()).hexdigest())
                layout=local_layout.get(page)
                if layout:
                    if layout['mode'] in {'landscape','A3 landscape'}:
                        if layout['mode']=='A3 landscape':body.append(r'\newgeometry{layoutwidth=297mm,layoutheight=420mm,left=19mm,right=31mm,top=51mm,bottom=22mm,marginparwidth=22mm,marginparsep=5mm}\paperwidth=297mm\paperheight=420mm\pagewidth=\paperwidth\pageheight=\paperheight\begin{landscape}')
                        else:body.append(r'\newgeometry{left=19mm,right=31mm,top=51mm,bottom=22mm,marginparwidth=22mm,marginparsep=5mm}\begin{landscape}')
                        if layout['points']!=11:body.append(r'\fontsize{'+str(layout['points'])+'}{'+str(layout['points']*1.25)+r'}\selectfont')
                    else:body.append(r'\begingroup\fontsize{'+str(layout['points'])+'}{'+str(layout['points']*1.25)+r'}\selectfont\renewcommand\ARappsize{\fontsize{'+str(layout['points'])+'}{'+str(layout['points']*1.25)+r'}\selectfont}')
                    events.append((page,lang,'', '11pt portrait',json.dumps(layout,ensure_ascii=False),layout['reason'],1))
                body.append(r'\ARscan{'+cote+'}{'+scan+'}{'+('1' if first else '0')+'}{'+p["archive's viewer"]+'}{'+','.join(hidden)+'}{'+','.join(allmarks)+'}')
                if page in excluded:
                    body.append(r'\ARexcluded{'+esc(EDITORIAL['exclusions'].get(page,{}).get(lang,excluded[page]))+'}')
                if page not in excluded or page in retained:
                    if page in retained:body.append(r'\ARpageheading{'+('Annotations conservées' if lang=='FR' else 'Retained annotations')+'}')
                    typ=types.get(page,'')
                    if lang=='FR':typ=EDITORIAL['headings'].get(typ,typ)
                    if typ:body.append(r'\ARpageheading{'+esc(typ)+'}')
                    body.append(master)
                    body.append(a.apparatus())
                if layout:body.append(r'\par\ARflushnotes'+(r'\end{landscape}\restoregeometry\paperwidth=210mm\paperheight=297mm\pagewidth=\paperwidth\pageheight=\paperheight' if layout['mode'] in {'landscape','A3 landscape'} else r'\clearpage\endgroup'))
                coverage.append((b['book'],lang,page,cote,scan,first,'placeholder' if page in excluded else 'text',len(a.nodes),len(hidden)))
            master='\n'.join(body)+'\n';masterpath=ROOT/(b['book']+'_'+lang+'_master.tex');masterpath.write_text(master)
            for form in (('lecture','complet') if lang=='FR' else ('reading','full')):
                read=form in ('lecture','reading')
                content=(r'\documentclass[11pt,a4paper,oneside,openany]{book}'+'\n'+r'\newif\ifARreading'+('\n\\ARreadingtrue\n' if read else '\n\\ARreadingfalse\n')+r'\def\ARlanguage{'+lang+'}\n'+r'\input{style.tex}'+'\n'+r'\hypersetup{pdftitle={'+esc(b['book']+' '+lang+' '+form)+r'},pdfauthor={Alexander Grothendieck}}'+'\n'+r'\begin{document}'+'\n'+front(b,lang,form,pages,args.date)+master+backmatter(pages,lang,excluded,held)+r'\end{document}'+'\n')
                (ROOT/(b['book']+'_'+lang+'_'+form+'.tex')).write_text(content)
                print('GENERATED',b['book'],lang,form,len(pages),flush=True)
    suffix=('_'+'_'.join(args.book)) if args.book else ''
    tsv(ROOT/('audit/VARIANTS'+suffix+'.tsv'),['book','language','page','line','source id','kind','source content','math context'],variants)
    tsv(ROOT/('audit/BOOK_COVERAGE'+suffix+'.tsv'),['book','language','page','cote','scan','first reading','inclusion','variants','hidden mark proxies'],coverage)
    tsv(ROOT/('audit/LAYOUT_EDITS'+suffix+'.tsv'),['page','language','line','before','after','reason','count'],events)

def compile_one(path,env,passes=1):
    logdir=ROOT/'logs';logdir.mkdir(exist_ok=True)
    for run in range(passes):
        cp=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-output-directory='+str(logdir),path.name],cwd=ROOT,env=env,capture_output=True,text=True)
        (logdir/(path.stem+f'.pass{run+1}.stdout')).write_text(cp.stdout+'\n'+cp.stderr)
        if cp.returncode:return path.stem,cp.returncode,(cp.stdout+'\n'+cp.stderr)[-1800:]
    pdf=logdir/(path.stem+'.pdf')
    if pdf.exists():
        import shutil;shutil.copy2(pdf,ROOT/pdf.name)
    return path.stem,0,'compiled'

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--source',default=str(ROOT.parent/'source'));ap.add_argument('--generate',action='store_true');ap.add_argument('--compile',action='store_true');ap.add_argument('--book',action='append');ap.add_argument('--cote',action='append');ap.add_argument('--language',nargs='+',default=['FR','EN']);ap.add_argument('--date',default='2026-12-02');ap.add_argument('--allow-missing',action='store_true');ap.add_argument('--jobs',type=int,default=3);ap.add_argument('--passes',type=int,default=2);ap.add_argument('--tex-env');args=ap.parse_args()
    if args.generate:generate(args)
    if args.compile:
        env=os.environ.copy()
        if args.tex_env:env.update(json.loads(Path(args.tex_env).read_text()))
        scope=['AR'+c for c in args.cote] if args.cote else args.book
        paths=[p for p in ROOT.glob('AR*.tex') if not p.stem.endswith('_master') and (not scope or any(p.name.startswith(b+'_') for b in scope)) and any('_'+l+'_' in p.stem for l in args.language)]
        failures=0
        with ThreadPoolExecutor(max_workers=args.jobs) as ex:
            fs=[ex.submit(compile_one,p,env,args.passes) for p in sorted(paths)]
            for f in as_completed(fs):
                name,code,message=f.result();print('BUILD',name,'OK' if code==0 else 'FAILED',message,flush=True)
                failures+=bool(code)
        if failures:raise SystemExit(1)

if __name__=='__main__':main()
