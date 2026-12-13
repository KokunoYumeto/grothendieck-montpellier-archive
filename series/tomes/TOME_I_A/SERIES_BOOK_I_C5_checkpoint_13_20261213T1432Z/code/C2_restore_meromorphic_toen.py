"""Exact six-variant binding and newly reconstructed historical prose."""
from pathlib import Path
import csv,json,re,hashlib,datetime,shutil
R=Path(__file__).resolve().parents[1];REC=R/'records/C2_INTEGRATION'
SRC=Path('/tmp/series_book_i_c2/recovery/selected_sources')
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2; /root/integrate_tome_a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
files=[SRC/'070aefa0c3af__paper.tex',SRC/'87e8194eb3d2__paper_from_stage2.tex',SRC/'048b25cd3b11__VOL_III_D_SCHEMES_papers_meromorphic.tex']
bodies=[];statements=[]
labels=['thm-meromorphic-realization','thm-meromorphic-support','cor-meromorphic-cartier']
for p in files:
 s=p.read_text();body=s[s.index('For a ringed space'):s.index(r'\section*{Method}')];bodies.append(body)
 group={}
 for label in labels:
  m=re.search(r'\\begin\{(mainthm|corollary)\}(?:\[[^\]]*\])?\s*\\label\{'+re.escape(label)+r'\}(.*?)\\end\{\1\}',s,re.S);assert m,label;group[label]=m[2].strip()
 statements.append(group)
