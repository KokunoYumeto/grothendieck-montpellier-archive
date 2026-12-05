# Authorship and production provenance audit

**Auditor:** GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode. Separate reasoning effort and deployment/build identifier are not exposed. The current workers inherit the same model and configuration. **Date:** 5 December 2026. **Status:** opening proposed for integration; no chapter, main document, bibliography or master inventory edited by this task.

## Decision

The opening must say **AI-produced**, name the current model as **GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode**, distinguish historical attribution from actions performed in the current production, and state that no human has checked the mathematics produced for this tome. The two requested current bibliographic sources have been freshly opened. Effort is a computation-allocation control; it is neither an exact observed token count nor a certificate of a proof. Pro mode does not disclose a separate effort setting.

The source records support a detailed phase account, but they do **not** support assigning a precise model version or setting to every early French transcription or English manuscript-translation page. The proposed opening preserves that limitation. It also distinguishes the independently recorded EGA/SGA reference-text language work from the manuscript language work.

`AUTHORSHIP_PHASES.tsv` contains 24 manually classified phase rows. Each row has an exact model designation, date precision, recorded effort, scope, evidence level, current reading scope, limits, source locator and source fingerprint. The phase descriptions are an audit of attributed work, not an assertion that all the mathematical work has been verified anew. The table retains unknowns rather than substituting product defaults. The insert-only text is `AUTHORSHIP_OPENING_PROPOSED.tex`.

## Requirements read

The attached prompt was read previously in full; the header, authorship requirements and material descriptions were reopened for this task. Its header attributes the specification to Claude Opus 5.5 (Anthropic), effort max, dated 4 December 2026. Its §14 requires an AI-produced credit, the models/settings/dates actually recorded, the four broad phases of transcription, translation, research and writing, provider documentation for effort, and a statement that no human has checked the mathematics. Its §§10 and 15 restrict the book prose: no internal filenames, run or checkpoint labels, repositories, GitHub links, or reference to another edition. The proposed prose obeys these restrictions; the present audit and phase table deliberately retain technical provenance locators.

The root's assignment supplies the more precise current identity GPT-6 Astra Pro, requires the ChatGPT Pro mode wording, states that all current workers inherit the same model, and forbids inventing a separately exposed effort or build. This supersedes any temptation to normalize the present identity to an older source's shorter designation. The current identity is an execution-context disclosure, not a conclusion inferred from a historical file or the public API catalogue.

## What the sources establish

### Early language phases

The earlier closing authorship account, dated 3 December 2026, jointly attributes historical transcription and translation to Claude and ChatGPT instances. It does not allocate individual pages or distinct language phases to particular versions. The supplied French and English page texts contain no Claude, GPT, ChatGPT, Anthropic or OpenAI model labels in the search performed for this audit. The English status table names successive language layers; those names do not identify their generating model or effort.

The mathematical reading-plan title explicitly gives **Claude Fable 5.2, effort max, 12 November 2026**. Its opening also says that its reported readings were first-pass readings and no second pass had yet occurred. That establishes the plan's author and scope. It does **not** establish that the same model and setting transcribed or translated all the pages discussed in the plan. The older closing account places these facts near one another; the present opening avoids silently converting proximity into a page-level authorship claim.

### EGA and SGA reference texts

The EGA English front matter, lines 14–20, gives an explicit allocation of translated sections to Claude Opus 5.5 and to GPT-5.6 Sol/GPT-6.1 Sol, then credits GPT-6 Astra with checking, correction and assembly. It supplies no work date or effort in that passage. The phase table therefore leaves these fields unknown. Its reference to OpenAI Codex does not establish ChatGPT Pro mode.

SGA 3 line 202 records GPT-5.6 Sol translation in 2026, GPT-6 Astra checking and assembly in September–October 2026, and Claude Opus 5.5 revision against the 1970 printing in November. The SGA 5 and SGA 7 front matter corroborates the collection-level chronology and expressly limits wider collection credits to their actual scope. These passages do not supply a Claude effort setting. The phase table does not borrow max from the later research records.

