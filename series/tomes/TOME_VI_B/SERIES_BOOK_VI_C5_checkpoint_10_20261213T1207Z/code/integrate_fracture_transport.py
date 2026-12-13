"""Integrate four fully reviewed deductions; retain all unrestricted gates."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil, subprocess, sys
b=Path(__file__).resolve().parents[1]
w=Path('/workspace/scratch/09f3b1492ff9/work')
f=w/'derivator_fracture_next'; e=w/'localizers_next'
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
target=b/'records/FRACTURE_TRANSPORT_INTEGRATION.json'
assert not target.exists()
def tab(p): return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rs):
    with p.open('w',newline='') as out:
        z=csv.DictWriter(out,fieldnames=list(rs[0]),delimiter='\t'); z.writeheader(); z.writerows(rs)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
packets=[(f/'unpointed_fracture.tex','unpointed_fracture',2,17,'d9a59a7961425d6c753de0e82b96b97a63cfee8a3e8bc7a570008369fcd06da4'),
 (e/'equivalence_transport_obstruction_section.tex','equivalence_transports',4,14,'bf73f5fdc04b67b466f72bb57bc16eea066a9bdbb257ec9b5d73d56b826814c5')]
titles={'prop:equivalence-transport-obstruction':'Higher connecting maps for equivalent transports',
 'cor:rectangular-equivalence-transport-obstruction':'The sphere obstruction for equivalent transports',
 'prop:free-rectangle-nonequivalent-transports':'The free rectangular-band transports are not equivalences'}
assert (f/'ROOT_REVIEW.md').exists() and (e/'ROOT_EQUIVALENCE_TRANSPORT_REVIEW.md').exists()
assert len(tab(b/'SOURCE_TIERS.tsv'))==112
t=(b/'TOME.tex').read_text()
for anchor in ['ordinal_adjoints','free_bifibration_cone']:
    assert r'\input{chapters/'+anchor+'}' in t,anchor
facts={}; bodies={}
for p,stem,ch,first,h in packets:
    assert sha(p)==h,p
    s=p.read_text(); s=s[s.index('\\section'):]
    s=re.sub(r'\\begin\{tikzcd\}.*?\\end\{tikzcd\}',lambda m:m[0].replace('&',r'\&'),s,flags=re.S)
    for label,title in titles.items():
        s=re.sub(r'(\\begin\{(?:proposition|corollary)\})(\s*\\label\{'+re.escape(label)+r'\})',lambda m:m[1]+'['+title+']'+m[2],s)
    if stem=='equivalence_transports':
        s=s.replace('arXiv:0909.4229v3, Theorem~4.3, pp.~28--30, and Example~4.4, p.~30.',r'\cite[Theorem~4.3 and proof, pp.~28--30; Example~4.4, p.~30]{Cegarra2010Fibres}.')
        s=s.replace('33--35.  Since',r'33--35 \cite[Lemma and proof, pp.~33--34]{Fiedorowicz2002}. Since')
        s=s.replace('pp.~20--21, sends the free unit',r'pp.~20--21 \cite{ClarkeSchererZeilberger2026}, sends the free unit')
    for k,m in enumerate(re.finditer(r'\\begin\{(theorem|proposition|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',s,re.S)):
        kind,title,label,statement=m.groups()
        facts[label]=dict(kind=kind,title=title,statement=statement.strip(),number=f'{ch}.{first+k}',chapter=ch,stem=stem)
    bodies[stem]=s
assert len(facts)==4
inv=tab(b/'INVENTORY.tsv')
orig=next(r for r in inv if r['source']=='index' and r['source_id']=='E:DER_EDITORS_ANSWERS:I.1')
assert not orig['status']
reasons={
 'thm:unpointed-fracture':'Two parameter-compatible Kan cylinders construct the four specified unit maps coherently. Pointwise cartesian detection gives the unpointed fracture square; empty-inclusion Hom calculations prove the exact exceptional-adjoint boundary and opposition gives the presheaf convention.',
 'prop:equivalence-transport-obstruction':'Cartesian sections give a strict diagram and an equivalence of total categories over the base. Factoring through the small two-category of categorical equivalences and using Cegarra’s fibre comparison makes all higher connecting maps vanish.',
 'cor:rectangular-equivalence-transport-obstruction':'Fiedorowicz’s exact five-element monoid has sphere classifying space. Its nonzero third homotopy group excludes a contractible total if all cartesian transports are categorical equivalences.',
 'prop:free-rectangle-nonequivalent-transports':'The constant-zero self-adjoint functor on finite pointed sets interprets every nonidentity free unit as a nonisomorphism. Thus each corresponding free transport fails to be a categorical equivalence; the free candidate is not excluded by the preceding obstruction.'}
lib={r['eid']:r for r in tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'))}
if 'E:DER_EDITORS_ANSWERS:I.1' in lib:
    l=lib['E:DER_EDITORS_ANSWERS:I.1'];s=bodies['unpointed_fracture'];j=s.index('\\end{theorem}')+len('\\end{theorem}')
    bodies['unpointed_fracture']=s[:j]+'\n'+r'\resultslibrary{'+l['library_number']+'}{'+l['url'].replace('#',r'\#')+'}'+s[j:]
for stem,s in bodies.items(): (b/'chapters'/f'{stem}.tex').write_text(s)
for label,q in facts.items():
    r={k:'' for k in inv[0]};r.update(row_id=f'B-PRINTED-CH{q["chapter"]}-{q["number"].split(".")[1]}',source='printed statement',source_id=label,kind=q['kind'],statement=q['statement'],place=f'Chapter {q["chapter"]}',printed_label=label,status='proved',checks='Complete distinct root proof and primary-source review '+now,credited_to='Human inputs and inherited/current AI contributions separately recorded in PROVENANCE.tsv',reason=reasons[label],processing_state='mathematically checked; production delta pending',source_title=q['title'],printed_components=label);inv.append(r)
q=facts['thm:unpointed-fracture']
orig.update(statement=q['statement'],place='Chapter 2',printed_label='thm:unpointed-fracture',status='proved',checks='Full extracted original mathematical scope and all arrow conventions checked '+now,credited_to='Groth; Lurie for the named human inputs; AI lineage in PROVENANCE.tsv',reason=reasons['thm:unpointed-fracture']+' The missing historical antecedents are not reconstructed, and the pullback is explicitly the coherent homotopy pullback.',processing_state='decided at exact original scope; production delta pending',printed_components='thm:unpointed-fracture')
write(b/'INVENTORY.tsv',inv)
prov=tab(b/'PROVENANCE.tsv')
for r in tab(f/'PROVENANCE.tsv'):
    q=facts['thm:unpointed-fracture'];r['statement']='Theorem '+q['number']+' ('+q['title']+') [thm:unpointed-fracture]'
    r['role']='uses' if r['names'].strip() else 'completes'
    r['names']=';'.join(x.strip().split()[-1] for x in r['names'].split(';') if x.strip())
    r['read']+=' Root direct readings and exact limits are in records/unpointed_fracture/ROOT_REVIEW.md. The source’s infinity-category formalism is not assumed to present every derivator.'
    r['checked_by']=who+'; complete distinct proof and source review';r['checked_at']=now;prov.append(r)
data={
 'prop:equivalence-transport-obstruction':('Cegarra','Cegarra2010Fibres','Definition 4.1 and construction pp.24–27; Theorem 4.3 and full local proof pp.28–30; Example 4.4 p.30; arXiv v3'),
 'cor:rectangular-equivalence-transport-obstruction':('Fiedorowicz;Cegarra','Fiedorowicz2002;Cegarra2010Fibres','Fiedorowicz Lemma and explicit resolution proof, published pp.33–34; preceding Cegarra-based proposition'),
 'prop:free-rectangle-nonequivalent-transports':('Clarke;Scherer;Zeilberger','ClarkeSchererZeilberger2026','Theorem 1.17 and interpretation proof, arXiv v3 pp.20–21; actual chosen push/pull adjunctions on p.21')}
for label,(names,sources,locators) in data.items():
    q=facts[label];r={k:'' for k in prov[0]};r.update(statement=q['kind'].capitalize()+' '+q['number']+' ('+q['title']+') ['+label+']',role='uses',names=names,sources=sources,locators=locators,new_and_whose='Complete current deduction: GPT-6 Astra (OpenAI), ChatGPT Pro mode; alpoge_source_audit. The exact sphere theorem and homotopy-fibre comparison are human inputs. No priority claim. '+reasons[label],read='Root read the complete proof and the exact primary loci, with limits recorded in records/equivalence_transports/ROOT_REVIEW.md. A separate worker supplied a statement-only re-proof with an explicit bar-comparison dependency, without claiming source inspection.',checked_by=who+'; full distinct proof and source review',checked_at=now);prov.append(r)
pr={k:'' for k in prov[0]};pr.update(statement='paper',role='rests_on',names='Cegarra;Fiedorowicz',sources='Cegarra2010Fibres;Fiedorowicz2002',locators='Cegarra Theorem 4.3 and Example 4.4 pp.28–30, arXiv v3; Fiedorowicz Lemma pp.33–34',new_and_whose='Known human inputs for the categorical-equivalence transport obstruction. The unrestricted bifibration gate remains open.',read='Exact primary statements and complete local proofs directly read by root.',checked_by=who,checked_at=now);prov.append(pr)
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv');events=tab(b/'CHECK_EVENTS.tsv')
for label,q in facts.items():
    rec='unpointed_fracture' if q['chapter']==2 else 'equivalence_transports'
    tiers.append(dict(zip(tiers[0],[label,'d','whole current printed statement','a: named human inputs read directly at the recorded loci','Whole derivator formulation or new application is proved from the inspected human results; no exact complete human statement with this wording is asserted','records/'+rec+'/ROOT_REVIEW.md'])))
    r={k:'' for k in events[0]};r.update(statement_id=label,date=now,who=who,type='distinct-worker full proof and primary-source review',outcome='PASS. '+reasons[label],original_statement_id='E:DER_EDITORS_ANSWERS:I.1' if q['chapter']==2 else 'No whole original EID decided; necessary subclass restriction and exact nonapplication to the free candidate');events.append(r)
write(b/'SOURCE_TIERS.tsv',tiers);write(b/'CHECK_EVENTS.tsv',events)
dest=b/'records/unpointed_fracture';dest.mkdir(parents=True,exist_ok=True)
for p in f.iterdir():
    if p.is_file():shutil.copy2(p,dest/p.name)
dest=b/'records/equivalence_transports';dest.mkdir(parents=True,exist_ok=True)
for name in ['EQUIVALENCE_TRANSPORT_OBSTRUCTION.md','equivalence_transport_obstruction_section.tex','EQUIVALENCE_TRANSPORT_OBSTRUCTION_RECEIPT.json']:
    shutil.copy2(e/name,dest/name)
shutil.copy2(e/'ROOT_EQUIVALENCE_TRANSPORT_REVIEW.md',dest/'ROOT_REVIEW.md')
shutil.copy2(f/'INDEPENDENT_EQUIVALENCE_TRANSPORT_CHECK.md',dest/'INDEPENDENT_STATEMENT_CHECK.md')
(b/'records/FRACTURE_TRANSPORT_EDITORIAL_ADAPTATIONS.json').write_text(json.dumps({'at_utc':now,'changes':['TikZ column separators in the fracture chapter adapted to the existing preamble.','Three transport statements receive descriptive titles.','Three existing inline human source credits receive bibliography links.'],'mathematics_changed':False,'author_hashes':{str(p):h for p,_,_,_,h in packets}},indent=2)+'\n')
bp=b/'TOME_references.bib';bib=bp.read_text()
newbib=(f/'references.bib').read_text()+r'''
@misc{Cegarra2010Fibres,
 author={Cegarra, Antonio M.},
 title={Homotopy Fibre Sequences Induced by 2-Functors},
 year={2010}, eprint={0909.4229}, archivePrefix={arXiv},
 url={https://arxiv.org/abs/0909.4229v3},
 note={Version 3, 25 March 2010. Definition 4.1 pp.24--27; Theorem 4.3 and proof pp.28--30; Example 4.4 p.30.},
 keywords={verified}
}
@article{Fiedorowicz2002,
 author={Fiedorowicz, Zbigniew},
 title={A counterexample to a group completion conjecture of {J C Moore}},
 journal={Algebraic \& Geometric Topology}, volume={2}, year={2002}, pages={33--35},
 doi={10.2140/agt.2002.2.33},
 url={https://msp.org/agt/2002/2-1/agt-v2-n1-p03-p.pdf},
 note={The Lemma and its explicit five-element monoid and resolution proof are on pp.33--34.},
 keywords={verified}
}
'''
for block in re.split(r'(?=^@)',newbib,flags=re.M):
    m=re.match(r'@\w+\{([^,]+),',block)
    if m and not re.search(r'@\w+\{'+re.escape(m[1])+',',bib):bib+='\n'+block.strip()+'\n'
bp.write_text(bib)
for anchor,addition in [('ordinal_adjoints','unpointed_fracture'),('free_bifibration_cone','equivalence_transports')]:
    x=r'\input{chapters/'+anchor+'}';t=t.replace(x,x+'\n'+r'\input{chapters/'+addition+'}',1)
needle='These are the proved deductions and constructions supplied in this text.'
t=t.replace(needle,r'''The unpointed coherent fracture is
Theorem~\ref{thm:unpointed-fracture}.
Proposition~\ref{prop:equivalence-transport-obstruction} and its two
consequences exclude categorical-equivalence transports over the sphere
base and verify that the ordinary free candidate lies outside that subclass.
'''+needle,1)
(b/'TOME.tex').write_text(t)
sp=b/'code/build_statement_status.py';s=sp.read_text();j=s.index('\n"""',s.index('DECISIONS = r"""')+20)
s=s[:j]+''.join('\n'+label+'|'+('r' if label=='thm:unpointed-fracture' else 'o')+'|'+reasons[label] for label in facts)+s[j:];sp.write_text(s)
subprocess.run([sys.executable,str(sp)],check=True)
receipt=dict(at_utc=now,new_printed_statements=4,new_original_decisions=['E:DER_EDITORS_ANSWERS:I.1'],printed_total=116,inventory_rows=len(inv),indexed_rows_with_current_status=sum(r['source']=='index' and bool(r['status']) for r in inv),chapter_counts=[18,17,27,16,38],production_status='pending build and visual admission',main_gate_limit='Only the categorical-equivalence transport subclass is excluded; the unrestricted ordinary free bifibration and strict primary existence gates remain unresolved.',writer_hashes={str(p):h for p,_,_,_,h in packets})
target.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
