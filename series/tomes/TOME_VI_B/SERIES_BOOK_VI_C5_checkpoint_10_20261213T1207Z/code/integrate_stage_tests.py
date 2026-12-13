from pathlib import Path
import re,csv,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
W=B/'records';R=W/'stage_tests';R.mkdir(exist_ok=True)
def read(d,n):return '\n'.join(s for s in (W/('independent_'+d)/(n+'.tex')).read_text().splitlines() if not s.startswith('%')).strip()
par=read('proper_class_review','individual_stages')
filt=read('proper_class_review','filtered_minimum')
binary=read('stages_referee','presheaf_stages')
two=read('presheaf_blind','additional_results')
ordg=read('coslice_review','ordinal_degrees')
sieve=read('coslice_review','relative_ordinal_sieve')
fg=r"""
\paragraph{A second set of tests for filtered closure.}
One may keep only the comparisons from projective replacements,
with a different size bound. Choose an uncountable regular
\(\rho\) larger than \(\alpha\), than the number of arrows
of \(A\), and than the sizes of the ends of the generators in \(M\).
For each filtered category \(D\) with fewer than \(\rho\) arrows,
take the projective replacement \(Q_DX\to X\) made in \(\rho\)
steps with the free diagram maps \(D(d,-)\cdot m\), where
\(\cdot\) means a coproduct indexed by the displayed set and
\(m\in M\). This choice works in every set-generated localizer:
the left map from the empty diagram is projectively cofibrant
and the right map is objectwise in \(TF\), by evaluation.
Use, up to isomorphism, just
\[
          \operatorname{colim}_D Q_DX\longrightarrow
          \operatorname{colim}_D X
\]
for \(X\) with fewer than \(\rho\) elements in all sorts together.
These tests are necessary by filtered closure.

They suffice since \(Q_D\) preserves \(\rho\)-filtered unions
as colimits: the sets of squares are finite limits of Hom sets
out of the bounded generators after evaluation. Each such Hom
functor preserves these colimits since its data and equations
number less than \(\rho\). Copowers and pushouts commute with
colimits, and the same holds at limit stages. Closing fewer
than \(\rho\) elements under the two sorts of restrictions gives
a subdiagram below the bound. Thus the comparisons for all \(X\)
follow by Proposition~1.4.28. The projective argument just given
now applies to all maps on such \(D\). Finally any small filtered
category is the \(\rho\)-directed union of filtered subcategories
with fewer than \(\rho\) arrows: close under compositions and
chosen finite cocones countably many times. The colimit over
the union is the colimit of the colimits, by the cocone description.
A second application of the same proposition proves sufficiency.
"""
filt=filt.replace(r'\begin{proposition}[The least',fg+'\n'+r'\begin{proposition}[The least')
filt=filt.replace('The latter holds for every',r"""Alternatively \(Y\to M(b)\) is the pushout of an endpoint
inclusion, so it lies in \(V\), and the retraction belongs to
\(V\) by cancellation. The two-composite property holds for every""")
filt=filt.replace('It therefore sends',r"""By Ken Brown's lemma
\cite[Lemma~1.1.12, p.~6]{Hovey1999}, it sends""")
short=r"""
\paragraph{Two direct retracts.}
For another proof of both inclusions, if \(T\) is closed, exhibit
its section as an arrow retract of \(e\times T\). On the domains
use the section and the map to \(1\); on the codomains use
\(t\mapsto(t,t)\) and \(b|_{I\times T}\).
For the reverse inclusion begin with one bounded closed piece,
since the section alone need not be closed. In the notation
\(D=U\cap T\), the inclusion \(D\hookrightarrow T\) is an
arrow retract of
\[
      (T\times D)\cup(\{e\}\times T)\hookrightarrow T\times T
\]
by the diagonal and \(b\): the image of the domain under \(b\)
lies in \(D\) by closedness of both pieces. Push out along
\(D\to U\) and continue. The empty base gives only isomorphisms.
"""
binary=binary.replace(r'\begin{corollary}',short+'\n'+r'\begin{corollary}[Linearly ordered sieves]').replace(r'\begin{theorem}',r'\begin{theorem}[A bounded presentation of the intervals]')
binary+=r"""

A different rule uses \(E_x=\{u\mid x|_u=e\}\). Take \(t\) if
\(E_x\subseteq E_t\), and the section otherwise. Inclusion survives
restriction. For noninclusion choose \(w\in E_x\setminus E_t\).
Along \(u\notin E_t\), if \(u\) factors through \(w\), the
identity now witnesses noninclusion; if \(w=uv\), use \(v\).
Along \(u\in E_t\) the two answers agree after restriction.
This proves naturality when sieves are linearly ordered.
"""
ordg=ordg.replace(r'\begin{lemma}',r'\begin{lemma}[Equivariant retractions after evaluation]')
ordg=ordg.replace('Finally fix',r"""Here the localization under \(K\) has for objects the
monomorphisms out of \(K\); maps are commuting triangles,
and we invert the maps of the chosen class. Fix""")
alt=r"""
Another argument uses the fold
\(B_H\amalg_{D_H}B_H\to B_H\), which belongs to \(TF\).
Above an element of the boundary there is a unique lift.
Above an isomorphism coset keep the previously assigned sheet
and take the first sheet elsewhere. The only restrictions between
such cosets are isomorphisms, which preserve both the old subset
and its complement. Thus the choices give a natural lift.
The first inclusion is weak by cancellation. Its pushout along
\(v:B_H\to R\) is exactly the bottom arrow.
"""
sieve=sieve.replace('proving the claim. Every later','proving the claim.\n'+alt+'\nEvery later')
body='\n\n'.join([par,filt,binary,two,ordg,sieve])+'\n'

