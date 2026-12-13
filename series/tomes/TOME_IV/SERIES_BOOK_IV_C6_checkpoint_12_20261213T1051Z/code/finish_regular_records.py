"""Append Chapter 3 records without replaying earlier admissions."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

R=Path(__file__).resolve().parents[1]
NOW=datetime.now(timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
REVIEWER='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV independent worker prompt_scope_audit'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def append(name,text):
    p=R/name
    assert text.strip().splitlines()[0] not in p.read_text(),name
    p.write_text(p.read_text().rstrip()+'\n\n'+text.strip()+'\n')

done=R/'records/REGULAR_POST_ADMISSION_RECORDS.json'
assert not done.exists()
admission=json.loads((R/'records/REGULAR_ADMISSION_RECEIPT.json').read_text())
assert admission['rows_changed']==104
events=read(R/'CHECK_EVENTS.tsv')
before=len(events)
main=['rf:thm:six-point-reconstruction','rf:thm-period-rings',
      'rf:thm-poly-adjoint-supports','rf:thm-poly-five',
      'rf:thm-poly-seventyeight','rf:thm-ring-integral-descent',
      'rf:prop:klein-normalizer']
for label in main:
    assert not any(v['statement_id']==label and v['who']==REVIEWER and v['type']=='independent re-proof' for v in events)
    events.append({'statement_id':label,'date':'2026-12-11T00:01:47.496552+00:00',
        'who':REVIEWER,'type':'independent re-proof',
        'outcome':'Separate-worker reconstruction frozen before reading the chapter, remaining supplied proofs or their code; exact earlier exposure retained. Frozen derivation SHA256 c9021e7cdb7842911e21f6db02d7e3d37693d56a7ae44c4e8794858ee346fe1f. Subsequent comparison approves the final printed scope in records/REGULAR_AUDIT_RECEIPT.json.'})
events.append({'statement_id':'rf:thm-poly-integral','date':'2026-12-10T23:06:19+00:00',
    'who':REVIEWER,'type':'independent re-proof',
    'outcome':'Separate-worker statement-only reconstruction of all nine integral models, frozen before any supplied proof or code. Frozen derivation SHA256 cb62be9fdb6cf2ed08e3c357148266ae732880dd2272f4373b2562a4763816dc; new exact matrix and incidence certificate retained. The later shortest-word-length table was checked separately after exposure and is not attributed to this freeze.'})
write(R/'CHECK_EVENTS.tsv',events)
provenance=read(R/'PROVENANCE.tsv')
provenance.extend([
 {'statement':'paper','role':'question','names':'Grothendieck',
  'sources':'Montpellier manuscripts on regular configurations, polygons, affine figures and finite-field models, cotes67,70,72,78,83',
  'locators':'Cote67 archive85/handwritten88/physicalPDF86; cote70 scans75–76,88,94–95,116–119; cote72 scans81,83; cote78 scans47–49,115–120; cote83 scans6,8,12,16,53–61. Exact mathematical uses and excluded personal material are in the source receipt.',
  'new_and_whose':'Chapter3 consolidates the earlier proofs of GPT-6 Astra (OpenAI), ChatGPT Pro mode, with current reconstructions, integral quotient maps and source corrections. No priority is inferred from a new check.',
  'read':'Source texts and the original cote67 proposition were inspected at the exact scopes in records/sources/regular_root_sources.json; its partially unclear surrounding field qualifier remains flagged.',
  'checked_by':REVIEWER,'checked_at':admission['admitted_at']},
 {'statement':'paper','role':'rests_on','names':'Beauville; Goldstein; Guralnick; Howe; Zieve; Dolgachev; Duncan; Monson; Ivić Weiss; Schulte; Stanier; Tangsupphathawat; Komatsu; Laohakosol; The Stacks Project Authors',
  'sources':'Primary works named in Chapter3 and its bibliography',
  'locators':'Beauville Theorem4.2(3); Goldstein–Guralnick–Howe–Zieve p25 and Example9.6; Dolgachev–Duncan Proposition2.2; Monson–Ivić Weiss conference report p11; Monson–Schulte §2; Stanier thesis §3.7; Tangsupphathawat–Komatsu–Laohakosol §1 equation(1); Stacks Tags00E0,07ZA,01HS,01I3,01V8,04GK,054K.',
  'new_and_whose':'The chapter proves its assembled assertions and the explicit maps connecting the source constructions. Earlier AI theorem and check credits remain in the source records and separate citations.',
  'read':'Primary passages, complete proofs where expressly recorded, and the complete short conference abstract were read at the exact scopes in records/sources/regular_root_sources.json. The conference abstract is not claimed to contain a full proof.',
  'checked_by':REVIEWER,'checked_at':admission['admitted_at']}
])
write(R/'PROVENANCE.tsv',provenance)

# Execute only the bibliography prefix, never the later reading/status mutations.
support=R/'code/record_support.py'
prefix=support.read_text().split('\nmetadata={}',1)[0]
exec(compile(prefix,str(support),'exec'),{'__file__':str(support)})

append('NEW_FINDINGS.md',r'''## Regular figures over rings — admitted Chapter 3

The chapter has \(61\) formal statements and covers \(104\) complete source rows: \(90\) proved and \(14\) known, cited. The \(39\) selected broader or unprinted rows keep their exact unresolved clauses. The source-occurrence crosswalk has \(622\) rows; inherited proofs and checking credits retain their provenance.

| Printed result | Mathematical content | Human connection and scope |
|---|---|---|
| Theorem 3.2 | Fibres of the six-point fixed-set map, with the exceptional characteristic-five fibre | Grothendieck's octahedral question; Beauville's Klein normalizer and Goldstein–Guralnick–Howe–Zieve's branch stabilizer. The fixed-pair map and its fibres are proved. |
| Theorem 3.6 | Exact integral parameter rings and exceptional fibres of pinned polygons | Affine recurrence, integral trace factors and localization identify the representing scheme, including nilpotents. |
| Theorem 3.7 | Every odd-modulus adjoint support, stabilizer, pairwise intersection and support fibre | Monson–Ivić Weiss and Monson–Schulte provide the group framework; intermediate coset maps and scalar kernels specify the support fibres. |
| Theorems 3.9 and 3.10 | The \(25\)-vertex and \(78\)-vertex weak affine configurations and their full incidence groups | Earlier constructions by GPT-6 Astra (OpenAI), ChatGPT Pro mode, are proved at their complete base-change scopes. The latter realization is the explicit simplex model of the folded incidence set. |
| Theorem 3.11 | Nine integral models and all selected incidences over every nonzero base algebra | Coefficient ideals, integer minors and complete matrix closure give \(9{,}907\) unit-ideal tests. |
| Theorem 3.13 | Degree existence for regular cyclic vertex systems over the stated arithmetic bases | Finite étale descent and the rotation character yield the restrictions; displayed models supply sufficiency. |
| Lemma 3.50 and Proposition 3.55 | Scalar quotient maps and general Farey-covering degree | The quotient chain and matrix-group index prove the level-\(15\) and even-level controls and correct the cited general count. |

Exact statuses, verdicts, access tiers and chapter/PDF hashes are in the admission receipt and statement register. These consolidated results retain their source credits; a new verification does not establish a new priority claim.''')
append('NOTATION.md',r'''## Regular figures and comparison maps

| Source construction | Printed construction | Exact map or identity |
|---|---|---|
| Primitive column \(v\) modulo global sign | Rank-one trace-zero matrix orbit | \(v\mapsto M(v)=vv^tJ\), with \(M(uv)=u^2M(v)\). This gives \(\operatorname{Prim}/\{\pm1\}\to\operatorname{Prim}/\mu_2\to\operatorname{Prim}/A^\times\). |
| Determinant-\(\{\pm1\}\) matrices | Adjoint affine generators | \(g\mapsto\det(g)\operatorname{Ad}(g)\), with kernel \(\{uI:u^2=1\}\). Signed lifts differing by \(-I\) have the same image. |
| Pinned consecutive polygon vertices | Parameter \(\alpha\) and its recurrence | The unique frame map identifies the successor with \(u_\alpha(x,y)=(\alpha x-y+1,x)\). |
| Cyclotomic roots and trace values | Integral trace polynomial \(\Psi_n\) | \(T^{\varphi(n)/2}\Psi_n(T+T^{-1})=\Phi_n(T)\); substitution is injective over \(\mathbb Z\). |
| Finite-field matrix and column models | Icosahedral affine models | Tables 3.2–3.3 give every vertex image and all neighbors; generator permutations prove preservation and reflection of edges and faces. |
| Marked coset surface | Folded \(78\)-vertex incidence set | \(G_0/U\to(G_0/U)/\langle\lambda\rangle\), with \(\lambda(gU)=gaU\); the distance calculation proves edge and face injectivity. |
| Finite incidence set \(T\) | Universal affine simplex | A subset \(A\subseteq T\) maps to the affine span of its coordinate sections. The equations \(t_v=0\) for \(v\notin A\) prove \(X_A\subseteq X_B\iff A\subseteq B\). |

Every quotient uses its displayed equivalence relation. Its fibre and kernel assertions are proved in the chapter.''')
append('DECISIVE_STEPS.md',r'''## Regular figures over rings

**Polygon parameters.** The coefficient ideal of \(u_\alpha^d-\mathrm{id}\) is exactly \((F_d(\alpha))\). Translation entries produce \(F_d\) itself and retain nilpotents. Factorization in \(\mathbb Z[T,T^{-1}]\) gives the localization; explicit Jordan calculations decide each exceptional characteristic. Dual-number and product-ring examples test the two defining conditions.

**Adjoint supports.** The map \(v\mapsto vv^tJ\) identifies exactly the \(\mu_2\)-orbits. At \(N=15\), the three quotient sets have \(96,48,24\) elements and the two group images have orders \(1440,720\). Intermediate stabilizer quotients prove the actual edge and face fibres. The general Farey index gives \(120\) for \(15\to3\) and \(8\) for \(8\to4\), testing the published assertion.

**Integral incidence.** The coefficient ideal is the whole ring exactly when every nonzero base algebra excludes the indicated incidence. Two independent exact enumerations reproduce all \(9{,}907\) tests. Their general-base conclusion uses these ideal identities and complete matrix closure. Rank one is proved explicitly with \(q=z^2\), \(f=z^2-z\), \(\det H=2\), \(\det K=-1\), \(\Delta_q=1\) and \(\Delta_F=-1\).

**Weak affine controls.** The anisotropic quadratic graph over \(\mathbb F_5\) gives the complete \(25\)-point geometry. The marked \(\mathrm{PSL}_2(\mathbb F_{13})\) calculation proves distance five for the pairing involution and the folded \(78\)-vertex incidence maps. The simplex realization carries every incidence and automorphism through all nonzero base changes.

**Six points and descent.** The fixed-pair involution calculation isolates the characteristic-five fibre. Degree existence retains the finite étale vertex torsor and rotation group and uses \(b=\varepsilon\chi_n\). Explicit triangle, square and hexagon actions supply the exceptional existence cases.

The separate reviewer froze all seven main theorem reconstructions and the Klein-normalizer calculation before reading the corresponding supplied proofs. Integral models have their own earlier freeze. The additional word-length table was checked later and is not included in that earlier freeze.''')
append('GATES.md',r'''## Chapter: regular figures over rings

**Gates 0, 3 and 5.** The separate reviewer approved all \(61\) formal blocks and \(104\) whole-row scopes. Substantive reasons, sources, freeze boundaries and failed controls are in records/GATES_REGULAR.md, records/regular_statement_verdicts.tsv and records/REGULAR_AUDIT_RECEIPT.json. The separate context review checks each inventory insertion's domains and required data.

**Gate 1.** The chapter addresses Grothendieck's fixed-point, polygon-parameter, integral-incidence and support questions through actual quotient maps, exceptional fibres and counterexamples.

**Gate 2.** Primitive frames give explicit matrices. Coefficient ideals retain universal base-change information. Scalar-root and intermediate coset quotients compute support fibres; the rotation character controls descent.

**Gate 4.** All-ring, nonzero-base, odd-modulus and finite étale hypotheses are explicit. The \(m=1\) cases have proofs. Universal adjoint, finite-basechange, rigidity and simplex lemmas retain their full domains. The \(39\) broader or unprinted source rows stay undecided.

**Gate 6.** The opening gives principal assertions and seven proof steps. Every own result has a complete proof. The finite-field tables give every vertex map. Source comparisons and searches record exact scopes beside the main results.

**Gate 7.** Matrix closure and distance tables carry the finite certificates used by the proofs. Repeated source assertions are printed once. Historical checks and implementation details remain in records.

**Gate 8.** These constructions form one consolidated chapter, retaining earlier authorship and distinguishing actual reconstruction roles by their exposure records. No separate posting or priority claim is proposed.

Mathematical, context and visual receipts bind the source and both PDF builds. The whole tome remains in progress.''')
body=f'''## Chapter 3 admission, {admission['admitted_at']}

Chapter 3 is admitted with 61 formal statements and 104 complete source-row dispositions: 90 proved and 14 known, cited. Cumulative states are 265 proved, 28 known, cited, one corrected false assertion, and 6,740 undecided. The 39 broader or unprinted selected rows keep their exact held clauses.

Both exact final builds passed: 117 physical CC0 pages and 119 reader pages, all actually viewed. Both logs contain no errors, missing characters, undefined references or overfull boxes above 2pt; maximum overfull is 1.36009pt. Every-page bounds have no right-edge violation above 4pt. There are 176 current results-library links and 108 formal statement-status rows.

The admission appended 98 current checks, preserving all prior events. This follow-up adds eight actual separate-reviewer frozen reproof events with exact dates and exposure boundaries. Actual movement is the integrated chapter and 104 decided rows. Basis triangles is the active manuscript chapter.
'''
append('REPORT.md',body)
append('PROGRESS_LEDGER.md',body)
append('PROGRESS_LEDGER.md',r'''## Scheduled checkpoint 03, 11 December 2026, 00:34 UTC

The immutable snapshot was captured at 00:34:25.402079 UTC before Chapter 3 admission: 1,001 files, 144,938,385 bytes, SHA256 7e430464c86c83eec370f9cb3b7169b1cb69d556a0a1d8ae76be45d307d2c8b0. The whole ZIP and outgoing note were saved. Drive's 100MiB limit rejected the whole ZIP before action; the same bytes were uploaded as two ordered parts and a reconstruction/hash manifest. Receipts are in records/CHECKPOINT_03_PERSISTENCE.json. Packaging is not mathematical movement.

The next checkpoint and first formal progress review are due at 01:19:03 UTC. No formal review or no-movement interval has yet been declared.''')
plan=R/'TOME_PLAN.md';p=plan.read_text()
p=p.replace('The six-point result is a working independent derivation until its provenance and statement have been admitted.','The complete regular-figure chapter is admitted with separate exact-scope reviews.')
start=p.index('The next manuscript chapter is regular figures')
end=p.index('\n\nResearch and independent checks',start)
p=p[:start]+('Actual Chapter 3 is regular figures over rings, admitted with 61 formal statements and 104 complete source rows. The active manuscript chapter is basis triangles; its three main statements have a strict root re-proof and its packet has 23 formal blocks. Incidence/order, profinite-operations and convolution packets retain their frozen derivations and primary comparisons. Conformal surgery and effective arithmetic retain the subject coverage above. Remaining clauses are placed by their proved mathematical relation, with precise holds until completed.')+p[end:]
p=p.replace('The cote 119 locator remains outstanding.','Telegram004 supplies cote119 physical scan18, archive/site page17 and typescript page15; the complete image and text have now been visually compared.')
plan.write_text(p)
save(done,{'at':NOW,'who':WHO,'admission_receipt_sha256':sha(R/'records/REGULAR_ADMISSION_RECEIPT.json'),
    'events_before':before,'events_after':len(events),'frozen_reproof_events_added':8,
    'provenance_rows':len(provenance),'bibliography_prefix_sha256':hashlib.sha256(prefix.encode()).hexdigest(),
    'scope':'Metadata and actual check-event append only; no chapter, PDF, admission receipt or row disposition changed.'})
print(json.dumps({'events':len(events),'provenance_rows':len(provenance),'metadata':'complete'}))
