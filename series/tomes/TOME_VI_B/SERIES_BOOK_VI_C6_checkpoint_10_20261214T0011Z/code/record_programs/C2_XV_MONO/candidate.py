"""Produce the monomorphism part of Chapter 40 candidate rows, without touching book files.
Run here, optionally with a merged chapter path or --date. Re-run after assembly.
"""
import argparse
import csv
from datetime import datetime, timezone
from pathlib import Path
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("chapter", nargs="?")
parser.add_argument("--date")
args = parser.parse_args()
base = Path(__file__).resolve().parent
book = base.parent.parent
provenance = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
who = provenance + " (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, mono38"
when = args.date or datetime.now(timezone.utc).isoformat()
audit = "See records/C2_XV_MONO/COMPARISON.md, adjudication.tsv, SOURCE_RECEIPTS.tsv and controls.out."

def read(path):
    with open(path, encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def save(name, rows):
    with open(base / (name + '_candidate.tsv'), 'w', encoding='utf8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def event(label, source, summary, category="targeted proof check"):
    events.append(dict(statement_id=label, date=when, who=who, type=category,
                       outcome=summary, original_statement_id=source))

def statement(label):
    if label in forms:
        return forms[label][3]
    raw = chapter.split(r'\label{'+label+'}',1)[1]
    return re.split(r'\n\\(?:paragraph|subsection|section|hispassage|begin\{(?:theorem|proposition|lemma|corollary|counterexample))',raw)[0].strip()

def exact(label):
    if label not in forms:
        return 'Chapter 40 [' + label + ']'
    n, kind, title, _ = forms[label]
    return f'{kind.title()} 40.{n} ({title}) [{label}]'

def human(key, source, where, idea, role='uses'):
    names, work = humans[source]
    ref = source + ' — ' + work
    credits.append(dict(statement=exact(key), role=role, names=names, sources=ref, locators=where,
                        new_and_whose=idea, read="Read at cited location. "+audit,
                        checked_by=who, checked_at=when))
    methods.append(dict(label=key, precedent=ref, locator=where, method=idea, status='Verified at the cited locus.'))
    event(key, source, where+'. '+idea)

def archive(key, where, idea):
    human(key, 'GrothendieckDerivateursXVwk', 'Montpellier 157-4, XV '+where, idea)

def record(key, idea, credit, test):
    n, kind, title, body = forms[key]
    sources = ' / '.join(m['precedent']+' '+m['locator'] for m in methods if m['label']==key)
    assert sources and body in chapter, key
    printed.append(dict(row_id=f'B-PRINTED-C2-40-{n}', source="printed statement", source_id=key,
                        kind=kind, statement=body, place=f'Chapter 40, 40.{n}', printed_label=key,
                        status="proved", checks=who+', '+when+'. '+audit,
                        credited_to=sources+'. '+provenance+', '+credit+'.',
                        reason=idea, processing_state="Checked at stated scope.",
                        source_title=title, printed_components=key))
    tiers.append(dict(printed_label=key, tier='d', scope=title, human_inputs_access='a. '+sources,
                      basis=idea, search_record=audit))
    methods.append(dict(label=key, precedent=provenance, locator=credit, method=idea,
                        status="Project comparison at stated scope."))
    event(key,key,idea+' '+audit)
    event(key,'C2_XV_MONO/controls.py',test,'computation or formal certificate')

def previous(key, filename, scope):
    event(key, 'C2_XV_MONO/'+filename, scope +
          " Separate worker of this run, same model. No independent certification.", "independent re-proof")

available = [Path(args.chapter)] if args.chapter else sorted((book/"chapters").glob("40*.tex"))
draft = '\n'.join((base/name).read_text() for name in ('mono.tex','readings.tex'))
chapter = available[0].read_text() if available else draft
print("Source", available[0] if available else "worker's assembled proposal")
pattern = r'\\begin\{(theorem|proposition|counterexample|lemma|corollary)\}\[([^\n]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
forms = {key:(n, kind, title, body.strip()) for n,(kind,title,key,body) in enumerate(re.findall(pattern,chapter,re.S),1)}
pending = {r['row_id']:r for r in read(book/'records/C2_production38b/AWAITING.tsv')}
decisions, events, printed, credits, methods, tiers = [], [], [], [], [], []
humans = {
'GrothendieckDerivateursXVwk': ('Grothendieck', 'Alexander Grothendieck, Les Dérivateurs XV'),
'GrothendieckTohokuXV': ('Grothendieck', "Alexander Grothendieck, Sur quelques points d’algèbre homologique"),
'BarrUnionsXV': ('Barr', 'Michael Barr, On categories with effective unions, author version'),
'Stacks05NUXV': ('Baer;The Stacks Project Authors', 'Reinhold Baer, criterion as stated by The Stacks Project, Injectives'),
'Stacks00WJXV': ('The Stacks Project Authors', 'Sites and Sheaves'),
'SGA4IIXV': ('Verdier', 'Jean-Louis Verdier, SGA 4 II'),
'SGA4IAction': ('Grothendieck;Verdier','Alexander Grothendieck and Jean-Louis Verdier, SGA 4 I'),
'RosickyXIII': ('Rosický','Jiří Rosický, Remarks on combinatorial and accessible model categories, arXiv:2006.03251v1'),
'CoxPureXV': ('Cox;Feigert;Kamsma;Mazari-Armida;Rosický', 'Sean Cox, Jonathan Feigert, Mark Kamsma, Marcos Mazari-Armida and Jiří Rosický, Cofibrant generation of pure monomorphisms in presheaf categories, arXiv:2506.20278v3'),
'CKRCellXV': ('Cox;Kamsma;Rosický', 'Sean Cox, Mark Kamsma and Jiří Rosický, Cellular generation revisited, arXiv:2606.11030v1'),
'LRVCellXV': ('Lieberman;Rosický;Vasey', 'Michael Lieberman, Jiří Rosický and Sebastien Vasey, Cellular categories and stable independence, author version of 2 March 2020'),
'Beke2000': ('Beke', 'Tibor Beke, Sheafifiable homotopy model categories, author version of 17 September 2000'),
'Hovey1999': ('Hovey', 'Mark Hovey, Model Categories'),
'Cisinski2006': ('Cisinski', 'Denis-Charles Cisinski, Les préfaisceaux comme modèles des types d’homotopie'),
'HuMakkaiXIII': ('Hu;Makkai','H. Hu and M. Makkai, Accessible embeddings and the solution-set condition'),
'Thomason1980': ('Thomason', 'R. W. Thomason, Cat as a closed model category'),
}
for a in read(base/'adjudication.tsv'):
    n = int(a['number'])
    assert n != 3387
    q = pending[f'B-{n:05d}'].copy()
    key = a['primary']
    body = statement(key)
    names = [key]+[k for k in a['other'].split(',') if k]
    assert body and body in chapter and all(r'\label{'+k+'}' in chapter for k in names), names
    status = {'K':'known, cited', 'P':'proved', 'F':'false as stated, with the counterexample and the corrected statement'}[a['verdict']]
    stamp = 'A. Grothendieck, Montpellier 157-4, '+a['locator']+'. SA32 agent b, 27 November 2026, '+q['source_id'].split(':')[-1]+', '+provenance+'. '
    if n in (2604,3421):
        stamp += 'B27, lines 345–382, and the finite examples in DER XV part b, p. 102. '
    if n in (2603,3382,3384):
        stamp += 'DER XV part b, pp. 83–84, '+provenance+'. Cox, Feigert, Kamsma, Mazari-Armida and Rosický, Theorem 5.1, p. 22, arXiv:2506.20278v3. '
    if n in (2605,2606,3399,3402):
        stamp += 'DER XV parts a and b, '+provenance+'. Beke, Proposition 1.12, pp. 11–12 with the qualification in ce:xvmono-beke, and Example 3.8, p. 24. '
    q.update(statement=body, place='Chapter 40, '+key+', '+a['locator'], printed_label=key,
             status=status, checks=who+', '+when+'. '+audit, credited_to=stamp+'Present check by '+who+'.',
             reason=a['basis'], processing_state='Adjudicated at the printed scope.',
             printed_components='; '.join(names))
    decisions.append(q)
    event(key, q['source_id'], a['locator']+'. '+a['basis'])
    if a['verdict']=='F':
        event(key,q['source_id'],'Refined at '+', '.join(names)+'. '+a['basis'],"refuted, with the refined statement's id")

k = 'ce:xvmono-graph'
archive(k,'pp. 56–57, 66, 76–84, scans 182–183, 192, 202–210, Definition 5.12 and withdrawn 6.1','Historical cofinal recognition is checked for identifying transition squares by countable iteration of witnesses.')
human(k,'SGA4IAction','Definition 9.12 pp. 149–150, (9.22.1) and Corollary 9.24 pp. 175–178','The arrow filtration is pointwise. The graph and span examples verify the bounds directly.')
human(k,'RosickyXIII','Introduction p. 1 and Example 3.7(2) p. 4','A related failure of small generation for order embeddings is recalled in Chapter 36. The graph calculation uses a different class and an explicit right map.','idea')
record(k,'An incoming-edge test yields a retract-closed lifting class. Higher ordinal blocks solve all bounded squares. Opposite directed edges force a section to stay in one small block.','SERIES_BOOK_VI_C2, original graph calculation. Compare the size test in the commentary on XIII p. 7','All 697 eligible squares lift, 72 fail if incoming edges are allowed and 24 fail without a spare rank. The complete graph has zero sections against 45 chain lifts.')
previous(k,'BLIND.md','Derived the graph obstruction by the birth stage of strongly connected components before opening mathematical sources. The explicit right map and historical recognition are further targeted checks.')
k = 'ce:xvmono-length'
human(k,'CKRCellXV','Definitions 2.9, 2.11, 2.13 pp. 7–8, Definitions 5.1–5.2 and Theorem 5.4 pp. 24–25, Corollary 5.5 p. 25, Fact 5.6 p. 26, Lemma 5.16 pp. 29–30 and Proposition 3.6 p. 15','The corollary in version 1 omits the effective-square accessibility used by the cited lemma. Restoring it gives their length bound.')
human(k,'LRVCellXV','Definitions 2.2, 2.4 and Remark 2.5(2), p. 3','Directed cocones in the wide subcategory are tested by taking colimits of stage projections and maps to a constant target.','idea')
record(k,'The incoming-edge class is coherent and continuous. Every effective-square presentation of the empty inclusion into a large complete graph contains an isomorphic copy. This excludes a generating set.','SERIES_BOOK_VI_C2, comparison restricted to the displayed v1 statement','All 6912 triples of induced subgraphs in the three-vertex test pass the coherence calculation. The complete graph has no nonempty proper admissible subgraph.')
event(k,'CKRCellXV','Keep the proof of Theorem 5.4 and the hypotheses of Lemma 5.16. The omission in Corollary 5.5 would contradict ce:xvmono-graph. The corrected statement uses accessibility of the category of effective squares.',"refuted, with the refined statement's id")
k = 'ce:xvmono-amalgams'
archive(k,'pp. 77–78, scans 203–204, Corollary 6.3','Binary amalgamation and pushout are tested separately from composition and lifting.')
record(k,'Forbid both incoming new edges to old vertices and edges between new vertices. An isolated vertex followed by a new outgoing edge violates the composite test.','SERIES_BOOK_VI_C2, BEFORE_XVB.md after the manuscript and before the commentary','The two stages satisfy the edge tests and the composite fails. The initial source has no permitted new edge.')
k = 'ce:xvmono-loopless'
archive(k,'pp. 77–78, scans 203–204, Corollary 6.3','Tests the implication from pushout and composition closure to lifting closure even under filtered recognition.')
record(k,'Disjoint extension by a loopless graph passes the required closure tests. Repeated copies of each vertex force a section of any right map, including a preimage for every loop.','SERIES_BOOK_VI_C2, separate loopless-complement calculation','Across 512 three-vertex fibres four copies detect loops exactly, with one false positive among the 64 loopless fibres when only three copies are used.')
k = 'prop:xvmono-pure'
archive(k,'pp. 66 and 76–84, scans 192 and 202–210','Distinguish the historical recognition test from modern accessibility of a full arrow subcategory.')
human(k,'CoxPureXV','Definition 1.1 p. 3, Definition 2.7 and Remark 2.8 p. 7, Fact 2.9 p. 8, Theorem 5.1 p. 22, Example 5.3(4) and Corollary 5.4 pp. 23–24','The classification by comparability in each coslice implies non-generation for the finite fork. The supplementary checks use the published variance.')
human(k,'Hovey1999','Theorem 2.1.14 and Corollary 2.1.15, pp. 32–33','A set of generators gives a retract of a cell complex with source fixed.')
record(k,'Solve all finite tests together at each stage, then take a continuous countable supremum. Finite split presentations explain closure under pushouts.','DER XV part b, p. 84, lines 214–258, adding a direct check for arbitrary transition squares here','Among 256 subspans with all endpoints, exactly 81 admit a retraction, agreeing with the independent witness count per endpoint pair.')
k = 'lem:xvmono-extension'
archive(k,'pp. 78–80 and 90–93, scans 204–206 and 216–219, Lemmas 6.4 and 7.3','Strict growth of subobjects bounds the ordinal of the construction. When the attaching targets range over a set one can count the newly admitted maps instead.')
record(k,'The remaining arrow to the fixed target stays in the class at a limit by filtered stability. A strict successor must acquire a previously absent map.','Grothendieck’s lemma compared with DER XV part b, p. 93, and SERIES_BOOK_VI_C2 for counting maps','All 175 proper strict extensions from pairs of subsets of a four-element target have the specified pushout size. The small ordinal truncations obstruct further growth exactly at the top.')
k = 'ce:xvmono-large'
archive(k,'pp. 86–87 and 91–93, scans 212–213 and 217–219, Theorem 7.1(1) and Lemma 7.3','The distinction is between a small detecting set and the class-sized reading of the initial hypothesis.')
record(k,'Add a terminal object and one object carrying two labels over each ordinal. Every proper mono admits the specified successor, but the map to the terminal object detects a failure of lifting against an unbounded target.','SERIES_BOOK_VI_C2, resolving the size reservation in DER XV part b, p. 93','The five-ordinal truncation has 371 associative triples and exactly three failed successor choices, all at the last ordinal. The two labels solve every ordinal lifting test.')
k = 'thm:xvmono-generation'
archive(k,'pp. 86–87 and 90–93, scans 212–213 and 216–219, (7.1.1)–(7.1.3)','Take a detecting image and its intersection before adjoining it. Right lifting computes injectivity in each slice.')
human(k,'Stacks05NUXV','Lemma 19.2.6, Tag 05NU, citing Baer Theorem 1','The test on inclusions of ideals precedes the generator test.','idea')
human(k,'GrothendieckTohokuXV','Theorem 1.10.1 and its Lemma 1, pp. 135–137','In the abelian category extend across a preimage in a generator and descend to the sum.','idea')
human(k,'BarrUnionsXV','Definition §2 p. 2, Lemma 3.1 and Proposition 3.2, pp. 3–6','Barr uses regular monos, separate pushout stability and an image before extending over the union.','idea')
human(k,'Beke2000','Proposition 1.12, pp. 11–12','The increasing chain uses a generator image in a fixed target. The equality requires the qualification in ce:xvmono-beke.','idea')
human(k,'Hovey1999','Theorem 2.1.14 and Corollary 2.1.15, pp. 32–33','The classical cocomplete factorization and retract steps are used in the variant thm:xv-iteration.','idea')
record(k,'A detecting image and its intersection realize every needed successor step. Arbitrary pushouts, separately, control the reverse inclusion.','SA32 200143, DER XV part b pp. 87–93 and SERIES_BOOK_VI_C2 for the explicit separation of the two conclusions','The 175 proper subset enlargements are all monic. Attaching the two-point generator before taking its image into a singleton instead gives a nonmonic comparison.')
previous(k,'BLIND.md','The fixed-target chain and the need for both arbitrary pushouts and effective unions were re-derived in a Grothendieck topos. The more general hypotheses and converse were checked after comparison.')
k = 'cor:xvmono-topos'
archive(k,'pp. 87, 100 and 102, scans 213, 226, 228','Images of representing objects detect missing sections.')
human(k,'Cisinski2006','Lemma 1.2.24, Proposition 1.2.27, Corollary 1.2.28 and Remark 1.2.29, pp. 16–18','Presheaf generation by subobjects of quotient representables and the group-action obstruction.')
human(k,'SGA4IIXV','II, Theorems 3.4 and 4.1, Corollary 4.1.1 and Proposition 4.3, pp. 234–238','Associated sheaf exactness and filtered colimits in sheaves.')
human(k,'Stacks00WJXV','Lemma 7.10.15, Tag 00WJ','Sheafification preserves finite limits.')
record(k,'Sheafify the presheaf image and its pushout over the intersection. Bound the chosen domains and the matching family equations simultaneously.','DER XV part b p. 87 and SERIES_BOOK_VI_C2 for the site argument','For 159 maps among 64 pairs of actions of the order-two group, 41 pass both orbit tests and seven surjections fail fixed points.')
previous(k,'BLIND.md','The complete topos filtration, generator-image quotient count and site rank calculation were obtained before reading other mathematical sources.')
k = 'ce:xvmono-beke'
human(k,'Beke2000','Proposition 1.12, author version pp. 11–12','The printed three hypotheses do not entail pushout stability. The corrected generation criterion is thm:xvmono-generation.')
human(k,'BarrUnionsXV','Lemma 3.1(b), p. 4, and Proposition 3.2, pp. 5–6','Distinguishes arbitrary pushouts from unions of subobjects of one object.','idea')
human(k,'LRVCellXV','Definition of a cellular category p. 2, Definition 3.7 p. 12, Corollary 3.9 p. 13','Cellularity includes stability under pushouts in that comparison.')
record(k,'A reflective subcategory of pairs admits pointwise filtered colimits and effective unions. Reflecting a particular pushout collapses two points of the second component.','SERIES_BOOK_VI_C2, BEFORE_XVB.md. The check revises the scope reported by SA32 200142 and 200143','All 505 subobject unions and ten Hom comparisons pass. The inadmissible target with component sizes one and two would receive a cone that does not factor.')
event(k,'Beke2000','Retain separate pushout stability in thm:xvmono-generation. Prior applications prop:xiii-projective and thm:dlc37-realization satisfy this stronger condition, by sheafification or by abelian exactness.',"refuted, with the refined statement's id")
k = 'ce:xvmono-cat'
archive(k,'pp. 90–91 and 102, scans 216–217 and 228','The two obstructions are logically different. The groupoid completion creates a cancellation, whereas a union introduces two formal paths.')
human(k,'Thomason1980','Theorem 4.9 and Lemma 4.10 p. 321, Proposition 5.7 pp. 323–324','The model structure has a smaller class of cofibrations. Its cofibrant categories are posets.')
record(k,'Finite categories and one-object categories independently witness each failure. In the latter union the group on three letters distinguishes the two products.','SA32 B27, lines 345–382 of the final agent b check, 27 November 2026, and DER XV part b, p. 102. The full-subcategory variant is recorded in BLIND.md','Both powers give identity, the two products are (13) and (23). All 15 nonidentity idempotents among 14 small monoid tables fail invertibility. The two paths in the diamond agree in the poset only.')
previous(k,'BLIND.md','The one-object idempotent collapse and the full-subcategory diamond were independently obtained. The other two supplied arguments received targeted checks.')
k = 'thm:xvmono-weak'
archive(k,'pp. 76, 80–82, 88–89 and 94–97, scans 202, 206–208, 214–215 and 220–223','Add the bounded intersection assumption. Use (7.1.4)(b) to cancel the pushout arrow out of the given weak mono.')
human(k,'Cisinski2006','Lemma 1.2.24(b),(d), pp. 16–17','The presheaf version has a bounded enlargement test.')
human(k,'Beke2000','Example 3.8, p. 24','Pushout stability and cancellation have the required direction. Fixed-rank recognition supplies the bounded intersections here.')
record(k,'Cofinal recognition supplies a weak intersection. Its pushout and the residual inclusion are both weak by distinct hypotheses.','SA32 200144, DER XV part b p. 96, and SERIES_BOOK_VI_C2 for the distinction between recognition and the separate solution-set method','The marked subset test passes in 1501 instances. The incoming-edge class shows what can fail if cancellation is omitted.')
event(k,'E:SA32:B-200144','The source note suggests that a solution set must still be imposed. At the historical fixed rank the cofinal test directly supplies the small arrows. No separate solution set is imposed in thm:xvmono-weak.')
k = 'prop:xvmono-interleave'
human(k,'GrothendieckDerivateursXVwk','Montpellier 157-4, XV pp. 56–57 and 94–96, scans 182–183 and 220–222','Use the zigzag method of Lemma 5.7 with weak solutions and image intersections, now at a regular ordinal.','idea')
human(k,'Beke2000','Definition 1.14 and Proposition 1.15 p. 12, Example 3.8 p. 24','An accessibly embedded accessible class provides solution sets. The application uses image intersections for cellular generation.')
human(k,'HuMakkaiXIII','Theorem 2.1 p. 101 and 2.2 p. 106','The solution set condition characterizes accessibility under the stated embedding hypothesis.')
record(k,'The two interleaved systems have the same colimit. The uniform set of possible endpoints is built recursively from the solution sets. No intermediate limit needs to be a weak arrow.','SERIES_BOOK_VI_C2, ADDENDUM.md','A nonmonic intermediate solution yields 1935 valid image comparisons, of which 434 require enlargement. None fails the recovered intersection test.')
previous(k,'ADDENDUM.md','Re-derived from the four input titles before consulting mathematical proofs, including the uniformity argument at limit stages.')
k = 'cor:xvmono-model'
archive(k,'pp. 36, 89 and 97–98, scans 162, 215 and 223–224, Corollaries 4 and 7.2','Use both closed systems. A lifting argument identifies weak fibrations with the right maps against all monos.')
event(k,'XVb-B025','The right class is closed under pullback by pairing each lift with the given map to the new base. The universal weak conclusion at scan 215 follows under the inclusion of the right class in W.')
record(k,'Factor a weak fibration via a mono and a right map. Cancel in the weak class and retract. The compatibility TF contained in W is essential.','SA32 200769 and DER XV part b p. 98','A two-point surjection is right against the all-mono generators in sets but is not an isomorphism.')
k = 'ce:xvmono-catintersection'
archive(k,'p. 85, scan 211','Question on the intersection of a small lifting class with an L-accessible class, especially in small categories.')
record(k,'The pointed test on automorphisms fails after duplicating an object with nontrivial automorphisms. In the second test the maximal subgroupoid changes upon forcing a one-sided inverse to be two-sided.','SERIES_BOOK_VI_C2, two categorical tests. The object-injection generators occur in thm:po35-model','The pointed counts are one and one before pushout, then two and three. All 1023 words of length below ten act as their reduced bicyclic forms.')
archive('par:xvmono-gamma','pp. 81–84, scans 207–210','A colimit of comparison arrows can be invertible although no component is. The fixed target exceeds the bound.')
archive('par:xvmono-readings','pp. 8, 10–12, 36, 46–48, 51, 76–98, scans 134, 136–138, 162, 172–174, 177, 202–224','References checked by type and content, keeping Proposition 5.3 and formula (5.3) separate.')
human('par:xvmono-ckr','CKRCellXV','Definitions 3.1 and 5.1–5.2, Theorems 3.2 and 5.4, Remark 3.3(2), pp. 11–12 and 24–25, Proposition 5.13 and Remark 5.14 pp. 27–29','The square criterion controls both transition and coprojection comparisons. The authors correct the earlier limit-stage argument.')
human('par:xvmono-ckr','LRVCellXV','Definitions 2.2 and 2.4 p. 3, Theorem 3.1 p. 7','Cellular squares and the accessibility of the wide subcategory are central in the earlier approach.')
humans['Beke2000'] = ('Smith;Beke', 'Jeffrey H. Smith, recognition theorem with proof recorded by Tibor Beke, author version of 17 September 2000')
human('par:xvmono-intersection','Beke2000','Theorem 1.7 and Lemmas 1.8–1.9, pp. 8–10','Solution squares only at the small generating set and cancellation against the right factor give the positive model recognition criterion.')
event('par:xvmono-gamma','C2_XV_MONO/controls.py','81 bounded subarrows of a four-point bijection enlarge to a bijection by taking full inverse images.','computation or formal certificate')
event('par:xvmono-intersection','C2_XV_MONO/controls.py','The two separate edge inclusions have no path of length two and the pushout has one. The separate Cat accessibility question is outside this worker decision.','computation or formal certificate')
event('par:xvmono-scope','Beke2000','Proposition 1.15 is on p. 12 of the 17 September 2000 author PDF. The recognition argument of thm:po35-model persists with the adjusted page reference.')
assert len(printed)==len([x for x in forms if ':xvmono-' in x])
assert len(decisions)==len(set(q['row_id'] for q in decisions))==33
for filename, rows in [('ADJUDICATIONS',decisions),('INVENTORY',decisions),('PRINTED',printed),
                       ('CHECK_EVENTS',events),('METHOD_CREDITS',methods),('PROVENANCE',credits),
                       ('SOURCE_TIERS',tiers)]:
    save(filename,rows)
print(len(decisions),'input rows',len(printed),'printed',len(events),'events',len(credits),'human credits',len(methods),'method credits')
