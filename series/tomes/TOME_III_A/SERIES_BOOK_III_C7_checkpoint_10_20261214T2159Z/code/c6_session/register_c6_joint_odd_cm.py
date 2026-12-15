from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, hashlib, shutil, collections

B = Path('SERIES_BOOK_III_C6'); A = B/'TOME_III_A'; W = A/'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat(); rel = 'chapters/01aw_joint_odd_cm_image.tex'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(n):
    with (A/n).open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t'); return r.fieldnames, list(r)
def save(n,h,rs):
    with (A/n).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)

expected = {
 W/'01aw_joint_odd_cm_image.tex':'9ea7706de9e17e65b289d7da2eeb05a8fb0555f75eae3baa7915314280cd9687',
 W/'C6_joint_odd_cm_postfreeze_comparison.md':'1123e501d4e3e100c7be2e844b351377a632aea089d492567028606d34c9bcbc',
 W/'C6_joint_odd_cm_independent.tex':'e6716b8fdeb9dccd6b114d52441b225402257ce3e3859ce6ca3eec50ce7fc645',
 W/'C6_joint_odd_cm_independent_exposure.md':'cd134c0d140e2bffd618fbd3a9287884f0c0ba17929efef26173dee2498df7cf',
 A/'code/C6_joint_odd_cm_independent_control.py':'9e9d454bcc57ae3ef8480e3d14c5ece39e6d7802cacf804304415eaa74cc28a8',
 W/'C6_joint_odd_cm_independent_control_output.json':'b8980402a84d15831cb53977a7a0f7bcf2172562a0c56ef8c08cf7f7e92714c2',
 W/'C6_odd_cm_primary_interfaces.md':'f967dd33315563e415cc457ec1de0929b279bf34bac6c17cd7dcd9cd9969de40',
}
for p,h in expected.items(): assert sha(p)==h,p
ih,inv=load('INVENTORY.tsv');by={r['row_id']:r for r in inv};raw={r['row_id']:r['source_statement'] for r in inv}
native={
 'A-8629d7f6de6fdafd54a1':('thm:c6jocm-main','152.89'),
 'A-3a8ddaf9b27460b364fd':('thm:c6jocm-main','101.26'),
 'A-e819b68a035206ef227d':('thm:c6jocm-main','152.236'),
 'A-a495392ae9e03b7d7a38':('lem:c6jocm-wild-three','152.114'),
 'A-9e216477c5c28ba83e98':('lem:c6jocm-wild-three','101.41'),
 'A-c68a8d5a20a458521f49':('lem:c6jocm-local-inertia','152.162'),
 'A-05af26318684fec7a184':('lem:c6jocm-local-inertia','101.54'),
}
assert all(not by[r]['status'] for r in native)
src=(W/'01aw_joint_odd_cm_image.tex').read_text()
assert src.count('V, Theorem 5.2, p.~178')==1
src=src.replace('V, Theorem 5.2, p.~178','V, Proposition 5.2, p.~178')
assert src.count('set of ramified primes')==1
src=src.replace('set of ramified primes','allowed ramification set')
src=re.sub(r'\\paragraph\{([^{}]*)\}',lambda m:r'\par\medskip\noindent\textbf{'+m[1]+r'}\enspace',src)
newlabels=re.findall(r'\\label\{([^{}]+)\}',src);assert len(newlabels)==len(set(newlabels))
oldlabels=set()
for p in (A/'chapters').glob('*.tex'):oldlabels.update(re.findall(r'\\label\{([^{}]+)\}',p.read_text()))
assert not oldlabels&set(newlabels),(oldlabels&set(newlabels))
assert not (A/rel).exists()
statements={}
for m in re.finditer(r'\\begin\{(lemma|proposition|theorem)\}.*?\\end\{\1\}',src,re.S):
    for label in re.findall(r'\\label\{([^{}]+)\}',m.group()): statements[label]=m.group()
labels=list(dict.fromkeys(l for l,n in native.values()))
assert all(l in statements for l in labels)
eh,events=load('CHECK_EVENTS.tsv');new=[]
def event(suffix,actor,typ,scope,outcome='PASS at the exact recorded scope'):
    cid='C6-A-JOINT-ODD-'+suffix;assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id='; '.join(labels),date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
           type=typ,outcome=outcome,scope=scope,record=rel+'; records/work_in_progress/C6_joint_odd_cm_independent.tex; records/work_in_progress/C6_joint_odd_cm_postfreeze_comparison.md; records/work_in_progress/C6_odd_cm_primary_interfaces.md',check_id=cid)
    events.append(e);new.append(e)
