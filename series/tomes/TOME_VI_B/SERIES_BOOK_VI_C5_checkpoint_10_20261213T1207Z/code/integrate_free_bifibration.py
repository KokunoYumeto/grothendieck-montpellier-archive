"""Integrate three independently reviewed ordinary-bifibration statements.

This does not decide the unrestricted existence question. It also records the
single Chapter3 review and its primary comparison, pending the next build.
"""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

b = Path(__file__).resolve().parents[1]
w = Path('/workspace/scratch/09f3b1492ff9/work/localizers_next')
c3 = Path('/workspace/scratch/09f3b1492ff9/work/chapter3_review')
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'

def table(p):
    return list(csv.DictReader(p.open(), delimiter='\t'))

def write(p, rows):
    temp = p.with_suffix(p.suffix+'.tmp')
    with temp.open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
        out.writeheader()
        out.writerows(rows)
    temp.replace(p)

def math(t):
    parts = re.split(r'(?<!\\)\$', t)
    assert len(parts) % 2 == 1
    return ''.join(v if i % 2 == 0 else r'\('+v+r'\)' for i,v in enumerate(parts))

assert not (b/'chapters/free_bifibration.tex').exists()
s = math((w/'free_bifibration_section.tex').read_text())
s = s.replace('especially Theorem~1.17, pp.~20--21.', 'especially Theorem~1.17, pp.~20--21, \\cite{ClarkeSchererZeilberger2026}.')
s = s.replace('Proposition~1, published p.~90.', 'Proposition~1, published p.~90, \\cite{Quillen1973}.')
s = s.replace('Corollary~4.33, pp.~367--368.', 'Corollary~4.33, pp.~367--368, \\cite{Hatcher2002}.')
s = s.replace('pp.~40--41: chosen Grothendieck fibrations', 'pp.~40--41, \\cite{BourkeGarner2016}: chosen Grothendieck fibrations')
s = s.replace('[A faithful base change that is not relatively faithful]', '[Faithfulness can fail under faithful base change]')
s = s.replace('finite-base decidability result of Theorem~3.28, p.~59, remains\napplicable', 'finite-base decidability result of Theorem~3.28, p.~59, with the\neffectivity qualifications of Remark~3.29, p.~60, remains applicable')
assert '$' not in s
(b/'chapters/free_bifibration.tex').write_text(s)

p = b/'TOME.tex'
t = p.read_text()
t = t.replace(r'\input{chapters/strict_paths}', r'\input{chapters/strict_paths}'+'\n'+r'\input{chapters/free_bifibration}')
t = t.replace('fibration and its precise obstruction to being an opfibration.', '''fibration and its precise obstruction to being an opfibration.
Clarke--Scherer--Zeilberger's free bifibration gives a second candidate:
we compute its fundamental groupoid and isolate its remaining homology
condition, and give a counterexample to their unrestricted faithful-base-change
assertion in the version studied.''')
t = t.replace('its opfibration property even after the stated Ind completions. Finally,', '''its opfibration property even after the stated Ind completions.
For Clarke--Scherer--Zeilberger's free bifibration, we prove the
fundamental-groupoid comparison and exhibit a failure of relative
faithfulness under faithful base change. Finally,''')
t = t.replace('These are the proved deductions and constructions supplied in this text.', r'''For the ordinary free bifibration, Proposition~\ref{prop:free-bifibration-localization},
page~\pageref{prop:free-bifibration-localization}, gives the localization
and fundamental-groupoid comparison. The failure of relative faithfulness
is Proposition~\ref{prop:free-bifibration-faithful-base-change},
page~\pageref{prop:free-bifibration-faithful-base-change}.
These are the proved deductions and constructions supplied in this text.''')
p.write_text(t)

comparison = r'''
\section{A related endpoint-product construction}
Gambino and Sattler's Propositions~3.4--3.5 and Example~3.6,
p.~3034, in \emph{The Frobenius condition, right properness, and
uniform fibrations} \cite{GambinoSattler2017}, give the endpoint-product
adjunction, its weak factorization system, and the ordinary simplicial
instance. Their Remark~3.8, p.~3035, compares these generators with
Cisinski's naive fibrations by permuting pushout products. Here the
comparison is between generated lifting classes: a permuted cofibration
need not belong to an arbitrarily chosen generating set. The recognition
statements in this chapter retain the additional comparison with the
prescribed localizer and the separate completeness condition in slices.
'''
p = b/'chapters/cisinski_comparisons.tex'
with p.open('a') as f:
    f.write(comparison)

