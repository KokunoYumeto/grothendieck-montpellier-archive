#!/usr/bin/env python3
"""Build nine bilingual archival reader sets from the supplied source and english_new.
Usage: python scripts/build.py --source ../source [--book AR78 | --cote 78]
       python scripts/build.py --compile [--book AR78] [--language FR] [--form full]
Compiling already-generated .tex files needs only a standard TeX Live with LuaLaTeX.
"""
from pathlib import Path
import argparse, csv, re, json, os, subprocess, hashlib, collections, datetime, concurrent.futures, sys
ROOT=Path(__file__).resolve().parents[1]
MARKS={'unsure':'u','illegible':'x','deleted':'d','inserted':'i'}
EXCLUDED={
 '105_scan017':'Institutional computing service notices: JESNEWS, C68 Cadarache and IBM Saclay (1982)',
 '37_scan054':'Letter to Alexander Grothendieck signed R. Hartshorne, 4 August 1969',
 '37_scan055':'Letter to Alexander Grothendieck signed R. Hartshorne, 4 August 1969 (continued)',
 '103_scan002':'Annotated article by Hoang Xuan Sinh',
 '103_scan003':'Annotated article by Hoang Xuan Sinh',
 '103_scan004':'Annotated article by Hoang Xuan Sinh',
 '103_scan005':'Annotated article by Hoang Xuan Sinh',
 '103_scan006':'Annotated article by Hoang Xuan Sinh',
 '103_scan007':'Annotated article by Hoang Xuan Sinh',
 '78_scan094':'Letter to Alexander Grothendieck signed Jean-Pierre Aubin, 10 November 1977',
 '79_scan288':'Printed meeting notice for J.-J. Moreau',
 '79_scan290':'Printed seminar notice for Molino',
 '79_scan292':'Printed seminar notice for Chou',
 '79_scan297':'Printed thesis-defense notice for Touboul',
}
for n in list(range(51,57))+list(range(58,70)):
    EXCLUDED['162-5_scan'+str(n).zfill(3)]=('Printed article by Daniel G. Quillen: On the Representation of Hermitian Forms as Sums of Squares' if n<58 else 'Typescript by Daniel G. Quillen: On a conjecture of Adams')