event('SOURCE','harmonic_formal_fresh','targeted proof check',
 'After its21:40:14UTC complete proof freeze, the worker read the complete standalone9811–10140 and exact statement/proof fields for all seven native occurrences. Three main individual proof fields are empty; their complete surrounding standalone proof was read. Both indexed lemma proofs and entire bounded primary note were read. Full main conjunction and both lemma scopes compared; all source aliases and original catalogue URLs retained.')
event('INDEPENDENT','harmonic_formal_fresh','independent re-proof',
 'Separate590-line statement-led whole theorem fixed21:40:14UTC before the target proof. Earlier authorized standalone reading stopped9809; related definitions, preceding pro-odd quotient assertions, arithmetic cubic vanishing, paired CM/radical-field and full-GT Fox/marking interfaces were already known and supplied as accepted inputs. The proof derives both images, both compact quotient isomorphisms, both internal factorizations and full coefficient-three identity. It checks all rational coordinates and all primary actions, exceptional primary-three correction and infinite compact image. No independent proof of supplied deep components or human theorems is credited. Exact local cyclic order was expanded after comparison, not retroactively included in this freeze.')
event('ROOT','root','targeted proof check',
 'Root read every line of the590-line frozen derivation, its entire program/exposure, every line of the907-line proposal, the full comparison and all256 lines of the bounded primary note; read original standalone9811–10140 and exact seven native statements/lemma proofs. Re-derived primary Frattini/action support, actual pro-two selectors, raw/corrected pro-three equality, integral wild-three vanishing, split/inert local norm preimages and cyclic order, both Kummer filter orders, compact infinite tuple realization, topological quotient and internal factorization. The complete Heisenberg obstruction is checked but does not decide the additional relative-pro-two/X2 clause of its native remark.')
event('COMPARISON','root and harmonic_formal_fresh','targeted proof check',
 'The received and separate whole proofs have the same mathematical method and are printed once. Both noncommuting filter orders are retained with all coordinate/frame calculations; their output values agree, not necessarily their words. The strongest theorem covers three native occurrences; each lemma covers two. The local lemma is strengthened to every v and exact raw/full corrected equality. Primary order is distinguished from coefficient prime. Canonical-only editorial corrections name Milne V5.2 Proposition, specify allowed ramification, and use ordinary bold proof headings. All frozen files and native source_statement cells remain unchanged.')
event('CONTROLS','harmonic_formal_fresh; root rerun','computation or formal certificate',
 'Full definition-based program was read and independently rerun by root21:41:46.707512UTC. Identical output hash b8980402a84d15831cb53977a7a0f7bcf2172562a0c56ef8c08cf7f7e92714c2:189 harmonic,108 non-three cubic,81 exceptional-three correction,78 local norm-preimage cases; three adverse cases distinguish joint/individual image, uncancelled three-primary Kummer and coefficient/primary projection. Finite algebra only; no actual GT/Galois existence or infinite assertion is tested computationally.')
event('PRIMARY-SOURCE','cubic_tame_fresh','targeted proof check',
 'Actual bounded primary-source reading in C6_odd_cm_primary_interfaces.md: Hain–Matsumoto text146,148–149,151–152 and166–167, images151–152; Milne MF110 text123–124, image124 and version history; Milne CFT text19–20,22–25,108–109,150–151,158,178–179, images23,24,150,178,179. The note proves finite-to-adelic completion, supported-unit injection, single global diagonal mu6 kernel and primary normalization. No complete source proof of CM or class-field reciprocity is claimed.')
event('PRIMARY-ROOT','root','targeted proof check',
 'Root current actual primary reading: Hain–Matsumoto full printed151–152 text and images, verifying based pro-p action before unipotent passage; Milne MF110 printed120 and124 text and actual124 image, using the finite Theorem12.27 and acknowledging its short proof outline; Milne CFT complete printed22–24,150,158,178–179 text, no new CFT images in this scope. Earlier actual source scopes remain separately recorded. Root read and checked the full256-line note and canonical elementary completion/support/normalization passage. Actual raw Tate normalization remains the separately established canonical input, not a consequence of MF110 alone.')
