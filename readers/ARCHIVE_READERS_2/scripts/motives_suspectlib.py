import csv
from pathlib import Path
ROOT=Path('/workspace/scratch/11746215f628'); OUT=ROOT/'final_work';SRC=ROOT/'archive_work'
P=OUT/'reports/motives_SUSPECT_READINGS.tsv'
with P.open() as f: rows=list(csv.reader(f,delimiter='\t'))
def add(pg,n,needle,why,reading='?',cert='medium',kind='transcription misreading or slip of the pen; scan needed'):
 s=(SRC/'french'/pg.split('_')[0]/(pg+'.tex')).read_text().splitlines()[n-1]
 assert needle in s,(pg,n,needle)
 row=[pg,str(n),needle,why,reading,kind,cert]
 if not any(x[:3]==row[:3] for x in rows):
  rows.append(row)
  save_suspects()
def save_suspects():
 with P.open('w') as f:csv.writer(f,delimiter='\t').writerows(rows)
def whole(pg,n,why,reading='?',cert='medium',kind='transcription misreading or slip of the pen; scan needed'):
 s=(SRC/'french'/pg.split('_')[0]/(pg+'.tex')).read_text().splitlines()[n-1]
 add(pg,n,s,why,reading,cert,kind)
