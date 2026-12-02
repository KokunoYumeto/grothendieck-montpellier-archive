from motives_reviewlib import *
fix('10_scan134:9',(r'general\handwritten{s} and clever\handwritten{s}',r'general\handwritten{} and clever\handwritten{}'))
fix('10_scan150:52',(r'\unsure{ferme|for|on}',r'\unsure{closed|for|on}'))
fix('10_scan153:19',(r'\unsure{linear|bien.}',r'\unsure{linear|well.}'))
fix('10_scan155:3',(r'\unsure{quel}',r'\unsure{arbi}'))
save()
from motives_suspectlib import *
whole('10_scan143',27,'mathematics: the tensor product is defined for M and M-prime, but the right side changes these to M_1 and M-prime_2 without defining either indexed object.','M and M-prime without the subscripts',cert='high')
whole('10_scan144',13,'mathematics: restriction after induction is not in general a direct sum of index-many copies of the original representation. For C3 inside S3 a nontrivial character restricts back as chi plus its inverse, not two copies of chi.','A Mackey-decomposition statement; an additional hypothesis is needed',cert='high',kind='probable slip of the pen or omitted hypothesis')
whole('10_scan145',35,'mathematics: the intervals defining the block permutation must all have length q. The written upper endpoint i(q+1) gives length i, instead of q.',r']iq,(i+1)q]',cert='high')
whole('10_scan145',37,'mathematics: the same block-interval endpoint error occurs after applying the permutation sigma.',r']sigma(i)q,(sigma(i)+1)q]',cert='high')
whole('10_scan146',4,'mathematics: the tensor power of M on the right has exponent m, but the other terms and the target category use n; m has not been introduced in this formula.',r'T^n(M) in place of T^m(M)',cert='high')
whole('10_scan147',40,'mathematics: this repeats the erroneous restriction-induction identity of scan144:13.','Mackey decomposition or extra hypotheses',cert='high',kind='probable slip of the pen or omitted hypothesis')
whole('10_scan147',41,'mathematics: induction after restriction also is not multiplication by the subgroup index in the representation ring. With the trivial subgroup of C2, the trivial representation is sent to the regular representation, not twice the trivial representation.','Tensor product with the permutation representation on G-prime/G',cert='high',kind='probable slip of the pen or omitted hypothesis')
whole('10_scan148',27,'mathematics: restriction along u_(p,p) lands in the representation ring of S_p times S_p, whereas alpha beta is in that of S_p. A subsequent diagonal restriction is needed, as explicitly written on scan150:15.','Compose u_(p,p) with the diagonal S_p→S_p times S_p',cert='high')
whole('10_scan150',28,'mathematics: the sum expands T(alpha+beta), but both factors on the right depend on alpha; scan148:46 has beta in the second factor.',r'T^q(beta) in place of T^q(alpha)',cert='high')
whole('10_scan152',8,'mathematics: the lemma for arbitrary given C^n already fails for n=2 and one variable with C^2=X^2: if alpha_i=a_i X and sum a_i=0, then the second elementary symmetric function is -sum a_i^2 X^2/2, which cannot equal X^2.','A formulation allowing virtual factors, rather than only a finite list of actual integral linear forms',cert='high',kind='probable slip of the pen or missing qualification')
whole('10_scan154',24,'mathematics: lambda(x^i)=1-x^i t contradicts the formula lambda(chi)=1+chi t on the immediately following line, since each x^i is a character.',r'lambda(x^i)=1+x^i t',cert='high')
whole('10_scan154',31,'mathematics: vanishing for i>0 contradicts the explicitly nonzero first Chern class at i=1 immediately above.',r'i>1',cert='high')
save_suspects()
import csv
p=OUT/'reports/motives_CHECK_EVENTS.tsv'
with p.open() as f:rows=list(csv.reader(f,delimiter='\t'))
for ident,outcome in [('10_scan144:L13','For C3⊂S3, conjugation by a transposition inverts C3. Restriction of Ind(chi) is chi⊕chi^(-1), rather than chi⊕chi for a nontrivial complex character. Source identity is false without extra hypotheses.'),('10_scan147:L41','For {1}⊂C2 over C, induction of the restriction of the trivial C2-representation is the regular representation. At the nonidentity element its character is 0, whereas twice the trivial character is 2.'),('10_scan152:L8','For integral alpha_i=a_i X with sum a_i=0, sigma_2(alpha_i)=((sum a_i)^2-sum a_i^2)X^2/2=-sum a_i^2 X^2/2. This cannot equal the permitted target C^2=X^2. Source retained; qualification flagged.')]:
 row=[ident,'2026-12-02','GPT-6 Astra; session reasoning; ARCHIVE_READERS_2','computation or formal certificate',outcome]
 if row not in rows:rows.append(row)
with p.open('w') as f:csv.writer(f,delimiter='\t').writerows(rows)
