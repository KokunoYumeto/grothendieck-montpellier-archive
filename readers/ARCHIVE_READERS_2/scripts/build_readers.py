#!/usr/bin/env python3
"""Build the two annotated masters and four editions from archive page files.

Usage: python scripts/build_readers.py --source ../archive_work --book AR13
The delivered edition TeX files need only style.tex and standard TeX Live.
Source-specific typographic repairs are in scripts/typesetting_patches.json.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, os, re, subprocess, sys
from collections import Counter
from datetime import datetime
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
DATE = '2 December 2026'
FRDATE = '2 décembre 2026'
KINDS = {'unsure': 'doubt', 'illegible': 'illegibility', 'deleted': 'deletion', 'inserted': 'insertion','graphicdeleted':'graphic deletion'}
CODES = {'unsure':'U','illegible':'L','deleted':'D','inserted':'I','graphicdeleted':'G','margin':'M','scanpage':'S','mspage':'P'}
TEXTARGS = {'text','textrm','textnormal','textit','textbf','mbox','hbox','margin','ARblockmargin','rlap','llap','clap','fbox','textcircled'}
BOXARGS = {'raisebox':1,'makebox':0,'framebox':0,'parbox':1,'shortstack':0,'rotatebox':1,'scalebox':1,'resizebox':2}
MATHARGS = {'ensuremath'}
MATHENVS = {'aligned','array','gathered','align','align*','equation','equation*','gather','gather*','cases','matrix','pmatrix','smallmatrix','tikzcd'}
OMIT_SHEETS = {'142_scan107': 'Printed seminar announcement by A. Micali; not a manuscript or letter by Grothendieck.','148_scan030':'Machine-printed GUTS/JES2 job banner and administrative records; no mathematical handwriting is represented.'}
OMIT_SHEETS.update({f'12_scan{x:03d}':'Printed reflection-group proof sheet from another work (proof383, leavesIII-7 throughIII-1); not part of the motive notes.' for x in [126,128,130,132,134,136,138]})
OMIT_SHEETS.update({f'12_scan{x:03d}':'English printed/typescript Brauer-group paper from another author; the sequence includes a Radcliffe Institute/Wellesley College affiliation.' for x in [160,162,164,166,168]})
GRAPHIC_NOTES = {
 '10_scan060-G0001':('Cadre et trait ondulé rayant le paragraphe abandonné précédent.','Frame and wavy crossing stroke cancelling the preceding abandoned paragraph.'),
 '10_scan084-G0001':('Ovale associé à la formule rayée qui suit.','Oval annotation belonging to the following deleted formula.'),
 '12_scan093-G0001':('Contour et traits rayant le paragraphe abandonné précédent.','Outline and crossing strokes cancelling the preceding abandoned paragraph.'),
 '12_scan109-G0001':('Paragraphe abandonné avec son cadre et les traits qui le rayent.','Abandoned paragraph together with its frame and cancellation strokes.'),
 '12_scan109-G0002':('Ovale rayant le début de phrase abandonné.','Oval cancelling the abandoned beginning of a sentence.'),
 '12_scan111-G0001':('Contour et boucles rayant le texte de la note marginale ; son appel est conservé.','Outline and looping strokes cancelling the marginal note; its reference mark is retained.'),
 '12_scan120-G0001':('Numéro de paragraphe abandonné avec son ovale et son trait de suppression.','Abandoned paragraph number with its oval and cancellation stroke.'),
 '142_scan053-G0001':('Arêtes rayées du triangle Q_i–Q_j–Q_k.','Cancelled edges of the Q_i–Q_j–Q_k triangle.'),
 '142_scan053-G0002':('Traits en zigzag rayant les trois côtés du triangle.','Zigzag strokes cancelling the three sides of the triangle.'),
 '142_scan053-G0003':('Ancienne étiquette Q_k rayée et ses traits de suppression.','Cancelled former Q_k label and its strikeout strokes.'),
 '142_scan026-G0001':('Chaîne préliminaire Q–R–R–Q rayée, avec ses flèches et traits de suppression.','Cancelled preliminary Q–R–R–Q chain, including its connecting arrows and cancellation strokes.'),
 '148_scan031-G0001':('Premier croquis du carré-triangle gauche rayé par huit traits obliques ; le croquis révisé et légendé suit.','First sketch of the left square-triangle cancelled with eight oblique strokes; the revised labeled sketch follows.'),
 '148_scan033-G0001':('Dessin préliminaire rayé d’une surface découpée.','Cancelled preliminary drawing of a cut surface.'),
 '148_scan036-G0001':('Branche centrale oblique rayée ; la branche verticale est conservée.','Sloping middle branch cancelled; upright branch retained.'),
 '148_scan067-G0001':('Croquis rayé de pondération des arêtes.','Cancelled edge-weighting sketch.'),
 '148_scan071-G0001':('But illisible et rayé de la flèche de signature ; la description conservée suit.','Unread cancelled target of the signature arrow; the surviving description follows.'),
 '156-5_scan049-G0001':('Sept traits transversaux rayant la flèche oblique.','Seven transverse strokes cancelling the slanting arrow.'),
 '156-5_scan049-G0002':('Flèche oblique rayée allant du point supérieur à b.','Cancelled slanting arrow from the upper point to b.')}
HEADINGS = {'13_scan014': ('Lettre à David Mumford — Alger, 1er novembre 1965', 'Letter to David Mumford — Algiers, November 1, 1965'), '12_scan117': ('Note administrative adressée à Grothendieck, signée AR. — 27 mars 1968','Administrative note addressed to Grothendieck, signed AR. — March 27, 1968'), '12_scan119': ('Épreuve de la page de titre d’un séminaire de Grothendieck — notes de R. Hartshorne','Title-page proof of a Grothendieck seminar — notes by R. Hartshorne')}

def rows(path):
    with Path(path).open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f,delimiter='\t'))

def write_tsv(path, data, fields):
    with Path(path).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n'); w.writeheader(); w.writerows(data)

def esc(s):
    return ''.join({'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in s)

def group_end(t, i):
    assert t[i]=='{'
    depth=1; j=i+1
    while j<len(t):
        if t[j]=='\\':
            m=re.match(r'\\[A-Za-z@]+|\\.',t[j:]); j+=len(m[0]) if m else 1; continue
        if t[j]=='%':
            n=t.find('\n',j); j=len(t) if n<0 else n+1; continue
        if t[j]=='{':depth+=1
        elif t[j]=='}':
            depth-=1
            if depth==0:return j
        j+=1
    raise ValueError(f'Unbalanced group at {i}: {t[max(0,i-35):i+100]!r}')

def top_level_bars(t):
    """Return unescaped literal bars at the uncertainty argument's brace depth."""
    i=0; positions=[]
    while i<len(t):
        if t[i]=='{': i=group_end(t,i)+1; continue
        if t[i]=='\\':
            m=re.match(r'\\[A-Za-z@]+|\\.',t[i:]); i+=len(m[0]) if m else 1; continue
        if t[i]=='|':positions.append(i)
        i+=1
    return positions

