"""Local TeX/layout repairs for cotes 53, 71, 75, 104; diplomatic pages untouched."""
import re

def group_end(t,i):
    d=1;j=i+1
    while j<len(t) and d:
        if t[j]=='\\':j+=2;continue
        d+=(t[j]=='{')-(t[j]=='}');j+=1
    if d:raise ValueError(('unclosed group',t[i:i+100]))
    return j-1

def repair(t,page,lang,log):
    if page.split('_')[0] not in {'53','71','75','104'}:
        return t
    def replace(old,new,why):
        nonlocal t
        if old in t:
            line=1+t[:t.index(old)].count('\n')
            log.append((page,lang,line,why,old,new))
            t=t.replace(old,new)

    if page=='53_scan005':
        replace(r'\diagram{\begin{tikzcd}[ampersand replacement=\&,column sep=1.45em',
                r'\diagram{\small\begin{tikzcd}[ampersand replacement=\&,column sep=.35em',
                'Use a local 10pt diagram with tighter column gaps on a landscape page; preserve the full classification chain and labels')
        replace('row sep=0.38em,','row sep=.95em,',
                'Increase the second-row clearance so the literal connecting strokes do not cross the radicial classification label')
        old=t
        t='\\begin{landscape}\n'+t+'\n\\end{landscape}\n'
        log.append((page,lang,1,'Give the wide classification diagram a landscape page rather than compressing its full alternatives below readable size',old,t))
    if page=='53_scan006':
        for line in t.splitlines():
            if line.startswith(r'\text{Locally \unsure{compact|compact}') or line.startswith(r'\text{Groupes loc. \unsure{cpcts|cpts}'):
                replace(line,r'\parbox[t]{.53\linewidth}{\raggedright '+line[6:-1]+'}',
                        'Wrap the long third classification label within its array cell, preserving its words and uncertainty alternatives')
            if line.startswith(r'\text{\uline{Connected groups}}') or line.startswith(r'\text{\uline{Groupes connexes}}'):
                k=line.index(' & ')+3
                before=line[k:-2]
                assert before.startswith(r'\text{') and before.endswith('}'),before
                replace(line,line[:k]+r'\parbox[t]{.60\linewidth}{\raggedright '+before[6:-1]+'}'+line[-2:],
                        'Wrap the second array heading in its right-hand cell without changing the classification or formulas')
    if page=='53_scan016':
        replace(r'\deleted{\unsure{?|à}}',r'\text{\deleted{\unsure{?|à}}}',
                'Put the uncertain French word in a text box inside the aligned display; retain both alternatives and the deletion')
    if page=='53_scan023':
        for line in t.splitlines():
            if line.startswith(r' &\qquad\text{['):
                end=group_end(line,line.index('{'))
                content=line[line.index('{')+1:end]
                replace(line,r' &\qquad\parbox[t]{.85\linewidth}{\raggedright '+content+r'} \\',
                        'Give the complete descriptive line a wrapping display cell')
            if line.startswith(r' \text{(\unsure{'):
                replace(line,r' &\qquad\parbox[t]{.85\linewidth}{\raggedright '+line[7:-1]+'}',
                        'Place the independent parenthetical qualifier on its own aligned row with wrapping alternatives')

    if page=='53_scan024':
        replace(r'\deleted{\unsure{Ax|$A\to$}}',r'\deleted{\unsure{Ax|A\to}}',
                'Remove nested math delimiters inside an already mathematical alternative; the two formulas are unchanged')
        # A TikZ picture inside a tikzcd quote label re-enters the surrounding
        # matrix parser. Box this identical, unannotated label beforehand.
        labels=[]
        pos=0
        while True:
            k=t.find(r'"{\text{\tikz[',pos)
            if k<0:break
            start=k+8
            assert t.startswith(r'\tikz[',start),(k,t[k:k+40])
            b=t.find('{',t.find(']',start))
            e=group_end(t,b)
            picture=t[start:e+1]
            if picture not in labels:labels.append(picture)
            n=labels.index(picture)
            box='ARgTensorLabel'+chr(ord('A')+n)
            old=r'\text{'+picture+'}'
            new='\\usebox{\\'+box+'}'
            line=1+t[:k].count('\n')
            log.append((page,lang,line,'Pre-box the literal nested arrow-label drawing to avoid re-entering tikzcd matrix parsing',old,new))
            t=t[:k+2]+t[k+2:].replace(old,new,1)
            pos=k+2+len(new)
        if labels:
            setup='\n'.join(r'\ifcsname ARgTensorLabel'+chr(ord('A')+n)+r'\endcsname\else\newsavebox{\ARgTensorLabel'+chr(ord('A')+n)+r'}\fi'+
                            '\n'+r'\sbox{\ARgTensorLabel'+chr(ord('A')+n)+'}{'+pic+'}' for n,pic in enumerate(labels))+'\n'
            split=t.find('\n')+1
            t=t[:split]+setup+t[split:]
    if page=='53_scan026':
        replace(r'\diagram{\begin{tikzcd}[ampersand replacement=\&,column sep=large]'+'\n '+r'\deleted{b)}',
                r'\diagram{\small\begin{tikzcd}[ampersand replacement=\&,column sep=.7em]'+'\n '+r'\deleted{b)}',
                'Use a local 10pt diagram with smaller column gaps to accommodate the four canceled alternatives without shrinking the page')
    if page=='53_scan032':
        replace(r'\margin{\diagram{\rotatebox{90}',r'\par\Needspace{17\baselineskip}\margin{\diagram{\rotatebox{90}',
                'Reserve vertical space for the rotated marginal diagram so its Marginal note label cannot be orphaned on the preceding page')
        old=r'execute at end to={\draw ([yshift=-5pt]\tikztostart) to[out=-135,in=160] ([yshift=-11pt]\tikztostart); \fill ([xshift=-2pt,yshift=-4pt]\tikztotarget) circle (.45pt);}'
        new=r'execute at end to={\coordinate (ARgCurveStart) at (\tikztostart);\coordinate (ARgCurveTarget) at (\tikztotarget);\begingroup\expandafter\let\csname tikz@atend@to\endcsname\empty\draw ([yshift=-5pt]ARgCurveStart) to[out=-135,in=160] ([yshift=-11pt]ARgCurveStart); \fill ([xshift=-2pt,yshift=-4pt]ARgCurveTarget) circle (.45pt);\endgroup}'
        replace(old,new,'Preserve the literal end-of-arrow curve and point while clearing its inherited callback inside the nested drawing to prevent recursion')
    if page=='71_scan013':
        replace(r'\deleted{\mbox{\begin{minipage}{\linewidth}',r'\par\noindent\deleted{\mbox{\begin{minipage}{\linewidth}',
                'Start the full-width canceled minipage on its own paragraph, avoiding an extra preceding interword space')
        replace(r' |\sigma|\arrow',r' {|\sigma|}\arrow','Group a leading absolute-value expression so TikZ does not parse the bars as cell options')
        replace(r' \& |\sigma\prime|\arrow',r' \& {|\sigma\prime|}\arrow','Group a leading absolute-value expression so TikZ does not parse the bars as cell options')
        replace(r" \& |\sigma'|\arrow",r" \& {|\sigma'|}\arrow",'Group a leading absolute-value expression so TikZ does not parse the bars as cell options')
    if page=='75_scan010':
        start=t.find('\\[\n'+r'\operatorname{Aff}_{\deleted')
        if start>=0:
            end=t.find(r'\]',start)+2
            old=t[start:end]
            new=old.replace('\\[\n','\\[\n\\begin{gathered}\n',1).replace(r'\qquad\text{\unsure{',r'\\\qquad\text{\unsure{',1).replace(r'\]',r'\end{gathered}\]',1)
            replace(old,new,'Put the parenthetical semidirect-product qualifier on a separate display row, retaining every alternative')
        if lang=='EN':
            for line in t.splitlines():
                if line.startswith(r'If $\Gamma\subset'):
                    replace(line,'{\\raggedright '+line+'\\par}',
                            'Allow ragged wrapping around the long canceled-and-live inline formula in this paragraph')
    if page=='75_scan014':
        start=t.find(r'\text{Structure ')
        if start>=0:
            end=t.find(r'\end{aligned}',start)
            old=t[start:end]
            new='&'+old.replace('}V\n&\\longleftrightarrow','}V\\\\\n&\\longleftrightarrow',1)
            replace(old,new,'Put the vector-space description and its equivalence on successive aligned rows to retain full word alternatives at normal size')
        for line in t.splitlines():
            if r'\arrow[r,maps to,' in line:
                replace(line,line.replace("}}\"']","}}\"'{yshift=-1.2em}]"),
                        'Lower the descriptive arrow labels below the two-line object names to prevent ink collisions')
        if lang=='EN':
            replace(r'\text{the \unsure{enveloping|enveloping} vector space}',
                    r'\text{the \unsure{enveloping|enveloping}}\\\text{vector space}',
                    'Break the long final arrow-label line at a word boundary so it does not collide with the neighboring arrow label')
    if page=='75_scan015':
        replace(r'\begin{tikzpicture}[baseline={(gravite.base)}',r'\newline\begin{tikzpicture}[baseline={(gravite.base)}',
                'Start the annotated center-of-gravity drawing on a new line so its full geometry and following phrase fit the text block')
        if lang=='EN':
            replace(r'(oldV) at (1.02,0)',r'(oldV) at (1.5,0)',
                    'Give the longer English word from normal spacing before the corrected V in the literal annotation drawing')
            replace(r'(.76,.43) .. (1.13,.49)',r'(1.24,.43) .. (1.61,.49)',
                    'Keep the annotation arrow endpoint above the V after widening the English word spacing')
    if page=='75_scan027':
        replace(r'\begin{tikzpicture}[scale=.34,transform shape]',r'\begin{tikzpicture}[scale=1,transform shape]',
                'Restore the marginal numbering diagram to its natural size; the shared margin handler places the now-wide note in the body')
        replace('column sep=small,row sep=-.3em','column sep=4em,row sep=-.3em',
                'Give the epimorphism arrow label room between the numbering objects at the restored note size')
    if page=='75_scan031':
        replace(r'\setlength{\ULdepth}',r'\ifcsname ULdepth\endcsname\else\newlength{\ULdepth}\fi\setlength{\ULdepth}',
                'Declare the legacy underline-depth length used by this typescript; the edition underline renderer keeps its shared style')
    if page=='104_scan006':
        prefix=r'\resizebox{.99\marginparwidth}{!}{'
        k=t.find(prefix)
        if k>=0:
            b=k+len(prefix)-1;e=group_end(t,b)
            old=t[k:e+1]
            new=t[b+1:e].replace(r'\begin{minipage}{17em}',r'\begin{minipage}{29em}')
            replace(old,new,'Remove compression to a narrow margin; give the diagram a readable 29em minipage and let the shared margin handler place the note in the body')
        replace('column sep=1.3em,row sep=.65em','column sep=4em,row sep=1.3em',
                'Separate the full alternative arrow labels from the indexed J objects in the restored-size marginal diagram')
        replace(r'\(u_\xi u_\eta=\)',r'\par\(u_\xi u_\eta=\)',
                'Place the independent unfinished equality after the marginal diagram on its own line')
    return t
