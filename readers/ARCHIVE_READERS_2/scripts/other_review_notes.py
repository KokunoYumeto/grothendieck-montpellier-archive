import json,csv
from pathlib import Path
O=Path('/workspace/scratch/11746215f628/final_work');R=O.parent/'archive_work'
S=O/'reports/other_suspects_work.json';L=O/'reports/other_reviewed_work.json';C=O/'reports/other_check_events_work.json'
def suspect(page,line,why,reading='?',origin='undetermined: transcription or original slip',confidence='medium'):
 d=json.loads(S.read_text()) if S.exists() else {}
 text=(R/'french'/page.split('_')[0]/(page+'.tex')).read_text().splitlines()[line-1]
 d[page+':'+str(line)]=[page,line,text,why,reading,origin,confidence];S.write_text(json.dumps(d,ensure_ascii=False,indent=2))
def reviewed(cote,start=0,count=999,mode='French continuous reading; drawings checked by structural comparison'):
 ps=[p for p in csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t') if p['cote']==cote][start:start+count]
 d=json.loads(L.read_text()) if L.exists() else {}
 for p in ps:d[p['page']]=mode
 L.write_text(json.dumps(d,ensure_ascii=False,indent=2))
def event(page,line,outcome,type='targeted proof check'):
 d=json.loads(C.read_text()) if C.exists() else {}
 d[page+':'+str(line)]=[page+':'+str(line),'2026-12-02','GPT-6 Astra; inherited reasoning effort; ARCHIVE_READERS_2 translation_other',type,outcome];C.write_text(json.dumps(d,ensure_ascii=False,indent=2))