def alternative_positions(t,separators=None):
    bars=top_level_bars(t)
    if separators is None:return bars
    if any(n<1 or n>len(bars) for n in separators):
        raise ValueError('Alternative-boundary override exceeds the source bar count.')
    return [bars[n-1] for n in separators]

def first_alternative(t,separators=None):
    """Keep the complete first reading; mathematical support bars are not separators."""
    positions=alternative_positions(t,separators)
    if not positions:return t
    v=t[:positions[0]]
    # Some transcriptions put both alternatives in one pair of dollars.
    if len(re.findall(r'(?<!\\)\$',v))%2:v+='$'
    return v

def separate_alternatives(t,separators=None):
    positions=set(alternative_positions(t,separators))
    return ''.join(r'\ARaltsep{}' if i in positions else c for i,c in enumerate(t))

def project_variants(t,reading=True):
    out=[];i=0
    while True:
        j=t.find(r'\var{',i)
        if j<0:out.append(t[i:]);break
        out.append(t[i:j]);pos=j+4;args=[]
        for _ in range(4):
            while t[pos].isspace():pos+=1
            end=group_end(t,pos);args.append(t[pos+1:end]);pos=end+1
        out.append(project_variants(args[1 if reading else 0],reading));i=pos
    return ''.join(out)

def without_phantoms(t):
    """Remove nonprinting layout copies before computing printed mark coverage."""
    out=[];i=0
    while True:
        m=re.search(r'\\(?:hphantom|vphantom|phantom)\s*\{',t[i:])
        if not m:out.append(t[i:]);break
        j=i+m.start();k=i+m.end()-1;z=group_end(t,k)
        out.append(t[i:j]);i=z+1
    return ''.join(out)

