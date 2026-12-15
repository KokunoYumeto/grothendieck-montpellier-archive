"""From the project workspace, run python -B b/records/C2_LATE_CHOICES/register.py. Exports are read only."""
import csv,re,hashlib,sys
from pathlib import Path
from datetime import datetime,timezone
out=Path(__file__).resolve().parent
now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B'
worker=credit+', texruntime (project attribution)'
old='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B'
sha=lambda t:hashlib.sha256(t.encode('utf8')).hexdigest()
def write(name,col,rows):
 with (out/(name+'.tsv')).open('w',encoding='utf8') as f:
  for row in [col,*rows]:
   assert len(row)==len(col) and all('\t' not in a and '\n' not in a for a in row), row
   print(*row,file=f,sep='\t')
def header(name):return Path('b/'+name+'.tsv').open().readline().rstrip('\n').split('\t')
def tab(name):return list(csv.DictReader(open(name),delimiter='\t'))
def load(pat):return next(Path('input/new/txt').glob(pat)).read_text().splitlines()
ds=[(load(a),load(b)) for a,b in [('06*tex.txt','03*tex.txt'),('05*INV*','04*INV*'),('04*CHECK*','02*CHECK*'),('03*PROV*','01*PROV*'),('07*trav*','05*trav*')]]
def find(t,k):
 return [(i,l) for i,l in enumerate(t,1) if k in l]
def fields(l):return l.split('\xa0'*8)
checks={
2953:('XII, Definition 2(c), ms.110, and corollary on ms.168–169. Pursuing Stacks §48, arXiv p.132.',
       'I tested an arbitrary weak comparison under the fixed domain by pushout. The earlier fork on ms.99–100 has different data. Printed p.114 expands the initials and corrects the pages. The inverse image formula in §48 is a parallel, with no paragraph specified by the manuscript.'),
2965:('XII, ms.172 and 178, scans 222 and 228, printed pp.116,119. Hatcher 3.2, 3.15–16 and 4.32.',
       'The masculine singular qualifies the original statement. I checked the wedge inclusion from degree three onwards. The product cell has zero boundary but essential attaching class by the cup product. Coinduced coefficients recover degree two on the covers.'),
2967:('XII, ms.171–172, scans 221–222, printed pp.115–116.',
       'The crossed clause refers back to the surviving list. Sections on a transitive coset set detect a proper image. Extending the identity torsor up to conjugation detects a kernel. This needs only surjectivity of pullback on constant group torsors.'),
2968:('XII, ms.173–175, scans 223–225, printed pp.116–117, notes 113–114.',
       'I checked the two remarks separately. The section gives a path from the transported point to the marked one, with the composition triangle as coherence. Neither the faded digits nor a putative perfect projection are needed.'),
2969:('XII, ms.171–172, 176,178, scans 221–222,226,228.',
       'I traced the reminder to the groupoid test and the following loop components. Translation by the reversed loop supplies a homotopy inverse. The English phrase concerns the available methods and supplies no bibliographic reference.'),
2972:('XII, ms.187–201, scans 237–251. Segal 2.1 and Quillen §1 Proposition 2.',
       'I checked the point criterion using the first nonzero group and separately by path transgression. For variable targets both whiskered units preserve the composite coaugmentation and are natural in the varying replacement. Their nerve homotopies contract choices. Weak comparisons on fibres require the extra hypothesis on ms.199. Only the induced zigzag isomorphisms are identified.'),
3020:('XII, ms.227–231, scans 277–281. Serre, Exposé 1 §1 p.1-01. Thomason 4.1–4.4.',
       'I compared both cylinder orientations and the path projection. For at least two arches the generated cosieve splits and the right adjoint sends each neighbour to its endpoint. At one arch no endpoint receives both arrows. The Serre lecture gives a verified parallel to an unnamed method.'),
3037:('XII, ms.233–234,239–240, scans 283–284,289–290, compared to ms.228–231. Thomason 4.1–4.4.',
       'After taking the product with the source, push out the endpoint pair. Restrict its right adjoint to the inverse image of the free summand. A single weak endpoint gives a weak inclusion after attachment. Its retraction is weak by cancellation.'),
3074:('XII, ms.229,263–267,272, scans 279,313–317,322. XVI §3.2, ms.20–22, scans 296–298 of 157-4. Brown I §1 p.421. Rădulescu-Banu 1.3.3, 1.4.1(1b).',
       'I checked the manuscript reference, both conflicting notes, and the four hypotheses in XVI. I verified forward gluing by a common relative factorization of two spans, stable under further pushout. Brown’s path factorization alone is a different lemma. Reverse detection is separate.'),
3092:('Appendix to XII, ms.1–2, scans 327 and 329.',
       'I varied the coordinates of the product in turn and cancelled the other projection each time. At the empty path the arrow to the product is the initial comparison. A zeroth edge has no source in the enumeration.'),
3093:('Appendix to XII, ms.2–4, scans 329,331,333.',
       'Starting with the identity, append exactly the next edge. The comparison identity at the source of that edge gives the next triangle, after inversion for a backward edge. This forces a running index distinct from the prefix length.'),
3096:('Appendix to XII, ms.7–10, scans 339,341,343,345. Retained diagram printed p.6.',
       'I inspected the cancelled block itself and checked the quotient by incidence. The pair of index zero gives the common class, and the second private arrow is on the second arm. The four edges form a tree. On the next leaf the pair enters the common source instead. No recovery of a doubtful stroke is claimed.')}
