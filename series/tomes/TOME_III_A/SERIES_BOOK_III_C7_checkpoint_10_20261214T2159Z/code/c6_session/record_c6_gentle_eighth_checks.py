from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil
A=Path('SERIES_BOOK_III_C6/TOME_III_A');B=A.parent;W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,r):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(r)
expected={
 W/'C6_gentle_eighth_two_independent.tex':'a5da4f1d341c9b9211eaef768060c8d41ba69b4376f56492da2d076a410fcead',
 W/'C6_gentle_eighth_two_independent_exposure.md':'269d515cde0037251acb4a681b29c3d1592fbea3577263ef77a3e58a26f26fab',
 A/'code/C6_gentle_eighth_two_independent_control.py':'133de293f62fc1b7d892bc88d7bc60b3847c70a7881e186a69e04d7983df014e',
 W/'C6_gentle_eighth_two_independent_root_control_output.json':'eb59078f0a0afb759c2acf4ab934933fcf10fdda9b6f88dc0a6141adfee84ce4',
 W/'C6_gentle_eighth_two_outline_check.tex':'55fae2fe4ef6c7d2d1077c00efe047497840cdc2432f94e4c752d429592861da',
 W/'C6_gentle_eighth_two_outline_root_controls.txt':'a11c58b4fcacedd36294cd4c04d80b6d60d4b32a78ccbf04888bc7b2e264af68',
}
for p,h in expected.items():assert hashlib.sha256(p.read_bytes()).hexdigest()==h,p
eh,events=load('CHECK_EVENTS.tsv');new=[]
scopes=[
 ('INDEPENDENT','harmonic_formal_fresh','independent re-proof',
  'Complete640-line whole152.206 and normalized152.190 reconstruction fixed22:10:07UTC before any target-proof exposure. Only the two literal source_statement cells were read; no target proof,01av proof, target proposal or agent output was opened, and no list_agents call occurred. Related full-GT harmonic/CM and earlier parity exposure remains disclosed. Accepted inputs are exact signed lift/pure-conjugator existence, normalized D/W homomorphism, universal class-two quotient, actual full Tate image/field and full-GT-only coordinate/discrepancy interfaces. The proof newly derives frame continuity/additivity/evenness, all normalized congruences, whole-domain nu2/exactkernel, whole-gentle identity and final full-GT consequence. FiniteUT4 extraction is fully proved for every modulus. No independent proof of supplied deep components or human theorem is credited.'),
 ('OUTLINE','cubic_tame_fresh','targeted proof check',
  'Complete511-line whole reconstruction fixed21:55:34.237572UTC before full native-proof comparison, but AFTER an unexpected list_agents response exposed the target outline. It is explicitly outline-informed, not target-unseen. All accepted interfaces and earlier related exposure are listed. The distinct direct Theta16 calculation is supplied in full, with integral beta normal form, D identitymod16 onallM0, exact actual arithmetic nu2kernel/sign and full-GT-only transport. Postfreeze indexed proofs316/332 and all606/502/136 source-aware lines and432canonical lines were read; no unavailable originalNovemberfile reading or newhumanprimaryreading is claimed. The699-line lossless synthesis retains the native frame-kernel method and distinct directmethod. Frozen vague human-checked-input wording is qualified explicitly in comparison; frozenbytes unchanged.'),
 ('COMPLETE-ROOT','root','targeted proof check',
  'Root read every line of both640-line genuine statement-led and511-line outline-informed proofs, both complete exposure notes and both244/219-line programs. Re-derived exact signed centralizing word, the all-moduli UT4 extraction, class-two r²+2t relation and integral division, actual signed q16 class two, all-M0 D congruence, full beta/Theta16 formula, continuous frame/product laws, actual arithmetic quotient/kernel and full-GT crossed transport. Root also read all267 inserted/appended lines of the699-line proposal and its full179-line comparison; original432-line canonical had already been read in full. No mathematical correction was required. Final postfreeze synthesis of the genuine fresh proof remains in progress; mainstatus staysblank duringCP08canonicalfreeze.'),
 ('COMPLETE-CONTROLS','root; harmonic_formal_fresh; cubic_tame_fresh','computation or formal certificate',
  'Root read both entire programs and reran each once: outlinecontrol22:00:24.881637UTC outputSHAa11c58b4fcacedd36294cd4c04d80b6d60d4b32a78ccbf04888bc7b2e264af68; freshcontrol22:11:57.426227UTC outputSHAeb59078f0a0afb759c2acf4ab934933fcf10fdda9b6f88dc0a6141adfee84ce4, bothidentical toworkeroutputs. Each exhausts256 signedmatrices,65536paircommutators and1024thirdcommutators. Fresh adds455UT4 extractioncases and3adversecases; outline adds257signedhalf-exponents,65integralcyclecoefficients and9adversecases includingexplicitmod32failure. Both distinguish8coarse normsolutions from4integrallyliftable residues. These are finitealgebra controls only; noactualGaloisexistence, signeddeepinterface or all-profinite quantifier iscertified byenumeration.')
]
for suffix,actor,typ,scope in scopes:
 cid='C6-A-GENTLE-EIGHTH-'+suffix;assert not any(e['check_id']==cid for e in events)
 e=dict(statement_id='thm:eighth-two-compatibility; lem:eighth-two-normalized-gentle',date=now,
        who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
        type=typ,outcome='PASS for complete written proof at stated scope; main integration awaits final comparison and CP08 release',scope=scope,
        record='records/work_in_progress/C6_gentle_eighth_two_independent.tex; records/work_in_progress/C6_gentle_eighth_two_outline_check.tex; records/work_in_progress/C6_gentle_frames_complete_proposal.tex',check_id=cid)
 events.append(e);new.append(e)
