from c2_ch36 import *
t=B/'TOME.tex';q=t.read_text();assert '39_bounded'not in q
f=B/'chapters/39_bounded.tex';f.write_text(Path('tmp/39.tex').read_text())
j=r'\input{chapters/38_cells}'
assert q.count(j)==1
t.write_text(q.replace(j,j+'\n'+r'\input{chapters/39_bounded}'))
ref=B/'TOME_references.bib'
with ref.open('a')as fo:
 for folder,short in [('C2_XV_SIZE','modules.bib'),('C2_XV39','extra.bib')]:
  fo.write('\n'+(A/folder/short).read_text()+'\n')
passages=read(B/'HIS_PASSAGES.tsv')
passages.append(dict(id='xv-idempotent',cote='157-4',page_file='157-4_scan181.tex',first_line=7,last_line=7,why='XV p.55. After working out the projector obstruction he inserts the bounded closure hypothesis and gives its effect on the good stages.',commentary=r'''The set of good indices inherits the required suprema. Its image in the subobject lattice need only be cofinal. We can therefore use (5.1) directly in the last step. The issue with applying (5.3) to that image is precisely the failure of closedness in the preceding example.'''))
write(B/'HIS_PASSAGES.tsv',passages)
