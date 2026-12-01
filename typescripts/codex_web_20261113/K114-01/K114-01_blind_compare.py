"""Compare the independent crop readings to identified passages in the page files.

Run with Python 3, from any directory. The default is the adjacent pages/
directory. --pages also accepts the page files as they stood at first reading.
The data below couple each actual TeX locus with its reading in plain text;
brackets in a reading enclose canceled text. TikZ paths and composite glyphs
are interpreted in that column. The independent input is the unmodified TSV.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json

HERE = Path(__file__).resolve().parent
ID = "K114-01"
LOCI = json.loads(r'''[[2, "item 1, left pen mark", "\\unsure{\\leftrightarrow|\\leftarrow}", "↔ or ←", "Drawn as the observed shaft with one short lower barb at either end."],
[2, "item 1", "1\\quad Morphisms of asph. structures?", "1 Morphisms of asph. structures?", ""],
[2, "item 1, second line", "Inverse images?", "Inverse images?", ""],
[2, "pale upper-right word", "Asphéricité", "Asphéricité", ""],
[2, "item 2, circled number and abbreviation", "\\textcircled{2}\\quad \\unsure{Contractors|Contr. tors}", "2 Contractors", "The dot and the space after the first group stand apart. Read Contr. tors."],
[2, "item 3, circled number and slice", "\\textcircled{3}\\quad Induced structures on $\\unsure{M_{/a}|M_{/m}}", "3 M_{/a}", ""],
[2, "at right of item 3", "\\mathrm{VI}", "VI", ""],
[2, "left of items 4, 5, 6", "\\llap{---\\enspace}", "three dashes", ""],
[2, "item 4, prefix and following word", "\\deleted{\\unsure{auto}}duality", "[auto]duality", ""],
[2, "item 5, short abbreviation", "\\unsure{lg.|alg.}", "lg.", ""],
[2, "item 5 ending", "can. modelizer?", "can. modelizer?", ""],
[2, "interlinear item 6", "\\inserted{6.\\quad Existence theorems for test functors}", "6. Existence theorems for test functors", ""],
[2, "right of insertion", "\\mathrm{V}}}$ ? Also $\\overline{\\underline{\\mathrm{VII}}}", "V ? Also VII", ""],
[2, "item 7, old and current digit", "\\deleted{\\unsure{6}}7.", "[6]7.", ""],
[2, "item 7", "Finiteness conditions in an elementary", "Finiteness conditions in an elementary modelizer?", ""],
[2, "item 8, old and current digit", "\\deleted{\\unsure{7}}8.", "[7]8.", ""],
[2, "item 8, unusual word", "\\unsure{cohomology|chomology}", "cohomology", ""],
[2, "left and right marks, 7–9", "\\draw[<->]", "dot, two-headed curved arrow, tall right rule", ""],
[2, "item 9, old and current circled digit", "\\deleted{\\unsure{8}}\\textcircled{9}", "[8]9", ""],
[2, "item 9, character", "\\unsure{\\Delta f|\\Delta^{f}}", "plain triangle with baseline f", "The interior oblique has a separate run down to the base. Encode the double stroke. Keep the slight rise of f as an alternative."],
[2, "item 9, canceled word before its", "\\unsure{finite|joint}", "finite", ""],
[2, "item 9, unusual plurals", "\\unsure{subsimplexes|subsimplices}", "subsimplexes", "The pen lifts after l. Its compressed terminal cannot distinguish both plurals. Retain the first reading and both candidates."],
[2, "item 9 last words", "submodelizers of $(\\mathrm{Cat})$.", "submodelizers of (Cat).", ""],
[2, "tail, two renumbered items", "\\deleted{\\unsure{6}}7) and \\deleted{\\unsure{7}}8)", "[6]7) and [7]8)", ""],
[2, "tail, second line", "2, 3, \\deleted{8}9", "2, 3, [8]9", ""],
[2, "tail, Roman number", "\\mathrm{IV}", "IV", ""],
[2, "tail, third line", "1, 4, 5, 6", "1, 4, 5, 6", ""],
[2, "archive pencil", "% archive sheet number: 1", "1", ""],
[3, "three-line display, line 1", "\\mathord{\\ooalign{\\hfil$\\Delta$\\hfil\\cr\\hfil\\raisebox{\\depth}{\\resizebox{.32em}{.49em}{/}}\\kern.12em\\hfil\\cr}}^{f}", "double-stroked triangle, raised f", ""],
[3, "line 2", "\\mathord{\\ooalign{\\hfil$\\square$\\hfil\\cr\\kern.20em\\raisebox{.04ex}{\\rule{.045em}{.62em}}\\hfil\\cr}}", "double-stroked square, double-stroked square with raised f", ""],
[3, "line 3", "\\mathbb{O},\\quad \\mathbb{O}^{f}", "double-stroked round O, double-stroked round O with raised f", ""],
[3, "below symbols", "\\unsure{\\mathcal{B}|\\mathfrak{B}|B}_{f}(I)", "calligraphic B with subscript f, (I)", ""],
[3, "phrase after (I)", "weak test category?", "weak test category?", ""],
[3, "right annotation, line 1", "$(\\mathrm{Ord})$ has asph. str", "(Ord) has asph. str", ""],
[3, "right annotation, line 2", "or contr. str.", "or contr. str.", ""],
[3, "right annotation, line 3", "Cf \\unsure{p|p.} 74", "Cf p 74", ""],
[3, "lower question", "total $0$-connectedness", "total 0-connectedness", ""],
[3, "lower question, sign", "\\overset{?}{\\Longrightarrow}", "question above a double right arrow", ""],
[3, "lower question, final words", "total asphericity ?", "total asphericity ?", ""],
[3, "interior of lower face", "!Moreover, when these conditions", "pale reversed type in horizontal lines", ""],
[3, "archive pencil", "% archive sheet number: 2", "2", ""],
[4, "heading", "\\mspage{350}", "350", ""],
[4, "clause (iii), functor", "i^{*}(x)", "i^*(x)", ""],
[4, "next display, left and gap", "i^{*}(C)\\qquad A", "i^*(C), unfilled interval", ""],
[4, "display, right", "A^{\\wedge}_{\\underline{W}_{\\unsure{o|0}}}", "A with upper roof and low underlined W with subscript o", ""],
[4, "definition over equality", "\\overset{\\mathrm{def}}{=}", "def", ""],
[4, "canceled before and if", "\\deleted{and if then}", "and if then", ""],
[4, "right edge", "then} and if the contractibility", "and if", ""],
[4, "canceled after non-trivial", "iff the one of $A^{\\wedge}$ is, and", "iff the one of A with roof is,", ""],
[4, "canceled beginning of following line", "is, and} then", "and", ""],
[4, "interlinear word", "\\inserted{strict}", "strict", ""],
[4, "canceled at Proof:", "\\deleted{the last}", "the last", ""],
[4, "last before statement", "l\\deleted{\\unsure{q}}ast", "last with possible overwritten q", "An arc projects below the a. Retain the doubtful earlier q with live last."],
[4, "pen by corollary 1.", "\\draw[line width=.55pt]", "stepped pen stroke", ""],
[4, "test category, first W", "\\unsure{\\underline{W}|\\underline{\\mathbb{W}}}", "ordinary underlined W", "Against the W after 'on' and the heading W, a second dark edge is visible. Put the double-struck reading first, retaining plain W as a possibility."],
[4, "But, overtyped letter", "B\\deleted{y}ut", "y beneath u", ""],
[4, "two W's in equation", "\\underline{W}=\\underline{W}_{\\infty}", "underlined W = underlined W with subscript infinity", ""],
[4, "which after equation", "\\deleted{\\unsure{t}}which", "w over an older letter", ""],
[4, "early reference", "prop.3", "prop.3", ""],
[4, "near middle, emphasis", "\\uline{not}", "not underlined", ""],
[4, "after a) and b)", "\\deleted{\\unsure{in|or}}\\handwritten{of}", "of in pen over in", "An apparent closed counter in the first old letter admits on, though the pen covers the decisive part. Put on first; retain in and or."],
[4, "minutes thought", "minute\\unsure{'s|s}", "minute's", ""],
[4, "I … very silly", "\\deleted{am}feel", "am beneath fe of feel", ""],
[4, "trivial, superposed letters", "triv\\deleted{ai}ial", "ai and ia", ""],
[4, "interlinear suffix", "total\\inserted{ly}", "ly above total", ""],
[4, "before taking", "without \\deleted{not}", "not canceled", ""],
[4, "first product", "products $a\\mathbin{\\mathrm{x}}b$", "axb", ""],
[4, "already implies", "impl\\deleted{y}\\handwritten{\\unsure{ies|ys}}", "y beneath ies", ""],
[4, "heading and number", "\\uline{Proposition} 4.", "Proposition underlined, 4.", ""],
[4, "heading W", "category, $\\underline{W}$ a basic localizer", "underlined W", ""],
[4, "after W-infinity", "\\deleted{\\unsure{$=$ usua|: usua}}", "= usua canceled", ""],
[4, "clauses (i), (ii)", "\\deleted{\\unsure{-}}(ii)", "(i), dash at the opening of (ii)", ""],
[4, "after aspheric in (ii)", "-aspheric\\deleted{\\unsure{.|,}}", "a canceled period after c", "Only the low typed x can be identified in the crop. Set it visibly and retain the possible canceled punctuation as alternatives."],
[4, "clause (ii) reference", "p.170\\unsure{.|,})).", "(cf. section 65 A) , def.1 p.170.)).", "The tiny mark slants slightly, but lacks the usual lower tail of a comma. Keep the period first and the comma as an alternative."],
[4, "clause (iii), canceled", "\\deleted{$a\\mathbin{\\mathrm{x}}b$ is}", "axb is", ""],
[4, "live product", "the product $a\\mathbin{\\mathrm{x}}b$ in $A^{\\wedge}$", "axb in A with roof", ""],
[4, "proof heading", "\\uline{Proof}.", "Proof underlined; following stop", ""],
[4, "line of numbered clauses", "\\mathrm{(i)}\\qquad\\mathrm{(ii)}\\qquad\\mathrm{(iii)}\\quad ,", "(i) [gap] (ii) [gap] (iii) ,", ""],
[4, "last two W subscripts", "where $\\underline{W}_{o}$", "o, o", ""],
[4, "last word", "namely", "namely", ""],
[4, "archive pencil", "% archive sheet number: 3", "3", ""],
[5, "head", "\\mspage{1}", "1", ""],
[5, "top diagram", "\\mathrm{M}\\arrow[l,\"{i^{*}}\"'] \\& M'\\arrow[l,\"f\"',very thick]", "A-roof ←(i*) M ←(f) M′", ""],
[5, "top diagram lower tier", "M_{\\mathrm{as}} \\& M'_{\\mathrm{as}}", "M_as and M′_as", ""],
[5, "second diagram, right node", "\\unsure{M|\\underline{M}}", "M, possibly underlined", "The short stroke ends at the left stem; reproduce it at that position."],
[5, "second diagram, arrows", "A\\arrow[r,\"i\"]\\arrow[dr,dashed]", "A →(i) M, A dashed to M_as, M_as hooks up to M", ""],
[5, "question beside diagram", "\\unsure{.|-} asphérique $\\overset{?}{\\Longrightarrow}$", "i M_as. asphérique, questioned implication, i* conservatif et fidèle", ""],
[5, "NB implication", "$A\\xrightarrow{f}B$ asphérique, alors $f^{*}:B^{\\wedge}\\longrightarrow A^{\\wedge}$", "A →(f) B, f* from B-roof to A-roof", ""],
[5, "NB connector before fidèle", "\\unsure{i.e|et}", "i.e", ""],
[5, "NB cocrible, overwritten expression", "f(\\unsure{\\mathrm{Ob}\\,A|\\mathrm{Ob}(A)})", "f(Ob A)", ""],
[5, "NB, end", "est $\\unsure{B}$", "est B", ""],
[5, "slanted note, first half", "i.e. pour tt $b\\in\\mathrm{Ob}\\,B$ $\\exists a\\in A$ et $f(a)\\to b$", "i.e. pour tt b ∈ Ob B ∃ a ∈ A et f(a) → b", ""],
[5, "slanted note, last words", "i.e $A_{/b}\\ne\\varnothing$ OK", "i.e A_/b ≠ ∅ OK", ""],
[5, "second slanted note", "Mais il faut une \\unsure{petite} hypothèse sur $\\underline{W}$ !", "Mais il faut une petite hypothèse sur W !", ""],
[5, "first crossed words", "\\deleted{En effet}", "En effet", ""],
[5, "live equivalence and deleted duplicate", "\\text{fidèle}\\ \\deleted{\\unsure{\\Longleftrightarrow}}\\ \\Longleftrightarrow", "f* conservatif ⇔ f* fidèle [⇔] ⇔", ""],
[5, "deleted terminal f-expression", "\\unsure{f^{*}(|f_{*}(}", "f with upper star, open parenthesis", "A dark point lies below the vertical. Put the lowered shriek first; retain upper and lower star."],
[5, "crossed trial start", "\\deleted{\\unsure{Soit}}Supposons", "Soit beneath Supposons", ""],
[5, "crossed trial objects", "\\deleted{\\unsure{a}}b\\to b'", "a beneath b, then b → b′", ""],
[5, "crossed trial formula", "f^{\\unsure{*|'}}(b)\\to f^{*}(b')$ iso.", "f*(b) → f*(b′) iso.", ""],
[5, "square-bracketed formula", "\\left[f^{*}(x)=\\varnothing_{A^{\\wedge}}\\ \\Longrightarrow\\ x=\\varnothing_{B^{\\wedge}}\\right]", "f*(x) = ∅_(A-roof) ⇒ x = ∅_(B-roof)", ""],
[5, "crossed word below formula", "\\unsure{donc} $\\underset", "donc", ""],
[5, "crossed lower slice", "\\unsure{A|\\Lambda}_{/f^{*}(b)}", "A with low /f*(b)", "Both diagonals are visible, with no independent crossbar. Put Lambda first and keep A as an alternative."],
[5, "above first Hom, symbol", "\\unsure{A_{/}|\\Lambda_{/}}\\ \\unsure{\\longrightarrow|\\longleftrightarrow}", "A with low slash, right arrow", ""],
[5, "first Hom exponent", "f^{\\unsure{*|i}}(x)", "star above f", "A detached dot and a short vertical below it read as i. Keep star as an alternative."],
[5, "between Hom lines", "\\qquad\\Vert", "vertical parallel strokes", ""],
[5, "second Hom", "\\operatorname{Hom}_{B}(f(a),x)", "Hom_B(f(a),x)", ""],
[5, "right column, exponent", "Mais $f^{\\unsure{*|'}}(x)", "star above f", "The raised mark is a single bent stroke. Give prime first, and keep star."],
[5, "right column, subscript on empty set", "\\varnothing_{\\unsure{B^{\\wedge}|A^{\\wedge}}}", "B-roof", ""],
[5, "right Hom, overwritten argument", "\\deleted{\\unsure{f(a)}}b,x", "f(a) beneath b", ""],
[5, "right column last line", "b\\in f(\\mathrm{Ob}(A))", "b ∈ f(Ob(A))", ""],
[5, "crossed deduction", "Il faut en déduire que $\\operatorname{Hom}(b,\\unsure{a|x})=\\varnothing", "Il faut en déduire que Hom(b,a) = ∅", ""],
[5, "end of crossed deduction", "\\forall b\\in\\unsure{\\mathrm{Ob}\\,B|B}", "∀ b ∈ Ob B", ""],
[5, "second crossed start", "Plus \\unsure{gén$^{\\mathrm{alt}}$.|gén$^{\\mathrm{lt}}$.} un \\unsure{morphis|morphis.}", "Plus génᵃˡᵗ. un morphis", ""],
[5, "insertion above conclusion", "\\inserted{ ou conservatif}", "ou conservatif", ""],
[5, "conclusion and insertion locus", "$i^{*}$ est fidèle\\inserted", "i* est fidèle", ""],
[5, "l'est, abbreviation", "l'est, \\unsure{i.e|i.e.}", "i.e", ""],
[5, "emphasis", "\\uline{générateur}", "générateur", ""],
[5, "empty case", "$M_{\\mathrm{as}}=\\varnothing$ / Il faudrait alors que $A=\\varnothing$", "M_as = ∅ / Il faudrait alors que A = ∅", ""],
[5, "next two equations", "$A^{\\wedge}=\\{e\\}$, donc $A^{\\wedge}_{\\mathrm{as}}=\\varnothing$", "A-roof = {e}, A-roof_as = ∅", ""],
[5, "overwritten before the counterexample", "\\deleted{\\unsure{d}}\\uline{O.K}.", "d below O.K.", ""],
[5, "counterexample", "Contr'exemple ! Peut-on avoir $M_{\\mathrm{as}}=\\{a\\}$", "Contr'exemple ! Peut-on avoir M_as = {a}", ""],
[5, "canceled at DPS", "\\deleted{Alors} DPS", "Alors", ""],
[5, "following DPS", "DPS $A=\\{a\\}$, \\deleted{$A^{\\wedge}\\simeq(\\mathrm{Ens})", "A = {a}, A-roof ≃ (Ens)", ""],
[5, "struck continuation", "A_{\\mathrm{as}}^{\\wedge}$} $=$ \\unsure{ens uniponctuels|ens uniponctuel}", "A-roof_as is crossed, = ens uniponctuels is live", "The upper strike passes through A and above the equals sign and words. Retain the first-pass boundary."],
[5, "lower definition", "\\deleted{M_{\\mathrm{as}}=\\{x\\in\\mathrm{Ob}\\,M\\mid\\mathrm{H}}\\mathrm{om}(a,x)\\ \\text{de cardinal }1\\}", "M_as = {x ∈ Ob M | Hom(a,x) de cardinal 1}", ""],
[5, "lower right", "\\unsure{donc|disons}", "donc", "The letter after d has no secure dot, but the ending loops and has room for two syllables. Both readings remain, with donc first."],
[5, "canceled bottom line", "\\deleted{il faut qu'on ait}", "il faut qu'on ait", ""],
[5, "archive pencil", "% archive sheet number: 4", "4", ""],
[6, "head", "\\mspage{2}", "2", ""],
[6, "opening", "G=\\mathrm{End}(a)", "G = End(a)", ""],
[6, "G-set notation", "A^\\wedge\\simeq(G\\text{-ens})", "A-roof ≃ (G-ens)", ""],
[6, "condition on G", "G=\\{\\mathrm{id}_a\\}", "G = {id_a}", ""],
[6, "singletons", "$A^\\wedge_{\\mathrm{as}}=$ Ens uniponctuels", "A-roof_as = Ens uniponctuels", ""],
[6, "Hom criterion", "$M_{\\mathrm{as}}=\\{\\,x\\in\\mathrm{Ob}\\,M\\mid\\mathrm{Hom}(a,x)\\ \\text{card }1\\,\\}$", "M_as = {x ∈ Ob M | Hom(a,x) card 1}", ""],
[6, "canceled lead-in", "\\unsure{donc|dans}", "donc", ""],
[6, "counterexample", "Contr'exemple : $M$ cat. discrete", "Contr'exemple : M cat. discrete", ""],
[6, "cardinal and marks", "$\\geq 2$, !", "≥ 2, !", ""],
[6, "after de façon que", "\\unsure{i^*|u^*}$ soit", "i* soit canceled", ""],
[6, "live functor", "$M\\to M_{\\mathrm{as}}^\\wedge$", "M → M_as-roof", ""],
[6, "end of live passage", "fidele et conservatif.", "fidele et conservatif.", ""],
[6, "left margin and rule", "\\fill (0,.24)", "dark crescent, three sweeping horizontal strokes", ""],
[6, "crossed region", "\\deleted{\n\\diagram", "one canceled block beginning at first diagram", ""],
[6, "upper crossed diagram", "\\arrow[rr,bend right=23]", "A → M ←(f*) M′ and bent A → M′", ""],
[6, "first limit", "\\underset{\\leftrightarrow}{\\lim}", "lim with two-headed arrow below", ""],
[6, "adjoint existence", "$f_!$ existe donc", "f! existe donc", ""],
[6, "abbreviated quantifier", "tt foncteur sur $M'$", "tt foncteur sur M′", ""],
[6, "second limit", "\\underset{\\leftarrow}{\\lim}", "lim with left arrow below", ""],
[6, "representability", "\\unsure{representable|représentable}", "representable", "A detached stroke between the p's descender and the s marks the medial é. Write représentable."],
[6, "verification clause", "vérifier des conditions qui l'assurent", "à vérifier des conditions qui l'assurent", ""],
[6, "before faire", "quitte peut-être \\unsure{:|à}", "colon", "The lower dot is partly open and the upper point has no clear slant. Retain colon first and à as an alternative."],
[6, "qualification", "des hyp. d'admissibilité sur $f^*$", "des hyp. d'admissibilité sur f*", ""],
[6, "lower diagram", "M \\arrow[r,shift left,\"f_!\"] \\& M' \\arrow[l,shift left,\"f^*\"]", "M →(f!) M′ with lower left arrow f*", ""],
[6, "question", "$M_{\\mathrm{as}}$ dans $M'_{\\mathrm{as}}$ ?", "M_as dans M′_as ?", ""],
[6, "condition and inclusion", "$f_!(A^\\wedge_{\\mathrm{as}})\\subset B^\\wedge_{\\mathrm{as}}$ ?", "f : A → B asphérique, f!(A-roof_as) ⊂ B-roof_as ?", ""],
[6, "example", "$B$ ponctuelle", "B ponctuelle", ""],
[6, "old words at foot", "\\deleted{\\illegible{2}}", "two unreadable words", ""],
[6, "last category symbol", "\\unsure{A|\\Delta}", "A", "The low closing horizontal bars give a triangular outline. Give Delta first; A is still possible within the overwritten form."],
[6, "archive pencil", "% archive sheet number: 5", "5", ""]]''')
VERSIONS = json.loads(r'''{"2": {"first": "391beb52e4bd209c2b408f355336f14fa83eeb01357e9a94b6647c49664a5d76", "edition": "bb978f1972dbb2a4684e32f0db4c1c110a841247fc5116a100412e49e9c09507", "restore": [[43, 43, "$"],
[44, 51, "un"],
[52, 52, "ur"],
[53, 64, ""],
[66, 67, "left"],
[68, 68, "ight"],
[69, 69, "rro"],
[70, 107, "|"],
[108, 109, "lefta"],
[110, 111, "ro"],
[112, 133, ""],
[134, 134, "$"],
[248, 248, "\\unsure{Contractors|"],
[259, 259, "}"],
[455, 455, "\\unsure{"],
[459, 459, "}"],
[517, 517, "\\unsure{"],
[520, 520, "|alg.}"],
[1167, 1277, ""],
[1284, 1284, "\\Delta "],
[1286, 1288, "\\Delta"],
[1589, 1591, ""],
[1813, 1814, ""]]}, "3": {"first": "a36bc351fcf40ae3727a2e4579935ef22e3127b70753e3bb0463ba3e5668804e", "edition": "aa2c653417663f7fa78119c4dfc53897ec17d0120b3d337969495d000b0925b9", "restore": [[550, 550, "\\unsure{"],
[551, 551, "|p.}"],
[678, 679, ""]]}, "4": {"first": "428cbaddbf4583cddcf1e7dccebb6243fd5e16a6c45dc2ccf6899020d0bd75b8", "edition": "d46ab6eb5e2824fa78c049351c72e33d1a068859b9c7ba034aaa895b18b07197", "restore": [[989, 997, ""],
[998, 999, ""],
[1012, 1012, "\\mathbb{"],
[1013, 1013, "}"],
[1588, 1591, ""],
[2672, 2672, "\\unsure{"],
[2673, 2673, "}"],
[2724, 2753, ""],
[2761, 2761, "\\unsure{"],
[2762, 2763, ""],
[2764, 2773, ""],
[2820, 2823, ""],
[3404, 3405, ""]]}, "5": {"first": "f1f1de35cc6c82d184bd160db29b27e9af06cb006cc4264a372d034c0b8050b7", "edition": "78a3f989453b150ad658309fb6b0dd5a81e28ca101ef9597e33f0027570b4ba5", "restore": [[679, 679, "unsure{M|\\unde"],
[681, 690, "in"],
[692, 735, "M"],
[737, 739, ""],
[861, 861, "\\unsure{"],
[862, 862, "|-}"],
[1597, 1604, ""],
[1717, 1723, "'"],
[1958, 1958, "A|"],
[1965, 1967, ""],
[2036, 2036, "\\unsure{"],
[2042, 2042, "}"],
[2269, 2269, "*|"],
[2270, 2272, ""],
[2433, 2439, "*"],
[2440, 2441, "'"],
[2460, 2460, "\\unsure{"],
[2469, 2469, "}|A^{\\wedge}"],
[2667, 2667, "\\unsure{"],
[2668, 2668, "|x}"],
[3604, 3605, ""]]}, "6": {"first": "42fc1bb05662a93fb2619a47bc53b475703a5ce8eb724c196b315c3dbfe1d22b", "edition": "8a1df6549648477e1993151928d117df9f9c123ae0604bf442206e97080ac82c", "restore": [[321, 321, "\\unsure{"],
[325, 325, "|dans}"],
[519, 536, ""],
[696, 712, ""],
[1801, 1801, "\\unsure{representable|"],
[1814, 1814, "}"],
[1877, 1877, "\\unsure{"],
[1878, 1878, "|à}"],
[2315, 2315, "A|"],
[2321, 2323, ""],
[2339, 2340, ""]]}}''')

def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def first_pass(file, scan):
    text = file.read_text(encoding="utf-8-sig")
    meta = VERSIONS[str(scan)]
    if sha(text) == meta["first"]:
        return text
    if sha(text) != meta["edition"]:
        raise ValueError(f"Unrecognized version of {file.name}")
    # Undo the recorded later edits against these exact text coordinates.
    for start, stop, old in reversed(meta["restore"]):
        text = text[:start] + old + text[stop:]
    if sha(text) != meta["first"]:
        raise ValueError(f"First-pass fingerprint mismatch for {file.name}")
    return text

def normalize(text):
    return " ".join(text.split())

def cell(text):
    return text.replace("|", r"\|").replace("\n", " ")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", type=Path, default=HERE/"pages")
    parser.add_argument("--report", type=Path, default=HERE/(ID+"_blind_compare.md"))
    opts = parser.parse_args()
    with (HERE/(ID+"_blind.tsv")).open(encoding="utf-8-sig", newline="") as f:
        blind = {(int(r[0]), r[1]):r[2] for r in list(csv.reader(f, delimiter="\t"))[1:]}
    assert len(blind) == len(LOCI) == len({(n,k) for n,k,*_ in LOCI})
    pages = {n:normalize(first_pass(opts.pages/f"{ID}_114_scan{n:03}.tex",n)) for n in range(2,7)}
    differences, checked = [], []
    for n, place, tex, first, decision in LOCI:
        ink = blind[n,place]
        negative = tex.startswith("!")
        excerpt = tex[1:] if negative else tex
        observed = normalize(excerpt) in pages[n]
        if observed == negative:
            raise ValueError(f"Expected locus was not verified: {n} {place}: {excerpt}")
        same = normalize(ink) == normalize(first)
        if not same and not decision:
            raise ValueError(f"Unresolved comparison: {n} {place}")
        checked.append((str(n),place,tex,first,ink,"agrees" if same else "differs"))
        if not same:
            differences.append((str(n),place,first,ink,decision))
    def table(head, rows):
        return "\n".join("| "+" | ".join(cell(x) for x in row)+" |" for row in [head,["---"]*len(head),*rows])
    report = "# Independent crop reading compared with the first page files\n\n"
    report += f"{len(checked)} located readings, {len(differences)} differences. The comparison concerns the primary readings; the audit also records changes to alternatives, accents and layout.\n\n"
    report += table(["Scan","Place","First page reading","Blind reading","Decision on the crop"], differences)
    report += "\n\n## Located TeX and readings\n\nA leading ! on a locator tests for the absence of mirrored type on the manuscript face. Where a locus spans a graphic or several lines, the third column gives a distinguishing part of the actual TeX. The interpreted column records the reading of that locus in the first-pass page.\n\n"
    report += table(["Scan","Place","First-pass TeX locator","First-pass reading","Blind reading","Result"],checked)
    opts.report.write_text(report+"\n", encoding="utf-8")
    print(f"{len(checked)} checked; {len(differences)} differences")

if __name__ == "__main__":
    main()
