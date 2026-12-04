"""Readable rendition of parallel transcription pages, retaining both old and new readings."""
from pathlib import Path
import sys,re
c,first,last=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
subs={
'longrightarrow':'→','longleftarrow':'←','rightarrow':'→','leftarrow':'←','longleftrightarrow':'↔','leftrightarrow':'↔','mapsto':'↦','Rightarrow':'⇒','Rightarrow':'⇒','lhook':'↪','hookrightarrow':'↪','hookleftarrow':'↩','circ':'ᵒ','cdot':'·','times':'×','otimes':'⊗','varprojlim':'lim','varinjlim':'colim','limits':'','rightrightarrows':'⇉','Longrightarrow':'⇒','Leftrightarrow':'⇔','varnothing':'∅','emptyset':'∅','simeq':'≃','approx':'≈','cong':'≅','quad':' ','qquad':' ','in':'∈','cap':'∩','cup':'∪','amalg':'⊔','coprod':'∐','forall':'∀','exists':'∃','subset':'⊂','geq':'≥','leq':'≤','Delta':'Δ','alpha':'α','beta':'β','varphi':'φ','phi':'φ','pi':'π','tau':'τ','eta':'η','epsilon':'ε','lambda':'λ','mu':'μ','rho':'ρ','theta':'θ','psi':'ψ','gamma':'γ','Gamma':'Γ','Omega':'Ω','omega':'ω','sigma':'σ','sim':'∼','ldots':'…','ldotp':'.','dots':'…','colon':':','textstyle':'','displaystyle':'','hline':'','newline':' ','linebreak':' ','cramped':'','joinrel':'','noindent':'','mathrm':'','mathbf':'','mathbb':'','mathcal':'','mathscr':'','operatorname':'','text':'','underline':'','uline':'','uuline':'','overline':'','handwritten':'','boxed':'','textit':'','textbf':'','small':'','rm':'','margin':'Margin','mspage':'MS','deleted':'[del]','inserted':'[ins]','unsure':'[?]','scanpage':'scan','cotefile':'cote'}
def plain(s):
    s=re.sub(r'%[^\n]*','',s)
    s=re.sub(r'\\begin\{tikzpicture\}(?:(?!\\end\{tikzpicture\}|\\node|\{\$).)*?\\end\{tikzpicture\}',' [pen stroke] ',s,flags=re.S)
    s=re.sub(r'\\(?:begin|end)\{(?:aligned|gathered|center|tikzcd|flushright|flushleft)\}(?:\[ampersand replacement=\\&[^\]]*\])?',' ',s)
    s=re.sub(r'\\draw\b(?:\[[^\]]*\])?\s*\((?:(?!\$|\\node)[^;])*;', '[stroke]',s)
    s=re.sub(r'\\([a-zA-Z]+)\b',lambda m:subs.get(m[1],m[0]),s)
    s=s.replace('\\[',' ').replace('\\]',' ').replace('\\(',' ').replace('\\)',' ').replace('$','').replace('\\,',' ').replace('\\;',' ').replace('\\!','').replace('\\&',' & ').replace('\\\\',' / ')
    return ' '.join(s.split())
for scan in range(first,last+1):
    n=f'{c}_scan{scan:03}.tex'
    p=Path('source/his_french')/c/n
    if p.exists():
        fr=plain(p.read_text())
        e=Path('source/his_english')/c/n
        print('\n',scan,'FR',fr,'\nEN', (('same text' if (en:=plain(e.read_text()))==fr else en) if e.exists() else 'absent'))
