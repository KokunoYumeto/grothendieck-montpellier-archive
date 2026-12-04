# Book IV authoring conventions
Source root: /workspace/scratch/6f46b60d7c39/hexagon
Deliverable root: /workspace/scratch/6f46b60d7c39/deliverable
Only write your assigned chapters and your own records/<domain>/ directory. Do not copy unchanged source files into the deliverable. Notes and programs authored in this task may be delivered. Do not edit the attached source tree.
Audience: working algebraic geometer; full fluent expository monograph, definitions before use, motivating examples and worked calculations, archive anchors, literature development, own work and proof ideas, recent field results, precise open problems. No quotation or sentence-shaped paraphrase of Grothendieck in prose; selected passages only via hispassage markers.
Use LaTeX chapter files to be input by report-class POST.tex. \chapter, \section, \subsection. Common macros will be \Z,\Q,\R,\C,\F,\PP,\A; \Aut,\Out,\Gal,\Spec,\GL,\SL,\PGL,\PSL,\SO,\Hom,\End,\Tr,\Pic. Use \operatorname for others. Theorem environments theorem, proposition, lemma, corollary, definition, example, remark, question. Each theorem/proposition is numbered per chapter. \resultid{ID} prints a small stable identifier; use at end of theorem heading or after statement. \archive{cote}{scans} prints an archive source locator and source repository link. Natbib \citet and \citep[Theorem X]{key}; APA-style author-year citations. Use unique domain-prefixed citation keys. Avoid custom macros unless defined with \providecommand at start of chapter. Avoid unescaped underscores. No speculative claims as theorems. Distinguish an independently checked argument from inherited checking and statement-only reading.

Each domain records directory must contain these TSVs (UTF-8, tabs, no embedded literal tab/newline in cells), plus domain.bib:
RESULTS_CITED.tsv: id\tsection\tstatement\tstatus\tpaper\tidentifier\ttheorem\tproof_locator\tevidence
CHECK_EVENTS.tsv: statement_id\tdate\twho\ttype\toutcome\tsource\tlocator\tlimitations
SOURCES.tsv: section\tcote\tscans\tworks\treading_scope
FIELD.tsv: id\tsection\tresult\tsource\tdate\tstanding\tcheck\tlocator\trole
HIS_PASSAGES.tsv: id\tcote\tpage_file\tfirst_line\tlast_line\twhy
READING_FLAGS.tsv: cote\tpage_file\tline\ttranscription\tlikely_reading\twhy\tconfidence
TO_POST.tsv: key\ttitle\tcurrent_status\tcited_sections\taction
SOURCE_READS.tsv: key\tpath_or_url\tsha256\tlocator\treading_scope\tdate
FIELD_SCREEN.tsv: id\ttitle\tdecision\tread_scope\treason
New findings and placement notes as domain-specific Markdown. New results discovered here must not be presented as contributions in POST; either identified background with a source or put into NEW_FINDINGS notes.
Statement statuses: established literature / proved and checked by an independent reading / proved (source; not independently checked here) / claimed (unrefereed) / refuted / open. More precise qualifications welcome.
Event type must be one of requested categories: targeted proof check; independent re-proof; computation or formal certificate; used and rechecked in this run; carried as background without fault found; refuted, with refined statement ID. Record real checks only, no automatic certification.
Current model identity: GPT-6 Astra (OpenAI), ChatGPT Pro; separate reasoning setting not exposed. Run name this domain. Date 2026-12-03. Do not claim human or formal checking unless actually evidenced.
Read main theorem statements and proofs in assigned ours and volumes; deduplicate exact overlaps but do not omit a different stronger main theorem from the volume. Earlier proof/check tables are evidence of earlier work, not new checks. Include every assigned main theorem in exposition or a precise appendix with proof idea and locator. Include enough construction definitions that statements are meaningful. Details may be partitioned into chapter and an appendix module.
Select editorial passages after reading both French and English lines; prefer complete short paragraphs/formulas without diagram dependencies; verify older translation alignments manually. Record factual misreadings without changing source. Cite all reused mathematics with exact source locators. Locally provided works can be used without internet download; current claims need live primary-source searches. Do not reproduce external text. Exclude source files from output ZIP; record hashes and locators for fetched sources.
