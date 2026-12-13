from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
import fcntl
lock=(H/'checkpoint41.lock').open('a')
fcntl.flock(lock.fileno(),fcntl.LOCK_EX)
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-11T08:40:36.353559+00:00'),'Regular checkpoint time has not arrived'
STORAGE=Path('/workspace/library-files/SERIES_BOOK_VI_build/new_checkpoints');STORAGE.mkdir(parents=True,exist_ok=True)
ZIP=STORAGE/'SERIES_BOOK_VI_checkpoint_41.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint41';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_40_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]

ideas=[x for x in inv if x['source']=='idea']
idone=sum(bool(x['status']) for x in ideas)
left=sum(not x['status'] for x in original)
assert len(ideas)==106 and len(original)==4623 and len(op)>=6 and len(registry)==17
assert len(inv)==4729+len(tiers)
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_29_ROW_STATES.tsv')}
review=json.loads((ARR/'PROGRESS_REVIEW_29.json').read_text())
assert sha(ARR/'PROGRESS_REVIEW_29_ROW_STATES.tsv')==review['snapshot_sha256']
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
last=json.loads((ARR/'checkpoint40/VALIDATION.json').read_text())
previous={x['row_id']:x for x in rows('records/checkpoint41/PRIOR_40.tsv')}
assert last['original_decisions']==1871 and last['original_open']==12 and last['ideas_pending']==73
parts=[]
for file in sorted(ARR.glob('*/*_RECEIPT.json')):
 z=json.loads(file.read_text())
 if not isinstance(z,dict) or 'original_changes' not in z or z.get('at','')<=last['prepared_at']:continue
 parts.append((z['at'],str(file.relative_to(ARR))[:-len('_RECEIPT.json')]))
