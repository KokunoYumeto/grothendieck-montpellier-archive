import csv,re,json,shutil
from pathlib import Path
from datetime import datetime,timezone
r=Path('SERIES_BOOK_III_C6');a=r/'TOME_III_A';now=datetime.now(timezone.utc).isoformat(); actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
def read(p):
 with p.open(newline='') as f:
  d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,heads,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=heads,delimiter='\t');w.writeheader();w.writerows(rows)
h,ev=read(a/'CHECK_EVENTS.tsv');existing={x['check_id'] for x in ev}
def event(sid,date,run,who,typ,out,scope,record,cid):
 if cid not in existing:
  ev.append(dict(zip(h,[sid,date,f'{actor}; {run} / TOME_III_A / {who}',typ,out,scope,record,cid])));existing.add(cid)
native='E:GT_AFTER_H17:prop:lr-integral-cubic-beta'
history='Recovered historical event entered in C6 at '+now+'. Original check scope and actor retained; this entry is reconstructed from the cited C5 report, not a byte-identical copy of the lost TSV row. '
event(native,'2026-12-13T14:47:11.839057+00:00','SERIES_BOOK_III_C5','root','targeted proof check','PASS (historical)',history+r'Full integral statement, sign of \(a_2\), radical restriction and both fixed orientations. Originally written to the canonical register at 14:48:09.369346 UTC.','records/work_in_progress/RECOVERY_SOURCES.md; native recovery report section 4','C5-A-CUBIC-A2-INTEGRAL-ROOT-01')
event(native,'2026-12-13T14:32:18.144773+00:00','SERIES_BOOK_III_C5','native_ab_independent','targeted proof check','PASS (historical)',history+r'Bounded parity and H17 audit; no statement-only independence credit. Originally registered at 14:48:09.369346 UTC.','records/work_in_progress/RECOVERY_SOURCES.md; native recovery report section 4','C5-A-CUBIC-A2-PARITY-AB-01')
for sid,date,cid,fn,scope in [
 ('thm:aq-cubic-fixed-integral-comparison','2026-12-13T15:08:37+00:00','C5-A-CUBIC-N788-CRITICAL-01','n788_critical_review.txt',r'Quadratic comparison on \(N\); fixed global orientation retained. The unqualified plus-sign scalar formula is not accepted.'),
 ('cor:aq-cubic-two-lifts-global','2026-12-13T15:22:36+00:00','C5-A-CUBIC-M-ERRATUM-CRITICAL-01','m_extension_critical_addendum.txt',r'Fixed-orientation erratum on \(N\), actual arithmetic compact action and \(M=NH^{\mathrm{cyc}}\) yield \(\xi_{2,3}=\tau+\psi_3\) on \(M\).')]:
 shutil.copyfile(Path('post_cp34')/fn,a/'records/work_in_progress'/fn)
 event(sid,date,'SERIES_BOOK_III_C5','native_ab_independent','targeted proof check','PASS (historical)',history+scope,'records/work_in_progress/'+fn,cid)
