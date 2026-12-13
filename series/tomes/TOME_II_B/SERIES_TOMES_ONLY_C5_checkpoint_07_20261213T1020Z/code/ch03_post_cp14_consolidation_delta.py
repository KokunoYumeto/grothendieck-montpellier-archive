#!/usr/bin/env python3
"""Append-only documentary delta. Never writes master, production, or old proposal files.

Run only after the optional family-method integration has a stable receipt.
All outputs are exclusive creates under records/CH03_POST_CP14_DELTA_*.
The saved mathematical judgments below are scope matches to existing receipts,
not fresh proof checks performed by this program.
"""
from __future__ import annotations
import argparse, collections, csv, difflib, hashlib, io, json, re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PREFIX="CH03_POST_CP14_DELTA_"
BASE="records/CH03_CONSOLIDATED_"
SETTINGS="GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override; no human review"
ENV_RE=re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition|remark|example|correction)\}(.*?)\\end\{\1\}",re.S)
CITE_RE=re.compile(r"\\cite(?:t|p)?(?:\[[^\]]*\]){0,2}\{([^}]+)\}",re.S)
NEW_FILES=["chapters/03_kuga_satake_saturation.tex","chapters/03_kuga_satake_geometric.tex","chapters/03_balanced_trace_correction.tex"]
S_RECEIPTS=["records/CH03_BLIND_KS_SUPPLEMENT_CHECK.json","records/CH03_BLIND_KS_SUPPLEMENT_ROOT_COMPARISON.json","records/CH03_KS_SATURATION_ROOT_INTEGRATION.json","records/CH03_BLIND_KS_NEW_METHOD_CONTROLS.json","records/CH03_BLIND_KS_NEW_METHOD_CONTROLS_ROOT_RERUN.json"]
G_RECEIPTS=["records/CH03_BLIND_KS_COVER_SPREAD_ADDENDUM.json","records/CH03_KS_COVER_SPREAD_ROOT_REVIEW.json","records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION.json","records/CH03_BLIND_KS_GEOMETRIC_PROOF_PRESERVATION.md","records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION_EXPOSURE.json","records/CH03_HOLOMORPHIC_POSITIVITY_PRIMARY_ROOT.json"]
TRACE_RECEIPTS=["records/CH03_GULETSKII_CASE1_ROOT_COMPARISON.json","records/derivations/ch03_bloch_second_blind_guletskii_case1_final_manifest.json"]
THIRD_RECEIPTS=["records/derivations/ch03_surface_third_blind_first_derivation_2026-12-05.md","records/derivations/ch03_surface_third_blind_postfreeze_primary_notes_2026-12-05.md","records/derivations/ch03_surface_third_blind_exposure_receipt_2026-12-05.md","records/derivations/ch03_surface_third_blind_final_hash_receipt_2026-12-05.json"]
GLOBAL_RECEIPTS=["records/CH03_MARKED_UNIVERSALITY_ROOT_COMPARISON.json","records/CH03_SURFACE_LAYOUT_REPAIR.json","records/CH03_BLIND_SURFACE_OBSTRUCTION_ROOT_READ.json","records/CH03_BLIND_SURFACE_PRIMARY_AUDIT_ROOT_READ.json","records/CH03_SURFACE_GLOBAL_CANDIDATE_ROOT_COMPARISON.json","records/derivations/ch03_surface_global_reduction_precomparison_exposure_receipt_2026-12-05.json","records/derivations/ch03_surface_global_reduction_candidate_audit_receipt_2026-12-05.json"]

def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def sha(p): return sha_bytes(Path(p).read_bytes())
def jread(n): return json.loads((ROOT/n).read_text())
def tab(n):
    with (ROOT/n).open(newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def compact(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":"))
def rel(p):return str(Path(p).relative_to(ROOT))
def norm(s):return re.sub(r"\s+"," ",s).strip()
def receipt_refs(names):
    return compact([{"path":n,"sha256":sha(ROOT/n)} for n in names])
def environments(text,file):
    out=[]
    for m in ENV_RE.finditer(text):
        body=m[2].strip();labels=re.findall(r"\\label\{([^}]+)\}",body)
        formal=[x for x in labels if not x.startswith(("eq:","proof:"))]
        out.append({"label":formal[0] if formal else "","labels":formal,"kind":m[1],"body":body,
          "file":file,"start":text[:m.start()].count("\n")+1,"end":text[:m.end()].count("\n")+1,
          "body_sha256":sha_bytes(body.encode()),"source_sha256":sha_bytes(text.encode())})
    return out
def input_graph(start="TOME.tex"):
    found=[]
    def rec(n):
        p=ROOT/n
        if p in found:return
        found.append(p)
        text=re.sub(r"(?m)^\s*%.*$","",p.read_text())
        for s in re.findall(r"\\(?:input|include)\{([^}]+)\}",text):
            q=ROOT/(s if s.endswith(".tex") else s+".tex")
            if q.exists():rec(rel(q))
    rec(start);return found
def aux_labels():
    text=(ROOT/"TOME.aux").read_text()
    return {m[1]:{"number":m[2],"page":m[3]} for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}",text)}
def statement_name(s):
    s=re.sub(r"\\label\{[^}]+\}","",s)
    return norm(s)

def current_method_lines(file,a,b):
    """Rebase the saved geometric ranges through the pinned insertion-only patch."""
    if file!=NEW_FILES[1]:return a,b,"unchanged pinned range"
    d=jread('records/CH03_HOLOMORPHIC_POSITIVITY_PRIMARY_ROOT.json')
    old_path=ROOT/d['history_path']/Path(file).name
    assert sha(old_path)==d['before'][file]
    assert sha(ROOT/file)==d['after'][file]
    old=old_path.read_text().splitlines();new=(ROOT/file).read_text().splitlines()
    mapping={}
    for tag,i,j,k,l in difflib.SequenceMatcher(a=old,b=new,autojunk=False).get_opcodes():
        assert tag in ('equal','insert'),('unexpected geometric modification',tag,i,j)
        if tag=='equal':mapping.update((n,k+n-i) for n in range(i,j))
    assert len(mapping)==len(old)
    return mapping[a-1]+1,mapping[b-1]+1,'rebased through insertion-only positivity patch; every old proof line retained'

# Scope judgments are deliberately per declaration; a family or a printed label
# alone does not establish equivalence with an inherited statement.
FORMAL={
"thm:ch03-ks-full-saturation":("Full left/right saturation of Hom_Hdg(T(1),End(C+(T,q))) for the transcendental rational Hodge structure of every projective complex K3, with q the cup form and a nonisotropic rational right vector z. All real parities, CM relative dimension one, and full constituent multiplicities are included.","project-owned proved statement at the recorded scope; root exposed comparison accepted; chapter admission pending","Two distinct full proofs: spin multiplicities with independent coefficient matrices; invariant Clifford bimodules with finite amplification.","conditional:ch03-kuga-satake-recovery;prop:ch03-full-clifford-generation","Extends generic primitive full-SO control to every transcendental endomorphism field; does not assert existence of an algebraic input cycle.","CH03-F057;CH03-F058;CH03-F059"),
"lem:ch03-ks-nonzero-amplification":("For a trivial auxiliary Hodge space U and any nonzero K in End(U), including a noninvertible rank-one K, two-sided saturation of phi tensor K is equivalent to saturation of phi.","proved elementary auxiliary; no novelty claim; chapter admission pending","Matrix units generate all auxiliary coefficient matrices; zero K is explicitly excluded.","thm:ch03-ks-full-saturation","New auxiliary, not an identity substitution for an inherited theorem.","CH03-F057;CH03-F058"),
"lem:ch03-ks-independent-coefficient-matrices":("For ordered irreducible blocks of a semisimple complex representation, independent coefficient matrices of the selected covariant suffice for its full two-sided orbit to fill the block covariant space; multiplicity one plus a nonzero coefficient is sufficient.","proved elementary auxiliary; no novelty claim; chapter admission pending","Full left/right matrix algebra acts independently on the coefficient matrices.","thm:ch03-ks-full-saturation","Sufficiency is stated; do not silently replace it by an unprinted necessity claim.","CH03-F057;CH03-F058"),
"lem:ch03-ks-graded-orthogonal-covariants":("For a nondegenerate complex quadratic space of dimension m>=3, SO invariants in its full exterior algebra are in degrees0,m, and standard-vector covariants occur precisely in degrees1,m-1.","classical representation statement with complete retained elementary proof; related primary sources cited; no novelty claim","Determinant-one sign changes and permutations give the full graded calculation.","thm:ch03-ks-full-saturation","Fulton-Harris related invariant-theory theorem is partly an exercise; it is not misrepresented as a freshly opened complete proof of this full graded lemma.","CH03-F057;CH03-F058"),
"lem:ch03-ks-exterior-transitions":("For a product of full GL groups, exterior-degree tuples are irreducible and pairwise distinct; standard and dual factors occur with multiplicity one precisely between adjacent tuples, including boundary degrees and relative dimension one.","known irreducibility/Pieri input, cited, plus retained elementary transition calculation; chapter admission pending","Full centers distinguish tuples; unique wedge/contraction transitions are calculated.","thm:ch03-ks-full-saturation","Replacing full GL by SL would lose the required central distinction.","CH03-F057;CH03-F058"),
"thm:ch03-ks-full-form-isomorphism":("Any two nondegenerate admissible rational Hodge quadratic forms on the same K3-type Hodge structure, with either admissible circle sign, give isomorphic rational weight-one full even-Clifford Hodge modules.","project-owned proved statement at recorded scope; root exposed comparison accepted; no priority certification","Complex polynomial square root; a common connected spin fiber product; a rational invertible intertwiner from the determinant open.","prop:ch03-ks-quadratic-data;rem:ch03-ks-trace-dual-descent","Conclusion concerns underlying Hodge modules, not rational Clifford algebras. Varesco's rational-similarity theorem is separately credited and narrower.","CH03-F058"),
"cor:ch03-ks-saturated-cycle-targets":("Conditional on one actual rational cycle realizing the full cup-form target for T, every specified admissible form/sign, invertible odd right multiplier, weight-one polarization, isogenous realization, and rational normalization has an actual rational realizing cycle.","proved conditional consequence with its actual-cycle premise retained; chapter admission pending","Saturation and form independence, with the polarization-conjugated dual on the second abelian slot and rational graph correspondences.","prop:ch03-ks-quadratic-data;conditional:ch03-kuga-satake-recovery","Does not manufacture the initial actual cycle; full cohomology purity is supplied by the later algebraic source/target projectors.","CH03-F057;CH03-F058"),
"prop:ch03-ks-explicit-primitive-compression":("For V=T perpendicular N, an actual full primitive cup-form Clifford target supplies the transcendental cup-form target needed by the saturation corollary.","proved conditional restriction/compression; chapter admission pending","Explicit inclusion I, N-degree-zero projection R, and S(w)=I(w)z_T z_V^{-1}, with R gamma_V(x) S=gamma_T(x).","conditional:ch03-kuga-satake-specialization","Restriction of the action to T is distinct from equality of the entire pure T cohomology class; geometric projectors close the latter step.","CH03-F058;CH03-F059"),
"prop:ch03-ks-geometric-cover":("For every projective complex K3 S, a nonzero actual codimension-two abelian correspondence on T is equivalent to a smooth connected generically finite surface cover whose trace is nonzero on wedges of holomorphic one-forms; full-SO primitive case has T=V.","proved equivalence with two retained geometric directions; root exposed comparison accepted; chapter admission pending","Forward hyperplane cuts/resolution and positivity; reverse Albanese graph followed by an algebraic Lefschetz inverse with exact degree normalization.","prop:ch03-ks-surface-input;conditional:ch03-kuga-satake-recovery","Alternative actual-cycle construction, not a Chow-motive inverse theorem; no initial cover existence claim.","CH03-F057"),
"lem:ch03-ks-geometric-constancy":("For a smooth projective family over a smooth complex base, an irreducible algebraic Hilbert-parameter family of flat codimension-k cycles represents a given global flat class at every closed parameter point if it does so at one; fundamental multiplicities are retained.","proved family-constancy lemma using the bounded opened refined-cycle-class input; chapter admission pending","Connect parameter points by curves and use Cartier fiber cycles, generic lengths, and regular-embedding cycle-class compatibility.","conditional:ch03-kuga-satake-specialization","Fulton's two-page official summary was opened, not his complete chapter proof; special nonreduced fibers remain included.","CH03-F059"),
"thm:ch03-ks-geometric-hilbert-baire":("A global flat rational class in a smooth projective family over a connected smooth quasi-projective complex base, algebraic outside countably many proper closed analytic sets on one full-dimensional chart, is algebraic on every fiber.","proved at the stated global algebraic-family/flat-class scope; chapter admission pending","Countably many rational coefficient lists and proper relative Hilbert components; constancy and Baire force a dominating component.","conditional:ch03-kuga-satake-specialization","This is not arbitrary nonproper analytic-cycle compactness; proper Hilbert projectivity and the global flat section are essential.","CH03-F059"),
"lem:ch03-ks-geometric-generic-group":("On a full local degree-2d K3 period chart, the primitive locus with Hodge group not equal to full SO lies in a countable union of proper closed analytic subsets.","proved exceptional-locus deduction from exact Zarhin inputs; chapter admission pending","Noether-Lefschetz hyperplanes and nonscalar rational self-adjoint eigenline loci; odd primitive rank excludes CM.","lem:ch03-ks-local-families;conditional:ch03-kuga-satake-specialization","Distinct from the earlier spin circle-width argument; limited to the full primitive rank21 chart.","CH03-F059"),
"thm:ch03-ks-geometric-global-primitive":("Assuming very-general actual abelian inputs or covers on full period charts of a fixed polarized component, every member has an actual rational cycle with the specified complete normalized primitive cup-form Clifford tensor.","proved conditional global-family consequence; root exposed comparison accepted; chapter admission pending","Connected finite level/spin cover; full C+ family; determinant descent; fixed multiplier equivariance; full-class projectors; generic SO and Hilbert/Baire.","conditional:ch03-kuga-satake-specialization","Very-general initial-input premise is not removed; stack-etale and coarse finite-surjective assertions are distinct.","CH03-F059"),
"cor:ch03-ks-geometric-every-prescribed-target":("Under the preceding component premise, every polarized K3 member, including every Picard-rank jump, has all specified full transcendental targets and full primitive cup-form multiplication.","proved conditional consequence with explicit sixth integrated proof; chapter admission pending","Primitive compression, algebraic NS Gram/H0/H4 source projector, ordered H1 target projector, and full saturation/form transport.","conditional:ch03-kuga-satake-specialization;conditional:ch03-kuga-satake-all-degrees","Every required component/degree must still satisfy the initial very-general premise; no Chow retraction conclusion.","CH03-F058;CH03-F059"),
"prop:ch03-balanced-trace-counterexample":("A smooth quintic X has q=0, pg=4 and a smooth integral balanced F subset X times X, finite surjective over both factors; an individual generic point class has transcendence degree2, while its trace is the constant class m^2 H^2 of degree5m^2.","proved bounded counterexample to the general balanced-trace-to-selected-point inference; not a counterexample under pg=0; chapter admission pending","External-product complete-intersection Chow class; incidence proof of finite projections; generic-point criterion and H20 obstruction; exact constant trace.","","Additional source correction, separate from the own-project uninput surface argument; no whole-paper verdict or refutation of Bloch's conjecture.","adjacent to CH03-F060; not an identification with its main theorem")}

