"""Integrate the reviewed degree-two calculation without an existence decision."""
from pathlib import Path
import csv,datetime,hashlib,json,re,shutil,subprocess,sys
B=Path(__file__).resolve().parents[1]
W=Path('/workspace/scratch/09f3b1492ff9/work/localizers_next')
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
R=B/'records/DEGREE_TWO_INTEGRATION.json';assert not R.exists()
def tab(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
assert len(tab(B/'SOURCE_TIERS.tsv'))==126
p=W/'free_adjoint_degree_two_section.tex'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='978e464d5d85e04268308ad9c28b25f8e3562e77495a7bf01c3fac5c3b71cd58'
assert (W/'ROOT_DEGREE_TWO_REVIEW.md').exists()
s=p.read_text();facts={}
for i,m in enumerate(re.finditer(r'\\begin\{(proposition|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',s,re.S)):
    kind,title,label,statement=m.groups();facts[label]=dict(kind=kind,title=title,statement=statement.strip(),number='4.'+str(19+i))
reasons={
 'prop:free-adjoint-cocycle-extension':r'The labelled-square double category satisfies all strict laws and binding identities. Its companion compositor has the required positive cocycle label. The reviewed comparison under the base extends the normal pseudofunctor; Cegarra’s normal lax nerve extends the cohomology class.',
 'cor:rectangular-free-adjoint-pi-two':r'The displayed normalized integral cocycle evaluates to one on the explicit closed bar cycle. Fiedorowicz’s exact sphere model and the extension give injectivity on second homology. Hurewicz and the already proved surjection give the isomorphism on \(\pi_2\). The cokernel in degree three remains uncomputed.'}
assert set(facts)==set(reasons)
inv=tab(B/'INVENTORY.tsv');before={r['source_id']:r['status'] for r in inv if r['source']=='index'}
for label,q in facts.items():
    z={k:'' for k in inv[0]};z.update(row_id='B-PRINTED-CH4-'+q['number'].split('.')[1],source='printed statement',source_id=label,
        kind=q['kind'],statement=q['statement'],place='Chapter 4',printed_label=label,status='proved',
        checks='Complete root review after a distinct targeted review '+NOW,
        credited_to='Clarke; Scherer; Zeilberger; Dawson; Paré; Pronk; Cegarra; Fiedorowicz; Hatcher, at the recorded loci; AI derivation separately credited',
        reason=reasons[label],processing_state='mathematically checked; production delta pending',source_title=q['title'],printed_components=label);inv.append(z)
write(B/'INVENTORY.tsv',inv);assert before=={r['source_id']:r['status'] for r in inv if r['source']=='index'}
(B/'chapters/free_adjoint_degree_two.tex').write_text(s)
prov=tab(B/'PROVENANCE.tsv');tiers=tab(B/'SOURCE_TIERS.tsv');events=tab(B/'CHECK_EVENTS.tsv')
for label,q in facts.items():
    z={k:'' for k in prov[0]};z.update(statement=q['kind'].capitalize()+' '+q['number']+' ('+q['title']+') ['+label+']',role='uses',
        names='Clarke;Scherer;Zeilberger;Dawson;Paré;Pronk;Cegarra;Fiedorowicz;Hatcher',
        sources='ClarkeSchererZeilberger2026;DawsonParePronk2003;Cegarra2010Fibres;Fiedorowicz2002;Hatcher2002',
        locators='CSZ Section 2.5 pp.31–32, Theorem 2.8; DPP exact under-base comparison as previously reviewed; Cegarra Section 2 pp.7–9, Theorem 2.3; Fiedorowicz lemma and proof pp.33–34; Hatcher Theorem 4.32 and Hurewicz naturality',
        new_and_whose='Compound deduction by GPT-6 Astra (OpenAI), ChatGPT Pro mode; alpoge_source_audit. Distinct targeted review by free_fibre_cocycle, then root. No priority claim. '+reasons[label],
        read='Full root proof and actual primary readings recorded in records/degree_two/ROOT_REVIEW.md. The model-comparison theorem is imported with its unread external proof explicitly qualified.',
        checked_by=WHO+'; full targeted review',checked_at=NOW);prov.append(z)
    tiers.append(dict(zip(tiers[0],[label,'d','whole printed compound deduction','a: named human inputs at the recorded exact loci',
        'No exact whole human theorem located; the present calculation is not labelled new','records/degree_two/ROOT_REVIEW.md'])))
    z={k:'' for k in events[0]};z.update(statement_id=label,date=NOW,who=WHO,type='targeted proof check',outcome='PASS. '+reasons[label],
        original_statement_id='No whole original EID decided');events.append(z)
write(B/'PROVENANCE.tsv',prov);write(B/'SOURCE_TIERS.tsv',tiers);write(B/'CHECK_EVENTS.tsv',events)
dest=B/'records/degree_two';dest.mkdir(parents=True,exist_ok=True)
for p in W.iterdir():
    if p.is_file() and ('DEGREE_TWO' in p.name or p.name=='free_adjoint_degree_two_section.tex'):shutil.copy2(p,dest/p.name)
shutil.copy2(W/'ROOT_DEGREE_TWO_REVIEW.md',dest/'ROOT_REVIEW.md')
p=B/'TOME.tex';s=p.read_text();anchor=r'\input{chapters/free_adjoint_homotopy_fibre}';assert anchor in s
s=s.replace(anchor,anchor+'\n'+r'\input{chapters/free_adjoint_degree_two}',1);p.write_text(s)
p=B/'code/build_statement_status.py';s=p.read_text();j=s.index('\n"""',s.index('DECISIONS = r"""')+20)
s=s[:j]+''.join('\n'+label+'|o|'+reasons[label] for label in facts)+s[j:];p.write_text(s)
subprocess.run([sys.executable,str(p)],check=True)
receipt=dict(at_utc=NOW,new_printed_statements=2,new_original_decisions=[],printed_total=128,inventory_rows=len(inv),
    indexed_rows_with_current_status=sum(bool(x) for x in before.values()),chapter_counts=[18,20,27,20,43],
    source_sha256='978e464d5d85e04268308ad9c28b25f8e3562e77495a7bf01c3fac5c3b71cd58',production_status='pending build and actual visual review',
    movement='The free candidate has a new degree-two isomorphism. No original row or unrestricted existence decision is counted.')
R.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');print(json.dumps(receipt,indent=2))