event('thm:aq-cubic-fixed-integral-comparison; cor:aq-cubic-two-lifts-global','2026-12-13','SERIES_BOOK_III_C5','cubic_statement_fresh','independent re-proof','PASS for the corrected composite (historical)',r'One same-model statement-only procedure: frozen 788-line rotation proof, its separately authored fixed-orientation erratum, and arithmetic extension. Initial target-proof exclusion and disclosed related exposure remain those in RECOVERY_SOURCES.md. The literal frozen \(+z_g\) assertion is corrected. Final C5 root acceptance 15:33:24 UTC; current entry does not claim a fresh C6 independent proof.','records/work_in_progress/DERIVATION_TROISIEME_N.md; records/work_in_progress/DERIVATION_M_AND_ERRATUM.tex; records/work_in_progress/RECOVERY_SOURCES.md','C5-A-CUBIC-COMPOSITE-INDEPENDENT-RECOVERED-01')
checks=[
 ('thm:aq-cubic-fixed-integral-comparison','inspect_attachments','targeted proof check','C6_geometric_N_check.tex',r'Complete source-aware review of the three-torsion/involution geometric bridge, including mixed action, full topology, same GT parameter and integral marking. No new substantive gap at the declared IV and modular inputs.','C6-A-CUBIC-GEOMETRIC-PEER-01'),
 ('prop:aq-cubic-harmonic-parity','proof_programs','targeted proof check','C6_harmonic_parity_check.tex',r'Reconstructs \(a_2=\psi_3\) from the affine equation, signed coefficient-three action and actual compact cover. Native full integral scalar clause additionally uses the separate comparison theorem.','C6-A-CUBIC-PARITY-PEER-01'),
 ('prop:aq-cubic-arithmetic-factor','cubic_independent','targeted proof check','C6_arithmetic_check.tex',r'Actual arithmetic marked comparison, covariant matrix order, fixed Kummer and deck factors; no extension from arithmetic density. Source-aware arithmetic check, distinct from the partial fresh full-group attempt.','C6-A-CUBIC-ARITHMETIC-PEER-01'),
 ('prop:aq-cubic-pure-frame; prop:aq-cubic-local-character; thm:aq-cubic-fixed-integral-comparison','proof_programs','computation or formal certificate','C6_computational_check.tex',r'Exact independently implemented finite word, lattice, signed matrix and Hilbert--90 controls; designated false controls fail. Finite tests, not a formal certificate or a universal profinite proof.','C6-A-CUBIC-EXACT-CONTROLS-01')]
for sid,who,typ,fn,scope,cid in checks:
 event(sid,now,'SERIES_BOOK_III_C6',who,typ,'PASS at stated scope',scope,'records/work_in_progress/'+fn,cid)
event('thm:aq-cubic-fixed-integral-comparison',now,'SERIES_BOOK_III_C6','root','computation or formal certificate','18/18 exact controls passed',r'Artin free-word automorphisms, central braid identities, quartic-to-Mordell polynomial reduction, and the six-point orbit character. Three specified false variants fail. The kernel stabilizer has 36 elements; exact character/multiplier preservers have 6. These calculations do not certify topological completion arguments.','code/c6_cubic_geometric_controls.py; code/c6_cubic_geometric_controls.json','C6-A-CUBIC-GEOMETRIC-COMPUTATION-01')
event('prop:aq-cubic-arithmetic-factor',now,'SERIES_BOOK_III_C6','cubic_independent','computation or formal certificate','24/24 exact identities passed',r'Exact curve isomorphisms, inverses, deck and Kummer conjugation, and Legendre translation identities. No universal group assertion is inferred from these polynomial controls.','code/C6_arithmetic_curve_controls.py; records/work_in_progress/C6_arithmetic_curve_controls.json','C6-A-CUBIC-ARITHMETIC-COMPUTATION-01')
write(a/'CHECK_EVENTS.tsv',h,ev)
# Human access applies to the complete compound statement, not to an AI source.
h,tiers=read(a/'HUMAN_ACCESS_TIERS.tsv');seen={x['statement_id'] for x in tiers}
labels=['prop:aq-cubic-pure-frame','prop:aq-cubic-frame-character','prop:aq-cubic-local-character','thm:aq-cubic-fixed-integral-comparison','prop:aq-cubic-prescribed-integral-sign','prop:aq-cubic-harmonic-parity','prop:aq-cubic-arithmetic-factor','cor:aq-cubic-two-lifts-global']
for label in labels:
 if label not in seen:tiers.append(dict(zip(h,[label,'d','Compound marked integral statement assembled from the bounded human inputs recorded in PROVENANCE.tsv; no inspected human text states the complete full-group result. Input credits, supplied human library and the cited open primary sources were checked. No priority claim.','chapters/01aa_cubic_comparison.tex; chapters/01ab_cubic_rotation_proof.tex; LITERATURE.tsv; CHECK_EVENTS.tsv',now])))
