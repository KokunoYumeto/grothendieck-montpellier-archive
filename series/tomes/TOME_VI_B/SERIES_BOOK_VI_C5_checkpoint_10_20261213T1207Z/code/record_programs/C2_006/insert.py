"""Run from workspace. Changes chapters and new citations only on --apply."""
from pathlib import Path
from base import *
import sys
d=here.parents[1]
chap=d/'chapters'
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode, 27 November 2026'
def snippet(*names):
 s='\n\n'.join((here/(n+'.tex')).read_text().strip() for n in names)
 s=re.sub(r'ChatGPT Pro\s+mode, SA32,\s+agent c,\s+C4-M\d+', 'ChatGPT Pro mode, 27 November 2026',s)
 assert 'SA32' not in s
 return s
files={}
def edit(f,a,b,before=False,after=False):
 p=chap/(f+'.tex')
 t=files.get(p,p.read_text())
 new=(a+'\n' if after else '')+b+('\n'+a if before else '')
 if new in t:return
 assert t.count(a)==1,(p,a,t.count(a))
 files[p]=t.replace(a,new)
w='weak_localizers'
edit(w,r'\section{When the localization collapses}',snippet('minimum','components')+'\n',before=True)
edit(w,r'\section{Products and the left extension}',snippet('bounds','empty','model')+'\n',before=True)
edit(w,r'\paragraph{A direct check of the triangles.}',snippet('constant')+'\n',before=True)
edit('36_lifting','For the further question on XIII, pp.~55--56, one must specify',snippet('endpoints')+'\n',before=True)
edit('total_action_criterion','at Montpellier 157-1, scans 179--180.',snippet('collage'),after=True)
edit('weights_excision',r'The category \(V=(b\leftarrow a\to c)\) has initial object \(a\)',snippet('fork'),before=True)
edit('strict_retractions','preserve colimits by adjunction with discrete categories.',r'''For the finite presentation argument in categories see Kelly
\cite[\S2.9, pp.~8--9]{Kelly1982Finite}. Here all arrows
and their composition table give such a presentation.''',after=True)
edit('paths','whose components agree at the joint.',r'''Thus the amalgam in VII, ms.~77 (scan~338) must be a point,
as on scan~307. Identifying both pairs of endpoints of two
one-edge intervals gives two objects instead of three.
Numbering from zero, the joint has index \(n\) for a first
word of length \(n\). The top right of the square on scan~340
must have type \(\tau\tau'\).''',after=True)
edit('paths','ordinary localization universal property, natural in relative functors.',r'''ordinary localization universal property, natural in relative
functors \cite[Chapter~I, 1.1--2, pp.~6--7]{GabrielZisman1967}.''')
edit('paths','one, and sign-preserving monotone maps. A reduced target makes',r'''one, and sign-preserving monotone maps. This is the ordinary
indexing category of Dwyer and Kan
\cite[\S4.1, p.~22]{DwyerKan1980Calculating}. For their
composition of adjacent columns see also \S2.1, p.~19.
The identification concerns types alone, independently of
the marking of vertical arrows. A reduced target makes''')
edit('reachability','Giraud. One records an object and a base arrow along which it is',r'''Giraud. In his replacement one evaluates cartesian sections
over the slice at the identity
\cite[Proposition~5.6 and Lemma~5.7, pp.~70--71]{Giraud1964}.
For the qualification on strict base change see his
Remark~5.12, pp.~74--75. In another construction one
records an object and a base arrow along which it is''')
edit('reachability',r'Take two objects \(0,1\), two arrows \(f,g:0\to1\) and no',r'''The parallel-arrow example was checked by
'''+ai+r'''.
The identity fibration over the base below has terminal
fibres, hence identical parallel restrictions.
Take two objects \(0,1\), two arrows \(f,g:0\to1\) and no''')
edit('endpoint_supplements','To count, index the six minimal and six maximal elements of',r'''The enumeration by image size below also appears in the
work of '''+ai+r'''.
Here is a matrix verification of the total.''',before=True)
bib=d/'TOME_references.bib'
b=bib.read_text()
e=(here/'extra.bib').read_text()
if e not in b:
 for k in re.findall(r'@\w+\{([^,]+),',e):assert '{'+k+',' not in b
 files[bib]=b.rstrip()+'\n\n'+e
for p,t in files.items():
 print(p.name,len(t)-len(p.read_text()))
assert __debug__
if __name__=='__main__' and '--apply' in sys.argv:
 for p,t in files.items():p.write_text(t)
 print('TeX and bibliography applied')
