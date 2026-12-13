from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T20:39:21.840451+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_25.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint25';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_24_out.md'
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
parts=['averaging24/AVERAGING','reachability24/REACH']
for f in ['towers25/TOWERS','assembly25/ASSEMBLY','cuts25/CUTS']:
 if (ARR/(f+'_RECEIPT.json')).exists():parts.append(f)
new={k:v for f in parts for k,v in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes'].items()}
visual=json.loads((ARR/parts[-1].split('/')[0]/'PRODUCTION.json').read_text())
assert len(new)==len(dec)+idone-902
assert all(any(x['row_id']==z['row'] and x['status']==z['status'] and x['source_id']==k and x['printed_label']==z['label'] for x in inv) for k,z in new.items())
delta={x['source_id'] for x in original+ideas if x['status']!=snap[x['row_id']]['status']}
assert delta=={'VI-col-akr'}|{k for f in parts if f not in review['receipts'] for k in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes']}
ids='\n'.join('- '+k+' — '+u['status']+' ('+u['label']+').' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint25.txt').read_text()
nrefs=len(rows('LITERATURE.tsv'));nlib=len(rows('LIBRARY_LINKS.tsv'));nsi=len(rows('INTEGRATION_LINKS.tsv'))
assert all(visual['reviewed'][k]['length']==pdfs[k+'.pdf']['pages'] for k in audit['final'])
st=f"{len(dec)} décisions sur 4 623 entrées, deux questions explicitement ouvertes et {left} entrées à examiner. {idone} idées placées sur les 106 du périmètre corrigé. {len(tiers)} énoncés numérotés et {nrefs} références. Les deux éditions ont "+' et '.join(str(x['pages']) for x in pdfs.values())+' pages.'

out=f"""# SERIES_BOOK_VI — point 25

{STAMP}. **Tome B incomplet. La rédaction se poursuit.** {(R/'telegram_summary.txt').read_text().strip()}

## Décisions depuis le point 24

{len(new)} attributions nouvelles dans les sources, dont {idone-5} idées. La revue 17 mesurait les évolutions par rapport à la revue 16. Depuis la revue 17, {len(delta)} lignes ont changé de statut, y compris VI-col-akr déjà compté au point 24. Aucune attribution supplémentaire pour les variantes de preuves ou les améliorations de bornes.

{ids}

## Résultats et contrôles

- La proposition 1.259 complète E:FREX:C.14. Les huit tableaux du triangle se reproduisent. Pour le minimum du support entier avec les trois marginales prescrites modulo p, on obtient 1 + ⌈3 log₃ p⌉ ≤ m(p) ≤ 5 ⌊log₂ p⌋ et m(p) ≤ (3 + o(1)) log₂ p. Seuls les poids sont réduits. Un mineur divisible par p impose la borne inférieure. Les arbres binaires puis les chaînes d’additions donnent les bornes supérieures. Deux dérivations ont été enregistrées séparément, avec contrôles sur 303 et 171 nombres premiers.
- Le profil de VI-col-profile était indiqué sous 1.4 et 14.4. Les deux descriptions se retrouvent en 1.263. Les preuves des exemples A.7 et A.8, sans emplacement dans le tableau initial, sont dans la section A du texte complet. Les implications rejetées concernent les réciproques de A.3, la déduction de l’exactitude rationnelle à partir des corps premiers finis et le cas impair des rotations de classes. Les contre-exemples sont démontrés. Les contrôles portent notamment sur les restrictions de primitives, les barres de groupes cycliques et la rotation libre.
- Pour 157-2, VII, la comparaison de la page 103 entre tranche et préordre peut échouer. Au contraire, dans le cas des types de chemins, la prévision négative de la page 112 est écartée dans la catégorie homotopique des espaces. L’assertion plus forte en homotopie catégorique échoue sur des bras de longueurs croissantes. Pour la page 139, le second morphisme de la factorisation est une équivalence faible exactement lorsque le morphisme initial en est une. La construction par chemins ne garantit pas les deux classes de Thomason. La copie naïve du rembourrage entre étages distincts échoue au test de la première arête. La preuve emploie la suite finale des relèvements terminaux. Cinq lectures sont signalées sans changement de transcription.
- Dans la preuve du théorème 4 de Tabachnikov, p. 126, les degrés ne suffisent pas à reconnaître une sphère à homéomorphisme près. Le contre-test a quatre demi-disques sur la couture. Le théorème est vrai. Le lemme 4.196 identifie les deux boules par les moments.
- Rectifications de rédaction en cours. Le support d’une orbite de coupures doit être le plus petit support fort dans l’illustration par un stabilisateur. Le singleton a tous les supports. Dans la seconde preuve pour une base exacte, on compose chaque flèche verticale vers une cible commune avant de les comparer. Dans la version préparatoire de C.7, le noyau rationnel ne peut être supprimé objet par objet. Il s’annule après colimite. Le renvoi au préprint de Treumann vise son exemple 1.4. Pour E.1, l’application nulle est naturelle. C’est l’injection du sous-groupe d’obstruction qui ne se prolonge pas en général, déjà pour le groupe cyclique d’ordre quatre. Ces dossiers ne comptent dans les attributions que si leurs identifiants figurent plus haut.

{(R/'supplement.txt').read_text().strip() if (R/'supplement.txt').exists() else ''}

## Questions encore utiles

Le retour FINMON_CP2_checkpoint_27_20261126T0120Z, en particulier sections/base_reductions.tex, permettrait de comparer les états du dossier. Pour B-00208, un critère intrinsèque de réalisation par une catégorie finie ou par un monoïde fini serait utile. Pour B-00452, il manque un argument pour TC ⊆ C ∩ W sous les cinq hypothèses lorsque les intervalles forment une classe propre. Pour la lecture de Loc 4, un agrandissement du début de la ligne 6 de 157-4, vue 243, permettrait de vérifier le second X.

## État

{st} La revue suivante est prévue vers 20 h 46 UTC. Le tome A reste fermé.
"""
name='SERIES_BOOK_VI_checkpoint_25_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+f"""

## Technical record

The newly numbered statements and their exact dependencies are in the individual receipts and comparison records. The comparisons with previous statements and the original checks are in records/averaging24, records/reachability24 and the associated independent proof directories. All typographical and annotation checks concern the actual editions. The two editions have {nsi} integration marks each and {nlib} source links in the register. The inventory remains incomplete.

"""+check+'\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 25 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n'+st+' Continue B. Next review about 20:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':left,'ideas_pending':106-idone,'inventory_rows':len(inv),'numbered':len(tiers),'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_24_historical.json')
js(q,dict(checkpoint=25,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_24_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint25/VALIDATION.json',outgoing=name,sha256s=pdfs))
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
js(H/'CHECKPOINT_25_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))





