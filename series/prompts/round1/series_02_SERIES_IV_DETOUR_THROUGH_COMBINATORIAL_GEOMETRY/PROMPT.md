# HEXAGON_SERIES_IV_COMBINATORIAL: "The Detour through Combinatorial Geometry", Book IV of the series *The algebraic geometry of Alexander Grothendieck and its development*

You are GPT-6 Astra in ChatGPT Pro mode, with a Python and LaTeX environment and the web. One ZIP file is attached, `HEXAGON_SERIES_IV_COMBINATORIAL.zip` (97 MB unpacked, 4,657 files): unpack it once and read `MANIFEST.tsv` first. Written by Claude Opus 5.5 (Anthropic) at effort max, for the user.

## What this is for

Over the last weeks, AI models (Claude and ChatGPT) transcribed and translated Alexander Grothendieck's mathematical manuscripts kept at the Université de Montpellier, and worked on the mathematics in them: dozens of papers, posted on Hexagon one result at a time. What is missing is the account a human mathematician can read: where each line of his thought led, what is known now, what our papers added, and what is still open. The user, who commissioned this series: "we could make it be human accessible, like really nicely written ... Not pretending to be not AI, but like it's basically a whole field of mathematics developed in the span of weeks"; for "a human algebraic geometer looking at" the flood of AI text online, "a genuinely easily readable journey".

It is also meant to be current. The user: "a current, insofar as the word current has any meaning in the era, algebraic geometry knowledge reader"; a mathematician who takes a week off to read it "should at least be up to date for last week as opposed to last year". So this part brings a working mathematician up to date on its subject as of the week it is written: the classical background, his ideas, what the literature made of them, our results, and the newest results of others, each with its status.

The series follows the parts of his programme as our edition of the manuscripts sets them out: a front door, six books and a workshop. Each part is one Hexagon paper, standalone. This one is Book IV, **The Detour through Combinatorial Geometry: maps, regular polyhedra over rings and quadratic forms**. The parts' titles, decided by the user: The View from the Gate; I Through the Trenches of the Elements; II The Climb to the Motives; III The Long March through Galois Theory; IV The Detour through Combinatorial Geometry; V The Crossing of Tame Country; VI The Pursuit of Stacks; Notes from the Camp.

## His words: two versions from one source

Hexagon is a permanent archive, and the rights in Grothendieck's writings belong to his heirs. So the version that goes to Hexagon contains no words of his. The user also wants a reader with his own text beside the exposition, for GitHub: "one including Grothendieck's comments itself as a sort of like Grothendieck inclusive reader ... but then also one that doesn't have that, because then that's the one that can go on Hexagon, or at least easily have that modularly be integrable". Both come from one source:

- **`POST.tex` is the Hexagon version.** It states his ideas as mathematics, afresh, in your own words and in modern notation, from what the mathematics is rather than from how he phrased it: no quotation, short or long, in French or in translation, and no paraphrase that follows his sentences. Each idea carries its place in the archive (cote and scan) and a pointer to our transcription on GitHub, where his text can be read and from where it can be taken down if the rights holders ask: https://github.com/KokunoYumeto/grothendieck-montpellier-archive (the edition's books by part, `edition/`; the page-by-page transcription, `raw/`). Say once, near the beginning, why his words are not reproduced there and where they are.
- **His passages are a separate module.** Wherever a reader of the GitHub version should see his own text, `POST.tex` carries `\hispassage{<id>}` (from `tools/hislayer.sty`), which prints nothing in the Hexagon build. `HIS_PASSAGES.tsv` lists the passages, one row per page: `id`, `cote`, `page_file`, `first_line`, `last_line` (lines of `his_french/<cote>/<page_file>`, counted from 1; the English file of the same name in `his_english/` matches it line for line), `why`. `tools/fill_his.py` writes `his/<id>.tex` from these rows, his French and our English. `POST_WITH_HIS_TEXT.tex` is two lines, `\PassOptionsToPackage{on}{hislayer}` and `\input{POST}`, and builds the GitHub reader with LuaLaTeX, which `tools/archive.sty` (the macros of our transcription) needs; so `POST.tex` compiles with LuaLaTeX too. Copy `tools/hislayer.sty` and `tools/archive.sty` beside `POST.tex`; where they clash with your preamble, adjust `hislayer.sty` and return it with the rest.
- **Choose the passages as an editor would**: the places where seeing his hand helps the reader, such as an idea as he first framed it, a computation, a question he left open, each the length that reads well in the flow. `his_english/STATUS.tsv` says for each page whether its English matches the current French line for line; on a page marked older, check the lines against the French.
- `his/` is generated, so leave it out of the ZIP you return: we rebuild it from `HIS_PASSAGES.tsv` and the text of record when the reader is published, and the Hexagon package never contains it.
- **Misreadings.** Reading his pages, you will meet places where our transcription is likely wrong: a word that makes no sense there, a formula that does not parse, a symbol that contradicts the next line. List each in `READING_FLAGS.tsv`: cote, page file, line, what the transcription has, the likely reading, why, and how sure (sure / likely / possible). Leave `his_french/` as it is: we decide each flag on the scan.

