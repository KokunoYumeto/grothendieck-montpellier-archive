from pathlib import Path
from datetime import datetime, timezone
import csv, json, shutil

B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A'
now=datetime.now(timezone.utc).isoformat()
def load(name):
    with (A/name).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(name,h,rows):
    with (A/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rows)
labels=['err:hs-inverse-conjugator','err:hs-braid-tail-sign','err:hs-central-inverse']
ids=['C6-A-HS-INVERSE-CONJUGATOR','C6-A-HS-BRAID-TAIL','C6-A-HS-CENTRAL-INVERSE']
eh,events=load('CHECK_EVENTS.tsv')
new=[]
for suffix,actor,scope in [
    ('SOURCE','inspect_attachments',
     'Personally read the complete primary-author Section1.3, pp13–16, including Propositions3–4 and their proofs, and actually viewed full pp14–15 plus a p14 crop. Re-derived the three bounded inverse/exponent repairs. This is a source-exposed reading, not a blind independent proof and not a whole-paper check.'),
    ('ROOT','root',
     'Root personally read complete primary-author pp13–16 and actually viewed full p14 and p15 images; independently re-derived the algebra after the findings were reported. On the two generators the commutation equation forces theta(f)gamma=x^m; equation(6) forces the negative terminal x exponent; the previously defined z=zprime c^{-1} forces F(c)^{-1}. The repaired equations give exactly the original proposition conclusions and formula(7). No human expert review, blind independence, unviewed page images or full-paper reading is claimed.')
]:
    cid='C6-A-HS-'+suffix
    assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id='; '.join(labels),date=now,
           who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
           type='targeted proof check',outcome='Three bounded typographic repairs confirmed; proposition conclusions unchanged',
           scope=scope,record='chapters/99_source_findings.tex; records/work_in_progress/C6_gentle_harmonic_mod16.tex',check_id=cid)
    events.append(e);new.append(e)
fh,findings=load('SOURCE_FINDINGS.tsv')
assert not set(ids)&{r['finding_id'] for r in findings}
version='37-page primary author PDF, SHA256 9544957dc56e3e0c30e40100c174c94a43229a10250c8a0e35a97df95e4802d0; https://webusers.imj-prg.fr/~leila.schneps/HS.pdf'
data=[
    (ids[0],'Section1.3, Proposition3, proof (ii) implies (i), author p14 opening paragraph',
     r'After \(\gamma=y^k f\), the text uses \(\theta(f)=x^m\gamma\) and \(x^{-m}\theta(f)=\gamma=f^{-1}y^{-k}\).',
     'Two missing inverse signs',
     r'The equality \({\rm inn}_{\gamma}F\theta=\theta F\), applied to \(y\), gives \(\gamma x^\lambda\gamma^{-1}=\theta(f)^{-1}x^\lambda\theta(f)\). Thus \(\theta(f)\gamma\) centralizes \(x^\lambda\), so \(\theta(f)\gamma=x^m\).',
     r'\(\theta(f)=x^m\gamma^{-1}\) and \(x^{-m}\theta(f)=\gamma^{-1}=f^{-1}y^{-k}\). Abelianization gives \(m=k=0\) and \(\theta(f)=f^{-1}\).',
     'The two-cycle conclusion and Proposition3 are unchanged.'),
    (ids[1],'Section1.3, Proposition4, proof (i) implies (iii), author p15, last line of the displayed calculation of F(sigma2) after equation(6)',
     r'The final displayed product is \(F(\sigma_2)=\sigma_2z^{-m}f(x,z)x^m\).',
     'Terminal exponent has the wrong sign',
     r'Equation(6) is \(f(y,z)y^m f(x,y)=z^{-m}f(x,z)x^{-m}\), so the substituted expression has terminal \(x^{-m}\). Its inverse then has leading \(x^m\), as in the following source display.',
     r'\(F(\sigma_2)=\sigma_2z^{-m}f(x,z)x^{-m}\).',
     'The following conjugation calculation already uses this corrected exponent. Proposition4 and formula(7) are unchanged.'),
    (ids[2],'Section1.3, Proposition4, proof (i) implies (iii), author p15, sentence and display computing F(z), compared with the p14 definition',
     r'The p15 calculation uses \(z=z^\prime c\), \(F(z)=F(z^\prime)F(c)\), \(c^\lambda\) and \((z^\prime c)^\lambda\), despite the p14 definition \(z=z^\prime c^{-1}\).',
     'Inverted central factor omitted throughout one calculation',
     r'The definition requires \(F(z)=F(z^\prime)F(c)^{-1}\). Since \(F(c)=c^\lambda\), the factor is \(c^{-\lambda}\); centrality combines it with \((z^\prime)^\lambda\) to give \((z^\prime c^{-1})^\lambda=z^\lambda\). The braid degree \(\deg c=6\) distinguishes \(c\) from \(c^{-1}\) in the signed group.',
     r'Use the inverse central factor throughout. The resulting formula is still \(F(z)=x^m f(z,x)z^\lambda f(x,z)x^{-m}\), the original formula(7).',
     'Proposition4, its gentle full-profinite scope and formula(7) are unchanged. The central correction is retained before taking any quotient.')
]
for fid,locator,claim,kind,evidence,repair,unaffected in data:
    findings.append(dict(finding_id=fid,source='David Harbater and Leila Schneps (2000); IVHS2000',version=version,
                         locator=locator,source_claim=claim,kind=kind,evidence=evidence,corrected_statement=repair,
                         unaffected_results=unaffected,check_events='C6-A-HS-SOURCE; C6-A-HS-ROOT',
                         check_scope='Two source-aware same-model readings and algebraic checks, including actual primary images pp14–15. No blind independent erratum procedure or human expert review.'))
