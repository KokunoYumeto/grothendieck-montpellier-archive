from pathlib import Path
from datetime import datetime,timezone
import csv,json,shutil
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat();actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '
def load(n):
    with(A/n).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
    with(A/n).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
fh,findings=load('SOURCE_FINDINGS.tsv');assert len(findings)==57
rows=[
 ('2019-RADICALS','2019','p12, first generator paragraph after Lemma4.3, before equation(13)','The generator family and field equality use γij instead of its square root.','Two missing radical signs',
 'All γij already lie in K1. Their valuation along αj−αi=0 is1 (other generic factors are units), so they are nonsquares and adjoining them without radicals cannot give the four-division field.',
 'Insert square roots at both occurrences, as already correctly printed in the theorem and later ring formula.'),
 ('2019-FOURTH','2019','p12, final proof paragraph before References','The remaining generators in the sign calculation are named square roots of the product of γij.','Wrong radical index in a generator name',
 'Negating every square root γij fixes their product because there are2g factors. Both square roots of that product are therefore fixed for every g, so that printed description cannot support the odd-genus negative sign.',
 'Use fourth roots, agreeing with Theorem1.1(a) and the preceding generator display; the earlier monodromy calculation remains accepted.'),
 ('2017-LOCALIZATION','2017','p3, Lemma3 Step4, displayed base ring','The model base adjoins root differences without inverse exponents.','Missing discriminant localization',
 'The differences already belong to the polynomial ring. Colliding-root fibers remain; the family is singular there and its relative Jacobian is not the needed abelian scheme.',
 'Invert all root differences, as Step2 already does. Every allowed separable specialization lies in that open, where prime-to-characteristic torsion is finite etale.'),
 ('2017-AWAY','2017','p3, paragraph introducing Kunr immediately before Lemma4','The extension is described as unramified over the discriminant locus.','Incorrect unramified domain in the wording',
 'The configuration/braid argument uses finite etale covers of the discriminant complement. The square-root discriminant cover is etale there and ramified at a simple generic discriminant divisor.',
 'Say unramified away from the discriminant locus, retaining the stated configuration-space argument.'),
 ('2017-PRIME','2017','pp2–3, Lemma3 Step2, especially opening p3','Frac(OS,2n/(p)) is used without selecting a prime or component.','Omitted prime choice; the full reduction is not generally a domain',
 'The normal integral four-division splitting ring contains i. At5,(i−2)(i+2)=−5; lying over the two constant primes shows neither factor is zero in the full reduction, although their product is zero.',
 'Choose a prime mathfrakp above(p) and take Frac(O/mathfrakp), or a connected finite-etale fiber component. Choose compatible primes in an infinite tower.'),
 ('2019-PRIME','2019','p11, paragraph defining Oab_S,infty and reduction, repeated p12','Frac(Oab_S,infty/(p)) is used without selecting a prime or component.','Separate omitted prime choice in the abelian tower',
 'This tower contains the same cyclotomic i. At5 the two constant branches give the explicit nonzero zero divisors i−2 and i+2 in the full reduction. The precedingpp10–12 choose no prime.',
 'Choose a compatible prime/component before taking its residue fraction field. The current characteristic-zero actual-curve application does not use these positive-characteristic passages.'),
 ('2019-CONSTANTS','2019','p11, first paragraph, conclusion of Lemma4.2(b)','The paragraph uses Γ(2) as the full cyclotomic kernel, a subgroup fixed field as a constant field without K, and determinant as cyclotomic character.','Conflated subgroup, base field and multiplier in one local proof',
 'Γ(2) fixes K1(mu), whereas H=G2∩Sp fixes K(mu). All subgroup fixed fields contain K. In dimension2g,det=μ^g, so atg2 multiplier−1 has determinant1. The complete corrected H/Nn argument and integral symplectic lifting are printed in99a.',
 'Retain Lemma4.2(a). Regularity gives H mod2=G2 mod2; symplectic basis lifting proves μ(Nn)=μ(G2)∩(1+2^n Z2). Thus Kn∩K(mu)=K(zeta2n); intersect constants to recover Kn∩kbar=k(zeta2n).'),
 ('2019-EVEN-LOCALIZATION','2019','p11, all three ring displays defining S, the root ring and OS','Only differences with i<j≤2g+1 are inverted although §4 includes d=2g+2.','Missing last-root discriminant factors in even degree',
 'For d=2g+2, transposition(1 d) sends inverse(α1−α2) to inverse(αd−α2), which is not in the written ring: αd=α2 remains an allowed divisor. Full Sd therefore has no asserted ring action, and colliding last-root fibers remain.',
 'Use i<j≤d in all three occurrences. This restores the full discriminant open and permutation action. The printed odd-degree case and current X5−1 input are unaffected.')
]
versions={'2019':'arXiv1802.10504v2,13February2019,13pages,SHA256a1cb781b109a60561b482b3057db3482cdfc186bbf1ba7eda09d2db1a909a57f',
 '2017':'arXiv1704.06190v2,2August2017,9pages,SHA2569f76b3c8547b5930c7f821da935936b420f33585572e7821b2fa8048c9ed252c'}
