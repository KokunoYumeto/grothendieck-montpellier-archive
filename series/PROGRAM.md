# The algebraic geometry of Alexander Grothendieck and its development: the program

Written 4 December 2026, 17:3x UTC, by the session that owns the series from today (Claude Opus 5.5 at effort max; handed over by the
archive session on 4 December, 17:19 UTC). The tome definitions in machine form: `tomes.py` beside this folder.

## 1. What the work is

A complete reference work on algebraic geometry as Grothendieck's programme outlines it, as set out on 26 November, 3 December and
4 December. It holds three things:

1. what Grothendieck worked out or sketched, on every topic of the programme, stated in our own words with his manuscripts cited by cote
   and page;
2. all of our results on those topics, each printed with its complete proof;
3. the modern work and the history: who proved what after him, where, and the field up to the week of writing.

It is written as **tomes**, each a long ChatGPT Pro run of about a week on the model of the S6 papers (S6_08 and S6_10: 2,500 pages over
the series, one paper of about 1,800). A tome has the length its material needs: Book II's volumes alone hold about 2,000 pages of
papers, before his ideas, the theory as it stands and the history.

**What it is for.** The AI-integrated Stacks that main is building is where people look up a single lemma or theorem; a tome is what
someone reads to learn a subject. So a tome reads in order, as a book, and is also searchable: an interlinked PDF with every result labelled, a New findings section at the front with the page of every
proof, and each chapter opening with its main results in a few lines each.

**How it is made reliable.** As for the S6 papers, Pro works through the mathematics while it builds the text: a tome run re-derives every proof it prints, reruns every computation a proof rests on, has each main theorem re-proved from its
statement by a separate worker, and records each check as what it was. Status labels are records of those checks, not the mechanism.

**Two editions from one source.** The CC0 edition goes to Hexagon: no words of his, his manuscripts cited by cote and page in the
Montpellier archive, never naming our transcription or the other edition. The reader's edition goes to GitHub: the same text with his
passages (French and English) and our commentary on each. One LaTeX switch (`tools/hislayer.sty` v2) makes both.

**What a tome is not:** a survey that cites our papers for the proofs (the first versions of 3-4 December, 96-314 pages per part); a
copy of the volumes in their run order; a rewrite of EGA and SGA (section 6, decision a).

## 2. How a tome is written

The prompt follows the S6 paper prompts and our write-up prompts that produced the 1,700-page volumes:

1. **The inventory first:** one row for every result of ours on the tome's subjects (the volumes' INVENTORY.tsv, the index entries
   assigned to the tome, our Hexagon papers, the research-directions return of its part), for every idea of his that the first version
   recorded (IDEAS.tsv), and for every known result the exposition rests on. It is the measure of completeness.
2. **The chapters, one by one, each complete before the next.** A chapter opens with its main results at two depths (the result and the
   mechanism that makes it true; then its proof in three to seven steps). Then: his ideas on the topic, restated, with cote and page; the
   theory as it stands, known results stated exactly with locators and the idea of their proofs; our results with complete proofs,
   checked as they are written; the history of each idea; what is open, with the strongest proved reduction. Results whose proofs still
   have a gap go to a separate, plainly headed part with the gap stated.
3. **The tome together:** one notation, cross-references, the New findings section, the index of results, both editions built and
   every page looked at.

Known results are cited with exact locators and the idea of their proof, not proved again, except in a form their sources do not state
(the S6_10 lesson: re-proving classical material made the S6_09 papers unreadable). Our re-derivations of known results stay in our
papers, which are public. Foundations are cited to EGA, SGA and the Stacks project by locator and tag.

