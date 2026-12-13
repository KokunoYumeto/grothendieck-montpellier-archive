from c2_ch36 import *
t=B/'TOME.tex';q=t.read_text();assert '40_mono'not in q
f=B/'chapters/40_mono.tex';f.write_text((A/'C2_XV40/assembled.tex').read_text())
j=r'\input{chapters/39_bounded}'
assert q.count(j)==1
t.write_text(q.replace(j,j+'\n'+r'\input{chapters/40_mono}'))
ref=B/'TOME_references.bib'
s=ref.read_text().replace('Remark4.22.4, Tag05PW, read 10 December2026','Remark 4.22.4, Tag 05PW, read 10 December 2026')
for folder,short in [('XV_MONO','mono.bib'),('XV40_GRAPH','variants.bib'),('XV40_LATE','extra.bib'),('XV40','extra.bib')]:
 extra=src(folder,short)
 if folder=='XV_MONO':extra=extra.replace('Tag 00WJ}, year={2026}','Tag 00WJ}, year={accessed 11 December 2026}').replace('Tag 05NU}, year={2026}','Tag 05NU}, year={accessed 11 December 2026}')
 for k in re.findall(r'@\w+\{([^,]+),',extra):assert '{'+k+','not in s,k
 s+='\n'+extra+'\n'
ref.write_text(s)
passages=read(B/'HIS_PASSAGES.tsv')
passages.append(dict(id='xv-remaining',cote='157-4',page_file='157-4_scan210.tex',first_line=3,last_line=5,why='XV p.84. Grothendieck retains the last inference and marks the gap in the margin.',commentary=r'''The identity at the limit is in the class. To infer cofinality one must first bound both ends at each stage. In this second application the target is the entire object. Even in sets this invalidates the inference.'''))
write(B/'HIS_PASSAGES.tsv',passages)
