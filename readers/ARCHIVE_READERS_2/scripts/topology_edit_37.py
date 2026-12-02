from topology_edit import addlines,addpatches
addpatches({
'156-5_scan007:8':[["pour la rel. d'équiv.",'for the equivalence relation']],
'156-5_scan014:7':[['cardinality.','cardinality']],
'156-5_scan034:5':[[r'\text{partie f.}',r'\text{closed subset}'],['surjective.','surjective']],
'156-5_scan035:13':[[r'\text{croiss. surj.}',r'\text{increasing surjective}']],
'156-5_scan044:18':[[r'\unsure{puisque|puisq.}',r'\unsure{since|since}']],
'156-5_scan046:9':[[r'\unsure{inc.|incl.}',r'\unsure{inclusion|inclusion}']],
})
from pathlib import Path
import json
p=Path('/workspace/scratch/11746215f628/final_work/reports/topology_overrides.json');d=json.loads(p.read_text())
for k in ['156-5_scan047:5','156-5_scan047:7']:d[k]=d[k].replace('contractile','contractible').replace('kontractile','kontractible')
p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
p=Path('/workspace/scratch/11746215f628/final_work/reports/topology_custom.json');d=json.loads(p.read_text());d.pop('surjective',None);p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
