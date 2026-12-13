"""Integrate the independently checked full GEM-bound packet once."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

b=Path(__file__).resolve().parents[1]
src=Path('/workspace/scratch/09f3b1492ff9/work/supplementary/nul')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; root'
label='prop:eilenberg-maclane-suspension-tests'
dest=b/'records/gem_suspension'
def table(p): return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
    tmp.replace(p)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
target=b/'chapters/gem_suspension.tex'
assert not target.exists()
assert sha(src/'GEM_SUSPENSION_TESTS.tex')=='fd4d443f2683cfa9d9afbb048781c1bf2ef80cdd170bb382133c7e073bdc644b'
s=(src/'GEM_SUSPENSION_TESTS.tex').read_text()
s=s[s.index('\\section'):]
target.write_text(s)
p=b/'TOME.tex';t=p.read_text().replace(r'\input{chapters/countable_primary}',r'\input{chapters/countable_primary}'+'\n'+r'\input{chapters/gem_suspension}')
t=t.replace('These are the proved deductions and constructions supplied in this text.',r'''The explicit bounds for finite-primary and Pr\"ufer
Eilenberg--Mac Lane generators and stabilized suspensions are
Proposition~\ref{prop:eilenberg-maclane-suspension-tests},
page~\pageref{prop:eilenberg-maclane-suspension-tests}.
These are the proved deductions and constructions supplied in this text.''',1)
p.write_text(t)
m=re.search(r'\\begin\{proposition\}\[([^\]]+)\]\s*\\label\{'+re.escape(label)+r'\}(.*?)\\end\{proposition\}',s,re.S)
assert m
title,statement=m[1],m[2].strip()
reason='The exceptional divisible-group condition in Bousfield Lemma 8.13 is checked explicitly. The degree-one Prüfer case uses the simply connected multiplication cone, and the stabilized family uses its bottom Hurewicz group. The general bounded-nullification theorem gives the exact reversible class.'
inv=table(b/'INVENTORY.tsv')
r={k:'' for k in inv[0]};r.update(row_id='B-PRINTED-CH5-33',source='printed statement',source_id=label,kind='proposition',
 statement=statement,place='Chapter 5',printed_label=label,status='proved',
 checks='Distinct-worker full proof and primary-source review '+now+'; records/gem_suspension/ROOT_REVIEW.md',
 credited_to='Bousfield; Hatcher; May; Dold and Thom through Bousfield; inherited and current AI assembly separately credited',
 reason=reason,processing_state='mathematically checked; production delta pending',source_title=title,printed_components=label)
inv.append(r)
components={
 'E:DER_LOCALIZERS:A342':[label,'cor:primary-classifying-nullification-test'],
 'E:REVLOC:D27nullification':['prop:bounded-reversible-nullification',label,'cor:primary-classifying-nullification-test']}
by_label={r['printed_label']:r for r in inv if r['source']=='printed statement'}
for eid,labels in components.items():
    r=next(x for x in inv if x['source_id']==eid);assert not r['status']
    r.update(statement='\n\n'.join(by_label[z]['statement'] for z in labels),place='Chapter 5',printed_label=label,status='proved',
     checks='Full original indexed statement and every component checked '+now+'; records/gem_suspension/ROOT_REVIEW.md',
     credited_to='Human inputs and inherited/current AI contributions in PROVENANCE.tsv',
     reason=reason,processing_state='decided at exact original scope; production delta pending',printed_components=';'.join(labels))
write(b/'INVENTORY.tsv',inv)
prov=table(b/'PROVENANCE.tsv')
for r in table(src/'GEM_SUSPENSION_PROVENANCE.tsv'):
    r['statement']='Proposition 5.33 ('+title+') ['+label+']'
    r['role']='uses'
    r['names']='Bousfield;Hatcher;May;Dold;Thom'
    r['sources']='Bousfield1997;Bousfield1996ULP;Hatcher2002;HatcherSerreSS;May1972GILS'
    r['new_and_whose']+=' Current author: GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_nul_continuation. Root supplies the distinct full check. Inherited A342 and D27nullification are AI lineage; the unavailable old nullification proof is not claimed to have been read.'
    r['read']+=' Root directly read Bousfield1997 section8 pp1339–1341 including Lemma8.13 full proof; Bousfield1996 pp34–35 and38–39 including Corollary3.2 full proof; Hatcher AT Example2.43 pp144–146 full cell calculation. Earlier actual Hurewicz, Serre-class and May readings are reused. Dold and Thom are credited through Bousfield, not through a newly opened original paper.'
    r['checked_by']=who+'; distinct from author; no human expert review or formal proof certificate'
    r['checked_at']=now;prov.append(r)
write(b/'PROVENANCE.tsv',prov)
tiers=table(b/'SOURCE_TIERS.tsv')
tiers.append(dict(zip(tiers[0],[label,'d','current printed statement only','a: directly inspected primary human inputs at exact loci','Compound bounded-suspension application; no priority claim','records/gem_suspension/ROOT_REVIEW.md; ROOT_NEAREST_SEARCH.json'])))
write(b/'SOURCE_TIERS.tsv',tiers)
events=table(b/'CHECK_EVENTS.tsv');r={k:'' for k in events[0]}
r.update(statement_id=label,date=now,who=who,type='distinct-worker full proof and primary-source review',outcome='PASS. '+reason,original_statement_id=';'.join(components));events.append(r)
write(b/'CHECK_EVENTS.tsv',events)
dest.mkdir(parents=True,exist_ok=True)
for name in ['GEM_SUSPENSION_TESTS.tex','GEM_SUSPENSION_READING.md','GEM_SUSPENSION_PROVENANCE.tsv','GEM_SUSPENSION_RECEIPT.json']:
    shutil.copy2(src/name,dest/name)
(dest/'ROOT_REVIEW.md').write_text(r'''# Explicit primary suspension bounds: distinct full review

Root read the complete candidate statement and proof, both exact original
indexed statements, the previously admitted general bounded-nullification
proposition and the classifying-space corollary. Mathematical verdict: PASS.
The writer is supplementary_nul_continuation; the distinct reviewer is root.
Both use GPT-6 Astra (OpenAI), ChatGPT Pro mode, in SERIES_BOOK_VI.
No human expert review or proof-assistant certificate is claimed.

For \(F_n=K(\mathbb F_p,n)\), \(n\geq2\), Bousfield's exceptional
condition does not apply because \(\mathbb F_p/p\mathbb F_p\ne0\).
For \(D_n=K(C_{p^\infty},n)\), \(n\geq2\), the group is divisible;
the chosen auxiliary GEM is \(n\)-connected, so its \(\pi_n\) is zero.
This verifies the additional hypothesis rather than omitting it.

At degree one the cone of \(p:BC_{p^\infty}\to BC_{p^\infty}\) is
simply connected by van Kampen. The bar construction commutes with the
filtered union of cyclic subgroups. Consequently \(H_2(BC_{p^\infty};
\mathbb Z)=0\), using the full lens-space cellular calculation. The
cofiber homology sequence identifies the cone's second homology with
\(\ker(p:C_{p^\infty}\to C_{p^\infty})=\mathbb F_p\).
Ordinary acyclic spaces are closed under pointed homotopy colimits, so
the cone is killed by \(BC_{p^\infty}\). Bousfield Corollary 3.2(ii)
then kills its infinite symmetric product; the Dold–Thom decomposition
provides the retract \(K(\mathbb F_p,2)\). Transitivity and Lemma 8.13
kill every simply connected primary GEM. No reverse-cofiber implication
for ordinary nullification is assumed.

For \(A_r=Q\Sigma^rK(\mathbb F_p,2)\), the actual finite
loop–suspension stages are primary by the already proved reversible
homology-localizer corollary. Their filtered homotopy colimit is primary.
Hurewicz at each stage gives connectivity \(r+1\) and bottom group
\(\pi_{r+2}A_r=H_{r+2}(A_r;\mathbb Z)=\mathbb F_p\).
This also checks the endpoint \(r=0\). The symmetric-product retract
and Lemma 8.13 give exactly the hypothesis with \(d=r+1\) in the
general bounded-nullification theorem. No stable Moore-spectrum
identification, cardinal bound or torsion-exponent bound is used.

The whole original A342 follows from the new first and third families
and the existing classifying-space wedge corollary. The whole original
D27nullification additionally uses the already printed general theorem;
its finite-cyclic and Prüfer subfamilies are now both checked. Only the
displayed test in the longer D.2.9 row follows; that row is not decided.
The inherited original nullification proof was not recovered or read
by root. The complete supplied indexed statement was read directly.

Actual new root primary reads: Bousfield1997 pp1339–1341, all of section8
including the full local proofs; Bousfield1996 pp34–35 and38–39, including
the full Corollary3.2 proof and the symmetric-product decomposition;
Hatcher AT pp144–146, full Example2.43. Prior actual root readings of
Hatcher's Hurewicz theorem, the Serre-class lemma, May's approximation
construction and the bounded-nullification proof are reused. Dold–Thom
is a through-Bousfield attribution; no independent original-paper reading
is asserted. Production and visual admission remain separate.
''')
(dest/'ROOT_NEAREST_SEARCH.json').write_text(json.dumps({
 'at_utc':now,'order':'Inherited credits and existing attached/primary source review first; new bounded open-web comparison afterward.',
 'prior_local_records':['GEM_SUSPENSION_READING.md','../reversible_recognition/ROOT_NEAREST_SEARCH.json'],
 'queries':['Bousfield nullification K Z p infinity suspension reversible localizer Eilenberg Mac Lane','"reversible" "nullification" "Bousfield"','"Bousfield" "8.13" "nullification"','"reversible" "localizer" "nullification"'],
 'engines':['system2','system1 verification'],
 'primary_inputs':['https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bous1.pdf','https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/bousfield-ulp.pdf'],
 'result':'The inspected primary inputs give the GEM-killing and symmetric-product theorems. No inspected human source in this bounded search states the entire reversible-class three-family proposition. This does not establish novelty; tier d, individual inputs tier a.',
 'nonprimary_results':'Discovery results from MathOverflow, mirrors, generic stable-localization references and AI material were not used as mathematical authority.'
},indent=2)+'\n')
status=b/'code/build_statement_status.py';t=status.read_text()
anchor='thm:open-closed-derivator-recollement|r|'
assert label+'|' not in t
pos=t.index('\n',t.index(anchor))
t=t[:pos]+ '\n'+label+'|o|The three suspension-bound families retain the divisible-group condition, the degree-one cone argument and the stable bottom-group check.'+t[pos:]
status.write_text(t)
receipt={'at_utc':now,'new_printed_statements':1,'new_index_decisions':list(components),
 'printed_formal_statements':100,'inventory_rows':len(inv),'indexed_rows_with_current_status':sum(x['source']=='index' and bool(x['status']) for x in inv),
 'production_status':'pending build and visual review','writer_tex_sha256':sha(src/'GEM_SUSPENSION_TESTS.tex'),
 'actual_primary_reads':[
 {'path':str(p),'sha256':sha(p)} for p in [Path('/workspace/scratch/09f3b1492ff9/work/localizers_nontotal/source_inspection/Bousfield1997.pdf'),Path('/tmp/SERIES_BOOK_VI/supplementary_revloc_primary/Bousfield1996.pdf'),Path('/tmp/SERIES_BOOK_VI/work_cache/primary_sources/source_inspection/Hatcher_AT.pdf')]]}
(b/'records/GEM_SUSPENSION_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='actual_primary_reads'},indent=2))
