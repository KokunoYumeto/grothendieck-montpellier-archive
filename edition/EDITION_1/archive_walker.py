"""Archive lexer v2. Derived from the supplied v1 walker; overtyped and abbr are
recognized; top-level alternatives ignore comments and escaped bars. The module
parses markup structure, not the mathematical truth of a transcription."""
import re

BS = chr(92)
ARCHIVE = {"unsure", "illegible", "deleted", "inserted", "margin", "diagram", "figure", "uline", "uuline", "handwritten", "hand", "xout",
           "over", "overtyped", "abbr", "wordsign", "mspage", "scanpage", "cotefile", "dotuline", "dashuline", "uwave", "sout", "ArchiveFullBlock"}
OPAQUE = {"label", "ref", "eqref", "pageref", "cite", "url", "href", "includegraphics", "input", "include", "nameref", "hypertarget",
          "hyperlink", "tikzset", "usetikzlibrary", "pgfkeys", "definecolor", "colorlet"}
# commands whose last argument is set in text mode, with the number of braced arguments before it
BOXTEXT = {"tag": 0, "rlap": 0, "llap": 0, "clap": 0, "raisebox": 1, "rotatebox": 1, "scalebox": 1, "colorbox": 1, "parbox": 1, "makebox": 0, "framebox": 0,
           "resizebox": 2, "fcolorbox": 2, "textsuperscript": 0, "textsubscript": 0, "footnote": 0, "marginpar": 0}
TEXTARGS = {"ArchiveFit","ooalign","text","mbox", "textrm", "textit", "textbf", "textsf", "texttt", "textup", "textnormal", "hbox", "fbox", "intertext",
            "shortintertext", "textsc", "emph", "textsl", "underbrace_text_never"}
MATHENVS = {"equation", "equation*", "align", "align*", "gather", "gather*", "multline", "multline*", "eqnarray", "eqnarray*", "flalign",
            "flalign*", "alignat", "alignat*", "displaymath", "math", "split", "aligned", "gathered", "cases", "array", "matrix", "pmatrix",
            "bmatrix", "vmatrix", "Vmatrix", "smallmatrix", "CD"}
TEXTENVS = {"tikzpicture", "minipage", "tabular", "tabular*", "center", "flushleft", "flushright", "itemize", "enumerate", "description",
            "quote", "quotation", "verse"}
CMD = re.compile(r"\\([A-Za-z@]+|.)", re.S)


def group_end(t, i):
    """index of the brace closing the group opened at t[i] == '{' (escaped braces and comments skipped); -1 if unbalanced"""
    depth, j, n = 0, i, len(t)
    while j < n:
        c = t[j]
        if c == BS:
            j += 2 if j + 1 < n and not t[j + 1].isalpha() else len(CMD.match(t, j).group(0)) if CMD.match(t, j) else 1
            continue
        if c == "%":
            k = t.find("\n", j)
            j = n if k < 0 else k + 1
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def top_level_bars(arg):
    """positions of '|' at brace depth 0 of an argument (not \\|)"""
    out, i, n = [], 0, len(arg)
    while i < n:
        c = arg[i]
        if c == BS:
            m = CMD.match(arg, i)
            i += len(m.group(0)) if m else 1
            continue
        if c == "%":
            e = arg.find("\n", i)
            i = n if e < 0 else e + 1
            continue
        if c == "{":
            e = group_end(arg, i)
            if e < 0:
                return out
            i = e + 1
            continue
        if c == "|":
            out.append(i)
        i += 1
    return out


def balance(t):
    """first fault in braces (escaped braces and comments ignored), or None"""
    depth, i, n, line = 0, 0, len(t), 1
    while i < n:
        c = t[i]
        if c == "\n":
            line += 1
        elif c == BS:
            m = CMD.match(t, i)
            i += len(m.group(0)) if m else 1
            continue
        elif c == "%":
            k = t.find("\n", i)
            i = n if k < 0 else k
            continue
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0:
                return "a closing brace too many at line %d" % line
        i += 1
    return None if depth == 0 else "%d closing brace(s) missing" % depth


