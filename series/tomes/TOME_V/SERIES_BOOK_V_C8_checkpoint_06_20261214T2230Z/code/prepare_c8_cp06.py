"""One-time CP06 preparation after the matching build and actual page review."""
from pathlib import Path
from datetime import datetime, timezone
import collections, csv, hashlib, json, re, shutil

B=Path('/workspace/scratch/296bc080f52a')
R=B/'work/TOME_V'
W=R/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def table(name):
    with (R/(name+'.tsv')).open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

assert sha(R/'series.sty')=='32664a88b59f8bbed2f388375e92d3e15a4b09396887b1142ffc160d5998e726'
assert sha(R/'tools/tome_done.py')=='b1f213ef76e52bced1cb51b20fac8b9eb04167f75a23d8a7742c5c538ce734ad'
build=json.loads((R/'records/build/BUILD_RESULT.json').read_text())
assert build['completed_utc'] > '2026-12-14T21:58:00'
for stem,result in build['editions'].items():
    assert sha(R/(stem+'.pdf'))==result['sha256']
    assert not any(result[k] for k in ['overfull_above_2pt','missing_characters','undefined','multiply_defined','rerun_required','line_overflow_count'])
review=json.loads((W/'c8_current_build_review.json').read_text())
assert review['build']['completed_utc']==build['completed_utc']
assert review['actual_root_native_public_pages'] and review['actual_root_native_source_edition_pages']
hourly=json.loads((R/'records/reviews/C8_REVIEW_03.json').read_text())
check=(R/'records/build/tome_done_current.txt').read_text()
checker_result=check.strip().splitlines()[-1]
assert checker_result.startswith('not complete:')
checker=json.loads((W/'c8_completion_checker_cp06.json').read_text())
assert checker['stdout_sha256']==sha(R/'records/build/tome_done_current.txt')

retained=[]
retain_names=[('q4_c8_fourth_independent_addendum.md','c8_q4_fourth_independent_addendum.md')]
retain_names += [(n,'c8_'+n) for n in ['global_hodge_deformation_statement.md','global_hodge_deformation_live.md','global_hodge_deformation_working.md','global_hodge_deformation_reproof.md','global_hodge_deformation_exposure.json','global_hodge_deformation_freeze.json'] if (B/'agent_work'/n).is_file()]
retain_names += [(p.name,'c8_'+p.name) for p in sorted((B/'agent_work').glob('duplicate_draft_reuse_*')) if p.is_file() and p.suffix in ['.md','.json']]
for source,target in retain_names:
    src=B/'agent_work'/source
    data=src.read_bytes()
    (W/target).write_bytes(data)
    retained.append(dict(source='agent_work/'+source,saved='records/work_in_progress/'+target,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),scope='Current worker bytes preserved at their actual unfinished or statement-only scope. No whole-file root reading, complete freeze or new mathematical disposition is inferred.'))
removed=[]
p=W/'c8_projector_density_working.md'
if p.exists():
    removed.append(dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha(p),recovery='Immutable SERIES_BOOK_V_C8_checkpoint_05.zip, same path under TOME_V; the complete independent frozen reproof and actual exposure records replace this unfinished duplicate.'))
    p.unlink()
(W/'c8_cp06_work_retention.json').write_text(json.dumps(dict(utc=now,retained=retained,omitted_superseded_unfinished_copies=removed),ensure_ascii=False,indent=2)+'\n')

