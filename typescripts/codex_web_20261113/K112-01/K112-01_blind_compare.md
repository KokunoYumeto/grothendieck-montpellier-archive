# Blind crop readings compared with the page files

The reading column in the blind TSV was recorded from the images before reopening the corresponding page. Each ∥ separates independently readable portions of one place. The script checks those portions against the indicated lines of the page file, using the first choice at an uncertainty. It ignores TeX grouping, spacing and font wrappers. The audit records visual differences in letterforms, confidence and line geometry, which string matching cannot test.

## Scan 002

Compared file SHA-256 `fba91aa8edc70235c1cfef1fb864b2f49baa824739bfc8c76f20b4261d78612c`.

| Place | File lines | Blind spans missing from first-choice text | Page text at that place |
|---|---|---|---|
| No lexical difference | | | |

3 places compared. 0 places have a lexical or encoding difference.

## Scan 003

Compared file SHA-256 `9aca57d2ba96f047da5d631d64dd1b56c0372d0e6e9a8cb984f3b5f99d79b51c`.

| Place | File lines | Blind spans missing from first-choice text | Page text at that place |
|---|---|---|---|
| integral gloss | 20–22 | quasi-nul | \int_{A_{/a}}L^{a}=\int_A L^{(a)}\ \text{est \uline{\unsure{quasi nul\|quasi-nul}}} \] pour tt \(a\) dans \(A\) |
| first left marginal note | 24–24 | \flat-isom | \margin{\(\flat\)-isos\\ \(L\to L'\)} |
| first question | 33–41 | W_\eta^{-1} ∥ B^\wedge_{Ab} | \textcircled{1} \diagram{\begin{tikzcd}[ampersand replacement=\&,row sep=.3em,column sep=1.5em] \deleted{\mathrm{Lisse}} W^{-1}_{\unsure{?\|\eta}}\mathrm{Lisse}_{Z}(A) \arrow[r] \& D_{\bullet}^{\mathrm{l.c.}}(B^{\wedge}_{\unsure{ab\|Ab}})\\ \& \rotatebox{-90}{$\simeq$}\\ \& D_{\bullet}^{\mathrm{l.c.}}(A^{\wedge}_{\unsure{Ab\|ab}})\\ \& \rotatebox{90}{$\simeq$}\\ \& \bigl[D_{\bullet}(\mathrm{Ab})\approxeq\mathrm{Hotab}\ \text{si }A\text{ est asphérique}\bigr] \end{tikzcd}} \uline{est-ce une équivalence} \uline{de catégories} ? |
| middle comparator | 37–43 | pour Quillen, peut ∥ définir aussi | \& D_{\bullet}^{\mathrm{l.c.}}(A^{\wedge}_{\unsure{Ab\|ab}})\\ \& \rotatebox{90}{$\simeq$}\\ \& \bigl[D_{\bullet}(\mathrm{Ab})\approxeq\mathrm{Hotab}\ \text{si }A\text{ est asphérique}\bigr] \end{tikzcd}} \uline{est-ce une équivalence} \uline{de catégories} ?  par \unsure{ailleurs\|Ailleurs}, peut on définir ceci comme \(M_{\bullet}\mapsto M_{\bullet}^{\flat}\) |
| bracketed Ext | 64–64 | \mathrm{Ext}_{Z}(\int_A L,\int_A M) | &\mathrm{Ext}^{i}_{\mathbb{Z}}\left(\int_A L,\int_{\unsure{A\|a}} M\right)\ \text{si }A\text{ asph} |
| bracketed question | 59–59 | serait-on ∥ = ∥ sans supposez | [\unsure{serait-ce\|serait-on} vrai \unsure{$\overline{\mathrm m}$\|même} sans supposer \(L,M\) lisses ? et peut-on y remplacer \(L,M\) par \(L_{\bullet},M_{\bullet}\) ?] |
| bottom conclusion | 68–68 | fier | \textcircled{3} Supposons \(L\) lisse, \deleted{et \(H_i(L^\flat)=0\) pour \(i<N\). \unsure{On} cherche\unsure{r} un \(L'\)}, \inserted{et \(N\in\mathbb{N}\). On cherche \(L'\in\mathrm{Ob}\,A^\wedge_{\unsure{ab\|Ab}}\) \unsure{et}} \(L\to L'\), tel que \(L^\flat\to L'^\flat\) \unsure{identifie} \(L'^\flat\) au tronqué \inserted{\unsure{homotopique}} de \(L^\flat\) en dim \(\unsure{\leq\|<}N\) |

23 places compared. 7 places have a lexical or encoding difference.

## Scan 004

Compared file SHA-256 `18a411608553dbdc9392414502f70cb378b5b7b58cfdc82b282e48de4f71fbe5`.

| Place | File lines | Blind spans missing from first-choice text | Page text at that place |
|---|---|---|---|
| list A | 9–9 | D^b_{lc} | A) \(D_{lc}^{b}(A^{\wedge}_{k})\) etc |
| list B | 11–13 | A^\wedge_h ∥ B^\wedge_h | B) \diagram{\begin{tikzcd}[ampersand replacement=\&,column sep=3em] D_{lc}^{-}(A^{\wedge}_{\unsure{k\|h}})\arrow[r,shift left=.55ex] \& D_{lc}^{-}(B^{\wedge}_{k})\arrow[l,shift left=.55ex] |
| NB | 17–17 | B^\wedge_h | \uline{NB} On a \(=\) \(D^{-}(A^{\wedge}_{k})\to D^{-}(B^{\wedge}_{k})\) |
| list C and qualifier | 19–19 | A^\wedge_K | C) Objets \uline{lisses} de \(A^{\wedge}_{\unsure{k\|K}}\) (plus gén, ds \(D^{-}(A^{\wedge}_{k})\), mais c'est moins intéressant) |
| struck display | 32–32 | Z^{(X)}\ast Y\simeq Z | \deleted{\mathbb{Z}^{(X)}\times Y\simeq\mathbb{Z}} |
| left diagram | 35–39 | = | \diagram{\begin{tikzcd}[ampersand replacement=\&,column sep=0.6em,row sep=0.25em] \& X\arrow[dd] \& \& \substack{\deleted{\unsure{A_{/a}\|A/a}}\\ X_{/b}}\arrow[dd,dash]\\ \mathbb{Z}^{(X/Y)}\arrow[dr] \& \& \& \\ \& Y \& \unsure{\longleftarrow\|=} \& \substack{Y_{/b}\\\deleted{\unsure{b\|{/b}}}} \end{tikzcd}} |
| right heads and first formula | 44–49 | LH_\bullet ∥ L\mid A_{/-} | \mathbf{A}^{\wedge}_{k}\qquad \text{\uline{lisse}}\qquad \text{\uline{colisse}} \]  \[ A^{\wedge}_{\unsure{M\|\mathcal{M}}}\qquad \unsure{L'\|\vDash}\,H_{\bullet}(L\mid A_{/a}) |
| last line at right | 63–64 | LH^\bullet ∥ L^o | &\unsure{H\|R}\\ &\unsure{\vDash\|L}\,H^{\bullet}(L^{\unsure{\bullet o\|o\|\bullet}}({}_{b}\backslash B) |

20 places compared. 8 places have a lexical or encoding difference.

## Scan 005

Compared file SHA-256 `c71ec43ee9097b575e895b105b347cbe27f4a6ab442519938b0868d1d75c1d94`.

| Place | File lines | Blind spans missing from first-choice text | Page text at that place |
|---|---|---|---|
| L evaluation | 48–49 | L(b_\phi) | \underbrace{L^{(a)}\ast k^{(b_\beta^{o})}}_{G(a)\ \text{cov. en }a\in A} &\simeq L(b_{\unsure{\beta\|\phi}})^{(\mathrm{Hom}_A(b_\beta,a))} |
| mark at left of brace | 75–75 | \angle | \unsure{\leftharpoonup\|\angle}\quad |
| separate Ds and arrow | 85–86 | D^\wedge_h | \mathbf{D}^{b}\qquad /D_{lc}^{b}(A_{k}^{\wedge})\longrightarrow \unsure{\not{D}\|D}_{lc}^{b}(\unsure{B\|D}^{\wedge}_{\unsure{k\|h}}) |
| lower-left sum and earlier strokes | 96–97 | x | \& \displaystyle\bigoplus_{i,\alpha,\beta} \bigl(L_i(b_\beta)^{(\mathrm{Hom}(b_\beta,a_\alpha)\unsure{\times\{a_\alpha\}\|Y(a_\alpha)})} |
| two branches below sum | 99–99 | b\vdash M_{i,\beta}^{(b)} | b\unsure{\mapsto\|\vdash} M_{i,\beta}^{(b)} \& \& L_i(b_\beta)^{(a_\alpha)} |
| lower-right bracket | 104–105 | k^{(a_a)} ∥ L_i^{(a)}\ast k^{(b_\beta^\bullet)} | k^{(a_{\unsure{\alpha\|a}})}\ast \bigl[\underbrace{a\mapsto\bigl(L_i^{(a)}\ast k^{(b_{\beta}^{\unsure{o\|\bullet}})}\bigr)}_{M_{i\beta}} |
| foot left | 112–113 | k^{(x_\alpha)} | k^{(\unsure{a_\alpha\|x_\alpha})}\ast\bigl[b\unsure{\longrightarrow\|-}M_{i\beta}^{(b)}\bigr] \simeq M_{i\beta}(a_\alpha)^{(\mathrm{Hom}_A(b,a_\alpha))} |
| foot right cancellation and sum | 117–118 | L_? | b\longmapsto\deleted{L_{\unsure{i\|?}}}\bigoplus_{\alpha,\beta} L_i(\unsure{b_\beta\|p_\beta})^{(\mathrm{Hom}(b_\beta,a_\alpha)\times\mathrm{Hom}(b,a_\alpha))} |

24 places compared. 8 places have a lexical or encoding difference.