The SGA 4½ credit block, lines 449–465, explicitly records **GPT-6.1 Sol, OpenAI API, maximum reasoning effort, 12 November 2026** for proposals from a scan check. This audit retains that literal setting description; it does not identify it with the API value `max` or `xhigh`, because the inspected record does not say which value was used. The SGA 5 credit, line 1230, independently names **GPT-6.1 Sol, high** for correction-port decisions and proposed edits, and **Claude Opus 5.5** for implementation and checking without an effort setting. The SGA 5 reader is dated 13 November; the exact earlier port day is not stated, so the table records an upper bound rather than assigning 13 November as its execution day.

The SGA 7 I front matter, lines 163–167, explicitly leaves the author/model lineage of an older English witness unresolved. Neither its generic service identity nor its presence among later AI-produced materials identifies its translator. The proposed general provenance statement must not absorb that witness into a definite model attribution. References to humans who worked on the original published literature remain source-specific literature credits; they do not make those people contributors to the newly produced tome, and they do not imply that they checked it.

### Research and reviews

The complete CHOW production paragraphs, lines 1148–1151, and Jacobian production paragraphs, lines 914–917, were read. They distinguish originating GPT-6 Astra/ChatGPT Pro mathematics, statement-only reconstruction attempts, other-model readings, programs and their finite limits. The Jacobian paragraph explicitly credits Claude Opus 5.5/max with work on 24 and 25 November. The same source distinguishes subsequent additions from the 30 November whole-paper reading.

The three supplied 3 December reader credit summaries were read, including their scopes and remaining gates. Their assertions of earlier complete Claude readings are preserved as **reported source history**. This audit did not execute those old checks, retrieve every absent linked review, or independently reprove their mathematical statements. An older complete review does not acquire coverage of later additions merely by being copied into a later volume.

The invariant-derivative paper's complete production paragraph was read. It credits Claude Fable 5.2/max with editing, proof rereading, and the identified contextual addition; it also limits the references that model read. The related indexed checks dated 23 November were inspected. Its later version records Claude Opus 5.5/max proof and source checks on 1–2 December, which are kept distinct from its older readings. This ancillary formal-group credit is retained as provenance of a related source, not as authorization to draft material outside Tome B.

The statement index records GPT-6 Astra, GPT-6 Astra Pro and historical GPT-6.0 Astra designations. They are retained as recorded labels; the audit does not authenticate them as identical deployment versions. The index also contains historical Claude Opus 5.5/high and max checks. Some `who` fields name a **high-effort worker and a max-effort parent**. A naive search for the word max would misclassify the worker. Accordingly, no claimed count of reviews by effort was generated from substring counts. Likewise, carried-without-fault, a targeted proof check and an independent reconstruction remain different kinds of evidence.

The Motives, Hodge and later-draft check-table schemas and date ranges were inspected. They respectively contain 1,251, 811 and 4,011 rows in the supplied versions, with repeated statements, non-proof events and different scopes. These are provenance-row counts, **not counts of independently verified theorems**. The complete later cote-11 provenance narrative and the planning provenance were read. Their recorded primary-page reading and proof exposure remain attributed to those earlier readers; reading their reports does not make the present agent a reader of all those pages or proofs.

The current book reconstruction is dated 5 December 2026. Its own statement-only rederivations, later source comparisons, exposed proof checks, primary-source receipts and finite computations have distinct records. This front-matter task creates no new mathematical proof-check event. It does not certify full-tome completeness or a full independent reproof. The absence of Lean in the current workspace means that no local successful Lean execution or external formal-development rebuild is asserted. External formal verification claims remain attributed to the primary reports actually inspected.

## Provider documentation and precise wording

Both primary documentation pages were searched with the stronger search engine, restricted to official domains, and opened on **5 December 2026**. Their titles and relevant sections were inspected. The URLs are live documentation, with no reliable publication date shown in the inspected passages. Use **n.d.** and the retrieval date in APA/BibTeX, rather than inventing a 2026 publication date from the access date.

| Source | Primary URL | Opened source reference | Exact inspected locator | Supported use |
|---|---|---|---|---|
| OpenAI, *Reasoning models* | https://developers.openai.com/api/docs/guides/reasoning | `turn904762538view0`; targeted finds `turn953103721view0`, `turn953103721view1` | Reasoning effort, lines 1281–1306; Reasoning mode, lines 1307–1334 | Effort steers reasoning/token use; supported levels depend on model; standard/Pro mode is independent of effort. No setting of the present session is inferred from this API explanation. |
| Anthropic, *Effort* | https://platform.claude.com/docs/en/build-with-claude/effort | `turn904762538view1` | How effort works and effort levels, lines 137–165; model-specific Fable 5.2 and Opus 5.5 guidance, lines 178–201 | Effort is behavioral guidance affecting token use and thinking; it is not a strict numerical token budget. High/max have model-specific calibration; maximum effort is not unlimited execution beyond hard output limits. |

