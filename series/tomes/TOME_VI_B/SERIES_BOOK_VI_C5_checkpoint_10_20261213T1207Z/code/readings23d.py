from pathlib import Path
import csv
B=Path(__file__).resolve().parents[1];P=B/'LITERATURE.tsv'
def rows(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
lit=rows(P);t={x['key']:x for x in lit}
def cite(key,loc,record,tier='a'):
 if key not in t:return
 x=t[key]
 if x['access_tier']=='not newly assessed':x['access_tier']=tier
 if record not in x['reading_record']:x['reading_record']=record+'; '+x['reading_record']
 if x['scope'].startswith('Metadata registration only'):x['scope']=loc
 elif loc not in x['scope']:x['scope']+=' '+loc
for row in rows(B/'records/independent_frex22/literature.tsv'):
 cite(row['bibkey'],row['locator']+'. '+row['comparison'],'records/independent_frex22/literature.tsv','a' if row['kind']=='human' else 'AI comparison only')
for k,l in {'CampionYeAEC22':'Theorem 3.6 and Corollary 3.7, pp. 6–7.','CampionYeCyclic22':'Corollaries 1.13, 1.14 and 2.8, pp. 4–5.','EvansTwoGraphs22':'Corollary 7.2, p. 11.','GoerssJardine22':'Corollary III.2.7, p. 153.'}.items():cite(k,l,'records/independent_cocycle22/audit_sources.tsv')
cite('GrothendieckPredimension23','Montpellier 157-1, scans 140–141, 174–177 and 190–192. Transcriptions; comparisons to filtered presentations only.','records/frex23/inputs.tsv')
for x in rows(B/'records/independent_frexB23/literature.tsv'):
 if x['key']!='background' and x['state']=='verified':cite(x['key'],x['locator']+'. '+x['comparison'],'records/independent_frexB23/literature.tsv','a' if x['kind']=='human' else 'AI comparison only')
for k,l in {'AdamekReiterman1976':'Section II.3, p. 100. The biconditional is false.','AKR1981Action':'A.2, A.4, C.1–2, pp. 368–370 and 384–389; the specific target of A.4 is reference [1], not [3].','Lurie2009HigherTopos':'Proposition 5.5.6.18, p. 497 of the 9 April 2017 PDF.'}.items():cite(k,l,'records/asph23/COMPARISON.md')
for k,l in {'BoydVandenbergheCC':'§2.5.1, pp. 46–48, positive distance case.','GoemansMatchingCC':'Hall, Theorem 1.5, p. 6.'}.items():cite(k,l,'records/independent_convex23/source_hashes.tsv')
for k,l in {'Mnev2024Circular':'Theorem 1, p. 3; comparison with a simplicial realization only.','Stacks002P':'Lemma 4.14.12, coequalizer presentation.','Stacks00DB':'Lemma 10.8.8, directed systems.','Stacks01D7':'Lemma 15.55.1, injectivity and divisibility.'}.items():cite(k,l,'records/independent_coefficient23/NOTES.md; records/coefficient23/PRIMARY_TAGS.txt')
with P.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(lit[0]),delimiter='\t',lineterminator='\n')
 w.writeheader();w.writerows(lit)
print(len(lit))

