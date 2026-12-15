#!/usr/bin/env python3
"""Integrate the reviewed Moore section, preserving frozen proof versions."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil

B=Path(__file__).resolve().parents[1]
P=Path('/tmp/SERIES_BOOK_VI/recovery_after_outage/supplementary_nul_continuation')
I=Path('/tmp/SERIES_BOOK_VI/independent_moore_review')
R=B/'records/moore_finite_part'
NOW=datetime.now(timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(n):
 with (B/n).open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');a=list(r);return r.fieldnames,a
def save(n,f,a):
 with (B/n).open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=f,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)

odd=P/'moore_finite_part/MOORE_LOOP_COVERS_FINITE_PART.tex'
allp=P/'moore_all_primes/MOORE_LOOP_COVERS_ALL_PRIMES_v2.tex'
assert digest(allp)=='42a5046385a1bc29c98fe040bca7c0b269b02c935d0d732a62401e01492cc153'
assert digest(I/'independent_reconstruction.tex')=='6bde9551839750802d7e263a67f5cfba72456e0a254552b9e2b0712d06d39c31'
assert (R/'ROOT_REVIEW.md').exists()
for folder,dest in [(P/'moore_finite_part',R/'author_odd'),(P/'moore_all_primes',R/'author_all'),(I,R/'independent')]:
 dest.mkdir(parents=True,exist_ok=True)
 for p in folder.iterdir():
  if p.is_file() and p.suffix in {'.tex','.md','.json','.tsv','.bib','.py'}:
   shutil.copy2(p,dest/p.name)
target=R/'ACL_UNIT_RETRACTION_DISTINCT_REVIEW.md'
shutil.copy2('/tmp/SERIES_BOOK_VI/recovery_after_outage/editorial_galois/ACL_UNIT_RETRACTION_DISTINCT_REVIEW.md',target)
one=odd.read_text();two=allp.read_text()
one='\n'.join(x for x in one.splitlines() if not x.startswith('%'))+'\n'
two='\n'.join(x for x in two.splitlines() if not x.startswith('%'))+'\n'
# A local typesetting change only; the entire source candidate stays frozen above.
long=r''' P^{d_j}(p^r)\text{ is a pointed homotopy retract of }\Sigma^m H
             \quad\text{whenever }d_j\geq m+k+2.'''
short=r''' \begin{gathered}
 P^{d_j}(p^r)\text{ is a pointed homotopy retract of }\Sigma^m H\\
 \text{whenever }d_j\geq m+k+2.
 \end{gathered}'''
assert long in two;two=two.replace(long,short,1)
extra=r'''Indeed, its suspension spectrum after inversion of \(p\) is bounded
below and has zero integral homology, so the bottom-degree stable
Hurewicz theorem makes that spectrum zero.
'''
needle=r'Thus \(\Sigma^\infty H\in\mathcal P_p\).'
assert needle in one;one=one.replace(needle,needle+'\n'+extra,1)
(B/'chapters/moore_loop_covers.tex').write_text(one)
(B/'chapters/moore_all_primes.tex').write_text(two)

T=B/'TOME.tex';t=T.read_text();assert '\\input{chapters/moore_loop_covers}' not in t
t=t.replace('\\input{chapters/universal_primary_normal_form}',
            '\\input{chapters/universal_primary_normal_form}\n\\input{chapters/moore_loop_covers}\n\\input{chapters/moore_all_primes}',1)
t=t.replace('This equivalence leaves the existence question open.',
            'This equivalence leaves the existence question open.\nWu and Chen--Wu supply actual Moore loop-space retractions in unbounded\ndimensions. We pass them through every prescribed finite iteration of\nloops and connected cover, obtaining pointed retracts after suspension\nand the full primary stable class. Amelotte--Cohen--Luo\'s stabilization\nsections give the additional odd-primary retracts with increased exponent.',1)
t=t.replace('These are the proved deductions and constructions supplied in this text.',
            'The stabilization-section lemma and the Moore-cover refinements are\nLemma~\\ref{lem:stable-section-through-loop-cover} and\nPropositions~\\ref{prop:odd-primary-moore-loop-covers-finite-part}\nand~\\ref{prop:all-primary-moore-loop-covers-finite-part}. The latter\nincludes a pointed Moore retraction after the prescribed suspension.\nThese are the proved deductions and constructions supplied in this text.',1)
t=t.replace('These are AI checks. No human has checked the',
            'A separate worker also reconstructed the Moore connected-cover theorem\nfrom its statement and the primary human theorems before seeing either\nproof candidate; the later comparison is recorded separately.\nThese are AI checks. No human has checked the',1)
T.write_text(t)

data=[
 ('lemma','lem:stable-section-through-loop-cover','A stabilization section survives loops and connected covers','o',
  'The general unit-factorization argument passes through any finite loop iteration and connected cover at the stated connectivity. This is an authored formal adjunction assembly, with no priority claim.',
  'Amelotte;Cohen;Luo','AmelotteCohenLuo2023',
  'Theorem 1.2 p. 2391 supplies the motivating stabilization sections; the general lemma itself is proved here by adjunction and connected-cover universal properties.',one),
 ('proposition','prop:odd-primary-moore-loop-covers-finite-part','Odd-primary Moore covers have the full primary stable class','r',
  r'The exact odd-primary stabilization sections of Amelotte, Cohen and Luo are extended through arbitrary finite loop iterations \(m\geq2\) and covers \(k\geq1\). The explicit finite retract has exponent \(p^{r+1}\) and shift \(a_dp^j-m-1\). This refines their human theorem without a priority claim.',
  'Amelotte;Cohen;Luo;Serre;Hatcher','AmelotteCohenLuo2023;HatcherSerreSS',
  'Amelotte–Cohen–Luo Theorem 1.2 p. 2391, full displayed proof pp. 2405–2406, Lemmas 4.1, 4.3 and 4.4 pp. 2399–2403; Hatcher Theorem 1.7 and printed proof pp. 14–17.',one),
 ('proposition','prop:all-primary-moore-loop-covers-finite-part','All primary Moore loop covers','r',
  r'Wu and Chen–Wu provide the actual loop-space retractions. The explicit parity calculation, all finite loop iterations and connected covers, pointed retract of \(P^{d_j}(p^r)\) from \(\Sigma^mH\) for \(d_j\geq m+k+2\), and equality with the full primary stable class refine those results. The general zero-finite-part existence question is unchanged.',
  'Wu;Chen;Serre;Hatcher','Wu1995JamesHopf;ChenWu2013LoopDecomposition;HatcherSerreSS',
  'Wu Notation 1.5 and Theorem 1.6 p. 2, proof pp. 13–14; Chen–Wu Theorem 1.1 p. 3246, Propositions 2.1 and 3.1–3.3 and displayed proofs pp. 3249–3257; Hatcher Theorems 1.7 and 1.23 with printed proofs pp. 14–17 and 34–38.',two)
]
fi,inv=read('INVENTORY.tsv'); original_before={r['source_id']:dict(r) for r in inv if r['source']=='index'}
ft,tiers=read('SOURCE_TIERS.tsv');assert len(tiers)==137
fp,prov=read('PROVENANCE.tsv');assert len(fp)==9
fc,events=read('CHECK_EVENTS.tsv')
decisions=[];frozen=json.loads((I/'INDEPENDENCE_FREEZE_RECEIPT.json').read_text())
for n,(env,label,title,origin,scope,names,sources,loci,tex) in enumerate(data,46):
 pattern=r'\\begin\{'+env+r'\}(?:\[[^\]]*\])?\s*\\label\{'+re.escape(label)+r'\}(.*?)\\end\{'+env+r'\}'
 match=re.search(pattern,tex,re.S);assert match,label
 statement=match.group(1).strip()
 check='Complete root mathematical review in records/moore_finite_part/ROOT_REVIEW.md; primary-source reading limits retained there. '+(
       'Distinct targeted complete lemma review by editorial_galois. '
       if origin=='o' else 'Independent statement-to-proof reconstruction frozen before candidate exposure, followed by distinct candidate comparison. ')
 check+='No human expert review or formal proof certificate. Production review is recorded separately.'
 inv.append(dict(row_id='B-PRINTED-CH5-'+str(n),source='printed statement',source_id=label,kind=env,statement=statement,place='Chapter 5',printed_label=label,status='proved',checks=check,credited_to=names.replace(';','; ')+'; AI assembly and independent reconstruction credited separately',reason=scope,processing_state='mathematics admitted; production check pending',source_title=title,printed_components=label))
 tiers.append(dict(printed_label=label,tier='d',scope='current printed compound statement only',human_inputs_access='a: the named primary human theorems are openly accessible and read at the exact recorded loci',basis='The complete connected-cover conclusion is the stated refinement or formal assembly. Source access and origin are assessed separately; no exact whole human proof or priority claim is inferred.',search_record='records/moore_finite_part/NEAREST_SOURCE_SEARCH.json; records/moore_finite_part/ROOT_REVIEW.md'))
 prov.append(dict(statement=('Lemma ' if env=='lemma' else 'Proposition ')+'5.'+str(n)+' ['+label+']',role='uses',names=names,sources=sources,locators=loci,new_and_whose=scope+' Author proof by GPT-6 Astra (OpenAI), ChatGPT Pro mode, supplementary_nul_continuation; distinct review by editorial_galois for the general lemma and ACL scope. Independent reconstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode, free_fibre_cocycle, frozen before candidate exposure, gives the whole Moore theorem and stronger pointed retract; exact boundaries in records. Root full review by the same model.',read='Actual complete local readings and explicitly uninspected transitive inputs are in records/moore_finite_part/ROOT_REVIEW.md and the retained source chronologies. Neither a whole-book reading nor a reproof of all human inputs is claimed.',checked_by=WHO,checked_at=NOW))
 events.append(dict(statement_id=label,date=NOW,who=WHO,type='complete proof and exact primary-source scope review; mathematical admission',outcome='PASS at the literal printed scope. '+scope+' '+check,original_statement_id='No whole original EID decided'))
 if origin!='o':
  events.append(dict(statement_id=label,date=frozen['frozen_utc'],who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; free_fibre_cocycle',type='independent reconstruction from statement and primary human sources before candidate exposure',outcome='PASS; complete independent reconstruction frozen at SHA256 6bde9551839750802d7e263a67f5cfba72456e0a254552b9e2b0712d06d39c31. The frozen proof takes a harmless larger dimension bound; exact boundary and version 2 were compared after the freeze. No independent reproof of all earlier human inputs claimed.',original_statement_id='No whole original EID decided'))
 decisions.append(label+'|'+origin+'|'+scope)
assert original_before=={r['source_id']:r for r in inv if r['source']=='index'}
for name,f,a in [('INVENTORY.tsv',fi,inv),('SOURCE_TIERS.tsv',ft,tiers),('PROVENANCE.tsv',fp,prov),('CHECK_EVENTS.tsv',fc,events)]:save(name,f,a)
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
s.write_text(v.replace(marker,'\n'+'\n'.join(decisions)+marker,1))
bib=B/'TOME_references.bib';v=bib.read_text()
for p in [P/'moore_finite_part/MOORE_LOOP_COVERS_REFERENCES.bib',P/'moore_all_primes/MOORE_ALL_PRIMES_REFERENCES.bib']:
 for part in re.split(r'(?=@\w+\s*\{)',p.read_text()):
  if not part.strip():continue
  key=re.search(r'@\w+\s*\{([^,]+),',part).group(1)
  if not re.search(r'@\w+\s*\{'+re.escape(key)+r'\s*,',v):v+='\n'+part
bib.write_text(v)
with (B/'NEW_FINDINGS.md').open('a') as f:
 f.write('\n## Finite Moore retracts through iterated loops and covers — '+NOW+'\n\nLemma 5.46 carries a stabilization section through loops and connected covers. Proposition 5.47 gives the precise increased-exponent odd-primary finite retract from Amelotte–Cohen–Luo. Proposition 5.48 extends the stable-class conclusion to every prime and every positive finite loop number, and exhibits a pointed Moore retract after the prescribed suspension. Full proofs, human source loci, the pre-exposure independent reconstruction and its subsequent comparison are retained. This excludes the specified family from a zero-finite-part witness; it does not solve the general existence question.\n')
with (B/'PROGRESS_LEDGER.md').open('a') as f:
 f.write('\n## Moore connected-cover section — '+NOW+'\n\nThree further numbered statements are mathematically admitted, bringing the printed total to 140. The original inventory remains at 100 decisions plus one open row; no original row changed in this integration. The section refines cited human retractions and stabilization sections, with a separately frozen independent reconstruction. It is not counted as qualifying original-row or whole-chapter movement at the formal review. Production check pending.\n')
receipt=dict(at=NOW,checked_by=WHO,numbered_statements=140,chapter_counts=[18,25,27,22,48],new_labels=[d[1] for d in data],original_rows_changed=[],qualifying_progress_movement=False,production_pending=True,whole_tome_complete=False,source_hashes={'odd':digest(odd),'all_primes_v2':digest(allp),'independent':digest(I/'independent_reconstruction.tex')},central_changes='Source comments removed; one display split across two lines; bounded-below Hurewicz explanation added. Frozen originals retained unchanged.')
(R/'ADMISSION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