for rid,(lab,num) in native.items():
    r=by[rid];r.update(statement=statements[lab],printed_label=lab,status='proved',
       place='Chapter1; '+rel+'; pending scheduled CP08 pagination.',
       credited_to='Received GT_AFTER_H17 and arithmetic-quotient AI proofs; Hain–Matsumoto based pro-p unramifiedness; Milne finite CM and class-field interfaces; current separate reconstruction and elementary completion/support calculations.',
       reason='Every clause of the native assertion is proved in the single strongest theorem or strengthened lemma, on the actual arithmetic/full groups and all coefficients.',
       origin='Received AI result and method, separately reconstructed with disclosed shared inputs; complete exact-scope source comparison.',
       statement_faithfulness='Literal native statement and available full proof compared. Exact actual groups and raw Tate local clause preserved. source_statement bytes unchanged.',
       formal_or_ai_check='Separate statement-led whole theorem before target-proof exposure, full root re-derivation and finite definition-based controls at exact disclosed scopes; local order expansion source-aware.',
       human_expert_review='No human expert manuscript review claimed.',processing_state='Whole native assertion integrated immediately after completed checks.',
       publication_boundary='No whole ordinary relative quotient or universal tame-vanishing assertion. The Heisenberg paragraph alone does not settle the whole relative-pro-two/X2 remark.')
    c=json.loads(r['checks']);c.setdefault('this_run',[]).extend(new);r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
