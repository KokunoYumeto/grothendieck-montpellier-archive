"""Extract Chapter 39 decisions from its actual text or the local draft.

Run in records/C2_XV_SIZE. No central edits. Pass --date in ISO form to use
the observed UTC clock. The optional chapter path replaces draft detection.
"""
import argparse
import csv
from datetime import datetime, timezone
from pathlib import Path
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("chapter", nargs="?")
parser.add_argument("--date")
args = parser.parse_args()
B = Path("../..")
def read(p):
    with open(p, encoding="utf8") as src:
        return list(csv.DictReader(src, delimiter="\t"))

def save(name, rows):
    with open(name + "_candidate.tsv", "w", encoding="utf8") as dst:
        w = csv.DictWriter(dst, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def draft():
    return "\n".join(Path(p+".tex").read_text() for p in
        "intro subobjects modules criterion recognition correspondence separation support59 operations".split())

paths = [Path(args.chapter)] if args.chapter else sorted((B/"chapters").glob("39*.tex"))
chapter = paths[0].read_text() if paths else draft()
print("Source", paths[0] if paths else "local assembled draft")
pending = {q['row_id']: q for q in read(B/"records/C2_production38b/AWAITING.tsv")}
forms = {label: (i, ty, name, statement.strip()) for i,(ty,name,label,statement) in enumerate(
    re.findall(r'\\begin\{(theorem|proposition|counterexample|lemma|corollary)\}\[([^\n]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}', chapter, re.S),1)}
def par(label):
    raw = chapter.split(r'\label{'+label+'}',1)[1]
    return re.split(r'\n\\(?:paragraph|section|subsection|hispassage|begin\{(?:theorem|proposition|counterexample|lemma|corollary))',raw)[0].strip()

def exact(key):
    if key not in forms: return 'Chapter 39 ['+key+']'
    i,ty,title,_ = forms[key]
    return f'{ty.title()} 39.{i} ({title}) [{key}]'

by = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
who = by + " (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, size38"
when = args.date or datetime.now(timezone.utc).isoformat()
rec = "See records/C2_XV_SIZE/SUBOBJECT_SOURCES.md, adjudication.tsv and controls_xv_size.out, support_controls.out, membership_controls.out."
adjs, events, printed, credits, methods, tiers = [], [], [], [], [], []
def event(key, src, note, typ="targeted proof check"):
    events.append(dict(statement_id=key,date=when,who=who,type=typ,outcome=note,original_statement_id=src))

for z in read("adjudication.tsv"):
    n=int(z["number"])
    q=pending[f"B-{n:05d}"].copy()
    key=z["primary"]
    body=forms[key][3] if key in forms else par(key)
    assert body and body in chapter, key
    components=[key] + [k for k in z["other"].split(",") if k]
    assert all(r'\label{'+k+'}' in chapter for k in components), components
    status={"F":"false as stated, with the counterexample and the corrected statement","K":"known, cited","P":"proved"}[z["verdict"]]
    src="A. Grothendieck, Montpellier 157-4, "+z["locator"]+". SA32 agent b, 27 November 2026, "+q["source_id"].split(":")[-1]+". "
    if n in (2598,3345,3395): src+="SA32 B22, polynomial conormal calculation. "
    if n in (2600,3360): src+="SA32 B23, walking arrow. "
    src+="DER XV commentary and claims, "+by+". "
    q.update(statement=body,place="Chapter 39, "+key+", "+z["locator"],printed_label=key,printed_components="; ".join(components),status=status,checks=who+", "+when+". "+rec,credited_to=src+"Present check by "+who+".",reason=z["basis"],processing_state="Adjudicated at the printed scope.")
    event(key,q["source_id"],z["locator"]+". "+z["basis"])
    if z["verdict"]=="F":
        event(key,q["source_id"],"Refined at "+", ".join(components)+". "+z["basis"],"refuted, with the refined statement's id")
    adjs.append(q)

sources={
"XV":("Grothendieck","GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV, edition of 5 November 2010"),
"XIII":("Grothendieck","GrothendieckDerivateursXIII — Alexander Grothendieck, Les Dérivateurs XIII"),
"SGA":("Grothendieck;Verdier","SGA4IAction — A. Grothendieck and J.-L. Verdier, SGA 4 I"),
"DB":("The Stacks Project Authors","Stacks00DB — The Stacks Project, Algebra"),
"CX":("The Stacks Project Authors","StacksCoherentXV — The Stacks Project, Algebra")
}
def src(key,short,where,note,role="uses"):
    names,ref=sources[short]
    credits.append(dict(statement=exact(key),role=role,names=names,sources=ref,locators=where,new_and_whose=note,read="Primary source checked at this location. See records/C2_XV_SIZE/SUBOBJECT_SOURCES.md.",checked_by=who,checked_at=when))
    methods.append(dict(label=key,precedent=ref,locator=where,method=note,status="Primary source verified at the specified location."))
    event(key,ref.split(" — ")[0],where+". "+note)

def recform(key, why, ai, file, test):
    i,ty,title,body=forms[key]
    auth=" / ".join(e["precedent"]+" "+e["locator"] for e in methods if e["label"]==key)
    assert auth and body in chapter, key
    printed.append(dict(row_id=f"B-PRINTED-C2-39-{i}",source="printed statement",source_id=key,kind=ty,statement=body,place=f"Chapter 39, 39.{i}",printed_label=key,status="proved",checks=who+", "+when+". "+rec,credited_to=auth+". "+by+", "+ai+".",reason=why,processing_state="Checked at stated scope.",source_title=title,printed_components=key))
    methods.append(dict(label=key,precedent=by,locator=ai,method=why,status="Project work compared at statement level."))
    tiers.append(dict(printed_label=key,tier="d",scope=title,human_inputs_access="a. "+auth,basis=why,search_record=rec))
    event(key,key,why+" "+rec)
    event(key,"C2_XV_SIZE/"+file+".py",test,"computation or formal certificate")

def xv(key,where,note):
    src(key,"XV","Montpellier 157-4, XV "+where,note)
control="controls_xv_size"
sup="support_controls"
mem="membership_controls"
x="prop:xv-least-images"
xv(x,"pp. 44–45, scans 170–171, Lemma 5.1 and Corollary 5.2","Representability on the opposite category and the intersection construction.")
src(x,"SGA","I, Proposition 7.2(i) p. 47, Proposition 7.4 pp. 51–52, Corollary 8.12.7 pp. 133–134, §§10.2–5 pp. 179–182","Small conservative skeleton, dual representability and the strict-subobject test. The strictness qualification is essential.")
recform(x,"An invertible comparison on maps from a presenting family supplies an inverse. Test subobjects after pullback, and epicity by equalizers.","DER XV part a, pp. 44–45 and SA32 200135",mem,"All 65536 families in the power set of four elements pass the equality of joins with meets of upper bounds. The proper epic inclusion of rings tests strictness.")
x="prop:xv-bounded-union"
xv(x,"pp. 46–49, scans 172–175, Proposition 5.3, Corollary 5.4 and Scholie 5.5","Two proofs, one by split monomorphism, the other by domination of bounded subobjects.")
src(x,"SGA","I, Definition 9.12 pp. 149–150, Proposition 9.16 and Corollary 9.17 pp. 155–156","The cardinal filtration and supply of matching ranks. The whole subobject poset is not assigned the numerical bound in the cancelled citation.")
recform(x,"Bound images of coproducts and presentation terms. Filtered exactness gives continuity, while accessibility gives domination.","DER XV part a, pp. 46–49 and SA32 200137",mem,"Power-set joins and upper bounds checked exhaustively. Deleting the only upper bound of two incomparable singletons breaks directedness, as in the module analogue.")
event(x,"C2_XV_SIZE/blind.md","Before comparison the same-model worker independently derived the strong-generator proof under bounded images and preservation of monomorphisms at the presentation rank. The printed alternative using stage images and the accessibility-only case are targeted checks.","independent re-proof")
x="lem:xv-monic-stages"
xv(x,"pp. 52, 56–57, scans 178, 182–183, Lemma 5.7","Alternate stages and images, making the transition equation hold after passing farther.")
recform(x,"Lift the image inclusion, then impose the missing triangle by accessibility of the original stage. The final chains identify the supremum with a monic colimit.","DER XV parts a and b, pp. 56–57 and SA32 200727",control,"On two elements a lift back from the image may be constant even where the actual transition is the identity. Equality holds after the collapse.")
x="ex:xv-image-bounds"
xv(x,"p. 46, scan 172, edition note 17, and pp. 76, 80, scans 202, 206","Question about quotient and subobject closure, and its later use for intersections.")
src(x,"DB","Lemma 10.8.8, Tag 00DB","Exactness for directed colimits of modules.")
src(x,"SGA","I, Proposition 8.1.6 pp. 65–67","Cofinal passage to a directed poset.")
recform(x,"The first-order quotient of the variable ideal has an independent basis indexed by all the variables. The square-zero specialization also fails presentability at the initial rank.","DER XV part a, p. 46 and SA32 B22, with the square-zero rank test in SERIES_BOOK_VI_C2",control,"Binary degree-two truncation gives ideal, square and quotient cardinalities 512, 64 and 8. Dropping a variable misses its class.")
event(x,"C2_XV_SIZE/blind.md","Square-zero example derived before comparison from the question alone, including the failure of matching accessibility. The polynomial conormal proof in the commentary was then matched to its square-zero quotient.","independent re-proof")
x="ex:xv-kernel-bounds"
xv(x,"p. 46, scan 172, margin and Proposition 5.3, edition pp. 29–30","Question about finite limits and effective quotients. Contrasts the uncertain hypothesis list and the subsequent proof.")
src(x,"CX","Lemmas 10.90.3–4, Tags 05CW and 05CX","Finite-presentation kernel criterion for coherent rings. The bounded-presentation estimate in the product ring is proved explicitly.","idea")
recform(x,"Assemble finite kernel bases coordinatewise. The ideal of finite supports has no generating set at the given bound, and the two coordinate copies in the quotient have no common bounded upper bound.","SERIES_BOOK_VI_C2, response to the second implication in the margin",control,"Compared direct kernels and the coordinate construction on all 4096 two-by-two matrices over three binary factors. In the infinite product taking the direct sum instead of the product of coordinates defeats the generating bound.")
x="subsec:xv-tests"
xv(x,"pp. 50–51, scans 176–177, (5.1)–(5.3)","A bounded object is itself the greatest subobject. The ordinal example separates the two membership tests.")
src(x,"XIII","Montpellier 157-4, XIII pp. 85–88, 96–97, scans 092–095, 103–104","Use the ambient formulation of the cofinality test, as checked in Chapter 36.")
x="ex:xv-undirected"
xv(x,"p. 51, scan 177, edition note 20","The alternative to cofinality needs directedness as well as closure.")
recform(x,"The empty set and the two singletons have a two-element colimit, yet every term and every directed supremum inside the family has at most one element.","SERIES_BOOK_VI_C2, correction to the literal variant and to DER XV part a, XV5-032",sup,"The span colimit has size two. Its index has no bound for the two singletons.")
x="lem:xv-small-cat"
xv(x,"pp. 100–102, scans 226–228, (8.3)–(8.4)","Count arrows in a colimit by words on generating arrows, and present a category by its bounded subcategories.")
src(x,"SGA","I, Proposition 2.8, Lemma 2.8.1 and Corollary 2.9, pp. 15–16","Finite-limit structures inherit filtered exactness from sets.")
recform(x,"The generated image closes under composites. Lifting functors requires the equations on composable pairs as well as the images of arrows.","SA32 200771, DER XV part a, p. 55 and part b, pp. 100–102",sup,"Enumerating the ordered pair gives three endomorphisms and only one monic one. A noninjective endomorphism is detected by maps from a point.")
x="ex:xv-retract"
xv(x,"pp. 52–55, scans 178–181, Proposition 5.6 and (5.4)","Criterion with monic transitions misses an idempotent with smaller image.")
src(x,"SGA","I, Corollary 8.6.5 and proof, p. 88","A splitting is realized by the colimit of the idempotent sequence. In the continuous ordinal version we place the retract at nonzero limits.","idea")
recform(x,"The monic endomorphisms are invertible. In the adapted system constant transitions split the idempotent at each nonzero limit.","SA32 B23 for categories and DER XV part a, p. 55 for posets",sup,"The only two nonidentity monotone endomorphisms are idempotent, constant and nonmonic. An unchanged identity would leave two points.")
x="ex:xv-nonclosed"
xv(x,"p. 53, scan 179","The image of the monic terms needs a separate closure check before using (5.3).")
recform(x,"A marker witnesses the simultaneous presence of two ordinals. The supremum of all the positive finite ordinals without the marker has no representative.","DER XV part a, p. 57",mem,"Two incompatible singleton witnesses have no common singleton upper bound, as on the fork. The omitted countable supremum is verified by the ordinal calculation.")
x="prop:xv-membership"
xv(x,"pp. 50–61, scans 176–187, amended Proposition 5.6 and Lemma 5.8","Use closure of the bounded part both to compare two systems and to restrict to good indices.")
recform(x,"The alternating chain sees a stage and a good subobject at the same supremum. The opposite implication applies the monic-stage lemma a second time.","DER XV part a, pp. 55–60 and part b, pp. 56–61",mem,"On the fork closure alone fails to supply an upper bound. The retract and the nonclosed image examples test the hypotheses in the opposite directions.")
x="prop:xv-filtered-total"
xv(x,"pp. 61–65, scans 187–191, Proposition 5.9, Lemma 5.10 and Corollary 5.11","Postcompose in the slices. Either use matching accessibility, or restrict to good bounded subobjects and use the canonical union.")
src(x,"XIII","Montpellier 157-4, XIII pp. 90–97, scans 097–104","Canonical bounded slices and the triples used in their comparison.")
src(x,"SGA","I, Proposition 8.1.3(b),(c), pp. 62–63","Dominance and eventual equality for the good subobject functor. Full inclusion criterion for the restricted total category.")
recform(x,"Identify cocones by restriction to fibres and the change of base. The bounded filtered pieces give a continuous presentation of the resulting single colimit.","DER XV parts a and b, pp. 61–65 and SA32 200137, 200732",mem,"Eight two-term diagrams yielded 632 ordered pairs of distinct parallel maps and 28 cocones. Removing the two-element domains broke amalgamation in six cases.")
x="thm:xv-envelope"
xv(x,"pp. 57–59 and 65–67, scans 183–185 and 191–193, Proposition 5.7 and Definition 5.12","Bounded generation and the recognition test. The reconstructed proof of the equivalence of three conditions dispenses with exactness at a matching rank.")
src(x,"XIII","Montpellier 157-4, XIII pp. 90–97, scans 097–104","Factorization through bounded stages and eventual equality. The proof uses the two triangle comparisons of Chapter 36 on countable chains.","idea")
src(x,"SGA","I, proof of Corollary 8.6.5, p. 88","The bounded part is closed under split idempotents by sequential colimits.")
recform(x,"Regroup filtered colimits and compare a presentation in the bounded family with an arbitrary adapted one. The alternating chains have isomorphic terms at their suprema. This proof uses no image or exactness property.","DER XV parts a and b, pp. 57–67, and SERIES_BOOK_VI_C2 for removal of exactness",mem,"Of 360 pairs of maps over a common quotient, 324 violate at least one immediate two-step equation. All agree at the quotient. The support counterexample tests removal of the rank hypothesis.")
x="par:xv-absolute-envelope"
xv(x,"pp. 66–67, scans 192–193, Definition 5.12(2)","Bound the family of generators, enlarge to a matching rank, and apply the criterion without exactness.")
src(x,"SGA","I, Proposition 9.16 and Corollary 9.17, pp. 155–156","Matching ranks occur arbitrarily high under the accessibility assumption on the initial level.")
x="cor:xv-bounded-correspondence"
xv(x,"pp. 57–59, scans 183–185, Proposition 5.7 and Corollary 5.8","Subobject criterion and its inverse on bounded families.")
recform(x,"The greatest subobject recovers the bounded family. Closure under all filtered colimits and minimality then identify its envelope.","DER XV parts a and b, pp. 57–65",mem,"The fork has a greatest element and every cofinal subfamily contains it. The asymmetric target example defeats the unrestricted implication.")
x="ex:xv-asymmetric"
xv(x,"pp. 58–59, scans 184–185, edition note 22","The question about generation implying the cofinal subobject test without a matching rank.")
recform(x,"An arrow may have a target bound larger than its source bound. The empty-domain inclusion of that entire target cannot lie in a bounded surjection.","SERIES_BOOK_VI_C2, response to the question recorded in DER XV part a, XV5-045 and part b, XVb-A009",sup,"At target size three, source bound two gives no surjective cover and bound three gives one.")
x="ex:xv-last-constant"
xv(x,"pp. 57–59 and 66, scans 183–185 and 192","The distinction between subobject recognition and generation under the weaker hypothesis list of Definition 5.12.")
recform(x,"A fresh last name preserves the inequality at every missed bounded supremum. There is no corresponding name at the top, where the colimit is a singleton. Both directions of the subobject classification can fail.","SERIES_BOOK_VI_C2, matching rank without exactness",sup,"Of 36 assignments for a receiving object, eight would incorrectly be forbidden by identifying the new last name with the old value.")
x="ex:xv-support59"
xv(x,"pp. 61 and 66, scans 187 and 192, Proposition 5.9 and Definition 5.12(1)","The bounded test can fail at an arbitrary cardinal without exactness, even with the full image hypotheses.")
src(x,"XIII","Montpellier 157-4, XIII pp. 88, 96–97, scans 095 and 103–104","The example passes the stronger ambient version of the test at its initial level.")
recform(x,"Take objects with nonempty complement of the distinguished point. The bounded tests only see terms without a point, while an endomorphism in the full category can collapse its entire complement.","SERIES_BOOK_VI_C2, targeted check also in C2_XV_ORD/SUPPORT_CHECK.md",sup,"11000 span-target cases passed the universal property. Reusing an old point gave 84 wrong counts. Iteration of the pointed constant map yields the singleton rather than the pair.")
x="prop:xv-operations"
xv(x,"pp. 59–60 and 67–73, scans 185–186 and 193–199, Lemma 5.8 and Proposition 5.13 through Corollary 5.16","Alternate two closed cofinal subsets, then pass through the terminal ordinal. For finite covers use an upper bound of all tail origins.")
src(x,"SGA","I, Proposition 8.1.6, pp. 65–67","Replace the filtered category by a cofinal directed poset for the finite cover argument.")
recform(x,"The family of good indices need not itself be directed. The finite union is directed once cofinal. At limits start after the individual requirement to use closedness.","DER XV part b, pp. 67–73, SA32 200140",mem,"All 512 triples of subsets on a fork give the expected cofinality tests. The singleton indices have no good common upper bound. Parity misses the stronger whole-tail claim.")
x="ex:xv-operations"
xv(x,"pp. 67–73, scans 193–199, Proposition 5.13 and Corollary 5.16","The hypotheses on the sizes of the families are essential.")
recform(x,"The power-set intersection failure is realized by classes defined by a single element. A union of classes with bounded exponent misses the group of all roots of a fixed prime-power order taken together.","DER XV part b, pp. 71 and 73 and SERIES_BOOK_VI_C2 for the power-set class version",mem,"Fifteen successive cyclic embeddings checked by residues as fractions, with 16408 next-stage elements violating the preceding exponent bound.")
assert len(printed)==18 and len(adjs)==46, (len(printed), len(adjs))
assert len(set(e["source_id"] for e in printed))==len(printed)
for name,rows in [("ADJUDICATIONS",adjs),("INVENTORY",adjs),("PRINTED",printed),("CHECK_EVENTS",events),("PROVENANCE",credits),("METHOD_CREDITS",methods),("SOURCE_TIERS",tiers)]:
    save(name, rows)
print(len(adjs),"input rows",len(printed),"printed",len(events),"events",len(credits),"human credits",len(methods),"methods",len(tiers),"tiers")
for k in forms: print(exact(k))
