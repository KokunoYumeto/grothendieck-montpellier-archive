from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T13:54:06+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_16.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint16';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_15_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,286,1,277,17)
from collections import Counter
assert Counter(t['tier'] for t in tiers)=={'a':26,'d':251}
assert len(inv)==4975 and len(rows('LITERATURE.tsv'))==116
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_11_ROW_STATES.tsv')}
assert len(snap)==4975 and all((snap[r['row_id']]['status'],snap[r['row_id']]['printed_label'])==(r['status'],r['printed_label']) for r in inv)
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'stage_tests/PRODUCTION.json').read_text())
new=json.loads((ARR/'large_groups/LARGE_GROUPS_RECEIPT.json').read_text())['original_changes']
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint16.txt').read_text()

out="""# SERIES_BOOK_VI — checkpoint 16

@STAMP@. **Tome B incomplet, travail en cours.** @TELEGRAM@ Le tome A n’est pas entamé.

## Quinze décisions depuis le point 15

@IDS@

## Résultats et rectifications

- E:CATHOT:B.4. La négation dans la fiche est démontrée. La réfutation vise l’adjoint général et la première enveloppe proposés en 157-2, V, ms. 37 et 42–43. Pour un représentant petit fixé, un groupe alterné de support fini assez grand donne une seule classe du côté de la catégorie et deux du côté de K(Z/2,2). Correction : le critère par les groupoïdes en 4.115 ; obstruction 4.127 et généralisation 4.125. Pour la preuve stable, conserver le seuil huit et les exceptions antérieures. Les contrôles distinguent commutateur −1 et +1 et les 1 360 mots stables de leurs variantes qui s’annulent.
- E:GALOIS:B.9–12. La comparaison des cylindres exige le recollement homotopique. La variante non simplement connexe du test de 4.124 échoue ; les tests indépendants donnent 121 classes pointées dans l’exemple à cible BA5. Le calcul des composantes pour les ind-objets conserve les entrelaceurs.
- E:DER_LOCALIZERS:B1 reste ouvert. Les résultats 3.28–38 ne comptent pas pour onze décisions supplémentaires. Une seule génération par intervalles ne force pas une borne uniforme des opérations binaires. Sur les 21 fourches, quatre échecs ; sur le carré, trois opérations sur quatre manquent des arêtes. Le contrôle ordinal requiert les stabilisateurs.
- Neuf observations de lecture VII et IX, dont une omission certaine, 157-3, scan 024, l. 35, IX ms. 22 : restituer la ligne de la boucle et « ou de » devant la suspension. Contrôle : deux lignes sur l’image et dans la version anglaise, un seul membre et une esperluette isolée en français. Les huit autres observations et leurs tests sont détaillés par ligne dans READING_FLAGS.tsv. Le texte fourni reste intact.
- CATHOT F, lignes 3–5, F.2–3, à propos des tests d’E.12 : pour les témoins choisis lire « engendrée comme sous-catégorie pleine par » au lieu de « contenant ». Si l’on ajoute comme test le classifiant du groupe dénombrable des permutations à support fini, son identité détecte le décalage non surjectif. Pour une famille petite plus grande, agrandir la borne de support. Le texte du tome restreint déjà ces témoins à leur bon domaine.
- Dans les notes de reprise de ce travail, la concordance provisoire des numéros de 4.25 est remplacée par records/rigid_variants/COMPARISON.md. Dix-sept passages ajoutés sans renumérotation.

## État

Revue 11 : quinze changements réels ; aucune heure consécutive sans mouvement. Sur 4 623 entrées : 286 décidées, une ouverte, 4 336 en attente ; 75 idées en sus. 4 975 lignes d’inventaire ; 277 énoncés numérotés et 17 rubriques de routine, 116 références. Niveaux : (a) 26, (b) 0, (c) 0, (d) 251. Aucun cas (c), donc aucune recherche de ce type à énumérer. Aucun énoncé de niveau (c) ne figure dans un texte humain que nous détenons ou que nous avons pu ouvrir. Aucune provenance ne repose sur un texte d’IA ; les crédits des modèles sont séparés.

@PAGE@ pages ; journaux finaux : zéro débordement, caractère manquant ou référence non résolue. @VISUAL@ Vérificateur d’origine :

@CHECK@

Pièces utiles : pour E:DER_LOCALIZERS:B1, une preuve du passage des cinq axiomes à l’inclusion des cofibrations triviales dans les équivalences sans hypothèse d’accessibilité, ou un contre-exemple ; la proposition 4.1 de OWN_RESULTS pour E:FINMON:E4 et E:FINMON:prop:E-R10-audit ; la liste R3 pour E:S2COUNT:TASK.A1. Le travail continue sur le tome B.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values())).replace('@VISUAL@',visual['sample_fr']).replace('@CHECK@',check.strip())
name='SERIES_BOOK_VI_checkpoint_16_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Production and earlier findings\n\nBefore the last build, one 1.19577 pt overrun at a Hatcher citation was corrected in the text. Final count zero in both editions; no missing characters or unresolved references. The initial passes in the following audit already include this reflow. All 63 printed-entry rows were matched to the current auxiliary file. There are 58 distinct results-library destinations. The unmodified checker counts the required links against the CC0 GitHub rule. The 7 findings remain visible. See records/stage_tests/PRODUCTION.json for exact page numbers and records/large_groups/COMPARISON.md for the hypotheses and independent repairs. No new published-source error attributed.\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 16 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n277 numbered statements; 286 decisions; one open, 4,336 awaiting decision plus 75 ideas. Continue B; next review about 14:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4336,'inventory_rows':len(inv),'numbered':277,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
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
js(H/'CHECKPOINT_16_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




