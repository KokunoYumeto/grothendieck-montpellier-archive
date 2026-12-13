from pathlib import Path
import csv,re,datetime,json,shutil
b=Path('/tmp/SERIES_BOOK_VI/deliverables/SERIES_BOOK_VI/TOME_VI_B'); w=Path('/workspace/scratch/09f3b1492ff9/work')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
t=b/'TOME.tex';text=t.read_text()
abstract=r'''\chapter*{Abstract}
\addcontentsline{toc}{chapter}{Abstract}
Reverse excision for ordinary weak equivalences of small categories fails
even for finite posets and for covers whose four boundary inclusions are
Dwyer maps. We give explicit counterexamples to the corresponding assertion
in Grothendieck's \emph{Les Dérivateurs}, while proving the
forward gluing statement and its stronger homological form. The main
topological input is Hatcher's acyclic complex and his known suspension
obstruction; a finite categorical realization makes the failure directly
computable. Thomason's Dwyer-map theorem supplies the valid pushout
comparisons. We also verify Grothendieck's corrected four-object sphere,
construct its six-object pushout, and prove the noncofibration of one
explicit grid boundary. Finally, an ordinary final functor from the fork
into that sphere disproves the proposed gluing repair for total
asphericity: the associated ordinary left Kan extension fails to preserve
a monomorphism and a specified intersection. These arguments consolidate
known mechanisms and manuscript constructions, with exact hypotheses and
source credits; they make no claim of priority.

'''
if '\\chapter*{Abstract}' not in text:text=text.replace('\\chapter*{New findings}',abstract+'\\chapter*{New findings}')
text=text.replace('Results library \\href','results library \\href')
method=r'''\chapter*{How this text was made}
\addcontentsline{toc}{chapter}{How this text was made}
This text is AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
in December 2026. We reconstructed the proofs, compared their hypotheses
with the primary mathematical sources, and checked finite categories by
explicit arrow tables, nerve chains, integral matrices, and permutation
representations. Separate workers of the same model independently rebuilt
the two main finite obstructions; other workers checked source credits and
the scope of the statements. These are AI checks. No human has checked the
mathematics of this text, and the proofs have not been verified by a proof
assistant.

The inherited research records identify GPT-6 Astra in ChatGPT Pro mode
and Claude Fable 5.2, with effort \texttt{max} where the record supplies
that setting. The editorial instructions identify Claude Opus 5.5 at
effort \texttt{max} and Gemini 4 Neon at extra high effort for their
preparation. These credits describe the recorded activities; they do not
identify the author of an individual earlier proof when that attribution
is absent. The selected manuscript transcriptions and translations arrived
as existing AI-produced editions. Their page files do not establish the
model and effort for each selected passage, so no page-level attribution
is inferred here. The exact unresolved attribution is retained in the
editorial record.

OpenAI's documentation describes reasoning effort as a control on the
amount of reasoning allocated to a task, with supported levels depending
on the model. Anthropic's effort setting controls token expenditure across
text, tools, and thinking, with a corresponding trade-off between
thoroughness and cost \cite{OpenAIReasoning,AnthropicEffort}.
These settings describe computation, not a mathematical verification
standard. The ChatGPT Pro mode recorded for this writing does not disclose
an API reasoning-effort value, and we do not assign one by inference.

'''
if '\\chapter*{How this text was made}' not in text:text=text.replace('\\bibliographystyle{plainnat}',method+'\\bibliographystyle{plainnat}')
t.write_text(text)
# Required links are placed outside the statements, keeping literal admitted statement bodies stable.
links=[('chapters/excision.tex','cor:sieve-equivalence-nonaspherical-comma','653.40','https://kokunoyumeto.github.io/results-library/c/0653/index.html#e-total-asphericity-a-audit-prop7counter','0528','E:TOTAL_ASPHERICITY:A:audit-prop7counter'),('chapters/total_asphericity.tex','prop:fork-total-asphericity-failure','653.55','https://kokunoyumeto.github.io/results-library/c/0653/index.html#e-total-asphericity-a-audit-prop9b','052J','E:TOTAL_ASPHERICITY:A:audit-prop9b')]
for file,label,num,url,tag,eid in links:
    p=b/file;s=p.read_text();start=s.index('\\label{'+label+'}');end=re.search(r'\\end\{(?:theorem|proposition|lemma|corollary)\}',s[start:]);i=start+end.end()
    addition='\n\\resultslibrary{'+num+'}{'+url+'}\n\\integratedlabel{'+tag+'}'
    if addition not in s:s=s[:i]+addition+s[i:]
    p.write_text(s)
