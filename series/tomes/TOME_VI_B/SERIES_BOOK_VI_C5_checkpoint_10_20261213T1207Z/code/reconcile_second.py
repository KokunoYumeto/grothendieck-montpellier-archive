from pathlib import Path
import csv,hashlib,shutil,json,re,datetime
H=Path('/tmp/SERIES_BOOK_VI')
B=H/'deliverables/SERIES_BOOK_VI/TOME_VI_B'
R=B/'records';D=H/'second_recovery';A=D/'root'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
for k,s in [(9,8),(10,9)]:
 pass
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def rows(f):
 with f.open(newline='') as g:return list(csv.DictReader(g,delimiter='\t'))
def save(f,data):
 with f.open('w',newline='') as h:
  w=csv.DictWriter(h,list(data[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
old=rows(R/'PROGRESS_REVIEW_08_ROW_STATES.tsv')
cur=rows(B/'INVENTORY.tsv')
ids={r['source_id']:r for r in cur if r['source']=='index'}
expected={r['eid'] for r in rows(H/'source_b/index/ENTRIES_TOME.tsv')}
assert set(ids)==expected and len(ids)==4623
s9=R/'PROGRESS_REVIEW_09_ROW_STATES.tsv'
if not s9.exists():shutil.copyfile(B/'INVENTORY.tsv',s9)
delta9=[i for i in old if i['source']=='index' and ids[i['source_id']]['status']!=i['status']]
assert len(delta9)==48
p14=D/'SERIES_BOOK_VI_checkpoint_14_out.md'
d14={e:(s,l) for e,s,l in re.findall(r'^- (E:\S+) — (.*?) ; (\S+)\.$',p14.read_text(),re.M)}
assert len(d14)==54
original={}
def add(e,n,why,*others):original[e]=(n,why)
def c(k,n,why,*others):add('E:CATHOT:'+k,n,why,*others)
c('A.1',114,'Whiskering gives composition; the two endpoint inclusions become the same inverse. The last-vertex comparison deals with the empty category as well.')
c('A.3',112,'This is Proposition 1 on manuscript pages 37–39 and its representability corollary continuing onto page 40. The right adjoint is an actual hypothesis.')
c('A.4',113,'The limit of restriction maps for the units, on the source index only, supplies the needed test on the ind-object of Proposition 2.',112)
c('A.7',114,'The presheaf Yoneda calculation retains the universal element and works for any small indexing category, not only a filtered one.')
c('C.1',115,'The displayed mapping object is the simplicial nerve of the actual functor groupoid in every degree; inverse arrows impose no extra naturality condition.')
c('C.2',116,'The exact universe obstruction and Yoneda identify the specified representing category, including the empty type.',115)
c('C.3',115,'The inverse is in the category modulo natural transformations. The contractible fence refutes detection solely by the classifying space.',116)
c('C.4',115,'The adjoint goes to groupoids, not arbitrary weak homotopy types. Completion also inverts the map of a two-sphere model to the point.',116)
c('C.5',116,'The inclusion would preserve the countable coproduct of points. The alternating ray rules this out and shows why contractibility alone cannot suffice.')
c('C.6',116,'The countable bifibrant counterexample has an isolated identity. For a nontrivial higher group every weakly equivalent category fails locality.',115)
c('E.17',117,'The historically open implication now follows from the common size bound. No change of index is made; the proof works for any small filtered diagram.',113,115,118)
c('E.18',120,'All one-object group tests are available on full inclusions. The assembly on components requires local unions rather than merely local stages.',115)
add('E:INDLOCAL:B.2',118,'The arbitrary diagram is retained, and all relations between stages lift by uniqueness. The empty index and the bounded converse are included.',115)
add('E:INDLOCAL:B.3',119,'The component reflection gives precisely the zero case; higher truncation equivalences preserve the whole fundamental groupoid.',113,115,117)
add('E:INDLOCAL:B.6',119,'The intersection takes place in presheaves on groupoids, with the extension and eventual-equality tests spelled out for a general filtered index.',117)
add('E:SA32:A-C-SA32-100126',112,'The ordinary criterion on Montpellier 157-2, scans 039–042 is Grothendieck’s Proposition 1, including the retraction test.')
add('E:SA32:A-SA32-100251',116,'The asserted global Kan representative at V ms. 37 would represent the sphere of dimension two. The unit test remains valid with a genuine adjunction.',112)
add('E:SA32:A-C-SA32-100127',116,'Companion negative adjudication of the proposed right adjoint on scan 039. The positive variant is the groupoid reflection, not a right adjoint to realization.',115)
add('E:SA32:A-SA32-100252',112,'The ordinary and ind criteria together require both manuscript propositions. The right adjoint acts in the reverse direction on diagrams as it does on stages.',113)
add('E:SA32:A-C-SA32-100128',113,'In scans 042–044 the adjunction on ind-objects uses the limit on the source index. No commutation with the colimit on the target is used.',112)
components={}

lbs='prop:relations-unit prop:relations-ind prop:relations-descend prop:relations-local cor:relations-converses cor:relations-original thm:arbitrary-bound cor:relations-larger prop:relations-union'.split()
def stat(e,n):
 if e in ('E:CATHOT:C.5','E:CATHOT:C.6','E:SA32:A-SA32-100251'): return 'false as stated, with the counterexample and the corrected statement'
 return 'known, cited' if n in (112,113) else 'proved'
d15={e:(stat(e,n),lbs[n-112]) for e,(n,_) in original.items()}
moves={**d14,**d15}
assert len(moves)==74 and all(not ids[i]['status'] for i in moves)
allrows=[dict(row_id=i['row_id'],source_id=i['source_id'],title=i['source_title'],state09=i['status'],historical_state10=moves[i['source_id']][0] if i['source_id'] in moves else i['status'],label10=moves[i['source_id']][1] if i['source_id'] in moves else i['printed_label'],evidence='CP14 message' if i['source_id'] in d14 else 'Relations integration script and proof' if i['source_id'] in d15 else 'CP13') for i in cur if i['source'] in ('index','idea')]
assert len(allrows)==4698 and sum(not r['historical_state10'] for r in allrows)==4426
for n,delta,cnt,snap in [(9,delta9,197,s9),(10,[x for x in allrows if x['state09']!=x['historical_state10']],271,R/'PROGRESS_REVIEW_10_ROW_STATES.tsv')]:
 if n==10:save(snap,allrows)
 j=dict(review_number=n,scheduled_at_utc='2026-12-10T'+str(2+n)+':46:07+00:00',retrospective_at_utc=NOW,active_tome='TOME_VI_B',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',previous_review=n-1,qualifying_changes=delta,movement=True,consecutive_no_movement=0,original_decisions=cnt,original_open=1,indexed_awaiting_decision=4622-cnt,idea_awaiting_decision=75,row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),decision='Continue B. Restoring an earlier decision will not be counted again.',scope='Reconciliation after workspace deletion. Review 09 was executed before interruption; review 10 was interrupted. For 10 this is a historical transcription against the original inventory. It is not a replacement admission to the restored manuscript or a claim to have recovered the original file.')
 (R/f'PROGRESS_REVIEW_{n:02d}.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
print(NOW,len(moves),len(delta9))

