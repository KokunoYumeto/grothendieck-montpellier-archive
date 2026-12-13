"""Reviewed Condition-3 placement of 33 exact human-source occurrences.

Original author packets remain immutable. This is an editorial integration,
not an independent reproof and not an extension to either held candidate.
"""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re

R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
P = R.parent / 'records/C2'
B = R / 'records/C2/KNOWN_STACKS_FOLLOWUP_ALGEBRA'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
AUTHOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p, obj): p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
def read(p):
    with p.open(newline='') as f:
        d = csv.DictReader(f, delimiter='\t')
        return d.fieldnames, list(d)
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        d = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        d.writeheader(); d.writerows(rows)
def relative(p): return str(p.relative_to(R)) if p.is_relative_to(R) else '../' + str(p.relative_to(R.parent))
def diff(before, after, name):
    return ''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True), fromfile=name+' before', tofile=name+' after'))

state = json.loads((C/'CURRENT_STATE.json').read_text())
assert (state['printed_occurrences'], state['printed_units']) == (353, 202)
assert not (C/'UNIT_MANIFEST_KNOWN_FOLLOWUP_33.json').exists()

families = {}
for letter, tail in [('A','FORMAL_ALGEBRA'),('B','GEOMETRIC_REGULARITY'),('C','ACTIONS_TORSORS'),('D','DESCENT_FOUNDATIONS')]:
    directory = B / ('BATCH_'+letter+'_'+tail)
    seal = json.loads((directory/'SEAL.json').read_text())
    families['ALGEBRA_'+letter] = {'directory':directory, 'seal':directory/'SEAL.json',
        'date':seal['sealed_utc'], 'review':directory/'ROW_REVIEW.json',
        'author':AUTHOR+'; TOME_I_A; /root/fresh_d11_projectivity', 'files':seal['files']}
for n in [1,2]:
    directory = P / ('KNOWN_STACKS_FOLLOWUP_GEOMETRY/batch%02d' % n)
    sealpath = directory / ('BATCH_%02d_READ_ONLY_SEAL_V1.json' % n)
    seal = json.loads(sealpath.read_text())
    families['GEOMETRY_'+str(n)] = {'directory':directory,'seal':sealpath,
        'date':seal['actual_sealed_at_utc'], 'review':directory/('BATCH_%02d_SOURCE_AWARE_REVIEW_V1.md' % n),
        'author':AUTHOR+'; TOME_I_A; /root/fresh_full_boundary', 'files':seal['files']}
directory = P / 'KNOWN_STACKS_PRINCIPAL_PARTS'
sealpath = directory/'ROOT_PACKET_01.seal.json'; seal = json.loads(sealpath.read_text())
families['PRINCIPAL'] = {'directory':directory,'seal':sealpath,'date':seal['sealed_at_utc'],
    'review':directory/'ROOT_SCOPE_REVIEW.md','author':AUTHOR+'; TOME_I_A; /root','files':seal['files']}
seals = []
for family, f in families.items():
    for x in f['files']:
        name = x.get('name', x.get('file', x.get('path')))
        q = f['directory']/name
        assert q.stat().st_size == x['bytes'] and sha(q) == x['sha256'], q
        assert q.stat().st_mode & 0o222 == 0, q
    seals.append({'family':family,'path':relative(f['seal']),'sha256':sha(f['seal']), 'date':f['date']})
edseal = json.loads((B/'DELIVERY_REVIEW_V1/SEAL.json').read_text())
for x in edseal['files']:
    q = B/'DELIVERY_REVIEW_V1'/x.get('name',x.get('file',x.get('path')))
    assert q.stat().st_size == x['bytes'] and sha(q) == x['sha256']