bib=b/'TOME_references.bib';s=bib.read_text()
if 'OpenAIReasoning' not in s:s+=r'''
@misc{OpenAIReasoning,
 author = {{OpenAI}},
 title = {Reasoning models: reasoning effort},
 year = {2026},
 url = {https://developers.openai.com/api/docs/guides/reasoning},
 note = {Official documentation, section Reasoning effort, read 10 December 2026},
 keywords = {verified}
}
@misc{AnthropicEffort,
 author = {{Anthropic}},
 title = {Effort},
 year = {2026},
 url = {https://platform.claude.com/docs/en/build-with-claude/effort},
 note = {Official documentation, sections How effort works and Effort with thinking, read 10 December 2026},
 keywords = {verified}
}
'''
bib.write_text(s)
# Exact numbered human-provenance ledger, numbers refreshed after final compile.
aux=(b/'TOME.aux').read_text();labels={m[0]:(m[1],m[2],m[3]) for m in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}',aux)}
fieldnames=['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at'];rows=[]
for src in [w/'primary_sources/PROVENANCE_section.tsv',w/'supplementary/admissions/PROVENANCE_ADDITIONS.tsv',w/'supplementary/admissions/PROVENANCE_COROLLARIES.tsv']:
    for r in csv.DictReader(src.open(),delimiter='\t'):
        match=re.search(r'((?:lem|prop|cor|thm):[^\]; ]+)',r['statement'])
        if not match:raise ValueError(r['statement'])
        label=match[1];num,page,title=labels[label]
        env='Lemma' if label.startswith('lem:') else 'Corollary' if label.startswith('cor:') else 'Theorem' if label=='prop:fork-total-asphericity-failure' else 'Proposition'
        r['statement']=f'{env} {num} ({title}) [{label}]'
        rows.append(r)
for role,names,sources,locators in [
 ('rests_on','Hatcher','Allen Hatcher, Algebraic Topology, Cambridge University Press, 2002','Example 2.38 p.142; Theorem 1.20 p.43; Mayer–Vietoris pp.149–150; Corollary 4.33 p.367; Section 4.2 Exercises 8–9 p.389'),
 ('rests_on','Thomason','R. W. Thomason, Cat as a closed model category, 1980, pp.305–324','Definition 4.1 and Proposition 4.2 p.313; Proposition 4.3 and Corollary 4.4 p.314; proof pp.315–317'),
 ('question','Grothendieck','Alexander Grothendieck, Les Dérivateurs, chapters XII and XVI, and later appendix, 1990–1991','XII Theorem 2 manuscript p.78; Proposition 9(b) manuscript pp.97–100 and authorial withdrawals; appendix section 2.6 manuscript pp.10–16; XVI Proposition 3.1 manuscript p.18')]:
    rows.append(dict(zip(fieldnames,['paper',role,names,sources,locators,'Current consolidation and corrected finite applications: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI. Earlier AI inputs are preserved in individual rows. No novelty asserted.','The individually recorded primary loci in the chapter source and credit checks; no whole-source reading implied.','GPT-6 Astra (OpenAI), ChatGPT Pro mode; separate workers as specified in records/CHAPTER1_GATE_REVIEW.md','2026-12-10T01:33:42Z'])))