appendix=A/'chapters/99_source_findings.tex'
text=appendix.read_text()
assert all(r'\label{'+x+'}' not in text for x in labels)
text+=r'''

\section*{Three signs in the gentle braid argument}

The version read is the 37-page author PDF of Harbater and Schneps
(2000), \emph{Fundamental groups of moduli and the
Grothendieck--Teichm\"uller group},
Section~1.3, Propositions~3--4, author pp.~13--16
\cite{IVHS2000}. These are bounded typographic repairs in that
version. Both proposition statements and the final braid formula
remain valid. Two same-model readers checked the source text and
the algebra; both actually viewed author pp.~14--15.
The second check was informed by the reported findings.
Neither a blind independent erratum procedure nor human expert
review is claimed.

\paragraph{The inverse of the conjugating element.}
\label{err:hs-inverse-conjugator}
In Proposition~3, the proof of (ii)\(\Rightarrow\)(i), author
p.~14, obtains \(\gamma=y^kf\) and then prints two intermediate
occurrences of \(\gamma\) where \(\gamma^{-1}\) is required.
Here is the complete repair. Write
\[
 F(x)=x^\lambda,\qquad F(y)=f^{-1}y^\lambda f,
 \qquad \theta(x)=y,\quad\theta(y)=x.
\]
The equation \({\rm inn}_\gamma F\theta=\theta F\), evaluated
on \(x\), says that \(\gamma f^{-1}\) centralizes \(y^\lambda\).
Since \(\lambda\) is a unit, the centralizer is
\(\overline{\langle y\rangle}\), so
\(\gamma=y^kf\). Evaluating the same equation on \(y\) gives
\[
 \gamma x^\lambda\gamma^{-1}
       =\theta(f)^{-1}x^\lambda\theta(f).
\]
Thus \(\theta(f)\gamma\) centralizes \(x^\lambda\), and
\(\theta(f)\gamma=x^m\). The corrected intermediate equations are
\[
 \theta(f)=x^m\gamma^{-1},\qquad
 x^{-m}\theta(f)=\gamma^{-1}=f^{-1}y^{-k}.
\]
Abelianization, using \(f,\theta(f)\in F'\), forces
\(-m[x]=-k[y]\), hence \(m=k=0\).
It follows that \(\theta(f)=f^{-1}\), precisely the claimed
two-cycle relation. No change to Proposition~3 is needed.

\paragraph{The last exponent in the second braid generator.}
\label{err:hs-braid-tail-sign}
In Proposition~4, proof of (i)\(\Rightarrow\)(iii), author
p.~15, the final line computing \(F(\sigma_2)\) ends in
\(x^m\). Equation~(6) immediately above is
\[
 f(y,z)y^m f(x,y)=z^{-m}f(x,z)x^{-m}.
\]
Substitution therefore gives
\[
                 F(\sigma_2)=\sigma_2z^{-m}f(x,z)x^{-m}.
\]
The exponent at the right must be negative. Taking the inverse
now produces the leading \(x^m\) and trailing \(x^{-m}\) in
the following conjugation calculation, exactly as already
printed there. The final formula and Proposition~4 survive
unchanged.

\paragraph{The inverse central braid factor.}
\label{err:hs-central-inverse}
The definitions on author p.~14 give
\[
 z=z'c^{-1},\qquad c=(\sigma_1\sigma_2)^3.
\]
The subsequent sentence and calculation on p.~15 instead use
the positive central factor. Retaining the definition gives
\[
             F(z)=F(z')F(c)^{-1}=F(z')c^{-\lambda}.
\]
With the corrected preceding calculation, the full substitution is
\[
 F(z')=x^m f(z,x)z^m(z')^\lambda z^{-m}f(x,z)x^{-m}.
\]
The central factor \(c^{-\lambda}\) can be combined with
\((z')^\lambda\). Since \(z'=zc\), this yields
\[
 \begin{aligned}
 F(z)
  &=x^m f(z,x)z^m(z'c^{-1})^\lambda
                  z^{-m}f(x,z)x^{-m}\\
  &=x^m f(z,x)z^\lambda f(x,z)x^{-m}.
 \end{aligned}
\]
This is the source's formula~(7), with the same conclusion.
The correction is required in the signed braid group:
the degree homomorphism sends \(c\) to \(6\in\widehat{\mathbb Z}\),
so \(c\) and \(c^{-1}\) are not interchangeable. Passing to the
central quotient too early would hide the error.

These repairs justify the cited gentle braid interface at its
actual full-profinite scope. They do not identify a gentle
Schreier coordinate with the integral frame coordinate; that
separate comparison requires its own argument.
'''
appendix.write_text(text)
save('CHECK_EVENTS.tsv',eh,events);save('SOURCE_FINDINGS.tsv',fh,findings)
lh,lit=load('LITERATURE.tsv')
for r in lit:
    if r['identifier']=='IVHS2000':
        r['where_used']+=' | Gentle signed braid lift and the three bounded source repairs in chapters/99_source_findings.tex.'
        r['how_used']+=' | Section1.3 Proposition4 supplies the full-profinite gentle braid-action scope. The direct central-degree reconstruction retains the three corrected signs; the source conclusions remain unchanged.'
        r['verification']+=' | On13 December root and inspect_attachments read full author pp13–16, including the complete Prop3/4 proofs, and actually viewed pp14–15. Three bounded typographic findings were re-derived after discovery, with exact scopes C6-A-HS-SOURCE/ROOT; no full-paper or blind-independent check claimed.'
        r['locator']+=' | Section1.3, Prop3(ii⇒i) p14; Prop4(i⇒iii), equations(6),(7), pp14–15; theorem discussion p16.'
