from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];S=Path('/tmp/SERIES_BOOK_VI/source_b')
NOW=datetime.now(timezone.utc).isoformat()
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def rows(f):
 with f.open(newline='') as g:return list(csv.DictReader(g,delimiter='\t'))
def save(f,v):
 with f.open('w',newline='') as g:
  w=csv.DictWriter(g,fieldnames=list(v[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(v)
p,=list(S.glob('draft/**/IDEAS.tsv'));inp=rows(p);m=S/'map/TOME_CHAPTERS.tsv'
cotes={x['cote'] for x in rows(m) if x['scans']=='all'}
assert cotes=={'157-1','157-2','157-3','157-4','157-5','158'}
A=B/'DRAFT_IDEA_ASSIGNMENTS.tsv';C=B/'SOURCE_CENSUS.json';I=B/'INVENTORY.tsv'
a=rows(A);c=json.loads(C.read_text());inv=rows(I);rec=B/'records/idea_scope24'
assert [x['id'] for x in a]==[x['id'] for x in inp] and len(a)==len({x['id'] for x in inp})==213
prev={x['source_id'] for x in inv if x['source']=='idea'};assert len(prev)==75
extra=[];v=[]
for i,(row,x) in enumerate(zip(a,inp),2):
 k=x['id'];s=x['cotes_scans'];assert s==row['cotes_scans']
 matches=[j for j in re.findall(r'(?:^|;)\s*(\d+(?:-\d+)?)(?=/|\s+\d)',s) if j in cotes]
 # Deliberately different check: the 31 D keys were reviewed line by line.
 expected=k in (['D14','D29','D30','D63']+['D%02d'%n for n in range(32,59)])
 assert bool(matches)==(k in prev or expected),(k,s,matches)
 if not expected:continue
 assert k not in prev
 row.update(assigned_tome='TOME_VI_B',basis='TOME_CHAPTERS.tsv: '+' and '.join(matches)+'; space after cote. '+('Shared comparison, adjudicate the 157 portion here.' if k in ['D14','D29','D30'] else 'Manuscript comparison in Tome B.'))
 new={j:'' for j in inv[0]};new.update(row_id='B-IDEA-'+k,source='idea',source_id=k,kind='idea',printed_label='not printed',processing_state='awaiting placement against original pages',source_title=x['what_the_reader_learns'])
 extra.append(new);v.append(dict(row_id=new['row_id'],id=k,line=i,cote=';'.join(matches),section=x['section'],status_at_discovery='',credit_as_movement='no'))
assert len(v)==31 and sum(r['assigned_tome']=='TOME_VI_B' for r in a)==106

rec.mkdir(exist_ok=False)
for f in [A,C,B/'code/build_source_register.py']:shutil.copy2(f,rec/('old_'+f.name))
c.update(tome_b_draft_ideas=106,initial_inventory_rows=4729,previous_scope='Original census counted 75 ideas and 4698 rows; corrected for whitespace separators in the shared table; see records/idea_scope24.')
f=B/'code/build_source_register.py'
s=f.read_text()
before=r'(?:^|[^\d])(?:157-[1-5]|158)/'
after=r'(?:^|;)\s*(?:157-[1-5]|158)(?=/|\s+\d)'
assert s.count(before)==1
inv_before=sha(I)
save(rec/'ADDITIONAL_BASELINE.tsv',extra);save(rec/'CHANGES.tsv',v)
save(A,a);C.write_text(json.dumps(c,indent=2,ensure_ascii=False)+'\n');save(I,inv+extra)
f.write_text(s.replace(before,after))
assert rows(I)[:len(inv)]==inv and not any(x['status'] for x in extra)
d=dict(at=NOW,old=75,new=106,additional=31,changed_original_statuses=0,blank_ideas=105,inputs={str(j.relative_to(S)):sha(j) for j in (p,m)},before=inv_before,after=sha(I),added_baseline_sha256=sha(rec/'ADDITIONAL_BASELINE.tsv'))
(rec/'CORRECTION.json').write_text(json.dumps(d,indent=2)+'\n')
msg="""The working census originally matched only a slash following a cote. D50 shows the failure: 157-2 followed by a space and 342–392. A rescan of all 213 draft records, confirmed by explicit review of the keys and the six cotes in map/TOME_CHAPTERS.tsv, restores D14, D29, D30, D32–58 and D63 to this tome. D14, D29 and D30 are mixed comparisons; only the relevant manuscript part is assigned here. This gives 106 B ideas, 105 undecided at correction; 4,623 separate index rows, 4,729 original obligations altogether. The other 107 draft rows are listed in DRAFT_IDEA_ASSIGNMENTS.tsv. Earlier census and review snapshots are historical and have not been altered. The 31 new rows have no decision and count as zero movement. At review 17 take the union of review 16's original snapshot and records/idea_scope24/ADDITIONAL_BASELINE.tsv, all blank. See CHANGES.tsv, CORRECTION.json and the corrected source-register procedure. The inventory comparison checks every earlier field unchanged."""
for p in [B/'TOME_PLAN.md',B/'OPEN_DECISIONS.md',B/'records/HOW_THE_RUN_WORKED.md',B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md',B/'REPORT.md']:
 with p.open('a') as h:h.write('\n\n## Correction of the draft-idea census — '+NOW+'\n\n'+msg+'\n')
print(d)
