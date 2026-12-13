from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T15:24:13+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_18.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint18';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_17_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,461,1,327,17)
from collections import Counter
assert Counter(t['tier'] for t in tiers)=={'a':30,'d':297}
assert len(inv)==5025 and len(rows('LITERATURE.tsv'))==126
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_12_ROW_STATES.tsv')}
assert len(snap)==5002 and sum(1 for r in original if snap[r['row_id']]['status']!=r['status'])==14
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'ordinal_extension/PRODUCTION.json').read_text())
new=json.loads((ARR/'cofinal/COFINAL_RECEIPT.json').read_text())['original_changes']
new.update(json.loads((ARR/'separation/SEPARATION_RECEIPT.json').read_text())['original_changes'])
assert len(new)==14
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint18.txt').read_text()


out="""# SERIES_BOOK_VI — checkpoint 18

@STAMP@. **Tome B incomplet, travail en cours.** @TELEGRAM@ Tome A à venir.

## 14 décisions depuis le point 17, versions parallèles comprises

@IDS@

## Rectifications et contrôles

- E:INDLOCAL:C.20, deuxième preuve, lignes 97–99. Sur la flèche du signe moins vers le mot vide, le chemin vide est l’entrée et l’identité négative la sortie. La catégorie terminale sans identité marquée bloque ce changement. Dans [2], omettre le composé des deux générateurs marqués bloque l’autre changement. La clôture large ne change pas la localisation.
- E:INDLOCAL:C.10. Le compteur 16 est celui des couples (n,p), 1 ≤ n,p ≤ 4 ; il y a 32 carrés individuels. Les deux formules, sur les sommets et les lettres, les vérifient. E:INDLOCAL:C.11 : le test de finalité ordinaire est établi séparément. Le calcul intégral donne H₁ = ℤ, et le contrôle indépendant sur le doublement tronqué donne les rangs 29 et 469 modulo deux. Une contraction envisagée dans une ébauche n’est pas requise.
- E:INDLOCAL:C.22–23 et E:PATHS:A.4. VII ms. 102, scan 363 ligne 16 : indice incertain dans la transcription ; pour la flèche t_n vers t_{n−1}, la transition part de C_{t_{n−1}} vers C_{t_n}. Au ms. 109 il donne lui-même l’objection à la généralité des pages 99–101 : une base à un objet avec le groupe d’ordre deux donne une source contractile et un but de groupe fondamental d’ordre deux. La comparaison des chemins particuliers reste valable, malgré le doute au ms. 112.
- E:PATHS:C.P5 et E:INDLOCAL:C.5–6 : deux erreurs seraient de promouvoir toute équivalence faible en un inverse modulo transformations et de confondre l’échec de la comparaison avec tous les types et celui de l’associativité pour un seul signe. La couronne contrôle ces deux points (85 chemins, 387 transformations en longueur 6) ; pour un signe deux transformations suffisent sur la colimite entière.
- Travaux non comptés en plus : E:DER_LOCALIZERS:B1 reste ouvert. Une défaillance produirait une classe propre de rétractions d’une seule inclusion dans la localisation ordinaire. Le test de recollement sur S₃ donne 6 classes, contre 3 au point et 1 sans le bord. E:CATHOT:G.17 est à confronter à E:FINMON:thm:C-poset49 (contrôle distinct de 4 703 systèmes par antichaînes de supports, témoin à 49 flèches, facteur 2). La classification entière ne s’en déduit pas. E:INDLOCAL:C.28 : distinguer l’invariance globale et la bijectivité de la comparaison sur tout test ; les lacets de la couronne, d’image finie sur une infinité discrète, ne donnent pas toutes les fonctions. C.14 demande la condition cartésienne et la troncature, pas la bijectivité universelle.

## État

Sur 4 623 entrées, 461 décidées, une ouverte, 4 161 en attente ; 75 idées en sus. 5 025 lignes, 327 énoncés numérotés et 17 rubriques de routine, 126 références. Niveaux : (a) 30, (b) 0, (c) 0, (d) 297. Aucun cas (c), donc aucune recherche de ce type à énumérer. Aucun énoncé de niveau (c) ne figure dans un texte humain que nous détenons ou que nous avons pu ouvrir. Aucune provenance ne repose sur un texte d’IA ; les crédits des modèles sont séparés.

@PAGE@ pages ; journaux finaux : zéro débordement, caractère manquant ou référence non résolue. @VISUAL@ Vérificateur d’origine :

@CHECK@

Pièces utiles : pour E:DER_LOCALIZERS:B1, un théorème assurant la petitesse locale de la localisation ordinaire au but X et au but Y sans hypothèse d’accessibilité, ou un exemple qui viole la borne avec la propriété de relèvement à gauche ; la proposition 4.1 de OWN_RESULTS pour E:FINMON:E4 et E:FINMON:prop:E-R10-audit ; la liste R3 pour E:S2COUNT:TASK.A1. Le travail continue sur le tome B.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values())).replace('@VISUAL@',visual['sample_fr']).replace('@CHECK@',check.strip())
name='SERIES_BOOK_VI_checkpoint_18_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Production and earlier findings\n\nThree new chapter files bring 23 numbered results and 14 original decisions. The 14 propositions, lemmas and theorems in §§3.17–18 concern an original question, B1, which is open. Failures of general hypotheses are distinguished from affirmative results on paths. See records/ordinal_extension/COMPARISON.md, records/cofinal/COMPARISON.md and records/separation/COMPARISON.md. The original 16 in C.10 counts pairs of indices, not individual squares. A draft one-sign proof initially supplied weak equivalence only and has been supplemented by the global two-step comparison. A pilot proof in the finite tests confused nonexistence of a common target with nonexistence of an equalizer: both alternating length-two words map to +-+; see independent_finmon_global/REVIEW.md. New poset and hammock records are not treated as original decisions here. A local proof-heading error in the standalone cylinder draft was corrected before the full builds. There were no protruding boxes or missing characters on the first or last full passes. Both final logs are clear of unresolved references and citations. One hundred pages viewed across both editions, all new sections included, with the enlarged reader spread 307–308 for the passage from ms.109. The 71 library rows correspond to 66 distinct destinations. See records/ordinal_extension/PRODUCTION.json for page selection and the unmodified report in build/tome_done_checkpoint18.txt.\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 18 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n327 numbered statements; 461 decisions; one open, 4,161 awaiting decision plus 75 ideas. Continue B; next review about 15:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4161,'inventory_rows':len(inv),'numbered':327,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_17_historical.json')
js(q,dict(checkpoint=18,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_17_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint18/VALIDATION.json',outgoing=name,sha256s=pdfs))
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
js(H/'CHECKPOINT_18_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