specs = []
for family, f in families.items():
    if family.startswith('ALGEBRA_'):
        for x in json.loads(f['review'].read_text())['entries']:
            tag = x.get('tag') or x['source']['tag']
            check = x['individual_review']
            clauses = check.get('clauses_retained') or check.get('hypothesis_and_clause_checks') or []
            specs.append({'id':x.get('eid') or x['row']['eid'], 'tag':tag,
                'label':'known-stacks-0321' if tag == '0322' else x['label'],
                'hash':x['row']['full_row_text_sha256'],'locator':x['source']['displayed_locator'],
                'url':x['source']['url'], 'family':family, 'check':' '.join(clauses),
                'source_read_limit':x['source']['proof_limit']})
    elif family.startswith('GEOMETRY_'):
        n = int(family[-1])
        for x in json.loads((f['directory']/('BATCH_%02d_OCCURRENCES_V1.json'%n)).read_text())['occurrences']:
            if x['status'].startswith('HOLD'): continue
            specs.append({'id':x['eid'],'tag':x['eid'].split('-')[-1],'label':x['proposed_label'],
                'hash':x['provided_text_sha256'],'locator':x['primary_locator'], 'url':x['primary_url'],
                'family':family,'check':x['scope'],'source_read_limit':
                'Definition or remark has no separate proof where stated; all displayed mathematical statements and printed proofs were read. Linked prerequisites were not recursively expanded.'})
    else:
        sources = {x['tag']:x for x in json.loads((f['directory']/'SOURCE_READ_MANIFEST_01.json').read_text())['items']}
        for x in json.loads((f['directory']/'ROOT_ADMISSION_PROPOSAL_01.json').read_text())['rows']:
            specs.append({'id':x['row_id'],'tag':x['tag'],'label':x['proposed_label'],
                'hash':x['source_text_sha256'],'locator':sources[x['tag']]['locator'], 'url':x['url'],
                'family':family,'check':x['root_comparison'],
                'source_read_limit':'Complete displayed statement and printed proof read; referenced prerequisites and the omitted uniqueness detail are not newly claimed fully expanded.'})
ids = {x['id'] for x in specs}
assert len(specs) == len(ids) == 33
assert not {'E:stacks:tag-04TU','E:stacks:tag-0H94'} & ids
assert len({x['label'] for x in specs}) == 32
csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:
    raw = {x['eid']:x for x in csv.DictReader(f, delimiter='\t') if x['eid'] in ids}
assert len(raw) == 33
for x in specs: assert hashlib.sha256(raw[x['id']]['text'].encode()).hexdigest() == x['hash'], x['id']
iv, inv = read(R/'INVENTORY.tsv'); im = {x['row_id']:x for x in inv}
assert all(not im[rid]['status'] and im[rid]['printed_label'] == 'not printed' for rid in ids)
af, ad = read(C/'C2_ADJUDICATIONS.tsv'); hf, human = read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids & {x['row_id'] for x in ad}
assert not ids & {x['row_id'] for x in human}

# All of these views were actually displayed and read. A failed oversized
# six-page call is excluded: the six descent pages were reopened individually.
web = {
 '04MG':('turn497946588view0','22–44'),'056Q':('turn497946588view1','22–33'),
 '05PX':('turn497946588view2','23–26'),'062T':('turn497946588view3','22'),
 '09CK':('turn185779044view0','23–38'),'09CN':('turn185779044view1','23–58'),
 '0H8Z':('turn185779044view2','22–24'),'0H93':('turn185779044view3','23–29'),
 '00TI':('turn205843787view0','22–26'),'031H':('turn205843787view1','23–25'),
 '031K':('turn205843787view2','23–29'),'04EG':('turn205843787view3','22–24'),
 '0321':('turn717465265view0','25–31'),'0322':('turn717465265view1','23–48'),
 '00TF':('turn717465265view2','23–33'),'0381':('turn717465265view3','22–36'),
 '0382':('turn717465265view4','22'),'038T':('turn717465265view5','22–25'),
 '022Z':('turn881209132view0','22–25'),'0498':('turn881209132view1','21–24'),
 '049A':('turn881209132view2','23–31'),'049B':('turn881209132view3','22–24'),
 '00IA':('turn492709413view0','23–26'),'01OB':('turn492709413view1','22–27'),
 '01Z0':('turn264776033view0','23–36'),'023E':('turn264776033view1','22–23'),
 '026F':('turn167095566view0','22–27'),'02ZF':('turn167095566view1','23–33'),
 '068Z':('turn581146580view0','23–39'),'0690':('turn581146580view1','23–38'),
 '07ED':('turn157980816view0','23–31'),'07EG':('turn157980816view1','23–28'),
 '07EL':('turn157980816view2','22–50')}
