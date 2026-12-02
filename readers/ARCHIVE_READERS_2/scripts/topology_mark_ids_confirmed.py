"""Human-reviewed semantic correspondences for naturally reordered marked words."""
from pathlib import Path
import json,csv
from topology_mark_ids import marks,SRC,OUT
swaps={
 '156-3_scan033':{'unsure':[(18,19)]},
 '156-4_scan031':{'unsure':[(3,4)]},
 '156-4_scan037':{'unsure':[(7,8)]},
 '156-4_scan060':{'unsure':[(13,14)]},
 '156-4_scan061':{'unsure':[(17,18)]},
 '156-4_scan081':{'unsure':[(24,25)]},
 '156-5_scan005':{'unsure':[(18,19)]},
 '156-5_scan021':{'unsure':[(22,23)]},
 '149_scan024':{'unsure':[(8,9)]},
 '149_scan029':{'unsure':[(9,10)]},
 '149_scan035':{'unsure':[(7,8)]},
 '149_scan046':{'unsure':[(3,4)]},
 '149_scan048':{'unsure':[(3,4)]},
 '149_scan049':{'unsure':[(17,18)]},
 '149_scan066':{'unsure':[(3,4)]},
 '149_scan067':{'unsure':[(4,5)]},
 '149_scan079':{'unsure':[(5,6)]},
 '148_scan024':{'unsure':[(12,13),(24,25)]},
 '148_scan059':{'unsure':[(6,7)]},
 '148_scan061':{'unsure':[(9,10),(17,18)]},
 '142_scan004':{'deleted':[(2,3)]},
 '142_scan019':{'unsure':[(9,10)]},
 '142_scan029':{'unsure':[(1,2)]},
 '142_scan063':{'unsure':[(4,5)]},
 '142_scan070':{'unsure':[(12,13)]},
 '142_scan092':{'unsure':[(10,11)]},
}
result={};rows=[]
for pg,types in swaps.items():
 rel=Path(pg.split('_')[0])/(pg+'.tex')
 fr={(m['kind'],m['n']):m for m in marks((SRC/'french'/rel).read_text())};en={(m['kind'],m['n']):m for m in marks((OUT/'english_new'/rel).read_text())}
 for typ,pairs in types.items():
  for a,b in pairs:
   for e,f in [(a,b),(b,a)]:
    E=en[(typ,e)];F=fr[(typ,f)];result.setdefault(pg,{}).setdefault(typ,{})[str(e)]=f
    rows.append([pg,typ,e,f,E['line'],F['line'],E['content'],F['content']])
D=OUT/'reports'
(D/'topology_MARK_ID_PERMUTATIONS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
with (D/'topology_MARK_ID_PERMUTATIONS.tsv').open('w') as f:w=csv.writer(f,delimiter='\t');w.writerow(['page','macro','English ordinal','French ordinal','English line','French line','English mark','French mark']);w.writerows(rows)
print('confirmed affected pages',len(result),'nonidentity correspondences',len(rows))