What carries over from the first versions: their outlines, the reading of every page (READING.tsv), the ideas (IDEAS.tsv), the
literature and the field (LITERATURE.tsv, FIELD.tsv), the results they cited (RESULTS_CITED.tsv) and the suspected misreadings of our
transcription (READING_FLAGS.tsv, which go to the archive session's text of record). The tome reads his pages where it restates an
idea or chooses a passage, and does not read every page again.

## 3. The parts and their tomes

Twelve tomes. His pages are counted by the edition's map (ARCHIVE_EDITION_2 checkpoint 23); index entries by `tomes.py` over the
results index of 3 December (proved: theorems, propositions, lemmas and the like; claims: statements recorded by readings and dossiers;
"in a volume" means a write-up volume's inventory took the entry in).

| Tome | Title and subject | His chapters (pages) | Our volumes (pages of papers) | Index entries: proved / claims (never processed) | First version | Material |
|---|---|---|---|---|---|---|
| **D** | *The View from the Gate*: the *Esquisse* as the map of the whole work | D.1 (116) | none of its own; its research (the *Esquisse* reading, 1,246 entries) went into the Tower volume | 10 / 1,236 (41) | 167 pp | written last, from the other tomes |
| **I.A** | *Through the Trenches of the Elements*, A: schemes, descent, representable functors, duality and étale cohomology after EGA IV | I.0, V, VI, IX, X, XI (1,788) | Schemes (316 + 414; next stage waiting) | 2,411 / 6,095 (599) | running (checkpoint 03) | waits for the Schemes next stage (fork 3, 02b) |
| **I.B** | A, B: group schemes, torsors, Picard schemes, Jacobians and abelian schemes | I.VII, VIII (903) | Picard (773), Groups and lattices (316; continuation waiting) | 890 / 5,052 (1,329) | as I.A | waits for the groups and lattices continuation (fork 3, 02f) |
| **II.A** | *The Climb to the Motives*, A: de Rham cohomology, crystals, Barsotti-Tate groups, connections, the divided-power de Rham complex | II.1, 2, 3, 9 (1,168) | Crystals (867) | 3,370 / 3,527 (2,521) | 96 pp (pilot); second version running | **ready** |
| **II.B** | B: cycles and the standard conjectures, motives and motivic Galois groups, tensor categories, Hodge theory, L-functions and heights | II.4, 5, 6, 7, 8 (1,038) | Motives (24 papers, 881), Hodge on abelian varieties (274) | 3,476 / 4,960 (3,327) | as II.A | **ready** |
| **III.A** | *The Long March through Galois Theory*, A: Teichmüller groupoids, the Grothendieck-Teichmüller group, the Galois action on the tower | III.1-7 (1,182, and the *Longue Marche* edition) | Tower (12 papers accepted, 669 pp; continuation waiting) | 1,719 / 7,804 (2,725) | 180 pp | waits for the Tower continuation (fork 3, 02e) |
| **III.B** | B: anabelian geometry, full faithfulness, sections and the section conjecture | III.8 (136) | Sections (702 + 729), Selmer-Ogg (1,422 in its final, versions included) | 1,314 / 4 (0) | as III.A | **ready** |
| **IV** | *The Detour through Combinatorial Geometry*: maps, regular polyhedra over rings and finite fields, cyclotomy, quadratic forms | IV.1-6 (1,819) | Combinatorial (219 in its final) | 851 / 4,955 (3,618) | 111 pp; second version running | ready; most claims never processed |
| **V** | *The Crossing of Tame Country*: tame topology, pseudolines, stratified spaces and topoi, the geometry of forms | V.1-5 (1,293) | Stratified (214; next stage waiting) | 695 / 3,348 (2,297) | running (checkpoint 03) | waits for the Stratified next stage (fork 3, 11b) |
| **VI.A** | *The Pursuit of Stacks*, A: homotopy types as small categories, test categories, modelizers, *Pursuing Stacks* | VI.1-5 (1,404) | Homotopy (277 at checkpoint 11; papers stage unsent) | 2,664 / 3,358 (1,480) | 314 pp | waits for the Homotopy papers (fork 3, 16) |
| **VI.B** | B: derivators, the manuscript and its place in today's theory | VI.6, 7 (2,161) | the *Dérivateurs* companion runs (in the Homotopy volume's inventory) | 950 / 3,673 (2,386) | as VI.A | ready in material |
| **W** | *Notes from the Camp*: functional analysis, documents and side roads | W.1-3 (1,039) | none | 0 / 0 | running (checkpoint 03) | no research of ours; last |

Book II splits along its own chapters: the crystalline and de Rham chapters (II.1-3 and II.9, where the divided-power de Rham complex
lives) and the chapters on cycles, motives, tensor categories and arithmetic (II.4-8). Entries go to a tome by their volume, then by
their source, then by their subject area. An entry whose subject turns out to belong to the other tome is printed where it was assigned
and marked in the inventory; the revision round moves it.

The material each tome's package carries: the papers of its volumes in LaTeX with their inventories, referee reports and check
events; our Hexagon papers on its subjects; the index entries assigned to it, with their text; his pages of its chapters (French and our
English), the edition's map and names; the first versions' records; the research-directions return of its part when there is one; the
literature in LaTeX where a source exists (EGA, SGA and FGA included); the Hexagon works on its subjects; the Riemann-hypothesis pack.

## 4. The rounds

0. **First versions (3-4 December, done).** One survey per part. They are the maps. On GitHub since 4 December 17:3x UTC:
   https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/main/series (`first_versions/`).
1. **Research directions, per part.** A run over the claims of the part that no research took further: the open questions in them, sorted
   and pushed, and the results with proofs that no volume took in, placed. Book II's is built (5,848 claims, 1,799 unplaced results;
   `TO_SEND/PRO/00_Hexagon_series/01_...`). IV (3,618 claims), VI (3,866), V (2,297), III (2,725) and I (1,928) follow when the user wants them. Their results
   enter the tomes.