def tsv(path):
    with open(path,encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write_tsv(path,headers,rows):
    with open(path,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(headers);w.writerows(rows)
def esc(t):
    return ''.join({'\\':r'\textbackslash{}','{':r'\{','}':r'\}','$':r'\$','&':r'\&','#':r'\#','_':r'\_','%':r'\%','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in str(t))
def braced(s,j):
    while j<len(s) and s[j].isspace():j+=1
    if j>=len(s) or s[j]!='{':return None
    depth=1;k=j+1
    while k<len(s):
        if s[k]=='\\':
            k+=2;continue
        if s[k]=='%':
            n=s.find('\n',k);k=len(s) if n<0 else n+1;continue
        if s[k]=='{':depth+=1
        elif s[k]=='}':
            depth-=1
            if depth==0:return j,k,s[j+1:k]
        k+=1
    return None
def first_alt(s):
    d=0;i=0
    while i<len(s):
        if s[i]=='\\':i+=2;continue
        if s[i]=='{':d+=1
        elif s[i]=='}':d-=1
        elif s[i]=='|' and d==0:return s[:i]
        i+=1
    return s
def represented_markers(raw):
    marks=[]
    for m in re.finditer(r'\\(?:scanpage|mspage)\s*\{',raw):
        g=braced(raw,m.end()-1)
        if g:marks.append(raw[m.start():g[1]+1])
    return '\n'.join(marks)
def omit_notice_columns(raw,page,lang,repair_rows):
    if page!='105_scan026':return raw
    lines=raw.splitlines(keepends=True)
    before=''.join(lines[5:37])
    for n in range(6,38):
        pieces=lines[n-1].split('&',3)
        if len(pieces)!=4:raise ValueError('Expected four-column notice log at '+page+':'+str(n))
        notice=('Notice institutionnelle omise ; voir le scan.' if lang=='FR' else 'Institutional notice omitted; see scan.') if n==10 else ''
        lines[n-1]='&'.join(pieces[:3])+'&'+(r'\text{'+notice+'}' if notice else '')+r'\\'+'\n'
    after=''.join(lines[5:37]);repair_rows.append(['CONTENT-NOTICE-105-26',page,lang,'Omit third-party institutional prose in column four; preserve all log timestamps, column data and the subsequent computing log.',1,before,after])
    return ''.join(lines)
def math_diagrams(s,page,lang,repair_rows):
    out=[];i=0
    while i<len(s):
        m=re.search(r'\\(?:diagram|figure)\s*\{',s[i:])
        if not m:out.append(s[i:]);break
        start=i+m.start();cmd_end=i+m.end()-1;g=braced(s,cmd_end)
        if not g:out.append(s[i:]);break
        a,b,raw=g
        out.append(s[i:start])
        if re.match(r'\s*\\begin\{(?:array|aligned|matrix|pmatrix|cases|gathered)\}',raw):
            new=r'\(\displaystyle '+raw+r'\)'
            out.append(s[start:a+1]+new+'}')
            repair_rows.append(['S-MATH-DIAGRAM',page,lang,'Supply math delimiters inside a diagram containing a math-only environment.',1,raw,new])
        else:out.append(s[start:b+1])
        i=b+1
    return ''.join(out)
def normalize_tikz(s):
    """Make alignment tokens robust when diagrams enter variant arguments."""
    out=[];stack=[];i=0
    while i<len(s):
        m=re.match(r'\\(begin|end)\{([^}]+)\}',s[i:])
        if m:
            op,env=m.groups();out.append(m.group());i+=len(m.group())
            if op=='begin':stack.append(env)
            elif stack:
                if stack[-1]==env:stack.pop()
                elif env in stack:stack=stack[:stack.index(env)]
            continue
        if s[i]=='\\' and i+1<len(s):out.append(s[i:i+2]);i+=2;continue
        if s[i]=='"' and 'tikzcd' in stack:
            j=i+1
            while j<len(s):
                if s[j]=='\\':j+=2;continue
                if s[j]=='"':break
                j+=1
            if j<len(s):
                label=s[i+1:j];g=braced(label,0)
                protected=label if g and g[0]==0 and g[1]==len(label)-1 else '{'+label+'}'
                out.append('"'+protected+'"');i=j+1;continue
        if s[i]=='%' :
            j=s.find('\n',i);j=len(s) if j<0 else j
            out.append(s[i:j]);i=j;continue
        if s[i]=='&' and stack and stack[-1]=='tikzcd':out.append(r'\&')
        else:out.append(s[i])
        i+=1
    return ''.join(out)
def reading_projection(s):
    out=[];i=0
    while i<len(s):
        m=re.search(r'\\var\s*\{',s[i:])
        if not m:out.append(s[i:]);break
        start=i+m.start();j=i+m.end()-1;args=[]
        for _ in range(4):
            g=braced(s,j)
            if not g:return s
            args.append(g[2]);j=g[1]+1
        out.append(s[i:start]);out.append(reading_projection(args[1]));i=j
    return ''.join(out)
def no_reading_ink(s):
    p=reading_projection(s)
    return not re.sub(r'[{}\s]|\\relax\b','',p)
class Annotator:
    def __init__(self,page,language):
        self.page=page;self.language=language;self.counts=collections.Counter();self.rows=[]
    def convert(self,s,offset=0):
        out=[];i=0
        while i<len(s):
            if s[i]=='%':
                n=s.find('\n',i);n=len(s) if n<0 else n
                out.append(s[i:n]);i=n;continue
            if s[i]!='\\':out.append(s[i]);i+=1;continue
            m=re.match(r'\\([A-Za-z]+)',s[i:])
            if not m:out.append(s[i:i+2]);i+=2;continue
            cmd=m.group(1);j=i+len(m.group());g=braced(s,j)
            if cmd in MARKS and g:
                a,b,raw=g;self.counts[cmd]+=1
                sid=self.page.replace('_scan','-s')+'-'+MARKS[cmd]+str(self.counts[cmd]).zfill(4)
                line=offset+s[:i].count('\n')+1
                # Recursively create IDs once. The reading selection is then made on this annotated subtree.
                inner=self.convert(raw,offset+s[:a+1].count('\n'))
                full='\\'+cmd+'{'+inner+'}'
                if cmd=='deleted':read=''
                elif cmd=='inserted':read=inner
                elif cmd=='unsure':
                    chosen=first_alt(inner)
                    read='\\unsure{'+(r'\ARemptydoubt' if no_reading_ink(chosen) else chosen)+'}'
                else:read='\\illegible{'+inner+'}'
                out.append(r'\var{'+full+'}{'+read+'}{'+cmd+'}{'+sid+'}')
                self.rows.append((sid,self.page,line,self.language,cmd,raw,first_alt(raw) if cmd=='unsure' else '' if cmd=='deleted' else '[...]' if cmd=='illegible' else raw))
                i=b+1
            elif cmd in ('scanpage','mspage') and g:
                a,b,raw=g
                self.counts[cmd]+=1
                sid=self.page.replace('_scan','-s')+'-'+('s' if cmd=='scanpage' else 'p')+str(self.counts[cmd]).zfill(3)
                out.append(r'\ARsourceMark{'+sid+'}{'+s[i:b+1]+'}')
                i=b+1
            else:
                out.append(m.group());i=j
        return ''.join(out)
def year_title(title):
    return ', '.join(dict.fromkeys(re.findall(r'(?:19|20)\d{2}(?:[-–](?:19|20)?\d{2,4})?',title))) or 's.d.'
RIGHTS_EN=("The rights in the original work belong to its author or the author's representatives or heirs. "
"Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. "
"All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. "
"This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. "
"If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.")
RIGHTS_FR=("Les droits sur l'œuvre originale appartiennent à son auteur ou aux représentants ou héritiers de l'auteur. "
"Notre transcription, notre traduction, nos corrections et notre composition ont été produites par une IA. Elles n'ont pas d'auteur humain et, selon notre compréhension, ne sont pas protégées par le droit d'auteur ; si nous détenons néanmoins un droit quelconque, il est dédié au domaine public sous CC0 1.0. "
"L'ensemble de ce travail reproduit ou traduit l'œuvre originale : rien ici n'accorde de licence ni n'autorise une reproduction, une traduction ou un autre usage de cette œuvre. "
"Cette édition est publiée à des fins éducatives et non lucratives, et nous ne revendiquons aucun droit que nous ne détenons pas. "
"Si vous détenez des droits sur cette œuvre et vous opposez à sa publication ici, veuillez ouvrir une issue GitHub et nous la retirerons.")
CREDIT_EN=("AI-transcribed and AI-checked against the scans by OpenAI models; the second pass by GPT-6 Astra (ChatGPT Pro mode)")
TRANSLATION_EN=("AI-translated by GPT-6.1 Sol at reasoning effort max (OpenAI API, Flex tier; pages of run 20261122) and GPT-6.2 Sol at reasoning effort max (OpenAI API, Batch; pages of run 20261126), some pages carried over from an earlier translation by Claude Opus 5.5 at effort high (run propagated); changes carried into the English and terms made one by GPT-6 Astra (ChatGPT Pro mode)")
def front(book,rows,lang,form):
    fr=lang=='FR';key=book['book'];titles=book["titles of the cotes (the archive's)"].split(' | ')
    title=r'\par\medskip '.join(titles)
    fn=({'reading':'Édition de lecture','full':'Édition complète'} if fr else {'reading':'Reading edition','full':'Full edition'})[form]
    date='2 décembre 2026' if fr else '2 December 2026'
    p=[r'\begin{titlepage}\centering',r'{\Large Alexander Grothendieck\par}',r'\vspace{12mm}',r'{\Large '+title+r'\par}',r'\vspace{10mm}',r'{\large Cotes '+esc(book['cotes'].replace(' ', ', '))+r'\par}',r'\medskip '+esc(year_title(book["titles of the cotes (the archive's)"])),r'\vspace{10mm}',r'{\LARGE '+fn+r'\par}',r'\medskip '+('Français' if fr else 'English'),r'\vfill',r'Université de Montpellier\\Institut Montpelliérain Alexander Grothendieck',r'\medskip '+esc(key)+r'\\'+str(len(rows))+(' scans répertoriés' if fr else ' registered scans'),r'\medskip '+date,r'\end{titlepage}']
    p.append(r'\chapter*{'+('Quel livre lire' if fr else 'Which book to read')+'}')
    descriptions=([
      ('FR lecture','Le texte français de lecture intègre les insertions et omet les suppressions de l’auteur. Choisissez-le pour suivre le texte avec les seules marques discrètes de doute.'),
      ('FR complet','Le texte français complet montre les lectures alternatives, les suppressions, les insertions et les nombres des passages illisibles. Choisissez-le pour examiner les choix de transcription et le registre éditorial.'),
      ('EN reading','La traduction anglaise de lecture applique les mêmes choix de présentation au texte anglais. Choisissez-la pour lire les notes en anglais avec les mêmes liens vers les scans.'),
      ('EN full','La traduction anglaise complète conserve toutes les alternatives et les marques de la transcription. Choisissez-la pour comparer le détail du texte anglais au français et aux scans.')
    ] if fr else [
      ('FR lecture','The French reading edition integrates insertions and omits the author’s deletions. Choose it to follow the French text with only discreet uncertainty marks.'),
      ('FR complet','The French full edition displays alternative readings, deletions, insertions and illegibility counts. Choose it to inspect the transcription and its editorial register.'),
      ('EN reading','The English reading edition applies the same presentation choices to the English translation. Choose it to read the notes in English with the same scan links.'),
      ('EN full','The English full edition retains every alternative and transcription mark. Choose it to compare the detailed English text with the French and the scans.')
    ])
    for short,desc in descriptions:p.append(r'\noindent\textbf{'+esc(key+' '+short)+r'}. '+desc+r'\par\medskip')
    p.append(r'\clearpage\chapter*{'+('À propos de cette édition' if fr else 'About this edition')+'}')
    p.append(("Un soulignement pointillé discret signale un mot douteux et le signe [...] un passage illisible ; les numéros de scan et de page du manuscrit figurent dans la marge, et ces marques renvoient au scan. Certaines lectures sont nos meilleures conjectures, sans nouvelle décision sur le manuscrit." if fr else
    "A faint dotted underline marks a doubtful reading and [...] an illegible passage; scan and manuscript page numbers appear in the margin, and these marks link to the scan. Some readings are our best guesses, without a new decision about the handwriting."))
    p.append(("La mention « première lecture » signifie que la base de cette page n'a pas encore fait l'objet d'une seconde lecture contre le scan." if fr else "The notice “first reading” means that the page's transcription base has not yet had a second reading against the scan."))
    p.append(("Les deux éditions proviennent d'un même fichier maître annoté ; les notations et les éventuelles erreurs de l'auteur restent telles qu'elles sont transcrites." if fr else "Both editions derive from one annotated master; the author's notation and possible slips remain as transcribed."))
    p.append(("Les feuilles imprimées clairement attribuées à un autre auteur sont représentées par une notice d'omission et un lien de scan. Le tableau final distingue ces omissions des pages absentes du dossier." if fr else "Printed sheets clearly attributable to another author are represented by an omission notice and a scan link. The end table distinguishes these omissions from pages absent from the package."))
    p.append(r'\section*{'+('Production et crédits' if fr else 'Production and credits')+'}')
    p.append(esc(CREDIT_EN)+r'\par\medskip')
    p.append(esc(TRANSLATION_EN)+r'\par\medskip')
    p.append(r'this edition built by GPT-6 Astra (ChatGPT Pro mode)\par\medskip')
    p.append(("Les vingt et une traductions absentes du dossier initial ont été rédigées dans cette édition par GPT-6 Astra (ChatGPT Pro mode). Ces crédits rapportent les données de provenance fournies ; aucun scan n'était joint à cette passe." if fr else "The twenty-one translations missing from the initial package were written for this edition by GPT-6 Astra (ChatGPT Pro mode). These credits report the supplied provenance; no scans were attached for this pass."))
    p.append(("Lorsque le projet Commutator de Michel Hua a été consulté comme témoin au cours de la seconde passe, il sert de témoin seulement et n'est pas reproduit. Les données fournies ne précisent pas ce témoin page par page." if fr else "Where Michel Hua's Commutator project was consulted as a witness in the second pass, it served only as a witness and is not reproduced. The supplied records do not identify that witness page by page."))
    p.append(r'\section*{'+('Droits' if fr else 'Rights')+'}')
    p.append(RIGHTS_FR if fr else RIGHTS_EN)
    p.append(r'\clearpage\tableofcontents\clearpage')
    return '\n\n'.join(p)
def tail(rows,held,lang):
    fr=lang=='FR';ps={r['page'] for r in rows}
    p=[r'\clearpage\chapter*{'+('Pages omises ou absentes' if fr else 'Omitted or absent pages')+r'}\addcontentsline{toc}{chapter}{'+('Pages omises ou absentes' if fr else 'Omitted or absent pages')+'}']
    absent=[r for r in held if r['page'] not in ps and r['page'].split('_scan')[0] in {r['cote'] for r in rows}]
    omitted=[r for r in rows if r['page'] in EXCLUDED]
    if not absent and not omitted:
        p.append('Aucune page de la liste des omissions ne manque à ce volume.' if fr else 'No page on the supplied held list is absent from this volume.')
    else:
        p.append(r'\begin{longtable}{@{}p{.22\linewidth}p{.73\linewidth}@{}}\toprule Scan & '+('Motif' if fr else 'Reason')+r'\\\midrule\endhead')
        for r in absent:p.append(esc(r['page'])+' & '+esc(r['why it is not in this package'])+r'\\')
        for r in omitted:p.append(esc(r['page'])+' & '+esc(EXCLUDED[r['page']])+('. Texte tiers omis ; scan représenté.' if fr else '. Third-party text omitted; scan represented.')+r'\\')
        p.append(r'\bottomrule\end{longtable}')
    p.append(r'\clearpage\chapter*{'+('Provenance de chaque page' if fr else 'Provenance of every page')+r'}\addcontentsline{toc}{chapter}{'+('Provenance de chaque page' if fr else 'Provenance of every page')+'}')
    p.append(("Les libellés de provenance sont reproduits exactement comme dans le registre fourni. Une ancienne mise en attente portant sur une page incluse est signalée par un astérisque." if fr else "Provenance labels are reproduced exactly as supplied. An obsolete hold record for an included page is marked with an asterisk."))
    held_ids={r['page'] for r in held}
    p.append(r'\footnotesize\begin{longtable}{@{}p{.2\linewidth}p{.42\linewidth}p{.3\linewidth}@{}}\toprule Scan & '+('Base française & Traduction' if fr else 'French base & Translation')+r'\\\midrule\endhead')
    for r in rows:
        state=r['English from'] or r['state of the English']
        if r['state of the English'].startswith('English missing'):state='written in this edition'
        p.append(esc(r['page'])+('*' if r['page'] in held_ids else '')+' & '+esc(r['base of the French'])+' & '+esc(state)+r'\\')
    p.append(r'\bottomrule\end{longtable}\normalsize')
    overlap=[r for r in held if r['page'] in ps]
    if overlap:
        p.append(("Les lignes marquées d'un astérisque ont également été inscrites dans HELD.tsv avec le motif suivant, malgré leur présence dans PAGES.tsv et dans le dossier : " if fr else "The asterisked pages also appear in HELD.tsv with the following reason, despite being present in PAGES.tsv and the package: ")+esc(overlap[0]['why it is not in this package'])+'.')
    return '\n\n'.join(p)
def register(ann,lang):
    fr=lang=='FR'
    if not ann.rows:return ''
    p=[r'\ifnum\ARform=2\else',r'\begin{ARregister}',r'{\scriptsize\ARregisterintro\par}\smallskip']
    for sid,page,line,language,kind,full,read in sorted(ann.rows,key=lambda r:(r[2],r[0])):
        labels={'deleted':('suppression','deletion'),'inserted':('insertion','insertion'),'unsure':('doute','doubt'),'illegible':('illisible','illegible')}
        op={'deleted':('omis','omitted'),'inserted':('passage intégré','passage integrated'),'unsure':('première alternative conservée, soulignement pointillé','first alternative retained, dotted underline'),'illegible':('[...] ; nombre masqué','[...] ; count hidden')}
        # The source passage is present in full immediately above; hyperlink avoids reprinting large diagrams.
        m=('Lecture du manuscrit : passage lié, ligne source '+str(line)+'.') if fr else ('Manuscript reading: linked passage, source line '+str(line)+'.')
        t=('Texte de lecture : ' if fr else 'Reading text: ')+op[kind][0 if fr else 1]+'.'
        if kind in ('unsure','illegible'):t+=r'\quad\ARregistermark{'+sid+'}{'+kind+'}'
        p.append(r'\ARentry{'+sid+'}{'+labels[kind][0 if fr else 1]+'}{'+m+'}{'+t+'}')
    p.extend([r'\end{ARregister}',r'\fi'])
    return '\n'.join(p)
def compact_layout_rows(rows):
    """Record exact changes and hashes without duplicating complete input pages."""
    import difflib
    out=[]
    for ident,page,lang,reason,n,before,after in rows:
        bh=hashlib.sha256(before.encode()).hexdigest();ah=hashlib.sha256(after.encode()).hexdigest()
        if ident.startswith('CONTENT-NOTICE'):
            diff='Third-party notice omitted; no notice text duplicated in audit. '+str(len(before.splitlines()))+' source lines; original/replacement hashes above.'
        else:
            diff='\n'.join(difflib.unified_diff(before.splitlines(),after.splitlines(),fromfile='before snippet',tofile='after snippet',n=0,lineterm=''))
        out.append([ident,page,lang,reason,n,bh,ah,diff])
    return out

def apply_repairs(s,page,lang,repairs,repair_rows):
    for rr in repairs:
        if rr.get('page')==page and rr.get('language','both') in ('both',lang):
            old,new=rr['old'],rr['new'];n=s.count(old)
            if not n:
                if rr.get('optional'):continue
                raise RuntimeError(f'Repair target absent: {page}/{lang} {rr.get("id","")}: {old[:80]}')
            s=s.replace(old,new,rr.get('count',-1))
            repair_rows.append([rr.get('id',''),page,lang,rr.get('reason',''),n,old,new])
    return s
def generate(args):
    source=Path(args.source).resolve();books=tsv(source/'records/BOOKS.tsv');pages=tsv(source/'records/PAGES.tsv');held=tsv(source/'records/HELD.tsv')
    if args.book:books=[b for b in books if b['book']==args.book]
    if args.cote:
        books=[b for b in books if args.cote in b['cotes'].split()]
        books=[dict(b,book=b['book']+'-C'+args.cote,cotes=args.cote,**{"titles of the cotes (the archive's)":b["titles of the cotes (the archive's)"].split(' | ')[b['cotes'].split().index(args.cote)]}) for b in books]
    if not books:raise SystemExit('No matching book.')
    repair_map={}
    for rp in [ROOT/'scripts/layout_repairs.json']+sorted((ROOT/'audit').glob('*/layout_repairs.json')):
        if rp.exists():
            for rr in json.loads(rp.read_text()):repair_map[rr['id']]=rr
    repairs=list(repair_map.values())
    headings={}
    for hp in sorted((ROOT/'audit').glob('*/page_headings.json')):
        for h in json.loads(hp.read_text()):headings[h['page']]=h
    allvars=[];coverage=[];repair_rows=[]
    for book in books:
        cotes=book['cotes'].split();rows=[r for c in cotes for r in sorted(pages,key=lambda x:int(x['scan'])) if r['cote']==c]
        for lang in ([args.language] if args.language else ['FR','EN']):
            body=[];lastc=None
            for r in rows:
                page=r['page'];c=r['cote']
                if c!=lastc:
                    body.append(r'\chapter{Cote '+esc(c)+'}');lastc=c
                first='first reading' if 'first reading' in r['state of the English'] or 'first reading' in r['base of the French'] else ''
                if lang=='FR' and first:first='première lecture'
                body.append('% SOURCE '+page+' '+lang+'\n'+r'\ARpage{'+c+'}{'+r['scan']+'}{'+r["archive's viewer"]+'}{'+first+'}')
                p=(source/'french' if lang=='FR' else ROOT/'english_new')/c/(page+'.tex')
                if not p.exists():raise RuntimeError('Missing page '+str(p))
                raw=p.read_text()
                if page in EXCLUDED:
                    frag=represented_markers(raw)
                    ann=Annotator(page,lang);body.append(ann.convert(frag))
                    body.append(r'\ARomission{'+('Texte tiers omis : ' if lang=='FR' else 'Third-party text omitted: ')+esc(EXCLUDED[page])+'.}')
                    coverage.append([book['book'],lang,page,'linked omission notice',hashlib.sha256(raw.encode()).hexdigest()])
                    continue
                raw=omit_notice_columns(raw,page,lang,repair_rows)
                raw=apply_repairs(raw,page,lang,repairs,repair_rows)
                raw=math_diagrams(raw,page,lang,repair_rows)
                before_tikz=raw;raw=normalize_tikz(raw)
                if raw!=before_tikz:repair_rows.append(['S-TIKZ-SYNTAX',page,lang,'Protect TikZ alignment tokens and quoted labels without changing content.',1,before_tikz,raw])
                ann=Annotator(page,lang);content=ann.convert(raw)
                if page in headings:body.append(r'\ARheading{'+esc(headings[page][lang])+'}')
                body.append(content)
                body.append(r'\par\ARflushnotes\ARflushpages')
                body.append(register(ann,lang));allvars.extend(ann.rows)
                coverage.append([book['book'],lang,page,'transcription with institutional notice omitted' if page=='105_scan026' else 'full transcription',hashlib.sha256(p.read_bytes()).hexdigest()])
            master='% Annotated master: full and reading forms share every source identifier.\n'+'\n\n'.join(body)
            (ROOT/(book['book']+'_'+lang+'_master.tex')).write_text(master)
            for form in ([args.form] if args.form else ['reading','full']):
                suffix={'FR':{'reading':'lecture','full':'complet'},'EN':{'reading':'reading','full':'full'}}[lang][form]
                name=book['book']+'_'+lang+'_'+suffix
                header=r'\documentclass[11pt,oneside,openany]{report}'+'\n'+r'\def\EditionForm{'+('2' if form=='reading' else '0')+'}\n'+r'\def\EditionLanguage{'+lang.lower()+'}\n'+r'\def\EditionFrench{'+('1' if lang=='FR' else '0')+'}\n'+r'\input{style.tex}'+'\n'+r'\hypersetup{pdftitle={'+book['book']+' '+lang+' '+suffix+'},pdfauthor={Alexander Grothendieck}}\n'+r'\begin{document}'+'\n'
                (ROOT/(name+'.tex')).write_text(header+front(book,rows,lang,form)+'\n'+master+'\n'+tail(rows,held,lang)+'\n'+r'\end{document}'+'\n')
            print('Generated',book['book'],lang,len(rows),'scans,',sum(1 for v in allvars if v[3]==lang),'cumulative variants',flush=True)
    tag=('-'+args.book if args.book else '')+('-'+args.cote if args.cote else '')+('-'+args.language if args.language else '')
    write_tsv(ROOT/'validation'/('SOURCE_COVERAGE'+tag+'.tsv'),['book','language','page','inclusion','source_sha256'],coverage)
    write_tsv(ROOT/('VARIANTS'+tag+'.tsv'),['source id','page','line','language','kind','full form contents','reading form contents'],allvars)
    write_tsv(ROOT/'validation'/('PAGE_HEADINGS'+tag+'.tsv'),['page','French heading','English heading','evidence'],[[p,h['FR'],h['EN'],h.get('evidence','')] for p,h in headings.items() if p in {r[2] for r in coverage}])
    write_tsv(ROOT/'validation'/('LAYOUT_REPAIRS'+tag+'.tsv'),['id','page','language','reason','occurrences','before_sha256','after_sha256','changed_line_hunks'],compact_layout_rows(repair_rows))
def tex_environment():
    env=os.environ.copy()
    # Optional local-runtime adapter, outside the deliverable. Standard TeX Live needs none.
    local=ROOT.parent/'tex_env.json'
    if local.exists():env.update(json.loads(local.read_text()))
    return env
def compile_one(path,passes=1,label='current'):
    out=ROOT/'build'/path.stem;out.mkdir(parents=True,exist_ok=True)
    logfile=ROOT/'logs'/(path.stem+'.'+label+'.stdout.txt')
    statuses=[]
    inputs={'book':path.stem,'tex_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'style_sha256':hashlib.sha256((ROOT/'style.tex').read_bytes()).hexdigest(),'requested_passes':passes,'label':label,'date':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    for n in range(passes):
        with open(logfile,'w') as f:
            p=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-output-directory='+str(out),path.name],cwd=ROOT,env=tex_environment(),stdout=f,stderr=subprocess.STDOUT)
        statuses.append(p.returncode)
        if p.returncode:break
    inputs['exit_codes']=statuses
    (ROOT/'validation'/(path.stem+'.build-inputs.json')).write_text(json.dumps(inputs,indent=2)+'\n')
    log=out/(path.stem+'.log')
    if log.exists():
        target=ROOT/'logs'/(path.stem+'.'+label+'.log');target.write_bytes(log.read_bytes())
        text=log.read_text(errors='replace');over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\)',text)]
        missing=[x for x in text.splitlines() if 'Missing character:' in x]
    else:over=[];missing=[]
    if not p.returncode and log.exists() and not (ROOT/'logs'/(path.stem+'.before.log')).exists():
        (ROOT/'logs'/(path.stem+'.before.log')).write_bytes(log.read_bytes())
    if not p.returncode and (out/(path.stem+'.pdf')).exists():
        (ROOT/(path.stem+'.pdf')).write_bytes((out/(path.stem+'.pdf')).read_bytes())
        for ext in ['ar-links.tsv','ar-scans.tsv']:
            x=ROOT/(path.stem+'.'+ext)
            if not x.exists():x=out/(path.stem+'.'+ext)
            if x.exists():(ROOT/'validation'/x.name).write_bytes(x.read_bytes())
    return {'book':path.stem,'exit':statuses[-1],'overfull_gt2':sum(x>2 for x in over),'overfull_total':len(over),'max_overfull':max(over,default=0),'missing_characters':len(missing),'log':str(logfile)}
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--source',default=str(ROOT.parent/'source'));ap.add_argument('--book');ap.add_argument('--cote');ap.add_argument('--language',choices=['FR','EN']);ap.add_argument('--form',choices=['reading','full']);ap.add_argument('--compile',action='store_true');ap.add_argument('--generate',action='store_true');ap.add_argument('--passes',type=int,default=1);ap.add_argument('--jobs',type=int,default=3);ap.add_argument('--label',default='current');a=ap.parse_args()
    if a.generate or not a.compile:generate(a)
    if a.compile:
        files=[p for p in ROOT.glob('AR*.tex') if not p.stem.endswith('_master')]
        if a.book:files=[p for p in files if p.stem.startswith(a.book+'_')]
        if a.cote:files=[p for p in files if '-C'+a.cote+'_' in p.stem]
        if a.language:files=[p for p in files if '_'+a.language+'_' in p.stem]
        if a.form:files=[p for p in files if p.stem.endswith(('_lecture','_reading') if a.form=='reading' else ('_complet','_full'))]
        with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as ex:
            futures=[ex.submit(compile_one,p,a.passes,a.label) for p in sorted(files)]
            for f in concurrent.futures.as_completed(futures):print(json.dumps(f.result()),flush=True)
if __name__=='__main__':main()