METHODS=[
("SAT-SPIN",NEW_FILES[0],235,375,"proof:ch03-ks-full-saturation","thm:ch03-ks-full-saturation","Spin decomposition with full multiplicities: real-even chirality tuples, real-odd anticommutator independence, and CM adjacent transitions including relative dimension one.","Distinct first complete saturation proof",S_RECEIPTS),
("SAT-BIMODULE",NEW_FILES[0],377,501,"proof:ch03-ks-invariant-clifford-saturation","thm:ch03-ks-full-saturation","Even-dimensional full Clifford A tensor A-op equals End(A); real invariant volumes or CM degree idempotents isolate factors; finite amplification returns to C+.","Distinct second complete saturation proof",S_RECEIPTS),
("SAT-AMPLIFICATION",NEW_FILES[0],96,111,"proof:ch03-ks-nonzero-amplification","lem:ch03-ks-nonzero-amplification","Matrix-unit proof for every nonzero auxiliary matrix, including noninvertible rank-one matrices.","Zero is an intended negative control",S_RECEIPTS),
("SAT-COEFFICIENTS",NEW_FILES[0],135,146,"proof:ch03-ks-independent-coefficient-matrices","lem:ch03-ks-independent-coefficient-matrices","Independent ordered-block coefficient matrices permit arbitrary output coefficients under full two-sided endomorphisms.","Sufficiency statement only",S_RECEIPTS),
("SAT-ORTHOGONAL",NEW_FILES[0],163,177,"proof:ch03-ks-graded-orthogonal-covariants","lem:ch03-ks-graded-orthogonal-covariants","Full graded sign/permutation calculation, including both standard covariant degrees.","Retained complete calculation, not substituted by an exercise reference",S_RECEIPTS),
("SAT-EXTERIOR",NEW_FILES[0],215,233,"proof:ch03-ks-exterior-transitions","lem:ch03-ks-exterior-transitions","Full central characters and wedge/contraction coefficients prove all boundary transitions.","Known irreducibility separately cited",S_RECEIPTS),
("SAT-FORMS",NEW_FILES[0],534,594,"proof:ch03-ks-full-form-isomorphism","thm:ch03-ks-full-form-isomorphism","Equivariant complex polynomial square root, connected common spin lift, then rational determinant-open descent.","Module isomorphism only, not algebra isomorphism",S_RECEIPTS+["records/CH03_KS_ADDITIONAL_ROOT_PRIMARY_READINGS.json"]),
("SAT-CYCLES",NEW_FILES[0],622,660,"proof:ch03-ks-saturated-cycle-targets","cor:ch03-ks-saturated-cycle-targets","Implement left/right Hodge endomorphisms with graphs; second slot is the polarization-conjugated dual.","Actual initial cycle retained as premise",S_RECEIPTS),
("SAT-COMPRESSION",NEW_FILES[0],672,698,"proof:ch03-ks-explicit-primitive-compression","prop:ch03-ks-explicit-primitive-compression","Explicit R and S operators give the exact primitive-to-transcendental action identity.","Pure full class needs subsequent algebraic projectors",S_RECEIPTS),
("GEO-COVER-FORWARD",NEW_FILES[1],90,172,"proof:ch03-ks-geometric-cover","prop:ch03-ks-geometric-cover","Cut the transposed abelian correspondence to surfaces, resolve components, and use positivity to select nonzero trace.","First direction; exact codimension retained",G_RECEIPTS),
("GEO-COVER-REVERSE",NEW_FILES[1],173,211,"proof:ch03-ks-geometric-cover","prop:ch03-ks-geometric-cover","Albanese graph transpose lands in degree2b-2; Kunnemann's algebraic inverse to L^(b-2) returns it to H2.","Second direction; not a Chow-motive inverse",G_RECEIPTS),
("GEO-GLOBAL-FAMILY",NEW_FILES[1],231,279,"","thm:ch03-ks-geometric-global-primitive","Connected finite level/spin cover and complete even Clifford abelian scheme with correct stack/coarse finite-cover distinction.","Non-environment construction must remain attached",G_RECEIPTS),
("GEO-DETERMINANT-DESCENT",NEW_FILES[1],280,319,"","thm:ch03-ks-geometric-global-primitive","Descend a relative ample line by determinant of cohomology and preserve the prescribed rational polarization.","Non-environment construction, not omitted by the six-result ledger",G_RECEIPTS),
("GEO-FIXED-TENSOR",NEW_FILES[1],320,379,"","thm:ch03-ks-geometric-global-primitive","Fixed odd right multiplier, equivariance and polarization produce the global flat full tensor.","Monodromy convention and sign retained",G_RECEIPTS),
("GEO-FULL-CLASS",NEW_FILES[1],381,433,"","thm:ch03-ks-geometric-global-primitive","Algebraic primitive source and ordered H1 tensor H1 projectors isolate equality of the complete class.","Stronger than merely restricting action to T",G_RECEIPTS),
("GEO-CONSTANCY",NEW_FILES[1],462,502,"proof:ch03-ks-geometric-constancy","lem:ch03-ks-geometric-constancy","Curve reduction and Cartier fiber fundamental cycles preserve generic lengths at special fibers.","Fulton two-page source opening only",G_RECEIPTS),
("GEO-HILBERT-BAIRE",NEW_FILES[1],516,579,"proof:ch03-ks-geometric-hilbert-baire","thm:ch03-ks-geometric-hilbert-baire","Countable rational cycle parameters, proper Hilbert components, constancy and Baire yield every fiber.","Global algebraic family and flat class required",G_RECEIPTS),
("GEO-GENERIC-SO",NEW_FILES[1],603,632,"proof:ch03-ks-geometric-generic-group","lem:ch03-ks-geometric-generic-group","Exclude countably many NL and nonscalar self-adjoint eigenline loci; odd rank then gives full SO via Zarhin.","Separate from spin width",G_RECEIPTS),
("GEO-PRIMITIVE",NEW_FILES[1],646,668,"proof:ch03-ks-geometric-global-primitive","thm:ch03-ks-geometric-global-primitive","Combine generic actual inputs with full fixed-class family and Hilbert/Baire specialization.","Very-general input remains an assumption",G_RECEIPTS),
("GEO-PURE-T",NEW_FILES[1],683,760,"","cor:ch03-ks-geometric-every-prescribed-target","Compress on the abelian target and apply explicit algebraic NS Gram/H0/H4 projector to obtain the whole pure transcendental class.","Additional parent projector steering after supplement freeze is disclosed",G_RECEIPTS),
("GEO-PRESCRIBED",NEW_FILES[1],762,831,"proof:ch03-ks-geometric-every-prescribed-target","cor:ch03-ks-geometric-every-prescribed-target","Transport arbitrary forms, multipliers, polarizations and rational normalizations, including Picard jumps.","Sixth short deduction proof added in production integration",G_RECEIPTS),
("TRACE-FINITE",NEW_FILES[2],44,88,"proof:ch03-balanced-trace-counterexample","prop:ch03-balanced-trace-counterexample","Balanced complete-intersection expansion plus bounded curve families of dimension<=2 and at least m+1 independent conditions ensure both projections finite for m>=2.","Symbolic proof, not a numerical experiment",TRACE_RECEIPTS),
("TRACE-INDIVIDUAL",NEW_FILES[2],90,111,"proof:ch03-balanced-trace-counterexample","prop:ch03-balanced-trace-counterexample","Generic-point criterion forces a balanced diagonal if the individual class had smaller transcendence degree, contradicting H20 dimension4; trace remains m^2H^2.","Quintic has pg4, so not a pg0 counterexample",TRACE_RECEIPTS),
("TRACE-SOURCE-GEOMETRY",NEW_FILES[2],113,142,"","prop:ch03-balanced-trace-counterexample","Whole hyperplane pullback on the proposed nodal threefold has the stated divisor-class property without isolating a generic branch.","Conditional bounded observation granting that source construction; no whole-paper verdict",TRACE_RECEIPTS)]

