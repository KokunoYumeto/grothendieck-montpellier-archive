# Book I.A · Local algebra and schemes

[Text · 1,155 pages](TOME.pdf) · [Reader’s edition · 1,157 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Fourteen chapters from local algebra and schemes through divisors, descent, representable functors, infinitesimal lifting and divided powers to fundamental groups and finite covering categories, and an appendix of findings in published sources. This is a working version, unfinished. The reader’s edition includes passages from the Montpellier manuscripts alongside the exposition.

This is the working version of 15 December 2026. It is made from the writing run's build at its checkpoint 7 of session C7, saved at 20:54 UTC on 14 December 2026, which is in [its own folder beside this one](../SERIES_BOOK_I_C7_checkpoint_07_20261214T2054Z/) with the run's registers. The chapters are the run's text; the changes are listed below.

## What is changed from the run's build

- **The bibliography.** In 196 entries the run's checking notes and other working text (who read a source, against which copy, with which result) are taken out, or its working terms put in plain words; the bibliographic data stays. Another 56 fields, not printed but holding such notes, go to the records. Notes that also state a finding about the source itself (an error or a misprint in it) were decided one by one; such findings stay printed. Two entries that cited the project's own unpublished material are rewritten to say what it is. Every changed field, with the text taken out and the text now printed, is in [`records/TOME_I_A_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv`](records/TOME_I_A_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv).
- **The title page** is the series' title page: book, title and subject, the producer, "No human review" and the date of this version. In the text edition it is followed by the series' front note, in the reader's edition by the run's note on the manuscript passages.
- **Addresses.** Addresses of copies of books put online by others are not printed: in three places the address is replaced by "(the address of the copy read is not printed)". Every citation stays.
- **The runs' working vocabulary.** Record identifiers, the runs' file paths and the names of their workers, runs and stages are no longer printed. In the findings in published sources, the check records are summed up in one sentence that says which model checked the finding and how (201 findings), and 353 sentences on what a check read, what it left open and who found what are kept in plain words. The 388 check records, and 644 sentences that only reported the runs' process (record files, hashes of the copies read, the bookkeeping of reviews), are in [`records/TOME_I_A_RUN_VOCABULARY_20261215.tsv`](records/TOME_I_A_RUN_VOCABULARY_20261215.tsv), with every phrase taken out or replaced. 40 other sentences of the chapters and appendices are put in plain words, and 72 index numbers of the runs' statements are replaced by plain references. What the tome says about the mathematics and about its sources is unchanged. Numbers that the runs ran together with the word before them are spaced after reference words such as "Lemma" and "p." and in dates ("Lemma58.4.1" becomes "Lemma 58.4.1").
- Seven lines of TeX comments that held links to the run's private working documents are taken out.

The run's own PDF was made before it saved its last sources; this build has 23 more pages from those sources (sections 14.41 and 14.42 and findings A.209 and A.210).

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max made this working version: the changes above, the builds and the checks. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` where there are any, and the programs and data the proofs rest on in `code/`. The two PDFs were built from exactly these files with MiKTeX LuaLaTeX, without shell escape (LuaLaTeX, BibTeX, then LuaLaTeX until the references settle; `TEXINPUTS=.;./tools//;`), and a second build from a copy of this folder alone gave the same page counts. [TOME.log](TOME.log) and [TOME_WITH_HIS_TEXT.log](TOME_WITH_HIS_TEXT.log) are their logs, with local folder names replaced.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at the title page, the first page of the bibliography and sample pages: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt, no undefined reference or citation and no Lua error. The document title of each PDF is the tome's title.
