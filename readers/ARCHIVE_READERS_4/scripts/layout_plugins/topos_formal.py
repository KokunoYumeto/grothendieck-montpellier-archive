"""Source-local layout and cancellation projection for AR141, AR39, AR151.
The diplomatic page files are never modified by this module.
"""
import re

def repair(t,page,lang,log):
    if page.split('_')[0] not in {'141','39','151'}:return t
    def replace(old,new,why):
        nonlocal t
        if old in t:
            line=1+t[:t.index(old)].count('\n')
            log.append((page,lang,line,why,old,new));t=t.replace(old,new)
    # The source contains literal cancellation strokes instead of a deleted
    # macro. Enclose precisely those spans in the master's edition switch.
    if page=='151_scan018':
        start=t.index('\\begingroup')
        # The saved-box block is the first begingroup on this page.
        end=t.index('\\endgroup',start)+len('\\endgroup')
        old=t[start:end]
        replace(old,'\\ARvisualcancel{'+old+'}',
                'Global manuscript cancellation: full saved box and crossing strokes retained; reading omits the canceled block (source lines 20–111)')
    if page=='151_scan019':
        # Range is stable: prior core repairs preserve line breaks.
        lines=t.splitlines(keepends=True)
        old=''.join(lines[121:183])
        assert 'table' in old or 'cancel' in old,old[:200]
        replace(old,'\\ARvisualcancel{'+old+'}',
                'Cancel only the central diagram column and its overdrawn strokes (source lines 122–183); retain left labels, right counts, table boundary, and enclosing picture')
    if page=='151_scan019':
        replace(r'\inserted{X(I\amalg K)}\end{gathered}',r'{\inserted{X(I\amalg K)}}\end{gathered}',
                'Start the gathered alignment cell with an ordinary group so the insertion mode test occurs after math entry')
    if page=='151_scan007':
        replace('x=0.8cm,y=0.8cm,every node/.style={font=\\footnotesize,inner sep=1pt}',
                'x=0.65cm,y=0.8cm,every node/.style={font=\\footnotesize,inner sep=1pt}',
                'Compress only horizontal coordinates of the broad boxed relation diagram by 18.75%; node text retains its source font size')
        replace(r'\node[anchor=north west,font=\tiny] at (14.0,-4.90)',
                r'\node[anchor=north west,font=\footnotesize] at (10.1,-6.50)',
                'Enlarge the small parenthetical map qualifier to the neighboring diagram font and place it below its compartment, directly under the equation it qualifies; avoid the E1/E2 arrow row')
    if page=='141_scan012':
        replace('column sep=large,row sep=large','column sep=1.2em,row sep=large',
                'Reduce horizontal gaps in the four-column functor diagram so full alternatives fit at the original font size')
    if page=='141_scan016':
        replace('column sep=large,row sep=huge','column sep=1.2em,row sep=huge',
                'Reduce column gaps in the bitorsor quotient diagram; keep labels and formulas at their original font size')
        replace('\\end{gathered}"]', '\\end{gathered}"\'{pos=.82}]',
                'Place the diagonal quotient-map label on the opposite side, near its target, in the open space between rows; avoid both the top equivalence sign and the bottom equality')
    return t
