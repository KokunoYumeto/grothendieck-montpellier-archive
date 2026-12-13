from c2_ch36 import *
import fitz
D=A/'C2_XIV'
s=[]
def addsource(k,u,f,l):
 p=Path(f)
 s.append(dict(key=k,source=u,format='PDF' if p.suffix=='.pdf' else 'supplied primary text',sha256=digest(p),byte_count=p.stat().st_size,pdf_pages=len(fitz.open(p)) if p.suffix=='.pdf' else '',pages_or_locus=l))
for k,u,f,l in [
 ('XIVEditors','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIV-07-10-10.pdf','editor','Title and editorial credits on leaves 1–2. XIV pp.1–6 with the two footnotes p.3. Postface pp.7–9, strict cube, loop condition and cancellation.'),
 ('HoveySheavesXIV','https://arxiv.org/pdf/math/9909024v1','hovey','Theorem 2.2 p.5 and Proposition 2.12 p.10. Degreewise split surjectivity.'),
 ('GrothPontoShulman2014','https://arxiv.org/pdf/1306.2072v2','GPS','Theorem 6.1 p.18 including signs, Theorem 7.1 pp.23–24.'),
 ('ChristensenFranklandXIV','https://arxiv.org/pdf/2008.03643','CF','Version 3, 17 July 2021, Proposition 6.11 pp.17–18, compatibility with two prescribed differentials.'),
 ('KrauseFlat37','https://www.math.uni-bielefeld.de/~hkrause/flatcover.pdf','krause','§1 Weak kernels immediately before Proposition 1.12, author p.6.'),
 ('TullPhasesXIV','https://arxiv.org/pdf/1801.09532v2','Tull','Remark 2.7, Definition 3.1, Lemma 3.2 p.5, Examples 3.5–3.6 p.6. The natural-automorphism and cancellation assertion is additional.')]:
 addsource(k,u,'reading/XIV/'+f+'.pdf',l)
addsource('GoerssJardine22','https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Goerss-Jardine2.pdf','input/books/gj.pdf','II, §8 and Corollary 8.6 p.126. Properness.')
for k,f,l in [
 ('Hovey1999','Hovey1999','Theorem 2.3.11 p.44, Theorem 3.6.5 and Corollary 3.6.6 p.98, Theorem 5.2.5 and proof of Lemma 5.2.6 pp.125–127. Also confirmed on PDF leaves 54,108,135–137.'),
 ('Cisinski2003','Cisinski2003','Theorem 6.11 and Proposition 6.13, pp.235–240. External Hom, fixed first variable.'),
 ('LurieHA2017','LurieHA','Propositions 1.3.4.24–25 p.119. Combinatorial hypothesis.'),
 ('Hatcher2002','C2_Hatcher2002','Theorems 4.5 p.346 and 4.41 p.376, Examples 4.44–45 pp.377–378, Propositions 4.64–66 pp.407–408.')]:
 p='input/B/library/'+f+'/'+f+'.txt'
 addsource(k,p[8:],p,l)
write(D/'SOURCE_RECEIPTS.tsv',s)
