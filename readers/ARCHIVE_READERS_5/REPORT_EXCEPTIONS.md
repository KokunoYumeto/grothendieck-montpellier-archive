# Final supplied-checker exceptions

The unmodified supplied checker was run on all 1,086 pages after the English was frozen. It reports 42 pages for review and zero physical-line-count differences. Every residual is identified below by page and source line. All are documented limitations of its regular-expression treatment of required word-sign/abbreviation translations or valid nested math/text; they are not falsely described as 42 defects in the French. No residual is left unexplained.

The prompt requires both expansion of these linguistic signs and a clean heuristic check except for malformed French. The explicit no-correction/translation rules control this conflict: retain the faithful translation, keep the checker unchanged, and report its limitations openly. The detailed removed/added counters are retained in each reviewer audit.


---

# Reviewer A: final checker exceptions

Scope: 341 pages in cotes 34, 21, 41, 102, 55, 109, 160 and 161-1. The supplied `source/tools/check_pages.py` comparison was imported unchanged and run against every assigned French/English pair. `report.tsv` records all results; `checker_details.json` records the flagged contexts. There are **14 flagged pages, all listed below, and zero line-count mismatches**. Page marks, transcription-mark counts, diagram skeletons and brace-balance differences have no unresolved failure.

These are checker limitations, not invented defects in the French. The translation rules explicitly require expansion of word signs and superscript abbreviation endings. The checker allows some forms of those signs but misses others after masking word macros. Its regular expression also treats a second backslash of a line-break command as a display delimiter and sometimes treats an escaped dollar sign as a math delimiter. Keeping those signs in English simply to silence the checker would violate the supplied translation rules. No scan was available or inspected.

| Page | Source line(s) | Exact difference and reason |
|---|---:|---|
| 34_scan027 | 35 | Nested `$\ell$` inside `\text{...}` inside outer dollar math makes the regex extract `$-primaire}}$` versus `$-primary}}$`. The French word is translated; the formula, mark structure and nested math delimiters are preserved. |
| 34_scan036 | 4, 7 | `\overline{\mathrm m}` and capital `\overline{\mathrm M}` are his word-sign for *même*. English expands them as “same” / “even”. The mask does not recognize every brace/capital form. |
| 34_scan069 | 5, 7, 9 | Line5 has plural word-sign `$\overline{\mathrm m}\mathrm{s}$` → “same”; lines7 and9 have `$\frac12$` → “semi-”; line9 also expands *même*. These are lexical signs, not changed mathematical quantities. |
| 34_scan082 | 5, 7 | *même* word-signs and superscript abbreviation endings (`$^{\mathrm t}$`, `$.^{\mathrm t}$`) are expanded into words, including “essentially”. The leading-dot form escapes the checker's allowance. |
| 34_scan097 | 7, 8, 15 | `$^t$` abbreviation endings on lines7–8 and `$^\circ$` in `n$^\circ$` on line15 disappear in the full English words. The latter is “number”; it is not a mathematical exponent. |
| 34_scan115 | 10 | `$\overline{\mathrm{m}}$` → “likewise”. Masking its braced `\mathrm` produces `$\overline{#}$`, which the sign matcher misses. |
| 34_scan166 | 6, 15 | Unicode `$½$` before *direct* → “semi-direct”; line15 expands the barred-m word-sign. The ASCII fraction allowance does not cover the Unicode half. |
| 102_scan011 | 8 | Three occurrences of `$\mathrm{form}^{\mathrm{t.}}$` become “formally”. These are abbreviation endings under the explicit rules. |
| 102_scan012 | 4 | `$\overline{\mathrm{m}}$` → “the same”. The masked form is not recognized. |
| 102_scan014 | 10, 11, 13, 14 | `\mathrm{form}^{\mathrm t}` → `\mathrm{formally}`; `\mathrm{inf}^{\mathrm t}` and its trailing-period form → `\mathrm{infinitesimally}` in diagram nodes. Coordinates and drawing code remain unchanged. The superscripts are lexical endings. |
| 161-1_scan004 | 5; also line-break syntax at 23, 46 | The matcher starts a fictitious `\[...\]` display at the second backslash of `\\[2pt]` (and similarly `\\[-2pt]`). It thereby includes intervening prose, including *demander Schanuel* → “ask Schanuel”. All actual diagrams and formulas match. |
| 161-1_scan005 | 4, 50; line-break syntax at 10, 58 | Barred-m word-signs become “Likewise”. The second backslash of `\\[-2pt]` also opens a fictitious display encompassing translated diagram prose. The math/diagram comparison is otherwise exact. |
| 161-1_scan011 | 7 and following text | `\\[-.7em]` in the diagram is parsed as a math opening, and the spurious span includes *Si* → “If”. The actual line-break syntax and diagram are unchanged. |
| 55_scan007 | 30 | French `\unsure{S|\$}oient` becomes `\unsure{Let|\$oient}`: first alternative translated, unresolved dollar-sign alternative retained. The regex mistakes escaped `\$` for an opening delimiter and extracts `$}oient}$` versus `$oient}}$`. The two alternatives and dollar sign remain. |