Recommended formulation: **Effort steers computational allocation. It does not certify a proof.** Describing effort simply as a fixed computation or token budget would be too strong for the Anthropic documentation. The conclusion about proof assurance is an elementary evidential distinction made by this audit; neither documentation page presents a mathematical verification theorem.

No external documentation text has been copied into the deliverable. The proposed paragraph is a short paraphrase of the relevant operational distinctions. The root must open these source references itself before citing them in the final chat response, under the parent citation rule.

### APA references

OpenAI. (n.d.). *Reasoning models*. OpenAI API. Retrieved December 5, 2026, from https://developers.openai.com/api/docs/guides/reasoning

Anthropic. (n.d.). *Effort*. Claude Platform Docs. Retrieved December 5, 2026, from https://platform.claude.com/docs/en/build-with-claude/effort

### Insert-ready bibliography records

The proposed LaTeX refers to the following **new keys**. They were not inserted into the shared bibliography by this agent.

```bibtex
@misc{OpenAIReasoning2026,
  author = {{OpenAI}},
  title = {Reasoning models},
  year = {n.d.},
  howpublished = {OpenAI API},
  url = {https://developers.openai.com/api/docs/guides/reasoning},
  note = {Retrieved 5 December 2026; sections Reasoning effort and Reasoning mode. Opened primary documentation; mode and effort are distinct}
}
@misc{AnthropicEffort2026,
  author = {{Anthropic}},
  title = {Effort},
  year = {n.d.},
  howpublished = {Claude Platform Docs},
  url = {https://platform.claude.com/docs/en/build-with-claude/effort},
  note = {Retrieved 5 December 2026; sections How effort works, Effort levels, and the Claude Fable 5.2 and Claude Opus 5.5 guidance. Opened primary documentation}
}
```

## Integration and verification boundaries

1. Insert the proposed section near the opening, replacing or consolidating the short current AI-authorship paragraph to avoid duplication. Preserve the existing CC0 and no-copyrighted-quotation declaration.
2. Add the two bibliography records, then perform the root's normal integrated compilation and layout inspection. The fragment uses only `longtable`, `booktabs` and `array`, already present in the shared preamble. It is not separately advertised as a compiled final artifact.
3. Keep the complete 24-row technical phase table with the records. The shorter printed table gives the phase-level account without internal names, file paths or repository references.
4. The present closing sentence about an incomplete working manuscript is intentionally true now. Only completed coverage and verification gates justify revising that sentence at final assembly.
5. A future discovery of a direct transcription/translation credit can refine AP01/AP02. Until then, explicit unknowns are the supported result. No new user permission is needed to preserve that uncertainty.

## Source fingerprints

The SHA-256 values below identify the supplied versions used for this authorship audit. They authenticate bytes, not historical execution or mathematical correctness. Exact read extents are in the phase table and prose above; a listed fingerprint does not imply that the entire mathematical source was read.


Receipt prepared 2026-12-05T12:42:23.700606+00:00.