class Annotator:
    def __init__(self,page,text,language):
        self.page=page; self.text=text; self.language=language
        self.counts=Counter(); self.entries=[]; self.marks=[]; self.raw_records=[]
        boundary_file=OUT/'scripts/alternative_boundaries.json'
        boundaries=json.loads(boundary_file.read_text()) if boundary_file.exists() else []
        self.boundaries={x['raw']:x['separator_numbers'] for x in boundaries if x['page']==page}
        source_id_file=OUT/'scripts/source_id_overrides.json'
        source_ids=json.loads(source_id_file.read_text()) if source_id_file.exists() else []
        self.source_ids={x['english_id']:x['french_id'] for x in source_ids if x['page']==page} if language=='EN' else {}

    def sid(self,kind,line):
        self.counts[kind]+=1
        sid=f'{self.page}-{CODES.get(kind,kind)}{self.counts[kind]:04d}'
        return self.source_ids.get(sid,sid)

    def walk(self,t,math=False,offset=0,mode='master',suppressed=False):
        out=[]; i=0; envs=[]
        while i<len(t):
            c=t[i]
            if c=='%':
                j=t.find('\n',i)
                if j<0: out.append(t[i:]); break
                out.append(t[i:j+1]); i=j+1; continue
            if c=='$':
                tok='$$' if t[i:i+2]=='$$' else '$'
                math=not math; out.append(tok); i+=len(tok); continue
            if c=='{':
                j=group_end(t,i)
                out.append('{'+self.walk(t[i+1:j],math,offset+i+1,mode,suppressed)+'}')
                i=j+1; continue
            if math and t[i:i+4]=='node' and (i==0 or not t[i-1].isalpha()) and i+4<len(t) and t[i+4] in ' [(\n':
                # The unbackslashed TikZ path keyword also introduces text.
                k=i+4;brackets=0
                while k<len(t) and t[k]!=';':
                    if t[k]=='\\':
                        q=re.match(r'\\[A-Za-z@]+|\\.',t[k:]);k+=len(q[0]);continue
                    if t[k]=='[':brackets+=1
                    elif t[k]==']':brackets-=1
                    elif t[k]=='{' and not brackets:break
                    k+=1
                if k<len(t) and t[k]=='{':
                    z=group_end(t,k)
                    out.append(t[i:k+1]+self.walk(t[k+1:z],False,offset+k+1,mode,suppressed)+'}')
                    i=z+1;continue
            if c!='\\': out.append(c); i+=1; continue
            m=re.match(r'\\([A-Za-z@]+|.)',t[i:],re.S)
            if not m: out.append(c); i+=1; continue
            cmd=m[1]; token=m[0]; end=i+len(token)
            if cmd in ['[','(']: math=True; out.append(token); i=end; continue
            if cmd in [']',')']: math=False; out.append(token); i=end; continue
            j=end
            while j<len(t) and t[j] in ' \t\r\n':j+=1
            if cmd in BOXARGS:
                k=j
                def skip_options(k):
                    while True:
                        while k<len(t) and t[k].isspace():k+=1
                        if k>=len(t) or t[k]!='[':return k
                        depth=1;k+=1
                        while k<len(t) and depth:
                            if t[k]=='{':k=group_end(t,k)+1;continue
                            if t[k]=='[':depth+=1
                            elif t[k]==']':depth-=1
                            k+=1
                k=skip_options(k)
                valid=True
                for _ in range(BOXARGS[cmd]):
                    if k>=len(t) or t[k]!='{':valid=False;break
                    k=skip_options(group_end(t,k)+1)
                if valid and k<len(t) and t[k]=='{':
                    z=group_end(t,k)
                    out.append(t[i:k+1]+self.walk(t[k+1:z],False,offset+k+1,mode,suppressed)+'}')
                    i=z+1;continue
            if cmd=='node':
                # Inline TikZ nodes inside a math matrix still take text labels.
                # Their own dollar signs or ensuremath commands enter math mode.
                k=j;brackets=0
                while k<len(t) and t[k]!=';':
                    if t[k]=='\\':
                        q=re.match(r'\\[A-Za-z@]+|\\.',t[k:]);k+=len(q[0]);continue
                    if t[k]=='[':brackets+=1
                    elif t[k]==']':brackets-=1
                    elif t[k]=='{' and not brackets:break
                    k+=1
                if k<len(t) and t[k]=='{':
                    z=group_end(t,k)
                    out.append(t[i:k+1]+self.walk(t[k+1:z],False,offset+k+1,mode,suppressed)+'}')
                    i=z+1;continue
            if cmd in ['begin','end'] and j<len(t) and t[j]=='{':
                k=group_end(t,j); env=t[j+1:k]
                if cmd=='begin':
                    envs.append((env,math))
                    if env in MATHENVS:math=True
                    elif env in ['tikzpicture','tabular','minipage']:math=False
                elif envs:
                    _, math=envs.pop()
                out.append(t[i:k+1]); i=k+1; continue
            if j<len(t) and t[j]=='{' and (cmd in KINDS or cmd in TEXTARGS or cmd in MATHARGS or cmd in ['scanpage','mspage']):
                k=group_end(t,j); content=t[j+1:k]; line=self.text.count('\n',0,offset+i)+1
                if cmd in KINDS:
                    sid=self.sid(cmd,line)
                    self.raw_records.append({'source_id':sid,'macro':cmd,'line':line,'math':math,'raw':content})
                    # Traverse once to preserve identical IDs in both branches.
                    children=self.walk(content,math,offset+j+1,mode,suppressed or cmd in {'deleted','graphicdeleted'})
                    if cmd=='unsure':
                        separators=self.boundaries.get(content)
                        full=rf'\ARsourceMark{{{sid}}}{{\ARdoubtfull{{{separate_alternatives(children,separators)}}}}}'
                        first=first_alternative(children,separators)
                        plain=re.sub(r'[\s{}]','',project_variants(first))
                        if not plain:first=r'\ARemptydoubt'
                        read=rf'\ARsourceMark{{{sid}}}{{\ARdoubtread{{{first}}}}}'
                    elif cmd=='illegible':
                        full=rf'\ARsourceMark{{{sid}}}{{\ARillegiblefull{{{children}}}}}'
                        read=rf'\ARsourceMark{{{sid}}}{{\ARillegibleread}}'
                    elif cmd=='deleted': full=rf'\deleted{{{children}}}'; read=''
                    elif cmd=='graphicdeleted':full=children;read=''
                    else: full=rf'\inserted{{{children}}}'; read=children
                    if cmd in ['unsure','illegible']:
                        self.marks.append({'source_id':sid,'page':self.page,'line':line,'kind':cmd,'hidden_by_deletion':int(suppressed)})
                    # Entries retain TeX, including the mode in which the mark occurs.
                    entry_full=full;entry_math=math
                    if cmd=='graphicdeleted':
                        entry_full=esc(GRAPHIC_NOTES[sid][0 if self.language=='FR' else 1]);entry_math=False
                    self.entries.append({'id':sid,'kind':KINDS[cmd],'full':entry_full,'read':read,'math':entry_math,'line':line,'macro':cmd})
                    out.append(rf'\var{{{full}}}{{{read}}}{{{KINDS[cmd]}}}{{{sid}}}')
                elif cmd in ['scanpage','mspage']:
                    sid=self.sid(cmd,line)
                    self.marks.append({'source_id':sid,'page':self.page,'line':line,'kind':cmd,'hidden_by_deletion':0})
                    out.append(rf'\ARsourceMark{{{sid}}}{{\{cmd}{{{content}}}}}')
                else:
                    out.append(t[i:j+1]+self.walk(content,cmd in MATHARGS,offset+j+1,mode,suppressed)+'}')
                i=k+1; continue
            out.append(token); i=end
        return ''.join(out)

    def apparatus(self):
        if not self.entries:return ''
        a=[r'\ifARreading\else',r'\begin{ARapparatus}']
        for e in sorted(self.entries,key=lambda z:(z['line'],z['id'])):
            full=e['full']; rd=e['read']
            if e['math']:
                full=r'\('+full+r'\)'
                if rd:rd=r'\('+rd+r'\)'
            if not rd: rd=r'\ARomitted'
            # The single switch also projects nested variants in each apparatus field.
            command='ARblockentry' if any(x in full+rd for x in [r'\begin{minipage}',r'\parbox',r'\diagram',r'\figure']) else 'ARentry'
            a.append(rf'\{command}{{{esc(e["id"])}}}{{{e["kind"]}}}{{{full}}}{{{rd}}}')
        a.extend([r'\end{ARapparatus}',r'\fi'])
        return '\n'.join(a)

