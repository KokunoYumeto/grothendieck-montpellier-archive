from c2_ch36 import *
p=B/'chapters/36_lifting.tex'
t=p.read_text();mark=r'\section{Open questions on the lifting tests}'
assert t.count(mark)==1 and 'DerXVIIISup' not in t
p.write_text(t.replace(mark,src('XIII_SUP','later.tex')+'\n\n'+mark))
with (B/'TOME_references.bib').open('a')as f:print('\n'+src('XIII_SUP','later.bib').split('@misc{Stacks0G8P')[0],file=f)
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 f=B/(stem+'.aux')
 with f.open('a')as g:print('\n'+r'\citation{DerXVIIISup}',file=g)
