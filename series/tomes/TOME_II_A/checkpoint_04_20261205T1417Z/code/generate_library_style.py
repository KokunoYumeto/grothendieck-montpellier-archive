#!/usr/bin/env python3
"""Generate printed-number hyperlink routing from the accepted link register.

Exact destinations come from the supplied index, including its survivor field.
Only accepted, actually printed rows are emitted. The generated style is shared
by both editions; visible text is the requested results-library number.
"""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source', type=Path)
    args = ap.parse_args()
    rows = list(csv.DictReader((args.source/'index/LIBRARY.tsv').open(), delimiter='\t'))
    by_id = {r['eid']:r for r in rows}
    accepted = list(csv.DictReader((ROOT/'LIBRARY_LINKS.tsv').open(), delimiter='\t'))
    routes = {}
    receipts = []
    for row in accepted:
        original = by_id[row['eid']]
        seen = set()
        target = original
        while target.get('survivor'):
            if target['eid'] in seen:
                raise ValueError('Cycle in library survivor mapping')
            seen.add(target['eid'])
            target = by_id[target['survivor']]
        number, url = target['library_number'], target['url']
        if row['library_number'] != number:
            raise ValueError(f'Accepted number mismatch for {row["eid"]}')
        if number in routes and routes[number] != url:
            raise ValueError(f'Ambiguous destination for {number}')
        if any(c in url for c in '{}\\') or not url.startswith('https://'):
            raise ValueError('Unexpected URL syntax')
        routes[number] = url
        receipts.append({'eid':row['eid'],'survivor':target['eid'],
                         'library_number':number,'url':url,'label':row['label']})
    lines = [r'\NeedsTeXFormat{LaTeX2e}',
             r'\ProvidesPackage{tome_library_links}[2026/12/05 Verified results-library routes]',
             r'\makeatletter', r'\begingroup',
             r'\catcode35=12\catcode36=12\catcode37=12\catcode38=12\relax',
             r'\catcode94=12\catcode95=12\catcode126=12\relax']
    for number, url in sorted(routes.items(), key=lambda p:tuple(map(int,p[0].split('.')))):
        # Store URL punctuation as ordinary characters. A doubled parameter
        # token would survive macro expansion and break hyperref's own edef.
        lines.append(r'\expandafter\gdef\csname TomeLibraryURL@'+number+r'\endcsname{'+url+'}')
    lines += [r'\endgroup',
              r'\newcommand{\libraryresult}[1]{\textnormal{(\href{\csname TomeLibraryURL@#1\endcsname}{results library #1})}}',
              r'\makeatother',r'\endinput']
    (ROOT/'tome_library_links.sty').write_text('\n'.join(lines)+'\n')
    (ROOT/'records/LIBRARY_PRINTED_DESTINATIONS.json').write_text(json.dumps(receipts,indent=2)+'\n')
    print(f'Generated {len(routes)} exact printed-number destinations.')


if __name__ == '__main__':
    main()