## Genuine mismatch repaired

On 34_scan028 line40, the prior English silently omitted the source's literal unmatched closing parenthesis in a formula. It has been restored; this page now passes. The literal parenthesis is a source defect retained under the instruction not to correct mathematics. The change is logged in `terms_changed.tsv` with a source-fidelity rule.

Thirteen layout repairs restore line alignment: four joins of English lines split against one French line, and nine missing final blank lines. Their exact before/after records are in `layout_changed.tsv`. No French file was edited.


---

# Reviewer B: supplied-checker exceptions

Scope: cotes 43 and 70, 311 supplied pages. All 311 English files exist and have
the same physical line count as their French counterparts. The unmodified
`source/tools/check_pages.py` comparison is invoked by `finalize_review.py`.
Its complete page-level output is `checker.tsv`.

The final comparison reports eight pages with a formula warning. These are
limitations of the supplied lexical checker. They are **not eight identified
defects in the French**, and they are not undisclosed changes to mathematics.
The instruction to expand linguistic signs and abbreviations takes priority
over satisfying the checker's incomplete `SIGN` regular expression. The
original French is unchanged. No checker source was edited.

| Page | French line(s) | Difference and reason |
|---|---:|---|
| 43_scan074 | 4; 6 | Line4 contains the word *même* as `\overline{\mathrm m}` inside a larger display. English writes “even” inside a text macro. The checker permits some standalone même signs but does not recognize this embedded expansion. Line6 also expands a standalone `$=$` meaning *même*; that expansion is allowed by its sign rule and is not an independent error. All mathematical symbols in the surrounding cohomology formula are retained. |
| 43_scan085 | 6, 8, 10, 12 | Bibliographic `$2^{\mathrm e}$ éd.` becomes “2nd ed.”; `n$^{\mathrm o}$` becomes “no.”. These are ordinal/number abbreviations, not mathematical powers. The bare-letter `\mathrm` forms are not accepted by the checker’s sign pattern after whitespace removal. |
| 43_scan124 | 3 | `n$^\circ$ 239` becomes “no.239”. The degree-like superscript is the French abbreviation for *numéro*. |
| 43_scan126 | 3, 8 | The same `n$^\circ$` abbreviation occurs in the margin and an internal reference; English writes “no.”. |
| 43_scan129 | 4 | `N$^\circ$` in the marginal instruction becomes “no.”. It is an abbreviation, not a circle exponent in mathematics. |
| 43_scan177 | 3 | The array is inside `$...$` and contains `\text{$k$-simples}`. The checker’s dollar-token regular expression ends the outer match at the inner `$k$` and compares the remaining French word as formula text. The English `\text{$k$-smooth}` translates historical geometric *k-simple*; the table’s symbols and braces are identical. The TeX construction itself is valid; this is a parser limitation, not a French brace defect. |
| 70_scan052 | 25 | `de $\overline{\mathrm{m}}$` becomes “likewise”. Masking the nested word macro produces `$\overline{#}$`, which the checker fails to identify as the allowed même sign. |
| 70_scan053 | 3 | Same nested même sign and the same parser limitation; English writes “Likewise”. |

## Genuine inherited mismatches repaired

`corrections.tsv` records the line-layout repairs and the genuine inherited
differences: the added closing parenthesis on 43_scan059 line21, the incorrect
underline on 43_scan145 line11, the missing empty TikZ grid cell on 43_scan178,
and the added `column sep=small` attributes in two diagrams on 70_scan104.
The English now follows the supplied French in each case. In particular, the
source's unmatched parenthesis on 43_scan059 is retained rather than silently
corrected. Mathematical or linguistic source slips are separately listed in
`suspects.tsv`; that list does not authorize corrections in the page files.

No scan comparison was made in this review: the scans were not supplied.
Typesetting and page rendering are managed by the parent edition builder,
not certified by this report.


---

# Checker exceptions: cotes 77, 83 and 121

The unchanged supplied `source/tools/check_pages.py` was imported by
`validate_pages.py` and run on all **434** assigned pages. The result is **20
flagged pages**, all in its formula comparison, and **zero line-count
differences**. Page marks, transcription-mark counts, drawing skeletons and
brace balance agree. The complete untruncated removed/added formula counters,
raw source spans and their physical line ranges are in `checker_details.json`;
`checker_report.tsv` records every page.

These flags are not all defects in the French. The checker uses regular
expressions and a limited whitelist of word signs. Its formula comparison
occasionally detects a required translation of a word sign or superscript
abbreviation, or crosses a mathematical boundary incorrectly. The explicit
rules requiring those words to be translated take precedence over making that
heuristic return zero. Neither the checker nor the source French has been
altered to conceal the flags. All remaining actual mathematical tokens in the
listed spans are preserved.