assert set(web) == {x['tag'] for x in specs}
aux = [
 ('05PT','turn310566891view0','0–61 displayed; complete Definition4.22.1 at23–35'),
 ('09CH','turn310566891view1','0–99 displayed, not the entire196-line section; definition, representability and first-order passages'),
 ('09CL','turn310566891view2','complete definition at22'),
 ('0H90','turn310566891view3','complete statement and proof23–33'),
 ('086P','turn766193459view0','complete Situation32.4.5 at22; visible comments also read'),
 ('01O4','turn766193459view1','complete statement and displayed proof22–27'),
 ('02ZB','turn344003758view0','complete definition23–26; visible comments also read'),
 ('00I9','turn344003758view1','complete definition23–28, including valuation via maximal domination'),
 ('07EB','turn548090080view0','complete continuous square-zero definition22–26'),
 ('07NI','turn548090080view1','complete definition23'),
 ('07EC','turn548090080view2','complete two-clause statement and proof23–34'),
 ('07E5','turn990715881view0','complete statement and displayed proof22–56'),
 ('0638','turn770350687view0','entire displayed section0–137, including definition and the69-equivalence warning at101')]
notes = {
 'ALGEBRA_A': 'Ordinary formal smoothness quantifies every square-zero algebra test and adds neither uniqueness nor finite presentation. Composition, the split differential sequence and localization retain their exact source hypotheses. The field-extension criterion keeps all five characteristic-zero conclusions and all six equivalent positive-characteristic conditions for arbitrary extensions. The two exact occurrences 0321 and0322 share one complete proposition, with a single primary printed label; the extra adjacent label is removed from the derivative so it cannot pollute INVENTORY.statement. Cohen/EGA credit in the existing power-series argument remains, with a cross-reference replacing only the repeated field criterion. The official031H page explicitly omits its proof with a hint; no unwritten proof is claimed read.',
 'ALGEBRA_B': 'The00TF finite-presentation hypothesis holds after one localization near the chosen source prime; flatness is only at the local map, and the fibre test is at its induced prime. Geometric regularity for a Noetherian algebra tests all finitely generated field extensions or equivalently finite purely inseparable extensions. The scheme definition quantifies all points over x after every finitely generated field extension. No finite-type hypothesis is added to the algebra definitions.',
 'ALGEBRA_C': 'The action and equivariance tests quantify every T/S. Pseudo torsor means the displayed action-pair map is an isomorphism; triviality uses left translation. The unqualified torsor convention is fpqc, while the represented-sheaf lemma is stated only for the five listed topologies. No flatness or finite-presentation assumption on G is inserted. The coordinate-frame right action is unchanged; the bridge g*x=x*g^{-1} explains the convention. Definitions have no proof, and the049B source proof is explicitly omitted. The SGA3 footnote is indirect source credit only, not a new direct SGA3 reading.',
 'ALGEBRA_D': 'The valuation ring has fraction field exactly K although the given local subring need not. Reading00I9 verifies the maximal-domination convention used by the source proof. The projective-bundle convention allows every quasi-coherent module, with all twists invertible by the separately read degree-one-generated lemma01O4. The inverse-limit sections theorem retains directedness, qcqs terms, affine transitions, a chosen base index, and arbitrary quasi-coherent coefficients; the sealed author erratum changes only “be a directed inverse system” to “be the limit of a directed inverse system”. Zariski descent holds for every open cover. The stack definition is for categories, not just groupoids, and uses fibrewise Hom presheaves on the slice. The full descent-category equivalence is retained; its source proof is explicitly omitted.',
 'GEOMETRY_1': 'The profinite spectrum proposition keeps eight actual mathematical criteria, including the zero-ring case; the source editorial ninth placeholder is excluded. The pro-category Hom formula uses I-op for precomposition, and the complete cone/retraction/eventual-factorization definition from05PT supplies its essentially-constant characterization. This is a known remark with no separately printed proof. Relative effective Cartier divisors require D flat over S, not X flat over S; arbitrary base change is retained. The separately supplied04TU clarification was read but is not admitted or printed here: the unqualified total-category isomorphism criterion and its fibrewise correction remain held for the parent review.',
 'GEOMETRY_2': 'For068Z, j is locally finitely presented and the entire conormal sequence is locally split exact. The Koszul conclusion requires both j and ji; the other two conclusions require ji in their stated class. The official proof wording “Since i” at line36 refers to finite generation of the ideal of j; the statement and the printed mechanism correctly use j, already corrected in the supplied statement. This is not a new theorem or novelty claim. For0690, the three precise pairs of conditions are retained; the nearby double-point warning rules out replacing them by j and ji alone. Completion uses two finitely generated ideals in arbitrary rings, no Noetherian or local assumption. Adic base change uses the ordinary tensor product and an arbitrary ideal, with no flatness assumption. The regularity theorem is for a Noetherian local algebra, not necessarily finite type, and for the maximal-ideal adic topology; both characteristic-zero clauses and all five positive-characteristic clauses are retained. The Jacobi–Zariski injection is identified explicitly. The separate ordinary/discrete formal-smoothness results are not substituted.',
 'PRINCIPAL': 'Principal parts represent operators for every order and arbitrary modules, with type-correct factorization D=alpha composed with d. The first-order short exact sequence and arbitrary scalar extension have no flatness hypothesis. In0H93 the source first sentence has an unbound R-prime, whereas its displayed map and proof use R; the derivative explicitly defines both diagonal ideals over R and uses the first tensor-factor action. All orders and the differential consequence are retained. The09CH universal-operator paragraph has a reversed written composition; the derivative uses the type-correct formula. Both bounded notation clarifications were already identified in the author review, are not new discoveries or false-result admissions, and leave the original source packets unchanged. The separate0H94 candidate remains excluded.'}

