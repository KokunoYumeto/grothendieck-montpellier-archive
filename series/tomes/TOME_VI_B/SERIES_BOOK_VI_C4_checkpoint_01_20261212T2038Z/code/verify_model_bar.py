#!/usr/bin/env python3
# GPT-6 Astra (OpenAI), ChatGPT Pro mode.
import json
from pathlib import Path
from check_survivors import matrices,rank
D=Path(__file__).parent
models=json.loads((D/'given_table_results.json').read_text())
results={}
for name in ['P','P_op','Q','Q_op']:
 case={'k':1,'multiplication':models[name]['canonical_table'],'source':[0]*7,'target':[0]*7}
 C,mats=matrices(case,4)
 rr={n:rank(mats[n],101) for n in range(1,5)}
 bb=[len(C[0])-rr[1]]+[len(C[n])-rr[n]-rr[n+1] for n in range(1,4)]
 assert bb==[1,0,0,1]
 results[name]={'coefficient_prime':101,'chain_dimensions':[len(C[n]) for n in range(5)],'boundary_ranks':rr,'betti_0_to_3':bb}
print(json.dumps(results,indent=2))
(D/'model_bar_results.json').write_text(json.dumps(results,indent=2)+'\n')