| Evidence key | Supplied path | SHA-256 |
|---|---|---|
| prompt | `upload/PROMPT(20261205-111706).md` | `d8ca6243e4e4ca01de33dd7d0559ca3f377ba164f50bf16b9636dd1470d9417d` |
| old_closing | `source/draft/HEXAGON_SERIES_II_MOTIVES_FINAL_20261203T1949Z/audit/readers/root/closing.tex` | `92d3b7b9f61a5650efb12d16910a9837c48b5704b3577a55adc7b4314e18ce3f` |
| reading_plan | `source/map/WARGAME_BOOK_II.md` | `1dfe9b305b457a4278a4cdab000ee96c98efbce9b9a31f53462f2d9fd291e482` |
| english_status | `source/his_english/STATUS.tsv` | `79498bdcf60229218ed76189a47173bda974d17558f68873024b51143129816c` |
| ega | `source/latex_sources/EGA_EN/tex/EGA_EN.tex` | `4c9af0d8c6d1c4afb56f2c6fbff9219ecb93aef756d833e74e210960edd11889` |
| sga3 | `source/latex_sources/SGA3_EN/03_SGA3_EN_COMPLETE_READER.tex` | `5d3933f9599a1151ff13f90588666ec03942fbc8601998e4fec9229e70eb8a9f` |
| sga45 | `source/latex_sources/SGA4HALF_EN/05_SGA4HALF_EN_reading.tex` | `adc5c15696f6998a2c6d871ec2c0c44a42718edddbbe5c5ca9af6bb18c93f8ba` |
| sga5 | `source/latex_sources/SGA5_EN/06_SGA5_EN_reading.tex` | `1b4aabb03b8233aebbaaf52d5c3f79a332f0bb024cec5bb48c82968aee399477` |
| sga7 | `source/latex_sources/SGA7_EN/08_SGA7_EN_reading.tex` | `73f881247affd9085e1b656f6bb4394abb32f386c0813d0a14e7ce1d48b84dbe` |
| units | `source/index/LIBRARY_UNITS.jsonl` | `b5db912b1ca40783d5c47ca0bd9d2830cfd6234e44efe57ca33e134a716990df` |
| chow | `source/ours/E_IIIA_08_CHOW/src/paper.tex` | `afd29282478164075dea3d6d7ddf186d441be172ead6170422b6108e27a1090f` |
| jacobians | `source/ours/E_IIIA_06_JACOBIANS/src/paper.tex` | `6857b1f17349284e42eda62d78a9a992993ccecb44ce4e55df0108d808be8ee1` |
| invariant_derivatives | `source/our_papers/public/2611.00938v3/katz_divisibility_formal_groups.tex` | `c8f90b31c9d27d004986e193101a2daae063e489c57a8183821bd6b628af0ff1` |
| cycles_credits | `source/draft/HEXAGON_SERIES_II_MOTIVES_FINAL_20261203T1949Z/audit/readers/cycles/credits.md` | `d492382b95e29a163e7b3d304c0b4d0e102a698d1142d5300f19ccbf35df0b63` |
| motives_credits | `source/draft/HEXAGON_SERIES_II_MOTIVES_FINAL_20261203T1949Z/audit/readers/motives/credits.md` | `55c1ae7c34e69b28b61897567a5192df779fa4c78e597123aeb2cbf12ff21cad` |
| crystalline_credits | `source/draft/HEXAGON_SERIES_II_MOTIVES_FINAL_20261203T1949Z/audit/readers/crystalline/authorship.md` | `717035bb8dd90967c1ff2c4e69bd8a331ec41d58eff7fb3c6a66329cc5f11846` |
| motives_checks | `source/volumes/VOL_III_A_MOTIVES/CHECK_EVENTS.tsv` | `3215ef16a8f1cd342eecb48623ff117d3adba5bff30a8513b11206f23efaf554` |
| hodge_checks | `source/volumes/SER_HODGE_ABELIAN/CHECK_EVENTS.tsv` | `a46077eadc631c33f1bf4e5b5e5b19204306c29347eae2e1c09cda30e808d95d` |
| hodge_method | `source/volumes/SER_HODGE_ABELIAN/HOW_THE_RUN_WORKED.md` | `eb5833cebb916467083b9e1e90c3b267ae79590fc5e48e71573516db1c5b392d` |
| hodge_paper | `source/volumes/SER_HODGE_ABELIAN/papers/SER_HODGE_ABELIAN_papers_01/SER_HODGE_ABELIAN_papers_01.tex` | `3a5ceb5f95eda222faf7749d2073dee7ab476351a879285e5a9d71c0466c1415` |
| later_checks | `source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/CHECK_EVENTS.tsv` | `bb1c40dde248b4d3ff66f9eec33c18a6aa012240004098dc47b06143e271042e` |
| later_reader | `source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/readers/11_provenance.md` | `e418495c6ff735bad92a9250767771764c1a6497f4ab0634e9a4fe91880966ae` |
| later_plan | `source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/plan_a/PROVENANCE.md` | `2c5a165713e41760028764fbba7d9eb3d7c539fb0fe26236467e1f5137500d6c` |
| collection | `source/our_papers/README.md` | `dbb3edf69b9d0fb8e5156dadcdcfb5911ed20d0cf0feab1ab50c0b1b1f3374af` |