reviews = {}
for family, f in families.items():
    selected = [x for x in specs if x['family']==family]
    lines = ['# Distinct source and scope review: '+family,'','Author: '+WHO+'.',
        'Actual completion and registration: '+NOW+'.','','## Verdict and reading boundary','',
        'PASS for exactly '+str(len(selected))+' listed known human occurrences under Condition3. This is source-aware placement, not a statement-blind proof, a new mathematical result, a human expert review, or a formal certificate. None is added to NewFindings.','',
        'The complete proposed statement fragment and the complete author scope review were read. Every original statement block was separately displayed and compared; every full original text-payload hash is rechecked below. Hash verification does not claim rereading all embedded original proofs. Each official page was separately opened, its full mathematical statement and every displayed proof read, with the no-proof and omitted-proof limits below. Visible comments were read where displayed; linked dependencies were not recursively expanded. The failed oversized six-tag descent display is excluded from reading credit: all six pages were subsequently reopened successfully. The earlier truncated combined book display is also excluded for its missing middle; the relevant power-series, valuation and frame-convention passages were reopened completely.','',
        notes[family],'','## Exact occurrence comparisons','','| Occurrence | Printed label | Primary locator and URL | Actual separate read | Scope |','|---|---|---|---|---|']
    for x in selected:
        ref, span = web[x['tag']]
        lines.append('| '+x['id']+' | '+x['label']+' | '+x['locator']+'; '+x['url']+' | '+ref+', mathematical lines '+span+' | '+x['check']+' '+x['source_read_limit']+' |')
    lines += ['', '## Preservation and integration','',
        'The author packet seal is '+relative(f['seal'])+', SHA256 '+sha(f['seal'])+', dated '+f['date']+'. Its original reader, dates, source bodies outside the project, and exact input locators remain unchanged. The new derivative distributes these statements by subject and preserves all already printed proofs. Definitions are now recognized by the inventory extractor. Two D11 bibliography labels are normalized numerically and the already authorized uncertain letter date is printed as August1967 in two narrative passages; these editorial changes have no mathematical movement.','',
        'The prior353/202 pair and its514-page visual PASS remain bound to their exact hashes. This placement produces386 occurrences and234 units after the central refresh; the new PDF pair requires its own compilation, geometry and every-page visual inspection. Whole-volume completeness is not asserted.','']
    p=C/('KNOWN_FOLLOWUP_'+family+'_DISTINCT_REVIEW.md');p.write_text('\n'.join(lines));p.chmod(0o444);reviews[family]=p
    dump(p.with_suffix('.receipt.json'),{'at':NOW,'who':WHO,'verdict':'PASS exact Condition3 scopes','sha256':sha(p),
        'ids':[x['id'] for x in selected],'source_aware':True,'independent_reproof':False,'new_findings':False,
        'web_reads':{x['tag']:web[x['tag']] for x in selected},'author_seal':relative(f['seal']),'author_seal_sha256':sha(f['seal'])})