save('LITERATURE.tsv',lh,lit)
bib=A/'TOME_references.bib';s=bib.read_text()
start=s.index('@article{IVHS2000,');end=s.index('\n}',start)
chunk=s[start:end]
needle='No whole-paper proof reading is claimed.'
assert needle in chunk
chunk=chunk.replace(needle,'Current readers additionally read author pp.13--16 and viewed pp.14--15; three bounded typographic repairs are recorded with complete algebra and unchanged proposition conclusions. No whole-paper proof reading or blind independent erratum check is claimed.',1)
bib.write_text(s[:start]+chunk+s[end:])
note='\n## Harbater–Schneps gentle braid source repairs — '+now+'\n\nThree bounded typographic findings in the primary37-page author version are now registered and proved in the errata appendix: the inverse conjugator in Proposition3, the terminal negative x exponent in F(sigma2), and the inverse central braid factor in F(z). Both proposition conclusions and formula(7) are unchanged after the repairs. Two source-aware same-model readers actually read pp13–16 and viewed pp14–15; no blind independent or human expert review is claimed. The gentle signed reconstruction keeps the central exponent before passing to the quotient. This does not resolve the separate gentle frame/Ihara comparison.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'REFEREE.md']:
    with p.open('a') as f:f.write(note)
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps({'at':now,'findings':len(findings),'checks':len(events),'added':ids},indent=2))
