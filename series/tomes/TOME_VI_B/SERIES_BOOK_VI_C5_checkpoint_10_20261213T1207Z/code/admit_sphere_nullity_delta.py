"""Admit the seven-statement Chapter 5 delta after the actual two-edition review."""
from pathlib import Path
import csv,datetime,hashlib,json,shutil
import fitz
b=Path(__file__).resolve().parents[1]
w=Path('/workspace/scratch/09f3b1492ff9/work/supplementary/nul')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
audit=json.loads((b/'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
pages={n:len(fitz.open(b/(n+'.pdf'))) for n in ['TOME','TOME_WITH_HIS_TEXT']}
assert pages=={'TOME':84,'TOME_WITH_HIS_TEXT':85}
for n in pages:assert hashlib.sha256((b/(n+'.pdf')).read_bytes()).hexdigest()==audit['final'][n]['pdf_sha256']
labels=['lem:sphere-null-two-desuspension','prop:sphere-null-two-closure','thm:sphere-null-two-localizer','lem:seven-object-projective-plane','cor:unstable-moore-separation','prop:sphere-null-two-stable-defect','prop:reversible-class-operations']
receipt={'at_utc':now,'reviewer':who,'printed_labels':labels,'earlier_16_statements_rechecked':False,
 'review':'records/sphere_nullity/ROOT_REVIEW.md','pages':pages,
 'actual_visual_sample':{'TOME':[3,4,74,75,76,77,78],'TOME_WITH_HIS_TEXT':[78,79]},
 'visual_result':'No clipping, collision or missing content found in the actual raster sample, including the full five-page added proof section.',
 'pdf_sha256':{k:v['pdf_sha256'] for k,v in audit['final'].items()},'ready_to_post':False,'complete_tome':False}
(b/'records/SPHERE_NULLITY_DELTA_ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
for name in ['check_seven_object_projective_plane.py','P_RECALCULATED.json','FINITE_P_CHECK.json','LABEL_CHECK.json']:
    shutil.copy2(w/name,b/'records/sphere_nullity'/name)
primary=Path('/tmp/SERIES_BOOK_VI/nul_primary')
source_receipt={'root_read_at_utc':now,'reader':who,'sources':[]}
for name,loci in [
 ('RavenelEHP2005.pdf','Slides2–4, full two-local fibre-sequence statement and the two parity cases.'),
 ('Miller1984.pdf','Introduction and TheoremC printed40; Theorem1.5 and full local proof printed45. No claim to have audited the remaining deep algebraic proof.'),
 ('Miller1985Correction.pdf','Entire correction, printed605–609, including the middle paragraphs read in separate chunks.'),
 ('May1972_retype2007.pdf','Construction2.4/Proposition2.6 and proof, retyped8–9; all §§6–7, retyped27–37, including the proofs of Theorems7.1/7.3. Snaith attribution in7.1 noted.')]:
    p=primary/name;source_receipt['sources'].append({'name':name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'actual_scope':loci})
(b/'records/sphere_nullity/ROOT_PRIMARY_INPUTS.json').write_text(json.dumps(source_receipt,indent=2)+'\n')
with (b/'GATES.md').open('a') as f:
    f.write('\n## Chapter 5 — sphere-nullity and operation delta\n\n'+now+'\n\n')
    f.write('''This assessment covers Statements5.17–5.23 only. The earlier sixteen
retain their admission. Writer: supplementary_nul_continuation; distinct
reviewer: root, both GPT-6 Astra (OpenAI), ChatGPT Pro mode. The complete
targeted proof/source review is ROOT_REVIEW.md in records/sphere_nullity.

| Gate | Answer at this precise added scope |
|---|---|
|0. Human provenance|James's full two-local EHP sequence was read in BoydeTheorem2.2 and Ravenelslides2–4. MillerTheoremC p40, Theorem1.5 proof p45 and the entire1985 correction were read. MayConstruction2.4/Proposition2.6 and §§6–7 proofs were read in the author-hosted retyping, with its pagination distinguished from1972. HatcherExample2.42 p144 was read in full. Exact limits, hashes and seven provenance rows are retained; originalJames1957 and the entire Sullivan proof are not claimed audited.|
|1. Use|The sphere-target test gives an explicit reversible localizer, separates RP2 from the minimal BZ2 class, disproves recovery from stable closure, and completes the inherited list of operations and finite-loop converse.|
|2. Idea|EHP turns desuspension into a fibre of two contractible mapping spaces. Miller includes BZ2; top cohomology excludes even projective spaces. The Moore ideal equality forces the stable discrepancy. May's filtration puts loop-suspension into the closure, and the finite adjunction retraction gives its converse.|
|3. Attacked step|Every mapping-space component, bottom sphere dimension, disconnected-source retract, Puppe rotation, target nilpotence, cohomology detector, face occurrences, suspension shifts, free group action and finite unit/counit retraction were checked. The finite category laws and Smith computation are separately attributed to the writer. D0 and the Q-converse have explicit negative controls.|
|4. Right statement|Localized spheres are not replaced by completions. No finite-type bound is imposed on X. Extended powers are positive; the zeroth reading is explicitly refuted. The displayed R,T definitions are fixed. No equality of the lower and sphere-null classes, accessibility or strict-intermediate existence is inferred. The unrecovered old Nul convention remains a separate gate.|
|5. Nearest work|The primary local arguments and bounded search are in READING_AND_REVIEW.md. Strom's finite-type theorem is not substituted for the unrestricted EHP proof. The applications are assemblies from classical sources, without priority or exhaustive-search claims.|
|6. Reader use|All seven statements and complete application proofs are printed. Principal names occur in abstract and introduction. The two editions compile cleanly, and every page of this added proof section was actually raster-inspected. The source-title exception for the tome remains in force.|
|7. Length|Five additional mathematical pages consolidate seven linked results, reusing the earlier recognition and Levy bridge by exact labels. The deep human theories are cited at their used loci rather than reproduced.|
|8. Reader cost|The two inherited entries C1/C3 now have explicit decisions. This belongs in the reference tome; the strict-intermediate question remains open, so no claim to a completed research programme or separate post is made.|

The seven-statement delta is admitted. Chapter5 now contains23 statements.
This does not certify the still incomplete whole tome.
''')
rows=list(csv.DictReader((b/'INVENTORY.tsv').open(),delimiter='\t'))
for r in rows:
    if r['printed_label'] in labels:r['processing_state']='admitted in seven-statement chapter delta '+now
tmp=b/'INVENTORY.tsv.tmp'
with tmp.open('w',newline='') as f:
    z=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');z.writeheader();z.writerows(rows)
tmp.replace(b/'INVENTORY.tsv')
with (b/'records/VISUAL_REVIEW.md').open('a') as f:
    f.write('\n## Sphere-nullity delta — '+now+'\n\nRoot inspected CC0 pages3,4,74–78 and reader pages78–79. Both edition logs are clean; page counts84 and85 differ because the reader front matter has an additional page. No full-tome visual review is claimed. Exact hashes: SPHERE_NULLITY_DELTA_ADMISSION.json.\n')
with (b/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n## Two inherited scopes closed — '+now+'\n\nREVLOC C3 is proved in full. C1 is decided with positive extended powers and an explicit refutation of the zeroth-power reading. These are actual source-row changes; the seven statements supporting them now pass the delta admission. Totals:46 indexed decisions and84 printed statements. The old Nul and named-axiom/source conventions remain pending where not yet recovered. This is not the formal hourly review.\n')
print(json.dumps(receipt,indent=2))