dump(C/'KNOWN_FOLLOWUP_33_ACTUAL_READ_LEDGER.json',{'at':NOW,'who':WHO,'principal_reads':web,
    'auxiliary_reads':[{'tag':t,'ref':v,'scope':s} for t,v,s in aux],
    'source_texts_in_project':False,'new_reading_of_all_cited_dependencies':False,
    'failed_or_truncated_outputs':'The failed six-page open is not counted; missing book-passages were reopened. No hidden/truncated text receives reading credit.'})

# Prepare all derivatives before writing any mutable manuscript/table.
envpattern = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|example|remark|definition)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
def block(text, label):
    matches = [m for m in envpattern.finditer(text) if m[2]==label]
    assert len(matches)==1,label
    return matches[0].group(0)+'\n'
def chunk(text,label):
    starts = list(envpattern.finditer(text)); target = [i for i,m in enumerate(starts) if m[2]==label]
    assert len(target)==1,label
    i=target[0];start=starts[i].start();end=starts[i+1].start() if i+1<len(starts) else len(text)
    piece=text[start:end]
    # A following subsection belongs to the next subject, not this statement.
    return piece.split('\\subsection{',1)[0].strip()+'\n'

Atext=(families['ALGEBRA_A']['directory']/'STATEMENTS.tex').read_text()
Atext=re.sub(r'^%.*\n','',Atext,flags=re.M).replace(r'\label{known-stacks-0321}\label{known-stacks-0322}',r'\label{known-stacks-0321}')
Btext=(families['ALGEBRA_B']['directory']/'STATEMENTS.tex').read_text()
Btext=re.sub(r'^%.*\n','',Btext,flags=re.M)
Ctext=(families['ALGEBRA_C']['directory']/'STATEMENTS.tex').read_text()
Ctext=re.sub(r'^%.*\n','',Ctext,flags=re.M)
Dtext=(families['ALGEBRA_D']['directory']/'STATEMENTS.tex').read_text()
g1=(families['GEOMETRY_1']['directory']/'BATCH_01_BASIC_FACTS_V1.tex').read_text()
g2=(families['GEOMETRY_2']['directory']/'BATCH_02_IMMERSIONS_ADIC_V1.tex').read_text()
parts=(families['PRINCIPAL']['directory']/'KNOWN_PRINCIPAL_PARTS.tex').read_text()
parts=parts.replace('\\label{sec:known-principal-parts}\n\n','\\label{sec:known-principal-parts}\n\n\\emph{Methods: universal differential operators, diagonal ideals, base change\nand unique lifting through nilpotent thickenings.}\n\n')
parts=parts.replace('For every integer $n\\ge0$ and every $S$-module $M$, there is','For any ring map $R\\to S$, every integer $n\\ge0$, and every\n$S$-module $M$, there is')
parts=parts.replace('Formally etale change',r"Formally \'etale change").replace('is formally etale. Define',r"is formally \'etale. Define")
parts=parts.replace(' \\ \\longrightarrow\\\n',' \\xrightarrow{\\ \\sim\\ }\n')

