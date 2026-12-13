from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T12:24:04+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_14.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint14';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))
manifest=[];excluded=[]
def copy_own(src,dst):
 for p in sorted(src.rglob('*')):
  if p.is_symlink():excluded.append({'file':str(p),'reason':'symlink not followed'});continue
  if not p.is_file():continue
  rel=p.relative_to(src);reason=None
  if p.suffix in {'.zip','.pyc'} or '__pycache__' in p.parts:reason='prior archive or reproducible cache'
  elif set(rel.parts)&{'tex-check','reviewtmp','texcheck','luatex-cache','texmf','texmf-var','texmf-dist','texmf-cache','cache','var','primary_ii','primary_pages','primary','texmfcache','texmfvar','texmfconfig','texbuild'}:reason='unchanged human primary PDF, page rendering, or text extraction'
  elif src.name=='strict_source_review' and (p.suffix in {'.html','.txt'} or p.name in {'STRICT_EVIDENCE.json','source_3.json'}):reason='unchanged HTML, source extraction or verbatim extracts; historical analysis and metadata only'
  elif p.suffix in {'.html','.htm','.djvu','.epub'}:reason='source HTML or book'
  elif src.name in ('independent_split_review','independent_proper_class_review') and (p.name.endswith('.statement.tex') or (p.suffix in {'.txt','.xml','.xhtml','.gz'} and not p.name.endswith('SHA256.txt'))):reason='reconstructible statement from the supplied index or paper access, not the proof'
  elif src.name=='independent_actions_review' and p.name=='statements.txt':reason='reproducible statement selection; retain the selector'
  elif p.name=='MayPonto_111_116.txt':reason='unchanged human primary text extraction'
  elif p.name in {'permutation_check','permutation_minimal'} or (p.stat().st_mode & 0o111 and not p.suffix):reason='rebuildable executable'
  elif p.suffix=='.pdf':reason='source or intermediate PDF outside the two current manuscript editions'
  elif p.suffix in {'.png','.jpg'}:reason='reproducible full-page inspection rendering'
  if reason:excluded.append({'file':str(p),'reason':reason});continue
  q=dst/rel;q.parent.mkdir(parents=True,exist_ok=True)
  if not q.exists() or sha(p)!=sha(q):shutil.copy2(p,q)
  assert sha(p)==sha(q)
  manifest.append({'source':str(p),'saved':str(q.relative_to(ROOT)),'bytes':q.stat().st_size,'sha256':sha(q)})
copy_own(H/'recovery_after_outage',B/'records/recovery_20261210/agents')
copy_own(H/'independent_moore_review',B/'records/moore_finite_part/independent')
copy_own(H/'independent_hopf_review',B/'records/independent_hopf_review')
copy_own(H/'independent_witness_review',B/'records/independent_witness_review')
for d in ['independent_product_review','strict_source_review','independent_prufer_review','independent_monoids_review','independent_actions_review','independent_weight_nine_review','independent_patch_review','independent_finite_tests_review','independent_s2_review','independent_word_standalone','independent_proper_class_review','independent_split_review','independent_stages_referee','independent_envelope_review','independent_height_review','independent_rigid_review','independent_coslice_review','independent_coslice_blind']:
 copy_own(H/d,B/'records'/d)
copy_own(H/'independent_totality_review',B/'records/total_action_chapter/independent')
copy_own(H/'production_visual_review_20261210',B/'records/production_visual_review_20261210')
for n in ['editorial_ii3','editorial_ii5','editorial_ii6']:
 copy_own(H/'recovery_after_outage/editorial_galois'/n,B/'records'/n)
shutil.copy2(__file__,B/'code/build_checkpoint14.py')
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
for p in ROOT.glob('SERIES_BOOK_VI_checkpoint_*_out.md'):
 if p.name!='SERIES_BOOK_VI_checkpoint_14_out.md':shutil.copy2(p,hist/p.name)
js(R/'AUTHORED_COPY_MANIFEST.json',manifest);js(R/'EXCLUDED_INPUTS_AND_RENDERINGS.json',excluded)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert len(original)==4623 and len(dec)==251 and len(op)==1 and len(tiers)==248 and len(registry)==17
assert len(rows('PROVENANCE.tsv')[0])==9
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name;d=fitz.open(p);pdfs[name]={'pages':len(d),'bytes':p.stat().st_size,'sha256':sha(p)}
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text());assert audit['build_success'] and audit['typesetting_log_gate']
for stem in ['TOME','TOME_WITH_HIS_TEXT']:assert audit['final'][stem]['pdf_sha256']==pdfs[stem+'.pdf']['sha256']
check=(B/'build/tome_done_checkpoint14.txt').read_text();assert 'not complete: 7 problems' in check
visual=json.loads((B/'records/rigid/PRODUCTION.json').read_text())
adm=json.loads((B/'records/rigid/RIGID_RECEIPT.json').read_text());wa=json.loads((B/'records/height/HEIGHT_RECEIPT.json').read_text())
new={**wa['original_changes'],**adm['original_changes']};assert len(new)==54
assert len(rows('LIBRARY_LINKS.tsv'))==62
assert len(rows('LITERATURE.tsv'))==110
assert len(inv)==4946 and len(op)==1
tele=json.loads((ROOT/'records/TELEGRAM_CP14.json').read_text())
if tele.get("fetch"):assert not json.loads(tele['fetch']['content'])['files']
assert [p['pages'] for p in pdfs.values()]==[269,272]
assert len(rows('STATEMENT_STATUS.tsv'))==249
review=json.loads((B/'records/PROGRESS_REVIEW_09.json').read_text())
assert review['original_decisions']==197 and len(dec)-review['original_decisions']==len(new)
from collections import Counter
assert Counter(x['tier'] for x in tiers)==dict(a=23,d=225)
ids='\n'.join('- '+e+' — '+v['status']+' ; '+v['label']+'.' for e,v in new.items())

