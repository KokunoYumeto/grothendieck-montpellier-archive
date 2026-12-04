import csv,re
from pathlib import Path
d=Path('work/editorial')
rows={r['id']:r for r in csv.DictReader((d/'PLAN_root.tsv').open(),delimiter='\t')}
for ident,body in re.findall(r'^@@(R\d+)\n(.*?)(?=^@@|\Z)',(d/'planning/model-sections.txt').read_text(),re.M|re.S):
    r=rows[ident]
    title=list(r.values())[-1]
    cot,scans=r['cotes_scans'].split('/',1)
    heading=r'\section{'+title+'}'+r'\label{'+r['section']+'}'
    if ident=='R57': heading=r'\subsection*{A notebook prospectus}'
    (d/'chapters'/f'{ident}.tex').write_text(heading+'\n'+body.strip()+'\n\n'+r'\arch{'+cot+'}{'+scans.replace('–','--').replace(',',', ')+'}.\n')