for short,year,locator,claim,kind,evidence,repair in rows:
    fid='C6-A-YELTON-'+short;assert not any(r['finding_id']==fid for r in findings)
    findings.append(dict(finding_id=fid,source='Jeffrey Yelton; C6AYelton'+year,version=versions[year],locator=locator,
        source_claim=claim,kind=kind,evidence=evidence,corrected_statement=repair,
        unaffected_results='The correctly stated2019 Cor1.2(a) and present characteristic-zero specialization to X5−1 are unchanged. Each local repair retains the cited theorem at the stated bounded scope; deeper monodromy inputs remain accepted, no whole-paper proof audit.',
        check_events='C6-A-YELTON-SOURCE; C6-A-YELTON-ROOT',
        check_scope='Two source-aware same-model bounded checks, with actual2019 images2,11,12 and2017 image3. All eight repairs and explicit counterexamples re-derived. Initial findings and even-degree issue root-prompted; source reader encountered the local constant-field paragraph during context reading. No blind independent-discovery or human-expert claim.'))
eh,events=load('CHECK_EVENTS.tsv')
for suffix,who,scope in [
 ('SOURCE','cubic_tame_fresh','Read complete2019pp1,2,10,11,12 and2017pp1,2,3; actually viewed2019pp2,11,12 and2017p3 individually. Checked all reported source formulas against images. Re-derived both radical repairs, localization and away-from-domain repairs, two prime/component findings viai±2 at5, complete H/Nn/multiplier constant-field repair with explicit symplectic lifting, and full-Sd failure in the even-degree ring. Retains preceding monodromy as accepted; no full-paper reading/reproof.'),
 ('ROOT','root','Read complete2019Cor1.2(a)pp1–2 and relevant source context, fullpp10–12 with actual images2,11,12; full2017Lemma3 Steps1–4 contextpp2–3 and actualimage3. Read the complete383-line source-finding note plus appended even-degree section. Re-derived every repair, thei±2 non-domain witness, precise based fixed-field argument, μ(Nn) via no-division-by-two symplectic lifting, and nonunit last-root permutation obstruction. No whole-paper or independently proved human-monodromy claim.')
]:
    cid='C6-A-YELTON-'+suffix;assert not any(e['check_id']==cid for e in events)
    events.append(dict(statement_id='Eight bounded Yelton source findings',date=now,who=actor+who,type='targeted proof check',
        outcome='PASS: eight exact source locators and complete local repairs',scope=scope,
        record='chapters/99a_yelton_findings.tex; records/work_in_progress/C6_fifth_yelton_source_findings.md; records/work_in_progress/C6_yelton_primary_root.md',check_id=cid))