out=r'''# SERIES_BOOK_VI — checkpoint 14

@STAMP@. **Tome B incomplet.** Dossier des télégrammes inaccessible : erreurs internes répétées en lecture et en énumération. Aucun message traité, présence inconnue. Le tome A attend son tour.

## 54 décisions distinctes depuis le point 13

@IDS@

## Rectifications et épreuves

- Le message précédent appelait lemme le corollaire 1.2.6 de Hovey, p. 11. L'édition portait déjà la bonne désignation. En E:CATHOT:F.10 et F.12, « Refuted » vise les prétentions positives de fidélité et de plénitude. Les énoncés négatifs sont démontrés. Le seul exemple d'une homotopie en degré supprimé dans le dossier 211 ne prouverait rien dans un degré conservé. Les calculs 4.83–85 testent les degrés conservés. Le témoin binaire périodique a son triple entier ; pour l'ordre infini dans le quotient, prendre les positions factorielles. La troncature commute ici au produit fibré sur une base déjà tronquée : deux points au-dessus de \(K(\mathbb Z,n)\) excluent la généralisation arbitraire. Ne pas transférer automatiquement la minimalité du défaut de surjectivité aux tests par catégories finies.
- Montpellier 157-2, V ms. 44–49 : la finitude d'un seul des représentants ne suffit pas à l'unicité (point et clôture alternée infinie). Même des étages finis pleins, locaux et fibrants permettent un décalage ind-identique qui omet une transposition sur la réunion. Le test de recollement peut échouer avec trois pas uniformes ; une autre construction impose exactement \(n\) pas à l'étage \(n\), à cible fibrante fixe.
- La question de E:CATHOT:E.6, reprise en SA32-100256 et C-SA32-100132, est tranchée par E:INDLOCAL:D.19. Fibrance seule : rétraction stricte dans la classe des espaces, mais la classe catégorique peut être interdite par une identité isolée ; localité seule : aucune rétraction dans l'exemple à neuf sommets, sur les 729 affectations ; les deux hypothèses ensemble donnent la classe demandée. D.U1 et D.U2 sont donc des identifiants historiques, non des questions encore ouvertes. Les textes récupérés du projet sont comparés dans les notices de lecture.

- I.9b : dans l'ordre fini il faut répéter la dernière entrée, sinon la fourche à maximum paraît rigide. Raptis 2.2 p. 215 : cornes en degré au moins 1, pas 0 (vide vers point). Lire Thomason 5.3(3) et 5.4 p. 322 avec la correction de Cisinski 1999, proposition 2 p. 231, sur les pseudo-Dwyer ; exemple p. 229, ensembles de flèches de tailles 1 et 2.
- E:REVLOC:D.2.56 : préciser \(S=\xi_1 b+N_{u^2v}+N_{uw}\) (repères explicites dans cover_edge). Le brouillon de Hatcher réserve la dérivation après la première différentielle, section de Serre p. 26 ; preuve cellulaire filtrée fournie pour ce cas. Propositions de preuve séparées sans admission : E:REVLOC:D.2.56,58,59,50,52 ; partiels D.2.45b–c,49c,55a,57a,61a–b ; 759 monômes unité incluse et non 737. Treize propositions de réduction pour E:DER_LOCALIZERS:B1 restent isolées, question ouverte.

## État et pièces utiles

Sur 4 623 lignes originales, 251 décidées, une ouverte, 4 371 en attente ; 75 idées en sus. 248 énoncés, 17 rubriques de routine, 110 notices. Accès et composition : (a) 23 (b) 0 (c) 0 (d) 225. Aucun cas (c), donc aucune recherche de ce type à énumérer et aucune entrée (c) énoncée dans un texte humain conservé ou accessible. Aucune provenance ne repose sur du matériel d’IA ; crédits des modèles séparés.

269 et 272 pages ; 30 pages contrôlées dans chaque édition et agrandissement de la p. physique 197 du lecteur. Journaux finaux sans débordement ni caractère manquant. Erreur intermédiaire, tableau ligne 462 : [12,T] lu comme mesure, corrigé par des accolades. Vérificateur intact : not complete, 7 problèmes ; 4 446 lignes sur cinq champs, 4 412 sur le motif, 57 destinations obligatoires pour 62 lignes de liens. 584 événements de contrôle, quatre traces éditoriales déplacées. Revue 09 : 197 décisions ; prochaine vers 12:46 UTC.

Pièces utiles : OWN_RESULTS proposition 4.1 pour E:FINMON:E4 et E:FINMON:prop:E-R10-audit, liste R3 pour E:S2COUNT:TASK.A1, preuve des cinq axiomes sans accessibilité pour B1. Le travail continue.
'''.replace('@STAMP@',STAMP).replace('@IDS@',ids)
name='SERIES_BOOK_VI_checkpoint_14_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Earlier findings, in reverse chronological order\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 14 — '+STAMP+'\n\nIncoming folder checks failed with internal errors. No message taken in. 248 numbered statements; 251 original decisions plus one open; 17 routine entries, 269/272-page PDFs. Fifty-four original decisions since the previous checkpoint; compare with review 09 at the formal review about 12:46 UTC. No additional chapter admitted as a whole. Work continues on Tome B.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4371,'inventory_rows':len(inv),'numbered':248,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':'not complete: 7 problems','new_original_ids':list(new),'whole_tome_complete':False,'authored_files_copied':len(manifest)}
js(R/'VALIDATION.json',receipt)
members=[]
with zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(ROOT.rglob('*')):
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
js(H/'CHECKPOINT_14_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))