counts={n:len(table(n)) for n in ['INVENTORY','CHECK_EVENTS','PROVENANCE_ACCESS','PROVENANCE','LIBRARY_LINKS','VERDICTS','SOURCE_FINDINGS','LITERATURE']}
inv=table('INVENTORY')
counts.update(blank_status=sum(not r['status'].strip() for r in inv),current_statements=sum(r['row_id'].startswith('BV-CURRENT-') for r in inv),bib_entries=len(re.findall(r'@\w+\s*\{',(R/'TOME_references.bib').read_text())))
tiers=collections.Counter(r['tier'] for r in table('PROVENANCE_ACCESS'))
aux={m.group(1):(m.group(2),m.group(3)) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}',(R/'TOME.aux').read_text())}
labels=['thm:abelian-lift-exact-image','ex:abelian-lift-f5-obstruction','prop:period-projector-semilinear-formula','lem:period-projector-weighted-base-change','thm:period-projector-density-classification','cor:period-projector-original-density-bound','prop:tang-filtration-kernel-sequence','ex:tang-hodge-projector-infinite-frobenius','source-finding:109','source-finding:110']
coords={x:dict(number=aux[x][0],page=aux[x][1]) for x in labels}
statefile=W/'c8_current_state.json'
s=json.loads(statefile.read_text())
s.update(utc=now,counts=counts,build_completed_utc=build['completed_utc'],build_editions=build['editions'],checkpoint_prepared='SERIES_BOOK_V_C8_checkpoint_06',completion_checker=checker_result+'; unchanged full-input checker, fresh transcript bound to CP06; publication-only bibliography retained',q4='All four incomplete statement-first freezes retained. The fourth unexposed birth/death addendum continues; current bytes preserved without a new main proved disposition. U(M) remains.',active_work=['Q4 fourth independent framed birth/death addendum','Statement-first full global Hodge-deformation reconstruction, BV-E-003489','Remaining literal source assertions and main gates recorded in review03'])
statefile.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')

