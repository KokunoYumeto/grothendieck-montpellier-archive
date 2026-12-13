from pathlib import Path
import csv,json,hashlib,re,collections
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
R=B/'records/total_action_chapter';H=Path('/tmp/SERIES_BOOK_VI');S=H/'source_b'
P=H/'editorial_primary';A=H/'recovery_after_outage/editorial_galois/editorial_ii6/primary'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
utc=datetime.now(timezone.utc).isoformat()
readings={}
def record(key,p,scope,url=None,kind="human"):
 readings[key]=dict(scope=scope,kind=kind,source=url or str(p.relative_to(S)),sha256=sha(p) if p else None,bytes=p.stat().st_size if p else None)
record('GrothendieckDerivateursIIEdition',P/'Grothendieck_Chapter_II.pdf','Printed pp. 20–23 (physical 22–25), manuscript 32–36ter. Read the question, change of approach and return to the conjecture. Edited text, not an autograph comparison.','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChII-234.pdf')
record('Kelly1982Enriched',S/'library/Kelly1982/Kelly1982.txt','Corrected argument in Theorem 4.67 and §4.7, pp. 70, 73–75, including components, variance, uniqueness and historical warning. Street–Walters original body unavailable.')
record('SGA4IAction',S/'latex_sources/SGA4_FR/current/01/01.tex','Exposé I, §2.8 and Lemma 2.8.1, Corollaries 2.9–2.10; Definition 8.1.1 through Proposition 8.1.3 including proof. Supplied French LaTeX and reprint locators.')
record('Quillen1973',S/'library/D11_C2_Quillen1973/D11_C2_Quillen1973.txt','§1 covering argument, Proposition 1 and Theorem A. Extract has formula and diagram gaps. Checked the entire corresponding bisimplicial argument in Weibel.')
record('WeibelKBook',P/'Weibel_Kbook_IV.pdf','Chapter IV.3.5–3.7, chapter pp. 28–30, including the entire Theorem A proof. The comparison fact in 3.6.1(i) is stated with references; no claim of inspecting a separate proof there.','https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf')
record('MaszczykCRT',S/'library/arXiv_0811.3997/0811.3997.tex','Section 3 Corollary 5, diagram (38) and proof, lines 465–510; preceding distributivity calculation, lines 276–406.')
record('Isbell1968Exact',P/'Isbell_1968.pdf','Visual reading of all three pages 569–571; the complete argument in §1 ends on 571. Integer statement only.','https://www.cambridge.org/core/services/aop-cambridge-core/content/view/344EA0110F34F24298FD42E14305F634/S0008439500056836a.pdf/div-class-title-a-note-on-exact-colimits-div.pdf')
record('Mitchell1973Oberwolfach',A/'Mitchell1973Oberwolfach.pdf','Entire abstract read on physical and printed pp. 9–10, by image. Announces the criterion and the example, without their proofs. Isbell–Mitchell AMS full body unavailable.','https://oda.mfo.de/bitstream/handle/mfo/1539/full-text.pdf?isAllowed=y&sequence=1')
record('AKR1981Action',A/'AKR1981.pdf','Printed p. 370, §§A.4–A.5, image: distinctions between filtering notions and direct attribution of the injection example to Isbell and Mitchell. Jan Reiterman follows the DML name correction. Later repair claims are separate.','https://dml.cz/bitstream/handle/10338.dmlcz/101753/CzechMathJ_31-1981-3_3.pdf')
record('Hua2026Montpellier',None,'Hexagon 2611.00125v3. Printed pp. 364–365, Counterexample 73.4, Theorem 73.5(1) and proof, part (2) statement and part of proof. Browser reading only; direct PDF download returned 403; no local hash. Michel Hua is the single contributor. Primarily AI, Claude Code Opus 5.5/Sonnet 5.5, settings not localized. No verification of a Lean proof or of human checks.','https://hexagonmath.org/pdf/2611.00125v3','AI material, related argument, no human support')
record('PreviousAI',S/'our_papers/public/2611.01026v1/exact_total_filtered_small_categories.tex','Local prior public paper, §§2.1–2.8. The v4 public listing is not a full reading of the v4 proof. The direct indexed proofs were compared individually.','hexagon:2611.01026v1','AI')
status=dict(at=utc,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',readings=readings,prior_review='For Hatcher 0.16, §4.G, and 4.32 see the earlier reading records and editorial_ii6/CORE_REVIEW_RECEIPT.json. For Grothendieck Chapter XII see the existing chapter 1 source-level review. No claim of a new complete reading of either work.',queries=['total asphericity exact colimits Grothendieck filtered categories action elements','Exact colimits Isbell Mitchell ordered injections affine category finite ordered sets','totalement asphérique catégories filtrantes','affine colimits of modules exact filtered Isbell Mitchell ring R Oberst','homological theorem A Quillen acyclic functor homology k-connected category comparison bisimplicial R-comma'],search_limit='Bounded searches and local corpus. No attribution of precedence from unsuccessful searches.')
(R/'SOURCE_RECORD.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n')
lit=rows(B/'LITERATURE.tsv')
for x in lit:
 if x['key'] in readings:
  a=readings[x['key']]
  x['access_tier']='a' if a['kind']=='human' else 'AI comparison only'
  x['scope']=a['scope'];x['reading_record']='records/total_action_chapter/SOURCE_RECORD.json; '+x['reading_record'] if 'total_action_chapter/SOURCE_RECORD.json' not in x['reading_record'] else x['reading_record']
save(B/'LITERATURE.tsv',lit)
lib={r['eid']:r for r in rows(S/'index/LIBRARY.tsv')}
aux={k:(num,page) for k,num,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',(B/'TOME.aux').read_text(),re.M)}
res=[]
for x in rows(B/'INVENTORY.tsv'):
 eid=x['source_id'];label=x['printed_label']
 if x['source']=='index' and eid in lib and label in aux:
  num,page=aux[label];res.append(dict(eid=eid,library_number=lib[eid]['library_number'],tome='TOME_VI_B',label=label,theorem_number=num,page=page))
assert len(res)==25,len(res)
save(B/'LIBRARY_LINKS.tsv',res)
print(len(res),len(lit),len(readings))

