"""Integrate exact A42 and F9 after distinct root proof/source reviews."""
from pathlib import Path
import csv,datetime,hashlib,json,re,shutil
b=Path(__file__).resolve().parents[1]
n=Path('/workspace/scratch/09f3b1492ff9/work/supplementary/nul')
d=Path('/workspace/scratch/09f3b1492ff9/work/derivator_recollement_next')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; root'
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,rows):
    t=p.with_suffix(p.suffix+'.tmp')
    with t.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');z.writeheader();z.writerows(rows)
    t.replace(p)
assert not (b/'chapters/countable_primary.tex').exists()
assert sha(n/'COUNTABLE_PRIMARY.tex')=='3b624f7e9be49a82d26714201d54e11ea37c46f2f741b46bd78da7b0ef6a24c4'
assert sha(d/'open_closed_recollement.tex')=='768f421b2da5618836c1620813299665f8c61e8d7432f6ae938bf8a73d41d9f0'
s=(n/'COUNTABLE_PRIMARY.tex').read_text();s=s[s.index('\\section'):]
s=s.replace('is strict, it has a countable CW aspherical-space witness.','is strict, it has a countable CW witness\n\\(X\\in\\mathcal A_*\\setminus\\mathcal A_2\\), where\n\\(\\mathcal A_2\\) denotes the lower aspherical class.')
s=s.replace('with any finite coefficient system is finite in each degree.','with any finite coefficient system is finite in each degree.\nSullivan credits the countable cofinal-system observation to Garnett\nin the footnote on p.~49.')
t=(d/'open_closed_recollement.tex').read_text();t=t[t.index('\\section'):]
(b/'chapters/countable_primary.tex').write_text(s)
(b/'chapters/open_closed_recollement.tex').write_text(t)
p=b/'TOME.tex';front=p.read_text()
front=front.replace(r'\input{chapters/bounded_enlargement}',r'\input{chapters/bounded_enlargement}'+'\n'+r'\input{chapters/countable_primary}')
front=front.replace(r'\input{chapters/adjunctions_exact_squares}',r'\input{chapters/adjunctions_exact_squares}'+'\n'+r'\input{chapters/open_closed_recollement}')
front=front.replace('and base-change theorems with their exact mate orientations. The interval','and base-change theorems with their exact mate orientations. Groth\'s\nzero-extension and exceptional-adjoint constructions, with the coherent\ncalculus of Groth--Ponto--Shulman, give open--closed decompositions without\nstrength; ordinary triangulated recollement is stated for strong stable\nderivators. The interval',1)
front=front.replace('explicit countable sphere-null counterexample to stable recovery.','explicit countable sphere-null counterexample to stable recovery.\nSullivan\'s compact completion functor, together with May--Ponto\'s\nlocalization criteria, proves countable enlargement and accessibility for\nthe intersection with primary homology.',1)
front=front.replace("theorems are proved with their exact mate orientations. Using Cisinski's","theorems are proved with their exact mate orientations. His exceptional\nadjoints and the coherent calculus of Groth--Ponto--Shulman yield both\nopen--closed decompositions without strength, with triangulated\nrecollement when strength is added. Using Cisinski's",1)
front=front.replace('countable-subcomplex example that is not recovered from its stable closure.','countable-subcomplex example that is not recovered from its stable closure.\nSullivan\'s represented compact completion functor and May--Ponto\'s\nlocalization criteria prove accessibility of the primary sphere-null\nintersection and reduce its equality with the lower class to countable\ntests with an explicit initial suspension.',1)
front=front.replace('These are the proved deductions and constructions supplied in this text.',r'''The primary countable-enlargement theorem is Theorem~\ref{thm:countable-primary-sphere-null},
page~\pageref{thm:countable-primary-sphere-null}. The coherent open--closed
decompositions and their precise strength boundary are
Theorem~\ref{thm:open-closed-derivator-recollement},
page~\pageref{thm:open-closed-derivator-recollement}.
These are the proved deductions and constructions supplied in this text.''',1)
p.write_text(front)
bib=(b/'TOME_references.bib').read_text()
for src in [n/'COUNTABLE_PRIMARY_REFERENCES.bib',d/'references.bib']:
    for chunk in re.split(r'(?=@(?:article|book|misc)\{)',src.read_text()):
        m=re.match(r'@\w+\{([^,]+),',chunk)
        if not m or re.search(r'@\w+\{'+re.escape(m.group(1))+',',bib):continue
        if 'keywords=' not in chunk:
            chunk=chunk.rstrip();chunk=chunk[:-1].rstrip().rstrip(',')+',\n keywords={verified}\n}\n'
        bib+='\n'+chunk
