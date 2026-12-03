#!/usr/bin/env python3
"""Compare source layout scales and expose nested post-hoc box transformations.

This lexical audit does not infer a glyph's size from an arbitrary TikZ coordinate
scale. Explicit transform-shape options and measured graphicx events are reported
separately. Runtime factors belong to the exact compiled PDF beside their log.
"""
from __future__ import annotations
import argparse
import collections
import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from archive_walker import group_end

SCALE = re.compile(r'(?<![A-Za-z])(?P<key>xscale|yscale|scale)\s*=\s*(?P<value>[+-]?(?:\d*\.\d+|\d+))')
BOX = re.compile(r'\\(?P<kind>resizebox|scalebox|ArchiveFitMath|ArchiveFit)\b(?P<star>\*?)')


def file_sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mask_comments(text):
    out = list(text)
    for match in re.finditer(r'(?<!\\)%[^\n]*', text):
        out[match.start():match.end()] = ' ' * (match.end() - match.start())
    return ''.join(out)


def options(text):
    stack, spans, brace = [], [], 0
    i = 0
    while i < len(text):
        if text[i] == '\\':
            i += 2
            continue
        if text[i] == '{':
            brace += 1
        elif text[i] == '}':
            brace -= 1
        elif text[i] == '[':
            stack.append((i, brace))
        elif text[i] == ']' and stack and brace == stack[-1][1]:
            start, _ = stack.pop()
            spans.append((start, i + 1))
        i += 1
    return spans


def argument(text, index):
    while index < len(text) and text[index].isspace():
        index += 1
    if index >= len(text) or text[index] != '{':
        raise ValueError(f'Expected a braced argument near {text[index:index+80]!r}')
    end = group_end(text, index)
    if end < 0:
        raise ValueError('Unbalanced box argument')
    return index, end + 1, text[index + 1:end]


def features(raw):
    text = mask_comments(raw)
    spans = options(text)
    out = []
    for match in SCALE.finditer(text):
        enclosing = [(a, b) for a, b in spans if a < match.start() < b]
        enclosing.sort(key=lambda pair: pair[1] - pair[0])
        option_text = text[slice(*enclosing[0])] if enclosing else ''
        shape = bool(re.search(r'\btransform\s+shape\b', option_text))
        value = float(match['value'])
        out.append(dict(kind='TikZ ' + match['key'], start=match.start(), end=match.end(),
                        line=text.count('\n', 0, match.start()) + 1, value=match['value'],
                        transform_shape=shape, below_point_seven=abs(value) < .7 - 1e-8,
                        classification='explicit transform-shape: inspect glyph-bearing descendants' if shape else 'coordinate transform; not by itself a glyph shrink'))
    for match in BOX.finditer(text):
        kind, index = match['kind'], match.end()
        args = []
        if kind in ('ArchiveFit', 'ArchiveFitMath'):
            args.append(argument(text, index))
            value = 'dynamic measured fit, lower bound 0.7'
        elif kind == 'resizebox':
            for _ in range(3):
                arg = argument(text, index); args.append(arg); index = arg[1]
            value = args[0][2] + ' x ' + args[1][2]
        else:
            arg = argument(text, index); args.append(arg); index = arg[1]
            while index < len(text) and text[index].isspace(): index += 1
            yvalue = arg[2]
            if text[index:index + 1] == '[':
                end = text.index(']', index)
                yvalue, index = text[index + 1:end], end + 1
            args.append(argument(text, index))
            value = args[0][2] + ' x ' + yvalue
        explicit_below = ''
        if kind == 'scalebox':
            try:
                explicit_below = min(abs(float(args[0][2])), abs(float(yvalue))) < .7 - 1e-8
            except ValueError:
                pass  # Nonliteral dimensions require the measured runtime audit.
        body = args[-1]
        child_boxes = list(BOX.finditer(body[2]))
        child_shapes = [x for x in out if body[0] < x['start'] < body[1] and x.get('transform_shape')]
        out.append(dict(kind=kind, start=match.start(), end=body[1],
                        line=text.count('\n', 0, match.start()) + 1, value=value,
                        transform_shape=False, below_point_seven=explicit_below,
                        classification='whole-content transformation: use measured runtime factor',
                        nested_box_count=len(child_boxes), nested_shape_values=[x['value'] for x in child_shapes]))
    out.sort(key=lambda x: x['start'])
    return out