import collections
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S))
assert len(ms)==11,[(m[3],m[2]) for m in ms]
print([m[3] for m in ms])
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; '
now=datetime.now(timezone.utc).isoformat()
rec='records/stage_tests/COMPARISON.md'
def rows(name):
 with (B/name).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
files=['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']
inv,pro,tier,events=[rows(p) for p in files]
assert (len(inv),len(tier))==(4964,266)
spec=[
('A cofinal bound on the homotopy types over the base detects whether one factorization works against the entire interval class.','proper_class_review','r'),
('A bound for the two terminal factorizations suffices to put a given left map in the localizer.','proper_class_review','o'),
('A set of tests depending only on the presheaf category forces closure under all small filtered colimits.','proper_class_review','r'),
('The least class satisfying the five axioms is the union of the small-stage localizers after adjoining the fixed tests.','proper_class_review','r'),
('A uniformly bounded range in one variable of a natural binary operation gives a set of interval generators.','stages_referee','o'),
('Linearly ordered sieves or complemented sections give a bound of two.','stages_referee','o'),
('A component test on pairs characterizes two values; for all intervals this is equivalent to linear order of sieves.','presheaf_blind','o'),
('Wedges of pointed hexagons admit a single generator for the lifting problem but no uniform bound on those operations.','presheaf_blind','o'),
('Every left map splits after evaluation with the automorphism action, even on a base without degrees.','b1_coslices','r'),
('On a base with ordinal degrees the two minimum classes use all subgroups and finitely generated subgroups respectively.','b1_coslices','o'),
('Outside a sieve one can adjoin all new orbits of a left map by weak monomorphisms if the complement has ordinal degrees.','b1_coslices','o')]
notes=[];leads=[];status=[];dest=B/'chapters/stage_tests.tex'
assert not dest.exists()
for n,m in enumerate(ms,28):
 env,title,l,stmt=m.groups()
 scope,origin,role=spec[n-28]
 ref=who+'root';author=who+origin
 if n<=33:
  blind='presheaf_blind';when='2026-12-10T13:19:51+00:00';evidence='independent_presheaf_blind/PRE_COMPARISON.sha256'
 elif n>=36:
  blind='coslice_blind';when='2026-12-10T12:32:31+00:00';evidence='independent_coslice_blind/DERIVATIONS.tsv'
 else:
  blind=None
 cite='Cisinski2006';names='Denis-Charles Cisinski';loc='Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.'
 if n in (30,31):
  names+='; Mark Hovey';cite+='; Hovey1999'
  loc+=' Cisinski, Lemma 1.3.32 pp. 36–37, Corollary 1.4.24 pp. 62–63, Proposition 1.4.28 pp. 64–65; Hovey, Lemma 1.1.12 p. 6.'
 check=ref+' '+now+' targeted proof check. '+scope+' '+rec
 if blind:check+=' '+who+blind+' '+when+' independent re-proof. See records/'+evidence+'.'
 what=env.capitalize()+' 3.'+str(n)+' ['+l+']'
 entry=dict(row_id='B-PRINTED-CH3-'+str(n),source='printed statement',source_id=l,kind=env,statement=stmt.strip(),place='Chapter 3, '+re.findall(r'\\(?:sub)?section\{([^}]+)\}',body[:m.start()])[-1],printed_label=l,status='proved',checks=check,credited_to='ours; '+author+'; inputs: '+names,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=l)
 assert not any(x['row_id']==entry['row_id'] or x['printed_label']==l for x in inv)
 inv.append(entry)
 pro.append(dict(statement=what,role='uses',names=names,sources=cite,locators=loc,new_and_whose=scope+' '+author+'; '+ref+'; no priority claim.',read='Statement-level access: '+rec,checked_by=ref,checked_at=now))
 tier.append(dict(printed_label=l,tier='d',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 def evt(a,d,k,e):
  events.append(dict(statement_id=l,date=d,who=who+a,type=k,outcome=e,original_statement_id='E:DER_LOCALIZERS:B1'))
 evt('root',now,'targeted proof check',scope+' Scope retained: '+rec)
 if blind:evt(blind,when,'independent re-proof','Same model. '+scope+' See records/'+evidence+'.')
 if n in [32,33,34,35]:evt('presheaf_blind',now,'computation or formal certificate','Finite enumeration only; see independent_presheaf_blind/controls.json and graph_controls.json.')
 if n in [36,37,38]:evt('b1_coslices',now,'computation or formal certificate','Orbit transport and failed omission of fixed point tests. independent_coslice_review/CONTROLS_OUTPUT.txt.')
 notes.append('- '+what+' — proved. '+scope+' '+loc)
 status.append(l+'|'+role+'|'+scope)
 leads.append(scope.rstrip('.')+r' (proved, \ref{'+l+r'}, p.~\pageref{'+l+'}).')

z=next(x for x in inv if x['source_id']=='E:DER_LOCALIZERS:B1')
assert z['status'].startswith('open')
z['checks']+=' '+ref+' '+now+' targeted proof check. The lifting assertion holds on bases with ordinal degrees and reduces to a sieve with ordinal complement. The general test uses all the fixed filtered comparisons. '+rec
z['reason']+=' Sections 3.28–38 (statement numbers) add the small-stage, two-valued and orbit tests. A proper-class failure must escape them. No unrestricted assertion is inferred.'
proper=B/'chapters/proper_class_boundary.tex';prev=proper.read_text()
a=prev.index(r'\paragraph{The unresolved general inclusion.}')
opened=prev[a:]
opened+=r"""
The small-stage criterion in Proposition~\ref{prop:least-five-hypotheses-localizer}
is necessary and sufficient for the assertion for all such \(W\)
at fixed base and intervals. A counterexample would violate the
two terminal bounds in the sense of Corollary~\ref{cor:two-absolute-stage-tests}:
at least one endpoint has unbounded replacement types. Moreover,
by Theorems~\ref{thm:ordinal-fixedpoint}
and~\ref{thm:relative-ordinal-sieve}, its base cannot admit ordinal
degrees, and restriction to any full sieve with ordinal complement
retains a counterexample for the induced class. No proof of the
stage criterion for an arbitrary left map and no example failing
it is known from these arguments.
"""
opened=r'\section{The remaining question about proper classes}'+'\n'+opened
tome=B/'TOME.tex';t=tome.read_text()
x=r'\input{chapters/proper_class_boundary}';assert t.count(x)==1
t=t.replace(x,x+'\n'+r'\input{chapters/stage_tests}'+'\n'+r'\input{chapters/interval_question}')
x=r'\noindent\textit{Large groups.}';assert t.count(x)==1
t=t.replace(x,r'\noindent\textit{Testing interval classes.}'+'\n'+'\n\n'.join(leads)+'\n\n'+x)

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
edits={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),tome:t,proper:prev[:a],B/'chapters/interval_question.tex':opened,dest:body}
for p,txt in edits.items():p.write_text(txt)
for p,arr in zip(files,[inv,pro,tier,events]):save(B/p,arr)
with (B/'NEW_FINDINGS.md').open('a') as w:w.write('\n## Classes of intervals — '+now+'\n\n'+'\n\n'.join(notes)+'\n')
(R/'INTEGRATION.json').write_text(json.dumps({'at':now,'who':ref,'numbered':len(tier),'proofs':[m[3] for m in ms],'index_status_changes':0,'general_case_open':True,'label':'par:proper-class-open-gate','body_sha256':hashlib.sha256(body.encode()).hexdigest()},indent=2)+'\n')
print(len(inv),len(tier))

