#!/usr/bin/env python3
"""Bind the twelve canonical Picard papers; no provenance or math approval.

Raw statement bodies remain in the existing work cache. This output records
identities, line locators, hashes, inherited relationships, and reading limits.
"""
from pathlib import Path
from datetime import datetime, timezone
import collections
import csv
import hashlib
import json
import os
import re

ROOT = Path(__file__).resolve().parents[3]
B = ROOT / 'SERIES_BOOK_I/TOME_I_B'
INPUT = ROOT / 'inputs/TOME_I_B'
FAMILY = INPUT / 'volumes/VOL_III_C_PICARD'
WORK = ROOT / 'work/tome_b_picard_provenance'
PREFIX = 'HUMAN_PICARD_01'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def table(path):
    with path.open(newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def exclusive(path, value):
    data = (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(fd, 'wb') as handle:
        handle.write(data)
    return sha(data)


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    (B / 'records').mkdir(parents=True, exist_ok=True)
    cache_path = ROOT / 'work/input_registration_cache_B/PAPER_STATEMENTS.jsonl'
    cached = [json.loads(line) for line in cache_path.read_text().splitlines()]
    crosswalk = table(FAMILY / 'CROSSWALK.tsv')
    expected = {'paper_02':26, 'paper_03':60, 'paper_04':96, 'paper_05a':18,
                'paper_05b':11, 'paper_06':21, 'paper_07':17, 'paper_08':13,
                'paper_09':31, 'paper_10':13, 'paper_11':24, 'paper_12':19}
    assert dict(collections.Counter(row['paper'] for row in crosswalk)) == expected
    files = {}

    def file(path):
        if path not in files:
            raw = path.read_bytes()
            files[path] = {'raw':raw, 'text':raw.decode(), 'hash':sha(raw)}
        return files[path]

    def closure(path, seen=None):
        seen = set() if seen is None else seen
        if path in seen:
            return seen
        seen.add(path)
        text = file(path)['text']
        for name in re.findall(r'\\(?:input|include)\{([^}]+)\}', text):
            if '\\' in name:
                continue
            child = path.parent / (name if name.endswith('.tex') else name + '.tex')
            if child.is_file():
                closure(child, seen)
        return seen

    papers = []
    entries = []
    selected = {'paper_05a', 'paper_05b', 'paper_10'}
    for paper, expected_count in expected.items():
        if paper == 'paper_05a':
            main_path = FAMILY / 'papers/paper_05/torsors/VOL_III_C_PICARD_papers_05a_torsors.tex'
        elif paper == 'paper_05b':
            main_path = FAMILY / 'papers/paper_05/extensions/VOL_III_C_PICARD_papers_05b_extensions.tex'
        else:
            main_path = FAMILY / 'papers' / paper / ('VOL_III_C_PICARD_papers_' + paper[-2:] + '.tex')
        sources = closure(main_path)
        paths = {str(path.relative_to(INPUT)) for path in sources}
        rows = [row for row in crosswalk if row['paper'] == paper]
        labels = []
        for row in rows:
            matches = [x for x in cached if x['label'] == row['paper_label'] and paths.intersection(x['source_paths'])]
            assert len(matches) == 1, (paper, row['paper_label'], len(matches))
            item = matches[0]
            assert sha(item['raw_statement'].encode()) == item['statement_sha256']
            local = [INPUT/path for path in item['source_paths'] if path in paths]
            assert local
            locators = []
            for path in local:
                info = file(path)
                assert info['hash'] == item['whole_file_sha256']
                text_lines = info['text'].splitlines()
                extracted = '\n'.join(text_lines[item['line_start']-1:item['line_end']]).strip()
                assert extracted == item['raw_statement']
                locators.append(str(path.relative_to(ROOT)) + ':' + str(item['line_start']) + '-' + str(item['line_end']))
            labels.append(item['label'])
            entries.append({'paper':paper, 'exact_paper_row_ids':item['row_ids'], 'label':item['label'],
                            'environment':item['environment'], 'title':item.get('title',''),
                            'source_locators':locators, 'statement_sha256':item['statement_sha256'],
                            'whole_file_sha256':item['whole_file_sha256'],
                            'byte_identical_source_paths':item['source_paths'],
                            'historical_crosswalk':row,
                            'crosswalk_is_current_identity_or_approval':False,
                            'selected_for_first_detailed_pass':paper in selected,
                            'human_provenance_state':'awaiting bounded primary-source comparison',
                            'mathematical_status':'no new verdict; historical claims retained as evidence only',
                            'independent_reconstruction_claim':False})
        assert len(labels) == expected_count
        text = file(main_path)['text']
        credit_windows=[]
        for match in re.finditer(r'\\(?:section|subsection)\*?\{(?:Method[^}]*|Questions and verification|Scope and verification)[^}]*\}',text):
            stop = text.find('\\begin{thebibliography}', match.start())
            if stop < 0:
                stop = len(text)
            body=text[match.start():stop]
            credit_windows.append({'line_start':text[:match.start()].count('\n')+1,
                                   'line_end':text[:stop].count('\n')+1,
                                   'sha256':sha(body.encode()),
                                   'role':'Inherited AI methods/check limits; not current validation'})
        papers.append({'paper':paper,'main_file':str(main_path.relative_to(ROOT)),
                       'whole_file_sha256':file(main_path)['hash'],'canonical_label_count':expected_count,
                       'compilation_source_files':[{'path':str(path.relative_to(ROOT)),'sha256':file(path)['hash']} for path in sorted(sources)],
                       'labels':labels,'method_credit_windows':credit_windows,
                       'own_reading_limit':'Abstract read as a statement of claimed scope; full theorem/proof reading only where separately logged in the later selected-scope packet.',
                       'source_version':'supplied canonical paper; historical workbench copies retained by exact whole-file identity only'})
    assert len(entries) == 349 and len(papers) == 12
    earlier = table(FAMILY/'OUR_EARLIER_WORK.tsv')
    events = table(FAMILY/'CHECK_EVENTS.tsv')
    referenced_ids = {v.strip() for row in crosswalk if row['paper'] in selected for v in row['check'].split(';') if v.strip()}
    selected_events = [event for event in events if event['event_id'] in referenced_ids]
    event_ids = {event['event_id'] for event in selected_events}
    extra_documents = []
    for pointer in sorted(referenced_ids-event_ids):
        path = FAMILY/pointer
        assert path.is_file(), ('Unresolved historical check pointer', pointer)
        extra_documents.append({'path':str(path.relative_to(ROOT)), 'sha256':sha(path.read_bytes()),
                                'scope':'Historical review pointer; no new whole-document reading claimed by extraction'})
    historical = {'packet':PREFIX, 'classification':'inherited metadata only; no rerun and no exposure upgrade',
                  'selected_papers':sorted(selected),'canonical_crosswalk_rows':[r for r in crosswalk if r['paper'] in selected],
                  'earlier_work_rows':[r for r in earlier if r['paper'] in selected],
                  'check_events':selected_events,
                  'additional_check_documents':extra_documents,
                  'check_event_source_sha256':sha((FAMILY/'CHECK_EVENTS.tsv').read_bytes())}
    obj={'packet':PREFIX,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
         'reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B; /root/deligne_sa12_check_register',
         'kind':'complete mechanical scope inventory; not a whole-family proof or provenance review',
         'source_family':'volumes/VOL_III_C_PICARD','papers':papers,'entries':entries,
         'counts':{'papers':12,'canonical_statements':349,'selected_statements':42,'linked_selected_historical_events':len(selected_events)},
         'input_sha256':{str(path.relative_to(ROOT)):sha(path.read_bytes()) for path in [cache_path,FAMILY/'PLAN.md',FAMILY/'CROSSWALK.tsv',FAMILY/'OUR_EARLIER_WORK.tsv',FAMILY/'LITERATURE.tsv',FAMILY/'CHECK_EVENTS.tsv']},
         'scope_boundaries':['Plan and all twelve abstracts read as inherited claims, not validation.',
                             'Initial target reading began with papers05a/05b/10. Exact further read windows belong to the detailed packet.',
                             'Relations in historical crosswalks are not merged into new exact IDs.',
                             'No source or mathematical status written into central registries.',
                             'No independent reconstruction, printed chapter or broad novelty claim.',
                             'No Tome A Mellin exclusion applied to Tome B.'],
         'code_sha256':sha(Path(__file__).read_bytes())}
    for path, information in files.items():
        assert path.read_bytes() == information['raw']
    hashes={}
    hashes['scope_inventory']=exclusive(B/'records'/(PREFIX+'_SCOPE_INVENTORY.json'),obj)
    hashes['historical_bindings']=exclusive(B/'records'/(PREFIX+'_HISTORICAL_BINDINGS.json'),historical)
    print(json.dumps({'counts':obj['counts'],'hashes':hashes,'registered_at_utc':obj['recorded_at_utc']},indent=2))


if __name__=='__main__':
    main()
