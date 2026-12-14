from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,collections
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat();rel='chapters/01an_formal_tame_obstructions.tex'
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
labels=['prop:tame-harmonic-word-gate','prop:lr-abstract-countermodel','prop:lr-formal-beta-obstruction','lem:c6obs-arithmetic-exponent']
correction=r' CORRECTION '+now+r': the 19:23 post-freeze comparison confused the original Ihara word with the canonical Nakamura--Schneps word. Its marking verdict is superseded by C6-A-FORMAL-NS-MARKING-REPAIR. The canonical direct convention is \(c_0=\ell_n(f)=\rho_n\), hence \(\mathcal E_n=X^{-n\rho_n}\); the original Ihara convention has \(c_0^{\mathrm{Ih}}=\Psi_n^{(0)}=-\rho_n\) and the plus exponent. Simultaneous inversion relates these two embeddings. The frozen source-aware draft already used the correct negative canonical exponent; the erroneous attempted repair was introduced in the first canonical conversion. The three native conclusions and the zero-coordinate fresh construction remain valid. No Furusho error is asserted and no new independent-proof credit is awarded.'
ef,es=load('CHECK_EVENTS.tsv')
for e in es:
 if e['check_id'] in ['C6-A-FORMAL-SOURCE','C6-A-FORMAL-MARKING','C6-A-FORMAL-ROOT','C6-A-FORMAL-PRIMARY']:
  assert 'C6-A-FORMAL-NS-MARKING-REPAIR' not in e['scope']
  e['scope']+=correction
  if e['check_id'] in ['C6-A-FORMAL-MARKING','C6-A-FORMAL-ROOT']:e['outcome']+='; marking portion superseded by dated repair'
