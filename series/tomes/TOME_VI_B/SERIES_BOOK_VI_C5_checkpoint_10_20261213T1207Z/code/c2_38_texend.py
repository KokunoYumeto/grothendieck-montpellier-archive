from c2_ch36 import *
import fitz,hashlib
d=A/'C2_XV'
p=B/'chapters/38_cells.tex'
z=src('XV','recognition.tex').replace('and only the indicated factorization',r'''since the reverse inclusion follows by comparing the two
weak changes of a member of \(L\) along any weak arrow
under its source. Only the indicated factorization''').replace('distinction', 'distinction')
z=z.replace(r'Here each arrow must be exhibited',r'The proof of the theorem uses each arrow exhibited')
z=z.replace('nor does it extract','nor does it extract').replace('The proof of the theorem uses each arrow exhibited as a single filtered','The theorem uses a presentation of each arrow as a single filtered')
z+='\n\n'+src('XV','final-selection.tex')
assert 'sec:xv-retracts'not in p.read_text()
add('chapters/38_cells.tex',z)
add('TOME_references.bib',src('XV','selection.bib')+'\n'+r'@incollection{SGA4IIXV,'+src('XV_MONO','mono.bib').split('@incollection{SGA4IIXV,')[1].split('\n@')[0])
receipts=read(d/'SOURCE_RECEIPTS.tsv')
for t,u,k,loc in [('mather','https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C2DBBCFFF157FF6F7060838D4666D154/S0008414X00020071a.pdf/pullbacks_in_homotopy_theory.pdf','MatherXIV','§1 p.225, Lemma 12 pp.231–233, supplied homotopies and comparison by iterated pullback.'),('rr','https://arxiv.org/pdf/1403.3042','RaptisRosickyXV','Version 2. §2 pp.3–4, Example 2.1, Pseudopullback Theorem, replacement criterion before Proposition 2.2 and statement, Example 2.3.'),('ros','https://arxiv.org/pdf/0708.2185','RosickyCombXV','Version 1. Theorems 4.1–2 pp.10–11, combinatorial scope and solution sets at the cofibration generators.'),('jt','https://arxiv.org/pdf/math/0607820','JoyalTierneyBis35','Version 2, Definition 7.7 and Proposition 7.8, pp.36–37. Use ts=1_A as in the diagram. Two weak factorization systems and two out of three.')]:
 f=Path('reading/XV/'+t+'.pdf')
 receipts.append(dict(key=k,source=u,format='PDF',sha256=hashlib.sha256(f.read_bytes()).hexdigest(),byte_count=f.stat().st_size,pdf_pages=len(fitz.open(f)),pages_or_locus=loc))
write(d/'SOURCE_RECEIPTS.tsv',receipts)
ps=tables('HIS_PASSAGES')[0]
ps.append(dict(id='xv-generators',cote='157-4',page_file='157-4_scan169.tex',first_line=4,last_line=18,why='XV p.43. He singles out the need for a small generating set after the first pair is fixed. The printed question in both languages starts at the marginal bracket and ends before section 5.',commentary=r'''Here \(C_0\) is our \(I\), and \(TC_0\) is our \(J\). What turns a solution of one square into a set of generators is the possibility of factoring every square from \(I\) to a weak arrow through a member of a fixed set of weak arrows.'''))
write(B/'HIS_PASSAGES.tsv',ps)
print([(i+1,m[3])for i,m in enumerate(numbered(p.read_text()))])