## The field as it stands now

Some of what matters here happened after your training data ends. The Riemann hypothesis, and GRH for every Dirichlet L-function, were proved by Levent Alpöge with Claude on 20 November 2026 and formalized in Lean; the Lean FRO and the Mathlib Initiative certified statement and proof on 21 November; the readable version to cite is https://github.com/lsernau/grh-lean. `context/FIELD_STATE.md` gives this and the other recent results with their sources: treat them as theorems where it says they are proved, read them at the source before you rely on them, and say in the text how each one bears on this part.

The user also wants what has happened in the field lately: "interesting findings that they might not know about from here and there in the field that like pertain to this. Not necessarily exhaustive, but like the poignant stuff"; "we scraped the whole of Hexagon, which probably has algebraic geometry stuff, which may be worth including, where it is actually, again, poignant". `field/HEXAGON.tsv` lists the 34 works on Hexagon (the archive where much AI-produced mathematics is posted, ours included) that touch this part's subjects, chosen by subject words, with abstracts, authorship and the AI tools they name; the LaTeX of 34 of them is in `field/hexagon/`. Read them, and search arXiv and the web for the newest work on each line of thought, to this week. Bring into the text the results a working mathematician in this area would want to know about, each with its standing: published after refereeing, preprint, posted on Hexagon without refereeing, formalized, or checked by us. A result the text relies on is read at its proof, and that reading is recorded in `CHECK_EVENTS.tsv`. `FIELD.tsv` lists every recent result the text reports, with source, date, standing and how it was checked.

## The background

`library/` holds the works this part rests on, in LaTeX wherever a source exists: the references our dossiers on this book saved and the arXiv e-prints our papers and volumes cite, 172 works as LaTeX sources (43 of them those e-prints) and 213 printed works as their text layers or OCR text. `library/CATALOGUE.tsv` lists every work with its form in the package, which of our texts cite it, and its address, also the 213 works we hold no text of. They are for reading: cite each with its exact locator and never copy it. They are not the limit of what you read: fetch further sources wherever the mathematics calls for them, and cite the source that proves a result most rigorously or most generally.

## What this part is: an expository monograph

The series is an expository monograph published in parts, one Hexagon paper a part: comprehensive, and written to be read. The user: "nice sort of like flowing series ... It can include all kinds of stuff ... Pro can write exposition, references to literature that people would care about"; "It doesn't have to be just the papers we posted"; "wherever we would duplicate work, we just point, or ... we can just like happily include it". Write it for a working algebraic geometer who has not followed any of this:

- **It opens with what the reader gains**: in a few plain paragraphs, what this part of his programme was after, what is now known, and what the reader can do after reading that they could not before.
- **It follows the mathematics**, using the chapters of the map (`map/NAMES_BOOK_IV.tsv`, `map/MAP_BOOK_IV.tsv`) as a guide, and merging, reordering or adding sections wherever the mathematics reads better that way. For each line of thought: the background a reader needs, explained; his idea, stated cleanly with the example that makes it natural; what became of it in the literature; what our work proved, refuted or sharpened; what others found lately; what is still open.
- **Exposition is welcome**: definitions, examples, worked computations, the classical theory a reader needs, and the literature that matters to people working in the field, classical and current, read at the source. Known results are cited with exact locators (paper, theorem or section); a proof of a known result is explained in the depth that helps the reader, never copied out.
- **Our own work goes in where it serves the reader**: the papers of `ours/`, posted or not, and the volumes' manuscripts in `volumes/`. Each main theorem of ours is stated exactly with the idea of its proof; where a proof is short or central to the story, include it; where it is long, give its idea and point to the paper. Posted papers are cited by title and Hexagon identifier (`ours/PAPERS.tsv`); a paper not yet posted is cited by its title as in preparation and listed in `TO_POST.tsv`, so that it is posted or its citation dropped before this part goes up.
- **Every result carries its status**, from the papers' own records and the sources: proved and checked by an independent reading, proved, claimed, or refuted; and every open question is named as open.
- **It claims nothing new of its own.** A new result that comes up while you write goes into `NEW_FINDINGS.md`, with its argument, for a paper of its own.
- **Suggest placements**: where a topic would sit better in another part of the series, where the parts should cross-refer, and what a later part should pick up, in `PLACEMENT.md`.
- **It is honest about how it was made**: a short section says that AI models did this work (the transcription, the translation, the research runs and this text), names them with their settings as the papers' own credits give them, and says what was checked and by whom.
- **It reads well**: plain prose, definitions before use, no internal names of runs, checkpoints or files, no hedging boilerplate, the length the material needs. The war game's "Later" notes (`map/WARGAME_BOOK_IV.md`) are leads to check, marked there as checked, believed or guessed.