parts=[x[1] for x in sorted(parts)]
new={k:v for f in parts for k,v in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes'].items()}
visual=json.loads((ARR/parts[-1].split('/')[0]/'PRODUCTION.json').read_text())
assert set(new)=={x['source_id'] for x in original+ideas if x['status']!=previous[x['row_id']]['status']}
assert all(any(x['row_id']==z['row'] and x['status']==z['status'] and x['source_id']==k and x['printed_label']==z['label'] for x in inv) for k,z in new.items())
delta={x['source_id'] for x in original+ideas if x['status']!=snap[x['row_id']]['status']}
assert delta<=set(new)
ids='\n'.join('- '+k+' — '+u['status']+' ('+u['label']+').' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint41.txt').read_text()
nrefs=len(rows('LITERATURE.tsv'));nlib=len(rows('LIBRARY_LINKS.tsv'));nsi=len(rows('INTEGRATION_LINKS.tsv'))
assert all(visual['after'][k]['pdf_sha256']==pdfs[k+'.pdf']['sha256'] for k in audit['final'])
assert all(visual['reviewed'][k]['length']==pdfs[k+'.pdf']['pages'] for k in audit['final'])
st=f"{len(dec)} décisions sur 4 623 entrées, {len(op)} questions explicitement ouvertes ou partiellement résolues et {left} entrées à examiner. {idone} idées placées sur les 106 du périmètre corrigé. {len(tiers)} énoncés numérotés et {nrefs} références. Les deux éditions ont "+' et '.join(str(x['pages']) for x in pdfs.values())+' pages.'

out=f"""# SERIES_BOOK_VI — point 41

{STAMP}. **Tome B incomplet. La rédaction se poursuit.** {(R/'telegram_summary.txt').read_text().strip()}

## Décisions depuis le point 40

{len(new)} entrées ont changé de statut. Le nombre des décisions a augmenté de {len(dec)-1871}. Depuis la revue 29, {len(delta)} lignes ont changé de statut. Les variantes de preuves et améliorations sans nouvelle attribution ne comptent pas dans le total.

{ids}

## Résultats et contrôles

{(R/'supplement.txt').read_text().strip() if (R/'supplement.txt').exists() else ''}

## Questions encore utiles

La demande concernant l’article d’Isbell de 1974 est close. Pour F.8, un moyen de récupérer les opérations supérieures de l’algèbre des lacets à partir de la catégorie ordinaire, ou un couple d’espaces rationnels finis séparant ces deux données, serait décisif. Pour B-00208, un critère intrinsèque de réalisation par une catégorie finie ou par un monoïde fini serait utile. Pour B-00452, il manque un argument pour TC ⊆ C ∩ W sous les cinq hypothèses lorsque les intervalles forment une classe propre. Pour B-01735, une autre démonstration de XVI 3.6 utilisant seulement la factorisation intrinsèque ferait avancer la question. Pour E:GALOIS:B.14, une preuve de non-annulation dans l’une des deux lignes du théorème 8.57 pour tout spectre à transition finie, ou un exemple propre de ce type, déciderait la question restante. Pour E:INDLOCAL:A3(iii)-unrestricted, il suffirait de décider si, pour ℵ₀ < μ < 𝔠, une résolution dénombrable de S² en dimension deux peut n’admettre que des morphismes triviaux vers tous les groupes parfaits de taille au plus μ résolvant la famille maximale du théorème 14.36.

Pour E.3 et E.4, une famille de systèmes dénombrables qui sépare les deux bornes au-dessous du continu, ou une construction qui conserve la taille du groupe initial dans la plage supérieure, permettrait de dépasser le critère du théorème 17.23.

Pour E:POLES:F.14, reste à décider si la sous-catégorie localisante engendrée par le spectre de cohomologie modulo p est le noyau d’une théorie d’homologie. Le chapitre 29 réduit une éventuelle séparation à un spectre source dénombrable et à une cible orthogonale dont au moins un groupe d’homotopie est de cardinal égal au continu. Pour E:REVLOC:D.2.61, une construction de la correction sur l’espace de lacets infini entier, ou une obstruction au-delà de la cofibre du chapitre 28, ferait avancer le problème.

## État

{st} La revue 29 a enregistré {len(review['qualifying_changes'])} changements. La revue suivante est prévue vers 8 h 46 UTC. Le travail porte toujours sur le tome B.
"""
name='SERIES_BOOK_VI_checkpoint_41_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+f"""

## Technical record

The newly numbered statements and their exact dependencies are in the individual receipts and comparison records. The comparisons with previous statements and the original checks are in {', '.join('records/'+f.split('/')[0] for f in parts)} and the associated independent proof directories. All typographical and annotation checks concern the actual editions. The two editions have {nsi} integration marks each and {nlib} source links in the register. The inventory remains incomplete.

"""+check+'\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 41 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n'+st+' Continue B. Next review about 08:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':left,'ideas_pending':106-idone,'inventory_rows':len(inv),'numbered':len(tiers),'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_40_historical.json')
js(q,dict(checkpoint=41,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_40_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint41/VALIDATION.json',outgoing=name,sha256s=pdfs))
members=[]
with zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(ROOT.rglob('*')):
  if 'luatex-cache' in p.parts:continue
  if not p.is_file() or p.is_symlink() or p.suffix in {'.zip','.pyc'} or '__pycache__' in p.parts:continue
  rel=p.relative_to(ROOT)
  if len(rel.parts)==1 and re.fullmatch(r'SERIES_BOOK_VI_checkpoint_\d+_out\.md',p.name) and p.name!=name:continue
  assert 'TOME_VI_A' not in rel.parts
  assert p.name not in {'Der-ChII-234.pdf','Wu1995_JamesHopf_v1.pdf','ChenWu2013_LoopDecomposition.pdf'}
  z.write(p,str(Path('SERIES_BOOK_VI')/rel));members.append(str(rel))
with zipfile.ZipFile(ZIP) as z:
 assert z.testzip() is None
 for n,v in pdfs.items():assert hashlib.sha256(z.read('SERIES_BOOK_VI/TOME_VI_B/'+n)).hexdigest()==v['sha256']
 assert z.read('SERIES_BOOK_VI/'+name)==(H/name).read_bytes()
result={'zip':str(ZIP),'bytes':ZIP.stat().st_size,'sha256':sha(ZIP),'files':len(members),'out':str(H/name),'out_bytes':(H/name).stat().st_size,'out_sha256':sha(H/name),'pdfs':pdfs,'prepared_at':STAMP}
js(H/'CHECKPOINT_41_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))