assert bodies[0]==bodies[1]==bodies[2]
assert statements[0]==statements[1]==statements[2]
assert len(bodies[0].encode())==14834
assert hashlib.sha256(bodies[0].encode()).hexdigest()=='e81194fd95680cc3483bc712ad61a6f79e309dfe896fa174f273d46a3792fad6'
copy=Path('/tmp/series_book_i_c2/recovery/root_exact/MEROMORPHIC_ALIAS_SOURCE_REVIEW_EXACT.md')
assert sha(copy)=='91106c9d5f2fa7ccb267a87e34470505bd73d4fe534ac0a246f035d5f074471b'
dest=REC/'MEROMORPHIC_ALIAS_SOURCE_REVIEW.md'
if dest.exists():assert dest.read_bytes()==copy.read_bytes()
else:shutil.copyfile(copy,dest)
review=REC/'MEROMORPHIC_SIX_ALIASES_DISTINCT_REVIEW_AFTER_CP03.md'
review.write_text(f'''# Six meromorphic aliases: distinct complete-scope comparison

Actual finalization {NOW}. Reader: {WHO}.

The exact current source definitions, both main statements, complete
construction and support proofs, Cartier statement and proof, and examples
through the Cartier convention were read. The printed chapter's complete
mathematics was read, including the final unit-cancellation argument.
MEROMORPHIC_ROOT_REPROOF.md and MEROMORPHIC_REVIEW_BY_SOURCES.md were read in
full. The separately isolated realization proof's exact initial scope and
its later root-comparison receipt were checked; that main gate permits every
nonzero local ring, with no Noetherian/domain/cardinality restriction.

## Mathematical check

The denominator germs form a saturated subset T of regular elements.
Equality in the total quotient ring cancels its regular denominator, so an
inverse fraction for a germ gives an actual product in T. For R affine,
the regular locus of a is the complement of Supp(0:a). Its interior is
exactly the locus where that germ extends as a denominator. This proves
both directions of the closed-support criterion, and finite annihilators
give the stated sufficient coherent-ring case.

For realization, B is the subring of A times a product of residue fields
whose coordinates agree with one diagonal a except at finitely many places.
Every prime containing the direct-sum kernel has the required A-local ring:
the complement of its finite support kills any kernel element. Other primes
are isolated residue-field points. Any neighbourhood of the distinguished
closed point contains all but finitely many such points. A germ is therefore
a denominator exactly when it is a unit in the chosen S-localization;
infinitely repeated testing primes are essential. This also retains the
specified embeddings, reducedness and all local-ring assertions. The current
finite negative control correctly assumes finitely many testing points in
total; finitely many copies of each of infinitely many primes is insufficient.

Units and their inverses extend after shrinking, and stalks commute with
the quotient sheaf of abelian groups. Effective Cartier germs are exactly
T modulo local units. Two regular generators of one principal ideal differ
by a unit by cancellation. This establishes every Cartier clause at the
corrected meromorphic stalk. Nothing prescribes arbitrary simultaneous
stalks or global section rings.

## Exact identity and provenance

The mathematical body begins with 'For a ringed space' and ends immediately
before the Method section. Its14834 UTF-8 bytes are identical in current070,
stage2 87e and v1 048; SHA256
e81194fd95680cc3483bc712ad61a6f79e309dfe896fa174f273d46a3792fad6.
All three exact theorem bodies are equal as well. The updated opening outside
this range is not silently called byte-identical. This independently repeats
the bounded identity check in root's exact recovered review.

Six PAPER aliases, and only those six, join the three existing printed units.
They reuse their already accepted independent proofs at an identical scope.
This present comparison is source-aware, not a new blind proof execution.
Existing isolated proof hashes, original readers, dates and exposure limits
are unchanged. The inherited placements are d,d,a respectively; no broad E
alias or novelty claim follows. Current official Stacks01X2,02OV,00L2 and the
denominator discussion01X1 were read in the preceding distinct-review piece;
the precise exposed page boundaries remain in the recovery note. No new
handwritten Lê source scan or Kleiman page image was inspected here.
''')
af,base=read(R/'records/ADJUDICATIONS.tsv');_,ads=read(REC/'C2_ADJUDICATIONS.tsv');am={x['row_id']:x for x in ads}
hf,hum=read(R/'records/HUMAN_ENTRY_CENSUS.tsv');hm={x['row_id']:x for x in hum};_,hs=read(REC/'C2_HUMAN_ENTRY_CENSUS.tsv');existing_h={x['row_id'] for x in hs}
mapping=[('thm-meromorphic-realization','thm:meromorphic-realization','meromorphic realization'),('thm-meromorphic-support','thm:meromorphic-support','closed support criterion'),('cor-meromorphic-cartier','cor:meromorphic-cartier','Cartier germs')]
added=[]
for source_label,printed,cluster in mapping:
 candidates=[x for x in base if x['cluster']==cluster];assert candidates
 exemplar=candidates[0]
 for prefix in ['070aefa0c3af','048b25cd3b11']:
  rid='PAPER:'+prefix+':'+source_label
  assert not any(x['row_id']==rid for x in base)
  if rid in am:continue
  row=dict(exemplar)
  row.update(row_id=rid,relation_to_input='Exact whole mathematical body and all statement hypotheses are identical to the approved stage2 variant; six-PAPER-only binding in '+str(review.relative_to(R)),comparison_record=str(review.relative_to(R)),comparison_sha256=sha(review),recorded_at=NOW,event_id='C2:MEROMORPHIC_ALIAS:'+rid,printed_label=printed,who=WHO,remaining_admission_work='Exact alias gates passed; final editions and whole-tome completion remain open.')
  ads.append(row);am[rid]=row;added.append(rid)
  source_h=hm[exemplar['row_id']];h=dict(source_h)
  h.update(row_id=rid,placement_status='C2 exact alias of individually placed canonical scope',checked_scope=statements[0][source_label],evidence=h['evidence']+'; '+str(review.relative_to(R)),root_approval_record=str(review.relative_to(R)),printed_label=printed)
  if rid not in existing_h:hs.append(h);existing_h.add(rid)
