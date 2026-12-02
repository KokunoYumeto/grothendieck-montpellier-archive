import csv
from pathlib import Path
r=Path('/workspace/scratch/11746215f628');p=r/'final_work/reports/motives_SUSPECT_READINGS.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
def add(pg,n,needle,why,reading,kind='transcription misreading or slip of the pen; scan needed',cert='medium'):
 s=(r/'archive_work/french/13'/f'{pg}.tex').read_text().splitlines()[n-1]
 assert needle in s,(pg,n,needle)
 row=[pg,str(n),needle,why,reading,kind,cert]
 if row not in rows:rows.append(row)
add('13_scan005',11,r'$\mathbb{Q}(1)$ est de bidegré $(1,1)$','mathematics: line 7 and scan007 use Q(-1) for the Tate object of bidegree (1,1); this sign changes without explanation.',r'$\mathbb{Q}(-1)$ est de bidegré $(1,1)$')
add('13_scan009',18,r'F(W)\times_{\unsure{S|s}}\overline{S}','mathematics: the functor has input V and preceding value F(V); W is not introduced. The universal cover immediately before is written S-tilde.',r'F(V)\times_{\unsure{S|s}}\widetilde{S}',cert='high')
add('13_scan023',5,"connexion intégrable un foncteur fibre",'language: the noun phrase has no preposition joining the connection to the fiber functor.',"connexion intégrable sur un foncteur fibre",cert='high')
add('13_scan028',18,r'H''=Q\overset{H\'}{\times}H' if False else r"H''=Q\overset{H'}{\times}H",'mathematics: Q is the torsor under H-prime and the displayed adjoint group is ad(H-prime); the final H has no matching definition here.',r"H''=Q\overset{H'}{\times}H'")
add('13_scan028',32,r"\relbar G'",'mathematics: these two grading cocharacters act on the bigraded fiber functor whose automorphism group was denoted G-double-prime; the following page likewise uses G-double-prime.',r"\relbar G''")
for n in [2,12]:add('13_scan029',n,r'T_D\otimes_{\mathbb Q}','mathematics: the Q-valued realization is denoted T_B on this page and the preceding pages; T_D is not defined.',r'T_B\otimes_{\mathbb Q}',cert='high')
add('13_scan034',35,r'\{\,x\in V\}\mid','mathematics: the set-builder closes before the membership condition, then closes a second time at the end.',r'\{\,x\in V\mid',cert='high')
add('13_scan035',2,r'$a\in V\cap T\'(\unsure{V|W})$' if False else r"$a\in V\cap T'(\unsure{V|W})$",'mathematics: the point is immediately called x in its stabilizer and in the orbit s.x; a is otherwise unused.',r"$x\in V\cap T'(\unsure{V|W})$")
add('13_scan035',4,r'S_K=\overline{\varphi(R_K)}','mathematics: the following map is named p, and the preceding trial names including phi are deleted.',r'S_K=\overline{p(R_K)}')
add('13_scan037',57,r'\nu_2^{\mathbb C}','mathematics: the pair of Hodge cocharacters is i_1,i_2 throughout the surrounding discussion; nu_2 is not introduced.',r'i_2^{\mathbb C}',cert='high')
with p.open('w') as f:csv.writer(f,delimiter='\t').writerows(rows)