def _holds(arg):
    h = set()
    if re.search(r"\n[ \t]*\n|\\par\b", arg):
        h.add("paragraph break")
    if re.search(r"\\\[|\$\$|\\begin\{(?:equation|align|gather|multline|eqnarray|displaymath)", arg):
        h.add("display")
    if "\\begin{tikzcd}" in arg:
        h.add("tikz-cd")
    if "\\begin{tikzpicture}" in arg:
        h.add("tikz picture")
    if re.search(r"\\begin\{(?:itemize|enumerate|description)\}", arg):
        h.add("list")
    if re.search(r"\\begin\{(?:minipage|tabular)\}|\\parbox", arg):
        h.add("box")
    if top_level_bars(arg):
        h.add("alternatives")
    if "$" in arg or "\\(" in arg:
        h.add("math shift")
    for m in ("deleted", "inserted", "unsure", "illegible", "margin", "mspage", "scanpage", "diagram", "figure", "uline", "handwritten",
              "hand", "xout", "over"):
        if re.search(r"\\" + m + r"(?![A-Za-z])", arg):
            h.add("\\" + m)
    return h


def occurrences(t, collect=None):
    """collect, if a list, receives every control sequence and every ^ and _ as (kind, name, position, in_math, inside)"""
    out = []
    lines = [0]
    for m in re.finditer("\n", t):
        lines.append(m.end())

    def line_of(i):
        lo, hi = 0, len(lines) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if lines[mid] <= i:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1

    def walk(s, off, math, inside):
        i, n = 0, len(s)
        envs = []
        display = False          # the mathematics in force was opened by $$
        while i < n:
            c = s[i]
            if c == "%":
                k = s.find("\n", i)
                i = n if k < 0 else k + 1
                continue
            if c == "\n" and math and re.match(r"\n[ \t]*\n", s[i:]):
                # a paragraph break inside mathematics: LaTeX stops (Missing $ inserted) and leaves math mode there
                if collect is not None:
                    collect.append(("char", "par", off + i, True, list(inside)))
                math = False
                i += 1
                continue
            if c == "$":
                if s[i:i + 2] == "$$":
                    # $$ opens or closes display mathematics; inside inline mathematics it closes one formula and opens the next
                    # ($u$$:$ is two inline formulas), so the mode stays mathematics
                    if math and not display:
                        pass
                    elif math:
                        math, display = False, False
                    else:
                        math, display = True, True
                    i += 2
                    continue
                math = not math
                if not math:
                    display = False
                i += 1
                continue
            if c == "{":
                e = group_end(s, i)
                if e < 0:
                    return
                walk(s[i + 1:e], off + i + 1, math, inside)
                i = e + 1
                continue
            if c == "&" and inside and inside[-1] == "tikz-cd":
                i += 1
                continue
            if math and s.startswith("node", i) and (i == 0 or not s[i - 1].isalpha()) and i + 4 < n and s[i + 4] in " [(\n":
                k, br = i + 4, 0
                while k < n and s[k] != ";":
                    if s[k] == BS:
                        mm = CMD.match(s, k)
                        k += len(mm.group(0)) if mm else 1
                        continue
                    if s[k] == "[":
                        br += 1
                    elif s[k] == "]":
                        br -= 1
                    elif s[k] == "{" and not br:
                        break
                    k += 1
                if k < n and s[k] == "{":
                    e = group_end(s, k)
                    if e < 0:
                        return
                    walk(s[k + 1:e], off + k + 1, False, inside + ["TikZ label"])
                    i = e + 1
                    continue
            if c != BS:
                if collect is not None and c in "^_":
                    collect.append(("char", c, off + i, math, list(inside)))
                i += 1
                continue
            m = CMD.match(s, i)
            if not m:
                i += 1
                continue
            cmd, end = m.group(1), m.end()
            if collect is not None:
                collect.append(("cmd", cmd, off + i, math, list(inside)))
            if cmd in ("[", "("):
                math = True
                i = end
                continue
            if cmd in ("]", ")"):
                math = False
                i = end
                continue
            j = end
            while j < n and s[j] in " \t\r\n":
                j += 1
            if cmd == "verb" and end < n:
                # erb|...|: verbatim, nothing in it is markup
                q = s.find(s[end], end + 1)
                i = n if q < 0 else q + 1
                continue
            if cmd in OPAQUE and j < n and s[j] == "{":
                # labels, references, URLs and file names are never typeset: their _ and ^ are not mathematics
                k = group_end(s, j)
                if k < 0:
                    return
                i = k + 1
                continue
            if cmd in ("begin", "end") and j < n and s[j] == "{":
                k = group_end(s, j)
                if k < 0:
                    return
                env = s[j + 1:k]
                if cmd == "begin":
                    envs.append((env, math, list(inside)))
                    if env == "tikzcd":
                        inside = inside + ["tikz-cd"]
                        math = True
                    elif env == "tikzpicture":
                        inside = inside + ["tikz picture"]
                        math = False
                    elif env in ("minipage", "tabular", "tabular*"):
                        inside = inside + [env]
                        math = False
                    elif env in MATHENVS:
                        if env not in ("array", "matrix", "pmatrix", "bmatrix", "vmatrix", "Vmatrix", "smallmatrix", "cases", "aligned",
                                       "gathered", "split"):
                            inside = inside + ["display"]
                        math = True
                elif envs:
                    _, math, inside = envs.pop()
                i = k + 1
                continue
            if cmd in ("node",):
                k, br = j, 0
                while k < n and s[k] != ";":
                    if s[k] == BS:
                        mm = CMD.match(s, k)
                        k += len(mm.group(0)) if mm else 1
                        continue
                    if s[k] == "[":
                        br += 1
                    elif s[k] == "]":
                        br -= 1
                    elif s[k] == "{" and not br:
                        break
                    k += 1
                if k < n and s[k] == "{":
                    e = group_end(s, k)
                    if e < 0:
                        return
                    walk(s[k + 1:e], off + k + 1, False, inside + ["TikZ label"])
                    i = e + 1
                    continue
            if cmd in BOXTEXT:
                # commands whose last argument LaTeX sets in text mode: skip the star, the optional and the leading arguments
                k = j
                if k < n and s[k] == "*":
                    k += 1
                skip, ok = BOXTEXT[cmd], True
                while True:
                    while k < n and s[k] in " \t\n":
                        k += 1
                    if k < n and s[k] == "[":
                        q = s.find("]", k)
                        if q < 0:
                            ok = False
                            break
                        k = q + 1
                        continue
                    if skip and k < n and s[k] == "{":
                        e = group_end(s, k)
                        if e < 0:
                            ok = False
                            break
                        k, skip = e + 1, skip - 1
                        continue
                    break
                if ok and k < n and s[k] == "{":
                    e = group_end(s, k)
                    if e < 0:
                        return
                    walk(s[k + 1:e], off + k + 1, False, inside + (["text box in math"] if math else []))
                    i = e + 1
                    continue
            if cmd in {"ensuremath","ArchiveFitMath"} and j < n and s[j] == "{":
                k = group_end(s, j)
                if k < 0:
                    return
                walk(s[j + 1:k], off + j + 1, True, inside)
                i = k + 1
                continue
            if cmd in TEXTARGS and j < n and s[j] == "{":
                k = group_end(s, j)
                if k < 0:
                    return
                walk(s[j + 1:k], off + j + 1, False, inside + (["text box in math"] if math else []))
                i = k + 1
                continue
            if cmd in ARCHIVE and j < n and s[j] == "{":
                k = group_end(s, j)
                if k < 0:
                    return
                arg = s[j + 1:k]
                rec = {"macro": cmd, "line": line_of(off + i), "mode": "math" if math else "text", "inside": list(inside),
                       "holds": _holds(arg), "arg": arg, "start": off + i, "end": off + k + 1}
                if cmd == "over":
                    # the typescripts' two-argument \over{old}{new}
                    q = k + 1
                    while q < n and s[q] in " \t":
                        q += 1
                    if q < n and s[q] == "{":
                        k2 = group_end(s, q)
                        if k2 > 0:
                            rec["arg2"] = s[q + 1:k2]
                            rec["end"] = off + k2 + 1
                            walk(arg, off + j + 1, math, inside + ["\\over"])
                            walk(s[q + 1:k2], off + q + 1, math, inside + ["\\over"])
                            out.append(rec)
                            i = k2 + 1
                            continue
                out.append(rec)
                inner_math = math
                if cmd in ("diagram", "figure") and not math:
                    inner_math = False
                if cmd in ("margin",) and math:
                    inner_math = True
                walk(arg, off + j + 1, inner_math, inside + ["\\" + cmd])
                i = k + 1
                continue
            i = end

    walk(t, 0, False, [])
    return out
