"""Archive lint version 2 (2026-12-02). Read-only gates for page markup.
Derived from the supplied v0 lexical checks; v2 distinguishes literal mathematics
inside text boxes from redundant math shifts, accepts explicit empty TikZ nodes,
and adds environment and flowing-page checks. Warnings require no invented reading.
Compilation and PDF audits remain separate gates; a lint pass is not a proof.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import archive_walker as walker  # noqa: E402

BS = chr(92)
KNOWN=set('ARCHIVEreadingfalse ARCHIVEreadingtrue AddToHookNext ArchiveContext ArchiveDoubt ArchiveEndScan ArchiveMark ArchiveSourceMark Big Bigg Biggl Biggr Bigl Bigm Bigr Box Delta Diamond Doteq Downarrow Gamma H Huge Im L LARGE Lambda Large Leftarrow Leftrightarrow Longleftarrow Longleftrightarrow Longrightarrow Lsh O Omega P Phi Pi Psi Re Rightarrow S Sigma Subset Theta ULdepth ULthickness Uparrow Updownarrow Upsilon Vert Xi a abbr abovedisplayshortskip abovedisplayskip acute advance aleph allowbreak alph alpha amalg angle approx approxeq arabic arg arraycolsep arrayrulewidth arraystretch ast asymp atop b backprime backslash bar baselineskip begin begingroup belowdisplayshortskip belowdisplayskip beta between bfseries bgroup big bigcap bigcirc bigcup bigg biggl biggr bigl bigm bigoplus bigotimes bigr bigskip bigsqcup bigvee bigwedge binom blacklozenge blacksquare blacktriangle blacktriangledown blacktriangleleft blacktriangleright bmod boldsymbol bowtie box boxed boxplus boxtimes break breve bullet bumpeq c cap cdot cdotp cdots centering centerline char check checkmark chi circ circlearrowleft circlearrowright circledast clearpage cline colon color colorlet complement cong coprod copy cos cot cotefile cr csname cup curvearrowleft curvearrowright d dagger dashrightarrow dashuline dashv ddot ddots def definecolor deg deleted delta det dfrac diagdown diagram diagup diamond dim dimen dimexpr displaystyle displaywidth div divide do dot doteq doteqdot dotfill dotplus dots dotuline downarrow downharpoonright dp edef egroup ell else emergencystretch emph emptyset end endcsname endgroup enspace ensuremath epsilon eqsim equiv eta everypar exists exp expanded extracolsep fbox fboxrule fboxsep fcolorbox fi figure fill flat font fontcharwd fontsize footnotesize footnotetext forall foreach frac frown gamma ge genfrac geq geqq geqslant gets gg grave gtreqless gtrless hand handwritten hangafter hangindent hat hbox hfil hfill hline hom hookleftarrow hookrightarrow hphantom hrule hrulefill hsize hspace hss ht i ifdefined ifdim iff ignorespaces iint illegible imath implies in inf infty inserted int iota item itshape j jmath joinrel jot k kappa ker kern l lVert lambda langle large lbrace lbrack lceil ldotp ldots le leadsto leavevmode left leftarrow leftharpoonup leftleftarrows leftrightarrow leftrightarrows leftrightharpoons leftrightsquigarrow leq leqq leqslant lesseqgtr lessgtr let lfloor lg lhd lhook lim limits limsup linebreak lineskiplimit linewidth ll llap llcorner lneq locale log longleftarrow longleftrightarrow longmapsto longrightarrow lq lrcorner ltimes lvert makeatletter makeatother makebox mapsto mapstochar margin marginpar marginparsep marginparwidth mathbb mathbf mathbin mathcal mathchoice mathclose mathfrak mathinner mathit mathop mathopen mathord mathpunct mathrel mathring mathrm mathscr mathsection mathstrut mathtt matrix max mbox medskip mid middle min mkern mod mp mspage mu multicolumn multimap multiply nRightarrow nabla natural ne nearrow neg neq newcommand newlength newline newsavebox nexists ngeq ngtr ni nleftarrow nleq nless nmid noalign nobreak noindent nolimits normalfont normalmarginpar normalsize not notin nparallel nrightarrow nu null nwarrow o obeyspaces odot oe offinterlineskip omega ominus ooalign operatorname oplus oslash otimes over overbrace overbracket overleftarrow overleftrightarrow overline overrightarrow overset overtyped par parallel parbox parindent parskip partial partopsep perp pgfdeclarelayer pgflinewidth pgfmathsetmacro pgfresetboundingbox pgfsetlayers phantom phi pi pm pmod pounds prec preccurlyeq preceq prime prod providecommand psi put qquad quad r rVert raggedleft raggedright raise raisebox rangle rbrace rbrack rceil reflectbox relax relbar renewcommand renewenvironment resizebox reversemarginpar rfloor rho rhook right rightarrow rightarrowtail rightharpoondown rightharpoonup rightleftarrows rightrightarrows rightsquigarrow rlap rm rmfamily roman rotatebox rq rtimes rule rvert sbox scalebox scanpage scriptscriptstyle scriptsize scriptstyle searrow selectfont setbox setlength setminus settowidth sffamily sharp shortmid shortparallel shortstack sigma sim simeq sin small smallfrown smallsetminus smallskip smash smile sout sp space sqcap sqcup sqrt sqsubset square stackrel star strut subset subseteq subsetneq subsetneqq substack succ succeq sum sup supset supseteq supsetneq supsetneqq surd swarrow t tabcolsep tabularnewline tag tau text textasciicircum textasciidieresis textasciigrave textasciitilde textbackslash textbar textbf textbullet textcircled textcolor textdegree textemdash textendash textheight textit textnormal textperiodcentered textquotedbl textquotedblleft textquotedblright textquoteleft textquoteright textquotesingle textrm textsc textsf textstyle textsubscript textsuperscript texttt textunderscore textup textwidth tfrac the therefore theta thinspace thispagestyle tikz tikzset tilde times tiny to top topsep triangle triangledown triangleleft trianglelefteq triangleq triangleright ttfamily twoheadleftarrow twoheadrightarrow u ulcorner uline underbar underbrace underbracket underleftarrow underline underrightarrow underset unexpanded unitlength unlhd unskip unsure uparrow updownarrow upharpoonleft upharpoonright upshape upsilon urcorner usebox usetikzlibrary uuline uwave v vDash vadjust varPhi varepsilon varinjlim varkappa varnothing varphi varpi varprojlim varrho varsigma vartheta vbox vcenter vdash vdots vec vee veqno verb vert vfill vphantom vrule vskip vspace vss vtop wd wedge widehat widetilde wordsign wp wr xhookleftarrow xhookrightarrow xi xleftarrow xout xrightarrow zeta'.split())
KNOWN.add("ifcsname")
KNOWN.update({'ArchiveFit','ArchiveFitMath','ArchiveFullBlock','ArchiveFlushNotes','ArchiveCheckNotes','Needspace','needspace','nopagebreak','empty','leftskip','expandafter'})
TIKZ = {"draw", "node", "path", "fill", "filldraw", "coordinate", "clip", "foreach", "shade", "shadedraw", "pattern", "arrow", "ar",
        "matrix", "pic", "graph", "useasboundingbox", "tikzcdmatrixname", "tikztostart", "tikztotarget", "tikztonodes", "pgfmathresult",
        "pgfmathsetmacro", "pgfmathtruncatemacro", "pgfkeys", "pgfpoint", "pgfusepath", "pgfextra", "tikzset", "tikzstyle", "usetikzlibrary"}
GREEK = ("alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi varpi rho varrho sigma varsigma "
         "tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega").split()
MATHONLY = set(GREEK) | set((
    "mathcal mathbb mathrm mathfrak mathscr mathbf mathsf mathit mathtt boldsymbol operatorname frac dfrac tfrac sqrt sum prod coprod "
    "int oint bigcup bigcap bigoplus bigotimes bigsqcup bigvee bigwedge lim liminf limsup varinjlim varprojlim to mapsto rightarrow "
    "leftarrow longrightarrow longleftarrow Rightarrow Leftarrow Longrightarrow Longleftarrow Leftrightarrow leftrightarrow iff implies "
    "hookrightarrow hookleftarrow twoheadrightarrow rightrightarrows leftleftarrows rightleftarrows leftrightarrows longmapsto subset supset "
    "subseteq supseteq subsetneq supsetneq in notin ni cup cap sqcup otimes oplus times circ cdot simeq cong sim approx equiv leq geq le ge "
    "neq ne infty partial nabla forall exists nexists emptyset varnothing ell overline widetilde widehat tilde hat bar vec dot ddot check "
    "breve acute grave overset underset stackrel xrightarrow xleftarrow left right bigl bigr Bigl Bigr biggl biggr mid vert Vert lvert "
    "rvert lVert rVert langle rangle lfloor rfloor lceil rceil setminus prime star ast pm mp div cdots vdots ddots wedge vee neg lnot "
    "perp parallel triangleleft triangleright vdash dashv models propto asymp prec succ preceq succeq ll gg sqsubset sqsupset "
    "sqsubseteq sqsupseteq uparrow downarrow updownarrow Uparrow Downarrow nearrow searrow swarrow nwarrow overrightarrow "
    "overleftarrow underbrace overbrace binom tbinom dbinom pmod bmod mod det dim ker deg hom Hom inf sup max min exp log ln sin cos tan "
    "arg gcd lcm Pr hbar imath jmath wp Re Im aleph beth mho complement varkappa digamma backslash smallsetminus").split())
NOTMATHONLY = {"underline", "ldots", "dots", "dagger", "S", "P", "copyright", "pounds", "textbackslash"}
MATHONLY -= NOTMATHONLY
DEFS = re.compile(r"\\(?:def|gdef|edef|xdef|let|newcommand\*?|renewcommand\*?|providecommand\*?|DeclareMathOperator\*?|newlength|"
                  r"pgfmathsetmacro|pgfmathtruncatemacro|newsavebox|newcounter|newif|foreach|newcount|newdimen)\s*\{?\\([A-Za-z]+)")
FOREACH = re.compile(r"\\foreach\s*((?:\\[A-Za-z]+\s*/?\s*)+)\s*(?:\[[^\]]*\])?\s*in")


def line_of(t, i):
    return t.count("\n", 0, i) + 1


TIKZCD = re.compile(r"\\begin\{tikzcd\}(\[[^\]]*\])?(.*?)\\end\{tikzcd\}", re.S)
ARROW = re.compile(r"\\(?:arrow|ar)\s*\[\s*([udlr]+)\s*[,\]]")


def split_top(s, sep):
    """split s at sep (r'\\\\' or '&') outside braces and nested environments"""
    parts, last, i, n, depth = [], 0, 0, len(s), 0
    while i < n:
        c = s[i]
        if c == "{":
            e = walker.group_end(s, i)
            if e < 0:
                return parts + [s[last:]]
            i = e + 1
            continue
        if s.startswith("\\begin{", i):
            depth += 1
        elif s.startswith("\\end{", i):
            depth -= 1
        if depth == 0 and s.startswith(sep, i) and not (sep == "&" and i > 0 and s[i - 1] == "\\"):
            parts.append(s[last:i])
            i += len(sep)
            last = i
            continue
        if c == "\\":
            i += 2
            continue
        i += 1
    parts.append(s[last:])
    return parts


def tikzcd_blocks(t):
    """(start, options, body) of every tikz-cd matrix; the options are read to their matching ], past braces and nested brackets"""
    for m in re.finditer(r"\\begin\{tikzcd\}", t):
        i = m.end()
        while i < len(t) and t[i] in " \t\n":
            i += 1
        opts = ""
        if i < len(t) and t[i] == "[":
            depth, j = 0, i
            while j < len(t):
                if t[j] == "{":
                    e = walker.group_end(t, j)
                    if e < 0:
                        break
                    j = e + 1
                    continue
                if t[j] == "[":
                    depth += 1
                elif t[j] == "]":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            opts, i = t[i:j + 1], j + 1
        e = t.find("\\end{tikzcd}", i)
        if e > 0:
            yield m.start(), opts, t[i:e]


def tikzcd_arrows(t):
    """arrows of every tikz-cd matrix whose target cell is missing or empty (pgf: No shape named ... is known)"""
    out = []
    for start, opts, body in tikzcd_blocks(t):
        amp = "\\&" if "ampersand replacement" in opts else "&"
        rows = [split_top(r, amp) for r in split_top(body, "\\\\")]
        for ri, row in enumerate(rows):
            for ci, cell in enumerate(row):
                for a in ARROW.finditer(cell):
                    d = a.group(1)
                    tr, tc = ri + d.count("d") - d.count("u"), ci + d.count("r") - d.count("l")
                    if tr < 0 or tr >= len(rows) or tc < 0 or tc >= len(rows[tr]):
                        out.append((line_of(t, start), "arrow [%s] from cell %d-%d to a cell that does not exist" % (d, ri + 1, ci + 1)))
                        continue
                    target = re.sub(r"\\(?:arrow|ar)\s*\[[^\]]*\]|%[^\n]*", "", rows[tr][tc]).strip()
                    if not target:
                        out.append((line_of(t, start), "arrow [%s] from cell %d-%d to the empty cell %d-%d" % (d, ri + 1, ci + 1, tr + 1, tc + 1)))
    return out


def lint(t):
    out = []
    b = walker.balance(t)
    if b:
        out.append(("E1", 0, b))
        return out
    local = set(DEFS.findall(t))
    atletter = "\\makeatletter" in t          # after \makeatletter, names with @ are LaTeX's own internals (e.g. \tagsleft@true)
    for m in FOREACH.finditer(t):
        local |= set(re.findall(r"\\([A-Za-z]+)", m.group(1)))
    for line, detail in tikzcd_arrows(t):
        # nodes in empty cells is part of archive.sty.  Existing empty target
        # positions are valid; an arrow outside the explicit grid still blocks.
        if 'does not exist' in detail:out.append(("E12", line, detail))
    toks = []
    occ = walker.occurrences(t, toks)
    for r in occ:
        if r["mode"] == "math" and unprotected_shifts(r["arg"]) and r["macro"] not in ("margin", "diagram", "figure", "mspage", "scanpage"):
            # a $ inside a mark that already stands in mathematics leaves mathematics ($I \handwritten{$\mapsto$}$)
            out.append(("E14", r["line"], "$ inside \\%s in mathematics" % r["macro"]))
        if r["macro"] == "over" and "arg2" in r:
            out.append(("E2", r["line"], "\\over{%s}{%s}" % (r["arg"][:30], r.get("arg2", "")[:30])))
        elif r["macro"] == "hand":
            out.append(("W3", r["line"], "\\hand"))
        elif r["macro"] == "scanpage" and any(c.startswith("\\") for c in r["inside"]):
            out.append(("W7", r["line"], "\\scanpage inside " + " > ".join(c for c in r["inside"] if c.startswith("\\"))))
        elif r["macro"] == "unsure":
            bars = walker.top_level_bars(r["arg"])
            if r["mode"] == "text" and bars:
                parts, last = [], 0
                for p in bars + [len(r["arg"])]:
                    parts.append(r["arg"][last:p])
                    last = p + 1
                if any(len(re.findall(r"(?<!\\)\$", x)) % 2 for x in parts):
                    out.append(("W8", r["line"], "\\unsure{%s}" % r["arg"][:50]))
            if r["mode"] == "math" and len(bars) > 1:
                out.append(("W9", r["line"], "\\unsure{%s}" % r["arg"][:50]))
    for kind, name, pos, math, inside in toks:
        in_tikz_code = "tikz picture" in inside and "TikZ label" not in inside
        if kind == "char" and name == "par":
            out.append(("E10", line_of(t, pos), "paragraph break inside mathematics"))
            continue
        if kind == "char":
            if not math and not in_tikz_code and "tikz-cd" not in inside:
                out.append(("E5", line_of(t, pos), name))
            continue
        if not name[:1].isalpha():
            continue
        if not math and not in_tikz_code and name in MATHONLY and "tikz-cd" not in inside:
            out.append(("E4", line_of(t, pos), "\\" + name))
        if KNOWN and name not in KNOWN and name not in local and name not in TIKZ and not (atletter and "@" in name) and not (
                ("tikz picture" in inside or "tikz-cd" in inside) and (len(name) <= 3 or name.startswith(("pgf", "tikz")))):
            out.append(("E6", line_of(t, pos), "\\" + name))
    return out




def unprotected_shifts(t):
    """Dollar tokens directly inheriting math, excluding text boxes and TikZ."""
    i=0
    while i<len(t):
        if t[i]=='%':
            j=t.find('\n',i);i=len(t) if j<0 else j+1;continue
        if t[i]=='$':return True
        if t[i]==chr(92):
            m=walker.CMD.match(t,i)
            if not m:i+=1;continue
            cmd=m[1];j=i+len(m[0])
            if cmd in ('begin','tikz'):
                if cmd=='begin' and t[j:].startswith(('{tikzpicture}','{tikzcd}')):
                    name='tikzpicture' if t[j:].startswith('{tikzpicture}') else 'tikzcd'
                    end=t.find('\\end{'+name+'}',j)
                    if end>=0:i=end+len('\\end{'+name+'}');continue
                if cmd=='tikz':
                    k=t.find('{',j)
                    if k>=0:
                        end=walker.group_end(t,k)
                        if end>=0:i=end+1;continue
            if cmd in walker.TEXTARGS or cmd in walker.BOXTEXT or cmd in ('margin','diagram','figure'):
                n=walker.BOXTEXT.get(cmd,0)+1;ok=True
                for _ in range(n):
                    while j<len(t) and t[j].isspace():j+=1
                    while j<len(t) and t[j]=='[':
                        k=t.find(']',j)
                        if k<0:ok=False;break
                        j=k+1
                        while j<len(t) and t[j].isspace():j+=1
                    if j>=len(t) or t[j]!='{':ok=False;break
                    k=walker.group_end(t,j)
                    if k<0:ok=False;break
                    j=k+1
                if ok:i=j;continue
            i=j;continue
        i+=1
    return False


def structural(t):
    out=[];stack=[];clean=re.sub(r'(?<!\\)%[^\n]*',lambda m:' ' * len(m[0]),t)
    for m in re.finditer(r'\\(begin|end)\s*\{([^}]+)\}',clean):
        side,name=m[1],m[2]
        if side=='begin':stack.append((name,line_of(t,m.start())))
        elif not stack:out.append(('E15',line_of(t,m.start()),'unmatched end '+name))
        elif stack[-1][0]!=name:out.append(('E15',line_of(t,m.start()),'end '+name+' while '+stack[-1][0]+' is open'))
        else:stack.pop()
    for name,line in stack:out.append(('E15',line,'unclosed environment '+name))
    for m in re.finditer(r'\\(?:newpage|clearpage|cleardoublepage|pagebreak)\b',clean):out.append(('E16',line_of(t,m.start()),'source-imposed page break; normalize before book build'))
    return out

_base_lint=lint

def lint(t):
    return _base_lint(t)+structural(t)


def main():
    import csv,argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('paths',nargs='+',type=pathlib.Path);p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('LINT.tsv'));a=p.parse_args()
    files=[]
    for path in a.paths:files.extend(sorted(path.rglob('*.tex')) if path.is_dir() else [path])
    rows=[];blocked=0
    for f in files:
        found=lint(f.read_text(encoding='utf-8'));errors=[x for x in found if x[0].startswith('E')]
        blocked+=bool(errors)
        rows.extend((str(f),rule,line,detail) for rule,line,detail in found)
        if not found:rows.append((str(f),'PASS',0,'no static findings'))
    a.report.parent.mkdir(parents=True,exist_ok=True)
    with a.report.open('w',newline='',encoding='utf-8') as f:w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['file','rule','line','detail']);w.writerows(rows)
    print(f'{len(files)} pages; {blocked} with blocking static findings; {len(rows)} report rows')
    return int(bool(blocked))
if __name__=='__main__':raise SystemExit(main())