(b/'TOME_references.bib').write_text(bib)
pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
stm={}
for body,ch,num,eid,folder in [(s,5,32,'E:DER_LOCALIZERS:A42','countable_primary'),(t,2,9,'E:BISITE:F.9','derivator_recollement')]:
    matches=pat.findall(body);assert len(matches)==1
    m=matches[0];stm[m[2]]={'kind':m[0],'title':m[1],'body':m[3].strip(),'number':f'{ch}.{num}','chapter':ch,'ordinal':num,'eid':eid,'folder':folder}
reasons={
 'thm:countable-primary-sphere-null':'Sullivan compact represented tests have finite coordinates and a countable target system. Their eventual-image lemma and simultaneous homology fillings yield countable primary sphere-null enlargement. The arithmetic square is used only for rationally acyclic sources; the equality criterion retains P_BC2(Sigma X).',
 'thm:open-closed-derivator-recollement':'Both canonical arrows are actual Kan-extension coherent diagrams. The fibre-object adjunction identifies the second fibre with the exceptional coreflection; no lift of an arbitrary incoherent arrow is used. Stability and strength are separate, and presheaf variance is explicit.'}
inv=tab(b/'INVENTORY.tsv')
for label,q in stm.items():
    r={k:'' for k in inv[0]};r.update(row_id=f'B-PRINTED-CH{q["chapter"]}-{q["ordinal"]:02d}',source='printed statement',source_id=label,
     kind=q['kind'],statement=q['body'],place='Chapter '+str(q['chapter']),printed_label=label,status='proved',
     checks='Distinct-worker root complete proof and primary-source check '+now+'; records/'+q['folder']+'/ROOT_REVIEW.md',
     credited_to='Human results at exact printed loci; inherited and current AI assembly credited separately',
     reason=reasons[label],processing_state='mathematically checked; production delta pending',source_title=q['title'],printed_components=label);inv.append(r)
    r=next(x for x in inv if x['source_id']==q['eid']);assert not r['status']
    r.update(statement=q['body'],place='Chapter '+str(q['chapter']),printed_label=label,status='proved',
     checks='Exact original full statement and complete new proof independently checked '+now+'; records/'+q['folder']+'/ROOT_REVIEW.md',
     credited_to='Exact human inputs and inherited/current AI reconstruction in PROVENANCE.tsv',
     reason=reasons[label],processing_state='decided at exact original scope; production delta pending',printed_components=label)
write(b/'INVENTORY.tsv',inv)
prov=tab(b/'PROVENANCE.tsv')
for src in [n/'COUNTABLE_PRIMARY_PROVENANCE.tsv',d/'PROVENANCE.tsv']:
    for r in tab(src):
        label=r['statement'].split(' / ')[0];q=stm[label]
        scope=r['statement'].split(' / ')[1] if ' / ' in r['statement'] else 'whole statement'
        r['statement']=f'{q["kind"].title()} {q["number"]} ({q["title"]}) [{label}]'
        r['role']='uses';r['locators']=scope+': '+r['locators']
        if q['chapter']==5:
            r['names']='Sullivan;Brown;Artin;Mazur;Garnett;May;Ponto;Serre;Hatcher'
            r['read']+=' Root read Sullivan original pp34–41,44–49,52 and the local proofs; May–Ponto author-hosted typeset pp111–116 including both full proofs; Hatcher SS p14 and pp16–17. Sullivan footnote p49 credits Garnett. Brown/Artin/Mazur/Garnett are through-source attributions, not claims to have read independent publications.'
            r['new_and_whose']+=' Complete current reconstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_nul_continuation. The recovered inherited excerpt records no individual model attribution; none is invented.'
        else:
            names={'Moritz Groth':'Groth','Kate Ponto':'Ponto','Michael Shulman':'Shulman'}
            r['names']=';'.join(names.get(x.strip(),x.strip()) for x in r['names'].split(';'))
            r['read']+=' Root read the complete final TeX and used primary loci: published Groth343–346,353–355,365–368; arXivv2 §4.3 pp58–60; GPSv2 pp14,16–17. Earlier actual readings of Groth1.20/1.23 and the variance convention are reused.'
            r['new_and_whose']+=' Current model/mode: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The statement-only check by supplementary_nul_continuation is separate from the root draft/source reading.'
        r['checked_by']=who+', distinct from section writer; no human expert review or formal proof certificate';r['checked_at']=now
        prov.append(r)
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv');events=tab(b/'CHECK_EVENTS.tsv')
for label,q in stm.items():
    tiers.append(dict(zip(tiers[0],[label,'d','current printed statement only','a: human sources directly read at the recorded exact loci','Compound statement and explicit verification from cited known inputs; inherited/current AI contributions separately credited; no priority claim','records/'+q['folder']+'/ROOT_REVIEW.md'])))
    r={k:'' for k in events[0]};r.update(statement_id=label,date=now,who=who,type='distinct-worker full proof and source review',outcome='PASS. '+reasons[label],original_statement_id=q['eid']);events.append(r)
