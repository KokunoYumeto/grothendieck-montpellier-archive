from motives_suspectlib import *
whole('10_scan176',32,'mathematics: x-prime is the covector used to define a matrix coefficient, but the line puts both x and x-prime in V; compare V and V-prime in scan175:4.','x in V, x-prime in V-prime',cert='high')
whole('10_scan179',10,'mathematics: the previous paragraph uses all matrix coefficients f_(e_i,e-prime_j), but this conclusion keeps only the diagonal coefficients, which in general do not generate the coefficient algebra.',r'f_{e_i,e\prime_j}',cert='high')
whole('10_scan188',5,'mathematics: xi is defined as E_2, whose module is k[x]/x^2; the written quotient uses X^n, although n subsequently indexes powers of xi.',r'k[x]/(X^2)',cert='high')
whole('10_scan188',11,'mathematics: the previous line says the nilpotent operator has nonzero nth power and zero (n+1)st power. Its largest Jordan block therefore has size n+1, not n; the table on scan189 confirms this.','E_1 through E_(n+1), with coefficient of E_(n+1) equal to 1',cert='high')
whole('10_scan189',3,'mathematics: this repeats the off-by-one upper limit and leading index from scan188:11, contradicted by the explicit table immediately below.','Sum through n+1 and c_(n,n+1)=1',cert='high')
whole('10_scan189',20,'mathematics: substituting E_3=xi^2-1 into xi^4=2E_1+3E_3+E_5 gives E_5=xi^4-3xi^2+1, whereas the printed constant is 5.',r'E_5=xi^4-3xi^2+1',cert='high')
whole('10_scan192',3,'mathematics: the character and bracket use exponent p, but the parenthetical assumption calls this integer n; n has not yet been introduced.','p nonzero rational integer',cert='high')
whole('10_scan193',9,'mathematics: the least integer is named n, but its nonvanishing condition uses n-prime; the subsequent weight string starts at n.','V_n nonzero',cert='high')
whole('10_scan196',7,'mathematics: multiplication of the characters lambda^n and lambda^(n-prime) adds the exponents; subtraction also contradicts scan190:18.',r'sigma_n sigma_(n-prime)=sigma_(n+n-prime)',cert='high')
whole('10_scan197',31,'mathematics: xi^n has its largest Jordan block of dimension n+1, but this line names e_(alpha,p+1) while assigning it highest weight alpha+pn. The representation index should be n+1.','e_(alpha,n+1)',cert='high')
save_suspects()
import csv
p=OUT/'reports/motives_CHECK_EVENTS.tsv'
with p.open() as f:rows=list(csv.reader(f,delimiter='\t'))
row=['10_scan189:L20','2026-12-02','GPT-6 Astra; session reasoning; ARCHIVE_READERS_2','computation or formal certificate','Using the source equalities E_1=1, E_3=xi^2-1 and xi^4=2E_1+3E_3+E_5 gives E_5=xi^4-3xi^2+1. The source constant 5 contradicts its own preceding table. Registered as suspect; no correction to the formula.']
if row not in rows:rows.append(row)
with p.open('w') as f:csv.writer(f,delimiter='\t').writerows(rows)
