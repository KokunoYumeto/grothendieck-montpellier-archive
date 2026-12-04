import csv
from itertools import groupby
from pathlib import Path
root=Path('work')
base=root/'editorial'
def ranges(ns):
    chunks=[]
    for _,g in groupby(enumerate(ns),lambda pair:pair[1]-pair[0]):
        numbers=[v for _,v in g]
        chunks.append(f'{numbers[0]:03}'+(f'–{numbers[-1]:03}' if len(numbers)>1 else ''))
    return ','.join(chunks)
with (base/'PLAN_root.tsv').open('w') as f:
    wr=csv.writer(f,delimiter='\t',lineterminator='\n')
    wr.writerow(['id','cotes_scans','section','learning','example','sources','results/field','title'])
    for i,s in enumerate((base/'planning/root.txt').read_text().splitlines(),1):
        cote,lab,title,learning,example,sources=s.split('|')
        rows=csv.DictReader((root/'records'/f'{cote}.tsv').open(),delimiter='\t')
        ns=[int(r['page_file'][-7:-4]) for r in rows if r['section_or_why']=='sec:'+lab]
        wr.writerow([f'R{i:02}',cote+'/'+ranges(ns),'sec:'+lab,learning,example,sources,{'filteredindices':'Colimits manuscript and coefficient models; see detailed result plan.','flatcoeff':'2610.00030, other-book placement.','theories':'2611.00879, the classifying topos of topoi.','derbase':'2611.00400, exact isomorphism-locus formula.','derlocalcoeff':'2611.00532, group objects and torsors.','rankfiltration':'Compare 161-2 rank anchors; statements and checks at their assigned sections.'}.get(lab,'Archival development, status and related literature as specified.'),title])