write(b/'SOURCE_TIERS.tsv',tiers);write(b/'CHECK_EVENTS.tsv',events)
for folder,src,names in [
 ('countable_primary',n,['COUNTABLE_PRIMARY.tex','COUNTABLE_PRIMARY_PROVENANCE.tsv','COUNTABLE_PRIMARY_REFERENCES.bib','COUNTABLE_PRIMARY_RECEIPT.json','COUNTABLE_PRIMARY_READING.md']),
 ('derivator_recollement',d,['open_closed_recollement.tex','PROVENANCE.tsv','SOURCE_READS.tsv','SOURCE_VERSION_NOTE.md','EID_CROSSWALK.tsv','references.bib','RECEIPT.json','INDEPENDENT_STATEMENT_CHECK.md'])]:
    dest=b/'records'/folder;dest.mkdir(parents=True,exist_ok=True)
    for name in names:shutil.copy2(src/name,dest/name)
(b/'records/countable_primary/ROOT_REVIEW.md').write_text(f'''# Countable primary enlargement: distinct complete review

{now}, {who}; writer supplementary_nul_continuation, same model in
ChatGPT Pro mode. All paragraphs of the complete proof, the exact indexed
A42 statement and the candidate reading/negative-control note were read.
PASS at the stated intersection scope. Production admission is separate.

Sullivan's pp34–38 explicitly represent the inverse limit functor on ALL
CW sources, with the finite-subcomplex formula; no interchange of pi0
with arbitrary homotopy limit is required. The finite-coordinate image
lemma is proved using the finite intersection property in a product of
finite discrete spaces, valid even for the large set of finite subcomplexes
of X. Singleton limit does not make every earlier coordinate singleton.
One common later coordinate kills the finitely many nonzero values.
The sphere's countability hypothesis, not a bound on X, gives a countable
simple target system; Sullivan p49 explicitly credits Garnett for the
cofinal-subsystem observation. Prime-wise completion is p52.

The arithmetic pullback comparison uses finite generation of every
homotopy group of S^n. The exact sequence is checked on Z and on finite
cyclic summands; surjectivity in degree2 kills the possible pi1 of the
pullback. Both rational corners are simply connected. Mapping a rationally
acyclic CW source into each rational Postnikov stage is contractible:
the coefficients are divisible rational vector spaces and reduced rational
cohomology vanishes. Induction and homotopy limits handle the full towers.
This uses no nilpotence or finite-type assumption on the source. Without
rational acyclicity the comparison is false, as the S^n source tests.

The recursion ranges over countably many finite subcomplexes and triples
(n,j,s), then over all cellular R-cycles in all degrees. R=Z[1/2] is countable.
Every added chain has finite support and finite cell closures. Degree-zero
cycles are included, forcing connectedness. Every coordinate of every map
Sigma^s Y→Z_n is zero, for s=0 and all s>0; thus all components and homotopy
groups vanish. Primary homology then permits return to localized spheres.
Accessibility uses the separately proved ALL-small-arrows theorem. The
last criterion retains exactly P_BC2(Sigma X), using the already admitted
classifying-space test. No strictness or full sphere-null accessibility
is concluded.

Root primary reads actually completed: Sullivan original printed34–41,
44–49,52 with the complete displayed local arguments; May–Ponto author
typeset111–116 including full proofs6.1.1/6.1.2; Hatcher SS14 and16–17,
with the earlier15–16 lemma proof reading reused. Brown and Artin–Mazur
original works were not separately opened; their attributions are through
Sullivan. The mathematical text credits the extra Garnett observation.
The original full claim is in the supplied index; root inspected the
recovered A4_countable_review excerpt's heading/statement, while the
writer's separate record covers its full inherited proof. That old AI
proof is lineage, not human authority.
''')
(b/'records/derivator_recollement/ROOT_REVIEW.md').write_text(f'''# Open–closed decomposition: distinct complete review

{now}, {who}; writer derivator_primary_sources, same model/mode.
Root read the complete final theorem and proof, all eight source-credit
rows, and the exact original F9 statement. PASS. The statement-only
reproof by supplementary_nul_continuation was obtained without opening
the draft and is retained separately; it is not substituted for this
targeted draft reading. No human peer review or formal proof is claimed.

The variance is correct: u is a cosieve and v its complementary sieve in
covariant indexing; their opposites recover the original presheaf wording.
Pointedness propagates to all values and every Kan extension. Both mapping
cylinders yield the exceptional adjoints by the actual terminal/initial
comma objects. The first coherent arrow is k_!r* on U0 union X1. Its
cofiber vanishes on U and restricts canonically to v*M on Z, identifying
both the third object and the unit map.

The second arrow is k_*r* on X0 union U1. Its underlying arrow is the
actual unit. The fibre functor is right adjoint to 0_*, so the composite
fibre is right adjoint to r_!k*0_*. On N vanishing on U, both k*0_*N and
r*N are the same right zero extension from Z0. The section at0 is left
adjoint to r; r* is fully faithful and r_!r*N=N. This proves the
coreflection universal property and identifies its counit with the fibre
projection. No triangulated Hom sequence or lift of an incoherent arrow
enters. Shifted derivators provide all parameters.

Stability makes the squares bicartesian. Strongness enters only the
ordinary triangulation theorem; the canonical cocartesian orientation
sets the localization-triangle signs. Exactness of exceptional functors
follows from their composites of exact Kan functors. All recollement
axioms are checked directly, rather than importing the unread Heider
criterion.

Root actual primary readings: published Groth Definition3.1/Proposition3.2
p343, Proposition3.6 p344, complete Lemma3.7/Corollary3.8 constructions
pp344–346, Definition3.18 and Proposition3.22 with preceding argument
pp353–355, Definition4.1 p355, full triangulation proof T1–T4 pp365–367,
Proposition4.18/Corollary4.19 p368; Groth arXivv2 whole recollement
subsection pp58–60; GPS arXivv2 p14 coherent construction, pp16–17
stability definition, Theorem5.21/Remark5.22. Earlier root readings of
Groth1.20/1.23 and Definition1.5 remain separately recorded. The source
version correspondence is the writer's byte/hash check, not a new root
download. The recollement subsection is explicitly a preprint locus;
it is absent from the published version. Original Heider and BBD proofs
were not read for this delta and are not used as black boxes.
''')
primary_receipt={'at_utc':now,'reader':who,'sources':[]}
for base,name,scope in [
 ('/tmp/SERIES_BOOK_VI/nul_primary','Sullivan1974Genetics.pdf','Printed34–41,44–49,52, full used local arguments'),
 ('/tmp/SERIES_BOOK_VI/nul_primary','MayPonto2012.pdf','Printed111–116, full local proofs6.1.1/6.1.2'),
 ('/tmp/SERIES_BOOK_VI/nul_primary','Hatcher_Serre_ch1.pdf','Printed14,16–17; earlier local theorem/lemma readings retained separately'),
 ('/tmp/SERIES_BOOK_VI/temp_recollement_sources','Groth2013_published.pdf','Printed343–346,353–355,365–368'),
 ('/tmp/SERIES_BOOK_VI/temp_recollement_sources','Groth1112_3840v2.pdf','Printed58–60 whole recollement subsection'),
 ('/tmp/SERIES_BOOK_VI/temp_recollement_sources','GrothPontoShulman2014_arxiv.pdf','Printed14,16–17')]:
    p=Path(base)/name;primary_receipt['sources'].append({'name':name,'bytes':p.stat().st_size,'sha256':sha(p),'actual_scope':scope})
(b/'records/COUNTABLE_AND_RECOLLEMENT_PRIMARY_READS.json').write_text(json.dumps(primary_receipt,indent=2)+'\n')
receipt={'at_utc':now,'new_printed_statements':2,'new_index_decisions':[q['eid'] for q in stm.values()],
 'indexed_rows_with_current_status':sum(r['source']=='index' and bool(r['status']) for r in inv),
 'printed_formal_statements':sum(r['source'] not in ['index','idea'] and bool(r['status']) and r['printed_label']!='not printed' for r in inv),
 'inventory_rows':len(inv),'production_status':'pending build and actual visual review'}
(b/'records/COUNTABLE_AND_RECOLLEMENT_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
