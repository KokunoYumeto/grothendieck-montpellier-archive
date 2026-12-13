from c2_ch36 import *
X=A/'C2_XIV'
p=X/'examples.tex'
p.write_text(p.read_text().replace('This treats even the reading of the uncertain qualification\non XIV, p.~8, which asks for uniform diagram structures\nas in XIII, p.~51 (scan~058).',r'''This gives even uniform diagram structures, beyond
the finite ordered sets of XIII, p.~51 (scan~058).
The word concerning uniformity on XIV, p.~8 is cancelled
and is not needed for the counterexample.''').replace('Our check of XIV on 27 November 2026 realizes the','The check of XIV by GPT-6 Astra (OpenAI), ChatGPT Pro mode,\non 27 November 2026 realizes the').replace('as in our November 2026 check,','as in the check by GPT-6 Astra (OpenAI),\nChatGPT Pro mode, on 27 November 2026,'))
p=X/'historical.tex'
p.write_text((A/'C2_Q_BLIND/reading/readings.tex').read_text().replace('Indeed the step starts',r'''In the first display on p.~3 read \(i_\alpha(f)\) in
place of \(i_\alpha(p)\), as in the next diagram.
Indeed the step starts''').replace(r'\emph{quillénisable},',r'\emph{quillénisable} \cite[p.~6]{XIVEditors},'))
p=X/'coherent.tex'
p.write_text(p.read_text().replace('an inverse\nfibrant diagram','an inverse\nfibrant diagram').replace(r'\emph{single coherent rectangle}',r'\emph{single coherent rectangle}'))
p=B/'code/c2_37_ch.py'
t=p.read_text()
if 'Lemma~4.2.2' not in t:
 t=t.replace('chapter=\'\\n\\n\'.join',r'''w=w.replace('Axiom SM7 gives Kan fibrations on fibrations.',r"""Axiom SM7 gives Kan fibrations on fibrations
\cite[Lemma~4.2.2, p.~108 and Definition~4.2.18,
p.~114]{Hovey1999}.""")
chapter='\n\n'.join''')
 p.write_text(t)
p=B/'chapters/36_lifting.tex'
p.write_text(p.read_text().replace('in our study\nof XIII of 27 November 2026.','by GPT-6 Astra\n(OpenAI), ChatGPT Pro mode, on 27 November 2026.').replace('(our check of XIII, 27 November 2026).','(GPT-6 Astra (OpenAI), ChatGPT Pro mode,\n27 November 2026).'))
p=B/'chapters/weak_localizers.tex'
p.write_text(p.read_text().replace("Grothendieck's scratch calculation on 157-4, scan~404, uses",r"""For the construction by nonemptiness, compare
\cite[Example~1.1.30, p.~28]{Maltsiniotis2020}
and Proposition~\ref{prop:wk27-sums}.
Grothendieck's calculation on 157-4, scan~404, uses""").replace('The year 1983 on scan~400 dates Grothendieck\'s acquaintance','The year 1983 on scan~400 refers to Grothendieck\'s acquaintance'))