ih,inv=load('INVENTORY.tsv');targets={'A-3821949800be4d92b09e','A-66d2d1c73c9fd63f2fd8'};changed=0
for r in inv:
 if r['row_id'] not in targets:continue
 if r['row_id']=='A-3821949800be4d92b09e':assert not r['status']
 c=json.loads(r['checks']);c.setdefault('this_run',[]).extend(new);r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'));changed+=1
assert changed==2
save('CHECK_EVENTS.tsv',eh,events);save('INVENTORY.tsv',ih,inv)
note='\n## Complete gentle eighth-root procedures checked — '+now+'\n\nThe whole640-line genuinely statement-led proof froze22:10:07UTC beforetargetproof; rootreadall640lines/exposure/program andrerancontrols22:11:57UTC. The511-line outline-informed proof anditsdistinctdirectTheta16calculation werealsoreadandrerun22:00:24UTC. Four actualscopedCHECKevents added, preserving the earlier two source-aware checks. The normalized nativelemma receives theadditionalchecks; the wholemain152.206 staysblank whileitsfinalcomparison isprepared andCP08canonicalbuild remainsfrozen. No nativecell,status,canonicalsource or independentcredit for sharedcomponents changed.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md']:
 with p.open('a') as f:f.write(note)
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md',B/'SERIES_BOOK_III_C6_checkpoint_08_out.md']:
 s=p.read_text();s=s.replace('509checks','513checks').replace('**509 check events','**513 check events')
 if p.name.endswith('_08_out.md'):
  s=s.replace('The required separate target-unseen whole-main reconstruction is now in progress with only literal native statement cells and explicitly accepted components supplied.',
   'The required separate target-unseen whole-main reconstruction froze at22:10:07UTC:640lines from only the two literal native statement cells and explicitly accepted components. Root read its entire proof, exposure and244-line program, and reran the control at22:11:57UTC with identical output. It includes a complete all-moduli UT4 centralizer-extraction argument, with455 finite extraction cases and three adverse examples in addition to the signed256-element group control. Four actual additional CHECK events are recorded. Final comparison and lossless integration remain in progress during the CP08 canonical build freeze; the main status therefore stays blank at this cutoff.')
 p.write_text(s)
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(now,'CHECK_EVENTS',len(events),'main status unchanged')
