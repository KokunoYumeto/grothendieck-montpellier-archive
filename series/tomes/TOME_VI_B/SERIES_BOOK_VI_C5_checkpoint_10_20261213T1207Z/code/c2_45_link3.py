from c2_ch36 import *
p=B/'chapters/45_descent.tex';s=p.read_text()
for n,label in [(307,'cor:xvi-absolute-eight'),(309,'par:xvi-arrows'),(320,'par:xvi-finer')]:
 key='E:SA32:C-SA32-300'+str(n)
 x=next(m for m in read(Path('input/B/index/LIBRARY.tsv')) if m['eid']==key)
 pos=s.index(r'\label{'+label+'}')+len(label)+8
 if n==307:
  pos=s.index(r'\end{corollary}',pos)+len(r'\end{corollary}')
 link=r'\resultslibrary{'+x['library_number']+'}{'+x['url'].split('results-library/')[-1].replace('#',r'\#')+'}'
 assert link not in s
 s=s[:pos]+'\n'+link+s[pos:]
p.write_text(s)
