from c2_stage import *
from datetime import datetime,timezone
import subprocess,sys
B=Path('b');now=datetime.now(timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B'
def add(p,t):
 with open(B/p,'a') as f:f.write('\n'+t+'\n')
def numbered(ch):
 return list(re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary|counterexample|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}',ch,re.S))
def insert_scopes(block):
 p=B/'code/build_statement_status.py'
 mark='\n"""\n\ndef read(path)'
 x=p.read_text()
 assert x.count(mark)==1
 p.write_text(x.replace(mark,'\n'+block.strip()+mark))
def tables(*a):return [read(B/(n+'.tsv')) for n in a]
def update(*groups):
 for name,t in groups:
  assert all(set(x)==set(t[0]) for x in t)
  write(B/(name+'.tsv'),t)
def make(event_id,source,kind,body,worker='coordinator'):
 return dict(statement_id=event_id,date=now,who=who+', '+worker,type=kind,outcome=body,original_statement_id=source)
if __name__=='__main__':
 inv,ev,lit,pr,ti,fl=tables('INVENTORY','CHECK_EVENTS','LITERATURE','PROVENANCE','SOURCE_TIERS','READING_FLAGS')
 assert len(inv)==6163 and len(ti)==1434
 ch=(B/'chapters/pushout_recovery.tex').read_text()
 assert all((r/(k+'.out')).read_bytes()==(P/(k+'.out')).read_bytes() for k in ['verify','posets','rerun'])
 q=json.loads((B/'records/C2_BLIND31/seven.json').read_text());assert q['two_of_three']==322 and q['cubes']==49312
 source=doc(3).split('POG41 · primary locators\n')[1].split('POG41 · transcription flags')[0]
 locators=[x.split('\xa0'*8) for x in source.strip().splitlines()[2:]]
 locators+=[['GrothendieckAppendixLink32','XII Appendix, ms. 17–18, pp. 12–13.','157-3, scans 353–355']]
 loc={k:v for k,v,more in locators}
 lr={x['key']:x for x in lit}
 for k in loc:
  lr[k]['reading_record']+=' Chapter 31, records/C2_31/LOCATORS.tsv.'
  lr[k]['scope']+=' '+loc[k]
 write(r/'LOCATORS.tsv',[dict(key=k,reference=v,source=more)for k,v,more in locators])
 sc={a[0]:a[1:] for a in [l.split('|') for l in (P/'scope.txt').read_text().splitlines()]}
 assert len(sc)==20
 flags=read(P/'READING_FLAGS.tsv')
 for f in flags:
  assert not any(a['cote']==f['cote'] and a['page_file']==f['page_file'] and a['line']==f['line'] for a in fl)
  f['how_sure']='likely';fl.append(f)
 labels={x['printed_label']:x for x in inv if x['source'] not in ('index','idea')}
 M=read(r/'MAPPING.tsv');assert len(M)==22
 assert (B/'records/C2_BLIND31/comparison.md').exists()
 src={x['eid']:x for x in read('input/B/index/ENTRIES_TOME.tsv')}
 ids={x['source_id']:x for x in inv if x['source']=='index'}
 checks='records/C2_31/COMPARISON.md and MAPPING.tsv, independent arguments in records/C2_BLIND31, historical derivations in records/independent_POG41, independent_GCOUNTER41 and independent_BLINDG41.'
 notes=[];ms=numbered(ch);assert len(ms)==20
 for n,m in enumerate(ms,1):
  env,title,l,st=m.groups();role,point,keys=sc[l]
  basis=('Known. ' if role=='k' else 'Compound argument. ')+point
  sec=ch[m.start():ms[n].start() if n<len(ms) else None]
  cited=set(keys.split())|{v for part in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',sec)for v in part.split(',')}
  credited=' / '.join(lr[k]['authors'] for k in sorted(cited))
  at=' / '.join(k+' '+loc[k] for k in sorted(cited))
  ktext=' / '.join(sorted(cited))
  z=dict(row_id=f'B-PRINTED-C2-31-{n:02}',source='printed statement',source_id=l,kind=env,statement=st.strip(),place=f'Chapter 31, 31.{n}',printed_label=l,status='known, cited' if role=='k' else 'proved',checks=f'{who}, {now}. '+checks,credited_to=credited+'. '+basis,reason=point,processing_state='Checked at printed scope. Full edition review recorded separately.',source_title=title,printed_components=l)
  assert l not in labels
  inv.append(z);labels[l]=z
  ev.append(make(l,l,'targeted proof check',point+' '+checks))
  if env=='theorem':ev.append(make(l,l,'independent re-proof','Derived from theorem statements. See records/C2_BLIND31/proofs.md and comparison.md for route, exposure to auxiliary material and comparison with both versions.','blind31'))
  pr.append(dict(statement=f'{env.capitalize()} 31.{n} ({title}) [{l}]',role='uses' if role=='k' else 'extends',names=credited,sources=ktext,locators=at,new_and_whose=basis,read='records/C2_31/LOCATORS.tsv and MAPPING.tsv',checked_by=who,checked_at=now))
  ti.append(dict(printed_label=l,tier='a' if role=='k' else 'd',scope=title,human_inputs_access='a. '+at,basis=basis,search_record='records/C2_31/credit.tsv, LOCATORS.tsv and COMPARISON.md. Earlier searches in records/independent_POG41/web.tsv.'))
  if role!='k':notes.append(f'- 31.{n} [{l}] Proved with the hypotheses stated. {point} Human inputs in {ktext}.')
 for x in M:
  e=x['eid'];z=ids[e];l=x['label'];anchor=labels[l];co=x['printed_components'].split()
  assert not z['status'] and all(a in labels for a in co), (e,[a for a in co if a not in labels])
  st={'Refuted':'false as stated, with the counterexample and the corrected statement','Known':'known, cited','Proved':'proved'}[x['original_status']]
  why=x['comparison']
  claim=src[e]['text'].split('} ',1)[-1].split(r'\end{claim}')[0].strip()
  z.update(statement=claim,place=anchor['place'],printed_label=l,status=st,checks=who+' '+now+'. '+checks+' Source G.tex, '+x['reviewed_span'],credited_to=anchor['credited_to']+' '+why,reason=why,processing_state='Reviewed against the indexed claim, pinned return and corrected statement.',printed_components='; '.join(co))
  ev.append(make(l,e,'refuted, with the refined statement '+l if st.startswith('false') else 'targeted proof check',why+' G.tex '+x['reviewed_span']+'. '+checks))
 for num,k,d in [(26,'finite','Four-element enumeration and subsets of three letters. 4096 markings, 322 satisfy two out of three, 64 admit factorizations, 48 failed strict pushouts. See seven.json and finite.json.'),(20,'cube','49312 comparison cubes and 13408 rectangles with left homotopy pushout. 441 linear cube maps. See seven.json and linear.json.'),(13,'pull','15 arrows, 9 fibrations, 55 cospans of which 10 lack a literal pullback, all replacements checked. See posets.out.'),(22,'count','499 finite discrete maps with 34 bijections. Connected cyclic covers in degrees 2 to 5 defeat a test at the level of components alone. See supplement.out.'),(2,'covers','The second presentation has determinant one and generates A5. Duplicating the relation gives mod-two Betti numbers 1,1,1.'),(4,'point','Arbitrary complementary changes tested on empty, point, two objects, two parallel arrows and additional component, with disconnected negative controls.'),(8,'lift','107 objects and 867 arrows for the exceptional central lift. Integral differential ranks 106,654,720. All 110 identity lift tests pass.'),(24,'der','Free path graph through length nine has 3069 vertices, 3066 edges and three components. Identifying two length-two histories produces a cycle.')]:
  e=f'E:POLES:G.{num}';ev.append(make(ids[e]['printed_label'],e,'computation or formal certificate',d+' No formal certificate. See records/C2_31 and records/C2_BLIND31.','blind31' if num in (26,20) else 'coordinator'))
 add('NEW_FINDINGS.md','## Chapter 31. Pushout comparisons\n\n'+'\n'.join(notes))
 insert_scopes('\n'.join('|'.join((l,t[0],t[1]))for l,t in sc.items()))
 update(('INVENTORY',inv),('CHECK_EVENTS',ev),('LITERATURE',lit),('SOURCE_TIERS',ti),('PROVENANCE',pr),('READING_FLAGS',fl))
 (r/'receipt.json').write_text(json.dumps(dict(at=now,source=digest(B/'chapters/pushout_recovery.tex'),labels=list(sc),ids=[x['eid'] for x in M],status='Mathematical checks recorded. See production receipt for build and visual review.'),indent=2))
 print(len(inv),len(ev),len(ti),collections.Counter(z['status'] for z in ids.values()).most_common(6))
 subprocess.run([sys.executable,'b/code/build_statement_status.py'],check=True)