def write_packet(args):
    before=json.loads((ROOT/(BASE+"RECEIPT.json")).read_text())
    protected={n:sha(ROOT/n) for n in ["INVENTORY.tsv","CHECK_EVENTS.tsv","LIBRARY_LINKS.tsv","records/INVENTORY_AMENDMENTS.jsonl"]}
    if (ROOT/"AMENDMENTS.tsv").exists():protected["AMENDMENTS.tsv"]=sha(ROOT/"AMENDMENTS.tsv")
    for pat in ["CH03_CONSOLIDATED_*","CH03_EDITORIAL_*","CH03_TAILS_SUPPLEMENT_*","CH03_COMPLETE_*"]:
        for p in (ROOT/"records").glob(pat):
            if p.is_file():protected[rel(p)]=sha(p)
    for n,h in before["output_hashes"].items():
        p=ROOT/n if (ROOT/n).exists() else ROOT/'records'/n
        assert sha(p)==h,("frozen consolidation changed",n)
    for n,h in before["master_hashes_unchanged"].items():assert sha(ROOT/n)==h,("master changed",n)
    graph=input_graph();graph_before={rel(p):sha(p) for p in graph}
    assert not any(p.name=="03_surface_zero_cycles.tex" for p in graph)
    assert not (ROOT/"records/CH03_CHAPTER_ADMISSION.json").exists()
    assert all(ROOT/n in graph for n in NEW_FILES)
    old_formal=tab(BASE+"FORMAL_ENVIRONMENTS.tsv")
    old_by_label={x["label"]:x for x in old_formal if x["label"]}
    old_known=tab(BASE+"KNOWN_INPUTS.tsv");old_known_by={x["atom_id"]:x for x in old_known}
    old_lib=tab(BASE+"LIBRARY_BACKLINKS_PROPOSED.tsv")
    aux=aux_labels();now=datetime.now(timezone.utc).isoformat();outputs={};staged={}
    current_source_labels={lab for p in graph for lab in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
    assert all(lab in current_source_labels for x in FORMAL.values() for lab in x[3].split(';') if lab)
    def save(name,data,fmt="tsv"):
        p=ROOT/"records"/(PREFIX+name+"."+fmt)
        if p.exists():raise FileExistsError(p)
        if fmt=="tsv":
            fields=list(dict.fromkeys(k for row in data for k in row))
            out=io.StringIO();w=csv.DictWriter(out,fieldnames=fields,delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(data);text=out.getvalue()
        elif fmt=="json":text=json.dumps(data,ensure_ascii=False,indent=2)+"\n"
        else:text=data
        staged[p]=text
        outputs[rel(p)]=sha_bytes(text.encode())
    raw_new=[]
    for n in NEW_FILES:raw_new.extend(environments((ROOT/n).read_text(),n))
    assert len(raw_new)==17 and sum(bool(x["label"]) for x in raw_new)==15
    rows=[]
    for i,e in enumerate(raw_new,1):
        lab=e["label"]
        if lab:
            scope,status,method,old,limit,fam=FORMAL[lab]
        else:
            old="thm:ch03-ks-full-form-isomorphism" if e["file"]==NEW_FILES[0] else "prop:ch03-ks-geometric-cover"
            scope=("The full weight-one module isomorphism does not imply a rational Clifford-algebra isomorphism." if e["file"]==NEW_FILES[0] else "The algebraic inverse adjusts the transpose's cohomological degree; it does not assert an inverse identity of K3 Chow motives.")
            status="scope qualification, not an additional theorem or proof event";method="";limit="Unlabelled remark: no printed label invented.";fam="CH03-F058" if e["file"]==NEW_FILES[0] else "CH03-F057"
        receipts=S_RECEIPTS if e["file"]==NEW_FILES[0] else G_RECEIPTS if e["file"]==NEW_FILES[1] else TRACE_RECEIPTS
        related=[x for x in old_lib if any(t in x["all_scope_labels"].split(";") for t in old.split(";") if t)]
        rows.append({"delta_item_id":f"CP14-ENV-{i:02d}","printed_label":lab or "not separately labelled","kind":e["kind"],"source_file":e["file"],"lines":f"{e['start']}-{e['end']}","statement_tex":e["body"],"statement_sha256":e["body_sha256"],"source_sha256":e["source_sha256"],"exact_scope":scope,"proposed_mathematical_disposition":status,"distinct_methods":method,"earlier_related_labels":old,"relation_limit":limit,"scope_families":fam,"old_catalogue_row_ids_related_not_identical":";".join(x["row_id"] for x in related),"evidence":receipt_refs(receipts),"current_aux_number":aux.get(lab,{}).get("number",""),"current_aux_page":aux.get(lab,{}).get("page",""),"new_master_status":"not applied; no chapter admission"})
    save("FORMAL_ENVIRONMENTS",rows)
    method_rows=[]
    for mid,n,a,b,anchor,target,scope,limit,receipts in METHODS:
        old_a,old_b=a,b
        a,b,rebase=current_method_lines(n,a,b)
        text=(ROOT/n).read_text();fragment="\n".join(text.splitlines()[a-1:b])
        if anchor:assert r"\label{"+anchor+"}" in text
        exposure=("Author first attempt19:54:54, primary audit20:08:31 and supplement20:28:44 precede first production exposure21:02:04. Root comparison is exposed: earlier worker derivation/high-level volume notice were already known. No new blind reset." if n==NEW_FILES[0] else "Geometric addendum frozen20:59:26 after classical-source study and explicit parent pure-projector steering; first production exposure21:02:04 solely for integration. Root read914lines after exposure to the existing candidate; no strict blind label for root review." if n==NEW_FILES[1] else "Root source-exposed reconstruction precedes worker comparison; worker disclosed a trace-versus-point hint before its own freeze. Root read all169audit lines. Neither is represented as a strict blind global-surface reproof.")
        if mid=='GEO-COVER-FORWARD':
            scope+=' The later explicit (2,0) positivity calculation uses Demailly VI(4.2), VI(5.1) and Proposition8.9; it does not attribute a general Hodge–Riemann theorem to those passages.'
            exposure+=' Root added the bounded classical norm deduction after prior theorem exposure at21:52:20;371 exact Gram entries and2 required-failure controls are finite mechanism checks.'
        method_rows.append({"method_id":mid,"source_file":n,"lines":f"{a}-{b}","earlier_range":f"{old_a}-{old_b}","locator_reconciliation":rebase,"target":target,"proof_anchor":anchor or "attached non-environment construction","exact_method":scope,"scope_limit":limit,"current_fragment_sha256":sha_bytes(fragment.encode()),"proof_page":aux.get(anchor,{}).get("page",""),"evidence":receipt_refs(receipts),"exposure":exposure+" This delta is a documentary census, not a new proof check."})
    save("METHODS_AND_ANCHORS",method_rows)
    save("PRODUCTION_SNAPSHOT",[{"path":n,"frozen_consolidation_sha256":before["input_hashes"].get(n,"absent"),"current_sha256":sha(ROOT/n),"lines":len((ROOT/n).read_text().splitlines()),"change":"new integrated file" if n not in before["input_hashes"] else "later production/editorial change"} for n in NEW_FILES+["chapters/00_ch03_new_findings.tex","chapters/03_chow_relations.tex","chapters/03_conditional_kuga_satake.tex"]])

    # All actual citation occurrences, including the challenged preprint, are retained.
    citation_rows=[]
    bib=(ROOT/"TOME_references.bib").read_text();bib_keys=set(re.findall(r"@\w+\s*\{\s*([^,\s]+)",bib))
    for n in NEW_FILES:
        text=(ROOT/n).read_text()
        for m in CITE_RE.finditer(text):
            keys=[x.strip() for x in m[1].split(",")];missing=[x for x in keys if x not in bib_keys]
            assert not missing,(n,missing)
            citation_rows.append({"citation_id":f"CP14-CITE-{len(citation_rows)+1:02d}","source_file":n,"first_line":text[:m.start()].count("\n")+1,"last_line":text[:m.end()].count("\n")+1,"exact_citation_tex":m[0],"bibliography_keys":";".join(keys),"existing_known_atom_candidates":";".join(x["atom_id"] for x in old_known if set(keys)&set(x["bibliography_keys"].split(";"))),"ownership":"other-author citation; challenged Guletskii inference separately classified; no known-status inference from key presence"})
    save("CITATION_OCCURRENCES",citation_rows)
    known=make_known_rows(old_known_by)
    for x in known:
        x["bibliography_key_present"]=";".join(k+":"+str(k in bib_keys).lower() for k in x["bibliography_keys"].split(";") if k)
        x["admission"]="documentary match/proposal only; no master event"
    save("KNOWN_INPUTS",known)
    assert all(any(set(c["bibliography_keys"].split(";"))&set(k["bibliography_keys"].split(";")) for k in known) for c in citation_rows)

    # New-findings text is counted semantically: the grouping paragraph is excluded.
    text=(ROOT/"chapters/00_ch03_new_findings.tex").read_text();starts=list(re.finditer(r"^\\(?:textbf|paragraph)\{([^}]+)\}",text,re.M))
    old_finds=tab("records/CH03_EDITORIAL_NEW_FINDINGS_STATUS.tsv");oldf={x["title"].rstrip("."):x for x in old_finds}
    finds=[]
    for i,m in enumerate(starts):
        if m[1]=="Corrections and additional arguments for known results.":continue
        block=text[m.start():starts[i+1].start() if i+1<len(starts) else len(text)].strip()
        refs=re.findall(r"\\(?:eqref|ref)\{([^}]+)\}",block);pages=re.findall(r"\\pageref\{([^}]+)\}",block)
        assert all(x in aux for x in refs+pages),("unresolved finding",m[1])
        old=oldf.get(m[1].rstrip("."))
        status=old["exact_current_mathematical_status"] if old else "; ".join(FORMAL[x][1] for x in refs if x in FORMAL)
        finds.append({"finding_id":old["finding_id"] if old else "POST-CONSOLIDATION-"+str(len(finds)+1),"title":m[1],"source_file":"chapters/00_ch03_new_findings.tex","lines":f"{text[:m.start()].count(chr(10))+1}-{text[:starts[i+1].start()].count(chr(10)) if i+1<len(starts) else len(text.splitlines())}","exact_current_tex":block,"body_sha256":sha_bytes(block.encode()),"relation_to_frozen_editorial":"same finding with approved production proof-label mapping" if old else "new finding after frozen editorial22","frozen_editorial_record_json":compact(old) if old else "","mathematical_status":status,"result_labels":";".join(refs),"proof_pageref_labels":";".join(pages),"actual_aux_observations":compact({x:aux[x] for x in refs+pages}),"chapter_admission":"none; printed finding is not an admission event"})
    assert len(finds)==27
    save("NEW_FINDINGS",finds)

    # Retain all51 source occurrences; explanation location and source cue are
    # checked in current prose, not merely by finding its destination label.
    old_ideas=tab(BASE+"IDEA_PROPOSAL.tsv");idea_audit=tab("records/CH03_EDITORIAL_IDEA_AUDIT.tsv")
    insertions={x["destination_id"]:x for x in tab("records/CH03_EDITORIAL_IDEA_INSERTIONS.tsv")}
    placements={x["item"]:x for x in tab("records/CH03_EDITORIAL_INTEGRATION_PLACEMENTS.tsv")}
    idea_rows=[];idea_by_source={}
    for old in idea_audit:
        did=old["destination_id"];ins=insertions[did];place=placements[did];n=place["file"];s=(ROOT/n).read_text();wanted=ins["proposed_tex"]
        if wanted:
            pattern=re.compile(r"\s+".join(re.escape(x) for x in re.split(r"\s+",wanted.strip())))
            matches=list(pattern.finditer(s));assert len(matches)==1,("IDEA explanation mismatch",did,len(matches))
            a,b=matches[0].span();fragment=s[a:b];first=s[:a].count("\n")+1;last=s[:b].count("\n")+1
        else:
            pos=s.index(r"\label{cor:ch03-low-factor-tables}");start=s.index(r"\sourceplace",pos)
            end=s.index(r"\hispassage{ch03-low-factor-relations}",start)
            fragment=s[start:end];first=s[:start].count("\n")+1;last=s[:end].count("\n")+1
            assert "051" in fragment and "053" in fragment
        assert (r"\sourceplace{11}" in fragment or "cote~11" in fragment),(did,"no explicit source cue")
        occurrence_ids=[x["occurrence_id"] for x in old_ideas if x["source_id"]==old["source_id"]]
        assert len(occurrence_ids)==int(old["occurrence_count"])
        update=""
        if old["source_id"]=="B-SK:integral-incidence":update="Current external Moretti primary is matched. Current arithmetic completion gives degree exactly two after a finite extension, not merely degree at most two. Integral2N annihilation remains conditional on its incidence hypotheses and is not a Chow retraction."
        elif old["source_id"]=="B-SK:conditional-KS":update="Earlier current primary audit is complete at recorded bounds; both new saturation methods and geometric-family route are integrated. Initial actual cycle/cover existence in each required polarized component remains a premise."
        elif old["source_id"]=="B-SK:pg-zero-Quot":update="The local stipulated-expression6/12 calculation is integrated; marked-output and actual obstruction auxiliaries have separate current reconstructions, but the complete global degree/Albanese candidate remains uninput and three strict main attempts are unsuccessful."
        row={"destination_id":did,"source_id":old["source_id"],"exact_recorded_idea":old["exact_recorded_idea"],"exact_recorded_example":old["exact_recorded_example"],"occurrence_ids":";".join(occurrence_ids),"occurrence_count":len(occurrence_ids),"current_file":n,"current_lines":f"{first}-{last}","current_exact_explanation":fragment,"explanation_sha256":sha_bytes(fragment.encode()),"cote_page_cue":old["cotes_scans"],"placement_decision":place["decision"],"current_mathematical_judgment":old["current_clause_judgment"],"post_consolidation_scope_update":update,"source_ownership_boundary":old["ownership_boundary"],"source_locator_present":True,"explicit_scope_explanation_present":True,"admission":"editorial integration approved; mathematical admission separate"}
        idea_rows.append(row);idea_by_source[old["source_id"]]=row
    assert len(idea_rows)==17
    save("IDEA_DESTINATIONS",idea_rows)
    occurrence_rows=[]
    for x in old_ideas:
        y=idea_by_source[x["source_id"]]
        current_reason=f"Recorded idea: {x['exact_source_statement']} Recorded example: {x['exact_source_example']} Current treatment: {y['current_mathematical_judgment']} {y['post_consolidation_scope_update']} Source boundary: {y['source_ownership_boundary']} Exact current explanation: {y['current_file']}:{y['current_lines']}."
        occurrence_rows.append({"occurrence_id":x["occurrence_id"],"source_id":x["source_id"],"source_record_sha256":x["source_record_sha256"],"destination_id":y["destination_id"],"historical_individual_reason_retained":x["individual_reason"],"current_application_reason_proposed":current_reason,"current_scope_update":y["post_consolidation_scope_update"],"actual_explanation_locator":y["current_file"]+":"+y["current_lines"],"original_record_json":x["original_record_json"],"admission":"not applied; duplicates remain separate occurrences"})
    save("IDEA_OCCURRENCES_AND_REASON_DELTA",occurrence_rows)

    # All62 old catalogue alias chains retained. Current aux observations are
    # documentary only; neither new source identities nor backlink mutations.
    librows=[]
    for x in old_lib:
        labels=[y for y in x["all_scope_labels"].split(";") if y]
        librows.append({"row_id":x["row_id"],"source_eid":x["source_eid"],"source_number":x["source_library_number"],"surviving_eid":x["surviving_eid"],"surviving_number":x["surviving_library_number"],"surviving_url":x["surviving_url"],"frozen_scope_labels":x["all_scope_labels"],"current_aux_observations":compact({y:aux[y] for y in labels if y in aux}),"unresolved_labels":";".join(y for y in labels if y not in aux),"frozen_record_json":compact(x),"decision":"Retain exact alias chain; current pagination observed, not applied. New proof auxiliaries have no invented inherited catalogue identity."})
    save("LIBRARY_BACKLINK_OBSERVATIONS",librows)

    global_info=make_global_delta(args,before,save)
    reason_info=make_reason_audit(save,old_formal,old_known,global_info)
    review_rows=make_review_queue(save)
    receipts=sorted(set(S_RECEIPTS+G_RECEIPTS+TRACE_RECEIPTS+THIRD_RECEIPTS+GLOBAL_RECEIPTS+[
      "records/CH03_BLIND_KS_PRIMARY_IMPORTS.json","records/CH03_BLIND_KS_CLIFFORD_PRIMARY_LOCATORS.json","records/CH03_KS_ADDITIONAL_ROOT_PRIMARY_READINGS.json","records/CH03_BLIND_KS_GEOMETRIC_PROVENANCE_CONFIRMATION.json","records/CH03_BLIND_KS_GEOMETRIC_FINAL_BIBLIOGRAPHY.json","records/CH03_EDITORIAL_INTEGRATION_RECEIPT.json","records/CH03_KS_CLASSICAL_PRIMARY_RECEIPTS.json","records/CH03_HOLOMORPHIC_POSITIVITY_EXACT_CONTROLS.json"]+([args.family_method_receipt] if args.family_method_receipt else [])+args.extra_receipt))
    evidence=[]
    for n in receipts:
        p=ROOT/n;assert p.exists(),n
        raw=p.read_text();obj=json.loads(raw) if p.suffix==".json" else None
        evidence.append({"receipt_id":n,"sha256":sha(p),"bytes":p.stat().st_size,"actual_record_json":compact(obj) if obj is not None else "","text_receipt_scope":"Text record retained at exact path/hash; not reproduced wholesale" if obj is None else "","current_import":"documentary index only; no appended CHECK_EVENTS row","reader_scope":"Inventory read the specified current statements, source-comparison/primary receipts and third failed attempt; it does not claim another original-paper opening."})
    save("EVIDENCE_RECEIPTS",evidence)
    chapter_files=[p for p in graph if p.parent.name=="chapters" and p.name.startswith("03_")]
    all_current=[e for p in chapter_files for e in environments(p.read_text(),rel(p))]
    counts={"frozen_integrated_formal_environments":103,"new_labelled_results":15,"new_unlabelled_scope_remarks":2,"new_environments":17,"saturation_environments":9,"geometric_environments":7,"geometric_labelled_results":6,"trace_environments":1,"current_integrated_environments_raw":len(all_current),"new_methods_or_attached_constructions":len(method_rows),"distinct_new_proof_anchor_labels":len({x['proof_anchor'] for x in method_rows if x['proof_anchor']!='attached non-environment construction'}),"current_findings":27,"initial_editorial_findings":22,"later_findings":5,"IDEA_destinations":17,"IDEA_occurrences":51,"new_IDEA_explanations":16,"existing_IDEA14_retained":1,"known_input_rows":len(known),"citation_occurrences":len(citation_rows),"catalogue_alias_rows_retained":62,"evidence_receipts":len(evidence),"frozen_review_queue_rows":len(review_rows),**reason_info,**global_info['counts']}
    report=make_report(now,counts,global_info,reason_info)
    save("REPORT",report,"md")
    assert all(sha(ROOT/n)==h for n,h in protected.items()),"Protected frozen/master file changed"
    assert {rel(p):sha(p) for p in graph}==graph_before,"Production changed during delta generation"
    receipt={"created_utc":now,"actor":"/root/inventory","settings":SETTINGS,"scope":"Append-only post-checkpoint14 Chapter3 consolidation delta; documentary correspondence and review proposals only","frozen_consolidation_receipt_sha256":sha(ROOT/(BASE+"RECEIPT.json")),"frozen_consolidation_saved_utc":before['saved_utc'],"counts":counts,"global_candidate":global_info,"protected_hashes_unchanged":protected,"production_hashes_read_only":graph_before,"actual_aux_sha256":sha(ROOT/"TOME.aux"),"pagination_limit":"Aux numbers/pages are observations of the last available auxiliary file. This delta neither performs nor certifies the required rebuild/layout review following the21:52 positivity insertion.","outputs":outputs,"generator":"code/ch03_post_cp14_consolidation_delta.py","generator_sha256":sha(Path(__file__)),"master_mutations":False,"production_mutations":False,"frozen_packet_mutations":False,"new_proof_events":0,"new_primary_openings":0,"chapter3_admitted":False,"global_surface_input":False,"comparison_limit":"No inherited PASS, mathematical label, bibliography key, finite control, or exposed no-defect reading is promoted to a new proof or chapter admission."}
    save("RECEIPT",receipt,"json")
    assert sha(ROOT/'chapters/03_surface_zero_cycles.tex')==global_info['current_sha256']
    if not args.validate_only:
        for p,text in staged.items():
            with p.open('x') as out:out.write(text)
        assert all(sha(ROOT/n)==h for n,h in protected.items())
        assert {rel(p):sha(p) for p in graph}==graph_before
    print(json.dumps({"receipt":"records/"+PREFIX+"RECEIPT.json","sha256":outputs['records/'+PREFIX+'RECEIPT.json'],"validation_only":args.validate_only,"counts":counts},indent=2))

# Additional routines are below to keep the declaration/method scope table readable.

def make_known_rows(old_by):
    rows=[]
    def add(atom,keys,statement,locator,targets,receipts,boundary,ownership="other-author known input, cited at the recorded bounded opening",reuse=""):
        rows.append({"atom_id":"CP14-KNOWN:"+atom,"bibliography_keys":keys,"statement_and_hypotheses":statement,"exact_primary_locator":locator,"targets":targets,"receipt_paths":";".join(receipts),"receipt_hashes":receipt_refs(receipts),"reading_and_use_limit":boundary,"ownership_and_disposition":ownership,"exact_prior_atom":reuse})
    p=["records/CH03_BLIND_KS_PRIMARY_IMPORTS.json"]
    f=["records/CH03_BLIND_KS_CLIFFORD_PRIMARY_LOCATORS.json"]
    g=["records/CH03_BLIND_KS_COVER_SPREAD_ADDENDUM.json"]
    add("zarhin-field","CH03-Zarhin1983","The endomorphism field of a simple K3-type transcendental Hodge structure is totally real or CM.","Theorem1.5.1, p206","thm:ch03-ks-full-saturation;lem:ch03-ks-geometric-generic-group",p,"Exact field dichotomy only; its representation consequences are separately proved.")
    add("zarhin-real-group","CH03-Zarhin1983","In the real case the connected Hodge group is the specified restriction of the orthogonal group.","Theorem2.2.1, p211","thm:ch03-ks-full-saturation;lem:ch03-ks-geometric-generic-group",p,"Generic-group exceptional-locus argument is an additional current deduction.")
    add("zarhin-full-unitary","CH03-Zarhin1983","In the CM case the full unitary Hodge group gives full GL factors after complexification, including centers.","Theorem2.3.1, p212","thm:ch03-ks-full-saturation",p,"Full centers, not just SU/SL, are essential for distinct exterior-degree tuples.")
    add("van-geemen-real-dimension","CH03-VanGeemen2006","The real relative dimension of the projective-K3 transcendental Hodge structure is at least three.","Lemma3.2, author p10","thm:ch03-ks-full-saturation",p,"Separate exact input omitted from the earlier seven-row geometric known-input delta; no new opening claimed by this census.")
    add("clifford-spin-models","CH03-FultonHarris1991","Classical full complex Clifford, half-spin and even/odd exterior representation models used in the two saturation methods and common spin cover.","Equations20.1–20.2 pp301–302; Lemmas20.3,20.7,20.9,20.16; eq20.13 p305; Propositions20.15 pp305–306 and20.20 p307; connected spin discussion through20.28", "thm:ch03-ks-full-saturation;thm:ch03-ks-full-form-isomorphism;lem:ch03-ks-graded-orthogonal-covariants",f,"Th19.14 proof and final connectedness step of20.28 are exercises; complete elementary graded calculation retained, no full textbook-proof audit implied.")
    add("gl-exterior-pieri","CH03-FultonHarris1991","Exterior powers for full GL are irreducible; Pieri gives the relevant standard/dual adjacent transitions.","Equation6.2 p77; Theorem6.3(4) p78 with proof84–86; Pieri6.8–6.9 p79","lem:ch03-ks-exterior-transitions;thm:ch03-ks-full-saturation",f,"Current proof separately checks coefficient nonvanishing and all boundary cases.")
    add("varesco-similarity","CH03-Varesco2023Similarities","A rational Hodge similarity gives compatible even-Clifford algebra isomorphisms and a Kuga–Satake isogeny.","Published pp11–13, Proposition3.1 and Lemmas3.2–3.5, complete local proofs","thm:ch03-ks-full-form-isomorphism",["records/CH03_KS_ADDITIONAL_ROOT_PRIMARY_READINGS.json"],"Prior-result comparison only: arbitrary nonsimilar admissible forms in the current theorem are not attributed to this source; no priority claim.")
    add("inverse-lefschetz","CH03-Kunnemann1993","An algebraic correspondence induces the inverse of L^(b-2) on H2 of an abelian variety of dimension b.","Theorem5.2 p96","prop:ch03-ks-geometric-cover",p,"Required rational degree correction; not a K3 Chow inverse.")
    add("rizov-full-even-family","CH03-RizovKS2006","Full C+ Kuga–Satake abelian family and fixed left-action convention on the appropriate finite level/spin cover.","§2.1 eq4 p5; §2.2 pp5–6; §2.4 eq6 p7; §2.5 pp8–9; Remark2.5.6 p11; Proposition2.5.9 p12; preceding paragraph to Lemma2.5.11 p13","thm:ch03-ks-geometric-global-primitive",p,"2006 author-preprint pagination; full module, not a single spin summand.")
    add("rizov-moduli-cover","CH03-RizovModuli2006","Polarized K3 moduli with the stated level structures admit the finite cover used for the global algebraic-family construction.","Theorem6.1.2 pp32–34; Example6.1.6 p34; Theorem6.2.2 pp35–36","thm:ch03-ks-geometric-global-primitive",p,"Stack-etale and coarse finite-surjective claims are distinguished; no claim that an arbitrary chosen component dominates without the printed argument.")
    add("relative-hilbert","BCE-FGA221","Fixed-polynomial projective relative Hilbert schemes and the stipulated bounded projective construction.","Theorems3.1–3.2 pp259–260; Lemma3.7 and Hilbert case pp264–265","thm:ch03-ks-geometric-hilbert-baire",g+["records/CH03_KS_CLASSICAL_PRIMARY_RECEIPTS.json"],"Supplied French TeX466–828 was already opened; original PDF passage separately opened by later worker. Projective algebraic Hilbert scope, not arbitrary analytic compactness.",reuse="SUP-CH03-TAIL-KNOWN:Hilbert-projectivity-reuse")
    add("relative-hilbert-erratum","BCE-FGA221Erratum","The exact erratum in the FGA Hilbert/Quot construction is retained.","Erratum p302; Lemma3.5 P<Q versus P!=Q correction","thm:ch03-ks-geometric-hilbert-baire",g+["records/CH03_KS_CLASSICAL_PRIMARY_RECEIPTS.json"],"Correction does not remove Hilbert projectivity; not silently omitted.")
    add("cycle-class-gysin","CH03-FultonIntersectionCycleMap1998","Cycle classes commute with the refined regular-embedding pullback used for fibers of a smooth family.","Chapter19 Summary p370; orientation convention §19.1 p371","lem:ch03-ks-geometric-constancy",g,"Only the official two-page primary preview was opened; no full chapter proof audit claimed.")
    add("generic-point-criterion","CH03-GorchinskiyGuletskii2010","A geometrically generic point whose rational zero-cycle class has transcendence degree below dimX forces the diagonal to be balanced.","arXiv1009.1434v2 Theorem7 pp7–10, particularly(iv)⇒(i); published theorem locator retained separately in worker audit","prop:ch03-balanced-trace-counterexample",TRACE_RECEIPTS,"Root read the complete indicated local proof; the finite-data descent/multisection/norm refinement is retained.")
    add("guletskii-challenged-inference","CH03-Guletskii2025Bloch","Source Case1 infers a property of a selected generic point from balanced-correspondence geometry; the current quintic construction disproves that general inference while preserving the pg0 boundary.","arXiv2512.12451v1 p15, point setup pp13–14; §§3.2–3.4 pp12–15","prop:ch03-balanced-trace-counterexample",TRACE_RECEIPTS,"Root opened pp9–10 and12–18, not the whole24-page paper. The hypothetical whole-hyperplane observation grants its stated construction.",ownership="other-author challenged local assertion; not classified as a known valid theorem")
    add("bertini-smooth","BCE-Stacks0FD6","High-degree general hyperplane sections in the stated smooth embedded setting are smooth.","Lemma33.47.3, Tag0FD6","prop:ch03-balanced-trace-counterexample;prop:ch03-ks-geometric-cover",["records/CH02_NEW_PRIMARY_RECEIPTS.json"],"Exact previously opened full statement/proof reused; new incidence constraints are current proof work.")
    add("bertini-irreducible","BCE-Stacks0G4F","General hyperplane sections are geometrically irreducible under the dimension and base-field hypotheses used.","Lemma37.32.3, Tag0G4F","prop:ch03-balanced-trace-counterexample;prop:ch03-ks-geometric-cover",["records/CH02_NEW_PRIMARY_RECEIPTS.json"],"Previous full statement/proof opening reused; not a new whole-section audit.")
    add("bounded-chow-curves","BCE-KollarFamilies2017","Fixed dimension and degree Chow spaces are projective; bounded degree gives a finite-type cycle parameter space.","20July2017 author version §3.19–3.21 pp118–119; Definition3.21 and(3.21.2) p119","prop:ch03-balanced-trace-counterexample",["records/CH02_GAP_PRIMARY_RECEIPTS.json"],"Only geometric-cycle parameter conclusion reused. No arbitrary-base universal flat family is inferred; finite fibers over the two-dimensional base are proved in the current incidence argument.")
    reuse_specs=[
      ("weight-one-realization","SUP-CH03-TAIL-KNOWN:weight-one-realization","cor:ch03-ks-saturated-cycle-targets;prop:ch03-ks-explicit-primitive-compression;cor:ch03-ks-geometric-every-prescribed-target"),
      ("weight-one-full-faithfulness","SUP-CH03-TAIL-KNOWN:weight-one-full-faithfulness","cor:ch03-ks-saturated-cycle-targets;prop:ch03-ks-explicit-primitive-compression;cor:ch03-ks-geometric-every-prescribed-target"),
      ("pure-reductivity","SUP-CH03-TAIL-KNOWN:polarizable-pure-reductivity","lem:ch03-ks-independent-coefficient-matrices;thm:ch03-ks-full-saturation"),
      ("albanese-one-forms","SUP-CH03-TAIL-KNOWN:Albanese-one-forms","prop:ch03-ks-geometric-cover"),
      ("ehresmann","SUP-CH03-TAIL-KNOWN:Ehresmann-local-triviality","lem:ch03-ks-geometric-constancy;thm:ch03-ks-geometric-hilbert-baire"),
      ("resolution","SUP-CH03-TAIL-KNOWN:resolution-reuse","prop:ch03-ks-geometric-cover;lem:ch03-ks-geometric-constancy")]
    for suffix,old,targets in reuse_specs:
        x=old_by[old]
        add(suffix,x['bibliography_keys'],x['statement'],x['exact_primary_locator'],targets,x['primary_receipts'].split(';'),x['reading_limit'],reuse=old)
    add("lefschetz-one-one","BCE-Murre2010Lectures","Integral Hodge(1,1) classes on a smooth projective complex variety come from divisor classes; applied to simplicity of the K3 transcendental Hodge structure.","Theorem3.7 p18, full exponential-sequence/GAGA proof outline","prop:ch03-ks-geometric-cover",["records/CH02_LAST_CLASSICAL_OPENINGS.md"],"Exact earlier opening reused; not a new independent foundational proof audit.")
    add("holomorphic-two-form-positivity","CH03-Demailly2012","For a nonzero holomorphic2-form eta on a compact Kähler manifold of dimension b>=2, eta wedge conjugate(eta) wedge Omega^(b-2)=(b-2)! times norm(eta)^2 dV; closedness identifies its strictly positive integral with the needed cohomological pairing.","Demailly21June2012 author PDF, VI(4.2)p296; VI(5.1)p300; VI Proposition8.9p312","prop:ch03-ks-geometric-cover",["records/CH03_HOLOMORPHIC_POSITIVITY_PRIMARY_ROOT.json","records/CH03_HOLOMORPHIC_POSITIVITY_EXACT_CONTROLS.json"],"Root opened printed296–304 and311–313, visually296/300. The printed short(2,0) consequence follows directly from the exact norm/volume formulas; no general Hodge–Riemann theorem is attributed to these passages. Root had prior theorem exposure;371 finite Gram controls and2 negatives are not an all-dimensional proof or a blind reset.",ownership="other-author exact norm/volume/closedness input, cited; transparent current deduction with no novelty claim")
    assert all(not x['exact_prior_atom'] or x['exact_prior_atom'] in old_by for x in rows)
    return rows

FORMAL_REFRESH={
"thm:parity-assisted-finite-criterion":("Proved at the stated complex smooth-projective connected, positive-dimensional, degree-one-mark and algebraic-parity C_H^+(X) hypotheses: all-power point-and-diagonal cycle-map injectivity is equivalent to the two scalar/mark identities, the full-motive rectangular Young relation and finitely many specified marked-Frobenius tensors. The distinct proof uses projective-injective mixed tensors and external algebraic-parity cancellation; it does not assert semisimplicity, reductivity or exactness of invariants for arbitrary supermodules.","records/CH03_PARITY_MIXED_BIVARIANT_FIRST_SAVE.json;records/CH03_PARITY_MIXED_BIVARIANT_COMPARISON_PRIMARY.json;records/CH03_PARITY_MIXED_FINAL_SECTION.json;records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json","Replace the ambiguous mixed tensor/reductive-super phrase with the actual projective-injective mixed-tensor construction and external-parity cancellation. No strengthening of the proved theorem."),
"lem:ch03-incidence-scalars":("Proved finite incidence scalar read-off at the stated generic End_Hdg(T)=Q scope. Its own hypotheses are unchanged; the previously separate family and rational-quadratic extension obligations are now supplied by lem:ch03-k3-fixed-exterior-specialization, lem:ch03-pointwise-fourfold-retraction and thm:ch03-super-kummer-rational-extension at their exact projective/geometry/embedding hypotheses. No arbitrary Hodge-map extension is asserted.","records/CH03_SUPER_KUMMER_EXTENSION_BIVARIANT_PRIMARY.json;records/CH03_POST09_FRAGMENT_INTEGRATION.json","The local scalar lemma is not strengthened; only the stale downstream pending flag is removed."),
"known:ch03-modified-cohomology-threshold":("Known, cited: for positive-dimensional smooth connected projective X with a rational-point mark and Albanese-image dimension e, cl(Gamma_m)=0 iff m>dimX+e; rational Betti over C or l-adic over arbitrary fields with l invertible.","records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json;records/CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md","O'Grady Proposition1.3 pp252–253 and Moonen–Yin2016 Theorem4.1 author p9 are exactly opened. The overly broad final Albanese H^(2e) injectivity phrase is replaced by the valid nonzero ample top intersection."),
"known:ch03-modified-products-marks":("Known, cited: rational adequate-equivalence product arity r+s-1, change to another rational-point mark at2r-2 for r>1, and propagation to higher arities for a fixed rational point.","records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json;records/CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md","O'Grady Proposition0.2 p250; complete local Moonen–Yin Propositions3.4,3.10,3.11 author pp5–8 opened. Do not extend the sharp point-mark assertions to arbitrary degree-one cycles without their separate hypothesis."),
"known:ch03-moonen-yin-bounds":("Known, cited: abelian point-mark Gamma_m vanishes for m>=2g+1 and has nonzero cohomology at2g; relative section-mark diagonal is integrally torsion at that bound over the stated smooth connected Dedekind base; curve point-mark bound m>=g+2, cohomological m>2, and rational algebraic-equivalence gonality bound m>gon(C).", "records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json;records/CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md","Moonen–Yin2013 Theorem2 and complete short proof pp1–2; Moonen–Yin2016 Theorems4.1–4.3 author pp9–11. Positive relative dimension and rational-point/section hypotheses retained."),
"known:ch03-voisin-eventual-vanishing":("Known, cited: over C every smooth connected projective positive-dimensional X and every degree-one rational zero-cycle o has eventual modified-diagonal vanishing; covering curves of genus<=g carrying o give arity bound(dimX+1)(g+1).", "records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json;records/CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md","Voisin2015 Corollary1.6, Theorems1.7/3.1 pp3309–3310 and3316–3318, complete relevant Section3 proof opened. This is independent of the later-qualified Section5 route."),
"known:ch03-hilbert-k3-modified-diagonal":("Known conclusion, with the current explicit formal proof from the opened independent Negut–Oberdieck–Yin2021 input: for projective K3 over an algebraically closed characteristic-zero field, Gamma_(2h+1)(S^[h],o_X)=0, h>=1, at the Beauville–Voisin reduced-subscheme mark.", "records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json;records/CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md","O'Grady Proposition4.7 p269 covers h2,3. NOY Theorems1.3–1.4 and correspondence proof author pp28–29, plus normalized incidence projector pp10,12–14, supply the general replacement. Does not prove Kimura finite dimensionality or all tautological injection."),
"rem:ch03-universal-cycle-proof-status":("Source-status correction, precisely credited: Voisin's powers-of-surfaces universal-polynomial statement and dependent2015 Section5 proof route remain incomplete as acknowledged in the2026 source; the2015 Section3 eventual theorem is unaffected, and the particular Hilbert-K3 diagonal has the independently opened NOY replacement.", "records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json;records/CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md","Voisin2408.06893v2 Conjecture1.8 and following paragraph author p3; NOY2021 Section1.4 and proof1.4(i) pp28–29. This is a known source correction, not a counterexample or a verdict on either entire paper.")}

def make_global_delta(args,before,save):
    current_path=ROOT/'chapters/03_surface_zero_cycles.tex';current=current_path.read_text()
    pre_path=ROOT/'records/history/ch03_surface_zero_cycles_pre_family_method_integration_2026-12-05_7482bff8.tex'
    pre=pre_path.read_text()
    assert sha_bytes(pre.encode())=='7482bff8c3c54589f0082d5aa47a613ec9fddb68065052e3db071958dc9b0e49'
    baseline=pre
    for n in ['records/CH03_SURFACE_LAYOUT_REPAIR.json','records/CH03_MARKED_UNIVERSALITY_ROOT_COMPARISON.json']:
        d=jread(n);assert sha_bytes(baseline.encode())==d['after_sha256']
        for change in reversed(d['changes']):
            assert baseline.count(change['after'])==1,(n,change['after'][:50])
            baseline=baseline.replace(change['after'],change['before'],1)
        assert sha_bytes(baseline.encode())==d['before_sha256']
    assert sha_bytes(baseline.encode())==before['global_draft_sha256']
    oldenv=environments(baseline,'chapters/03_surface_zero_cycles.tex')
    newenv=environments(current,'chapters/03_surface_zero_cycles.tex')
    assert len(oldenv)==len(newenv)==19
    assert [x['label'] for x in oldenv]==[x['label'] for x in newenv]
    assert re.findall(r'\\label\{([^}]+)\}',pre)==re.findall(r'\\label\{([^}]+)\}',current)
    oldmap={x['label']:x for x in oldenv}
    gr=[]
    for e in newenv:
        o=oldmap[e['label']]
        gr.append({'label':e['label'],'kind':e['kind'],'frozen_body_tex':o['body'],'current_body_tex':e['body'],'frozen_body_sha256':o['body_sha256'],'current_body_sha256':e['body_sha256'],'body_changed':o['body']!=e['body'],'frozen_lines':f"{o['start']}-{o['end']}",'current_lines':f"{e['start']}-{e['end']}",'printed_label':'not printed','status':'uninput candidate; exact exposed/local checks recorded separately; global theorem not admitted','candidate_sha256':sha(current_path)})
    save('GLOBAL_FORMAL_ENVIRONMENTS',gr)
    hunks=[]
    for i,group in enumerate(difflib.SequenceMatcher(a=baseline.splitlines(),b=current.splitlines(),autojunk=False).get_grouped_opcodes(3),1):
        a0=group[0][1];a1=group[-1][2];b0=group[0][3];b1=group[-1][4]
        hunks.append({'hunk_id':f'GLOBAL-DELTA-{i:02d}','frozen_lines':f'{a0+1}-{a1}','current_lines':f'{b0+1}-{b1}','frozen_text':'\n'.join(baseline.splitlines()[a0:a1]),'current_text':'\n'.join(current.splitlines()[b0:b1]),'opcodes':compact(group),'scope':'own unprinted candidate version comparison; no promotion'})
    save('GLOBAL_VERSION_HUNKS',hunks)
    methods=[]
    if args.family_method_receipt:
        mr=jread(args.family_method_receipt)
        methods.append({'record':args.family_method_receipt,'sha256':sha(ROOT/args.family_method_receipt),'actual_record_json':compact(mr),'classification':'post-exposure integration of separately derived actual-family proof methods; no strict global reproof inferred'})
    for n in args.extra_receipt:
        if 'FAMILY' in n.upper() or 'PRECOMPARISON' in n.upper():
            methods.append({'record':n,'sha256':sha(ROOT/n),'actual_record_json':compact(jread(n)) if n.endswith('.json') else '', 'classification':'exact later receipt, bounded to its recorded scope'})
    if methods:save('GLOBAL_METHOD_RECEIPTS',methods)
    km_audit=jread('code/ch03_blind_surface_local_obstruction_primary_audit_receipt_2026-12-05.json')
    km=next(x for x in km_audit['primary_sources'] if x['source_key']=='KM1976')
    verified_note=('Verified: bounded original-source reading on 5 December 2026 recorded in the local obstruction primary audit: printed pp.22–29 (last page partial), Definition1, Theorem1 statement, Lemma1 and Proposition2 on comparisons and homotopies; printed pp.24–25 visually checked. The cited application uses Definition1, Theorem1 and Proposition2, pp.23–27. No full determinant-theorem proof audit is claimed; the arbitrary-family/cofactor extension is proved separately in the current argument.')
    save('BIBLIOGRAPHY_STATUS_DELTA',[{'key':'CH03-BlochKnudsenMumford1976','original_proposed_fragment':'records/CH03_SURFACE_FAMILY_METHOD_REFERENCES_PROPOSED_2026-12-05.bib','source_sha256':km['sha256'],'source_url':km['url'],'exact_original_reading_scope':compact(km['reading_scope']),'proposed_note_field':verified_note,'verification_status':'verified at the recorded bounded primary pages; reuse of prior worker opening, no fresh opening by this delta','receipt':'code/ch03_blind_surface_local_obstruction_primary_audit_receipt_2026-12-05.json','root_use':'Parent reports reading the131 inserted lines, integration receipt and entry; bibliography application is separate','application':'proposal only; bibliography master unchanged'}])
    chain=[{'from_sha256':before['global_draft_sha256'],'to_sha256':'335d869ca0856f68e1884fc29ad587d7485fd7f04a58ab5042c13ba413e1733a','change':'Marked-line/structural-projection scope; graph derived-dual[-2]; sufficient source truncation; total-derived Euler ranks; exact empty-length connectivity limit','receipt':'records/CH03_MARKED_UNIVERSALITY_ROOT_COMPARISON.json'},
      {'from_sha256':'335d869ca0856f68e1884fc29ad587d7485fd7f04a58ab5042c13ba413e1733a','to_sha256':sha_bytes(pre.encode()),'change':'Two layout-only wording/citation refinements, no mathematical change','receipt':'records/CH03_SURFACE_LAYOUT_REPAIR.json'},
      {'from_sha256':sha_bytes(pre.encode()),'to_sha256':sha(current_path),'change':'Three additional actual-family trace/cofactor/dual-Ext proof methods; original pre-integration candidate preserved in history','receipt':args.family_method_receipt or 'pending separate integration receipt'}]
    save('GLOBAL_VERSION_CHAIN',chain)
    gate_rows=[]
    all_labels={m[1]:current[:m.start()].count('\n')+1 for m in re.finditer(r'\\label\{([^}]+)\}',current)}
    local={'GLOBAL-ARROW','GLOBAL-TRACE','GLOBAL-DET','GLOBAL-FIXED','GLOBAL-RANKONE-FAMILY','GLOBAL-OBSTRUCTION','GLOBAL-PULLBACK','GLOBAL-LOW-EXCESS'}
    for x in tab(BASE+'REMAINING_GATES.tsv'):
        y=x.copy();y['frozen_row_json']=compact(x)
        if x['draft_label'] in all_labels:y['current_locator']='chapters/03_surface_zero_cycles.tex:'+str(all_labels[x['draft_label']])
        else:y['current_locator']=x['actual_draft_locator']+' (frozen locator; current source label still governs)'
        if x['gate_id'] in local:
            y['current_update']='Separate local actual-family reconstruction and root primary-audit reading close their stated finite-presentation/base-flat applicability questions. These auxiliaries remain in the uninput candidate and do not prove global nonzero coefficient or either main theorem.'
        elif x['gate_id']=='GLOBAL-MARKED':
            y['current_update']='Separate pre-candidate local derivation and root comparison close the stipulated two-output Chow recursion with named line classes, structural projections and sufficient degree truncation. No arbitrary-output-map or positive-length vanishing extension.'
        elif x['gate_id'].startswith(('GLOBAL','LOWK','RANKONE','AUXILIARY','INTEGRAL','MOTIVIC')):
            y['current_update']='The314-line exposed candidate audit and root comparison find no surviving error at the stated inputs; three strict main attempts remain unsuccessful. No current theorem admission and no claim that this failed attempt refutes the candidate.'
        elif x['gate_id']=='KS-EXISTENCE':
            y['current_update']='Two saturation proofs and both geometric-family methods are now integrated; they preserve the very-general actual-input premise in each required polarized component/degree.'
        else:y['current_update']='Original exact boundary retained; no automatic closure from new integrated material.'
        y['new_evidence']=receipt_refs(GLOBAL_RECEIPTS+THIRD_RECEIPTS)
        gate_rows.append(y)
    for gid,clause,limit in [
      ('THIRD-STRICT-PROJECTOR','Third strict A/B attempt did not show nilpotence or zero action of its explicit homologically trivial idempotent on CH0^0_Q.','The idempotent acts as the identity there. Homological vanishing is insufficient; failure is a gap in that attempt, not a located candidate error.'),
      ('THIRD-FIBER-KERNEL','Positive-irregularity fibration route did not kill the images of degree-zero fiber cycles in CH0(S)_Q.','Albanese-image-curve and multisection splitting are reductions, not injectivity. Optional semipositivity scope was not newly primary-verified in that attempt.'),
      ('THIRD-EXPOSURE-PRESERVATION','Retain the third first-freeze and failed outcome separately from all later exposed candidate work.','First freeze21:30:30 SHA40c06b5d…; no candidate exposure. Recalled Roitman/Miyaoka inputs were only metadata checked by that worker; prior exact project readings are not credited as its readings.')]:
        gate_rows.append({'gate_id':gid,'scope_families':'CH03-F060;CH03-F061','exact_clause':clause,'draft_label':'','actual_draft_locator':'records/derivations/ch03_surface_third_blind_first_derivation_2026-12-05.md','integration':'records only; no theorem admission','mathematical_disposition':'strict attempt unsuccessful','exact_limit':limit,'evidence':';'.join(THIRD_RECEIPTS),'admission':'none','frozen_row_json':'','current_locator':'','current_update':clause,'new_evidence':receipt_refs(THIRD_RECEIPTS)})
    save('REMAINING_GATES',gate_rows)
    missing_keys=sorted(set(k for m in CITE_RE.finditer(current) for k in m[1].split(','))-set(re.findall(r'@\w+\s*\{\s*([^,\s]+)',(ROOT/'TOME_references.bib').read_text())))
    return {'frozen_sha256':before['global_draft_sha256'],'intermediate_pre_family_sha256':sha_bytes(pre.encode()),'current_sha256':sha(current_path),'current_lines':len(current.splitlines()),'frozen_reconstructed_from_exact_reverse_patches':True,'pre_family_history_path':rel(pre_path),'family_method_receipt':args.family_method_receipt,'uninput':True,'missing_candidate_bibliography_keys':missing_keys,'counts':{'global_formal_environments':19,'global_formal_statement_bodies_changed':sum(x['body_changed'] for x in gr),'global_version_hunks':len(hunks),'remaining_gate_rows':len(gate_rows),'strict_main_attempts_unsuccessful':3},'global_labels_unchanged_from_pre_family':True}

def make_reason_audit(save,old_formal,old_known,global_info):
    master=tab('INVENTORY.tsv');by={x['row_id']:x for x in master}
    amendments=[json.loads(l) for l in (ROOT/(BASE+'AMENDMENTS_PROPOSED.jsonl')).read_text().splitlines() if l.strip()]
    additions=tab(BASE+'ADDITIONS_PROPOSED.tsv');changed=[]
    for a in amendments:
        x=by[a['row_id']].copy();x.update(a['set']);x['_mutation']='amendment';changed.append(x)
    for a in additions:x=a.copy();x['_mutation']='addition';changed.append(x)
    future={k:v.copy() for k,v in by.items()}
    for x in changed:future[x['row_id']]={k:v for k,v in x.items() if not k.startswith('_')}
    reasons=collections.Counter(x['reason'].strip() for x in future.values())
    assert max(reasons.values())<=3
    known_dest={x['proposed_inventory_destination']:x for x in old_known}
    env_dest={dest:x for x in old_formal for dest in x['exact_inventory_destinations'].split(';') if dest}
    gate_by_label=collections.defaultdict(list)
    for x in tab(BASE+'REMAINING_GATES.tsv'):
        gate_by_label[x['draft_label']].append(x)
    proposals=[]
    for x in changed:
        unprinted=x['printed_label'].strip() in ('','not printed')
        prior=x['reason'];label=x['printed_label'];status=x['status'];scope=statement_name(x['statement']);refreshed=''
        if label in FORMAL_REFRESH:
            status,refs,boundary=FORMAL_REFRESH[label];refreshed='Exact opened-source/downstream extension gate wording refreshed; original retained.'
        else:refs='';boundary=''
        if x['row_id'].startswith('DRAFT-CAND-CH03-'):
            e=env_dest[x['row_id']];label=e['label'];gs=gate_by_label[label]
            subject='; '.join(y['exact_clause'] for y in gs) or scope
            why=f"Not printed: {subject}. The environment {label} is in the uninput global candidate. Separate local reconstructions and the exposed global audit are recorded, but the complete degree/Albanese chain is not admitted and three strict main attempts remain unsuccessful. Its current candidate version is {global_info['current_sha256']}; the old environment and reason remain in the frozen annex."
            issue='The old reason identifies this statement mainly by its body hash and calls every item an auxiliary; replace with its actual mathematical clause.'
        elif unprinted and x['row_id'] in known_dest:
            k=known_dest[x['row_id']]
            why=f"Not printed as a separate current result: {scope}. This bounded other-author prerequisite is used by the uninput global candidate at {k['targets']}. Exact opened locator: {k['exact_primary_locator']}. Reading limit: {k['reading_limit']}. The known input match does not admit its project-owned global application."
            issue='Name the known prerequisite and uninput destination explicitly; source opening is not a global proof.'
        elif unprinted:
            why=f"Not a separate printed mathematical theorem: {scope}. Current proposed disposition: {status}. This is a statement-specific editorial/documentary obligation; retain its source witness and production evidence in the frozen reason/history rather than reporting the initial census wording as the current outcome."
            issue='Editorial request needs its own statement-naming current disposition; no proof event is created.'
        else:
            why=f"Source statement: {scope}. Current proposed mathematical disposition: {status}. Printed destination: {x['printed_label']}. {boundary} Evidence and original ownership/exposure remain in the exact frozen reason and linked proposal; this replacement does not alter statement fields, checks or admission."
            issue='Historical initial/pending language must not be read as a current status; proposed current reason names this exact source statement.'
        if refs:why+=' Refreshed scope receipts: '+refs+'.'
        proposals.append({'row_id':x['row_id'],'mutation_kind':x['_mutation'],'statement':x['statement'],'source_id':x['source_id'],'printed_label_unchanged':x['printed_label'],'frozen_status':x['status'],'proposed_current_status':status,'status_refresh_explanation':refreshed,'not_printed':unprinted,'historical_reason_retained_verbatim':prior,'proposed_current_reason':why,'reason_issue':issue,'exact_reason_frequency_in_frozen_simulated_master':reasons[prior.strip()],'apply_status':'not applied; requires root per-row approval'})
    save('MASTER_REASON_APPLICATION_PROPOSALS',proposals)
    newfuture={k:v.copy() for k,v in future.items()}
    for p in proposals:newfuture[p['row_id']]['reason']=p['proposed_current_reason']
    counts=collections.Counter(x['reason'].strip() for x in newfuture.values())
    assert max(counts.values())<=3
    refresh=[]
    oldmap={x['label']:x for x in old_formal}
    for label,(status,refs,limit) in FORMAL_REFRESH.items():
        old=oldmap[label]
        refresh.append({'label':label,'frozen_status':old['mathematical_status'],'proposed_current_status':status,'precise_source_or_extension_limit':limit,'source_receipts':receipt_refs(refs.split(';')),'exact_inventory_destinations':old['exact_inventory_destinations'],'old_record_json':compact(old),'status':'application delta only; frozen record untouched'})
    save('FORMAL_STATUS_REFRESH',refresh)
    scope_refresh=[]
    for suffix,key,value in [('FAMILY_DECISIONS.tsv','family_id','CH03-F066'),('INDEX_PROPOSAL.tsv','occurrence_id','IDX-05531'),('TRANSFER_PROPOSAL.tsv','occurrence_id','DEC-IDX-05531')]:
        prior=next(x for x in tab(BASE+suffix) if x[key]==value)
        status,refs,limit=FORMAL_REFRESH['thm:parity-assisted-finite-criterion']
        scope_refresh.append({'frozen_annex':BASE+suffix,'record_id':value,'old_record_json':compact(prior),'proposed_current_scope':status,'why_refreshed':limit,'exact_receipts':receipt_refs(refs.split(';')),'current_production_label':'thm:parity-assisted-finite-criterion','application':'none; no master or frozen-record mutation'})
    save('PARITY_SCOPE_WORDING_REFRESH',scope_refresh)
    return {'frozen_amendment_rows':len(amendments),'frozen_addition_rows':len(additions),'mutation_reason_audit_rows':len(proposals),'not_printed_mutation_rows':sum(x['not_printed'] for x in proposals),'frozen_simulated_master_rows':len(future),'frozen_simulated_max_exact_reason_reuse':max(reasons.values()),'proposed_reason_max_exact_reuse':max(counts.values()),'formal_stale_status_refreshes':len(refresh)}

def make_review_queue(save):
    specs=[
      ('FAMILY_DECISIONS.tsv',80,'All80 exact scope/status/label/boundary core rows read by root.','Family reading does not replace distinct source-occurrence identity and witness judgments.'),
      ('CANONICAL_CLAUSES.tsv',50,'All50 canonical core statements/dispositions reported read by root; selected full bodies42–50 and17 reread.','No claim that every repeated original JSON field was reread.'),
      ('LEAF_PROPOSAL.tsv',30,'All30 exact leaf core clauses and qualifications reported read/accepted by root.','Original source uncertainties/cancellations remain; no new blank-fragment theorem.'),
      ('IDEA_PROPOSAL.tsv',51,'All51 occurrence core judgments reported read by root, conditional on historical reason refresh.','The separate current17-destination/51-occurrence delta and changed reasons still need exact application approval.'),
      ('RESULT_PROPOSAL.tsv',184,'All184 result-occurrence core judgments reported read by root.','Shared old reason is not the final master reason; preserve each original source occurrence.'),
      ('FORMAL_ENVIRONMENTS.tsv',122,'All122 core labels/kinds/integration/status/exposure/destinations read by root, including19 candidate rows; no fresh reading of every repeated body or receipt payload.','Seven stale fields and one ambiguous parity-scope phrase refreshed separately;19 uninput global environments remain distinct pending candidates;15 new labelled results and2 remarks need new delta review.'),
      ('LIBRARY_BACKLINKS_PROPOSED.tsv',62,'All62 backlink core rows reported read by root.','Current aux observations are separate; no LIBRARY_LINKS write or invented new source identity.'),
      ('CORRECTIONS.tsv',16,'All16 correction core rows reported read by root.','No automatic promotion of the source theorem or its unexamined surrounding paper.'),
      ('REMAINING_GATES.tsv',37,'All37 frozen gates reported read by root.','Latest three-failed-attempt and method/version deltas require current disposition.'),
      ('INDEX_PROPOSAL.tsv',139,'No completed all139 per-occurrence review receipt supplied to this delta at generation.','Needs source-specific status, proof boundary and witness/alias judgment beyond family names.'),
      ('TRANSFER_PROPOSAL.tsv',72,'No completed all72 transfer judgment receipt supplied to this delta at generation.','Blank historical individual_reason cannot serve as final not-printed master explanation; exact transfers remain separate occurrences.'),
      ('KNOWN_INPUTS.tsv',190,'All190 known-input core fields reported read by root, including the final151–190 group.','Bounded reading/ownership limits retained; new delta atoms include the precisely opened Demailly norm/volume/closedness input and short(2,0) positivity deduction.'),
      ('METHODS_AND_EXPOSURE.tsv',35,'Assigned to the separate read-only INDEX/TRANSFER/METHODS reviewer.','Every actual method and exposure history must be retained; inherited and current checks or repeated source payloads are not new independent verification.'),
      ('ADDITIONS_PROPOSED.tsv',226,'No apply decision; frozen additions remain proposals.','Current reason and eight exact scope/status refinements are in this delta; no global admission.'),
      ('CHECK_EVENTS_PROPOSED.tsv',125,'No apply decision; proposed old evidence imports retain actual chronology.','This delta adds no mathematical events. Same-model rerun is not a new independent program.')]
    out=[]
    for suffix,count,review,limit in specs:
        n=BASE+suffix;rows=tab(n);assert len(rows)==count
        root_review=jread('records/CH03_ROOT_CONSOLIDATION_ANNEX_REVIEW_POST14.json')
        exact=next((x for x in root_review['annexes_reviewed'] if x['path']==n),None)
        if exact:assert exact['sha256']==sha(ROOT/n)
        out.append({'annex':n,'rows':count,'sha256':sha(ROOT/n),'root_reported_core_review':review,'remaining_individual_decision':limit,'review_basis':'records/CH03_ROOT_CONSOLIDATION_ANNEX_REVIEW_POST14.json; actual recorded bounded core-field scope','exact_root_review_record':compact(exact) if exact else '', 'application':'none'})
    out.append({'annex':BASE+'AMENDMENTS_PROPOSED.jsonl','rows':137,'sha256':sha(ROOT/(BASE+'AMENDMENTS_PROPOSED.jsonl')),'root_reported_core_review':'Concrete apply approval not supplied.','remaining_individual_decision':'Review revised statement-specific reasons, status deltas, all63 not-printed clauses and unchanged statement/check fields before application.','review_basis':'Frozen proposal preserved; separate application-delta audit','application':'none'})
    save('ROOT_REVIEW_QUEUE',out);return out

def make_report(now,c,g,r):
    return f'''# Chapter 3: post-checkpoint 14 consolidation delta

Saved {now}. This packet is append-only documentary reconciliation. It neither
admits Chapter 3 nor changes any master, production source, or frozen proposal.

## Integrated additions and exact counting

The three new files contain **15 labelled mathematical results and two unlabelled
scope remarks**: saturation has eight labelled results plus one remark; the
geometric file has six labelled results plus one remark; the trace file has one
labelled proposition. The older six-row geometric ledger counted labelled
results, so it did not include that scope remark. No label has been invented
for either remark. The current input graph has {c['current_integrated_environments_raw']}
formal environments under the same parser; the frozen census had103.

FORMAL_ENVIRONMENTS retains every exact statement, setup-qualified scope,
source line/hash, earlier related label, receipt and current aux observation.
METHODS_AND_ANCHORS contains {c['new_methods_or_attached_constructions']} separate
proof routes or attached constructions, including both full saturation proofs,
both inverse-Lefschetz cover directions, determinant descent, complete-class
projectors, Hilbert/Baire specialization and the trace/individual-point distinction.
There are {c['distinct_new_proof_anchor_labels']} distinct new proof-anchor labels.
Finite mechanism controls remain16 positive/11 negative, with root's rerun
expressly the same program; they are not all-dimensional proofs or a separate
independent code check.

The exact new known-input table has {c['known_input_rows']} rows and the actual
three-file citation census has {c['citation_occurrences']} occurrences. Zarhin's
full CM group and van Geemen's real relative-dimension bound are separate
atoms. Varesco's actual root opening replaces the old “forthcoming” pointer.
Milne's weight-one realization and full faithfulness are exact earlier reuses,
not fresh external openings. Fulton remains a two-page official-preview
opening. The positivity source gate is now closed by Demailly's exact
norm/volume and closedness passages, followed by the printed short(2,0)
deduction. No general Hodge–Riemann theorem is attributed to those passages.
Root's371 Gram entries and two negative controls check the finite exterior
mechanism; they do not supply a blind theorem reproof. The challenged Guletskii inference is
not classified as a known valid input.

## Findings, IDEAs and catalogue chains

All27 current finding entries are retained:22 approved editorial entries plus
two saturation entries, the bounded trace correction and two geometric entries.
The section grouping paragraph is excluded. Every result reference and proof
pageref resolves in the pinned current auxiliary file. This is a reference
check, not mathematical certification or a new layout review. These are the
last available auxiliary-file observations; the later positivity insertion
still requires the parent's actual rebuild/layout receipt before those pages
are used as final current pagination.

All17 IDEA destinations and all51 source occurrences remain separate. The16
inserted explanations and existing fourteenth explanation were matched against
actual current prose, including the cote/page cue and explicit status boundary.
The approved wrapper placement for the conditional-KS IDEA and the Chow-level
override for IIB-CH02 are retained. The integral-incidence reason now gives the
current exact-degree-two completion after finite extension; the old pending
primary-read wording is historical. The conditional-KS reason records completed
bounded source audits while keeping initial actual-cycle/cover existence as a
premise. The global Quot IDEA remains pending despite its locally closed6/12
calculation and auxiliary methods. All62 catalogue alias chains are preserved;
no new inherited identity is assigned to a new auxiliary merely by proximity.

## Unprinted global candidate and failed strict attempts

Frozen consolidation candidate: `{g['frozen_sha256']}`.
Pre-family-method candidate: `{g['intermediate_pre_family_sha256']}`.
Current candidate: `{g['current_sha256']}` ({g['current_lines']} lines).

The frozen candidate was reconstructed exactly by reversing the two recorded
later patches and matching its original SHA. GLOBAL_VERSION_CHAIN and
GLOBAL_VERSION_HUNKS preserve each mathematical-scope, layout and method
change. All19 formal environment labels persist; {g['counts']['global_formal_statement_bodies_changed']}
statement bodies changed, with their before/after texts retained. The new
actual-family loop/supertrace, cofactor/homotopy and dual-Ext methods are
separate later additions. The file remains outside the recursive book input
graph. Missing bibliography keys in that uninput candidate, if any, are
`{'; '.join(g['missing_candidate_bibliography_keys']) or 'none'}`; a proposed
bibliography fragment is not treated as an applied entry.

The314-line exposed global audit and root comparison report no surviving error
under their stated inputs. The separate306-line precomparison stopped at total
coefficient nonvanishing. The third strict attempt was frozen at21:30:30 with
SHA40c06b5d9ebbedb826920e7473c3ad981f08d91396ba0d8e22ecda87bd70a3b6
and found neither a proof nor a counterexample. It read no candidate. Its
residual projector acts as the identity on the rational degree-zero Chow group;
nilpotence/vanishing was not derived from homological triviality. Its separate
positive-irregularity route did not kill the fiberwise zero-cycle images.
These are gaps in that attempt, not diagnosed errors in an unseen candidate.
All three unsuccessful strict outcomes remain unchanged.

REMAINING_GATES retains all37 frozen rows and adds three explicit third-attempt
gates. Local marked-output/obstruction packages may be closed at their exact
scope without admitting the full degree, Albanese, low-K-squared nonvanishing,
or conditional motivic consequences. The q=0 qualifier for pure-Tate, power
and Hilbert consequences remains distinct from the pg=0 surface-motive branch.

## Current application wording and remaining root review

The frozen137 amendments and226 additions affect363 rows,63 not printed.
Simulated application against the unchanged master gives9676 rows. There are
no empty reasons and no exact reason used more than three times; the maximum
is{r['frozen_simulated_max_exact_reason_reuse']}. That mechanical test is not
enough: the19 draft reasons mainly distinguished statements by a body hash and
called every item an auxiliary. MASTER_REASON_APPLICATION_PROPOSALS gives a
statement-naming current reason for each mutation row while preserving each
old reason verbatim. It does not alter the master. No hash-only uniqueness
is accepted as a substantive explanation.

FORMAL_STATUS_REFRESH gives {r['formal_stale_status_refreshes']} exact current refinements: the
incidence scalar lemma's downstream family/rational-lattice extensions are
already separately proved at their own hypotheses; O'Grady, Moonen–Yin and
Voisin source gates have exact opened receipts. The Hilbert-K3 result uses the
independent NOY correspondence-level proof, while the general2015 Section5
universal-cycle route remains qualified by the author's correction. No
literature theorem is attributed to the project merely because a different
proof is supplied. The separate parity-criterion refinement replaces the
ambiguous reductive-super wording with the actual projective-injective mixed
tensor construction and external algebraic-parity cancellation; it does not
assert reductivity or exact invariants for arbitrary supermodules.

ROOT_REVIEW_QUEUE records the parent's reported bounded core-field readings
and the remaining per-occurrence/application judgments. It does not claim
that repeated original_record_json fields were all reread. At this snapshot,
the139 index and72 transfer decisions are assigned to a separate read-only
worker review; no completed all-row receipt was supplied to this generator
unless retained among its extra receipts. All190 known-input core fields
have now been reported read by root. The latest17-environment,
method/known-input/reason/version additions need explicit root review. The
frozen50 canonical statements,30 leaf clauses,51 IDEA,184 result,62 backlink,
16 correction and122 formal core judgments (including19 candidate rows) have recorded reads,
subject to the refreshed fields and final candidate decision. The137+226
mutation proposal and125 proposed old-evidence imports still require an
explicit application decision.

The canonical universal K3/all-motive and arbitrary-pair/effective-Chow
questions remain open boundaries. The empty relation heading, cancelled
pullback, deleted symbol and unfinished manuscript expression remain
documentary limits. New saturation/specialization proofs do not erase those
limits or the actual-input premise. No Chapter4 drafting is part of this delta.
'''

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--family-method-receipt',default='')
    parser.add_argument('--extra-receipt',action='append',default=[])
    parser.add_argument('--validate-only',action='store_true')
    write_packet(parser.parse_args())

