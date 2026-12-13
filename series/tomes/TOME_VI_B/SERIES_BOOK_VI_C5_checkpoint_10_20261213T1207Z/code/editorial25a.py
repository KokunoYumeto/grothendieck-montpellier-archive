from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'












A=B/'records/independent_averaging23';U=B/'records/independent_average_supplement25';R=B/'records/independent_reachability23';V=B/'records/averaging24';Y=B/'records/reachability24'
val=json.loads((Y/'PRODUCTION.json').read_text())
assert all(sha(B/(k+'.pdf'))==x['pdf_sha256'] for k,x in val['after'].items())
def add(s,t):
 p=B/s
 if t.strip() not in p.read_text():
  with p.open('a') as f:f.write('\n\n'+t.strip()+'\n')
def absorb(k,s):
 data=(s/k).read_text();data=re.sub(r'(?m)^(#+) ',r'##\1 ',data)
 add(k,'## Section '+str({A:'1.25',R:'4.36',U:'1.25, additional derivations'}[s])+'\n\n'+data)
for s in (A,U,R):absorb('DECISIVE_STEPS.md',s)
absorb('NOTATION.md',R)
ev=rows(B/'CHECK_EVENTS.tsv')
new=rows(U/'CHECK_EVENTS.tsv');assert len(new)==29
orig={d['label']:d['eid'] for d in json.loads((V/'statements.json').read_text())}
seen={x['statement_id'] for x in new}
assert len(seen)==9
ev=[x for x in ev if not(x['who']==BASE+'supplement25' and x['statement_id'] in seen and x['type']=='independent re-proof') and not(x['statement_id']=='prop:s25-triangle-bounds' and x['who']==BASE+'supplement25 and root')]
assert len(ev)==2557,len(ev)
for x in new:
 x['original_statement_id']=orig[x['statement_id']]
 x['outcome']+=' See records/independent_average_supplement25/ for this record and its associated tests.'
 ev.append(x)

def extra(lab,key,t,reason):
 ev.append(dict(statement_id=lab,date=NOW,who=WHO,type=t,outcome=reason,original_statement_id=key))
extra('prop:s25-triangle-bounds','E:FREX:C.14','targeted proof check','My independent determination of both leading bounds after the tree argument, recorded in records/averaging24/ROOT_TRIANGLE_BEFORE.md. The asymptotic refinement is due to the second derivation and was rechecked after exposure.')
extra('prop:s25-triangle-bounds','E:FREX:C.14','computation or formal certificate','Over 303 primes below 2000 using the binary recursive construction, all 909 marginals are correct and all 303 shifted controls fail. The 46 determinantal checks are in records/averaging24/triangle_support.json.')
extra('lem:reach23-ball','lem:reach23-ball','targeted proof check','Targeted inspection of Theorem 4, p.126, attachment degree countertest and the exposed faces of the moment body. See records/reachability24/MOMENTS.md.')
save(B/'CHECK_EVENTS.tsv',ev)
add('DECISIVE_STEPS.md',(V/'COMPARISON.md').read_text().split('## Size of a triangle witness')[-1].split('The local searches')[0].strip())
add('NOTATION.md',r"""## Smooth coinvariants and ordered cocycles

The earlier identifiers A, C, C4 and G below are those of the attributed texts. For individual recovered sources see records/independent_averaging23/receipt_all.tsv.

- The directed system is indexed by inclusions of strong stages, with pointwise stabilizer \(G_P\). Group actions on modules are on the left. The notation \(gG_P\) means that the representative may be multiplied by \(G_P\) on the right. The smooth quotient is \(N_G\).
- The norm of a signed coefficient vector is its full \(\ell^1\) norm. A compatible probability acts on continuous real functions and a signed measure on a discrete set has finite support. The operators \(T_i\) are left derived colimits, with characters acting contravariantly and the original order of the string retained.
- A primitive \(b\) has \(db=c\), with alternating faces starting at the zeroth face. On an ordered triangle of value one the coordinate convention for the tree is \((b_{01},-b_{02},b_{12})\), summing to one. In the original construction \(z=b_{02}=b_{01}+b_{12}-1\). Only weights are reduced modulo the prime. Primes in the spectrum denote ideals in \(\mathbb Z\).
- The bar construction for a locally zero diagram is relative to the zero action. The quotient by the kernel of eventual vanishing is the diagram with injective transitions.

| Earlier designation | Printed label | Number |
|---|---|---|
"""+'\n'.join('| '+x['eid']+' | '+x['label']+' | 1.'+str(next(d['n'] for d in json.loads((V/'statements.json').read_text()) if d['label']==x['label']))+' |' for x in rows(A/'receipt_all.tsv'))+'\n| C.14 support estimates | prop:s25-triangle-bounds | 1.259 |')
add('TOME_PLAN.md',"""## Chapters 1 and 4, 10 December 2026

Theorems and supporting statements 1.244–1.277 treat compact and signed averaging, character duality, ordered cocycles, the exactness locus and transfer of totality. The two branches of the field proof, the three-edge constructions and both proofs of transfer are printed together. Torsors, Kan labels and cuts follow in the plan. Statements 4.193–4.216 treat the reachability order and its bounded intervals, descent to that order, the distinction between one sequence and every sequence, and the comparison in categorical homotopy and in spaces. Five flags concern scans of 157-2. Neither chapter is closed.""")

add('REFEREE.md',"""## Smooth averages and cofinal sequences

The individual records for Section 1.25 are in records/averaging24/COMPARISON.md and its three named directories. The printed statements distinguish known comparisons from new arguments. The numerically stronger support bound has two separate dated derivations, one after the initial binary tree construction. No additional original row has been assigned to it.

For Section 4.36 the exact proof ranges, primary locators, former statuses and assumptions appear in records/independent_reachability23. The independent reconstruction in records/independent_loc_blind24 needed a correction after comparison, as its CORRECTION.md explains. The corrected step has its own check. Only the corrected argument is used. The geometry in Lemma 4.196 is evaluated separately in records/reachability24/MOMENTS.md. Earlier strata checks and the primary comparison do not constitute human review.""")
add('OPEN_DECISIONS.md',"""## Reviews of the coefficient and type arguments

The three indexing discrepancies concerning the source and locator of A.7, A.8 and the prime profile are resolved by the matched proofs and crosswalk in records/averaging24. None changes the two already open questions. Entries at the same manuscript locus can have distinct status, for example the universal assertion B-04165 and its corrected use at B-04175. The new flags about five particular readings of 157-2 remain for the editors. No transcription was changed. The source-based decisions at these loci are in records/independent_reachability23/comparison.tsv.""")
add('records/HOW_THE_RUN_WORKED.md',"""## Coinvariants and path comparisons

code/collect25b.py records the comparison runs. code/averaging25.py and code/reachability25.py are one-time admission scripts with explicit starting-state checks. code/editorial25a.py adds the decision records after the combined build. code/render25a.py checks both sets of 311 distinct destinations and 287 integration marks, then renders the pages listed in records/reachability24/PRODUCTION.json. The two resulting PDFs each have a 41-page inspection sample. Later builds have their own validation.""")
print(len(ev))

