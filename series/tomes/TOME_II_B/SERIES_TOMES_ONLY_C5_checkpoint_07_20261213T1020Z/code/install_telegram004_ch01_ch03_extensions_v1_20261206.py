"""Apply the three checked source supplements, preserving exact before text and candidate bodies."""
from pathlib import Path
import datetime,difflib,hashlib,json,shutil
R=Path(__file__).resolve().parents[1];W=R.parent
S=W/'offline_exact_20261206/guard/telegram004_statement_extensions_before_incoming_v1_20261206/exposed_followup_v1'
D=R/'records/TELEGRAM004_PUBLIC_EXTENSIONS_INSTALL_V1_20261206'
assert not D.exists();D.mkdir()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ident(p):return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':sha(p)}
m=S/'PUBLIC_INSERTION_PLAN_V1.json';assert sha(m)=='edfc1c07fcdbf712b0d97be1210db3ecdc3f844a7f89ea9574985ccd580401fa'
plan=json.loads(m.read_text());shutil.copy2(m,D/m.name)
updates={};before={}
for v in plan['changes']:
 p=R/v['path'];c=Path(v['candidate_path']);ins=S/v['insertion_path']
 assert p.stat().st_size==v['before_bytes'] and sha(p)==v['before_sha256']
 assert c.stat().st_size==v['after_bytes'] and sha(c)==v['after_sha256']
 assert ins.stat().st_size==v['insertion_bytes'] and sha(ins)==v['insertion_sha256']
 old=p.read_text();new=c.read_text();extra=ins.read_text()
 assert new.count(extra)==1 and new.replace(extra,'',1)==old
 before[v['path']]=old;updates[v['path']]=new
 shutil.copy2(ins,D/ins.name)
 shutil.copy2(Path(v['diff_path']),D/Path(v['diff_path']).name)
p=R/'chapters/01_correspondences.tex';before['chapters/01_correspondences.tex']=p.read_text()
candidate=R/'records/derivations/CH01_ROOT_PUBLIC_EULER_SUPPLEMENT_CANDIDATE_V2_20261206.tex'
assert sha(candidate)=='92e34f829571df96ed14cea8e88d1ca629af6ad8e908d32bf5c1ae9f9b9b1874'
s=candidate.read_text();parts=s.split('% Proof insertion after the displayed signed coevaluation and its verification.\n');assert len(parts)==2
statement=parts[0].split('\n',1)[1].rstrip()+'\n';proof=parts[1].rstrip()+'\n\n'
t=before['chapters/01_correspondences.tex']
needle='applies to a smooth projective variety in a chosen Weil theory.\n\\end{theorem}'
assert t.count(needle)==1;t=t.replace(needle,'applies to a smooth projective variety in a chosen Weil theory.\n'+statement+'\\end{theorem}')
needle='For $G=\\mathcal A(J)$, a simple kernel acts by\n'
assert t.count(needle)==1;t=t.replace(needle,proof+needle)
updates['chapters/01_correspondences.tex']=t
for name,text in updates.items():
 p=R/name;q=D/'before'/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 (D/(p.name+'.diff')).write_text(''.join(difflib.unified_diff(before[name].splitlines(True),text.splitlines(True),fromfile='before/'+name,tofile=name)))
 p.write_text(text)
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
result={'actual_utc':utc,'source':'Telegram004; exact three supplemental assertions, not a blanket acceptance of incoming decisions','files':[ident(R/n) for n in updates],'mathematical_checks':'Root complete written derivations before incoming proof bodies, separate same-model derivations, later source comparisons and exact controls; prior category/route exposure explicitly retained.','scope':'Euler formula within existing Chapter1 theorem; Chapter3 trace alternative and cup-bound proposition with complete proofs. Unique geometric top-line specialization explicitly assumes H0(X)=K. Existing uniform arity formula left at its prior hypotheses.','build_and_inventory_application':'pending separately','new_chapter_admission':False}
(D/'INSTALLATION_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
for name,body in {
 'NOTATION.md':'''## Telegram004: Euler element and two finite-criterion extensions

For an even trace degree D, mu_r^dagger is the adjoint for the Koszul product trace; Delta=mu_2^dagger(1), e=mu_2(Delta), and mu_r mu_r^dagger=L_(e^(r-1)) for r>=1. The trace of e is the superdimension, not ordinary dimension. The normalized geometric top-line formulation assumes H0(X)=K and positive dimension. P0 is projective in the rational representation category; its evaluated Chow summand is only an idempotent summand. A nonzero categorical trace on that one summand suffices for cancellation. The optional cup bound q_* is min(2n,n+floor(b1/2)); q' denotes an arbitrary valid positive cup-length bound in the extension. The pre-existing uniform arity theorem retains its original q=2n declaration.
''',
 'DECISIVE_STEPS.md':'''## Telegram004 supplements

The Euler identity stands on the Koszul tensor trace pairing and the even trace degree. Root's independent exact Gram-adjoint program passed63 assertions; S2's Fraction implementation passed2448, including full multiplication/adjoint maps for r=1..4. The omitted parity and omitted tensor-Koszul controls fail, and a degree-zero algebra rejects geometric higher-arity vanishing without positive dimension. For Chapter3, projectivity remains in the representation category; the Chow cancellation is the scalar partial trace after the rectangular identity produces an actual summand. The cup bound uses alternating degree-one multiplication and the total-degree ceiling, followed by the Chow augmentation/arity recurrence and lower-list substitution. Root's exact controls passed1209 assertions, including characteristic-two and zero-supertrace adverse cases. These are finite checks of the mechanisms, supplementing the complete derivations.
''',
 'REPORT.md':'''## Telegram004: three supplementary clauses placed

The Euler multiplication-adjoint identity is added to the existing Chapter1 theorem, with its supertrace sign and explicit top-line hypothesis. The Chapter3 fixed-summand trace alternative and b1 cup-length bound have complete supplementary proofs. The original source mechanisms agree with the new derivations. The incoming Kock Proposition2.4.10 page locator27–28 is corrected to the freshly opened printed pp28–29; Lemma2.4.7 is p27. No incoming originality label is accepted automatically. Dual-build, visual and scoped inventory acceptance follow separately; the tome remains INCOMPLETE.
'''
}.items():
 with (R/name).open('a') as f:f.write('\n\n'+body)
print(json.dumps(result,indent=2))