def normalize_tikz(t):
    """Captured variant arguments require explicit TikZ ampersand tokens."""
    def cv(m):
        s=m[0]
        if 'ampersand replacement=' not in s.split('\n')[0]:
            if s.startswith(r'\begin{tikzcd}['): s=s.replace(r'\begin{tikzcd}[',r'\begin{tikzcd}[ampersand replacement=\&,',1)
            else:s=s.replace(r'\begin{tikzcd}',r'\begin{tikzcd}[ampersand replacement=\&]',1)
        # A visible cell can become empty when its only text is deleted.
        # Explicit empty groups retain all such cell anchors for their arrows.
        start=s.index('}')+1
        if s[start:start+1]=='[':
            depth=1; brace=0; j=start+1
            while j<len(s) and depth:
                if s[j]=='\\':
                    q=re.match(r'\\[A-Za-z@]+|\\.',s[j:]);j+=len(q[0]);continue
                if s[j]=='{':brace+=1
                elif s[j]=='}':brace-=1
                elif not brace:
                    if s[j]=='[':depth+=1
                    elif s[j]==']':depth-=1
                j+=1
            start=j
        end=s.rfind(r'\end{tikzcd}')
        body=s[start:end]; out=['{}'];i=0; nested=0
        while i<len(body):
            if body[i]=='{':
                j=group_end(body,i);out.append(body[i:j+1]);i=j+1;continue
            if body[i]=='%':
                j=body.find('\n',i)
                if j<0:out.append(body[i:]);break
                out.append(body[i:j+1]);i=j+1;continue
            if body[i]=='&' and not nested:
                out.append(r'\&');i+=1
                if body[i:i+1]=='[' and re.match(r'\[[+-]?(?:\d|\.)',body[i:]):
                    j=body.find(']',i);out.append(body[i:j+1]);i=j+1
                out.append(' {}');continue
            if body[i]=='\\':
                q=re.match(r'\\([A-Za-z@]+|.)',body[i:],re.S);tok=q[0];cmd=q[1]
                if cmd in ['begin','end']:
                    j=i+len(tok)
                    if body[j:j+1]=='{':
                        k=group_end(body,j);nested+=1 if cmd=='begin' else -1
                        out.append(body[i:k+1]);i=k+1;continue
                if cmd=='&' and not nested:
                    out.append(tok);i+=len(tok)
                    if body[i:i+1]=='[' and re.match(r'\[[+-]?(?:\d|\.)',body[i:]):
                        j=body.find(']',i);out.append(body[i:j+1]);i=j+1
                    out.append(' {}');continue
                elif cmd=='\\' and not nested:
                    out.append(tok);i+=len(tok)
                    if body[i:i+1]=='[':
                        j=body.find(']',i);out.append(body[i:j+1]);i=j+1
                    if body[i:].strip():out.append('{}')
                    continue
                else:out.append(tok)
                i+=len(tok);continue
            out.append(body[i]);i+=1
        value=s[:start]+''.join(out)+s[end:]
        value=re.sub(r'\{\}(\s*)(\|\[[^\]]*\]\|)',r'\1\2{}',value)
        return value
    return re.sub(r'\\begin\{tikzcd\}.*?\\end\{tikzcd\}',cv,t,flags=re.S)