with (b/'TOME_references.bib').open('a') as f:
    f.write((c3/'references.bib').read_text().replace('  eprint =', '  keywords = {verified},\n  eprint ='))
    f.write(r'''
@misc{ClarkeSchererZeilberger2026,
 author={Clarke, Bryce and Scherer, Gabriel and Zeilberger, Noam},
 title={The free bifibration on a functor},
 year={2026}, eprint={2511.07314}, archivePrefix={arXiv},
 url={https://arxiv.org/abs/2511.07314v3},
 note={Version3,15January2026}, keywords={verified},
 annotation={Construction sections1.1--1.9 and AppendixA.1 pp86--89 read; local induction repairs recorded. Theorem1.17 pp20--21, Propositions1.23--1.24 pp22--23, Definition3.18 pp51--52, Theorem3.28/Remark3.29 pp59--60, and Proposition5.4 p74 inspected. This tome disproves the last proposition at its unrestricted stated scope.}
}
@article{BourkeGarner2016,
 author={Bourke, John and Garner, Richard},
 title={Algebraic weak factorisation systems I: Accessible AWFS},
 journal={Journal of Pure and Applied Algebra},
 volume={220}, year={2016}, pages={108--147},
 eprint={1412.6559}, archivePrefix={arXiv},
 url={https://arxiv.org/abs/1412.6559v3}, keywords={verified},
 annotation={Version3 introduction pp2--4 and Example29(ii) pp40--41 read, at the actual preprint pagination; no journal-page substitution.}
}
''')

pat = re.compile(r'\\begin\{(proposition)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', re.S)
statements = {m[2]: {'kind':m[0], 'title':m[1], 'body':m[3].strip()} for m in pat.findall(s)}
assert len(statements) == 3
inv = table(b/'INVENTORY.tsv')
prov = table(b/'PROVENANCE.tsv')
tiers = table(b/'SOURCE_TIERS.tsv')
events = table(b/'CHECK_EVENTS.tsv')
sources = {
 'prop:free-bifibration-localization': (
  'Clarke;Scherer;Zeilberger;Quillen;Hatcher',
  'Clarke–Scherer–Zeilberger, The free bifibration on a functor, arXiv2511.07314v3; Quillen, Higher algebraic K-theory I(1973); Hatcher, Algebraic Topology(2002)',
  'CSZ sections1.1–1.7 pp8–21, Propositions1.23–1.24 pp22–23; Quillen Proposition1 p90 and TheoremB/corollary p97; Hatcher Corollary4.33 pp367–368',
  'Ordinary localization at all chosen lifts, with all four induction cases; fundamental-groupoid comparison and exact homology criterion for this candidate only.'),
 'prop:raw-comma-alternation': (
  'Clarke;Scherer;Zeilberger;Quillen;Bourke;Garner',
  'Clarke–Scherer–Zeilberger, The free bifibration on a functor, arXiv2511.07314v3; Quillen, Higher algebraic K-theory I(1973); Bourke–Garner, Algebraic weak factorisation systems I, arXiv1412.6559v3',
  'CSZ section1.9 p23; Quillen Proposition3 pp92–93; Bourke–Garner introduction pp2–4 and Example29(ii) pp40–41',
  'Homotopy-preserving raw alternation and the explicit no-one-sided-inverse obstruction; not an assertion about the coherent coproduct monad.'),
 'prop:free-bifibration-faithful-base-change': (
  'Clarke;Scherer;Zeilberger',
  'Clarke–Scherer–Zeilberger, The free bifibration on a functor, arXiv2511.07314v3',
  'Theorem1.17 pp20–21 and extended universal property(0.5) p4; the disproved unrestricted Proposition5.4 and its entire proof p74',
  'Counterexample using the faithful monoid inclusion and a nonidentity idempotent of rank4 on64 elements. The final collapse follows directly from the adjoint equivalence over the group base; coherent lift choices do not affect it.')
}
for n,(label,item) in enumerate(statements.items(), 10):
    row = {key:'' for key in inv[0]}
    row.update(row_id=f'B-PRINTED-PATH-{n:02d}', source='printed statement', source_id=label,
               kind=item['kind'], statement=item['body'], place='Chapter 4', printed_label=label,
               status='proved', checks='Root distinct-worker full proof and primary-source check '+now+'; records/free_bifibration/root_review/ROOT_REVIEW.md',
               credited_to='Human construction and methods at provenance loci; current AI derivations credited separately',
               reason=sources[label][3], processing_state='mathematically checked; production pending',
               source_title=item['title'], printed_components=label)
    inv.append(row)
    names,works,locators,delta = sources[label]
    prov.append(dict(zip(prov[0], [f'Proposition 4.{n} ({item["title"]}) [{label}]', 'uses', names, works, locators,
      delta+' Written by GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; alpoge_source_audit; independently reviewed by root. No priority claim. No original unrestricted existence entry admitted.',
      'Root read the complete candidate and nearest construction sections1.1–1.9 and AppendixA.1, exact source propositions, Quillen and Hatcher loci; Bourke–Garner local comparison read. The finite script was separately run on a copy. Exact limits and repairs in ROOT_REVIEW.md.',
      who+', distinct from section writer', now])))
    tiers.append(dict(zip(tiers[0], [label,'d','current printed statement only','a: primary CSZ, Quillen, Hatcher and Bourke–Garner loci as applicable','Proved assembly or explicit counterexample; bounded searches do not establish priority','records/free_bifibration/root_review/ROOT_NEAREST_SEARCH.json'])))
    event = {key:'' for key in events[0]}
    event.update(statement_id=label, date=now, who=who, type='targeted proof check', outcome=delta+' PASS at the printed scope; no general existence promotion.')
    events.append(event)