body=r'''## Complete mathematics added since checkpoint 05

The exact abelian-lift theorem gives the finite and compatible formal equivalences, with their actual object and arrow inverses. For algebraic abelian schemes over the Witt ring, the functor is fully faithful and its exact image consists of the Hodge lifts admitting a compatible special-fiber polarization. The proof includes the rational alternating-form criterion at every polarization degree, the compatible ample line bundles used for algebraization, and the complete dimension-zero and dimension-one scopes. For every fixed fiber of dimension at least two, every graph residue ball contains an object outside that image, by the written nested-ball construction.

The explicit example over \(\mathbf F_5\) uses the two curves \(y^2=x^3-x\) and \(y^2=x^3+x+1\). Their geometric off-diagonal Hom groups vanish by the proved Frobenius-field argument. Every polarization is diagonal, and the displayed lifted two-plane has inverse pairing \(5/d_2\neq0\) for every positive degree parameter. It therefore has no algebraic realization. Both finite point counts, discriminants and exact quadratic root ratios were independently recomputed; the geometric conclusions are proved in the text. Source finding 109 corrects precisely the unrestricted algebraic object assertion in Panny–Robert–Sferlazza Theorem 3.4. The finite/formal equivalences, given-lift Hom criterion and full elliptic scope are retained. The complete target proof and Appendix B were compared. The worker's complete general theorem was frozen before that target-proof exposure; the explicit example was checked afterwards.

For every rank-one projector on first de Rham cohomology of an elliptic curve over every number field, the full weighted Frobenius-fixed density exists and is

\[
\delta(e)=\begin{cases}
0,&\text{the fixed-place set is finite},\\
\tfrac12,&\text{the fixed-place set is infinite}.
\end{cases}
\]

The proof retains every local degree and every kernel. It gives both coordinate maps for an arbitrary projector, the exact semilinear equation, and the numerator identity under every finite extension. Infinitely many fixed places force Hodge preservation through the integral mod-p kernel. At one such place the actual residue-degree Frobenius lifts to a nonscalar elliptic endomorphism. Its explicit descent and quadratic polynomial yield the spectral projector. Coefficient Frobenius fixes it above split rational primes and exchanges it with its complement above inert primes. Unconditional Chebotarev and the two displayed partial summations give the exact limit. The complete original three-quarter bound follows at its original scope. This decides BV-E-003544 and BV-A-004113, worklist U01174, result-library 400.20. The worker froze the complete independent proof before opening the original proof and companion record. Root had already read an overlapping original-source passage during the preceding one-place assessment, then read the whole target passage after the worker freeze; root makes no statement-blind claim. All primary-source exposures are separately retained.

Source finding 110 assesses the stronger intermediate infinitude assertion and quotient-filtration inference in the proof of Tang's Corollary 5.2.3. The exact sequence is

\[
0\longrightarrow\operatorname{Hom}(H/F,F)
\xrightarrow{a\mapsto jaq}\ker\rho
\xrightarrow{u\mapsto j^{-1}uj}\operatorname{End}(F)
\longrightarrow0.
\]

Its first image is exactly the positive End filtration. For the actual curve \(y^2=x^3-x\) over \(\mathbf Q(i)\), the Hodge projector has zero quotient action and nonzero restriction to the Hodge line. It is fixed at both places above every prime congruent to one modulo four, whose infinitude is proved directly. It lies outside the source's rational algebraic endomorphism image; the precise coefficient-extension map is also given. The construction refutes the specified intermediate assertion. No verdict is assigned to Tang's corollary under \(\beta>3/4\). The source version and currently linked author manuscript were compared at the recorded pages; the publisher's typeset body was not compared. The separate worker reviewed the root construction after exposure to it, and no independent-discovery claim is made.

Two complete literal copies of the five-element diamond example, BV-D-004941 and BV-D-004967, are also assessed through the existing CURRENT0303 proof. Both full source examples, their actual strong elementary axioms and the complete printed proof were read. The named-element bijection and its inverse preserve the orders, carriers, disjointness, every indexed join and the deployment/adjunction maps. These give two additional original D decisions, for twenty-two total original decisions in C8, without a new numbered theorem or source finding.

## Q4 and continuing work

Q4 retains the residual group \(U(M)=e(\ker T)\) and all previously recorded literal scopes. Its complete source-exposed publication and common-curve stable-frame comparison retain their actual checks. The four statement-first attempts retain their incomplete freezes. The fourth still-unexposed addendum continues the exact framed birth/death transfer; the current bytes are preserved without treating them as a complete proof. No whole-Q4 proved disposition is added. The sixteen main gates, all remaining blank identifiers in reversible ranges and all explicit open rows are recorded in review03. Work continues after this checkpoint.

A new statement-first reconstruction addresses the complete global Hodge-deformation assertion BV-E-003489, including the entire categories over both ground fields, their integral diagrams, finite realizations, real/conjugation compatibility and abelian realization clause. Only its complete statement and governing diagram definition were supplied to that worker. Its packet and any current work are retained without an asserted verdict.

The worker has delivered thirteen complete source-copy reuse notes, with exact maps and inverses, for the remaining draft copies of seven printed proof scopes. Their source fields, actual-reading ledger, hashes and completed worker assessments are preserved. Root review and registration remain pending; all thirteen original statuses are still blank in this checkpoint.

## Provenance and completion limits

There are no tier-(c) entries or searches and no tier-(c) statement asserted in an accessible human text. Human provenance is the cited human literature; supplied AI sources and current constructions receive their separate credit. The new bibliography entries contain publication metadata only. Complete frozen proofs, actual exposure records, comparison notes, programs and outputs remain in the bundle.

The unchanged completion checker still reports the remaining worklist and inventory obligations. Its required verified/unverified bibliography words conflict with the publication-only bibliography instruction. Neither the checker nor the bibliography was altered to conceal that conflict. The fresh CP06 transcript replaces the standalone transcript that was stale in CP05; the CP05 external note already disclosed that staleness. The tome remains incomplete.
'''
# The source contains literal backslashes; preserve them in the written Markdown.
outdir=B/'deliverables/checkpoint_06'
outdir.mkdir(parents=True,exist_ok=True)
name='SERIES_BOOK_V_C8_checkpoint_06_out.md'
assert not (outdir/name).exists()
note='# SERIES_BOOK_V_C8 — checkpoint 06\n\nCredit: '+credit+'.\n\n'
note+='C7 messages 001/002 remain incorporated. The exact C8 telegram-folder query, observed complete by 21:56:07 UTC, returned no folder. Review03 completed at '+hourly['completed_utc']+' with mathematical movement and a zero no-movement streak; the next review is due 23:00 UTC. This checkpoint is a continuation point. The planned 22:06 UTC save was delayed after the environment steering interrupted two active workers; they were explicitly resumed, the completed density proof was registered, and the matching build and actual page review were then completed.\n\n'+body
note+='\n\n## Current coordinates and census\n\n'
note+='| Printed result | Number | Public printed page |\n|---|---:|---:|\n'
for label,data in coords.items(): note+='| '+label+' | '+data['number']+' | '+data['page']+' |\n'
note+='\nThere are '+str(counts['INVENTORY'])+' inventory rows, '+str(counts['blank_status'])+' blank statuses, '+str(counts['current_statements'])+' current statements, '+str(counts['CHECK_EVENTS'])+' check events, '+str(counts['PROVENANCE_ACCESS'])+' access rows, '+str(counts['PROVENANCE'])+' provenance rows, '+str(counts['LIBRARY_LINKS'])+' result-library links, '+str(counts['VERDICTS'])+' worklist verdicts, '+str(counts['SOURCE_FINDINGS'])+' source findings and '+str(counts['LITERATURE'])+' literature records. The bibliography has '+str(counts['bib_entries'])+' publication-only entries. C8 has seventeen current numbered results, twenty original E/A dispositions and nine source findings. Access tiers are (a)'+str(tiers['a'])+', (b)'+str(tiers['b'])+', (c)'+str(tiers['c'])+', (d)'+str(tiers['d'])+', plus one historical refuted quotation outside the classification.\n'
note+='\n## Matching editions and preservation\n\nThe matching build completed at '+build['completed_utc']+'. The public and source-passage editions have '+str(build['editions']['TOME']['pages'])+' and '+str(build['editions']['TOME_WITH_HIS_TEXT']['pages'])+' pages. Both final logs have zero missing glyphs, unresolved references, duplicate labels, rerun warnings and overfull boxes above2pt. Whole-PDF line measurement has zero excess above4pt. Root actually viewed '+str(len(review['actual_root_native_public_pages'])+len(review['actual_root_native_source_edition_pages']))+' individually listed native pages. The exact pages and review limits are in c8_current_build_review.json; no whole-volume visual review is claimed.\n'
for stem,result in build['editions'].items(): note+='\n'+stem+' PDF SHA256: `'+result['sha256']+'`.\n'
note+='\nThe fresh full-input checker ends **'+checker_result+'**. Its zero process exit is not a completion verdict.\n\nThe ZIP retains the full current TeX, both matching PDFs and logs, all complete and unfinished mathematical work, programs and outputs, reading notes, registers and reviews. It omits input scans/archives, source PDFs, renders, runtime caches, build auxiliaries and duplicate PDFs. The superseded unfinished density working copy remains recoverable from checkpoint05; its complete frozen proof and exposure records are retained here. The external note adds the verified ZIP size, CRC/hash verification and SHA256.\n'
(R/name).write_text(note)
(outdir/name).write_text(note)