write(a/'HUMAN_ACCESS_TIERS.tsv',h,tiers)
# Bounded primary-source readings; no whole-paper reading inferred.
h,lit=read(a/'LITERATURE.tsv');seen={x['identifier'] for x in lit}
text=(a/'TOME_references.bib').read_text()
keys=['C5AHatcherLochakSchneps2000','C5ASchneps2006Automorphisms','C5AHoshiMinamideMochizuki2022','C5AGardinerHu2009','C5ABirmanHilden1973','C5ABirmanHildenErratum','C5AAsada2001','C5AKerckhoff1983','C5ANakamuraTsunogaiYasuda2010','C5APapikian2004']
for key in keys:
 if key in seen:continue
 match=re.search(r'@\w+\{'+re.escape(key)+r',\n(.*?)\n\}',text,re.S);assert match,key
 fields=dict(re.findall(r'^\s*(\w+)\s*=\s*\{(.*)\},?$',match.group(1),re.M))
 lit.append(dict(zip(h,[key,fields['author'],fields['title'],fields['year'],'chapters/01aa_cubic_comparison.tex; chapters/01ab_cubic_rotation_proof.tex','Bounded human theorem or method input; no attribution of the entire cubic comparison to this source.','C6 root and the named source-aware peer checks read the bounded primary passages; exact reader scopes remain in the mathematical notes. No complete-paper reading claim.',fields.get('annote',''),fields['url']])))
write(a/'LITERATURE.tsv',h,lit)
# Actual recovery and present state, preceding historical reports.
state=r'''# SERIES_BOOK_III_C6 — continuation in progress

The active work is Tome III.A, Chapter 1. Tome III.B remains at its recorded C5 progress-rule stop; it is incomplete and is not restarted. This session restored the complete C5 checkpoint 34 and retained a lean working state. `RESTORED_FROM.md` identifies every omitted historical path and its recoverable package.

The cubic comparison is now printed with both distinct geometric proofs, the fixed-orientation correction and the separate arithmetic extension. Four native occurrences are decided: 152.204, 101.93, 101.20 and 152.122. The checked consequence is \(\xi_{2,3}=\nu_3=\tau+\psi_3\) on \(M=\ker\lambda\). No vanishing of the universal relative quotient is claimed.

Tome III.A currently has 10,516 inventory rows: 118 proved, 23 known and cited, and 10,375 without a status decision. Blank rows remain unprocessed. The separate current-session statement-only attempt is partial; the complete corrected independent proof is recovered C5 history, with its exposure boundary retained. Completed C6 mathematical checks have their actual scopes in `CHECK_EVENTS.tsv`.

C6 incoming message 001, dated 13 December 2026 at 16:21 UTC, was read at the first checkpoint check. Its two post-capture parity/integral events and two post-outage critical reviews have been entered once under C5, and both requested derivations are in the records and printed with the correction. Its six native source documents had already been recovered directly; their URLs, revisions and hashes are preserved.

Restore the attached inputs separately beside this directory. The source of record is the current TeX and inventory. Current checkpoint build status is recorded in its outgoing note and the build record. This working return is not a completed or publication-ready tome.
'''
(r/'README.md').write_text(state)
report=r/'REPORT.md';old=report.read_text();report.write_text(state+'\n## Historical reports retained below\n\n'+old)
with (r/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## C6 first-checkpoint preparation — '+now+'\n\nThe full alternative rotation proof is printed in `01ab_cubic_rotation_proof.tex`. Incoming C6 message 001 was read and applied: two historical checks and two historical critical reviews entered once under C5; corrected composite independent scope retained separately. The current fresh Fox reconstruction remains partial. Exact new geometric controls passed 18/18, including the prescribed false cases. Human-access rows for the eight printed cubic labels are tier (d); their bounded human inputs are openly inspected, with no human whole-result attribution. These records do not add movement beyond the already printed checked cubic entries.\n')
print(json.dumps({'recorded_at':now,'check_events':len(ev),'tiers':len(tiers),'tier_counts':{k:sum(x['tier']==k for x in tiers) for k in sorted({x['tier'] for x in tiers})},'literature':len(lit)}))
