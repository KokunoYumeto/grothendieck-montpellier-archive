"""Admit two fully reviewed compound statements; no original EID is decided."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil, subprocess, sys
B=Path(__file__).resolve().parents[1]
W=Path('/workspace/scratch/09f3b1492ff9/work/supplementary/nul')
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
R=B/'records/FINITE_GENERATION_INTEGRATION.json'
assert not R.exists()
def tab(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
assert len(tab(B/'SOURCE_TIERS.tsv'))==124
p=W/'FINITE_GENERATION_OBSTRUCTION.tex'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8fc0a01b5f57b2154e3e865e28a3147f0c329d9f8d2f81cd0ce0e2b03762ee80'
assert (W/'ROOT_FINITE_GENERATION_REVIEW.md').exists()
s=p.read_text();s=s[s.index('\\section'):]
facts={}
for i,m in enumerate(re.finditer(r'\\begin\{(proposition|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',s,re.S)):
    kind,title,label,statement=m.groups()
    facts[label]=dict(kind=kind,title=title,statement=statement.strip(),number='5.'+str(42+i))
reasons={
 'prop:primary-loop-h-finite-postnikov':r'The actual nullification is a simply connected primary loop of an H-space with finite total mod-\(p\) cohomology. Hemmi and the Tor term of universal coefficients make it contractible before completion. The CCS actual-fiber theorem then gives the finite Postnikov description, and the independent free-unstable-module calculation gives the explicit bound \(D+1\).',
 'cor:finite-generation-excludes-primary-null-witness':r'The finite primary Postnikov tower has only the stipulated \(A\)-acyclic GEM stages. Fiber-extension closure gives ordinary acyclicity, which together with nullity forces contractibility. Applied to finite loop tests with \(m\geq2\), this excludes finite unstable-algebra generation but supplies no nonzero value.'}
assert set(facts)==set(reasons)
inventory=tab(B/'INVENTORY.tsv')
before={r['source_id']:r['status'] for r in inventory if r['source']=='index'}
for label,q in facts.items():
    z={k:'' for k in inventory[0]}
    z.update(row_id='B-PRINTED-CH5-'+q['number'].split('.')[1],source='printed statement',source_id=label,
        kind=q['kind'],statement=q['statement'],place='Chapter 5',printed_label=label,status='proved',
        checks='Distinct complete root proof and primary-source check '+NOW,
        credited_to='Castellana; Crespo; Scherer; Hemmi; Farjoun; Bousfield, at the recorded loci; current AI deduction separately credited',
        reason=reasons[label],processing_state='mathematically checked; production delta pending',source_title=q['title'],printed_components=label)
    inventory.append(z)
write(B/'INVENTORY.tsv',inventory)
assert before=={r['source_id']:r['status'] for r in inventory if r['source']=='index'}
(B/'chapters/finite_generation.tex').write_text(s)
prov=tab(B/'PROVENANCE.tsv');tiers=tab(B/'SOURCE_TIERS.tsv');events=tab(B/'CHECK_EVENTS.tsv')
assert list(prov[0])==['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at']
for label,q in facts.items():
    z={k:'' for k in prov[0]}
    z.update(statement=q['kind'].capitalize()+' '+q['number']+' ('+q['title']+') ['+label+']',role='uses',
        names='Castellana;Crespo;Scherer;Hemmi;Farjoun;Bousfield',
        sources='CCS2007Deconstructing;Hemmi1991QuasiC;DrorFarjounLFCSPreprint;Bousfield1997',
        locators='CCS Theorem 2.1, Theorem 5.5, Lemma 7.1 and Theorem 7.2 (PDF pp.5,11,15–16); Hemmi Theorems 1.1 and 2.2 (pp.96–97), full proofs Sections 4–5; Farjoun Theorem B and Sections 2.1–2.3,2.5; Bousfield Section 5 before Theorem 5.1',
        new_and_whose='Compound deduction by GPT-6 Astra (OpenAI), ChatGPT Pro mode; supplementary_nul_continuation. Root distinct review; algebraic bound independently reconstructed by derivator_primary_sources. No priority claim. '+reasons[label],
        read='Root read the complete proof and the primary passages and six actual Hemmi images specified in records/finite_generation/ROOT_REVIEW.md. External dependencies are qualified there.',
        checked_by=WHO+'; targeted proof and source check',checked_at=NOW)
    prov.append(z)
    tiers.append(dict(zip(tiers[0],[label,'d','whole compound statement including uncompleted conclusion and explicit bound',
        'a: named human inputs directly inspected at the recorded loci',
        'Search and nearest-source comparison recorded; no exact whole inspected human statement or priority claim',
        'records/finite_generation/ROOT_REVIEW.md'])))
    z={k:'' for k in events[0]};z.update(statement_id=label,date=NOW,who=WHO,type='targeted proof check',
        outcome='PASS. '+reasons[label],original_statement_id='Component of E:DER_LOCALIZERS:A346 only; no whole EID decided')
    events.append(z)
z={k:'' for k in events[0]};z.update(statement_id='prop:primary-loop-h-finite-postnikov',date=NOW,
    who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; derivator_primary_sources',
    type='independent re-proof',outcome=r'PASS for the algebraic subclaim \(QK\in\mathcal U_D\) from generator degrees at most \(D\), reconstructed statement-only before reading the candidate proof. The receipt records the actual chronology. Not an independent re-proof of all cited human theorems.',
    original_statement_id='Algebraic subclaim only');events.append(z)
write(B/'PROVENANCE.tsv',prov);write(B/'SOURCE_TIERS.tsv',tiers);write(B/'CHECK_EVENTS.tsv',events)
dest=B/'records/finite_generation';dest.mkdir(parents=True,exist_ok=True)
for p in W.iterdir():
    if p.is_file() and (p.name.startswith('FINITE_GENERATION_') or p.name in ['INDEPENDENT_FINITE_GENERATION_BOUND_CHECK.md','ROOT_FINITE_GENERATION_REVIEW.md']):
        target=dest/p.name
        if p.name=='FINITE_GENERATION_PROVENANCE.tsv' and len(p.read_text().splitlines()[0].split('\t'))!=9:
            target=dest/'FINITE_GENERATION_ORIGINAL_CROSSWALK.tsv'
        shutil.copy2(p,target)
shutil.copy2(W/'ROOT_FINITE_GENERATION_REVIEW.md',dest/'ROOT_REVIEW.md')
p=B/'TOME_references.bib';bib=p.read_text()
for block in re.findall(r'@\w+\{.*?(?=\n@|\Z)',(W/'FINITE_GENERATION_REFERENCES.bib').read_text(),re.S):
    key=re.match(r'@\w+\{([^,]+),',block)[1]
    assert not re.search(r'@\w+\{'+re.escape(key)+',',bib)
    block=block.rstrip();assert block.endswith('}')
    bib+='\n'+block[:-1].rstrip()+',\n  keywords = {verified}\n}\n'
p.write_text(bib)
p=B/'TOME.tex';s=p.read_text();anchor=r'\input{chapters/finite_loop_tests}';assert anchor in s
s=s.replace(anchor,anchor+'\n'+r'\input{chapters/finite_generation}',1);p.write_text(s)
p=B/'code/build_statement_status.py';s=p.read_text();j=s.index('\n"""',s.index('DECISIONS = r"""')+20)
s=s[:j]+''.join('\n'+label+'|r|'+reasons[label] for label in facts)+s[j:];p.write_text(s)
subprocess.run([sys.executable,str(p)],check=True)
subprocess.run([sys.executable,str(B/'code/sync_literature_metadata.py')],check=True)
receipt=dict(at_utc=NOW,new_printed_statements=2,new_original_decisions=[],printed_total=126,inventory_rows=len(inventory),
    indexed_rows_with_current_status=sum(bool(x) for x in before.values()),chapter_counts=[18,20,27,18,43],
    production_status='pending build and actual visual review',source_sha256='8fc0a01b5f57b2154e3e865e28a3147f0c329d9f8d2f81cd0ce0e2b03762ee80',
    movement='No original row decision, whole chapter admission or strict existence-gate reduction claimed.')
R.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');print(json.dumps(receipt,indent=2))
