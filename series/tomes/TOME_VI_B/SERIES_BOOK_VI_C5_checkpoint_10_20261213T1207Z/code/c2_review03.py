from c2_source48 import *
import time,datetime as dt
R=Path('run');da='2026-12-11 18:01:05 UTC'
if '--schedule' in sys.argv:time.sleep(max(0,dt.datetime.fromisoformat('2026-12-11T18:01:05+00:00').timestamp()-time.time()))
stamp=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
D=B/'records/C2_review03';D.mkdir(exist_ok=True)
inv,ev=tables('INVENTORY','CHECK_EVENTS')
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=len(ts)-len(pending)-len(op)
oldids={x['source_id']for x in read(B/'records/C2_review02/ALL_OPEN_ROWS.tsv') if x['source']=='index' and not x['status']};changes=[x for x in ts if x['source_id']in oldids and x['status']]
nideas=sum(bool(x['status'])for x in ideas)
assert (len(ts),len(ideas))==(4623,106) and done>=2671
write(D/'ALL_OPEN_ROWS.tsv',[dict(review=stamp,state=x['status']or'Awaiting individual adjudication',**x)for x in inv if not x['status'] or x['status'].startswith('open')])
write(D/'GATES.tsv',[dict(review=stamp,row_id=x['row_id'],source_id=x['source_id'],status=x['status'],label=x['printed_label'],gate='Depth one. Closed image on finite Moore-probe quotients, equivalently zero derived limit of the kernel tower for every required extension.'if x['row_id']=='B-01681'else (x['reason']or x['statement'])+(' Under the hypotheses of 38.13, with the first small family already given, solution sets for that family characterize small filtered presentations and yield the second family. Obtaining the first family remains open.' if x['row_id']in {'B-02567','B-02569','B-03157','B-03183','B-03185'} else ''),components=x['printed_components'])for x in op])
write(D/'INDEX_MOVEMENT.tsv',changes)
ledger=f"""## C2 formal review 3 · {stamp}

Tome B remains the main question. At the second review there were 2,574 determinate entries, 18 open or partial, 2,031 awaiting individual decisions and 48 of 106 ideas placed. Now the counts are {done:,}, {len(op)}, {len(pending):,} and {nideas}. Movement (a) is positive. {len(changes)} previously pending rows have a disposition, a net gain of {done-2574} determinate outcomes. See records/C2_review03/INDEX_MOVEMENT.tsv. Movement (b) is positive. Both editions have added the remainder of Chapter 38 on attachments, orbits and recognition and Chapter 39 on bounded subobjects, including ideas T35 and T34. The orbit counterexample uses a coherent family on the countable ordinals. The equivalence of the two recognition tests in 38.13 requires the first set of generators. A product of fields distinguishes closure under finite limits from the quotient bound. In the directed presentation theorem, the second triangle can require a later index. No preparations, transfers, builds, images or records count as movement. The register now has {len(ev):,} check events.

Every pending and open row with its status is dated in records/C2_review03/ALL_OPEN_ROWS.tsv. GATES.tsv gives the current reductions of the open entries, including the tower kernel test, selection of a set of intrinsic generators in XIII and the relative transfer questions. Completion requires the remaining {len(pending):,} individual index decisions and {106-nideas} ideas, further work on each unresolved assertion and the final passes. Work on XV in progress is counted only to the extent reflected in the registers. No Tome A material has been opened. Zero consecutive reviews without movement. Continue on Tome B. Next review 19:01:05 UTC.

""" + '\n'.join('* '+x['row_id']+' ('+x['source_id']+') at '+x['printed_label']+' — '+x['status'].replace('\n',' ') for x in op)
(D/'REVIEW.md').write_text(ledger+'\n')
for folder in [B,R]:
 p=folder/'PROGRESS_LEDGER.md';assert '## C2 formal review 3'not in p.read_text()
 with p.open('a') as out:print('\n'+(ledger if folder==B else ledger.replace('records/C2_review','TOME_VI_B/records/C2_review')),file=out)
print(stamp,done,len(op),len(pending),nideas,len(ev))
