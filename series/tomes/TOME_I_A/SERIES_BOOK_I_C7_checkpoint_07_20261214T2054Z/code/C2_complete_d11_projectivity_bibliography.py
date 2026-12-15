from pathlib import Path
import datetime,json,hashlib
R=Path(__file__).resolve().parents[1];C=R/'records/C2_INTEGRATION';P=C/'FRESH_D11_PROJECTIVITY_COMPARISON_CP07/comparison'
items={
'c2d11:StacksProjectivity':r'''\bibitem[The Stacks Project Authors]{c2d11:StacksProjectivity}
The Stacks Project Authors. \emph{The Stacks Project: descent and locality of projectivity}.
Theorem 10.95.6, Tag 05A9; Lemma 28.22.2, Tag 05JQ.
\url{https://stacks.math.columbia.edu/tag/05A9};
\url{https://stacks.math.columbia.edu/tag/05JQ}.
''',
'c2d11:StacksFormalSmooth':r'''\bibitem[The Stacks Project Authors]{c2d11:StacksFormalSmooth}
The Stacks Project Authors. \emph{The Stacks Project: formally smooth morphisms}.
Definition 37.11.1 and Lemmas 37.11.8--37.11.10, section Tag 02GZ.
\url{https://stacks.math.columbia.edu/tag/02GZ}.
''',
'c2d11:EGAIVfour':r'''\bibitem[Grothendieck, 1967]{c2d11:EGAIVfour}
Alexander Grothendieck. \emph{\'El\'ements de g\'eom\'etrie alg\'ebrique IV:
\'Etude locale des sch\'emas et des morphismes de sch\'emas, quatri\`eme partie}.
Publications Math\'ematiques de l'IH\'ES \textbf{32} (1967), 5--361.
Sections 16.5.17--16.5.18, p.~34; 17.1.1--17.1.2, pp.~56--57;
17.1.6(i), pp.~58--59. \doi{10.1007/BF02732123}.
\url{https://www.numdam.org/articles/10.1007/BF02732123/}.
''',
'c2d11:letter37':r'''\bibitem[Grothendieck, 1967]{c2d11:letter37}
Alexander Grothendieck (attribution of the supplied archive).
\emph{Letter to Jean Dieudonn\'e, 27 or 22 August 1967}.
Supplied archive transcription, cote 37, scans 93--94;
relevant paragraph: scan 94, paragraph 3.
The date is uncertain in the scan-93 transcription.
'''}
q=C/'D11_PROJECTIVITY_BIBITEMS.json';assert not q.exists()
q.write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
p=R/'TOME_BIBLIOGRAPHY.tex';before=p.read_text();assert all('{'+key+'}' not in before for key in items)
after=before.replace('\\end{thebibliography}','\n'.join(items.values())+'\n\\end{thebibliography}');p.write_text(after)
h=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
(C/'D11_PROJECTIVITY_BIBLIOGRAPHY_COMPLETION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; integrate_tome_a','sidecar_sha256':h(q),'inline_bibliography_sha256':h(p),'keys':list(items),'frozen_proposal_sha256':h(P/'BIBLIOGRAPHY_ADDITION.bib'),'scope':'Post-CP07 technical completion of four already approved references. Operational reading notes removed; scientific locators and archival date/attribution limits retained. No mathematical status or count change.','cp07_status':'Captured before this completion; its pending bibliography status remains true.','new_pdf':'not yet built'},indent=2)+'\n')
print('four D11 citations wired, no count change')