with (b/'PROVENANCE.tsv').open('w',newline='') as f:wri=csv.DictWriter(f,fieldnames=fieldnames,delimiter='\t');wri.writeheader();wri.writerows(rows)
with (b/'LIBRARY_LINKS.tsv').open('w',newline='') as f:
    wri=csv.writer(f,delimiter='\t');wri.writerow(['eid','library_number','tome','label','theorem_number','page'])
    for file,label,num,url,tag,eid in links:wri.writerow([eid,num,'TOME_VI_B',label,labels[label][0],labels[label][1]])
(b/'QUOTE_REVIEW.tsv').write_text('passage_start\tdecision\twhy\n')
(b/'records/QUOTE_REVIEW_SCOPE.md').write_text('''# Quotation review scope

The supplied completion tool found zero 10-word French-source matches and zero 25-word English/literature candidates in the CC0 mathematical text. QUOTE_REVIEW.tsv consequently has a header and no fabricated decisions. The tool strips display mathematics and some macros and compares only its configured source directories; this is a bounded textual check, not an unrestricted copyright or originality certificate. The with-source-text edition intentionally uses the two identified passages, both supplied by the user, under its distinct source-layer notice. New editorial prose will be checked on the next compilation/completion run.
''')
g=(w/'primary_sources/CHAPTER1_GATE_REVIEW.md').read_text()
(b/'GATES.md').write_text('# Tome B — chapter admission gates\n\nFull-volume status: incomplete. The nine-gate assessment below concerns Chapter 1 only. The exact scope and independent-review division remain those in the dated reviewer report. The title is retained under the user\'s explicit tome exception. The 18 current statements belong to one coherent reference chapter; none is proposed as a separate priority claim.\n\n'+g+'\n## Production follow-up\n\nThe root has now assembled PROVENANCE.tsv for all 18 printed statements and the tome as a whole; inserted the abstract, source links and AI-making record; and written LIBRARY_LINKS.tsv. Final post-edit compilation and visual review remain pending until the dated admission receipt is added. No whole-volume readiness is claimed.\n')
with (b/'OPEN_DECISIONS.md').open('a') as f:f.write('''\n## OD-009 — required links and the supplied checker\n\nThe required results-library links contain the domain string kokunoyumeto.github.io. The supplied checker also flags the case-insensitive author-handle string in any CC0 source line, even when it occurs only in a required hyperlink destination. The links are retained exactly as required; neither the checker nor its results are altered to conceal this potential false positive. A rendered link does not name a transcription source. The next checker output will record the actual diagnostic.\n\n## OD-010 — page-level model attribution\n\nThe selected source page files do not establish their individual transcription and translation model/effort/date. Prompt-level editorial and inherited research credits are recorded at their actual scope. A page-level attribution is not invented. This attribution gap remains visible in the making-of section.\n''')
# A source bibliography census is an index to actual reading records, not a new reading claim.
with (b/'LITERATURE.tsv').open('w',newline='') as f:
    wri=csv.writer(f,delimiter='\t');wri.writerow(['key','access_tier','source','reading_record','scope'])
    for key in ['Hatcher2002','Groth2013','GrothendieckDerivateursXII','Thomason1980','GrothendieckDerivateursXVI','GrothendieckDerivateursAppendix']:
        wri.writerow([key,'a','TOME_references.bib','PROVENANCE.tsv; records/primary_sources/source_review.md; records/supplementary/PRIMARY_READING_RECEIPTS.tsv','Only the exactly recorded statements, proof passages, and scans'])
    for key in ['OpenAIReasoning','AnthropicEffort']:wri.writerow([key,'a','TOME_references.bib','Official documentation opened 2026-12-10 by root','Effort semantics only; not a mathematical source'])
shutil.copy2('/tmp/SERIES_BOOK_VI/finish_chapter1.py',b/'code/finish_chapter1.py')
print(json.dumps({'provenance_rows':len(rows),'printed_labels':len({re.search(r'\[([^]]+)\]',r['statement'])[1] for r in rows if r['statement']!='paper'}),'library_links':len(links),'updated_at_utc':now}))
