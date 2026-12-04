# HEXAGON_SERIES_IV_COMBINATORIAL_2, continued from checkpoint 09: "The Detour through Combinatorial Geometry", Book IV of the series *The algebraic geometry of Alexander Grothendieck and its development*

You are GPT-6 Astra in ChatGPT Pro mode, with a Python and LaTeX environment and the web. One ZIP file is attached, `HEXAGON_SERIES_IV_COMBINATORIAL_2_CONTINUE_CP09.zip`: unpack it once and read `MANIFEST.tsv` first. It holds every file of the run's first ZIP, `HEXAGON_SERIES_IV_COMBINATORIAL_2.zip`, as sent, and that run's checkpoint 09 in `checkpoint_09/`. Written by Claude Opus 5.5 (Anthropic) at effort max, for the user.

## This run continues an earlier one

This task was begun by an earlier run of this same prompt, which stopped after its checkpoint 09 (written 04:06 UTC on 4 December 2026); that checkpoint is in `checkpoint_09/`. What it holds stands:

- Part A, complete: `READING.tsv` has a row for every one of the 2,134 pages, with `READING/<cote>.md` for each cote.
- Part B, complete: `OUTLINE.md` and `OUTLINE_ASSIGNMENTS.tsv` assign every row of the five records to a unit of the book; the records stand at 306 lines of thought (`IDEAS.tsv`), 111 results (`RESULTS_CITED.tsv`), 98 works (`LITERATURE.tsv`) and 103 works of the field (`FIELD.tsv`, with `SEARCHES.tsv`).
- Part C, begun: 17 units drafted in `chapters/` (001-010, 015-017, 102, 104-106), with the readers' notes and inserts.

Take those files as the work so far: copy them into your working tree and go on from there. No page is read again and no record row is written again; what was done is checked, not redone.

What is left: Part C for the remaining units of the outline, each whole and audited as the outline says, then Parts D and E as stated below, and the final ZIP.

Number your checkpoints from 10: the first checkpoint of this run is `HEXAGON_SERIES_IV_COMBINATORIAL_2_checkpoint_10.zip`. The final ZIP keeps its name, `HEXAGON_SERIES_IV_COMBINATORIAL_2_FINAL.zip`.

## What this is for

Over the last weeks, AI models (Claude and ChatGPT) transcribed and translated Alexander Grothendieck's mathematical manuscripts kept at the Université de Montpellier, and worked on the mathematics in them: dozens of papers, posted on Hexagon one result at a time. What is missing is the account a human mathematician can read: where each line of his thought led, what is known now, what our papers added, and what is still open. The user, who commissioned this series: "we could make it be human accessible, like really nicely written ... Not pretending to be not AI, but like it's basically a whole field of mathematics developed in the span of weeks"; for "a human algebraic geometer looking at" the flood of AI text online, "a genuinely easily readable journey". It is meant to be current: a mathematician who takes a week off to read it "should at least be up to date for last week as opposed to last year".

The series is an expository monograph in parts, one Hexagon paper a part, following his programme as our edition of the manuscripts sets it out: a front door, six books and a workshop. This part is Book IV, **The Detour through Combinatorial Geometry: maps, regular polyhedra over rings and quadratic forms**. The parts' titles, decided by the user: The View from the Gate; I Through the Trenches of the Elements; II The Climb to the Motives; III The Long March through Galois Theory; IV The Detour through Combinatorial Geometry; V The Crossing of Tame Country; VI The Pursuit of Stacks; Notes from the Camp.

## What a first run did, and what this prompt does not accept

A first run of this series (Book II, 3 December 2026) came back after about forty minutes with a 96-page survey. By its own record it took his pages "as evidence about mathematics and location" and did not read them through; it gave each of our papers a section and stated most theorems with a sentence of context; and it stopped as soon as every file existed. The first run of this part (Book IV, the same evening, on an earlier form of this prompt) came back the same way after about an hour: 111 pages with 47 theorems, two proofs written out and one worked example. That is the shorter version of this task, and it is not the task. The user: "you can't just ask an AI to do a thing. You have to ... prevent it from doing the cheaper version of the thing you want." So the outcome below is stated unit by unit, each unit with its record, and the part is finished only when every record is complete and the book treats every row as the row says. The first run's text of this part is attached as `draft/`: it is material to use where it is right, not the result.

## The outcome

