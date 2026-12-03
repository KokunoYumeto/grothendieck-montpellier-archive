#!/usr/bin/env python3
"""Generate macro documentation with actual supplied-page examples and counts."""
from pathlib import Path
import sys,collections
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));import archive_walker as w
pages=ROOT.parent/'input/pages/fr';counts=collections.Counter();examples={}
for f in sorted(pages.glob('*/*.tex')):
 for x in w.occurrences(f.read_text()):
  counts[x['macro']]+=1
  if x['macro'] not in examples or len(x['arg'])<len(examples[x['macro']][2]):examples[x['macro']]=(str(f.relative_to(ROOT.parent/'input')),x['line'],x['arg'])
items=[
 ('unsure','Uncertain transcription, with alternative readings separated at the outer level.','First selected reading, faint dotted underline and scan link.','Every alternative, followed by a question mark, linked to the scan.'),
 ('illegible','An illegible passage; argument is its supplied count or description.','Small `[...]`, linked to the scan.','`[illeg. count]`, linked to the scan.'),
 ('deleted','A cancellation in the manuscript.','Omitted without executing the suppressed argument.','Original contents struck through in place, including nested marks.'),
 ('inserted','An insertion; optional `[typed]` records typed versus handwritten insertion.','Inserted content integrated without brackets.','Inserted content enclosed in angle brackets; optional medium metadata remains in source.'),
 ('margin','An authorial marginal note at this source location.','Note preserved. A note fitting in three footnote-size lines occupies the margin; otherwise it is placed inline and labeled.','Same note placement; its own nested cancellation/insertion/doubt marks take the full form.'),
 ('mspage','The author\'s own page number, not the scan ordinal.','Small linked page-number marker.','Same linked marker.'),
 ('scanpage','The ordinal of a page in the archive PDF.','Linked margin marker, with first-reading flag from records; starts a paragraph.','Same linked marker, never a forced new page.'),
 ('cotefile','Structural cote-start marker in transcription.','No duplicate body heading: MAP.csv supplies the text heading.','Same.'),
 ('diagram','A diagram, table, or drawing encoded by its source contents.','Centered block in paragraph context; inline box in math/restricted contexts.','Same object with full nested marks; no discarded apparatus copy.'),
 ('figure','Compatibility name for the source drawing macro; not a LaTeX float.','Same as diagram.','Same as diagram.'),
 ('handwritten','Handwriting within a typescript, including a lone operator whose argument may follow outside.','Pass through the exact content.','Pass through in neutral ink; medium remains encoded in source. Lone commands/delimiters are not enclosed in a new math group.'),
 ('hand','Legacy alias for handwritten.','Canonicalized by N2; same as handwritten.','Canonicalized by N2; same as handwritten.'),
 ('xout','Typewriter cancellation with x characters.','Omitted without executing its contents.','X-pattern strike over the canceled contents.'),
 ('overtyped','A typewriter substitution, old and replacement as two arguments.','Replacement argument.','Old argument struck out and replacement in angle brackets.'),
 ('uline','Single manuscript underline.','Single underline preserved.','Same.'),
 ('uuline','Double manuscript underline.','Both lines preserved.','Same.'),
 ('dashuline','Dashed manuscript underline.','Dashed line preserved.','Same.'),
 ('dotuline','Dotted manuscript underline, distinct from an editorial doubt.','Dotted source line preserved; no automatic scan link unless nested in a doubt.','Same.'),
 ('uwave','Wavy manuscript underline.','Wave-shaped underline preserved.','Same.'),
 ('sout','Compatibility cancellation name.','Omitted as deleted.','Struck out as deleted.'),
 ('abbr','Explicit abbreviation ending (proposed source convention).','Superscript ending.','Same.'),
 ('wordsign','A word represented by a mathematical sign (proposed source convention).','The sign in math type.','Same.'),
]
lines=['# Montpellier archive macro standard, version 2','',
'## Scope and invariants','',
'`archive.sty` is derived from the supplied draft v7. It defines transcription semantics once; the `reading`/`full` package option (or `\\ARCHIVEreadingtrue`/`\\ARCHIVEreadingfalse`) selects the presentation. The French and English source strings are never corrected by a macro. `\\over` remains the TeX fraction primitive; the normalizer gives legacy two-argument typewriter overtyping the unambiguous name `\\overtyped`.','',
'Examples below are observed in the supplied **French** page files, with line numbers before normalization. Counts come from the lexical walker and count source occurrences, including nested and canceled passages. An absent macro is documented honestly as absent from these 2,243 pages; its synthetic fixture is not attributed to Grothendieck.','',
'| Macro | Meaning | Reading form | Full form | Supplied-page example |','|---|---|---|---|---|']
for name,meaning,reading,full in items:
 if name in examples:
  path,line,arg=examples[name];example='`'+('\\'+name+'{'+arg+'}').replace('|','&#124;').replace('\n',' ')+'` — `'+path+':'+str(line)+'` ('+str(counts[name])+' occurrences)'
 else:example='No occurrence in the supplied French pages. Synthetic fixture: `\\'+name+('{old}{new}' if name=='overtyped' else '{x}')+'`.'
 lines.append('| `\\'+name+'` | '+meaning+' | '+reading+' | '+full+' | '+example+' |')