geometry='\\section{Geometric conventions and conormal sequences}\n\\label{sec:known-geometric-conventions}\n\\emph{Methods: clopen spectra, flat Cartier quotients, relative Proj\nand split conormal sequences.}\n\n'
geometry+=chunk(g1,'c2knowngeom:profinite-spectrum')+'\n'+block(Dtext,'known-stacks-01OB')+'\n'
geometry+=chunk(g1,'c2knowngeom:relative-cartier')+'\n'+chunk(g1,'c2knowngeom:cartier-base-change')+'\n'
geometry+=g2.split('\\subsection{Adic formal smoothness}',1)[0]
limits='\\section{Pro-objects and sections in scheme limits}\n\\label{sec:known-pro-limits}\n\\emph{Methods: cofiltered diagrams, constant pro-objects, affine transition\nmaps and filtered colimits of quasi-coherent modules.}\n\n'
limits+=chunk(g1,'c2knowngeom:pro-category')+'\n'+(B/'DELIVERY_REVIEW_V1/EDITORIAL_ERRATUM_01Z0.tex').read_text()
formal='\\section{Formal smoothness and geometric regularity}\n\\label{sec:known-formal-geometry}\n\\emph{Methods: square-zero lifting, split differential sequences, field\nextensions, continuous lifts and adic completion.}\n\n'
formal+=Atext+'\n'+Btext+'\n\\subsection{Adic formal smoothness}'+g2.split('\\subsection{Adic formal smoothness}',1)[1]
descent='\\section{Descent and torsor conventions}\n\\label{sec:known-descent-torsors}\n\\emph{Methods: Zariski gluing, fibrewise morphism sheaves, descent categories\nand represented group actions.}\n\n'
descent+='\n'.join(block(Dtext,l) for l in ['known-stacks-023E','known-stacks-026F','known-stacks-02ZF'])
descent+='\n'+Ctext+'\nFor a right action, the corresponding left action is $g*x=x\\cdot g^{-1}$.\nThe coordinate frames below retain their right action by composition.\n\n'

before={};after={}
def stage(rel,new):
    p=R/rel;before[rel]=p.read_text() if p.exists() else '';after[rel]=new
stage('chapters/03_known_geometry.tex',geometry)
stage('chapters/05_known_limits.tex',limits)
stage('chapters/07_known_formal_geometry.tex',formal)
p=R/'chapters/06_natural_bundles.tex';old=p.read_text();anchor='\\chapter{Representable functors and moduli}\n';assert old.count(anchor)==1
stage(str(p.relative_to(R)),old.replace(anchor,anchor+descent+parts+'\n'))
p=R/'chapters/11_valuation.tex';old=p.read_text();anchor='and finite inertia quotients.}\n';assert old.count(anchor)==1
new=old.replace(anchor,anchor+'\n'+block(Dtext,'known-stacks-00IA'))
oldphrase='in the larger field by Tag~00IA \\citep{Stacks}.'
assert oldphrase in new
new=new.replace(oldphrase,'in the larger field by Lemma~\\ref{known-stacks-00IA}.')
stage(str(p.relative_to(R)),new)
p=R/'chapters/07_power_series.tex';old=p.read_text()
oldpara='A field extension is formally smooth\nexactly when it is separable, by Cohen\'s theorem'
assert oldpara in old
new=old.replace(oldpara,'The field-extension criterion in\nProposition~\\ref{known-stacks-0321} is Cohen\'s theorem')
stage(str(p.relative_to(R)),new)
for name in ['01_presentations.tex','01_closed_relations.tex']:
    p=R/'chapters'/name;old=p.read_text();assert old.count('27 August 1967')==1
    stage(str(p.relative_to(R)),old.replace('27 August 1967','August 1967'))
p=R/'TOME.tex';old=p.read_text();new=old
for anchor,addition in [('\\input{chapters/03_morphisms.tex}\n','\\input{chapters/03_known_geometry.tex}\n'),
                        ('\\input{chapters/05_henselian.tex}\n','\\input{chapters/05_known_limits.tex}\n'),
                        ('\\input{chapters/07_known_regular.tex}\n','\\input{chapters/07_known_formal_geometry.tex}\n')]:
    assert new.count(anchor)==1
    new=new.replace(anchor,anchor+addition)