def patched(t,page,lang,patches):
    for p in patches:
        if p['page']!=page or p.get('language','both') not in ['both',lang]: continue
        old,new=p['old'],p['new']; count=t.count(old)
        if count!=p.get('count',1):
            raise ValueError(f'Patch does not match {page}/{lang}: count={count}, {old[:80]!r}')
        t=t.replace(old,new,p.get('count',1))
    return t

RIGHTS_EN="The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down."
RIGHTS_FR="Les droits sur l’œuvre originale appartiennent à son auteur ou à ses représentants ou ayants droit. Notre transcription, notre traduction, nos corrections et notre composition ont été produites par une IA. Elles n’ont pas d’auteur humain et, selon notre compréhension, ne sont pas protégées par le droit d’auteur ; si néanmoins nous détenons un quelconque droit, il est dédié au domaine public sous CC0 1.0. L’ensemble de ce travail reproduit ou traduit l’œuvre originale ; rien ici ne concède donc de licence ni n’autorise la reproduction, la traduction ou toute autre utilisation de cette œuvre. Cette édition est publiée à des fins éducatives et non lucratives, et nous ne revendiquons aucun droit que nous ne détenons pas. Si vous détenez des droits sur cette œuvre et vous opposez à sa publication ici, veuillez ouvrir une issue GitHub et nous la retirerons."
CREDITS=["AI-transcribed and AI-checked against the scans by OpenAI models; the second pass by GPT-6 Astra (ChatGPT Pro mode)","AI-translated by GPT-6.1 Sol at reasoning effort max (OpenAI API, Flex tier; pages of run 20261122) and GPT-6.2 Sol at reasoning effort max (OpenAI API, Batch; pages of run 20261126), some pages carried over from an earlier translation by Claude Opus 5.5 at effort high (run propagated); changes carried into the English and terms made one by GPT-6 Astra (ChatGPT Pro mode)","this edition built by GPT-6 Astra (ChatGPT Pro mode)"]

def front(book,lang):
    fr=lang=='FR'; cotes=book['cotes'].split(); title=book["titles of the cotes (the archive's)"]
    a=[r'\begin{document}',r'\begin{titlepage}\centering',r'{\Large Alexander Grothendieck\par}',r'\vspace{18mm}',r'{\LARGE '+esc(title.replace(' | ','\n'))+r'\par}',r'\vspace{12mm}',r'{\Large\AReditionname\par}',r'\vspace{9mm}',esc('Cotes '+', '.join(cotes))+r'\par',r'\vspace{5mm}',r'Université de Montpellier\par',r'Institut Montpelliérain Alexander Grothendieck\par',r'Archives Grothendieck\par',r'\vfill',esc(FRDATE if fr else DATE)+r'\par',r'\end{titlepage}']
    a.append(r'\section*{'+('Quel livre lire' if fr else 'Which book to read')+'}')
    info=[('FR_lecture','La lecture française donne le texte avec les insertions intégrées et les passages rayés retirés. Choisissez-la pour suivre les notes en français avec des marques de doute discrètes.','The French reading edition integrates insertions and removes struck passages. Choose it to follow the notes in French with unobtrusive doubt marks.'),('FR_complet','L’édition française complète conserve les ratures, les insertions et toutes les lectures alternatives. Choisissez-la pour consulter l’état transcrit du manuscrit et les entrées de l’apparat.','The French full edition retains deletions, insertions, and every alternative reading. Choose it to inspect the transcribed manuscript state and the apparatus entries.'),('EN_reading','La lecture anglaise traduit le même texte de lecture, sans lisser la formulation de l’auteur. Choisissez-la pour lire les notes en anglais avec les mêmes doutes conservés.','The English reading edition translates the same reading text without smoothing the author’s wording. Choose it to read the notes in English with the same uncertainties retained.'),('EN_full','L’édition anglaise complète traduit aussi les passages rayés, les insertions et toutes les alternatives. Choisissez-la pour examiner en anglais le texte complet et son apparat.','The English full edition also translates struck passages, insertions, and every alternative. Choose it to examine the complete text and its apparatus in English.')]
    for name,f,e in info:a += [r'\subsection*{\texttt{'+esc(book['book']+'_'+name)+r'}}',esc(f if fr else e)]
    a.append(r'\clearpage\section*{'+('À propos de cette édition' if fr else 'About this edition')+'}')
    if fr:
        a += ['Le texte de lecture intègre les insertions et omet les mots rayés ; un faible soulignement pointillé signale un doute et un petit [...] signale un passage illisible, avec un lien vers le scan. Certaines lectures sont nos meilleures conjectures, et le numéro du scan ainsi que les numéros de page du manuscrit en marge donnent accès à la source.', 'La mention « première lecture » signifie que cette page n’a pas encore été vérifiée une seconde fois sur le scan.', 'L’édition complète conserve tous les états transcrits et donne pour chaque variante le manuscrit, le texte de lecture et la nature de la différence ; aucune faute de plume n’est corrigée.', 'Les notes marginales qui dépassent trois lignes sont placées dans le texte, en petit corps, sous l’étiquette « Note marginale ». Les scans ne sont pas reproduits.']
    else:
        a += ['The reading text integrates insertions and omits struck words; a faint dotted underline signals a doubt and a small [...] signals an illegible place, each linked to the scan. Some readings are our best guesses, and the scan number and manuscript page numbers in the margin open the source.', 'The note “first reading” means that the page has not yet been checked a second time against its scan.', 'The full edition retains every transcribed state and gives the manuscript form, reading text, and kind of difference for each variant; no slip of the pen is corrected.', 'Marginal notes longer than three lines appear in the text, in small type, labeled “Marginal note.” Scans are not reproduced.']
    a.append(r'\subsection*{'+('Production et crédits' if fr else 'Production and credits')+'}')
    a += [esc(s)+r'\par\medskip' for s in CREDITS]
    a += [esc('New translations of previously untranslated pages in this package were written by GPT-6 Astra (ChatGPT Pro mode), in this run. The individual page records distinguish their sources and translation runs.'),esc("Where Michel Hua’s Commutator project was consulted as a witness in the earlier second pass, it is acknowledged as a witness only and is not reproduced. The supplied records do not identify individual witness consultations."),r'\subsection*{'+('Droits' if fr else 'Rights')+'}',esc(RIGHTS_FR if fr else RIGHTS_EN),r'\clearpage\tableofcontents\clearpage']
    return '\n\n'.join(a)+'\n'

