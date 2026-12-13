from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T19:54:21.090709+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_24.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint24';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_23_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]

ideas=[x for x in inv if x['source']=='idea']
idone=sum(bool(x['status']) for x in ideas)
left=sum(not x['status'] for x in original)
assert len(ideas)==106 and len(original)==4623 and len(op)==2 and len(registry)==17
assert len(inv)==4729+len(tiers)
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_17_ROW_STATES.tsv')}
review=json.loads((ARR/'PROGRESS_REVIEW_17.json').read_text())
assert sha(ARR/'PROGRESS_REVIEW_17_ROW_STATES.tsv')==review['snapshot_sha256']
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
parts=['vector23/VECTOR','ideas24/IDEAS']
for f in ['uniform24/UNIFORM','averaging24/AVERAGING','reachability24/REACH']:
 if (ARR/(f+'_RECEIPT.json')).exists():parts.append(f)
new={k:v for f in parts for k,v in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes'].items()}
visual=json.loads((ARR/parts[-1].split('/')[0]/'PRODUCTION.json').read_text())
assert len(new)==len(dec)+idone-889
assert all(any(x['row_id']==z['row'] and x['status']==z['status'] and x['source_id']==k and x['printed_label']==z['label'] for x in inv) for k,z in new.items())
delta={x['source_id'] for x in original+ideas if x['status']!=snap[x['row_id']]['status']}
assert delta=={k for f in parts if f not in review['receipts'] for k in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes']}
ids='\n'.join('- '+k+' — '+u['status']+' ('+u['label']+').' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint24.txt').read_text()
nrefs=len(rows('LITERATURE.tsv'));nlib=len(rows('LIBRARY_LINKS.tsv'));nsi=len(rows('INTEGRATION_LINKS.tsv'))
assert all(visual['reviewed'][k]['length']==pdfs[k+'.pdf']['pages'] for k in audit['final'])
st=f"{len(dec)} décisions sur 4 623 entrées, deux questions explicitement ouvertes et {left} entrées à examiner. {idone} idées placées sur les 106 du périmètre corrigé. {len(tiers)} énoncés numérotés et {nrefs} références. Les deux éditions ont "+' et '.join(str(x['pages']) for x in pdfs.values())+' pages.'

out=f"""# SERIES_BOOK_VI — point 24

{STAMP}. **Tome B incomplet. La rédaction se poursuit.** {(R/'telegram_summary.txt').read_text().strip()}

## Décisions depuis le point 23

{len(new)} attributions nouvelles dans les sources, dont {idone-1} idées. La revue 17 a constaté {len(review['qualifying_changes'])} changements depuis la revue 16. {len(delta)} autres décisions ont suivi la revue 17. Une vérification de plus ou une amélioration de borne ne compte pas comme nouvelle ligne.

{ids}

## Résultats et contrôles

- Dans les espaces vectoriels ordonnés, le test pour un corps fini de caractéristique deux est l’inversibilité de 2 dans l’anneau de coefficients. En caractéristique quelconque, inverser la taille du corps suffit. L’obstruction binaire porte sur de véritables plongements. La torsion intégrale d’ordre deux est dans la colimite ordinaire. Le cas 610.3 n’a pas de ligne d’intégration distincte. Pour le critère sur les coefficients, le numéro 1.3 du volume antérieur correspond au théorème 1.1 du texte 2611.01430v1.
- Les théorèmes 1.241 et 1.242 précisent les bornes de ce texte. Pour les sept plans de l’espace binaire de dimension trois, le minimum effectif vaut 1 dans huit classes et 2 dans les vingt-deux autres. Les anciennes bornes 16 et 4 étaient justes. La vérification directe des 14 037 coefficients donne le minimum dans 24 classes. La preuve par transport d’ordres naturels tranche les six autres. Sur 7 056 identités de transport, omettre la permutation à la source donne 5 880 échecs. Deux exemples supplémentaires se vérifient chacun sur cinq termes. Le second contrôle de la moyennabilité corrige, dans sa propre rédaction préparatoire, le côté du stabilisateur. Si h et h′ coïncident sur P, c’est h⁻¹h′ qui fixe P.
- Notre recensement omettait des cotes suivies d’une espace au lieu d’une barre oblique. Le contrôle des 213 lignes du premier projet a rétabli 31 lignes du B, portant le total des idées de 75 à 106. Aucune n’a été tranchée par cette opération. D30 est depuis placé pour la partie 157-4. À la page manuscrite 117, vue 243, la réciproque de Loc 4 échoue pour les équivalences faibles des espaces classifiants. La base acyclique non contractile des deux cônes le vérifie. La ligne 6 répète X, avec une lecture incertaine du second symbole. Aucun changement de transcription. La condition de troncature en un degré positif se teste sur les catégories de revêtement universel. Le cas d’un groupe non trivial distingue la condition au degré zéro.
- Le renvoi au théorème A de Quillen est à la page 93 du livre, 85 du tirage lié, et le théorème B à la page 97, 89 du tirage. La preuve de la remarque 1.235 est séparée de son énoncé pour que le contrôle de présence la repère.
{(R/'supplement.txt').read_text().strip() if (R/'supplement.txt').exists() else ''}

## Questions encore utiles

Le retour FINMON_CP2_checkpoint_27_20261126T0120Z, en particulier sections/base_reductions.tex, permettrait de comparer les états du dossier. Pour B-00208, un critère intrinsèque de réalisation par une catégorie finie ou par un monoïde fini serait utile. Pour B-00452, il manque un argument pour TC ⊆ C ∩ W sous les cinq hypothèses lorsque les intervalles forment une classe propre. Pour la lecture de Loc 4, un agrandissement du début de la ligne 6 de 157-4, vue 243, permettrait de vérifier le second X.

## État

{st} La revue suivante est prévue vers 20 h 46 UTC. Le tome A reste fermé.
"""
name='SERIES_BOOK_VI_checkpoint_24_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+f"""

## Technical record

The newly numbered statements and their exact dependencies are in the individual receipts and comparison records. See records/vector23, records/ideas24 and the independent proof records. The restart followed a truncated auxiliary label. It did not change the text. The structural flag for rem:ov23-bounds was repaired by separating and expanding the proof. The final log checks and page review refer to the two actual PDFs in this package. The page sample, every relevant repair and the annotation checks are recorded in the production records. Both editions have {nsi} integration labels and the linking register has {nlib} entries. The earlier filteredness example and the two mass upper bounds are distinguished from the later stronger theorem. The inventory still requires the assignments in the latest dated ledger. The compilation and layout checks do not close the tome.

"""+check+'\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 24 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n'+st+' Continue B. Next review about 20:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':left,'ideas_pending':106-idone,'inventory_rows':len(inv),'numbered':len(tiers),'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_23_historical.json')
js(q,dict(checkpoint=24,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_23_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint24/VALIDATION.json',outgoing=name,sha256s=pdfs))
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
js(H/'CHECKPOINT_24_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))