stage('TOME.tex',new)
p=R/'TOME_BIBLIOGRAPHY.tex';old=p.read_text();new=old
bibpath=C/'D11_PROJECTIVITY_BIBITEMS.json';bibold=bibpath.read_text();bib=json.loads(bibold)
for key in ['c2d11:StacksProjectivity','c2d11:StacksFormalSmooth']:
    a='\\bibitem[The Stacks Project Authors]{'+key+'}';b='\\bibitem{'+key+'}'
    assert new.count(a)==1 and bib[key].count(a)==1
    new=new.replace(a,b);bib[key]=bib[key].replace(a,b)
stage('TOME_BIBLIOGRAPHY.tex',new)
stage(str(bibpath.relative_to(R)),json.dumps(bib,ensure_ascii=False,indent=2)+'\n')
p=R/'code/C2_integrate.py';old=p.read_text()
new=old.replace('(theorem|lemma|proposition|corollary|example|remark)\\}', '(theorem|lemma|proposition|corollary|example|remark|definition)\\}')
assert new!=old
needle=" row['reason']='Occurrence '+row['row_id']+' is represented by '+unit['label']+'. Its accepted scope is covered by the printed statement; the exact adjudication and variant relation remain in '+_ledger+'. Complete proof and exact human locators are in '+unit['chapter']+'.'"
assert needle in new
replacement=" _documentation=('The exact statement and precise human citation are in ' if row['status'].startswith('known') else 'Complete proof and exact human locators are in ')\n row['reason']='Occurrence '+row['row_id']+' is represented by '+unit['label']+'. Its accepted scope is covered by the printed statement; the exact adjudication and variant relation remain in '+_ledger+'. '+_documentation+unit['chapter']+'.'"
new=new.replace(needle,replacement)
stage('code/C2_integrate.py',new)

statements={}
for rel,text in after.items():
    if rel.startswith('chapters/'):
        for m in envpattern.finditer(text):
            assert m[2] not in statements,m[2]
            statements[m[2]]={'statement':m[3].strip(),'file':rel,'environment':m[1]}
for x in specs:
    assert x['label'] in statements,x['label']
    assert '\\label{' not in statements[x['label']]['statement'],x['label']
assert len({statements[x['label']]['file'] for x in specs})==5

# Save exact editorial deltas before applying mutable derivatives.
editorial=[]
for rel,text in after.items():
    slug=rel.replace('/','__')
    patch=C/('KNOWN_FOLLOWUP_33_'+slug+'.patch')
    patch.write_text(diff(before[rel],text,rel))
    editorial.append({'file':rel,'before_sha256':hashlib.sha256(before[rel].encode()).hexdigest(),
        'after_sha256':hashlib.sha256(text.encode()).hexdigest(),'diff':relative(patch),'diff_sha256':sha(patch)})
for rel,text in after.items(): (R/rel).write_text(text)

