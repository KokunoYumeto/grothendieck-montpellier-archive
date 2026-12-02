"""Local layout repairs for the EGA plans and SGA7 reader.
No diplomatic French or reviewed English page is modified. All changes are logged.
"""
import re

def repair(t,page,lang,log):
    if page.split('_')[0] not in {'26','48','36'}:return t
    def replace(old,new,why):
        nonlocal t
        if old in t:
            log.append((page,lang,1+t[:t.index(old)].count('\n'),why,old,new));t=t.replace(old,new)
    if page=='26_scan003':
        replace(r'\parbox{.90\marginparwidth}',r'\parbox{.85\textwidth}',
                'Give the boxed long marginal note a text-block width, so it moves into the text without its original narrow-box overflow')
    if page in {'36_scan003','36_scan004'}:
        replace(r'\rule{\linewidth}{0.3pt}',r'\noindent\rule{\linewidth}{0.3pt}',
                'Full-line editorial rules begin at the left text edge rather than adding paragraph indentation to their width')
    if page in {'36_scan006','36_scan007'}:
        before=t
        pre=r'''\begingroup
\long\def\margin#1{\par\medskip\Needspace{100pt}\begingroup\ARnotestyle\noindent\textit{\ARnotelabel.}\hspace{20pt}\raisebox{0pt}[50pt][30pt]{\mbox{#1}}\par\endgroup\medskip}
'''
        t=pre+t+'\n\\par\\endgroup\n'
        log.append((page,lang,1,'Place the overlaid circled marginal responses and their long cross-page strokes in separate inline note blocks with reserved pen-stroke height and 20pt clearance from the edition label; preserve every stroke at natural size and avoid both physical sheet edges.',before,t))
    if page=='36_scan021':
        replace(r'\deleted{+(-1)^{n-1}}\handwritten{+}',r'\\ &\deleted{+(-1)^{n-1}}\handwritten{+}',
                'Break the long trace formula at the existing additive term; retain all signs, insertions and deletions')
    if page=='36_scan031':
        replace(r'\begin{minipage}[t]{1.85cm}',r'\begin{minipage}[t]{.8\textwidth}',
                'Expand the long marginal connecting-homomorphism note to an inline note width; retain its side stroke')
    if page=='36_scan034':
        replace(r'\noindent\makebox[\linewidth][l]{\small',r'\par\noindent\parbox{\linewidth}{\small',
                'Allow the inserted explanation of vertical arrows to wrap inside the text width; keep its overlay path')
    if page=='36_scan036':
        replace(r'\noindent\resizebox',r'\par\noindent\resizebox',
                'Start the full-width table on its own paragraph, without spaces accumulated while the scan label and scratch boxes were built')
    if page=='36_scan042':
        replace(r'\noindent\usebox{\scanXLIIbox}',r'\par\noindent\usebox{\scanXLIIbox}',
                'Start the saved full-width block on its own paragraph, without preceding interword glue')
        replace(r'\begin{minipage}[t]{.25\linewidth}',r'\begin{minipage}[t]{.30\linewidth}',
                'Widen the left diagram panel to contain its three columns at the existing font size')
        replace(r'\begin{minipage}[t]{.72\linewidth}',r'\begin{minipage}[t]{.67\linewidth}',
                'Adjust the adjoining prose panel to maintain the total width after widening the diagram')
    if page=='36_scan048':
        replace(r'=0,\qquad'+'\n'+r'\inserted{(**)}',r'=0,\]'+'\n'+r'\[\inserted{(**)}',
                'Place the two long Hom conditions on separate display lines inside the canceled block; preserve both formulas and all cancellation strokes')
    if page=='36_scan051':
        replace(r'\begingroup'+'\n'+r'\setbox0=\hbox{%',r'\par\noindent\begingroup'+'\n'+r'\setbox0=\hbox{%',
                'Set the canceled paragraph on its own line so the preceding sentence cannot push its saved box outside the page')
    if page=='36_scan052':
        for word in ('torseurs','torsors'):
            replace(r'\endgroup-'+word+r' \begingroup',r'\endgroup-'+word+r'\par\noindent\begingroup',
                    'Break before the second saved revision box; retain the inserted words, deleted alternatives and overlaid pen stroke')
    if page=='36_scan056':
        replace(r"\endgroup $\Delta^*j'$",r"\endgroup\par\noindent $\Delta^*j'$",
                'Continue the sentence after the composition sketch on a fresh line so its full alternatives fit')
    if page=='36_scan067':
        replace('column sep=large','column sep=small',
                'Reduce excess horizontal arrow separation in the Picard exact-sequence diagram without scaling its formulas')
    if page=='36_scan083':
        replace(r'\begin{tabular}{|p{2cm}}',r'\begin{tabular}{|p{.85\textwidth}}',
                'Set the long boxed marginal note at inline width; the mathematical maps no longer overrun a 2cm column')
    if page in {'36_scan048','36_scan051'}:
        start=r'\begingroup'+'\n'+r'\setbox0=\hbox{%'
        end=r'\kern4pt\box0\kern4pt\endgroup'
        spans=[];at=0
        while True:
            a=t.find(start,at)
            if a<0:break
            b=t.index(end,a)+len(end);spans.append((a,b));at=b
        for a,b in reversed(spans):
            old=t[a:b]
            # These exact saved-box units begin with an outer explicit deletion.
            assert r'\deleted{%' in old[:180]
            new=r'\ifARfull'+old+r'\fi'
            log.append((page,lang,1+t[:a].count('\n'),'Omit a wholly explicitly deleted saved-box unit and its cancellation overlay from the reading form; preserve the complete unit in the full form. Prevent collapsed cancellation strokes from appearing as black specks.',old,new))
            t=t[:a]+new+t[b:]
    if page=='36_scan052':
        start=r'\begingroup'+'\n'+r'\setbox0=\hbox{\begingroup\let\sout\relax\shortstack[l]{\hspace{2.6em}'
        a=t.index(start);end=r'\kern4pt\box0\kern4pt\endgroup';b=t.index(end,a)+len(end)
        old=t[a:b];new=r'\ifARfull'+old+r'\fi'
        log.append((page,lang,1+t[:a].count('\n'),'Omit the saved revision box containing only explicitly deleted text, and its cancellation strokes, in the reading form; keep the full form unchanged.',old,new))
        t=t[:a]+new+t[b:]
        # In the next revision box the upper insertion survives, but its lower
        # line is explicitly deleted. The diagonal crosses only that lower line.
        a=t.index(r'\setbox0=\hbox{\begingroup\let\sout\relax\shortstack[l]{\inserted')
        a=t.index(r'\leavevmode\rlap',a);b=t.index(r'\kern4pt\box0',a)
        old=t[a:b];new=r'\ifARfull'+old+r'\fi'+'\n'
        log.append((page,lang,1+t[:a].count('\n'),'Show the cancellation stroke over the deleted lower revision only in the full form; the surviving inserted words remain in both forms.',old,new))
        t=t[:a]+new+t[b:]
    if page in {'26_scan009','36_scan036'}:
        replace(r'\resizebox{\linewidth}{!}',r'\ARwidefit',
                'Measure this individual wide notation/table box and prohibit scale factors below 0.70; do not enlarge smaller boxes')
        before=t
        pre=r'''\begingroup
\newgeometry{layoutwidth=420mm,layoutheight=297mm,left=24mm,right=31mm,top=23mm,bottom=24mm,marginparwidth=19mm,marginparsep=4mm}
\paperwidth=420mm\paperheight=297mm\pagewidth=\paperwidth\pageheight=\paperheight
\ifcsname ARsgawidebox\endcsname\else\newsavebox{\ARsgawidebox}\fi
\long\def\ARwidefit#1{\sbox{\ARsgawidebox}{#1}\typeout{AR-LAYOUT-SCALE PAGE natural=\the\wd\ARsgawidebox target=\the\linewidth minimum=0.70}\ifdim\wd\ARsgawidebox>\linewidth\ifdim.7\wd\ARsgawidebox>\linewidth\PackageError{ArchiveReaders}{Wide box requires scaling below 70 percent}{Increase this local foldout page width.}\fi\resizebox{\linewidth}{!}{\usebox{\ARsgawidebox}}\else\usebox{\ARsgawidebox}\fi}
'''.replace('PAGE',page)
        post=r'''
\par\ARflushnotes\clearpage\restoregeometry
\endgroup\pagewidth=\paperwidth\pageheight=\paperheight
'''
        t=pre+t+post
        log.append((page,lang,1,'Local A3 landscape foldout (420×297mm); A4 geometry restored after the source page. Individual box factors are emitted as AR-LAYOUT-SCALE; minimum permitted factor 0.70.',before,t))
    return t
