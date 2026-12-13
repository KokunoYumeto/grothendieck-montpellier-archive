"""Admit eleven separately checked full-scope corollaries of printed methods."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

b=Path(__file__).resolve().parents[1]
work=Path('/workspace/scratch/09f3b1492ff9/work/coverage_crosswalk')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
def tab(p): return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
    tmp.replace(p)
target=b/'RESULTS_REGISTRY.tsv'
assert not target.exists()
candidates=json.loads((work/'CANDIDATE_CROSSWALK.json').read_text())
chosen=[r for r in candidates['checks'] if r['coverage_verdict']=='complete' and r['relation']=='additional candidate']
assert len(chosen)==11
original={r['eid']:r for r in tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/ENTRIES_TOME.tsv'))}
inv=tab(b/'INVENTORY.tsv');by_eid={r['source_id']:r for r in inv}
printed={r['printed_label']:r for r in inv if r['source'] not in ('index','idea') and r['printed_label']!='not printed'}
names={
 'E:TOTAL_ASPHERICITY:A:audit-homologygluing':'Homological reverse excision by normalized chains',
 'E:TOTAL_ASPHERICITY:A:final-images':'Composition of ordinary final functors',
 'E:TOTAL_ASPHERICITY:A:audit-prop8and9a':'Presheaf density and zero-step Kan composition',
 'E:TOTAL_ASPHERICITY:A:elements-Kan':'The canonical component factorization for a presheaf',
 'E:POLES:B.3':'The specified covariant span totalization',
 'E:POLES:B.6':'Reverse-excision equivalence and the integral minimum',
 'E:POLES:D.1':'The integral minimum with its finite strictness witness',
 'E:POLES:D.3':'Desuspension and pointed cellular generation',
 'E:POLES:eq:cofibercriterion':'Cofiber detection transported across the specified comparison',
 'E:POLES:F.12':'Quotient of a sieve cover and pointed retracts',
 'E:SA32:B-item-200282':'Nerve covers and their opposite-category duals'}
rows=[];events=tab(b/'CHECK_EVENTS.tsv')
for candidate in chosen:
    eid=candidate['eid'];source=original[eid]['text'].strip()
    if source.startswith('{'):
        source=json.loads(source.rstrip(','))['statement']
    assert source==candidate['original_statement_full'].strip(),eid
    r=by_eid[eid];assert not r['status'],eid
    components=candidate['printed_components']
    assert all(x in printed for x in components),eid
    main=components[0]
    full_check=('Full original statement, each quantifier, all named components and the complete corollary argument read by root at '+now+
        '; distinct from the crosswalk author alpoge_source_audit. Same model, separate workers; no human review.')
    rows.append(dict(instance=eid,statement=source,method=names[eid],
        printed_components=';'.join(components),proof=candidate['formal_derivation'],
        quantifier_check=candidate['quantifier_comparison'],check=full_check,
        locator='; '.join(x+' in '+printed[x]['place'] for x in components),
        origin='refining a known result' if eid=='E:SA32:B-item-200282' else 'ours',
        origin_scope=('Reconstruction of the manuscript cover claim in the modern relative-localizer convention, including its cosieve dual.'
          if eid=='E:SA32:B-item-200282' else 'A routine compound consequence of the named human methods and admitted printed components; inherited/current AI assembly, without priority claim.'),
        statement_faithfulness=candidate['quantifier_comparison'],
        formal_or_ai_check=who+': targeted complete scope and corollary-proof review; writer alpoge_source_audit; no proof-assistant certificate.',
        human_expert_review='none recorded',
        human_provenance='PROVENANCE.tsv entries for the listed printed components; source readings in their dated admission records',
        ai_credit='Inherited source row at '+original[eid]['statement_at']+'; crosswalk by GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, alpoge_source_audit; distinct root check.'))
    r.update(statement=source,place=printed[main]['place']+'; RESULTS_REGISTRY.tsv, '+eid,
        printed_label=main,status='proved',checks=full_check,
        credited_to='Human inputs in the component provenance rows; inherited and current AI corollary assembly credited separately in RESULTS_REGISTRY.tsv',
        reason=names[eid]+'. '+candidate['quantifier_comparison'],
        processing_state='admitted full-scope routine corollary; registry argument independently checked '+now,
        printed_components=';'.join(components))
    event={k:'' for k in events[0]};event.update(statement_id=eid,date=now,who=who,
       type='distinct-worker full original-scope and corollary-proof review',
       outcome='PASS. '+candidate['formal_derivation'],original_statement_id=eid);events.append(event)
write(target,rows);write(b/'INVENTORY.tsv',inv);write(b/'CHECK_EVENTS.tsv',events)
dest=b/'records/corollary_registry';dest.mkdir(exist_ok=True)
for p in work.iterdir():
    if p.is_file() and p.suffix in ('.md','.tsv','.json','.py'):
        shutil.copy2(p,dest/p.name)
(dest/'ROOT_REVIEW.md').write_text(r'''# Eleven full-scope corollaries: distinct review

Root read all eleven full original mathematical statements and every proposed
derivation. The source-index comparison is checked literally, including the
statement field of the structured historical row. The crosswalk author is
alpoge_source_audit. Both workers are GPT-6 Astra (OpenAI), ChatGPT Pro mode,
SERIES_BOOK_VI. Verdict: all eleven selected corollaries are proved at their
complete indexed scopes. This does not admit any of the partial or negative
controls in the larger candidate report.

The homological assertion includes the zero ring: the normalized-chain short
exact sequence and mapping-cone proof require no nonzero coefficient. Ordinary
finality here is the explicitly printed presheaf convention. Composition follows
from the Kan-extension identity on terminal presheaves. For arbitrary
\(H:U^{\mathrm{op}}\to\operatorname{Set}\), density gives
\(\pi_!1_{U/H}\cong H\). The canonical factorization of \(p\pi\)
has target \(U'/p_!H\); each of its comma categories is one nonempty
connected component. These observations establish both the presheaf implication
and preservation by every further ordinary left Kan extension, without
confusing ordinary finality with homotopy finality.

The categorical cofiber has exactly the three layers and crossing hom sets
of \(T_c(B\leftarrow A\to *)\), not merely the same classifying-space
type. The existing natural span comparison therefore supplies the particular
maps required in the original statement. The named reverse implications,
integral minimum and strictness over ordinary weak equivalence use the exact
modern relative-Theorem-A convention. The finite acyclic noncontractible
category supplies strictness. Desuspension of any sphere yields \(S^0\),
whose pointed cellular generation makes a reversible class total. This also
settles the particular assertion involving the first truncation localizer.

For the full cofiber criterion, replace the fourth object of a specified
\(W\)-homotopy-cocartesian square by the actual span totalization. Its
comparison lies in \(W\); two out of three transfers the two parallel-edge
tests. The forward cofiber implication for arbitrary fundamental localizers
comes from a pointwise \(W\)-map to the identity span. No reverse excision
is inserted into that one direction, and no accessibility is inserted anywhere.

The intersection-and-union claim is about aspherical objects, not a map-level
reverse-cube claim. If the intersection is empty and aspherical, homotopy-colimit
invariance forces totality. Otherwise collapse the common pointed CW
subcomplex. Comparing the two pushout spans proves each quotient map is a
\(W\)-equivalence. The quotient union is the wedge of the quotient pieces;
both pieces are retracts of the aspherical wedge. Two out of three finishes
the argument for the original pieces. This uses no reverse-excision axiom.

For the historical cover claim, the last vertex handles a sieve cover and
the first vertex handles a cosieve cover. The corresponding nerve inclusions
are subcomplex inclusions, so the ordinary pushout is a homotopy pushout.
Equivalently use the natural opposite-category comparison already proved.
The extra historical reverse-gluing assumption is not needed in the modern
fundamental-localizer convention used throughout the tome.

The actual supporting proof bodies were reconsulted at these scope boundaries:
total_asphericity.tex, the homology proof in excision.tex,
span_axiom_crosswalk.tex, and cofiber_recognition.tex. Previously completed
human source readings remain their evidence; no fresh full-source audit is
invented. These routine corollaries are recorded in RESULTS_REGISTRY.tsv with
their full statements and arguments, rather than duplicated as eleven new
numbered propositions. Four independent status fields are included for every
registry result. No human expert review or formal proof certificate is recorded.
''')
(b/'records/COROLLARY_REGISTRY_INTEGRATION.json').write_text(json.dumps({
 'at_utc':now,'new_exact_original_decisions':list(names),'new_printed_statements':0,
 'registry_rows':11,'inventory_rows':len(inv),
 'indexed_rows_with_current_status':sum(r['source']=='index' and bool(r['status']) for r in inv),
 'scope':'Only the eleven additional complete candidates, each distinctly reviewed; all partial/not-covered rows unchanged.',
 'source_snapshot_sha256':hashlib.sha256((work/'CANDIDATE_CROSSWALK.json').read_bytes()).hexdigest()
},indent=2)+'\n')
print(json.dumps({'new_exact_original_decisions':11,'registry_rows':11,'indexed_rows_with_current_status':sum(r['source']=='index' and bool(r['status']) for r in inv)},indent=2))