1. **Every page of his in this book is read.** `his_french/` holds the 2,134 pages of this book as our text of record has them, `his_english/` our English of 2,130 of them, line for line. Read every page, the French beside the English. They include cotes 67, 68, 154, which the map places in other parts, because our papers of this part rest on them: read them like the rest, and say in `PLACEMENT.md` what of them belongs to the other parts. `READING.tsv` has one row per page, with the columns `cote`, `page_file`, `what_the_page_does` (a line in your words, in modern terms), `main_statement` (its main statement or computation restated in modern notation; for a page without mathematics, what the page is, such as blank, cover, list or letter) and `section_or_why` (the section of the book that uses it, or why none does: an earlier draft of another scan, outside the subject). `READING/<cote>.md` gives, for each cote, its mathematics range by range in modern terms: the objects, definitions, constructions, computations, claims and questions, how the pages hang together, and then what our index, anchors, notes and papers say about each range: read those after the pages, to compare, never before them or in their place. Each row is written by whoever read the page, after reading it: rows made by a program from the page text or from our notes are not readings. These records are ours, in your words; they are never published as his.
2. **Every line of thought in those pages is in the book.** A line of thought is an idea he develops over a range of pages. For each: what he was after; the idea in modern terms, with his definitions, constructions and computations redone in modern notation and in your words; the example that makes it natural, worked out in full; what the literature made of it; what our work proved, refuted or sharpened; what others found lately; and what is still open. `IDEAS.tsv` has one row per line of thought, with the columns `id`, `cotes_scans`, `section`, `what_the_reader_learns`, `example_and_what_it_computes`.
3. **Every result of ours in this book is explained.** The results are every row of `index/ANCHORS_IV.tsv`, every main theorem of the papers in `ours/`, and every main theorem of the volumes' manuscripts in `volumes/`. For each: the exact statement; the proof explained (the construction, the key steps in their order, where each hypothesis is used, and why the argument works) so that a specialist can follow it with the paper beside them; the example or computation that shows it, where one exists; its status and locator. The statuses: proved; proved under stated hypotheses, with whether they hold where the result is used; claimed; refuted, with the counterexample and the corrected statement; open. `RESULTS_CITED.tsv` has one row per result, with the columns `id` (for an anchored result, its `our_id`), `statement` (in a line), `status`, `paper`, `identifier`, `theorem` (its number), `section`, `key_step` (the key step of its proof, in a line).
4. **The literature each line rests on is explained.** For each line of thought: the classical theory a reader needs, from definitions, with its main theorems and the ideas of their proofs; and the later work that carried the line further, classical and current, each read at its source (`library/` and the web) and cited with its exact locator. `LITERATURE.tsv` has one row per work, with the columns `work`, `statement_used` (with its number and page), `section`, `where_read` (library path or address).
5. **The field is current to this week.** Every work in `field/HEXAGON.tsv` is read and decided: in the book (which section) or not (why). For each line of thought, arXiv and the web are searched for the newest work, and each search is recorded (query, date, what was found, what went into the book). `FIELD.tsv` has one row per work considered, with the columns `source` (for a Hexagon work, its identifier), `date`, `standing` (published after refereeing, preprint, posted on Hexagon without refereeing, formalized, checked by us), `decision`, `section_or_why`, `how_checked` (how the text's reliance on it was checked). In every record a section is named by its `\label` in `POST.tex`, such as `sec:crystals`.
6. **Both versions are built**: `POST.tex` for Hexagon, with no words of his, and `POST_WITH_HIS_TEXT.tex` for GitHub, with his passages (`HIS_PASSAGES.tsv`; the section "His words" below).

**Not acceptable**, each of these leaves the part unfinished:

- his pages described from our notes or papers instead of read; a sample of pages read;
- a range of pages summed up in a sentence. Two sentences of the first run show the kind: "The manuscript also examines determinant and Chern-class expressions for transforms of line bundles." and "These formulas explain why the manuscript's tables of intersections and its questions about categories belong to one construction." Each names a topic and moves on. The full version says which expressions, for which bundles, what he computes and what comes out, redone in modern notation, with the example worked, and how it leads to the next step;
- a survey of our papers: one section per paper, or a paper's abstract set into the text;
- a theorem stated and pointed to its paper, its proof not explained;
- an example named instead of worked;
- a record row with a field left empty or filled with a placeholder, or an item dropped without a row;
- a plan, an outline or a description of the work in place of the work;
- the text cut to a length: the book is as long as its units take, and every unit is written in full.

**What stays out**: re-proofs of classical results (explain the ideas of their proofs and cite them at their locators); our long proofs copied line by line (explain them as item 3 says and cite the paper for the details); history without its mathematics; a result stated again in a later section (state it once and refer back).

**The scale.** The reading is 2,134 pages; the results are the 5 anchors and the main theorems of 14 papers and of the volumes' manuscripts; the field is 34 works. Plan the work for that.

## How to work, in this order

- **Part A, reading.** Cote by cote in the order of `map/MAP_BOOK_IV.tsv`: read every page, write `READING/<cote>.md` and the cote's rows of `READING.tsv` before the next cote, and list suspected misreadings in `READING_FLAGS.tsv` as you meet them. Every checkpoint carries what is read so far.
- **Part B, the plan.** `OUTLINE.md`: the book's sections in order, each with the lines of thought, page ranges, results, literature and field items it treats; every row of the five records assigned to a section.
- **Part C, writing.** Write the first section in full and audit it as Part E does before writing the rest; then every section to that standard, from the outline, each whole before the next, the records filled as it is written. Whoever writes a section reads the pages it treats, not only the reading notes. `draft/` gives a first text of many sections: keep what meets the bars above, and rewrite and extend the rest.
- **Part D, the two versions.** `HIS_PASSAGES.tsv`, `his/` written by `tools/fill_his.py`, both PDFs built and every page looked at.
- **Part E, the audit**, by an instance that did not write the section it checks. Every row of the five records checked against the section and the pages: the section exists and treats the row as the row says; where it does not, the section is rewritten and checked again. Then the whole text read twice, as an expert who wants to find the error and as a newcomer who wants the point, and what fails either reading rewritten. Then the final ZIP.

Work in parallel wherever it helps (several instances on different cotes or sections); each unit's record is written by whoever did its work, and Part E covers them all.

## His words: two versions from one source

Hexagon is a permanent archive, and the rights in Grothendieck's writings belong to his heirs, so the Hexagon version contains no words of his. The user also wants a reader with his own text beside the exposition, for GitHub: "one including Grothendieck's comments itself as a sort of like Grothendieck inclusive reader ... but then also one that doesn't have that, because then that's the one that can go on Hexagon, or at least easily have that modularly be integrable".

- **`POST.tex`, the Hexagon version,** states his ideas as mathematics, afresh, in your own words and modern notation: no quotation, short or long, in French or in translation, and no paraphrase that follows his sentences. Each idea carries its place in the archive (cote and scan) and a pointer to our transcription on GitHub, where his text can be read and from where it can be taken down if the rights holders ask: https://github.com/KokunoYumeto/grothendieck-montpellier-archive (the edition's books, `edition/`; the page-by-page transcription, `raw/`). Say once, near the beginning, why his words are not reproduced there and where they are.
- **His passages are a separate module.** Wherever a reader of the GitHub version should see his own text, `POST.tex` carries `\hispassage{<id>}` (from `tools/hislayer.sty`), which prints nothing in the Hexagon build. `HIS_PASSAGES.tsv` lists the passages, one row per page: `id`, `cote`, `page_file`, `first_line`, `last_line` (lines of `his_french/<cote>/<page_file>`, counted from 1; the English file of the same name matches it line for line), `why`. `tools/fill_his.py` writes `his/<id>.tex` from these rows, his French and our English. `POST_WITH_HIS_TEXT.tex` is two lines, `\PassOptionsToPackage{on}{hislayer}` and `\input{POST}`, and builds with LuaLaTeX, which `tools/archive.sty` (the macros of our transcription) needs; so `POST.tex` compiles with LuaLaTeX too. Copy `tools/hislayer.sty` and `tools/archive.sty` beside `POST.tex`; where they clash with your preamble, adjust `hislayer.sty` and return it.
- **Choose the passages as an editor would**, from your reading: the places where seeing his hand helps the reader, such as an idea as he first framed it, a computation, a question he left open, each the length that reads well in the flow. `his_english/STATUS.tsv` says for each page where its English comes from and whether it matches the current French; on a page marked older, check the lines against the French.
- `his/` is generated: leave it out of the ZIP you return. We rebuild it from `HIS_PASSAGES.tsv` and the text of record when the reader is published, and the Hexagon package never contains it.
- **Misreadings.** Where our transcription is likely wrong (a word that makes no sense there, a formula that does not parse, a symbol that contradicts the next line), list it in `READING_FLAGS.tsv`: cote, page file, line, what the transcription has, the likely reading, why, and how sure (sure / likely / possible). Leave `his_french/` as it is: we decide each flag on the scan.

## The field as it stands now

Some of what matters here happened after your training data ends. The Riemann hypothesis, and GRH for every Dirichlet L-function, were proved by Levent Alpöge with Claude on 20 November 2026 and formalized in Lean; the Lean FRO and the Mathlib Initiative certified statement and proof on 21 November; the readable version to cite is https://github.com/lsernau/grh-lean. `context/FIELD_STATE.md` gives this and the other recent results with their sources: treat them as theorems where it says they are proved, read them at the source before you rely on them, and say in the text how each bears on this part. `field/HEXAGON.tsv` lists the 34 works on Hexagon (where much AI-produced mathematics is posted, ours included) that touch this part's subjects, with abstracts, authorship and the AI tools they name; the LaTeX of 34 of them is in `field/hexagon/`. The user: "interesting findings that they might not know about from here and there in the field that like pertain to this. Not necessarily exhaustive, but like the poignant stuff". Results of others that no referee has read are reported as claims with their source and date; a result the text relies on is read at its proof, and that reading is recorded in `CHECK_EVENTS.tsv`.

## The background

`library/` holds the works this part rests on, in LaTeX wherever a source exists: the references our dossiers on this book saved and the arXiv e-prints our papers and volumes cite, 172 works as LaTeX sources (43 of them those e-prints) and 213 printed works as their text layers or OCR text. `library/CATALOGUE.tsv` lists every work with its form in the package, which of our texts cite it, and its address, also the 213 works we hold no text of. They are for reading: cite each with its exact locator and never copy it. Fetch further sources wherever the mathematics calls for them, and cite the source that proves a result most rigorously or most generally.

## How the text reads

Write for a working algebraic geometer who has not followed any of this. The user: "It can include all kinds of stuff ... Pro can write exposition, references to literature that people would care about"; "It doesn't have to be just the papers we posted".

- **It says what it is, first.** It is a reference work, not a result paper: the state of this part's subject on the date it is written, consolidated from his manuscripts, our work on them, Hexagon, the AI laboratories' recent results and the literature, long by design, with the proofs explained. The user: "We intend for this to be a repository of the current knowledge ... it's okay if it's long"; "It's meant to be a place people can, at least for hopefully like a few weeks, reference as like relatively current."
- **Then a section headed "New findings"**, so that the new results are not buried in the exposition: every new result the part reports (ours, and the recent results of others), one line each with its status and the page where its proof is explained (`\pageref`). The user: "If you're just looking for the quick results, these are the new findings. So if you're time constrained, this is what we found. It's interesting. Proof on pages X, Y, Z."
- Then what the reader gains: what this part of his programme was after, what is now known, and what the reader can do after reading that they could not before.
- It follows the mathematics, in the order the outline sets, with the chapters of the map (`map/NAMES_BOOK_IV.tsv`) as the guide; sections are organized by the mathematics, never by our papers.
- Definitions come before use; every construction is shown at work in an example; known results are cited with exact locators and their proofs explained in the depth the reader needs, never copied out; our results are cited by title and Hexagon identifier (`ours/PAPERS.tsv`), a paper not yet posted by its title as in preparation, listed in `TO_POST.tsv`.
- Every result carries its status, from the papers' own records and the sources: proved and checked by an independent reading, proved, claimed, or refuted; every open question is named as open.
- It claims nothing new of its own: a new result that comes up while you write goes into `NEW_FINDINGS.md`, with its argument, for a paper of its own. Placements for other parts of the series go into `PLACEMENT.md`.
- A short section says how it was made: the AI models that did the transcription, the translation, the research and this text, with their settings as the papers' own credits give them, and what was checked and by whom.
- Plain prose, no internal names of runs, checkpoints or files, no hedging boilerplate. The war game's "Later" notes (`map/WARGAME_BOOK_IV.md`) are leads to check at their sources.

## The files

- `his_french/`, `his_english/`: his pages in this book (2,134, and 2,130 with English), line for line, with `his_english/STATUS.tsv`.
- `map/`: the war game's section on this book (Claude Fable 5.2 at effort max, 12 Nov 2026) and the edition's map of it (6 chapters, texts from 26 cotes; the map of the edition's second release, in progress on 3 Dec), which assigns each scan to one place, so a cote can be shared between books.
- `ours/`: the 14 papers of this book's write-up volumes as prepared for Hexagon (`src/`, metadata, posting record); `ours/PAPERS.tsv` lists them with their Hexagon identifiers and states (6 posted).
- `volumes/`: the write-up volumes' summaries, literature lists, statements, referee reports and current manuscripts.
- `index/`: the results index's entries anchored in his texts of this book (292) and the entries linked to them (90), with the links; and `ANCHORS_IV.tsv`, 5 rows pairing results of ours with the place in his texts each answers, extends, corrects or rests on, with its summary.
- `notes/`: 300 files of notes our runs wrote while reading his pages; read them beside the pages, never instead of them.
- `field/`, `context/FIELD_STATE.md`: the field (above). `library/`: the background (above). `tools/`: `hislayer.sty`, `fill_his.py`, `archive.sty`. `draft/`: the first run's text and records of this part. `tools/series_done.py` decides when the part is finished (below).

## What to deliver

One ZIP, `HEXAGON_SERIES_IV_COMBINATORIAL_2_FINAL.zip`: `POST.tex` with its `.bib` and its PDF; `POST_WITH_HIS_TEXT.tex` and its PDF; the records `READING.tsv`, `READING/`, `IDEAS.tsv`, `RESULTS_CITED.tsv`, `LITERATURE.tsv`, `FIELD.tsv`; `OUTLINE.md`; `HIS_PASSAGES.tsv`; `READING_FLAGS.tsv`; `SOURCES.tsv` (for each section: the places in his texts it draws on, as cote and scan, and the works it cites); `TO_POST.tsv`; `NEW_FINDINGS.md`; `PLACEMENT.md`; `README.md`; `CHECK_EVENTS.tsv`; `OPEN_DECISIONS.md`. Both PDFs are published as they are: no box wider than the line by more than 2pt in their logs, no missing character, and every page rendered and looked at.

For every statement, record its check events in CHECK_EVENTS.tsv: statement id, date, who (model, effort, run), type (targeted proof check / independent re-proof / computation or formal certificate / used and rechecked in this run / carried as background without fault found / refuted, with the refined statement's id), outcome. Citing a result of ours is not a check of it.

**Never stop to ask: decide it yourself, record it, continue.** No one reads this chat while you work, and no answer
will come. Do not stop to ask questions, to propose exceptions or to wait. Where these instructions do not settle a
case, or two of them seem to conflict, or a case falls outside a rule that limits what you may use or change, decide
it yourself by the purpose of the task stated at the top: record the case, the options, your decision and its reason
in `OPEN_DECISIONS.md`, apply the same decision to every case of the same kind, and go on. A checkpoint is not a
stopping point: after each checkpoint, go on with the work where you left it. The task ends only when the outcome
stated in this prompt is met.

**The task is finished** only when `python tools/series_done.py <the unpacked package>`, run in the folder of the deliverables after both versions are compiled there, prints `complete`, and Part E and the two readings are done. The program checks that every row is there and whole, that every section a row names is a label of `POST.tex`, that `POST.tex` shares no run of ten words with his pages, and the passages and PDFs; Part E checks that each row is true of the text. Partial work is a step you write down and go on from: it is never delivered as the result.

**No copies of sources in any ZIP you return.** No ZIP you return holds an unchanged copy of an attached file, or a
copy or plain text extraction of another author's paper, book or scan. We have the attached files; for a source you
fetched yourself, record the citation, the address, the SHA-256 and the pages used. Whatever this task asks you to
deliver (transcriptions, translations, editions, notes, programs, figures) always goes in.

**Where to save.** Save every checkpoint and the final ZIP where they survive the loss of the execution environment: in the user's ChatGPT Library or Space. Put them on Google Drive too only if you can do it without any review: never open an auto-review, approval or confirmation window and never ask for permission, because no one is there to answer and an unanswered window ends your turn. If a save to Drive would ask for anything, leave Drive out and save to the Library or the Space.

**Checkpoints.** Save a checkpoint ZIP to the user's Library, or wherever files survive the loss of the execution
environment, once every 45 minutes of work, each under a new name,
`HEXAGON_SERIES_IV_COMBINATORIAL_2_checkpoint_<NN>.zip` with `NN` counting up; never overwrite, rename or delete an
earlier checkpoint, and put no earlier checkpoint ZIP inside a checkpoint. Save checkpoints
once every 45 minutes and at no other time: none after a page, part, section, cote, folder, chapter or reader. If the
workspace comes back empty, restore it from the newest checkpoint and from this conversation before you continue. The
final ZIP holds everything the checkpoints held. A checkpoint is one ZIP holding every deliverable written so far and
everything that documents the work (records, notes, logs, scripts, the report so far), so that a new session can
continue from it and the files attached to this prompt. Leave the attached files themselves out of it, the scans and
sources you were given: we have them. It is never a JSON file, a recovery file, a summary, or an export of the newest
pages only. Each checkpoint zip holds the current deliverables and documentation; earlier checkpoints are not copied
into it. The checkpoints are what keeps the work if this session dies: work that is in no checkpoint is lost.

**If the execution environment fails.** A failed or unavailable environment does not end the task. Retry at intervals
for as long as this session lasts, without writing recovery text into the chat. When the environment is back, restore
your work from your newest checkpoint and the earlier checkpoints its file list names, redo what you had done after
that checkpoint, and continue to the end. Do not write files out in this chat instead: the work reaches us only
through checkpoint ZIPs and the final ZIP.