def signature(items):
    return [(x['kind'], x['value'], x['transform_shape']) for x in items]


def write_tsv(path, rows, fields):
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', extrasaction='ignore')
        writer.writeheader(); writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--original', type=Path, required=True)
    parser.add_argument('--current', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--runtime', type=Path, nargs='*', default=[])
    parser.add_argument('--runtime-top-level', action='store_true', help='Use only delivered PDFs/logs directly in each runtime directory; omit nested proof directories.')
    parser.add_argument('--expected-source-files', type=int)
    parser.add_argument('--expected-runtime-pdfs', type=int)
    args = parser.parse_args(); args.output.mkdir(parents=True, exist_ok=True)
    inventory, differences, nested, errors = [], [], [], []
    count = 0
    source_bindings = []
    for current in sorted(args.current.rglob('*.tex')):
        relative = current.relative_to(args.current); original = args.original / relative
        if not original.exists():
            errors.append(dict(file=str(relative), error='No original source')); continue
        count += 1
        source_binding = dict(file=str(relative), original_sha256=file_sha256(original), current_sha256=file_sha256(current))
        source_bindings.append(source_binding)
        old, new = original.read_text(), current.read_text()
        try:
            old_items, new_items = features(old), features(new)
        except ValueError as exc:
            errors.append(dict(file=str(relative), error=str(exc))); continue
        equal = signature(old_items) == signature(new_items)
        if not equal:
            differences.append(dict(file=str(relative), original=signature(old_items), current=signature(new_items),
                                    original_sha256=source_binding['original_sha256'], current_sha256=source_binding['current_sha256']))
        for item in new_items:
            row = dict(file=str(relative), source_feature_sequence_equal=equal, **item)
            row['excerpt'] = new.splitlines()[item['line'] - 1]
            inventory.append(row)
            if item.get('nested_box_count') or item.get('nested_shape_values'):
                nested.append(row)
    runtime, runtime_bindings, runtime_errors = [], [], []
    runtime_paths, runtime_pdfs = set(), set()
    for root in args.runtime:
        globber = root.glob if args.runtime_top_level else root.rglob
        runtime_paths.update(globber('*.archive-scales.tsv'))
        runtime_pdfs.update(globber('*.pdf'))
    for path in sorted(runtime_paths):
        pdf = path.with_name(path.name.replace('.archive-scales.tsv', '.pdf'))
        master = pdf.with_suffix('.tex')
        sha = file_sha256(pdf) if pdf.exists() else ''
        binding = dict(report=str(path), report_sha256=file_sha256(path), pdf=str(pdf), pdf_sha256=sha,
                       master=str(master), master_sha256=file_sha256(master) if master.exists() else '', event_count=0, minimum=1.0)
        support = [path.parent / name for name in ('archive.sty', 'edition-book.sty')]
        support.extend(path.parent.glob('archive*.lua'))
        binding['adjacent_support_sha256'] = {p.name:file_sha256(p) for p in support if p.exists()}
        if not pdf.exists():
            runtime_errors.append(dict(report=str(path), error='Runtime log has no adjacent PDF'))
        if not master.exists():
            runtime_errors.append(dict(report=str(path), error='Runtime log has no adjacent TeX master'))
        with path.open() as stream:
            reader = csv.DictReader(stream, delimiter='\t')
            if not reader.fieldnames or not {'scale_x','scale_y','kind'}.issubset(reader.fieldnames):
                runtime_errors.append(dict(report=str(path), error='Missing or invalid runtime scale-log header'))
            for row_number, row in enumerate(reader, start=2):
                try:
                    minimum = min(abs(float(row['scale_x'])), abs(float(row['scale_y'])))
                    if not math.isfinite(minimum):
                        raise ValueError('Nonfinite scale')
                except (ValueError, KeyError, TypeError) as exc:
                    runtime_errors.append(dict(report=str(path), row=row_number, error=str(exc)))
                    continue
                runtime.append(dict(report=str(path), report_sha256=binding['report_sha256'], pdf_sha256=sha, minimum=minimum, below_point_seven=minimum < .7 - 1e-8, **row))
                binding['event_count'] += 1
                binding['minimum'] = min(binding['minimum'], minimum)
        runtime_bindings.append(binding)
    represented_pdfs = {Path(x['pdf']) for x in runtime_bindings}
    for pdf in sorted(runtime_pdfs - represented_pdfs):
        runtime_errors.append(dict(pdf=str(pdf), error='Delivered PDF has no scale log, including an empty event log'))
    if args.expected_source_files is not None and count != args.expected_source_files:
        errors.append(dict(error=f'Expected {args.expected_source_files} source files; compared {count}'))
    if args.expected_runtime_pdfs is not None and (len(runtime_pdfs) != args.expected_runtime_pdfs or len(runtime_bindings) != args.expected_runtime_pdfs):
        runtime_errors.append(dict(error=f'Expected {args.expected_runtime_pdfs} PDF/log pairs; found {len(runtime_pdfs)} PDFs and {len(runtime_bindings)} logs'))
    summary = dict(compared_files=count, parse_errors=errors, feature_events=len(inventory),
                   changed_feature_files=len(differences),
                   sub_point_seven_coordinate_events=sum(x['kind'].startswith('TikZ ') and x['below_point_seven'] and not x['transform_shape'] for x in inventory),
                   sub_point_seven_transform_shape_events=sum(x['kind'].startswith('TikZ ') and x['below_point_seven'] and x['transform_shape'] for x in inventory),
                   explicit_source_scalebox_below_point_seven=sum(x['kind']=='scalebox' and x['below_point_seven'] is True for x in inventory),
                   nested_box_or_shape_cases=len(nested), runtime_events=len(runtime),
                   runtime_log_count=len(runtime_bindings), runtime_pdf_count=len(runtime_pdfs), runtime_errors=runtime_errors,
                   runtime_below_point_seven=sum(x['below_point_seven'] for x in runtime),
                   runtime_minimum=min([x['minimum'] for x in runtime] or [1.0]))
    summary['compound_scale_issues'] = len(nested)
    summary['below70_compound_issues'] = (summary['sub_point_seven_transform_shape_events'] + summary['explicit_source_scalebox_below_point_seven'] + summary['runtime_below_point_seven'] + len(nested))
    summary['status'] = 'PASS' if not errors and not runtime_errors and summary['below70_compound_issues']==0 else 'REVIEW REQUIRED'
    summary['method'] = 'All source bytes are hash-bound. Coordinate-only TikZ scales are separated from glyph-bearing transform-shape scales. Every delivered PDF has a hash-bound runtime log, including zero-event logs. Nested whole-box/transform-shape source cases require explicit compound-factor review; no zero count is inferred merely from individual runtime factors.'
    fields=['file','line','kind','value','transform_shape','below_point_seven','classification','source_feature_sequence_equal','nested_box_count','nested_shape_values','excerpt']
    write_tsv(args.output / 'SCALING_SOURCE_INVENTORY.tsv', inventory, fields)
    write_tsv(args.output / 'SCALING_NESTED_CASES.tsv', nested, fields)
    write_tsv(args.output / 'SCALING_RUNTIME.tsv', runtime, ['report','report_sha256','pdf_sha256','cote','scan','tex_line','kind','scale_x','scale_y','minimum','below_point_seven','status'])
    write_tsv(args.output / 'SCALING_SOURCE_HASHES.tsv', source_bindings, ['file','original_sha256','current_sha256'])
    write_tsv(args.output / 'SCALING_RUNTIME_BINDINGS.tsv', runtime_bindings, ['report','report_sha256','pdf','pdf_sha256','master','master_sha256','event_count','minimum','adjacent_support_sha256'])
    manifest = dict(original_root=str(args.original), current_root=str(args.current), runtime_roots=[str(p) for p in args.runtime], runtime_top_level=args.runtime_top_level,
                    source_files=count, source_hashes_manifest_sha256=file_sha256(args.output/'SCALING_SOURCE_HASHES.tsv'), runtime_bindings=runtime_bindings,
                    support_binding_note='Support hashes describe adjacent delivered support files. The compile snapshots and publication provenance provide the corresponding build-history evidence.')
    (args.output / 'SCALING_HASH_MANIFEST.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    summary['hash_manifest_sha256'] = file_sha256(args.output/'SCALING_HASH_MANIFEST.json')
    summary['source_hashes_manifest_sha256'] = manifest['source_hashes_manifest_sha256']
    (args.output / 'SCALING_SOURCE_DIFFERENCES.json').write_text(json.dumps(differences, indent=2, ensure_ascii=False))
    (args.output / 'SCALING_SUMMARY.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