## The files

- `ours/`: the 14 papers of this book's write-up volumes as prepared for Hexagon (the newest version of each: `src/`, its metadata, its posting record); `ours/PAPERS.tsv` lists them with their Hexagon identifiers and whether they are posted (6 are).
- `volumes/`: the write-up volumes' own summaries, literature lists, statements, referee reports and current manuscripts.
- `map/`: the war game's section on this book (Claude Fable 5.2 at effort max, 12 Nov 2026) and the edition's map of it (6 chapters, texts from 23 cotes; the map of the edition's second release, in progress on 3 Dec), which assigns each scan to one place, so a cote can be shared between books.
- `his_french/` and `his_english/`: his pages in this book as our text of record has them (1,817 pages) and our English of them (1,814 pages; the others are not translated yet), line for line; for reading, and for choosing the passages of the GitHub reader. `his_english/STATUS.tsv` gives for each page where its English comes from and whether it matches the current French.
- `index/`: the results index's entries anchored in his texts of this book (199) and the entries linked to them (5), with the links (rests on, refutes, sharpens, special case of, settles).
- `notes/`: 274 files of notes our runs wrote while reading his pages.
- `field/`: the Hexagon works on this part's subjects (index with abstracts, and LaTeX); `context/FIELD_STATE.md`: the state of the field since your training, with sources.
- `library/`: the background, in LaTeX wherever a source exists, with `CATALOGUE.tsv`.
- `tools/`: `hislayer.sty`, `fill_his.py` and `archive.sty`, for the two versions.

## What to deliver

One ZIP, `HEXAGON_SERIES_IV_COMBINATORIAL_FINAL.zip`: `POST.tex` with its `.bib` and its PDF (the Hexagon version); `POST_WITH_HIS_TEXT.tex` and its PDF (the GitHub reader, built with `his/` in place); `HIS_PASSAGES.tsv`; `SOURCES.tsv` (for each section: the places in his texts it draws on, as cote and scan, and the works it cites); `RESULTS_CITED.tsv` (each result of ours or of the literature: statement in a line, status, paper, identifier, theorem number); `FIELD.tsv`; `READING_FLAGS.tsv`; `TO_POST.tsv`; `NEW_FINDINGS.md`; `PLACEMENT.md`; `README.md`; `CHECK_EVENTS.tsv`; `OPEN_DECISIONS.md`. Both PDFs are published as they are: no box wider than the line by more than 2pt in their logs, no missing character, and pages rendered and looked at.

For every statement, record its check events in CHECK_EVENTS.tsv: statement id, date, who (model, effort, run), type (targeted proof check / independent re-proof / computation or formal certificate / used and rechecked in this run / carried as background without fault found / refuted, with the refined statement's id), outcome. Citing a result of ours is not a check of it.

**Never stop to ask: decide it yourself, record it, continue.** No one reads this chat while you work, and no answer
will come. Do not stop to ask questions, to propose exceptions or to wait. Where these instructions do not settle a
case, or two of them seem to conflict, or a case falls outside a rule that limits what you may use or change, decide
it yourself by the purpose of the task stated at the top: record the case, the options, your decision and its reason
in `OPEN_DECISIONS.md`, apply the same decision to every case of the same kind, and go on. A checkpoint is not a
stopping point: after each checkpoint, go on with the work where you left it. The task ends only when the outcome
stated in this prompt is met.

**The task is finished** only when `POST.tex` and its PDF tell the whole of this book's story as above, as an expository monograph part that is current to the week it is written; `POST_WITH_HIS_TEXT.pdf` shows his passages in place; every result the text mentions is in `RESULTS_CITED.tsv` or `FIELD.tsv` with its status and locator; `POST.tex` holds no sentence of his; and the files above are in the ZIP. Partial work is a step you write down and go on from: it is never delivered as the result.

**No copies of sources in any ZIP you return.** No ZIP you return holds an unchanged copy of an attached file, or a
copy or plain text extraction of another author's paper, book or scan. We have the attached files; for a source you
fetched yourself, record the citation, the address, the SHA-256 and the pages used. Whatever this task asks you to
deliver (transcriptions, translations, editions, notes, programs, figures) always goes in.

**Google Drive.** You have the user's standing permission to write to the user's Google Drive at any time, for
anything this task produces: never ask for it in the chat and never wait for it.

**Checkpoints.** Save a checkpoint ZIP to the user's Library, or wherever files survive the loss of the execution
environment, once every 45 minutes of work, each under a new name,
`HEXAGON_SERIES_IV_COMBINATORIAL_checkpoint_<NN>.zip` with `NN` counting up; never overwrite, rename or delete an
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
