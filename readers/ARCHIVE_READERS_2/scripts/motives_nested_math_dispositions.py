"""Persist the manually reviewed dispositions for the 56 owned audit candidates.
This does not change sources and does not claim a mathematical statement check.
"""
from pathlib import Path
import json, hashlib, re, collections, datetime
O=Path(__file__).resolve().parents[1]; S=O.parent/'archive_work'; R=O/'reports'
audit_path=R/'BOOK_NESTED_MATH_AUDIT.json'; audit=json.loads(audit_path.read_text())
rows=[x for x in audit['candidates'] if x['page'].split('_')[0] in {'10','12','13'}]
assert len(rows)==56

decisions={
 '13_scan005-I0001':('verbal-sign expansion','In de même que, barred m is the verbal sign même. The insertion means as well as an; no symbolic m is part of the mathematical statement.'),
 '13_scan010-I0003':('verbal-sign expansion','The third doubt alternative modifies composante connexe: barred m means same. The symbolic sigma alternative, the nested deleted c, S^{i}, and S remain unchanged.'),
 '13_scan010-U0008':('verbal-sign expansion','Only the barred-m alternative becomes same in the phrase same connected component. Deleted c and the separate mathematical sigma alternative are retained exactly.'),
 '13_scan023-U0018':('abbreviation expansion','The raised t completes the abbreviation élém^t for élément in cet élément. Both alternatives become element; there is no mathematical exponent t.'),
 '13_scan034-D0007':('ordinary prose inside math formatting','The deleted alternative g fixe is a verb phrase, g fixes, in the transporter argument. fixe is not an exponent or named object here. The other alternative gamma Tra, both mathematical letters, the thin space, alternatives, and deletion are retained.'),
 '13_scan037-U0004':('abbreviation expansion','In invariante p^r/par G_K, p^r is an abbreviation of the preposition par. Both alternatives mean under; G_K is unchanged.'),
 '13_scan037-I0004':('abbreviation expansion','The final G/G^circ over Q est c^t uses c^t for constant. Every displayed mathematical subexpression, including v, pi_1, G/G^circ, and the deleted Q alternatives, is retained.'),
 '13_scan048-D0002':('verbal-sign expansion','Il revient au = de dire que uses = for même, hence amounts to the same. No equation is being altered.'),
 '13_scan048-D0008':('verbal-sign expansion','The separate final deletion Il revient au = de on raw line38 has the same verbal même construction; it is not an equality between expressions.'),
 '10_scan008-I0001':('abbreviation expansion','Raised rm ts belongs to the plural abbreviation éléments. English places homogeneous before elements; all alternatives and nested deletions remain. The removed superscript is word typography.'),
 '10_scan008-U0003':('abbreviation expansion','élém^{rm ts}|élém. denotes elements in a system of homogeneous elements. Both alternatives are retained as elements; no symbolic superscript is involved.'),
 '10_scan008-U0005':('abbreviation expansion','In à engendrement fini, the raised t completes the word engendrement. Finitely generated is the English construction, with all three readings retained; no exponent is mathematical.'),
 '10_scan008-D0003':('verbal sign and abbreviation expansion','The deleted passage expands the raised endings of corresp. to correspond and translates the verbal = alternative to the same. Mathematical alternatives mathcal C and tau are preserved, as are the nested marks.'),
 '10_scan008-U0008':('abbreviation expansion','Raised rm dt and rm t are endings of the verb corresp., not powers. Both readings become correspond.'),
 '10_scan008-U0009':('verbal-sign expansion','The middle = alternative in à des ... is the supplied verbal même reading. The two symbolic alternatives mathcal C and tau remain exactly; no equality relation is removed.'),
 '10_scan008-U0017':('abbreviation expansion','This is the second occurrence, on raw line26, of à engendrement fini. The superscript t ends a word; all three alternatives survive in finitely generated.'),
 '10_scan015-D0006':('unchanged mathematics in English phrase order','The only projected difference is the order of the separate formulas varphi and C in la forme varphi de C-polarisation versus the C-polarization form varphi. Every subformula is unchanged, and the forms and their relationship are the same.'),
 '10_scan025-D0006':('verbal-sign expansion','The deleted phrase le = cône uses = for même, translated same cone. The varphi formula and all doubtful alternatives remain.'),
 '10_scan027-U0007':('abbreviation expansion','The raised t is the ending of canoniquement in canoniquement associé. Both alternatives become canonically; no variable or exponent is changed.'),
 '10_scan093-U0006':('abbreviation expansion','canon^{mathrm t} modifies associée and expands to canonically. The superscript is a word ending, not mathematical notation.'),
 '10_scan103-I0001':('ordinary prose inside math formatting','The insertion says where one grades the second side by p. The numeral2 is unchanged; French ordinal alternatives em/eme become English nd/nd. They are linguistic ordinal endings, not object-label exponents. The mathematical p and enclosing graphic are unchanged.'),
 '10_scan148-I0001':('verbal-sign expansion','de =/a = are verbal same/even alternatives in the parenthetical insertion. The two expressions A(G)^n=A^G(S_n) and A(G)^*=coprod A(G)^n, including n and infinity, remain exact.'),
 '10_scan159-U0019':('abbreviation expansion','Co-Alg^{mathrm es} is the abbreviated plural word Co-Algèbres, here coalgebras. Both word readings remain; the raised es is not a symbolic exponent.'),
 '10_scan161-D0010':('verbal-sign expansion','Il revient au = de is the phrase amounts to the same thing to. The sign is verbal même.'),
 '10_scan172-I0004':('abbreviation expansion','p^t is the word point in par un point de G. G, A_0, and the vee/nu/v alternatives are unchanged.'),
 '10_scan177-D0004':('verbal-sign expansion','The doubtful = completes revient au même. The doubt remains around same, and the separate doubtful de se donner remains translated; no equation is altered.'),
 '12_scan002-I0002':('verbal-sign expansion','The archive glossary explicitly gives the half sign before a word as semi-. Here half simple is semisimple, a word describing the abelian category, not multiplication by1/2.'),
 '12_scan003-I0005':('verbal-sign expansion','la = parité means the same parity. The formulas i, M_i ne0, and n are unchanged.'),
 '12_scan008-I0003':('abbreviation expansion','dgr with a raised circle abbreviates degré in absolute transcendence degree, confirmed by its explicit degré alternative. The nested Q/R mathematical alternatives remain exact.'),
 '12_scan008-U0010':('abbreviation expansion','Both dgr-circle and degré are the ordinary word degree, not a degree symbol attached to a mathematical object. Both readings remain.'),
 '12_scan015-I0004':('ordinary prose inside math formatting','The Ob/de alternative distinguishes the symbolic operator Ob from the French preposition de. Only de is translated to of; operatorname Ob and mathcal C are unchanged.'),
 '12_scan023-U0012':('verbal-sign expansion','de =/barred m un foncteur is de même, translated likewise. Both equivalent verbal alternatives are retained.'),
 '12_scan024-U0005':('verbal-sign expansion','Sentence-initial De =/barred m means Likewise. The following projective-system formulas are outside the changed word and remain intact.'),
 '12_scan034-D0001':('abbreviation expansion','Within the deletion, raised n completes déf^n, definition. The separate mathematical longrightarrow alternative remains; only the word ending disappears from the math-token projection.'),
 '12_scan034-U0002':('abbreviation expansion','définie|déf^n|déf. is translated defined|definition|definition. The raised n ends a word; every alternative remains.'),
 '12_scan034-U0003':('verbal-sign expansion','et de =/barred m means and likewise, describing the analogous category inclusion. Neither alternative is an equation.'),
 '12_scan038-U0004':('verbal-sign expansion','on aura barred m/= means we shall even have before the next inclusion. The genuinely symbolic eqsim alternative is deliberately retained; only the two verbal alternatives become even.'),
 '12_scan043-D0007':('verbal-sign expansion','The deleted marginal paragraph says H^i(X) and H^i(U) have the same component. Only barred m is removed from the explicit-math projection; all indices, D quotients, alternatives n-1/i-1, and Z^{sigma_i} remain identical. et inside a text alternative is translated and.'),
 '12_scan048-I0001':('ordinary prose inside math formatting','The varinjlim subscript describes U as open and dense. ouvert becomes open, while dense, all relation alternatives, indices, U/M, Z, and0/n remain exact. This is a verbal indexing condition, not an object name.'),
 '12_scan057-U0001':('verbal-sign expansion','elles-mêmes uses the barred-m/= abbreviation for the reflexive word, translated themselves with both readings preserved.'),
 '12_scan057-U0003':('verbal-sign expansion','De même at the beginning of the second item becomes Likewise; barred m and = are alternative verbal signs.'),
 '12_scan112-I0002':('abbreviation expansion','eff^t modifies admissible and expands to effectively; the raised t is an adverb ending.'),
 '12_scan112-I0003':('abbreviation expansion','The second eff^t, in the conclusion concerning check F(-n), also modifies admissible. The exponent-like t is a word ending; the actual -n is preserved outside it.'),
 '12_scan113-I0001':('abbreviation expansion','eff^t-admissible expands to effectively-admissible. The raised t completes the descriptive word and is not a variable exponent.'),
 '12_scan113-D0005':('abbreviation expansion','The deleted eff^t admissible phrase expands to effectively admissible. Its deletion and surrounding mathematical weight j remain unchanged.'),
 '12_scan114-D0002':('abbreviation expansion','The only removed math segments are the raised word endings of c^t tordu in the two nested insertions/deletions, rendered suitably twisted. The mathematical R^d f_*(Q_{ell Y}) is identical, and all nesting is preserved. This disposition concerns word-level abbreviation typography, not a new reading of c^t.'),
 '12_scan114-I0001':('abbreviation expansion','First nested insertion on line7: c^t tordu is a descriptive abbreviation before twisted, rendered suitably twisted. The inner deletion remains; no symbolic c-to-the-t object occurs here.'),
 '12_scan114-D0003':('abbreviation expansion','First nested deletion on line7: the raised t belongs to the descriptive abbreviation c^t tordu. Its existing word-level expansion suitably twisted changes no mathematical expression.'),
 '12_scan114-I0002':('abbreviation expansion','Second nested insertion on line7, attached to quotient: the raised t is part of the descriptive c^t tordu phrase. The inner deletion and phrase correspondence are retained.'),
 '12_scan114-D0004':('abbreviation expansion','Second nested deletion on line7: c^t tordu is a descriptive word abbreviation, not a symbolic power. The expansion suitably twisted preserves the deleted phrase and its nesting.'),
 '12_scan114-D0006':('abbreviation expansion','p^r/pour/peut occurs as a verbal alternative before supposer. The raised r is a word ending; the mathematical f in the deleted passage is unchanged.'),
 '12_scan114-U0003':('abbreviation expansion','p^r/pour/peut before supposer has three prose readings, retained as for/for/can. The raised r is not an exponent on a mathematical p.'),
 '12_scan114-U0004':('abbreviation expansion','The separate occurrence on line13 is again the verbal p^r/pour/peut before supposer j=d. All three readings remain; the actual j=d formula is preserved.'),
 '12_scan114-I0004':('abbreviation expansion','The inserted c^t tordu modifies quotient and is rendered suitably twisted. The raised t is descriptive abbreviation typography, not an index or power in the neighboring R^{i+j} formula.'),
 '12_scan114-U0014':('abbreviation expansion','st^t/str^t modifies spécial in the marginal note and expands to strictly/strictly. Both readings remain; no mathematical superscript is changed.'),
 '12_scan144-I0003':('verbal-sign expansion','qui revient au (=) is the verbal phrase amounts to the same thing. The literal parenthesis math delimiters wrap the same-word sign, not an equality between mathematical expressions.')
}
assert {x['source_id'] for x in rows}==set(decisions)
out=[]
for x in rows:
    category,reason=decisions[x['source_id']]
    z={'source_id':x['source_id'],'page':x['page'],'macro':x['macro'],'decision':'accepted; no change','category':category,'reason':reason,'French_argument':x['French'],'English_argument':x['English'],'French_projection':x['French projection'],'English_projection':x['English projection']}
    for language,root in [('French',S/'french'),('English',O/'english_new')]:
        path=root/x['page'].split('_')[0]/(x['page']+'.tex');t=path.read_text();ns=[t[:m.start()].count('\n')+1 for m in re.finditer(re.escape(x[language]),t)]
        assert ns,(x['source_id'],language)
        z[language+'_raw_argument_line']=min(ns,key=lambda n:abs(n-x[language+' line after layout patches']))
        z[language+'_page_sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
    out.append(z)
report={'reviewer':'GPT-6 Astra, motives agent','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'All 56 candidates for cotes10,12,13, including the parent-owned new cote10 pages; actual arguments, projections, and source contexts read. Translation-fidelity check only; no mathematical statement check is claimed.','audit_input':'reports/BOOK_NESTED_MATH_AUDIT.json','audit_sha256':hashlib.sha256(audit_path.read_bytes()).hexdigest(),'audit_explicit_nested_math_records_compared':audit['explicit_nested_math_records_compared'],'reviewed_candidates':len(out),'per_cote':dict(collections.Counter(x['page'].split('_')[0] for x in out)),'categories':dict(collections.Counter(x['category'] for x in out)),'unresolved':[],'English_changes_made':0,'dispositions':out}
(R/'motives_NESTED_MATH_DISPOSITIONS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='dispositions'},ensure_ascii=False,indent=2))