def ending(book,lang,ps,held):
    fr=lang=='FR'
    a=[r'\clearpage\directlua{AR.cote=nil AR.scan=nil}\section*{'+('Sources de la transcription, page par page' if fr else 'French transcription source, page by page')+'}',r'\addcontentsline{toc}{section}{'+('Sources page par page' if fr else 'Page sources')+'}',r'\small',r'\begin{longtable}{@{}p{.17\linewidth}p{.22\linewidth}p{.36\linewidth}p{.15\linewidth}@{}}',r'\toprule Scan & '+('Base française & État & Traduction' if fr else 'French base & Status & Translation')+r'\\\midrule\endhead']
    for p in ps:
        state=p['state of the English']; run=p['English from'] or ('20261202' if state.startswith('English missing') else 'author')
        a.append(' & '.join(esc(x) for x in [p['page'],p['base of the French'],state,run])+r'\\')
    a.extend([r'\bottomrule\end{longtable}\normalsize',r'\clearpage\section*{'+('Pages absentes' if fr else 'Pages not included')+'}',r'\addcontentsline{toc}{section}{'+('Pages absentes' if fr else 'Pages not included')+'}'])
    hs=[x for x in held if x['page'].split('_scan')[0] in book['cotes'].split()]
    for p in ps:
        if p['page'] in OMIT_SHEETS:hs.append({'page':p['page'],'why it is not in this package':OMIT_SHEETS[p['page']]})
    order={c:i for i,c in enumerate(book['cotes'].split())}
    hs.sort(key=lambda h:(order[h['page'].split('_scan')[0]],int(h['page'].split('_scan')[1])))
    if not hs: a.append('Aucune.' if fr else 'None.')
    else:
        a.extend([r'\small\begin{longtable}{@{}p{.22\linewidth}p{.72\linewidth}@{}}',r'\toprule Scan & '+('Motif' if fr else 'Reason')+r'\\\midrule\endhead'])
        for h in hs: a.append(esc(h['page'])+' & '+esc(h['why it is not in this package'])+r'\\')
        a.extend([r'\bottomrule\end{longtable}\normalsize'])
    a.append(r'\end{document}')
    return '\n'.join(a)+'\n'