(A/rel).write_text(src)
body=A/'TOME_BODY.tex';s=body.read_text();marker=r'\input{chapters/01av_gentle_frames.tex}';assert s.count(marker)==1
body.write_text(s.replace(marker,marker+'\n'+r'\input{'+rel+'}',1))
save('INVENTORY.tsv',ih,inv);save('CHECK_EVENTS.tsv',eh,events)
lh,links=load('LIBRARY_LINKS.tsv')
for rid,(lab,num) in native.items():
    assert not any(x['eid']==by[rid]['source_id'] for x in links)
    links.append(dict(eid=by[rid]['source_id'],library_number=num,tome='TOME_III_A',label=lab,theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lh,links)
ph,prov=load('PROVENANCE.tsv');th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
for lab in labels:
    prov.append(dict(statement=lab,role='Complete native joint image / wild coefficient / supported local inertia',
      names='Received AI authors; Hain, Matsumoto, Milne; harmonic_formal_fresh, cubic_tame_fresh and root',
      sources='C5AArithmeticQuotient2026; C5AArithmeticQuotientNov2026; C5AHainMatsumoto2003; C6AMilneMF1997; MilneCFT',
      locators='Standalone9811–10140; seven native occurrences in comparison; Hain–Matsumoto8.5 p151; Milne MF11012.27 p124; CFT I1.1/1.8–11 pp20,22–24; V1.7 pp150–151,3.5–6/3.8 p158,5.2–5.5/5.7(a) pp178–179.',
      new_and_whose='One shared primary-power/local-inertia method, both exact filter orders; strengthened arbitrary local value and cyclic order; explicit elementary inverse-limit, one diagonal-unit kernel, supported injection and normalization. No new proof of cited human reciprocity theorems.',
      read='Complete frozen590 and final907 lines, full source comparison and256-line primary note; exact actual primary scopes in C6-A-JOINT-ODD-PRIMARY-SOURCE/ROOT.',
      checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',checked_at=now))
    tiers.append(dict(statement_id=lab,tier='d',scope='Complete current deduction from bounded primary human statements and established actual GT/CM interfaces; separate whole-theorem reconstruction has disclosed shared inputs. No human expert review or transferred source reading.',evidence=rel+'; C6-A-JOINT-ODD-*',recorded_at=now))
save('PROVENANCE.tsv',ph,prov);save('HUMAN_ACCESS_TIERS.tsv',th,tiers)
bh,lit=load('LITERATURE.tsv')
additions={
 'C5AHainMatsumoto2003':('Section8.5 printed151, followed by the separate pro-unipotent passage152.', 'Based tangential pro-p action unramified outside p for N=1; not merely an outer or unipotent representation.', 'Current root read complete151–152 text and actual images. Worker additional bounded pages/images are recorded in C6_odd_cm_primary_interfaces.md. No whole article or original Ihara proof reading claimed.'),
 'C6AMilneMF1997':('Version1.10,22May1997; Theorem12.27 printed124, finite torsion/ray-class form.', 'Finite CM theorem only. The manuscript separately proves the inverse-limit and supported-unit passage and uses its already established actual raw primary normalization.', 'Current root read printed120 and124 text and viewed full124 image; worker read123–124/image124 and version history. Source supplies a short outline and omits the subsequent adelic version; no full CM theorem proof reading claimed.'),
 'MilneCFT':('I1.1 p20; I1.8–1.11 pp22–24; V1.7 pp150–151; V3.5–3.6 and Remark3.8 p158; V Proposition5.2 and Theorems5.3/5.5, Remark5.7(a), pp178–179.', 'Local unit reciprocity, finite ray classes and local/global Artin compatibility. Elementary passage to the exact single diagonal global-unit quotient, supported inertia and normalization is proved in the manuscript.', 'Current root actual full text22–24,150,158,178–179; no new CFT images claimed. Worker exact larger bounded text/image scope retained in C6_odd_cm_primary_interfaces.md. No full class-field existence/reciprocity proof reading claimed.'),
}
for r in lit:
    if r['identifier'] in additions:
        loc,use,read=additions[r['identifier']]
        r['where_used']+=' | '+rel+'.';r['locator']+=' | '+loc;r['how_used']+=' | '+use;r['verification']+=' | '+read
save('LITERATURE.tsv',bh,lit)
bib=A/'TOME_references.bib';s=bib.read_text()
for key,(loc,use,read) in additions.items():
    m=re.search(r'@\w+\{'+re.escape(key)+',',s);n=re.search(r'\n@',s[m.end():]);end=m.end()+n.start() if n else len(s)
    part=s[m.start():end]
    for field,extra in [('note',loc),('annote',use+' '+read)]:
        token=field+' = {';i=part.find(token);assert i>=0,(key,field)
        j=i+len(token);depth=1;k=j
        while depth:
            if part[k]=='{' and (k==0 or part[k-1]!='\\'):depth+=1
            elif part[k]=='}' and (k==0 or part[k-1]!='\\'):depth-=1
            k+=1
        part=part[:k-1]+' Additional joint-image use: '+extra+part[k-1:]
    s=s[:m.start()]+part+s[end:]
bib.write_text(s)
note='\n## Exact joint odd CM image integrated — '+now+'\n\nSeven whole native occurrences are proved in one strongest joint-image theorem and two lemmas. Every permitted joint odd tuple has one actual arithmetic preimage in the simultaneous primary/Kummer kernel; both compact quotient isomorphisms and both internal factorizations follow. The full coefficient-three frame is trivial. Local inertia realizes every prescribed three-primary value, with exact cyclic order and equality of raw/corrected full values. The separately frozen whole proof and received proof use one method; both noncommuting filter orders are printed with full calculations. Human finite CM, based unramifiedness and local/global reciprocity are credited at exact read scopes; the one global mu6 quotient and normalization passage are proved explicitly. Seven scoped check events added, no auxiliary inventory row. All native source cells unchanged. The relative-pro-two/X2 remark and whole ordinary relative quotient remain undecided.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(note)
with (A/'DECISIVE_STEPS.md').open('a') as f:f.write(r'''

## C6: exact simultaneous odd CM images

The exceptional primary-three seed comes from one supported local unit modulo the single diagonal global unit group. Its full corrected and raw Tate values agree because both are pro-three. After harmonic separation the word \(ab_1a^{-1}b_1^{-4}\), with full multiplier \(1+3e_3\), cancels every integral rational Kummer coordinate and preserves every trivial primary action, while raising the cubic value to the sixth power. The received opposite filter order is retained with its complete computation. Closedness of the actual compact arithmetic image then supplies every infinite tuple. Identifying the exact frame kernels gives topological quotient isomorphisms and internal arithmetic factorizations; the full finite Heisenberg example explains why ordinary relative coinvariants need a separate argument.
''')
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(events),'links':len(links),'tiers':len(tiers),'provenance':len(prov),'chapter_lines':len(src.splitlines())},indent=2))
