"""Integrate one corrected original and two reviewed witness restrictions."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil, subprocess, sys

b = Path(__file__).resolve().parents[1]
w = Path('/workspace/scratch/09f3b1492ff9/work')
a = w / 'derivator_adjoint_strings'
n = w / 'supplementary/nul'
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
target = b / 'records/ADJOINTS_RECONSTRUCTION_INTEGRATION.json'
assert not target.exists()
def tab(p):
    return list(csv.DictReader(p.open(), delimiter='\t'))
def write(p, rows):
    with p.open('w', newline='') as f:
        z = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
        z.writeheader(); z.writerows(rows)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
packets = [
    (a/'ordinal_adjoint_strings.tex', 'ordinal_adjoints', 2, 16, '7cbed23723715dbfa8f65a7be2f33c405a042d8df9a89142c8b7f43cef009cc8'),
    (n/'RECONSTRUCTION_OBSTRUCTION.tex', 'reconstruction_obstruction', 5, 37, 'aa21ca859d5127d4e825388fc5252aa837c36751042d4502d007c95a5d7bcdd7'),
]
assert (a/'ROOT_REVIEW.md').exists() and (n/'ROOT_RECONSTRUCTION_REVIEW.md').exists()
facts = {}; bodies = {}
for p, stem, ch, first, h in packets:
    assert sha(p) == h, p
    s = p.read_text(); s = s[s.index('\\section'):]
    s = re.sub(r'\\begin\{tikzcd\}.*?\\end\{tikzcd\}', lambda m: m[0].replace('&', r'\&'), s, flags=re.S)
    bodies[stem] = s
    for k, m in enumerate(re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', s, re.S)):
        kind, title, label, statement = m.groups()
        facts[label] = dict(kind=kind, title=title, statement=statement.strip(), number=f'{ch}.{first+k}', chapter=ch, stem=stem)
assert len(facts) == 3
reasons = {
 'thm:ordinal-adjoint-strings': 'All finite-chain criteria and face/degeneracy adjunctions are proved. The unqualified constant-map sentence is corrected for singleton ordinals. The coherent mesh Serre symmetry and exceptional end adjunction yield the full stable continuation at every index and shift, without strength.',
 'lem:connective-spectrum-from-zero-space': 'Finite products and proper Moore-loop bars build the successive spaces in the generated stable class. Freudenthal in its exact growing range and compatible counits identify the desuspended telescope with the connective spectrum.',
 'prop:no-primary-infinite-loop-null-witness': 'The primary spectral bound and the explicit divisible-bottom cofiber argument give the exact connectivity threshold. Reconstruction excludes every possible infinite-loop structure on a nonzero null witness in the required stable class. This is a necessary restriction, not an existence or strictness result.',
}
inv = tab(b/'INVENTORY.tsv')
assert len(tab(b/'SOURCE_TIERS.tsv')) == 109
orig = next(r for r in inv if r['source']=='index' and r['source_id']=='E:DER_EDITORS_ANSWERS:I.2')
assert not orig['status']
for eid in ['E:DER_LOCALIZERS:A346', 'E:DER_LOCALIZERS:A3.decision']:
    assert not next(r for r in inv if r['source']=='index' and r['source_id']==eid)['status']
lib = {r['eid']:r for r in tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'))}
q = facts['thm:ordinal-adjoint-strings']; s = bodies[q['stem']]
l = lib.get('E:DER_EDITORS_ANSWERS:I.2')
if l:
    j = s.index('\\end{theorem}') + len('\\end{theorem}')
    s = s[:j] + '\n' + r'\resultslibrary{' + l['library_number'] + '}{' + l['url'].replace('#', r'\#') + '}' + s[j:]
    bodies[q['stem']] = s
for stem, body in bodies.items():
    (b/'chapters'/f'{stem}.tex').write_text(body)
for label, q in facts.items():
    r = {k:'' for k in inv[0]}
    r.update(row_id=f'B-PRINTED-CH{q["chapter"]}-{q["number"].split(".")[1]}', source='printed statement', source_id=label, kind=q['kind'], statement=q['statement'], place=f'Chapter {q["chapter"]}', printed_label=label, status='proved', checks='Distinct root full proof and primary-source review '+now, credited_to='Human inputs and inherited/current AI lineage are separately recorded in PROVENANCE.tsv', reason=reasons[label], processing_state='mathematically checked; production delta pending', source_title=q['title'], printed_components=label)
    inv.append(r)
q = facts['thm:ordinal-adjoint-strings']
orig.update(statement=q['statement'], place='Chapter 2', printed_label='thm:ordinal-adjoint-strings', status='false as stated, with the counterexample and the corrected statement', checks='Every mathematical clause and singleton exception checked against the full extracted original '+now, credited_to='Groth; Šťovíček for the named human constructions; inherited/current AI contributions separately in PROVENANCE.tsv', reason=reasons['thm:ordinal-adjoint-strings']+' The missing historical antecedents of Both right are not reconstructed.', processing_state='decided at exact corrected original scope; production delta pending', printed_components='thm:ordinal-adjoint-strings')
write(b/'INVENTORY.tsv', inv)
prov = tab(b/'PROVENANCE.tsv')
for idx, r in enumerate(tab(a/'PROVENANCE.tsv')):
    q = facts['thm:ordinal-adjoint-strings']
    r['statement'] = 'Theorem '+q['number']+' ('+q['title']+') [thm:ordinal-adjoint-strings]'
    r['role'] = 'completes' if idx < 2 else 'uses'
    r['names'] = ';'.join(x.strip().split()[-1] for x in r['names'].split(';') if x.strip())
    r['read'] += ' Root read the full candidate, original statement, and the primary proof loci specified in records/ordinal_adjoints/ROOT_REVIEW.md. The author-only strength discussion is not represented as a new root read.'
    r['checked_by'] = who+'; complete distinct review; no human expert review'
    r['checked_at'] = now
    prov.append(r)
for label, names, sources, locators in [
 ('lem:connective-spectrum-from-zero-space', 'May;Hatcher;Bachmann;Elmanto', 'May1975Classifying;Hatcher2002;BachmannElmanto2021Slices', 'May Section 7 pp.31–37 and Lemma 14.3 p.84; Hatcher Corollary 4.24 and full proof pp.360–361; Bachmann–Elmanto Lemma 18 and Proposition 20 pp.633–634 as a method comparison only'),
 ('prop:no-primary-infinite-loop-null-witness', 'Hatcher;Bousfield', 'Hatcher2002;Bousfield1996ULP', 'Hatcher Hurewicz and homological Whitehead loci previously read; Bousfield Section 2 pp.36–38, especially Theorem 2.10 and proof pp.37–38; the previously admitted spectral truncation proposition'),
]:
    q = facts[label]; r = {k:'' for k in prov[0]}
    r.update(statement=q['kind'].capitalize()+' '+q['number']+' ('+q['title']+') ['+label+']', role='uses', names=names, sources=sources, locators=locators, new_and_whose='Current complete deduction: GPT-6 Astra (OpenAI), ChatGPT Pro mode; supplementary_nul_continuation. Inherited witness question A346 retained as lineage; no whole original decision and no priority claim. '+reasons[label], read='Full candidate and both original scopes read by root. Actual direct and reused primary readings, including their limits, are in records/reconstruction/ROOT_REVIEW.md.', checked_by=who+'; full distinct proof and source review', checked_at=now)
    prov.append(r)
pr = {k:'' for k in prov[0]}
pr.update(statement='paper', role='rests_on', names='Groth;Šťovíček', sources='GrothStovicekDynkinA2016', locators='Inspected arXiv v1: Theorem 4.5 and proof pp.13–14; Proposition 4.8 p.15; Corollary 4.11 p.16; Serre formula and Lemma 5.16 p.21', new_and_whose='The coherent mesh and Serre symmetry are known human constructions. Their explicit use for the complete adjunction-string proof is separately credited.', read='Root directly read these complete local proofs and the Der 1–4 / stability / strength definitions.', checked_by=who, checked_at=now)
prov.append(pr); write(b/'PROVENANCE.tsv', prov)
tiers = tab(b/'SOURCE_TIERS.tsv'); events = tab(b/'CHECK_EVENTS.tsv')
for label, q in facts.items():
    rec = 'ordinal_adjoints' if q['chapter']==2 else 'reconstruction'
    tiers.append(dict(zip(tiers[0], [label, 'd', 'whole current printed statement', 'a: exact human inputs directly inspected at the recorded loci', 'Complete compound formulation or topological application proved from named primary inputs; no exact entire human theorem is claimed for this wording', 'records/'+rec+'/ROOT_REVIEW.md'])))
    r = {k:'' for k in events[0]}
    r.update(statement_id=label, date=now, who=who, type='distinct-worker full proof and primary-source review', outcome='PASS. '+reasons[label], original_statement_id='E:DER_EDITORS_ANSWERS:I.2' if q['chapter']==2 else 'E:DER_LOCALIZERS:A346 (partial witness restriction only; original not adjudicated)')
    events.append(r)
write(b/'SOURCE_TIERS.tsv', tiers); write(b/'CHECK_EVENTS.tsv', events)
for dest in [b/'records/ordinal_adjoints', b/'records/reconstruction']:
    dest.mkdir(parents=True, exist_ok=True)
for p in a.iterdir():
    if p.is_file(): shutil.copy2(p, b/'records/ordinal_adjoints'/p.name)
for p in n.iterdir():
    if p.is_file() and p.name.startswith(('RECONSTRUCTION_', 'ROOT_RECONSTRUCTION')):
        shutil.copy2(p, b/'records/reconstruction'/p.name)
shutil.copy2(n/'ROOT_RECONSTRUCTION_REVIEW.md', b/'records/reconstruction/ROOT_REVIEW.md')
(b/'records/ordinal_adjoints/TYPESETTING_ADAPTATION.json').write_text(json.dumps({'at_utc':now,'change':'Only TikZ column separators changed from & to the existing global escaped separator; align and cases environments unchanged.','author_tex_sha256':packets[0][4],'integrated_tex_sha256':sha(b/'chapters/ordinal_adjoints.tex')},indent=2)+'\n')
bp = b/'TOME_references.bib'; bib = bp.read_text()
for p in [a/'references.bib', n/'RECONSTRUCTION_REFERENCES.bib']:
    for block in re.split(r'(?=^@)', p.read_text(), flags=re.M):
        m = re.match(r'@\w+\{([^,]+),', block)
        if m and not re.search(r'@\w+\{'+re.escape(m[1])+',', bib):
            bib += '\n'+block.strip()+'\n'
bp.write_text(bib)
tp = b/'TOME.tex'; t = tp.read_text()
for anchor, addition in [('projection_formulas','ordinal_adjoints'),('primary_chain','reconstruction_obstruction')]:
    x = r'\input{chapters/'+anchor+'}'
    assert x in t
    t = t.replace(x, x+'\n'+r'\input{chapters/'+addition+'}', 1)
needle = 'The strict-bifibration, strict-intermediate,'
assert needle in t
t = t.replace(needle, r"Groth--\v{S}\v{t}ov\'{i}\v{c}ek's mesh gives infinite stable adjunction strings. Connective reconstruction excludes infinite-loop null witnesses at the stated threshold. "+needle, 1)
needle = 'These are the proved deductions and constructions supplied in this text.'
assert needle in t
t = t.replace(needle, r'''The complete corrected ordinal adjunction statement is
Theorem~\ref{thm:ordinal-adjoint-strings}.
Lemma~\ref{lem:connective-spectrum-from-zero-space} and
Proposition~\ref{prop:no-primary-infinite-loop-null-witness} prove the
connective reconstruction and the further restriction on possible witnesses.
'''+needle, 1)
tp.write_text(t)
sp = b/'code/build_statement_status.py'; s = sp.read_text()
j = s.index('\n"""', s.index('DECISIONS = r"""')+20)
origins = {'thm:ordinal-adjoint-strings':'r', 'lem:connective-spectrum-from-zero-space':'o', 'prop:no-primary-infinite-loop-null-witness':'o'}
s = s[:j]+''.join('\n'+label+'|'+origins[label]+'|'+reasons[label] for label in facts)+s[j:]
sp.write_text(s)
subprocess.run([sys.executable,str(sp)],check=True)
receipt = dict(at_utc=now, new_printed_statements=3, new_original_decisions=['E:DER_EDITORS_ANSWERS:I.2'], original_status='false as stated, with the counterexample and the corrected statement', original_scopes_not_adjudicated=['E:DER_LOCALIZERS:A346','E:DER_LOCALIZERS:A3.decision'], main_gate_reduction='Any sufficiently connected primary null witness in the stipulated stable class cannot admit any infinite-loop-space structure. Finite-loop witnesses and existence remain open.', printed_total=112, inventory_rows=len(inv), indexed_rows_with_current_status=sum(r['source']=='index' and bool(r['status']) for r in inv), chapter_counts=[18,16,27,13,38], production_status='pending build and visual admission', writer_hashes={str(p):h for p,_,_,_,h in packets})
target.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
