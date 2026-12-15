"""Typeset explicit mathematical symbols in newly written review prose."""
import re

MATH = re.compile(
    r"(\\\(.*?\\\)|\\\[.*?\\\]|\$\$.*?\$\$|\$[^$\n]*\$|"
    r"`[^`\n]+`|https?://[^\s)]+|"
    r"R\. W\. Gilmer|B\. Olberding|W\. Heinzer|K\. A\. Loper|M\. Toeniskoetter)",
    re.S)

def outside(text, operation):
    parts=MATH.split(text)
    return "".join(part if i%2 else operation(part) for i,part in enumerate(parts))

def math_prose(text):
    pairs=[
      ("B[1/(xy)]=k(x,y)",r"\(B[1/(xy)]=k(x,y)\)"),
      ("R[1/d]=Frac(R)",r"\(R[1/d]=\operatorname{Frac}(R)\)"),
      ("B=intersection(k+m_ab)",r"\(B=\bigcap_{\substack{a,b>0\\(a,b)=1}}(k+\mathfrak m_{a,b})\)"),
      ("H1(Z,Lambda)=sections(T,Lambda)/Lambda",r"\(H^1(Z,\underline\Lambda)=\Gamma(T,\underline\Lambda)/\Lambda\)"),
      ("pi1(X)=1",r"\(\pi_1^{\mathrm{et}}(X)=1\)"),
      ("pi1(X)",r"\(\pi_1^{\mathrm{et}}(X)\)"),
      ("pi1(Z)",r"\(\pi_1^{\mathrm{et}}(Z)\)"),
      ("pi1 conclusion",r"\(\pi_1\) conclusion"),
      ("a,a^-1,b,b^-1",r"\(a,a^{-1},b,b^{-1}\)"),
      ("a,b",r"\(a,b\)"),
      ("d=ab",r"\(d=ab\)"),
      ("ab=d",r"\(ab=d\)"),
      ("N→R",r"\(N\to R\)"),
      ("k(x,y)",r"\(k(x,y)\)"),
      ("Frac(R)",r"\(\operatorname{Frac}(R)\)"),
      ("I A_h",r"\(IA_h\)"),
      ("A_h",r"\(A_h\)"),
      ("n=0 through64",r"\(n=0,\ldots,64\)"),
      ("r<s",r"\(r<s\)"),
      ("not only a and b",r"not only \(a\) and \(b\)"),
      ("separating a and b",r"separating \(a\) and \(b\)"),
      ("and a,b",r"and \(a,b\)"),
      ("pi-finite",r"\(\pi\)-finite"),
      ("Zhat",r"\(\widehat{\mathbf Z}\)"),
      ("Lambda",r"\(\Lambda\)"),
      ("H0",r"\(H_0\)"),
      ("H1",r"\(H^1\)"),
      ("dimension2",r"dimension \(2\)"),
      ("b''",r"\(b''\)"),
      ("b'",r"\(b'\)"),
      ("generator to 1",r"generator to \(1\)"),
      ("or to 1 for a marked part",r"or to \(1\) for a marked part"),
      ("respectively 0 or 1",r"respectively \(0\) or \(1\)"),
      ("their sum is 1",r"their sum is \(1\)"),
    ]
    for old,new in pairs:
        text=outside(text,lambda p,o=old,n=new:p.replace(o,n))
    # Capital A can be an English indefinite article; replace only explicit
    # mathematical contexts. Other capital initials preserve human names.
    text=outside(text,lambda p:re.sub(
       r"\b(ring|domain|when|over|on|of|to|from|with|in|for) A\b",
       lambda m:m[1]+r" \(A\)",p))
    def caps(part):
        def replace(m):
            before=part[:m.start()]
            after=part[m.end():]
            if after.startswith(":"):
                return m[0]
            if re.search(r"\b(?:Theorem|Lemma|Proposition|Corollary|packet|Statement|Henselian|main[- ])\s*$",before):
                return m[0]
            return r"\("+m[0]+r"\)"
        return re.sub(r"\b[BEFIKNPRSTXYZ]\b",replace,part)
    text=outside(text,caps)
    text=outside(text,lambda p:re.sub(r"(?<![\w'’])[bcdhknqrstuwxyz](?![\w'’])",lambda m:r"\("+m[0]+r"\)",p))
    return text

PROSE_COLUMNS={
 "checked_scope","proof_basis","human_sources","credited_to","version_note",
 "exposure_boundary","admission_state","checked_statement_relation",
 "proof_verification_boundary"
}

def format_rows(rows):
    return [{k:math_prose(v) if k in PROSE_COLUMNS and isinstance(v,str) else v
             for k,v in row.items()} for row in rows]