lines += ['', '## Public edition interface','',
'| Interface | Contract |','|---|---|',
'| `\\usepackage[reading,french]{archive}` | Selects reading presentation and French metadata labels; substitute `full` and/or `english`. |',
'| `\\ArchiveContext{cote}{scan}{url}{first}` | Set immutable source identity for subsequent marks. Pass the exact URL with a literal `#`; `first` is `0` or `1`. Flushes the preceding source paragraph and queued notes. |',
'| `\\ArchiveSourceMark{id}{contents}` | Sets a stable, nested source ID without expanding contents. Used around linked source macros by the builder. IDs do not print. |',
'| `\\ArchiveDoubt{all}{first}` | Explicit generated uncertainty projection, selecting through the same single switch. It preserves the entire diplomatic argument and a structurally selected first reading; unlike raw `\\unsure`, it does not resplit the selected argument. |',
'| `\\ArchiveScanAnchor{scan}` | Hook supplied by the book layer to create the scan index destination. |',
'| `\\ArchiveEndScan` | Ends the source paragraph and releases notes queued from a math/box context, without a new page. |',
'', '## Alternatives and nested mathematics','',
'The builder’s `mark_projection.py` follows braced groups, comments, escaped bars, and mathematical spans in text. A top-level bar in a mathematical doubt follows the supplied source convention for alternatives. A bar within a balanced `$...$` span inside a text doubt remains part of that formula. This is a conservative serialization decision, not a new reading of the scan. In the two supplied mixed-dollar cases 156-5/034 and 161-1/004, the ambiguous doubts are inside cancellations and disappear entirely from the reading form; the full form preserves their exact arguments. No absolute-value or restriction sign is inferred or rewritten.','',
'For standalone fragments the raw `\\unsure` implementation selects its first outer bar; compiled editions use `\\ArchiveDoubt` to preserve literal bars in balanced text-math spans. `\\handwritten{\\underline}{G}` keeps the operator’s external argument binding. TikZ alignment separators are normalized to `\\&` only at the `tikzcd` environment level; nested arrays keep their alignment tokens.','',
'## Math and font contexts','',
'The package uses standard TeX Live `fontspec` with `no-math` to retain the classic math accent encoding, along with `amsmath`, `amssymb`, `mathrsfs`, and `mathtools`. The `rsfs` map is loaded explicitly. Text can use Unicode Latin Modern fonts without silently replacing legacy math accents with missing control characters. The draft’s MiKTeX-specific `mathtools` exclusion is not carried into the tested TeX Live environment. Bare array/matrix-style environments entered from text receive a math context, as specified by the original transcription convention.','',
'## Links and audit outputs','',
'`archive_links.lua` retains the URL of each source marker when it is created. At shipout it writes URI annotations around the corresponding visible nodes, including paragraphs, math, and drawings. It never filters a marker by whichever scan happens to be current at physical-page shipout. Nested parent IDs are included in each annotation’s `/NM` when their children supply the visible ink. Logical marks and physical link rectangles therefore need not have equal counts. Each build writes `*.archive-links.tsv`; the independent PDF audit checks marker IDs and exact URLs in actual PDF annotations.','',
'Each explicit `\\resizebox` or `\\scalebox` generates a row in `*.archive-scales.tsv`. Resized contents are boxed once, avoiding duplicated source markers. A ratio below 0.7 is reported as a failing local layout gate. A TikZ coordinate scale without `transform shape` is not a glyph scaling factor and is treated separately.','',
'## Normalization and lint','',
'`normalize.py` v2 logs every edit and verifies idempotence. Its rules canonicalize legacy overtyping/handwriting, remove redundant math shifts only in a known mathematical context, repair TikZ ellipse radius syntax only within a drawing statement, remove source-imposed page-break commands, and protect TikZ alignment separators. The existing readers’ exact syntax/layout repairs are separately replayed and recorded in `FIXES.tsv`; they are not generalized into guesses about unknown commands or words.','',
'`lint.py` v2 is read-only. Brace and environment balance, undefined commands, invalid math contexts, a nonexistent TikZ target, and forced page breaks block a build. Warnings preserve unresolved bar ambiguity. Math shifts inside a legitimate text/overlay box are not automatically errors. The full compilation and PDF audit remain independent gates. Passing the linter or compiler does not verify a theorem or a transcription against its scan.','']
(ROOT/'MACROS.md').write_text('\n'.join(lines))
# Install concise meaning comments at each canonical macro definition.
p=ROOT/'archive.sty';s=p.read_text()
for name,meaning,_,_ in items:
 for marker in ['\\protected\\def\\'+name,'\\protected\\long\\def\\'+name,'\\newcommand{\\'+name+'}', '\\let\\'+name+'\\']:
  if marker in s:
   s=s.replace(marker,'% \\'+name+': '+meaning+'\n'+marker,1);break
p.write_text(s)
print('documented',len(items),'transcription macros')