| Page | Source line(s) | Exact difference and cause |
|---|---:|---|
| 77_scan013 | 19, 21 | The deleted `$=$ par` becomes `even by`; the display's `\text{et }=\text{ par}` becomes `\text{and }\text{even by}`. Both equals signs are the author's word sign for *même*, not an equality. The sign embedded in a larger display is not recognized by the checker whitelist. |
| 77_scan043 | 17 | `\text{de l'ens à $n$ él}` becomes `\text{of the set of $n$ elements}`. The nested `$n$` in a text macro causes the regex to compare a fragment beginning `$él...` with `$elements...`. The displayed determinant is unchanged. This is a parser limitation, not a new source defect. |
| 77_scan104 | 9 | `loc$^{\mathrm t}.$` and `project$^{\mathrm t}$` become `locally` and `projectively`. The detached superscript endings are words, not mathematical powers. |
| 77_scan110 | 5 | `abs$^{\mathrm{mt}}$` becomes `absolutely`. The masked superscript is not accepted by the limited whitelist. |
| 77_scan129 | 55, 66 | `$=\ \frac{1}{2}$ simple` becomes `even semisimple`; `g$^{\mathrm{de}}$ diff` becomes `great difference`. These are the specified word signs and a superscript abbreviation. |
| 77_scan130 | 11 | `\mathrm{def}^{\mathrm n}` becomes `\mathrm{definition}`. The extra superscript ending disappears from the larger displayed expression; the equality, group names and arrows remain unchanged. |
| 77_scan134 | 12 | `\text{soit tot.}^{\mathrm t}` becomes `\text{is totally}` inside the display beginning at line 10. Only the word ending disappears. |
| 77_scan142 | 14, 20 | `ex.ct$^{\mathrm{mt}}$` becomes `exactly`; `En $\overline{\mathrm m}$ temps` becomes `At the same time`. The uncertain superscript punctuation on *car* at line 20 is retained; it is not treated as an abbreviation. |
| 77_scan145 | 13–17 | The regex mistakes the second backslash of the layout command `\\[-.5ex]` for a display opener. It then treats intervening French prose (*Supposons*, *Alors*) as mathematics. The spacing command and following orthogonal-group formula are identical in both languages. |
| 77_scan149 | 2 | `lui-$$\overline{\mathrm m}$$` becomes `itself`. The double-dollar spelling of the word sign is outside the checker's whitelist. |
| 83_scan032 | 36 | `le $2^{\mathrm e}$ membre` becomes `the right-hand side`. The French ordinal belongs to the ordinary phrase *second side*, not a numerical formula. The exponent 2 of the lambdas mentioned in the same margin is retained. |
| 83_scan041 | 20 | `maint$^{\mathrm{nt}}$` becomes `now`. Only the detached word ending is removed. |
| 83_scan053 | 20, 45, 52 | The two standalone barred-m signs become `the same` / `likewise`; the barred-m in the display beginning at line 51 becomes the translated word within the existing text macro. The mathematical compositions remain identical. |
| 83_scan054 | 4, 19, 37, 44 | Three `\text{et de }\overline{\mathrm m}` expressions become the words `and likewise` in their displays; `le $=$` becomes `the same` in the underlined phrase. The source signs embedded in larger displays are not whitelisted. |
| 83_scan069 | 9 | `$\overline{\mathrm m}\mathrm{s}$` becomes `same`. The plural suffix is a word ending; the checker sees a different masked formula. |
| 83_scan103 | 2, 14 | `la $=$ valeur` becomes `the same value`; `$\overline{\mathrm m}\text{s}$` becomes `same`. The plural spelling is not accepted by the sign regex. |
| 83_scan105 | 30 | Both the deleted `$\overline{\mathrm m}\text{s}$` and the active `$=\text{s}$` become `same`, with all deletion and uncertainty marks preserved. |
| 83_scan119 | 4 | `\text{de }\overline{\mathrm m}` becomes `\text{likewise}` inside the array beginning at line 3. The discriminants and their target line modules are unchanged. |
| 83_scan203 | 23–35 | The regex mistakes `\\[.8em]` in the diagram for a display opener, continues through the drawing and into the marginal note, and compares the ordinary word `avec` with `with`. The drawing code and every formula in that span are preserved. |
| 121_scan037 | 5 | `\inserted{$1^{\mathrm{re}}$}` becomes `\inserted{first}`. The ordinal belongs to the phrase *first letter*, not a mathematical expression; the insertion remains. |

## Source syntax defects deliberately restored in the English

The original English had silently repaired a few source formulas. The audit
restored the source spelling, as required, rather than passing off those
repairs as translation. In particular:

- **83_scan043, line 6:** the source's `(\{i,j,k,l\}=I\}` closing sequence is retained. The final escaped brace does not match the opening parenthesis.
- **83_scan066, line 31:** the duplicated `\left\left\{` in the source is retained.
- **83_scan139, line 37:** the source has `(2z'-b)^2`, although the surrounding calculation suggests `b'`; the earlier English prime was removed to restore the source. This is a mathematical/source-reading issue, not a TeX syntax repair.

The reader builder may make separately logged compilation-only repairs in its
masters. Such repairs must not be copied back into these diplomatic page files.
Other mathematical inconsistencies and proposed readings are listed in
`suspects.tsv`; none was silently repaired in `english_new`.
