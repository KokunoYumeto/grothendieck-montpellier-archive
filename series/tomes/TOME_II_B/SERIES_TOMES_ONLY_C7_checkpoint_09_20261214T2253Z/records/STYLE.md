# Departures from the common style

- In the plan, chapters still to come use their planned ordinal numbers because no compiled chapter label exists yet; printed chapters and all proof page references use LaTeX references. The forthcoming-subject counts cover the 7,993 literal pending-review statuses, not the separate cumulative undecided census.
- Existing credit paragraphs and statement-specific human provenance have been carried into the common source-credit form where their association is explicit. Older statements without a statement-specific provenance row retain the citations in their existing surrounding prose; those associations are not inferred by an editorial pass.
- Existing historical verification notes in bibliography entries retain their original scope and wording. Cote entries are consolidated to one canonical key, while exact passage dates remain within their locator notes.
- The glossary is an initial concordance for the printed subject blocks. Empty manuscript-notation and manuscript-definition fields mean that this editorial pass makes no new primary-page attribution; they are filled when the relevant passage is next read.

- In the overlong Stacks author/year group, an invisible `\noopsort{BibTeXKey}` token distinguishes BibTeX year fields internally. The displayed year remains 2026; `plainnat` and the shared style remain unchanged. This avoids the style’s single-character disambiguation suffix limit.

- In the étale-cohomology subscript, inherited `\mathrm{\acute et}` is typeset as `\text{\normalfont ét}` (including the `\et` macro). This preserves the upright abbreviation and accent under both engines; the old construction selected a missing control-code accent glyph in LuaLaTeX.

- Microtype protrusion uses its documented `alltext-nott` set. The roman and sans-serif settings remain shared; typewriter URL/path punctuation stays inside the measured text edge instead of protruding just over 4pt. Fonts, margins and the measurement threshold are unchanged.

- Bibliography status words preserve two scopes: “verified” repeats an explicitly recorded earlier bounded reading; “unverified by the current editorial pass” adds no check to an inherited locator. All earlier reading notes remain intact. The Roman front-page counter continues across the preliminary note and title page, so their PDF destinations are distinct.
