from c2_diff_late import *
from collections import Counter
f=Path('input/B/index/ENTRIES_TOME.tsv')
ix={x['eid']:x for x in read(f)}
v=readreg(newdoc(4,'INVENTORY'))
q={x['eid'] for x in read(late/'CROSSWALK.tsv') if x['state']=='pending'}
mine=[x for x in v if x['source_id'] in q and x['printed_label'] in ['par:sa42-bases','par:sa45-base','prop:sa42-collage','par:sa42-rectangle'] and x['row_id']!='B-03069']
def getentry(x):
 return json.loads(ix[x['source_id']]['text'].strip().rstrip(','))
if __name__=='__main__':
 for x in mine:
  m=getentry(x)
  print(x['row_id'],x['source_id'],m['scans'],m['statement'])
  print(x['statement'],x['reason'])
