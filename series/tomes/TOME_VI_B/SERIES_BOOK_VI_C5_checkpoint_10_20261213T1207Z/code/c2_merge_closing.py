from c2_diff_late import *
def edit(a,what,body,mode='after'):
 matches=list(re.finditer(r'\s+'.join([re.escape(t) for t in what.split()]),a))
 if len(matches)!=1:raise Exception((what,len(matches)))
 m=matches[0]
 return a[:m.start()]+{'before':body+'\n'+m[0],'after':m[0]+'\n'+body,'replace':body}[mode]+a[m.end():]
p32=B/'chapters/32_cocones.tex';p33=B/'chapters/33_slices.tex'
a=p32.read_text();c=p33.read_text()
d31=B/'records/C2_LATE_31';ch=B/'records/C2_LATE_CHOICES'
def join(*v):return '\n'.join((folder/(name+'.tex')).read_text().strip()for folder,name in v)
for t,w in [(r'\paragraph{The actual comparison of indices.}',join((d31,'base'),(ch,'serre'))),(r'\section{Transport and the cohomological edge}',join((ch,'trunc'),(d31,'cube'))),(r'\section{A genuine product and the mistaken degree}',join((ch,'choices'))),(r'For (2), at \(x\) form the bipartite graph',join((ch,'prefix')))]:
 a=edit(a,t,w,'before')
for t,suf in [('common class and the two private classes.','private'),('The resulting tree is contractible.','product')]:
 a=edit(a,t,join((ch,suf)))
raw=(B/'records/C2_LATE_48/CH33_ADDITIONS.tex').read_text()
x=re.split(r'^% ([A-Z][A-Z2-9-]*)[^\n]*\n',raw,flags=re.M)
blocks={k:v.strip()for k,v in zip(x[1::2],x[2::2])}
for m in re.finditer(r'^% ([A-Z][A-Z2-9-]*).*?(after|before|replace|Replace) \'([^\']+)\'',raw,re.M):
 k,mode,token=m.groups()
 if k=='TRANSPORT':token='the same vanishing for \\(M\\).'
 if k=='BOUNDARY-PRIMES':blocks[k]=blocks[k].replace('For \\(p','In positive characteristic, for \\(p')
 c=edit(c,token,blocks.pop(k),mode.lower())
for key,token,mode in [('FIBRE','is already present in the slice.','after'),('FAMILY',r'In Theorem~\ref{thm:bis34-dual}','before'),('CYCLE','When all monodromy','before'),('TABLE2',r'\section{Coverings for unrestricted spectra}','before')]:
 if key in blocks:c=edit(c,token,blocks.pop(key),mode)
assert not any(blocks.values()),blocks
v=(B/'records/C2_LATE_LIT/CITATIONS.tex').read_text()
for txt,(t,m) in zip(re.split(r'^% .*?\n',v,flags=re.M)[1:],[('degreewise classification diagram proof.','after'),('Its components are underlying','before'),('Use the lift criterion and Theorem~A.','replace'),('so Theorem~A applies.','replace')]):
 c=edit(c,t,txt.strip(),m)
assert a.count(r'\label{par:sa47-serre}')==1 and c.count('MazelGee2019Universality')>=1
p32.write_text(a);p33.write_text(c)