def build(source,book,lang,pages,held):
    ps=[p for p in pages if p['cote'] in book['cotes'].split()]
    order={c:i for i,c in enumerate(book['cotes'].split())}
    ps.sort(key=lambda p:(order[p['cote']],int(p['scan'])))
    patchfile=OUT/'scripts/typesetting_patches.json'
    patches=json.loads(patchfile.read_text()) if patchfile.exists() else []
    layoutfile=OUT/'scripts/page_layouts.json'
    layouts=json.loads(layoutfile.read_text()) if layoutfile.exists() else {}
    wrapperfile=OUT/'scripts/local_wrappers.json'
    wrappers=json.loads(wrapperfile.read_text()) if wrapperfile.exists() else []
    a=[front(book,lang)]; marks=[]; variants=[]; source_map=[]; current=None
    for p in ps:
        if p['cote']!=current:
            current=p['cote']; title=book["titles of the cotes (the archive's)"].split(' | ')[order[current]]
            a += [r'\clearpage\section{Cote '+esc(current)+r'}',r'\noindent\textit{'+esc(title)+r'}\par']
        page=p['page']; textfile=(source/'french' if lang=='FR' else OUT/'english_new')/p['cote']/(page+'.tex')
        if not textfile.exists():raise FileNotFoundError(textfile)
        original=textfile.read_text(encoding='utf-8')
        text=patched(original,page,lang,patches)
        for w in wrappers:
            if w['page']!=page:continue
            start=text.find(w['anchor'])
            if start<0:raise ValueError('Local typesetting wrapper not found: '+page)
            if w.get('kind')=='display':z=text.index(r'\]',start)+1
            else:k=text.index('{',start);z=group_end(text,k)
            text=text[:start]+w['before']+'\n'+text[start:z+1]+'\n'+w['after']+text[z+1:]
        text=re.sub(r'\\(deleted|uline|uuline|dashuline|uwave)\s+(\\[A-Za-z]+|[A-Za-z])',r'\\\1{\2}',text)
        text=normalize_tikz(text)
        text=re.sub(r'\\diagram(?=\s*\{\s*\\begin\{(?:array|aligned)\})',r'\\ARmathdiagram',text)
        # Source-local register names avoid collisions with PGF's scratch registers.
        text=re.sub(r'\\(setbox|wd|ht|dp|copy|box)\s*([0-9])\b',lambda m:'\\'+m[1]+r'\ARsourcebox'+chr(65+int(m[2])),text)
        text=re.sub(r'\\dimen\s*([0-9])\b',lambda m:r'\ARsourcedimen'+chr(65+int(m[1])),text)
        text=re.sub(r'ellipse\s*\((\\[A-Za-z]+) and (\\[A-Za-z]+)\)',r'ellipse ({\1} and {\2})',text)
        text=re.sub(r'\\\[.*?\\\]',lambda m:re.sub(r'\n[ \t]*\n','\n%\n',m[0]),text,flags=re.S)
        text=re.sub(r'\\\\(\s*)\[(?=\\text)',r'\\\\\1{}[',text)
        text=re.sub(r'(?<!\\)&(?=\\hspace)',r'&{}',text)
        if page in OMIT_SHEETS:
            page_marks=[]
            for m in re.finditer(r'\\(?:scanpage|mspage)\s*\{',text):
                z=group_end(text,m.end()-1);page_marks.append(text[m.start():z+1])
            nums='\n'.join(page_marks)
            note='Feuille imprimée d’un autre auteur, omise de cette édition.' if lang=='FR' else 'Printed sheet by another author, omitted from this edition.'
            if page=='148_scan030':
                note='Feuille d’en-tête et relevés administratifs imprimés par machine, omis de cette édition.' if lang=='FR' else 'Machine-printed job banner and administrative records, omitted from this edition.'
            text=nums+'\n\n'+note+'\n'
        local_layout=layouts.get(page,{})
        if local_layout.get('scope')=='first_tikzcd_diagram':
            m=re.search(r'\\diagram\s*\{\s*\\begin\{tikzcd\}',text)
            if not m:raise ValueError('Local foldout diagram not found: '+page)
            k=text.index('{',m.start());z=group_end(text,k)
            text=text[:m.start()]+r'\ARwidebegin{'+local_layout['width']+'}{'+local_layout['height']+'}\n'+text[m.start():z+1]+'\n'+r'\ARwideend'+'\n'+text[z+1:]
        elif local_layout.get('scope')=='display_containing':
            anchor=text.find(local_layout['anchor'])
            if anchor<0:raise ValueError('Local wide display not found: '+page)
            start=text.rfind(r'\[',0,anchor);z=text.index(r'\]',anchor)+2
            if start<0:raise ValueError('Display opening not found: '+page)
            text=text[:start]+r'\ARwidebegin{'+local_layout['width']+'}{'+local_layout['height']+'}\n'+text[start:z]+'\n'+r'\ARwideend'+'\n'+text[z:]
        an=Annotator(page,text,lang); body=an.walk(text)
        projected=project_variants(body)
        visible=set(re.findall(r'\\ARsourceMark\{([^}]+)\}',without_phantoms(projected)))
        with_layout=set(re.findall(r'\\ARsourceMark\{([^}]+)\}',projected))
        for mark in an.marks:
            mark['visible_in_reading']=int(mark['source_id'] in visible)
            mark['nonprinting_layout_copy']=int(mark['source_id'] in with_layout and mark['source_id'] not in visible)
        first='1' if 'a first reading' in p['state of the English'] else '0'
        a += [f'% BEGIN SOURCE {page} sha256={hashlib.sha256(original.encode()).hexdigest()}',r'\clearpage\ARat{'+p['cote']+'}{'+p['scan']+'}{'+p["archive's viewer"]+'}{'+first+'}']
        if page in layouts and not local_layout.get('scope'):
            a.append(r'\ARwidebegin{'+layouts[page]['width']+'}{'+layouts[page]['height']+'}')
        heading=HEADINGS.get(page)
        if p['cote']=='13' and 14<=int(p['scan'])<=20:
            heading=HEADINGS['13_scan014']
        elif not heading and r'\handwritten' in original and page not in {'10_scan056','10_scan087'}:
            heading=('Texte dactylographié avec annotations manuscrites','Typed text with handwritten annotations')
        if page in OMIT_SHEETS:heading=None
        if heading:a.append(r'\noindent\textit{'+esc(heading[0 if lang=='FR' else 1])+r'}\par\medskip')
        a += [body,r'\ARflushnotes\ARflushpages']
        if page in layouts and not local_layout.get('scope'):a.append(r'\ARwideend')
        a += [an.apparatus(),f'% END SOURCE {page}']
        marks.extend(an.marks)
        variants.extend({k:v for k,v in x.items() if k not in ['full','read']}|{'page':page} for x in an.entries)
        source_map.append({'page':page,'language':lang,'sha256':hashlib.sha256(original.encode()).hexdigest(),'lines':len(original.splitlines()),'book_status':'omission notice' if page in OMIT_SHEETS else 'included'})
    a.append(ending(book,lang,ps,held)); body='\n'.join(a)
    prefix=r'\def\ARlanguage{'+lang+'}\n'+r'\input{style.tex}'+'\n'
    master=prefix+r'\ARreadingfalse'+'\n'+body
    (OUT/f'{book["book"]}_{lang}_master.tex').write_text(master,encoding='utf-8')
    forms=[('lecture',True),('complet',False)] if lang=='FR' else [('reading',True),('full',False)]
    for form,reading in forms:
        s=prefix+('\\ARreadingtrue' if reading else '\\ARreadingfalse')+'\n'+body
        (OUT/f'{book["book"]}_{lang}_{form}.tex').write_text(s,encoding='utf-8')
    report=OUT/'reports';report.mkdir(exist_ok=True)
    write_tsv(report/f'{book["book"]}_{lang}_source_marks.tsv',marks,['source_id','page','line','kind','hidden_by_deletion','visible_in_reading','nonprinting_layout_copy'])
    write_tsv(report/f'{book["book"]}_{lang}_variants.tsv',variants,['id','kind','math','line','macro','page'])
    write_tsv(report/f'{book["book"]}_{lang}_pages.tsv',source_map,['page','language','sha256','lines','book_status'])
    print(book['book'],lang,len(ps),'scans,',len(variants),'variants,',len(marks),'source links')

