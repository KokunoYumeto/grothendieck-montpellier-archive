# The algebraic geometry of Alexander Grothendieck and its development

This folder holds the series built on the archive: a reference work, in several parts, on algebraic geometry as Grothendieck's
programme outlines it. What he worked out and sketched, what has been proved since by others and by us, and the history of the ideas,
with every result of ours printed with its complete proof. The parts follow the books of his Montpellier manuscripts:

| Part | Title | Subject |
|---|---|---|
| D | The View from the Gate | the *Esquisse d'un programme* as a map |
| I | Through the Trenches of the Elements | schemes, group schemes and cohomology after EGA IV |
| II | The Climb to the Motives | crystals, cycles, the standard conjectures and motivic Galois groups |
| III | The Long March through Galois Theory | Teichmüller groupoids, the Galois action and anabelian geometry |
| IV | The Detour through Combinatorial Geometry | maps, regular polyhedra over rings and quadratic forms |
| V | The Crossing of Tame Country | tame topology, stratified spaces and the geometry of forms |
| VI | The Pursuit of Stacks | homotopy types, test categories and derivators |
| W | Notes from the Camp | early work, documents and side roads |

Each part is written in two editions from one source. The CC0 edition, for Hexagon (https://hexagonmath.org), contains no words of
Grothendieck's: his ideas are stated in our own words and notation, and his manuscripts are cited by cote and page in the Montpellier
archive (https://grothendieck.umontpellier.fr/archives-grothendieck/). The reader's edition, in this folder, adds his passages, in French
and in English, each with our commentary.

## What is here (5 December 2026)

- **`tomes/`: the complete work, being written.** Each part is written as tomes, each a long run that states and proves every result of
  ours on its subjects, checking every proof as it is written, with his ideas restated, the theory as it stands, its history and the
  field up to the week of writing. The first two tomes, both of Book II, have been running since 5 December 2026:
  - Tome A, de Rham cohomology, crystals, Barsotti-Tate groups, connections and the divided-power de Rham complex (`tomes/TOME_II_A/`);
  - Tome B, algebraic cycles and the standard conjectures, motives and motivic Galois groups, tensor categories, Hodge theory and
    L-functions (`tomes/TOME_II_B/`).

  Each folder holds the newest checkpoint of its run: the CC0 edition `TOME.pdf`, the reader's edition `TOME_WITH_HIS_TEXT.pdf`, the TeX
  and the short records (new findings, notation, referee's notes, report). These are working manuscripts: the chapters already printed
  are written and checked, and each checkpoint adds chapters until the tome holds every result on its subjects. A tome takes about a week;
  its full inventory and working records come with its final.
- **`first_versions/`: the first versions of every part,** written on 3-4 December 2026, one survey of about 100 to 470 pages per part:
  every page of his manuscripts on the part read, the lines of thought recorded, our results stated and cited to our papers. They are the
  maps of the complete work. Book II's first version went on into drafted units with independent audits; the tomes of Book II start from it.
- **`INDEX.md`:** the newest version of every part and tome, with links to its PDFs and their page counts.
- **`PROGRAM.md`:** the plan: the parts and their tomes, the material of each tome, the rounds and the order.
- **`prompts/`:** the prompts that produced all this (`round1/` for the first versions; `tomes/` for the tomes and Book II's research run).
- **`intake/`:** our reading of each return when it came back.

**How the PDFs are checked.** Before a PDF goes up, its build log is read (no line may run out of the text block by more than 2pt) and
its pages are rendered and looked at. Book V's checkpoint 08 does not pass that check yet, so its PDFs are held back until its run
finishes; its TeX and records are here.

## Who made it

The first versions and the tomes are written by GPT-6 Astra (OpenAI) in ChatGPT Pro mode, from prompts and material assembled by
Claude Opus 5.5 (Anthropic) at effort max, which also reads every return. The results of ours that the texts report come from earlier
research and write-up runs, named in the texts with their models and their checks. No human has checked the mathematics.

## Rights

Our text, everything here except the passages of Grothendieck's, is AI-produced and dedicated to the public domain under CC0 1.0.

The passages of his manuscripts in the reader's editions come from the AI transcription and translation of the Montpellier archive
in this repository. The rights in the original work belong to its author's representatives or heirs. Our transcription, translation,
corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright;
where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates
the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is
published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its
publication here, please open a GitHub issue and we will take it down.
