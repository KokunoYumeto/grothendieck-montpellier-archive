#!/usr/bin/env python3
"""Reproducible lexical audit of the supplied Alpoge statement files.

This inspects sources; it neither runs Lean nor proves their assertions.
Run with the extracted PACK_20261208 directory as the first argument.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys


def erase_comments(text: str) -> str:
    """Erase nested Lean block and line comments, preserving line numbers.

    String contents are also erased to avoid counting keywords inside them.
    The implementation is a lexical aid, not a Lean parser.
    """
    result = []
    index = 0
    depth = 0
    in_string = False
    while index < len(text):
        pair = text[index:index + 2]
        char = text[index]
        if depth:
            if pair == '/-':
                depth += 1
                result.append('  ')
                index += 2
            elif pair == '-/':
                depth -= 1
                result.append('  ')
                index += 2
            else:
                result.append('\n' if char == '\n' else ' ')
                index += 1
        elif in_string:
            if char == '\\' and index + 1 < len(text):
                result.append('  ')
                index += 2
            else:
                if char == '"':
                    in_string = False
                result.append('\n' if char == '\n' else ' ')
                index += 1
        elif pair == '/-':
            depth = 1
            result.append('  ')
            index += 2
        elif pair == '--':
            end = text.find('\n', index)
            if end < 0:
                end = len(text)
            result.append(' ' * (end - index))
            index = end
        elif char == '"':
            in_string = True
            result.append(' ')
            index += 1
        else:
            result.append(char)
            index += 1
    return ''.join(result)


def main() -> None:
    pack = Path(sys.argv[1]).resolve()
    target = Path(sys.argv[2] if len(sys.argv) > 2 else '.').resolve()
    target.mkdir(parents=True, exist_ok=True)
    rows = []
    for path in sorted((pack / 'statements_only').glob('*.lean')):
        data = path.read_bytes()
        text = data.decode('utf-8')
        code = erase_comments(text)
        lines = code.splitlines()
        rows.append({
            'file': path.name,
            'bytes': len(data),
            'lines': len(text.splitlines()),
            'sha256': hashlib.sha256(data).hexdigest(),
            'sorry_tokens': len(re.findall(r'\bsorry\b', code)),
            'theorem_declarations': len(re.findall(r'^\s*(?:public\s+)?theorem\s+', code, re.M)),
            'lemma_declarations': len(re.findall(r'^\s*(?:public\s+)?lemma\s+', code, re.M)),
            'axiom_declarations': len(re.findall(r'^\s*(?:public\s+)?axiom\s+', code, re.M)),
            'imports': ';'.join(re.findall(r'^\s*(?:public\s+)?import\s+([^\n]+)', code, re.M)),
            'statement_line': next((i for i, line in enumerate(lines, 1)
                                    if line.strip() == 'theorem statement : Statement := sorry'), ''),
        })
    with (target / 'LEAN_SOURCE_AUDIT.tsv').open('w', newline='') as output:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys(), delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)
    totals = {
        'input': str(pack),
        'audit_kind': 'lexical source audit; no Lean compilation',
        'lean_files': len(rows),
        'bytes': sum(row['bytes'] for row in rows),
        'lines': sum(row['lines'] for row in rows),
        'sorry_tokens': sum(row['sorry_tokens'] for row in rows),
        'theorem_declarations': sum(row['theorem_declarations'] for row in rows),
        'lemma_declarations': sum(row['lemma_declarations'] for row in rows),
        'explicit_axiom_declarations': sum(row['axiom_declarations'] for row in rows),
        'all_final_theorems_use_sorry': all(row['statement_line'] for row in rows),
        'lean_executable': shutil.which('lean'),
        'lake_executable': shutil.which('lake'),
    }
    (target / 'LEAN_SOURCE_AUDIT.json').write_text(json.dumps(totals, indent=2) + '\n')
    print(json.dumps(totals, indent=2))


if __name__ == '__main__':
    main()
