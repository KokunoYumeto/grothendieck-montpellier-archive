# Through the Trenches of the Elements

Book I of *The algebraic geometry of Alexander Grothendieck and its development*. The reference date is 4 December 2026. Start with the Hexagon PDF for the exposition, or the bilingual PDF for the same arguments alongside selected manuscript passages. Proof-page links and archive locators are active in both editions.

## Reading and provenance

The page register identifies each physical leaf and the contribution it makes. Cote reports describe the development across the leaves. The ideas, results, literature and field registers connect mathematical assertions to the book's section labels. The anchor crosswalk retains repeated links between the same research statement and different archive leaves. The field and search registers preserve the date and outcome of each comparison. Individual proof checks and independent reading reports accompany the book. A proposed correction in the flags table awaits comparison with the scan.

The source register lists the archival and mathematical witnesses for each address. The fetched-source register identifies external documents by locator and digest and states where a digest covers a retrieved text representation. The posting register distinguishes unpublished manuscripts from prepared successor versions of published papers. The separate observations and placement notes are editorial records. The package contains no stand-alone manuscript transcription or extracted third-party paper.

## Rebuild

Place this directory beside the supplied corpus directory, named `corpus` in the commands below. The release sources already contain the complete book. Use LuaLaTeX with fontspec, the standard AMS and Latin Modern fonts, the mathematical script fonts, the graphics and TikZ packages used by the archive adapter, and an available Cyrillic font for an excerpt that calls for it. Start in the directory containing `POST.tex`.

```sh
lualatex -halt-on-error POST.tex
lualatex -halt-on-error POST.tex
python ../corpus/tools/fill_his.py HIS_PASSAGES.tsv ../corpus
lualatex -halt-on-error POST_WITH_HIS_TEXT.tex
lualatex -halt-on-error POST_WITH_HIS_TEXT.tex
python ../corpus/tools/series_done.py ../corpus
```

The excerpt generator writes the local `his/` directory. The public source without excerpts can be built on its own. Each standalone source uses its typeset bibliography directly. The accompanying BibTeX file provides reusable citation entries. Working section files and the assembly scripts are included for revision. To regenerate the registers and master source from them, run `python tools/assemble_records.py . ../corpus`, `python tools/assemble_plan.py` and `python tools/assemble_supplements.py` in that order, then rebuild the two editions and repeat the checks. The archive adapter contains local compatibility changes described in the editorial decisions.

The companion literature and field use tables give the individual locator and check for each section when a single work appears at more than one address.

For the independent reading assignments and release checks, see `AUDIT/final-review.md`. The physical-page register includes a digest of each inspected rendering. To reproduce it with PyMuPDF and Pillow, run `python tools/render_review.py POST.pdf renders/POST` and the corresponding command for `POST_WITH_HIS_TEXT.pdf`, then `python tools/verify_release_pages.py . renders`.
