"""The archive's markup normalizer, version 2 (2 Dec 2026, GPT-6 Astra). It changes markup only, never
a reading: every character of the transcribed text, every reading and every doubt stays as it is. Rules of version 0:
  N1  the typescripts' overtyping \\over{old}{new} (two braced arguments) is written \\overtyped{old}{new}, so that \\over keeps its TeX
      meaning (a fraction); an \\over without two braced arguments is left alone and reported
  N2  the typescripts' \\hand{...} is written \\handwritten{...}: one name for handwriting on a typed page
  N10 a mark that stands in mathematics and whose whole argument (for \\unsure: each reading) is wrapped in $...$ loses those two $
      ($f : X \\to \\hand{$\\mathbb{P}$}^{1}$ becomes $f : X \\to \\handwritten{\\mathbb{P}}^{1}$); any other $ inside such a mark is
      left alone and reported by the lint (E14)
  N9  TikZ: ellipse (a,b) is written ellipse (a and b), the form TikZ reads (the comma form stops LaTeX: Missing number)
   normalize(text) -> (new_text, list of (rule, line, before, after))
   python -I -B normalize.py PAGE.tex      prints the changes of one page"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import archive_walker as walker  # noqa: E402

BS = chr(92)


def _strip_math_shifts(arg, macro):
    """N10: the argument of a mark that stands in mathematics, wholly wrapped in $...$ (for \\unsure: each reading), without those $;
    None when the argument is not of that form"""
    import re
    parts = [arg]
    if macro == "unsure":
        bars = walker.top_level_bars(arg)
        parts, last = [], 0
        for p in bars + [len(arg)]:
            parts.append(arg[last:p])
            last = p + 1
    out, changed = [], False
    for x in parts:
        s = x.strip()
        shifts = [m.start() for m in re.finditer(r"(?<!\\)\$", s)]
        if len(shifts) == 2 and shifts[0] == 0 and shifts[1] == len(s) - 1 and len(s) > 2:
            lead = x[:len(x) - len(x.lstrip())]
            trail = x[len(x.rstrip()):]
            out.append(lead + s[1:-1] + trail)
            changed = True
        elif shifts:
            return None
        else:
            out.append(x)
    return "|".join(out) if changed else None


def _one_pass(t):
    """one pass of non-overlapping edits; returns (new text, log, whether an edit was left for the next pass)"""
    edits = []
    for r in walker.occurrences(t):
        if r["macro"]=="unsure":
            arg=r["arg"];m=re.fullmatch(r"\\(text|textrm|textit|textbf|textsf|textnormal)\s*\{(.*)\}\s*",arg,re.S)
            if m:
                opening=arg.index('{');closing=walker.group_end(arg,opening)
                inner=arg[opening+1:closing] if closing>=0 else ''
                if closing==len(arg.rstrip())-1 and walker.top_level_bars(inner):
                    new='\\'+m[1]+'{\\unsure{'+inner+'}}'
                    edits.append((r['start'],r['end'],new,'N13',r['line']))
        if r["mode"] == "math" and r["macro"] in ("hand", "handwritten", "unsure", "deleted", "inserted", "xout", "uline", "uuline"):
            new = _strip_math_shifts(r["arg"], r["macro"])
            if new is not None:
                a0 = t.index("{", r["start"]) + 1          # the argument starts after the first brace of the mark
                edits.append((a0, a0 + len(r["arg"]), new, "N10", r["line"]))
        if r["macro"] == "over" and "arg2" in r:
            s, e = r["start"], r["start"] + len(BS + "over")
            edits.append((s, e, BS + "overtyped", "N1", r["line"]))
        elif r["macro"] == "hand":
            s, e = r["start"], r["start"] + len(BS + "hand")
            edits.append((s, e, BS + "handwritten", "N2", r["line"]))
    edits.sort()
    out, last, log, left = [], 0, [], False
    for s, e, new, rule, line in edits:
        if s < last:
            left = True                 # inside an argument rewritten in this pass: done in the next pass
            continue
        out.append(t[last:s])
        out.append(new)
        log.append((rule, line, t[s:e], new))
        last = e
    out.append(t[last:])
    return "".join(out), log, left


import re  # noqa: E402

NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)\s*(?:cm|mm|pt|em|ex)?"
ELLIPSE = re.compile(r"ellipse\s*\(\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*\)")


def normalize(t):
    log = []
    for _ in range(256):
        t, lg, left = _one_pass(t)
        log += lg
        if not left:
            break

    # N9: TikZ's ellipse takes (a and b); (a,b) stops LaTeX ("Missing number, treated as zero")
    def n9(m):
        # The word ellipse in prose is not TikZ syntax.  Limit this repair to
        # an active drawing/path statement since its previous semicolon.
        start=t.rfind(';',0,m.start())+1
        if not re.search(r"\\(?:draw|path|fill|filldraw|clip|shade|shadedraw)\b",t[start:m.start()]):
            return m.group(0)
        log.append(("N9", t.count("\n", 0, m.start()) + 1, m.group(0), "ellipse (%s and %s)" % (m.group(1).strip(), m.group(2).strip())))
        return "ellipse (%s and %s)" % (m.group(1).strip(), m.group(2).strip())
    t = ELLIPSE.sub(n9, t)
    t,more = _markup_only(t)
    return t, log+more




def _markup_only(t):
    """N11: remove source-imposed page breaks. N12: protect TikZ alignment tokens.
    Only command tokens outside comments are eligible; nested arrays keep &.
    """
    edits=[];i=0;env=[]
    while i<len(t):
        if t[i]=='%':
            j=t.find('\n',i);i=len(t) if j<0 else j+1;continue
        if t[i]=='\\':
            m=re.match(r"\\([A-Za-z@]+|.)",t[i:],re.S)
            if not m:i+=1;continue
            cmd=m[1];end=i+len(m[0])
            if cmd in ('newpage','clearpage','cleardoublepage','reversemarginpar','normalmarginpar'):
                edits.append((i,end,'','N14' if cmd.endswith('marginpar') else 'N11'));i=end;continue
            if cmd=='pagebreak':
                k=end
                while k<len(t) and t[k].isspace():k+=1
                if k<len(t) and t[k]=='[':
                    j=t.find(']',k)
                    if j>=0:end=j+1
                edits.append((i,end,'','N11'));i=end;continue
            if cmd in ('begin','end') and end<len(t) and t[end]=='{':
                j=walker.group_end(t,end)
                if j>=0:
                    name=t[end+1:j]
                    if cmd=='begin':env.append(name)
                    elif env and env[-1]==name:env.pop()
                    i=j+1;continue
            i=end;continue
        if t[i]=='&' and env and env[-1]=='tikzcd':edits.append((i,i+1,r'\&','N12'))
        i+=1
    out=[];last=0;log=[]
    for a,b,new,rule in edits:
        out.extend((t[last:a],new));log.append((rule,t.count('\n',0,a)+1,t[a:b],new));last=b
    out.append(t[last:]);return ''.join(out),log


def main():
    import argparse,csv
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('paths',nargs='+',type=pathlib.Path)
    p.add_argument('--output',type=pathlib.Path)
    p.add_argument('--log',type=pathlib.Path,default=pathlib.Path('NORMALIZED.tsv'))
    a=p.parse_args();rows=[]
    for src in a.paths:
        files=sorted(src.rglob('*.tex')) if src.is_dir() else [src]
        for f in files:
            text=f.read_text(encoding='utf-8');new,changes=normalize(text)
            again,repeated=normalize(new)
            if again!=new or repeated:raise RuntimeError('Normalizer not idempotent: '+str(f))
            dest=(a.output/(f.relative_to(src) if src.is_dir() else f.name)) if a.output else None
            if dest:dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(new,encoding='utf-8')
            rows.extend((str(f),line,before,after,rule) for rule,line,before,after in changes)
    a.log.parent.mkdir(parents=True,exist_ok=True)
    with a.log.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['file','line','before','after','rule']);w.writerows(rows)
    print(f'{len(rows)} normalization edits; idempotence verified')
if __name__=='__main__':main()