ph,prov=load('PROVENANCE.tsv');prov.append(dict(statement='Eight bounded Yelton source findings',role='new',names='GPT-6 Astra (OpenAI), ChatGPT Pro mode; C6 root and cubic_tame_fresh',sources='C6AYelton2019; C6AYelton2017',locators='Exact eight SOURCE_FINDINGS locators on2019pp11–12 and2017pp2–3',new_and_whose='Bounded local source repairs and explicit witnesses, with a complete repaired multiplier/constant-field argument; no historical-priority claim.',read='Two exact primary reading/image scopes in CHECK_EVENTS; deeper human monodromy remains accepted.',checked_by=actor+'root and cubic_tame_fresh',checked_at=now))
th,tiers=load('HUMAN_ACCESS_TIERS.tsv');tiers.append(dict(statement_id='Eight bounded Yelton source findings',tier='a',scope='Open primary author PDFs at each stated locator, with actual page images and complete bounded repairs. Exact 2017/2019 source scope; no publisher-PDF or whole-paper audit claimed.',evidence='C6-A-YELTON-SOURCE/ROOT; C6AYelton2019/2017',recorded_at=now))
bh,lit=load('LITERATURE.tsv');r=next(r for r in lit if r['identifier']=='C6AYelton2019')
r['where_used']=r['where_used'].replace('bounded source findings under integration','five bounded findings in99a_yelton_findings')
r['verification']+=' | Five2019 findings now printed: two radical names, prime/component choice, the local multiplier/constant-field proof, and the even-degree localization. Full repairs preserve the correctly stated characteristic-zero specialized corollary; deeper monodromy is accepted.'
r['locator']+=' | bounded proof findingspp11–12; exact locators in SOURCE_FINDINGS'
assert not any(r['identifier']=='C6AYelton2017' for r in lit)
lit.append(dict(identifier='C6AYelton2017',authors='Yelton, Jeffrey',title='A note on 8-division fields of elliptic curves',date='2017;authorv2 2August2017',where_used='Bounded specialization context for2019Cor1.2(a); three source findings in99a_yelton_findings',how_used='Read cited generic-to-actual specialization argument inLemma3, especiallyStep4, and correct its discriminant open; document distinct away-from-domain wording and omitted prime choice.',verification='Primary9-page authorPDF1704.06190v2,SHA2569f76b3c8547b5930c7f821da935936b420f33585572e7821b2fa8048c9ed252c. Root readintro/Theorem1pp1–2,Lemma3Steps1–4pp2–3 andnextbraidsetup/Lemma4statement; actualimage3. Sourceworker fullpp1–3 andactualimage3. No complete paper or human-monodromy reproof claimed.',locator='Lemma3,Steps2/4,authorpp2–3; paragraph beforeLemma4,p3',url='https://arxiv.org/pdf/1704.06190v2'))
bib=A/'TOME_references.bib';s=bib.read_text();assert '@misc{C6AYelton2017' not in s
s+=r'''

@misc{C6AYelton2017,
  author = {Yelton, Jeffrey},
  title = {A note on 8-division fields of elliptic curves},
  year = {2017},
  howpublished = {arXiv:1704.06190v2},
  url = {https://arxiv.org/pdf/1704.06190v2},
  note = {Inspected author version of 2 August 2017, nine pages. Lemma 3, Steps 2 and 4, author pp. 2--3, and the paragraph before Lemma 4, p. 3. The bounded localization, unramified-domain and prime-choice repairs are printed separately}
}
''';bib.write_text(s)
p=A/'chapters/99_source_findings.tex';s=p.read_text();needle='\\input{chapters/99a_yelton_findings.tex}';assert needle not in s;p.write_text(s+'\n'+needle+'\n')
p=A/'chapters/99a_yelton_findings.tex';s=p.read_text().replace(r'\(\acute etale\)',r"\'etale");p.write_text(s)
p=A/'chapters/01ba_fifth_cm_intersections.tex';s=p.read_text();needle='Apply it over \\(k\\) to \\(x^5-1\\). All roots and roots\n';assert s.count(needle)==1
s=s.replace(needle,r'''The specialization uses the open configuration where every branch
difference is invertible. The omitted inverse exponents in the
cited 2017 specialization display, and the bounded later proof
corrections in the 2019 text, are repaired in the source-findings
appendix, paragraphs~\ref{err:yelton-localization} and
\ref{err:yelton-constant-field}. The actual-curve corollary used
here remains unchanged.
Apply it over \(k\) to \(x^5-1\). All roots and roots
''');p.write_text(s)
for n,h,rs in [('SOURCE_FINDINGS.tsv',fh,findings),('CHECK_EVENTS.tsv',eh,events),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',bh,lit)]:save(n,h,rs)
msg='\n## Eight bounded Yelton source repairs — '+now+'\n\nEight findings from the actual2017/2019 author versions are registered and printed in99a: two radical names, the2017 discriminant open and unramified-domain wording, two distinct omitted prime choices, the2019 multiplier/based-fixed-field argument with its full repair, and the even-degree last-root localization. Two actual bounded source checks are recorded; no whole human theorem reproof or new native decision. The complete source versions, exact reading/image scope, explicit counterexamples and unaffected actual-curve corollary are stated. The corrected specialization interface is also stated where the fifth-CM proof uses it. This is post-CP10 compiled capture. Current65sourcefindings,541checks,360provenance,259human-access,86literature; native counts unchanged.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md']:
    with p.open('a') as f:f.write(msg)
old='273proved,27known/cited,10260blank/unprocessed;539checks,258human-access,359provenance,160links,85literature';new='273proved,27known/cited,10260blank/unprocessed;541checks,259human-access,360provenance,160links,86literature'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
    s=p.read_text();assert old in s;s=s.replace(old,new,1).replace('86literature and57sourcefindings','86literature and65sourcefindings',1);p.write_text(s)
target=A/'code/c6_session'/Path(__file__).name
if Path(__file__).resolve()!=target.resolve():shutil.copy2(__file__,target)
print(json.dumps(dict(at=now,findings=len(findings),checks=len(events),provenance=len(prov),tiers=len(tiers),literature=len(lit)),indent=2))