e=dict(statement_id='; '.join(labels),date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',type='targeted proof check',outcome='PASS: corrected canonical NS marking; supersedes the earlier marking verdict without additional independence credit',scope=r'After identifying the mismatch against canonical 01i and the received standalone definitions, root personally read every revised line 530--860 of the 1186-line canonical chapter. The canonical direct zero Schreier coefficient is \(\rho_n\). The Fox chain rule gives \(D_y(Jf)=-Y^{-1}D_yf(X^{-1},Y^{-1})\), \(R^{\mathrm{NS}}=(XY)^{-1}R^{\mathrm{Ih}}(X^{-1},Y^{-1})\), and \(q^{\mathrm{NS}}=-q^{\mathrm{Ih}}(X^{-1})\). On Schreier classes \(J(Y_j)=Y_{-j}^{-1}\), so \(c_0^{\mathrm{NS}}=-\Psi_n^{(0)}=\rho_n\). Arithmetic monomiality and the derivative give the canonical negative exponent. Reindexing torsion roots transports the Ihara positive exponent exactly. The idempotent construction again uses unqualified canonical NS data and retains \(\omega^{-2\ell}\). The source-aware frozen note was already correct on this point; root and the post-freeze comparison had introduced the error. Both frozen derivations remain unchanged. No erroneous new PDF was installed; compilation restarts from corrected sources. Previous complete-body readings and the independent zero-coordinate construction keep their explicitly recorded scopes.',record=rel+'; chapters/01i_general_kummer_parity.tex; CHECK_EVENTS.tsv',check_id='C6-A-FORMAL-NS-MARKING-REPAIR')
assert not any(x['check_id']==e['check_id'] for x in es);es.append(e);save('CHECK_EVENTS.tsv',ef,es)
inf,inv=load('INVENTORY.tsv');s=(A/rel).read_text()
for r in inv:
 if r['printed_label'] not in labels:continue
 label=r['printed_label']
 ms=[m for m in re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}.*?\\end\{\1\}',s,re.S) if r'\label{'+label+'}' in m.group()];assert len(ms)==1
 r['statement']=ms[0].group()
 if label=='lem:c6obs-arithmetic-exponent':
  assert r['source']=='ours';r['source_statement']=ms[0].group()
  r['reason']=r'Actual arithmetic multiplication in the canonical NS marking \(\mathcal E_n=X^{-n\rho_n}\) and original Ihara marking \(\mathcal E_n^{\mathrm{Ih}}=X^{n\rho_n}\), with their explicit simultaneous-generator-inversion transport. Arithmetic monomiality is imported at its stated human scope; the exponent is derived. No full-GT arbitrary-order arithmetic identity is asserted.'
  r['publication_boundary']=r['reason']
 r['formal_or_ai_check']+=r' The erroneous 19:23 marking comparison is superseded by C6-A-FORMAL-NS-MARKING-REPAIR; the canonical source draft had the correct negative NS exponent. No additional independent credit.'
 c=json.loads(r['checks']) if r['checks'] else {};old=c.setdefault('this_run',[])
 for i,x in enumerate(old):
  updated=next((v for v in es if v['check_id']==x.get('check_id')),None)
  if updated:old[i]=updated
 old.append(e);r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
save('INVENTORY.tsv',inf,inv)
pf,pr=load('PROVENANCE.tsv')
for r in pr:
 if r['statement'] in labels:r['read']+=correction;r['checked_at']=now
save('PROVENANCE.tsv',pf,pr)
lf,lit=load('LITERATURE.tsv')
for r in lit:
 if r['identifier']=='C5AFurusho2003':r['verification']+=correction
save('LITERATURE.tsv',lf,lit)
p=A/'NOTATION.md';t=p.read_text();i=t.index('## Direct and simultaneously inverted Anderson markings');t=t[:i]+r'''## Canonical NS and original Ihara Anderson markings

The unqualified canonical word uses the Nakamura--Schneps embedding fixed in `01i`: \(\rho_n(g)=\ell_n(f_g)\). For its direct Fox row \(q(X)=D_yf(X,1)=(X-1)R(X,1)\), the zero Schreier coefficient is \(c_0^{\mathrm{NS}}=\rho_n\); hence the actual arithmetic ratio is \(\mathcal E_n=X^{-n\rho_n}\). In the original Ihara embedding, \(c_0^{\mathrm{Ih}}=\Psi_n^{(0)}=-\rho_n\) and \(\mathcal E_n^{\mathrm{Ih}}=X^{n\rho_n}\). The two words satisfy \(f^{\mathrm{NS}}=Jf^{\mathrm{Ih}}\), where \(Jx=x^{-1}\), \(Jy=y^{-1}\). Thus \(R^{\mathrm{NS}}=(XY)^{-1}R^{\mathrm{Ih}}(X^{-1},Y^{-1})\), \(q^{\mathrm{NS}}=-q^{\mathrm{Ih}}(X^{-1})\), and \(B^{\mathrm{NS}}=B^{\mathrm{Ih}}(X^{-1},Y^{-1})\). The zero-coefficient sign comes from inverting \(y\), not merely reindexing \(j\). The coefficient-idempotent construction uses canonical NS data directly. Lemma `lem:c6obs-arithmetic-exponent` proves both conventions and their transport.

The first post-freeze canonical conversion mistakenly identified the original Ihara word with the NS word. The correction is recorded in `C6-A-FORMAL-NS-MARKING-REPAIR`; the frozen source-aware note already had the correct negative NS exponent. No human-source error is asserted.
''';p.write_text(t)
p=A/'DECISIVE_STEPS.md';t=p.read_text();old='The explicitly inverted Fox marking is essential to this displayed sign; reindexing alone cannot supply it.';assert old in t;t=t.replace(old,r'The displayed sign uses the canonical NS marking directly, where \(\rho_n=\ell_n(f)\). Original Ihara data have the opposite exponent and are related by simultaneous generator inversion; reindexing alone cannot change the zero Schreier coefficient. The erroneous first comparison is superseded in the dated checking history.');p.write_text(t)
msg='\n## Canonical NS marking repaired — '+now+'\n\nRoot found that the first post-freeze 01an comparison conflated the original Ihara and canonical NS embeddings. The source-aware frozen note already had the correct canonical negative exponent. Both generator inversion and the direct Fox zero coefficient are now printed explicitly; the canonical idempotent construction uses NS data directly. Earlier checking scopes are retained with a dated qualification, and C6-A-FORMAL-NS-MARKING-REPAIR supersedes the marking verdict without new independence or mathematical-movement credit. The three native results remain valid, and the separate Fourier--Teichmuller zero-coordinate proof is unaffected. No new invalid PDF was installed. CP05 recompilation uses the repaired source and all 45 checked findings.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md']:
 with p.open('a') as f:f.write(msg)
print(json.dumps({'at':now,'checks':len(es),'counts':dict(collections.Counter(r['status'] for r in inv))},indent=2))