for label,env,number,title in [('thm:interval-factorization','Theorem','3.1','Interval-horn factorization'), ('prop:two-endpoint-simplicial-interval','Proposition','3.13','The two endpoints and the prescribed localizer')]:
    # Source comparison is not promoted to a new statement of the chapter.
    prov.append(dict(zip(prov[0], [f'{env} {number} ({title}) [{label}]','idea','Gambino;Sattler',
      'Nicola Gambino and Christian Sattler, The Frobenius condition, right properness, and uniform fibrations, JPAA221(2017),3027–3068',
      'Propositions3.4–3.5 and Example3.6 p3034; Remark3.8 and following right-orthogonal calculation p3035',
      'Additional exact comparison at chapter admission; no imported arbitrary-localizer recognition theorem and no new mathematical claim.',
      'Published PDF local arguments read by derivator_primary_sources and root; the later Frobenius theorem is not a new proof input here.',
      'GPT-6 Astra (OpenAI), ChatGPT Pro mode; derivator_primary_sources, distinct reading recorded in chapter-review report',now])))
write(b/'INVENTORY.tsv', inv)
write(b/'PROVENANCE.tsv', prov)
write(b/'SOURCE_TIERS.tsv', tiers)
write(b/'CHECK_EVENTS.tsv', events)

dest = b/'records/intervals/chapter_review'
dest.mkdir(parents=True,exist_ok=True)
for p in c3.iterdir():
    if p.is_file() and p.suffix in {'.md','.json','.tsv','.bib'}:
        shutil.copy2(p,dest/p.name)
dest = b/'records/free_bifibration'
dest.mkdir(parents=True,exist_ok=True)
for name in ['FREE_BIFIBRATION_PROGRESS.md','ALTERNATING_COMMA_BOUNDARY.md','SOURCE_BOUNDARY_CSZ_PROP54.md','CSZ_APPENDIX_A1_REPAIR.md','FREE_BIFIBRATION_RESEARCH_RECEIPT.json','FREE_BIFIBRATION_PROP54_CHECK.json','free_bifibration_section.tex']:
    shutil.copy2(w/name,dest/name)

receipt = {'at_utc':now, 'new_printed_statements':3,
           'printed_total':sum(r['source']!='index' and bool(r['status']) and r['printed_label']!='not printed' for r in inv),
           'index_decisions':sum(r['source']=='index' and bool(r['status']) for r in inv),
           'new_original_eid_decisions':0,
           'source_sha256':hashlib.sha256((w/'free_bifibration_section.tex').read_bytes()).hexdigest(),
           'chapter_sha256':hashlib.sha256((b/'chapters/free_bifibration.tex').read_bytes()).hexdigest(),
           'chapter3_whole_admission':'review complete, next production build pending',
           'unrestricted_strict_bifibration_question':'unresolved',
           'candidate_gate':'Integral reduced homology vanishes in every degree; not proved.'}
(b/'records/FREE_BIFIBRATION_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
