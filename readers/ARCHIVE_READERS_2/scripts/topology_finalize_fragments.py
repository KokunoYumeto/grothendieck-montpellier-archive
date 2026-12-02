from pathlib import Path
import csv,json,re
from topology_merge import SRC,OUT,PAGES
D=OUT/'reports'
def read(name):
 p=D/name;return list(csv.DictReader(p.open(),delimiter='\t')) if p.exists() else []
def write(name,head,rows):
 with (D/name).open('w') as f:w=csv.DictWriter(f,fieldnames=head,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
# The independent range did not touch the main fragment until this merge.
sus=read('topology_SUSPECT_READINGS.tsv');sh=list(sus[0]);by={(r['page'],r['line']):r for r in sus}
for r in read('topology_other_suspects.tsv'):by[(r['page'],r['line'])]=r
write('topology_SUSPECT_READINGS.tsv',sh,list(by.values()))
terms=read('topology_TERMS_ADDED.tsv');th=['French','English','pages','why']
new=[
 ['anabélique (marked variant)','anabelic','149_scan049:16;142_scan013:4','Preserve the author’s marked lexical variant alongside anabelian for anabélien, rather than flattening the two alternatives.'],
 ['canonifié','canonified','142_scan053:64','Retain the author’s coined adjective for making the identifications canonical.'],
 ['compactifié profini','profinite compactification','142_scan009;142_scan013;142_scan016;142_scan066;142_scan067;142_scan068','Preserve the author’s compactifié wording; complété profini remains profinite completion.'],
 ['complétifié; complétification','completification','142_scan019:23;149_scan133:4','Retain the distinct marked form beside completion/compactification; English spelling removes the French accent.'],
]
for vals in new:terms.append(dict(zip(th,vals)))
terms+=read('topology_other_terms_added.tsv')
termby={r['French']:r for r in terms}
frame=termby['repère; à repères; repéré']
frame['pages']=';'.join(dict.fromkeys(frame['pages'].split(';')+['142_scan055','142_scan056','142_scan057','142_scan058','142_scan059','142_scan060','142_scan061','142_scan062','142_scan064','142_scan114','142_scan115']))
frame_note=' In cote142 too, repère is frame and drapeau is flag; drapeau repère is reference flag.'
if frame_note not in frame['why']:frame['why']+=frame_note
write('topology_TERMS_ADDED.tsv',th,list(termby.values()))
# Only actual distinct counterexamples and executed computations are check
# events. Observations made while reading belong solely to SUSPECT_READINGS.
events=read('topology_CHECK_EVENTS.tsv');eh=['statement id','date','who (model, effort, run)','type','outcome']
original={'149_scan034:4','156-4_scan056:17','156-4_scan062:25','156-5_scan014:13','156-5_scan033:17','156-5_scan049:46'}
ev={r['statement id']:r for r in events if r['statement id'] in original}
assert set(ev)==original
for r in read('topology_other_check_events.tsv'):ev[r['statement id']]=r
cert=json.loads((D/'topology_LOCAL_CHECKS.json').read_text())
calculations={
 '148_scan033:13':'Evaluated the three displayed integer members: 60, 1×60=60, and 4×60=240. They are unequal; the source equality is false as transcribed.',
 '148_scan033:37':'Evaluated the displayed integer members after insertions: 3×120=360, 3×40=120, and 3×40=120. The first is not equal to the latter two. This checks only the displayed arithmetic.',
 '148_scan067:298':'Substituted prime edge weights (6,1,1) into the displayed inverse half-sum formulas. Their sum is even, but reconstructed weights are (−2,3,3), disproving the assertion that evenness alone ensures nonnegativity. Triangle inequalities are additionally necessary.',
 '148_scan067:349':'Expanded (α−1)+(β−1)+(γ−1) as the exact coefficient vector (1,1,1,−3), which differs from the printed (1,1,1,−2). Adding the two triangle faces gives (1,1,1,−1), agreeing with the subsequent total.',
 '142_scan008:7':'For a closed orientable genus-two surface, computed χ=2−2×2=−2. A free orientation-preserving degree-two quotient would have χ=−1 and genus (2−(−1))/2=3/2, impossible for an orientable closed surface. Thus its hyperelliptic mapping-class involution cannot be realized as the deck involution of the stated unramified orientable covering.',
 '142_scan031:47':'Checked the order of the proposed multiplier against its derivation and evaluated a noncommuting S3 example. With σ conjugation by (01) and ξ=(02), σ(ξ)^{-1}ξ=(1,2,0), whereas ξσ(ξ)^{-1}=(2,0,1), using right-to-left composition on {0,1,2}. The factors cannot be reversed in general.',
}
for sid,outcome in calculations.items():
 assert sid in cert
 ev[sid]=dict(zip(eh,[sid,'2026-12-02','GPT-6 Astra Pro; effort unspecified; run translation_topology','computation or formal certificate',outcome+' Executed script: scripts/topology_extra_checks.py; exact output: reports/topology_LOCAL_CHECKS.json. Source retained; no global theorem verification is claimed.']))
write('topology_CHECK_EVENTS.tsv',eh,list(ev.values()))
(D/'topology_completed.json').write_text(json.dumps(['156-3','149','156-4','156-5','148','142']))
print('suspects',len(by),'terms added',len(termby),'check events',len(ev))
