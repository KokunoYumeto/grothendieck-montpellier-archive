import argparse,pathlib,difflib
p=argparse.ArgumentParser();p.add_argument("cote");p.add_argument("start",type=int);p.add_argument("count",type=int);a=p.parse_args()
r=pathlib.Path("/workspace/scratch/177ff9398e5b/HEXAGON_SERIES_W_CAMP")
fs=sorted((r/"his_french"/a.cote).glob("*.tex"))
for f in fs[a.start:a.start+a.count]:
 print("\nPAGE",a.cote,f.name)
 fr=f.read_text().splitlines();ep=r/"his_english"/a.cote/f.name;en=ep.read_text().splitlines() if ep.exists() else []
 if not en: print("ENGLISH MISSING")
 for i in range(max(len(fr),len(en))):
  x=fr[i] if i<len(fr) else "[NO FR LINE]";y=en[i] if i<len(en) else "[NO EN LINE]"
  if x==y: print(f"{i+1} BOTH {x}")
  else: print(f"{i+1} FR {x}\n{i+1} EN {y}")
print("END BATCH",a.start,a.start+a.count,"OF",len(fs))
