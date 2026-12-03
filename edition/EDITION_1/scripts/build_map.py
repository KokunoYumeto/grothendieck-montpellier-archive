#!/usr/bin/env python3
"""Build the editorial map and audit it against the supplied archive inventory.

Inputs are read from --source-dir; no attached source is copied into the output.
The adjacent map_*.tsv files contain this run's editorial decisions.
The aggregate ``all`` row is inventory only when a cote has explicit ranges.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from map_report import write_reports

FIELDS = ['cote','scans','book','chapter','position','title_fr','title_en',
          'archive_title','years','why','changed']
MOVES = {
 '44': ('II','II.5','The working programme and dated Serre letter concern the standard-conjecture/Lefschetz programme; the archive title is too narrow.', 'map/PROGRAM_WARGAME_ROUND2_20261112.md:251; notes/math_notes/K44-01__K44-01_mathnotes.md:5-27'),
 '54': ('II','II.1','The described text constructs the de Rham universal extension and Cartier-duality comparisons, not merely a Weil-conjecture calculation.', 'map/PROGRAM_WARGAME_ROUND2_20261112.md:250,400; notes/math_notes/K54-01__K54-01_mathnotes.md:5-11'),
 '123': ('I','I.VII','Kostant, Steinberg, conjugacy and homogeneous-space notes belong with reductive groups; their old fundamental-group placement followed the archive label.', 'notes/math_notes/K123-01__K123-01_mathnotes.md:7-27; notes/math_notes/K123-02__K123-02_mathnotes.md:5-21'),
 '132': ('III','III.1','The authorial sheets describe fundamental groupoids of surfaces, tubes, and topological extension problems; the appended Ladegaillerie print is not an authorial mathematical unit.', 'notes/math_notes/K132-01__K132-01_mathnotes.md:7-23; notes/math_notes/K132-02__K132-02_mathnotes.md:3-39'),
 '149': ('III','III.8','A long, internally organized anabelian dossier on faithfulness, full faithfulness, sections, and higher-dimensional variants needs its own chapter after the Esquisse/Long-March dossier.', 'map/PROGRAM_WARGAME_ROUND2_20261112.md:113; pages/fr/149/149_scan003.tex; pages/fr/149/149_scan041.tex; pages/fr/149/149_scan053.tex; pages/fr/149/149_scan105.tex'),
 '161-3': ('VI','VI.1','Technical constructions of products of topoi, bifaisceaux and universal properties do not constitute an introductory presentation.', 'notes/math_notes/K161-3-01__K161-3-01_mathnotes.md:5-21'),
 '161-4': ('I','I.VI','The text treats faithfully flat descent of affines, schemes and morphisms; place it with descent rather than in a beginner front door.', 'notes/math_notes/K161-4-01__K161-4-01_mathnotes.md:5-23'),
}

def read_table(path, delimiter='\t', quoting=csv.QUOTE_MINIMAL):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=delimiter, quoting=quoting))

def write_table(path, rows, fields, delimiter=','):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as f:
        writer=csv.DictWriter(f, fieldnames=fields, delimiter=delimiter)
        writer.writeheader(); writer.writerows(rows)

def key(cote):
    return tuple(int(p) for p in cote.split('-'))

def chapter_of(old):
    return old['chapter'].split()[0]

def book_of(chapter):
    return chapter.split('.')[0]

def position_key(value):
    # Original reading_position carries the numerical within-chapter rank.
    return int(value.rsplit('.',1)[-1])

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source-dir', type=Path, required=True)
    ap.add_argument('--output-dir', type=Path, default=Path(__file__).resolve().parents[1])
    args=ap.parse_args(); src=args.source_dir.resolve(); out=args.output_dir.resolve()
    config=Path(__file__).resolve().parent
    # COTES is literal-tab text, not RFC-style quoted TSV: opening quotes in
    # catalogue titles (51, 115, 140-1) must survive as part of the title.
    cotes=read_table(src/'records/COTES.tsv', quoting=csv.QUOTE_NONE)
    pages=read_table(src/'records/PAGES.tsv')
    original=read_table(src/'map/PLACEMENT_EVERYTHING.csv', ',')
    titles=read_table(config/'map_titles.tsv')
    names=read_table(config/'map_names.tsv')
    flags=read_table(config/'map_text_flags.tsv')
    units=[]
    for path in sorted(config.glob('map_units*.tsv')):
        units.extend(read_table(path))
    old_by={r['cote']:r for r in original}
    cot_by={r['cote']:r for r in cotes}
    catalogue={str(r['cote']):r for r in json.loads((src/'map/MANIFEST.json').read_text())}
    assert all(cot_by[c]['archive_title']==catalogue[c]['title'] for c in cot_by), 'catalogue title mismatch'
    ttl_by={r['cote']:r for r in titles}
    assert len(cot_by)==len(cotes)==178
    assert set(ttl_by)==set(cot_by), ('title inventory mismatch',set(ttl_by)^set(cot_by))
    known_chapters={r['key']:r for r in names if r['kind']=='chapter'}
    known_books={r['key']:r for r in names if r['kind']=='book'}
    assert len(known_books)==8
    assert len({r['key'] for r in names})==len(names), 'duplicate name key'
    assert len(set(int(r['order']) for r in known_books.values()))==len(known_books)
    for book in known_books:
        order=[int(r['order']) for r in known_chapters.values() if r['book']==book]
        assert len(set(order))==len(order), ('duplicate chapter order',book)
    original_lines={r['cote']:i+2 for i,r in enumerate(original)}
    cote_lines={r['cote']:i+2 for i,r in enumerate(cotes)}
    indexed_notes=defaultdict(list)
    for i,r in enumerate(read_table(src/'notes/NOTES_INDEX.tsv')):
        for cote in re.findall(r'(?<![\d-])\d+(?:-\d+)?(?![\d-])',r['cotes']):
            if cote in cot_by and r['file'].startswith('notes/math_notes/'):
                indexed_notes[cote].append((r['file'],i+2))
    draft_by=defaultdict(list)
    for i,r in enumerate(read_table(src/'map/UNITS_DRAFT_20261118.tsv')):
        draft_by[r['cote']].append((r,i+2))
    units_by=defaultdict(list)
    for r in units:
        assert r['cote'] in cot_by, r
        assert int(r['start'])<=int(r['end']), r
        assert known_chapters[r['chapter']]['book']==r['book'], r
        units_by[r['cote']].append(r)
    for cote, rr in units_by.items():
        rr.sort(key=lambda r:int(r['start']))
        assert int(rr[0]['start'])==2, ('first scan not allocated',cote)
        assert int(rr[-1]['end'])==int(cot_by[cote]['pages_online'])+1, ('catalogue extent',cote)
        for a,b in zip(rr,rr[1:]):
            assert int(a['end'])<int(b['start']),('range overlap',cote,a,b)
            assert int(a['end'])+1==int(b['start']),('unaccounted scan interval',cote,a,b)
    rows=[]
    for cote in sorted(cot_by,key=key):
        c=cot_by[cote]; old=old_by[cote]; oldchapter=chapter_of(old)
        chapter=oldchapter; book=book_of(chapter)
        refs=f"records/COTES.tsv:{cote_lines[cote]}; map/PLACEMENT_EVERYTHING.csv:{original_lines[cote]}"
        basewhy='Retain the inherited programme placement.'
        if draft_by[cote]:
            first=draft_by[cote][0][1]; last=draft_by[cote][-1][1]
            basewhy+=' The indexed content descriptions supply the local topic inventory; their overlapping argumentative subdivisions are not automatically separate works.'
            refs+=f'; map/UNITS_DRAFT_20261118.tsv:{first}-{last}'
        elif indexed_notes[cote]:
            basewhy+=' Content notes are indexed; no supported relocation has been established in this editorial pass.'
            refs+=f"; notes/NOTES_INDEX.tsv:{indexed_notes[cote][0][1]}"
        else:
            basewhy+=' No supplied page or indexed mathematical content description establishes a different placement; the archive title alone is not evidence for a move.'
        changed='no'
        if cote in MOVES:
            book,chapter,basewhy,evidence=MOVES[cote]
            refs+='; '+evidence
            changed=f'Whole-cote placement {oldchapter} -> {chapter}.'
        if cote.startswith('140-') or cote.startswith('157-'):
            basewhy+=' Keep the existing independent edition: the programme book supplies a pointer and does not reset this text.'
            refs+='; map/EXISTING_EDITIONS_CHECK_20261112.md'
        if cote in units_by:
            basewhy+=f' Inventory aggregate only: use the {len(units_by[cote])} explicit, nonoverlapping scan-range rows below for selection; never set this all row as an additional text.'
            split=f'Divided into {len(units_by[cote])} scan-range inventory rows; same-title continuations may be coalesced.'
            changed=split if changed=='no' else changed+' '+split
        common={'cote':cote,'archive_title':c['archive_title']}
        row={**common,'scans':'all','book':book,'chapter':chapter,'position':'',
             'title_fr':ttl_by[cote]['title_fr'],'title_en':ttl_by[cote]['title_en'],
             'years':c['years'],'why':basewhy+' Evidence: '+refs,'changed':changed,
             '_rank':position_key(old['reading_position']),'_scan':-1}
        rows.append(row)
        for u in units_by.get(cote, []):
            span=u['start'] if u['start']==u['end'] else u['start']+'-'+u['end']
            change='New text/range row.'
            if u['chapter']!=oldchapter: change+=f" Placement {oldchapter} -> {u['chapter']}."
            rows.append({**common,'scans':span,'book':u['book'],'chapter':u['chapter'],
              'position':'','title_fr':u['title_fr'],'title_en':u['title_en'],
              'years':u['years'] or c['years'],
              'why':u['reason']+' Evidence: '+u['evidence']+'; '+f'records/COTES.tsv:{cote_lines[cote]}',
              'changed':change,'_rank':position_key(old['reading_position']),
              '_scan':int(u['start'])})
    bookorder={k:int(r['order']) for k,r in known_books.items()}
    chapterorder={k:int(r['order']) for k,r in known_chapters.items()}
    rows.sort(key=lambda r:(bookorder[r['book']],chapterorder[r['chapter']],
              r['_rank'],key(r['cote']),r['_scan']))
    ranks=Counter()
    for r in rows:
        ranks[r['chapter']]+=1; r['position']=str(ranks[r['chapter']])
        r.pop('_rank');r.pop('_scan')
    assert Counter(r['cote'] for r in rows if r['scans']=='all')==Counter({c:1 for c in cot_by})
    for r in rows:
        assert known_chapters[r['chapter']]['book']==r['book']
    row_keys={(r['cote'],r['scans']) for r in rows}
    assert len(row_keys)==len(rows), 'duplicate map key'
    assert len({(f['cote'],f['scans']) for f in flags})==len(flags), 'duplicate pointer flag'
    for f in flags:
        assert (f['cote'],f['scans']) in row_keys, ('unmatched pointer flag',f)
        assert f['policy'] in {'external_pointer','independent_edition'}, f
    evidence_uses=defaultdict(set)
    for r in rows:
        for ref in r['why'].split('Evidence: ',1)[1].split(';'):
            evidence_uses[ref.strip()].add(r['cote']+'/'+r['scans'])
    for f in flags:
        for ref in f['evidence'].split(';'):
            evidence_uses[ref.strip()].add(f['cote']+'/'+f['scans']+' [pointer]')
    evidence_check=[]
    for ref,uses in sorted(evidence_uses.items()):
        match=re.fullmatch(r'((?:notes|map|pages|records)/[^: ]+)(?::([\d,\-–]+))?',ref)
        assert match, ('unparsed evidence reference',ref)
        path=src/match[1]
        assert path.is_file(), ('missing evidence file',ref)
        loc=match[2] or ''
        if loc:
            endpoints=list(map(int,re.findall(r'\d+',loc)))
            assert min(endpoints)>=1 and max(endpoints)<=len(path.read_text().splitlines()), ('evidence line outside file',ref)
        evidence_check.append({'file':match[1],'lines':loc,'status':'PASS: file and line endpoints exist',
                               'referenced_by':'; '.join(sorted(uses)),
                               'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    coverage=[]; selection_count=Counter()
    for p in pages:
        cote=p['cote']; scan=int(p['scan'])
        candidates=units_by.get(cote)
        hits=([u for u in candidates if int(u['start'])<=scan<=int(u['end'])]
              if candidates else [next(r for r in rows if r['cote']==cote and r['scans']=='all')])
        assert len(hits)==1,('missing/duplicate page allocation',p['page'],hits)
        h=hits[0]; selection_count[h['book']]+=1
        coverage.append({'page':p['page'],'cote':cote,'scan':p['scan'],'book':h['book'],
                         'chapter':h['chapter'],'range':str(h['start'])+'-'+str(h['end']) if candidates else 'all'})
    write_table(out/'MAP.csv',rows,FIELDS)
    write_table(out/'NAMES.csv',names,['kind','key','book','order','title_fr','title_en'])
    write_table(out/'reports/MAP_PAGE_COVERAGE.tsv',coverage,['page','cote','scan','book','chapter','range'],'\t')
    write_table(out/'reports/MAP_TEXT_FLAGS.tsv',flags,['cote','scans','policy','reason_fr','reason_en','evidence'],'\t')
    write_table(out/'reports/MAP_EVIDENCE_CHECK.tsv',evidence_check,['file','lines','status','referenced_by','sha256'],'\t')
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    report={'inventory_cotes':len(cotes),'aggregate_rows':len(cotes),'map_rows':len(rows),
            'range_rows':len(units),'split_cotes':len(units_by),'books':len(known_books),
            'chapters':len(known_chapters),'source_pages':len(pages),
            'pages_allocated_exactly_once':len(coverage),'page_inventory_by_book':dict(selection_count),
            'original_map_rows_without_catalogue_cote':sorted(set(old_by)-set(cot_by),key=key),
            'range_overlap_errors':0,'uncovered_provided_pages':0,
            'catalogue_extent_partitions_checked':len(units_by),
            'archive_titles_identical_to_manifest':len(cotes),
            'pointer_flags':len(flags),'evidence_references_checked':len(evidence_check),
            'scope':'Editorial inventory and scan allocation only; no mathematical theorem has been verified.',
            'source_sha256':{str(p.relative_to(src)):sha(p) for p in [src/'records/COTES.tsv',src/'records/PAGES.tsv',src/'map/PLACEMENT_EVERYTHING.csv']},
            'output_sha256':{p.name:sha(p) for p in [out/'MAP.csv',out/'NAMES.csv',out/'reports/MAP_TEXT_FLAGS.tsv']}}
    (out/'reports').mkdir(exist_ok=True)
    (out/'reports/MAP_VALIDATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    write_reports(out,rows=rows,names=names,original=original,cotes=cotes,units=units,
                  flags=flags,report=report,moves=MOVES)
    events=[{'statement_id':'MAP-INVENTORY-178','date':dt.date.today().isoformat(),'who':'GPT-6 Astra; effort inherited; ARCHIVE_EDITION_1 map run','type':'computation or formal certificate','outcome':'PASS: exactly one all row for each of the 178 COTES records; unlisted old cote 110 excluded. Evidence: scripts/build_map.py and reports/MAP_VALIDATION.json.'},
            {'statement_id':'MAP-PAGE-PARTITION','date':dt.date.today().isoformat(),'who':'GPT-6 Astra; effort inherited; ARCHIVE_EDITION_1 map run','type':'computation or formal certificate','outcome':f'PASS: all {len(coverage)} supplied source page records map exactly once; explicit child ranges have no overlap or intervening holes. Foreign sheets remain inventoried and are separately excluded by the book builder. Evidence: reports/MAP_PAGE_COVERAGE.tsv.'},
            {'statement_id':'MAP-NAMES-KEYS','date':dt.date.today().isoformat(),'who':'GPT-6 Astra; effort inherited; ARCHIVE_EDITION_1 map run','type':'computation or formal certificate','outcome':f'PASS: all MAP book/chapter references resolve to the 8 books and {len(known_chapters)} chapters in NAMES.csv.'},
            {'statement_id':'MAP-EVIDENCE-LOCATORS','date':dt.date.today().isoformat(),'who':'GPT-6 Astra; effort inherited; ARCHIVE_EDITION_1 map run','type':'computation or formal certificate','outcome':f'PASS: {len(evidence_check)} source references have existing files and valid line endpoints; this is a locator check, not a proof of the editorial interpretation. All 178 archive titles equal MANIFEST exactly; all {len(flags)} pointer flags match an exact MAP row. Evidence: reports/MAP_EVIDENCE_CHECK.tsv and MAP_VALIDATION.json.'},
            {'statement_id':'MATHEMATICAL-STATEMENTS','date':dt.date.today().isoformat(),'who':'GPT-6 Astra; effort inherited; ARCHIVE_EDITION_1 map run','type':'none','outcome':'none: editorial reading of source descriptions and placement is not a targeted proof check, independent re-proof, or mathematical verification.'}]
    write_table(out/'reports/map_check_events.tsv',events,['statement_id','date','who','type','outcome'],'\t')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
