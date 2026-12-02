#!/usr/bin/env python3
"""Preserve an explicitly superseded review before rendering a newer PDF."""
import argparse
import json
import shutil
from pathlib import Path
from other_final_visual import OUT, read_report, write_report, now, sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('editions', nargs='+')
    parser.add_argument('--reason', required=True)
    args = parser.parse_args()
    data = read_report()
    for edition in args.editions:
        row = data['editions'][edition]
        plan = json.loads((OUT / 'reports/visual_plan' / (edition + '.json')).read_text())
        assert row['pdf_sha256'] == plan['pdf_sha256'], 'render plan was overwritten before archiving'
        original_dir = row['render_directory']
        destination = 'renders/other_visual_history/' + edition + '_' + row['pdf_sha256'][:12]
        assert not (OUT / destination).exists(), 'archive already exists'
        for page in plan['pages']:
            assert sha(OUT / page['render']) == page['render_sha256'], 'render hash changed'
        shutil.copytree(OUT / original_dir, OUT / destination)

        def relocated(value):
            if isinstance(value, str):
                return value.replace(original_dir, destination)
            if isinstance(value, list):
                return [relocated(x) for x in value]
            if isinstance(value, dict):
                return {k: relocated(v) for k, v in value.items()}
            return value

        archived = relocated(row)
        archived['status'] = 'Superseded after visual defect'
        archived['supersession_reason'] = args.reason
        archived['archived_utc'] = now()
        archived['selected_page_inspection_complete'] = set(row['physical_pages_viewed']) == {p['physical_page'] for p in plan['pages']}
        archived['render_plan'] = relocated(plan)
        path = 'reports/visual_history/' + edition + '_' + row['pdf_sha256'][:12] + '.json'
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text(json.dumps(archived, ensure_ascii=False, indent=2) + '\n')
        data.setdefault('superseded_editions', []).append({'edition': edition, 'pdf_sha256': row['pdf_sha256'], 'review_file': path, 'render_directory': destination, 'reason': args.reason})
        del data['editions'][edition]
        print('archived', edition, row['pdf_sha256'])
    write_report(data)


if __name__ == '__main__':
    main()
