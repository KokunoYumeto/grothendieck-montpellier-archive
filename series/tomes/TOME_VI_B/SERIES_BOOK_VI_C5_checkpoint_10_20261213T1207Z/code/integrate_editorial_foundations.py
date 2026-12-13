"""Three individually reviewed original rows, with their complete corrections."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil, subprocess, sys
B=Path(__file__).resolve().parents[1]
W=Path('/workspace/scratch/09f3b1492ff9/work/derivator_editors_next')
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
TARGET=B/'records/EDITORIAL_FOUNDATIONS_INTEGRATION.json'
assert not TARGET.exists()
def tab(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rs):
    with p.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=list(rs[0]),delimiter='\t');z.writeheader();z.writerows(rs)
assert len(tab(B/'SOURCE_TIERS.tsv'))==121
p=W/'editorial_foundations.tex'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='bc0b8b2efa80881aa04f605f08f220b7e41317fb0882b9269f13522aec2018af'
assert (W/'ROOT_REVIEW.md').exists()
s=p.read_text(); facts={}
for i,m in enumerate(re.finditer(r'\\begin\{proposition\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{proposition\}',s,re.S)):
    title,label,statement=m.groups()
    facts[label]=dict(title=title,statement=statement.strip(),number='2.'+str(18+i),eid='E:DER_EDITORS_ANSWERS:I.'+str(3+i))
assert len(facts)==3
reasons={
 'prop:editorial-ordered-categories':'The poset criterion and the nonthin ordinal-injection example are checked. The inherited claim about every category of embeddings of rigid structures is false: two distinct singleton sets are rigid but have nonidentity isomorphisms. A chosen small skeleton gives the corrected example. No global claim about all later manuscript arguments is admitted.',
 'prop:editorial-opposite-indices':'The complete source and target and the natural-transformation action give the opposite component at the pair of opposite index categories. The original manuscript square was directly inspected.',
 'prop:editorial-restriction-exactness':'Groth’s known exact restriction theorem is verified by both product-comma calculations and the canonical mates, in every shift. The manuscript’s first square uses right Kan extensions and hence its own definition of left exactness.'}
statuses={
 'prop:editorial-ordered-categories':'false as stated, with the counterexample and the corrected statement',
 'prop:editorial-opposite-indices':'known, cited',
 'prop:editorial-restriction-exactness':'known, cited'}
inventory=tab(B/'INVENTORY.tsv')
lib={r['eid']:r for r in tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'))}
for label,q in facts.items():
    original=next(r for r in inventory if r['source']=='index' and r['source_id']==q['eid'])
    assert not original['status']
    original.update(statement=q['statement'],place='Chapter 2',printed_label=label,status=statuses[label],
        checks='Complete original extracted scope, full proof and direct primary-source review '+NOW,
        credited_to='Grothendieck; Groth, as appropriate; inherited and current AI lineage separately recorded',
        reason=reasons[label],processing_state='exact original decision; production delta pending',printed_components=label)
    row={k:'' for k in inventory[0]};row.update(row_id='B-PRINTED-CH2-'+q['number'].split('.')[1],source='printed statement',source_id=label,
        kind='proposition',statement=q['statement'],place='Chapter 2',printed_label=label,
        status='known, cited' if label=='prop:editorial-restriction-exactness' else 'proved',
        checks='Complete distinct root proof and source review '+NOW,credited_to=original['credited_to'],reason=reasons[label],
        processing_state='mathematically checked; production delta pending',source_title=q['title'],printed_components=label)
    inventory.append(row)
    if q['eid'] in lib:
        z=lib[q['eid']]
        pat=r'(\\label\{'+re.escape(label)+r'\}.*?\\end\{proposition\})'
        link=r'\resultslibrary{'+z['library_number']+'}{'+z['url'].replace('#',r'\#')+'}'
        s=re.sub(pat,lambda m:m[0]+'\n'+link,s,count=1,flags=re.S)
(B/'chapters/editorial_foundations.tex').write_text(s)
write(B/'INVENTORY.tsv',inventory)
provenance=tab(B/'PROVENANCE.tsv');tiers=tab(B/'SOURCE_TIERS.tsv');events=tab(B/'CHECK_EVENTS.tsv')
data={
 'prop:editorial-ordered-categories':('Grothendieck','GrothendieckDerivateursI','Manuscript I p.4, archive 157-1 scan007, sheet6; original image and supplied transcription; current two-singleton counterexample'),
 'prop:editorial-opposite-indices':('Grothendieck','GrothendieckDerivateursI','Manuscript I p.17, archive 157-1 scan020, sheet19; original image of opposite square and following component label'),
 'prop:editorial-restriction-exactness':('Groth;Grothendieck','Groth2013;GrothendieckDerivateursI','Groth Proposition 2.5 p.340 and Proposition 1.18 p.329 with full local proofs; Grothendieck I p.14 scan017 marginal definition (transcription), p.23 scan025 sheet24 first Kan square (original image)')}
for label,q in facts.items():
    names,keys,locators=data[label]
    row={k:'' for k in provenance[0]};row.update(statement='Proposition '+q['number']+' ('+q['title']+') ['+label+']',role='uses' if label=='prop:editorial-restriction-exactness' else 'completes',
        names=names,sources=keys,locators=locators,
        new_and_whose='Inherited AI editorial row '+q['eid']+'; corrected proof by GPT-6 Astra (OpenAI), ChatGPT Pro mode; derivator_primary_sources. '+reasons[label]+' No priority claim.',
        read='Root read the exact extracted row, complete proof, three original manuscript images and the cited Groth passages. The fourth manuscript page was read in transcription only. See records/editorial_foundations/ROOT_REVIEW.md.',
        checked_by=WHO+'; targeted full proof and primary-source check',checked_at=NOW)
    provenance.append(row)
    tiers.append(dict(zip(tiers[0],[label,'d','whole printed statement including the historical correction',
        'a: manuscript images or explicitly qualified transcription; published Groth source at the individual loci',
        'Compound correction or known theorem with historical comparison; source tier does not decide origin','records/editorial_foundations/ROOT_REVIEW.md'])))
    row={k:'' for k in events[0]};row.update(statement_id=label,date=NOW,who=WHO,
        type='refuted, with the refined statement’s id' if label=='prop:editorial-ordered-categories' else 'targeted proof check',
        outcome='PASS at the printed corrected scope. '+reasons[label],original_statement_id=q['eid']);events.append(row)
write(B/'PROVENANCE.tsv',provenance);write(B/'SOURCE_TIERS.tsv',tiers);write(B/'CHECK_EVENTS.tsv',events)
dest=B/'records/editorial_foundations';dest.mkdir(parents=True,exist_ok=True)
for p in W.iterdir():
    if p.is_file():shutil.copy2(p,dest/p.name)
p=B/'TOME_references.bib';bib=p.read_text();new=(W/'references.bib').read_text()
if not re.search(r'@\w+\{GrothendieckDerivateursI,',bib):bib+='\n'+new
p.write_text(bib)
p=B/'TOME.tex';s=p.read_text();anchor=r'\input{chapters/unpointed_fracture}'
assert anchor in s;s=s.replace(anchor,anchor+'\n'+r'\input{chapters/editorial_foundations}',1);p.write_text(s)
p=B/'code/build_statement_status.py';s=p.read_text();j=s.index('\n"""',s.index('DECISIONS = r"""')+20)
s=s[:j]+''.join('\n'+label+'|'+('k' if label=='prop:editorial-restriction-exactness' else 'r')+'|'+reasons[label] for label in facts)+s[j:];p.write_text(s)
subprocess.run([sys.executable,str(p)],check=True)
subprocess.run([sys.executable,str(B/'code/sync_literature_metadata.py')],check=True)
receipt=dict(at_utc=NOW,new_original_decisions=[q['eid'] for q in facts.values()],new_printed_statements=3,printed_total=124,
    inventory_rows=len(inventory),indexed_rows_with_current_status=sum(r['source']=='index' and bool(r['status']) for r in inventory),
    chapter_counts=[18,20,27,18,41],production_status='pending build and actual visual review',
    current_exact_original_statuses={q['eid']:statuses[label] for label,q in facts.items()},
    source_snapshot_sha256='bc0b8b2efa80881aa04f605f08f220b7e41317fb0882b9269f13522aec2018af',
    movement='Three exact original index rows individually decided. No whole chapter admission or strict existence-gate reduction is counted.')
TARGET.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');print(json.dumps(receipt,ensure_ascii=False,indent=2))