2. **The tomes.** Twelve runs, in the order of section 5.
3. **Review and revision.** For each tome: our reading; Pro's review of the exact text (the rule of 2 December); the posting gates
   (literature check, outgoing gate); entries moved between tomes; a revision run where the review asks for one.
4. **Publication.** The CC0 edition on Hexagon (one post per tome, or per volume of a tome if Hexagon's size limits require); the
   reader's edition on GitHub with his passages filled from the archive edition's final text. Raw outputs go to GitHub as they come.
5. **Kept current.** The field section of each tome refreshed every few weeks.

## 5. The order

Pro slots: the archive's French and English text goes first. The series takes slots after it, or where the user
frees one.

1. **RESEARCH_DIRECTIONS_II** and the **two tomes of Book II** (II.A, II.B), built today: `TO_SEND/PRO/00_Hexagon_series/` 01, 02 and 03.
   The tomes can start before the research-directions run has returned: its results then reach them by telegram.
2. **III.B** (its volumes are final) and **IV** (with its research directions first: most of its claims were never processed).
3. **VI.B** (the *Dérivateurs* material is complete).
4. As fork 3's volume runs come back: **I.B** (02f), **I.A** (02b), **III.A** (02e), **V** (11b), **VI.A** (16). Each of these volume
   runs is the proof-checking stage for its results, as S6_09 was for the S6 papers; the tome is the stage that S6_10 was.
5. **W**, then **D**, which is written from the finished tomes: the programme as a whole, each theme with the tome that develops it, and
   the New findings of the whole series.

At one tome per slot-week, the twelve tomes need about twelve slot-weeks. What is done before the untracked Pro window ends depends on
the slots the archive text leaves; the order above puts first what is ready and what exists nowhere else.

## 6. Decisions

a. **The published foundations (EGA I-IV, SGA 1-7, FGA) as CC0 tomes of their own.** My recommendation: not now. The tomes cite them by
   locator and Stacks tag, Book I covers what came after EGA IV, main's AI-integrated Stacks covers the lemma-level foundations, and our
   EGA/SGA editions are public. A CC0 rewrite of the foundations (about eight more tomes) comes after the programme's tomes, if compute
   remains. The user's to decide.
b. **Linking each result to the results library** (main's answer, 4 December ~17:3x UTC). The key is the eid; the library gives each
   result a frozen number n.j and a page. Each tome prints "results library n.j" beside every result of ours that has one, linked to
   its page, cites a merged entry's survivor, and delivers `LIBRARY_LINKS.tsv` (eid, library number, tome, label, theorem number,
   page), from which the library's pages link back to the tome. The library holds the proofs and the per-result record; the tomes
   add the order by subject, the ideas of the proofs, his ideas restated with their cotes, one notation, the examples, the history
   and the route for a reader getting read in.
c. **Hexagon's size.** A tome of 2,000 pages may exceed what one Hexagon post can carry; then it goes up as consecutive volumes of the
   same tome, each standing alone with its own New findings.
d. **The Fermat sections paper** (in III.B's material) is held from posting at an author's objection; the tome may state and prove its
   results, and its posting waits for that question to be settled.

## 7. Carried over

- C180, the intake of the parts' first versions: III, D, VI and I are in (intake notes in `TO_SEND/PRO/14_Hexagon_series_work/intake/`);
  V and W (checkpoint 05), the second run of II (checkpoint 10) and the second run of IV (silent since 14:33 UTC) are still out.
- C188, the round-2 survey prompts (10, 12, 13): dropped. They stay in `held_survey_shape_20261204/` and are not sent.
