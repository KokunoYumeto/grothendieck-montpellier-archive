from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T13:09:05+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_15.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint15';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

D=H/'second_recovery';ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
for n in [13,14]:
 p=D/f'SERIES_BOOK_VI_checkpoint_{n}_out.md'
 shutil.copyfile(p,hist/p.name)
for p in ROOT.glob('SERIES_BOOK_VI_checkpoint_*_out.md'):
 if p.name.endswith('13_out.md') and sha(hist/p.name)==sha(p):p.unlink()
files=[]
for src,dst in [('height_referee','independent_height_review'),('rigid_blind','independent_rigid_review'),('higher_cathot','independent_higher_cathot'),('reflections','independent_reflections'),('supplementary_nul_continuation','independent_primary_second_recovery'),('b1_coslices','independent_coslice_review'),('coslice_blind','independent_coslice_blind')]:
 for p in sorted((D/src).rglob('*')):
  if not p.is_file() or p.is_symlink() or p.suffix.lower() in ('.pyc','.zip','.pdf','.html','.png','.jpg','.otf','.deb') or '__pycache__' in p.parts:continue
  target=ARR/dst/p.relative_to(D/src);target.parent.mkdir(exist_ok=True,parents=True)
  if not target.exists() or sha(target)!=sha(p):shutil.copyfile(p,target)
  files.append(dict(path=str(target.relative_to(B)),sha256=sha(target)))
js(R/'RESTORED_FILES.json',files)
notes=sorted(ARR.rglob('RECOVERED_FROM_AGENTS.md'))
with (ROOT/'RECOVERED_FROM_AGENTS.md').open('a') as g:
 g.write('\n\n# Second workspace deletion, 10 December 2026\n\nThe original 13 is intact. The first post-loss restoration based on 07 was superseded on receipt of the verified 13. The new author packets below are identified by source. Historical claims in the packets do not substitute for the restored inventory.\n')
 for p in notes:
  if 'independent_' in str(p):
   g.write('\n## '+str(p.relative_to(ROOT))+'\n\n'+p.read_text()+'\n')
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,271,1,257,17)
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_10_ROW_STATES.tsv')}
assert len(snap)==4698 and all((s['historical_state10'],s['label10'])==(r['status'],r['printed_label']) for r in inv if (s:=snap.get(r['row_id'])))
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'relations/PRODUCTION.json').read_text())
new=json.loads((ARR/'relations/RELATIONS_RECEIPT.json').read_text())['original_changes']
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint15.txt').read_text()

out="""# SERIES_BOOK_VI — checkpoint 15

@STAMP@. **Tome B incomplet, travail en cours.** @TELEGRAM@ Le tome A attend son tour.

## Vingt décisions depuis le point 14

@IDS@

## Résultats, corrections et tests

- Montpellier 157-2, chapitre V, ms. 37–42 : le critère par les unités exige l’adjoint. Le foncteur représentable descend sous une hypothèse plus faible. Un adjoint à droite général devrait représenter le type de la sphère de dimension deux, ce que le test de taille exclut. Sur le scan 042, lignes 32–33, lire la flèche de Ψ de la catégorie primée vers la non primée ; l’adjonction imprimée en dessous l’impose. Ligne 40, garder le même indice cible j dans la colimite. Un nouveau téléchargement a échoué (HTTP 503) ; distinction entre le contrôle antérieur de l’image et la relecture actuelle des deux transcriptions.
- Pour E:CATHOT:C.5–6, la demi-droite alternée exclut l’adjoint de l’inclusion de la sous-catégorie locale et l’ordre fibrant à identité isolée exclut le seul critère de contractilité. Pour E.17 on garde l’indice original. Pour E:INDLOCAL:B.2 la borne commune permet de traiter toutes les relations entre les étages, même pour un diagramme non filtrant. Le test négatif sur le diagramme en V donne deux classes avant complétion et trois après ; le témoin à 28 flèches impose de contrôler les foncteurs intermédiaires du zigzag. Pour E.18 les réunions doivent être locales dans le critère de 4.120 ; le décalage du groupe symétrique à support fini témoigne de la différence avec la localité des étages.
- La série à chiffres binaires alternés fournit bien une classe non nulle, mais son triple est entier. Les positions factorielles assurent l’ordre infini. Les résultats sur les opérations portent sur l’inférence à partir des tests ; le contre-exemple ne réfute pas l’associativité de la concaténation des chemins de Moore.
- Après la seconde perte de l’environnement, le point 13 a été contrôlé par son empreinte et ses 3 258 fichiers. Le message 14, joint au dossier de reprise, énumère les 54 autres décisions et les rectifications correspondantes. Elles ne sont pas recomptées. La revue 10 interrompue a été reconstituée à 12:55:55 UTC : 74 changements depuis la revue 09, zéro revue consécutive sans mouvement. Les 4 698 statuts et renvois des lignes originales et des idées concordent avec cette comparaison. Les nouvelles éditions sont des reconstructions, pas les PDF perdus. Certaines preuves supplémentaires et pièces de contrôle restent à réintégrer. Pas de décision nouvelle pour les dossiers de travail séparés.

## État et pièces utiles

4 623 entrées d’index : 271 décidées, une ouverte, 4 351 en attente ; 75 idées en sus. 257 énoncés numérotés, 17 rubriques de routine, 111 références. Accès et composition : (a) 25 (b) 0 (c) 0 (d) 232. Aucun cas (c), donc aucune recherche de ce type à énumérer et aucune entrée (c) énoncée dans un texte humain conservé ou accessible. Aucune provenance ne repose sur du matériel d’IA ; crédits des modèles séparés.

@PAGE@ pages ; journaux finaux : zéro débordement, caractère manquant ou référence non résolue. @VISUAL@ Vérificateur d’origine :

@CHECK@

Pièces utiles : pour E:DER_LOCALIZERS:B1, une preuve du passage des cinq axiomes à l’inclusion des cofibrations triviales dans les équivalences sans hypothèse d’accessibilité, ou un contre-exemple ; la proposition 4.1 de OWN_RESULTS pour E:FINMON:E4 et E:FINMON:prop:E-R10-audit ; la liste R3 pour E:S2COUNT:TASK.A1. Le travail continue sur le tome B.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values())).replace('@VISUAL@',visual['sample_fr']).replace('@CHECK@',check.strip())
name='SERIES_BOOK_VI_checkpoint_15_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Production and earlier findings\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 15 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n257 numbered statements; 271 decisions; one open, 4,351 awaiting decision plus 75 ideas. No new movement from restoration. Continue B, next review about 13:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4351,'inventory_rows':len(inv),'numbered':257,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'authored_files_copied':len(files)}
js(R/'VALIDATION.json',receipt)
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
js(H/'CHECKPOINT_15_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