p=R/'TOME_PLAN.md'
old=p.read_text(); historical=old[old.index('# Current C3 placement'):]
head='# Current C8 state — checkpoint 06\n\nAs of '+now+', CURRENT0450–0466 contains seventeen complete C8 numbered results. Ten original source assertions decide twenty original E/A rows. The exact abelian-lift image and explicit F5 obstruction, the full projector-density classification and the exact Tang filtration correction are printed with complete proofs. Source findings0102–0110 retain their specified scopes. Current counts are '+json.dumps(counts,ensure_ascii=False)+'.\n\nQ4 retains all four incomplete independent freezes and the active unexposed fourth addendum. The residual U(M) remains and there is no new main proved disposition. Review03 records all sixteen main gates and every remaining blank identifier; its no-movement streak is zero and next review is23:00UTC.\n\nThe matching editions completed '+build['completed_utc']+' with '+str(build['editions']['TOME']['pages'])+'/'+str(build['editions']['TOME_WITH_HIS_TEXT']['pages'])+' pages and pass their recorded rendering thresholds. The actual native-page review and current checker transcript are retained. The checker ends '+checker_result+'. Work continues. Historical plans follow unchanged.\n\n'
p.write_text(head+historical)
capacity=shutil.disk_usage(B)
memory={l.split(':')[0]:l.split(':',1)[1].strip() for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith(('MemTotal:','MemAvailable:'))}
with (R/'REPORT.md').open('a') as f:
    f.write('\n\n## C8 checkpoint06 build — '+now+'\n\nMatching build '+build['completed_utc']+' and the recorded individual native-page review are complete. The fresh unchanged full-input checker transcript ends '+checker_result+'. The complete exact-image, density and scoped Tang proofs are included. No whole-volume visual review or Q4 main proof completion is claimed.\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n\n## Checkpoint06 preparation — '+now+'\n\nThe complete new proofs and source findings are printed, the matching full editions and actual native-page review are complete, and the fresh full-input completion-checker transcript is retained. Current unfinished Q4 mathematics is preserved at its actual scope. Work continues. Packaging and metadata are excluded from mathematical movement. Capacity before streaming: '+json.dumps(dict(free_bytes=capacity.free,**memory))+'.\n')
print(json.dumps(dict(utc=now,counts=counts,tiers=dict(tiers),coordinates=coords,retained=retained,removed=removed,capacity_free_bytes=capacity.free),ensure_ascii=False,indent=2))