extra_path=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(extra_path.read_text())
groups={};bindings=[]
for x in specs:
    rid=x['id'];tag=x['tag'];label=x['label'];family=x['family'];f=families[family]
    cluster='C2 known FOLLOWUP '+family+': '+tag;u=statements[label];key='C2KnownFollowup'+tag
    assert key not in extra['sources']
    boundary='Source-aware author review sealed '+f['date']+'; distinct comparison completed '+NOW+'. '+x['source_read_limit']+' No recursive reading or independent proof claim.'
    component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.',
        'locator':x['locator']+'; Tag '+tag+'; '+x['url'], 'actual_reader':f['author']+'; '+WHO,
        'actual_scope_read':x['check'], 'access_boundary':boundary}
    extra['sources'][key]=component
    credit='The Stacks Project Authors. Known human statement; source-aware placement by '+f['author']+' and '+WHO+'. No new result or independent-proof claim.'
    ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known-and-cited',
        'checked_scope':u['statement'],'relation_to_input':x['check']+' Exact source payload, placement and consolidation in KNOWN_FOLLOWUP_33_EXACT_BINDINGS.json.',
        'proof_record':u['file'],'comparison_record':relative(reviews[family]),'credited_to':credit,
        'human_source_placement':'Tier (a): '+component['locator'],'remaining_admission_work':'Exact occurrence admitted; new exact PDF and whole-volume gates remain separate.',
        'who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,
        'recorded_at':NOW,'event_id':'C2:KNOWN_FOLLOWUP_33:ADMISSION:'+rid,'proof_sha256':sha(R/u['file']),
        'comparison_sha256':sha(reviews[family])})
    human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Exact known human statement, individually compared and cited.',
        'checked_scope':u['statement'],'human_source_keys':key,'human_exact_locations':json.dumps({key:component['locator']},ensure_ascii=False),
        'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Exact primary source and original occurrence compared; no exhaustive priority claim.',
        'evidence':relative(reviews[family])+'; records/C2_INTEGRATION/KNOWN_FOLLOWUP_33_EXACT_BINDINGS.json',
        'original_reader':component['actual_reader'],'root_approval_record':relative(f['review']),'printed_label':label})
    g=groups.setdefault(label,[label,Path(u['file']).name,[],[]]);g[2].append(cluster);g[3].append(rid)
    bindings.append({'row_id':rid,'printed_label':label,'printed_statement':u['statement'],'file':u['file'],
        'original_text_sha256':x['hash'],'original_statement_at':raw[rid]['statement_at'],'original_proof_at':raw[rid]['proof_at'],
        'source_locator':component['locator'],'scope_relation':x['check'],'consolidation':'0321 and0322 in one complete field-criteria proposition' if tag in ['0321','0322'] else 'one exact occurrence to one new unit'})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(extra_path,extra)
dump(C/'UNIT_MANIFEST_KNOWN_FOLLOWUP_33.json',list(groups.values()))
for family,f in families.items():
    sel=[x for x in specs if x['family']==family];links=';'.join(dict.fromkeys(x['label'] for x in sel))
    events=[{'statement_id':sel[0]['label'],'date':f['date'],'who':f['author'],'type':'source and scope review',
        'outcome':'PASS exact known human statements','scope':'The author packet completed and was sealed at the stated time. Definitions, displayed proofs and omitted proofs retain their individual read limits; no first-exposure or independent-proof timestamp is invented.',
        'evidence':relative(f['review'])+'; '+relative(f['seal']),'independence':'Source-aware Condition3 placement only.','linked_statement_ids':links},
        {'statement_id':sel[0]['label'],'date':NOW,'who':WHO,'type':'distinct source and scope review','outcome':'PASS exact known human statements',
        'scope':'Complete proposed fragments, exact original statement blocks, and full displayed official statements/proofs compared. Every payload hash and author seal verified; individual limits and two-to-one field consolidation recorded.',
        'evidence':relative(reviews[family])+'; records/C2_INTEGRATION/KNOWN_FOLLOWUP_33_EXACT_BINDINGS.json','independence':'Distinct source-aware review; no statement-blind proof, human expert review or novelty claim.','linked_statement_ids':links}]
    write(C/('KNOWN_FOLLOWUP_'+family+'_CHECK_EVENTS.tsv'),['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_FOLLOWUP_33_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[353,202],'expected_after':[386,234],
    'new_occurrences':33,'new_units':32,'new_inventory_rows':0,'new_source_aware_events':14,'held_untouched':['E:stacks:tag-04TU','E:stacks:tag-0H94'],
    'bindings':bindings,'author_seals':seals,'editorial_diffs':editorial,
    'source_bodies_included':False,'known_statements_added_to_NewFindings':False,'old_proofs_retained':True,
    'pdf_gate':'PENDING new exact pair; the prior353/202 pass is not reused','whole_volume_complete':False})
print(json.dumps({'at':NOW,'expected_occurrences':386,'expected_units':234,'new_events':14,'reviews':[relative(p) for p in reviews.values()]}))
