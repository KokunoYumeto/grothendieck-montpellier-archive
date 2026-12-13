from c2_source48 import *
inv,ev,fl=tables('INVENTORY','CHECK_EVENTS','READING_FLAGS')
by={x['source_id']:x for x in inv}
rp=B/'records'
new=read(rp/'C2_LATE_ORBIT_READER/CHECK_EVENTS.tsv')
assert new and new[0]not in ev
ev.extend(new)
flags=[]
for num,line,trans,correct,note,key in [
(73,'4',r'\beta_X^{-1}(\{y\})\simeq X_{/x}',r'\beta_X^{-1}(\{y\})\simeq X_{/y}','At VI ms.17 the target projection fixes the common target y. Naming the other variable would give the wrong fibre.','D35'),
(78,'13',r'C(\unsure{S|s})','C(f)','At VI ms.22 the lower arrow is induced by f. The square actually labels it Cf.','D35'),
(128,'22',r'u^*:X_b\longrightarrow X_s',r'u^*:X_t\longrightarrow X_s','VI ms.73 specifies u from s to t. The chosen inverse image functor starts at the fibre over its target.','D35'),
(204,'13',r'f_!^0:A_0\to A^\prime_0,\ f_0^*:A^\prime_0\to A_0',r'f_!^0:A^\prime_0\to A_0,\ f_0^*:A_0\to A^\prime_0','VI ms.149. The previous restriction square and the final Hom bijection give the opposite directions.','D39'),
(204,'23',r'\mathrm{Hom}_{A^\prime_0} on the left',r'\mathrm{Hom}_{A_0} on the left and \mathrm{Hom}_{A^\prime_0} on the right','VI ms.149. The final displayed bijection on this same sheet has the correct targets of both functors.','D39'),
(216,'30, 38, 45, 48',r'\beta_{0\,X^\prime}',r'\alpha_{0\,X^\prime}','VI ms.161. By direction this is the unit. Compare the designation on ms.160 lines 10–11. This may be local renaming.','D39')]:
 page='157-2_scan%03d.tex'%num
 assert not any(x['page_file']==page and x['line']==line for x in fl)
 flags.append(dict(cote='157-2',page_file=page,line=line,transcription_has=trans,likely_reading=correct,why=note,how_sure='possible'if num==216 else 'likely'))
 new.append(make(by[key]['printed_label'],key,'used and rechecked in this run',f'{page}, {line}. '+note+' Use the convention in records/C2_D35_40/READING.md. The proof uses the typed map.'))
fl.extend(flags)
after=[]
for x in v:
 k=x['source_id'];y=by[k]
 assert y['row_id']==x['row_id'] and y['status']
 hist='decision added after verification' if k in q else 'same mathematical status'
 if x['status']!=y['status']:
  hist='Preserve the C2 disposition. '+y['reason']
  new.append(make(y['printed_label']or x['printed_label'],k,'used and rechecked in this run','Closing D02 records '+x['status']+'. '+hist))
 after.append(dict(eid=k,row=y['row_id'],D02=x['status'],D02_label=x['printed_label'],C2=y['status'],label=y['printed_label'],resolution=hist))
assert len(after)==263 and len({x['eid'] for x in after})==263
for y in inv:
 if y['row_id']in ('B-02536','B-02991','B-03002'):
  new.append(make(y['printed_label'],y['source_id'],'used and rechecked in this run','C2-only entry of the first reconstruction. '+y['reason']+' The late general slice statement and the sharp five-object example leave this disposition unchanged.'))
assert len(new)==22
ev.extend(new[3:])
tt=(B/'chapters/32_cocones.tex').read_text()+'\n'+(B/'chapters/33_slices.tex').read_text()
a=pieces(newdoc(3,'cocones'));t=pieces(tt)
assert not set(a)-set(t)
n=numbered(newdoc(3,'cocones'))
d={x['label']:x for x in read(rp/'C2_production36/TOME.labels.tsv')}
lmap=[dict(D01=j+1,label=z[3],number=d[z[3]]['number'],kind=z[1],C2_same_statement='yes' if flat(next(w for w in numbered(tt) if w[3]==z[3])[4])==flat(z[4])else 'reviewed variant',event_count=sum(zz['statement_id']==z[3]for zz in ev)) for j,z in enumerate(n)]
assert len(lmap)==78 and all(i['event_count'] for i in lmap)
print('diff',[i['label']for i in lmap if i['C2_same_statement']!='yes'])
print('events',len(ev),'flags',len(fl))
if '--apply'in sys.argv:
 update(('CHECK_EVENTS',ev),('READING_FLAGS',fl))
 write(late/'STATUS_263.tsv',after)
 write(late/'STATEMENTS_78.tsv',lmap)
 write(late/'EVENTS_FOLLOW_THROUGH.tsv',new)
 write(rp/'C2_D35_40/READING_FLAGS.tsv',flags)
 add('REFEREE.md','''## A further reading of 33.24

The first pass by orbits_reader covered the finite converse, cyclic reduction and two special cases before the manuscript was opened. The complete unbounded argument and the converse for infinite discrete groups were checked afterwards. This is a targeted same-model check, not a full independent re-proof. See records/C2_LATE_ORBIT_READER/FIRST_ATTEMPT.md, TIMING.md, COMPARISON.md and DOUBLE_BAR.md. The latter is a further check using Levy's method. The action on the Cech comparison is a coherent action. A strict fixed-point version already fails in the nonsplit example. No human reviewer checked the proof.''')
 add('DECISIVE_STEPS.md',(rp/'C2_LATE_ORBIT_READER/DECISIVE_STEPS.md').read_text().replace('# Decisive checks','## Decisive checks'))