def tex_env():
    """Use standard TeX Live; also recognize this workspace's local runtime repair."""
    env=os.environ.copy(); local=OUT.parent/'tex_runtime'
    if (local/'formats/lualatex.fmt').exists():
        env['TEXMF']='{'+str(local/'usr/share/texlive/texmf-dist')+',/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
        env['TEXMFVAR']=str(local/'cache');env['TEXMFCACHE']=str(local/'cache')
        env['TEXFORMATS']=str(local/'formats')+':';env['max_print_line']='240'
    return env

def compile_one(name,passes=1):
    logs=OUT/'logs';logs.mkdir(exist_ok=True)
    for n in range(1,passes+1):
        f=logs/f'{name}.pass{n}.stdout.log'
        with f.open('w') as stream:
            p=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error',name+'.tex'],cwd=OUT,env=tex_env(),stdout=stream,stderr=subprocess.STDOUT)
        if p.returncode:
            text=f.read_text(errors='replace')
            error=re.search(r'^\./[^\n]+?:\d+: .*',text,re.M)
            print('FAILED',name,error[0] if error else text[-500:]); return p.returncode
    print('COMPILED',name);return 0

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=OUT.parent/'archive_work');p.add_argument('--book',default='all')
    p.add_argument('--language',choices=['FR','EN','both'],default='both');p.add_argument('--compile',action='store_true');p.add_argument('--compile-only');p.add_argument('--passes',type=int,default=1)
    args=p.parse_args()
    if args.compile_only:sys.exit(compile_one(args.compile_only,args.passes))
    pages=rows(args.source/'records/PAGES.tsv'); held=rows(args.source/'records/HELD.tsv'); books=rows(args.source/'records/BOOKS.tsv')
    for b in books:
        if args.book not in ['all',b['book']] and args.book not in b['cotes'].split():continue
        if args.book in b['cotes'].split() and len(b['cotes'].split())>1:
            n=b['cotes'].split().index(args.book);b=dict(b);b['book']='AR'+args.book;b['cotes']=args.book;b["titles of the cotes (the archive's)"]=b["titles of the cotes (the archive's)"].split(' | ')[n]
        for lang in (['FR','EN'] if args.language=='both' else [args.language]):
            build(args.source,b,lang,pages,held)
            if args.compile:
                for form in (['lecture','complet'] if lang=='FR' else ['reading','full']):
                    if compile_one(b['book']+'_'+lang+'_'+form,args.passes):sys.exit(1)

if __name__=='__main__':main()