inv,events,cmp,proofs=[],[],[],[]
cw=tab('b/records/C2_LATE/CROSSWALK.tsv')
index={r['id'] if 'id' in r else list(r.values())[0] for r in tab('input/B/index/ENTRIES_TOME.tsv')}
for no,(loc,reason) in checks.items():
 rid='B-%05d'%no
 j,l=find(ds[1][1],rid)[0]
 row=fields(l)
 assert len(row)==14 and row[0]==rid and row[2] in index
 eid,label=row[2],row[6]
 assert {r['message'] for r in cw if r['eid']==eid and r['row_id']==rid and r['earlier_label']==label}=={'003','004'}
 for n in (2,3,5):
  t,u=ds[n-1]
  for (ia,a),(ib,b) in zip(find(t,eid),find(u,eid),strict=True):
   assert a==b
   cmp.append([rid,eid,'D0'+str(n),str(ia),str(ib),sha(a)])
 oldevent=find(ds[2][1],eid)
 assert oldevent
 row[8]=row[8]+' '+worker+', '+now+'. '+reason
 row[9]+=' Further locators verified here. '+loc+' '+worker+', 11 December 2026.'
 row[10]=row[10].split('. ')[0]+'. '+reason
 row[11]='Decision at the stated scope. 003 and 004 compared. See records/C2_LATE_CHOICES/READING.md. Production tracked separately.'
 if no==3074:
  row[6]='par:sa42-trunc'
  row[4]='The Brown lemma cited in XII is the gluing assertion recorded in XVI, Lemma 3.2.1, manuscript p. 20, with Corollary 3.2.2 on pp. 20–21. The argument requires the four hypotheses on the chosen class.'
 inv.append(row)
 events.append([row[6],now,worker,'targeted proof check',loc+' '+reason+' See records/C2_LATE_CHOICES/READING.md.',eid])
for i,j in [(1381,1470),(1701,1730),(1931,2012),(2013,2046),(2057,2110),(2111,2152),(2153,2254),(2527,2602),(2635,2736)]:
 a,b=['\n'.join(t[i-1:j]) for t in ds[0]]
 assert a==b
 proofs.append(['D01',str(i),str(j),sha(a)])
for i in (23,25,27,53,145,153,211,245,265,267):
 a,b=[t[i-1] for t in ds[3]]
 assert a==b
 proofs.append(['D04',str(i),str(i),sha(a)])
write('INVENTORY_candidate',header('INVENTORY'),inv)
write('CHECK_EVENTS_candidate',header('CHECK_EVENTS'),events)
write('WITNESSES',['row_id','eid','document','003_line','004_line','common_sha256_utf8_without_line_ending'],cmp)
write('PASSAGES',['document','003_004_start','003_004_end','common_sha256_utf8_LF_no_final_LF'],proofs)
print('Checked',len(checks),len(cmp),len(proofs))
