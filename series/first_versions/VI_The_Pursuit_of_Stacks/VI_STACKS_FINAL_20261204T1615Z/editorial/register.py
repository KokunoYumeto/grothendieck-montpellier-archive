"""Assemble authored per-cote records, checking keys and fields against the archive."""
import csv
from pathlib import Path

def assemble(root,source):
    with (source/'map/MAP_BOOK_VI.tsv').open() as f:
        cotes=list(dict.fromkeys(r['cote'] for r in csv.DictReader(f,delimiter='\t')))
    stats={}
    for suffix,target,header in [
      ('.tsv','READING.tsv','cote page_file what_the_page_does main_statement section_or_why'.split()),
      ('.flags.tsv','READING_FLAGS.tsv','cote page_file line what_the_transcription_has likely_reading why confidence'.split())]:
        rows=[]
        for cote in cotes:
            path=root/'records'/(cote+suffix)
            if not path.exists(): continue
            with path.open() as f:
                reader=csv.reader(f,delimiter='\t');next(reader,None)
                data=list(reader)
            if suffix=='.tsv' and len(set(r[1] for r in data))!=len(data):
                raise ValueError('duplicate page in '+str(path))
            for r in data:
                if len(r)!=len(header) or not all(x.strip() for x in r):
                    raise ValueError(f'incomplete row in {path}: {r[:2]}')
                if r[0]!=cote or not (source/'his_french'/cote/r[1]).is_file():
                    raise ValueError(f'unknown page: {r[:2]}')
            rows.extend(data)
        tmp=root/(target+'.tmp')
        with tmp.open('w') as f:
            wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(header);wr.writerows(rows)
        tmp.replace(root/target)
        stats[target]=len(rows)
    return stats

if __name__=='__main__':
    print(assemble(Path('work'),Path('source')))