write(REC/'C2_ADJUDICATIONS.tsv',af,ads);write(REC/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,hs)
save(REC/'MEROMORPHIC_SIX_ALIASES_BINDING_AFTER_CP03.json',{'at':NOW,'exact_files':{str(p):sha(p) for p in files},'mathematical_body_bytes':14834,'mathematical_body_sha256':hashlib.sha256(bodies[0].encode()).hexdigest(),'statement_body_sha256':{k:hashlib.sha256(v.encode()).hexdigest() for k,v in statements[0].items()},'six_ids':added,'review_sha256':sha(review),'no_new_independent_execution':True,'no_raw_source_body_imported':True})
write(REC/'MEROMORPHIC_SIX_ALIASES_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],[{'statement_id':'thm:meromorphic-realization','date':NOW,'who':WHO,'type':'distinct full scope/proof and exact variant comparison','outcome':'PASS six exact PAPER aliases across three existing units','scope':'Arbitrary-local-ring realization; closed-support criterion; Cartier group/monoid and local equation criterion.','evidence':str(review.relative_to(R))+'; records/C2_INTEGRATION/MEROMORPHIC_SIX_ALIASES_BINDING_AFTER_CP03.json','independence':'Current source-aware comparison. Preserved historical independent main proof and checks unchanged; no extra execution claimed.','linked_statement_ids':'thm:meromorphic-realization;thm:meromorphic-support;cor:meromorphic-cartier'}])

# Toën is secondary interpretation; the short primary phrase appears only in HIS.
t=R/'TOME.tex';s=t.read_text();marker='% C2 TOEN RECONSTRUCTED INSERT'
if marker not in s:
 insert=(REC/'TOEN_MAIN_INSERT_RECONSTRUCTED.tex').read_text()
 assert s.count(r'\hispassage{front}')==1
 s=s.replace(r'\hispassage{front}',marker+'\n'+insert+'\n'+r'\hispassage{front}');t.write_text(s)
hfpath=R/'HIS_FRONT.tex';s=hfpath.read_text()
if marker not in s:
 s+='\n'+marker+'\n'+(REC/'TOEN_HIS_FRONT_INSERT_RECONSTRUCTED.tex').read_text();hfpath.write_text(s)
 (R/'his/front.tex').write_text(s)
b=R/'TOME_BIBLIOGRAPHY.tex';s=b.read_text()
if r'\bibitem[Toën(2025)]{c2toen2025}' not in s:
 assert s.count(r'\end{thebibliography}')==1
 s=s.replace(r'\end{thebibliography}',(REC/'TOEN_BIBITEMS_RECONSTRUCTED.tex').read_text()+'\n'+r'\end{thebibliography}');b.write_text(s)
note=REC/'TOEN006_SOURCE_LIMITS_AND_INTEGRATION.md'
note.write_text(f'''# Toën and Telegram006: actual restoration record

Integrated at {NOW} by {WHO}. These paragraphs are newly reconstructed
prose, not the lost pre-outage bytes. Root's complete letter/Esquisse readings
and exact primary pagination are preserved in TOEN_RECONSTRUCTION_SOURCE_AUDIT.
Cambridge's official metadata now confirms the manuscript pp7–48 and
DOI10.1017/CBO9780511758874.003. The front uses only the five-word English
phrase at the letter's own electronic page272. The CC0 main prose contains
no Grothendieck quotation.

The complete Telegram006 was read by this worker. Its other-workflow slide
reading reports76:38–77:20 and expressly no date/addressee/source locator.
We did not ourselves view the video frames or listen to audio. The longer
French wording has no verified primary correspondence locator here and is
not assigned the English letter's date or page. It is not copied into this
project, nor is the automatic transcript. The short quotation and historical
interpretation earn no mathematical occurrence or proof-check credit.
''')
save(REC/'TOEN006_INTEGRATION_RECEIPT.json',{'at':NOW,'new_prose':True,'source_audit':str((REC/'TOEN_RECONSTRUCTION_SOURCE_AUDIT.md').relative_to(R)),'telegram006_read':'complete text; reported secondary frame reading only','ours_video_frame_viewing':False,'ours_audio_listening':False,'long_french_quote_primary_locator':'unverified; no attribution to a precise letter','mathematical_movement':0,'files':{str(p.relative_to(R)):sha(p) for p in [t,hfpath,R/'his/front.tex',b,note]}})
print(json.dumps({'at':NOW,'new_exact_aliases':len(added),'new_units':0,'toen_math_count':0}))
