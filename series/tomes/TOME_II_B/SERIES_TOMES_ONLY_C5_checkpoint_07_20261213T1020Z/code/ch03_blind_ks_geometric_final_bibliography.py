#!/usr/bin/env python3
"""Apply the parent's final bibliography and findings requests; no build."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
R=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
b=R/'TOME_references.bib';before=b.read_bytes();s=before.decode()
entries=r'''@misc{CH03-Guletskii2025Bloch,
 author={Guletskii, Vladimir},
 title={The Bloch conjecture},
 year={2025},
 eprint={2512.12451v1}, archivePrefix={arXiv},
 url={https://arxiv.org/abs/2512.12451v1},
 note={verified: Bounded opening of the author preprint: pages 9--10 and 12--18, with an independent opening of pages 8--15 and 22--24. The cited Case 1 is on p.15, with its construction on pp.12--14. These bounded readings do not endorse the entire proposed proof.}
}

@misc{CH03-GorchinskiyGuletskii2010,
 author={Gorchinskiy, Sergey and Guletskii, Vladimir},
 title={Transcendence degree of zero-cycles and the structure of Chow motives},
 year={2010},
 eprint={1009.1434v2}, archivePrefix={arXiv},
 url={https://arxiv.org/abs/1009.1434v2},
 note={verified: Author preprint pp.2 and 7--10 opened in full, including Theorem 7 and its implication (iv) to (i). The published version is Central European Journal of Mathematics 10(2) (2012), 559--568, DOI 10.2478/s11533-011-0130-z; its Theorem 3.6 on p.564 and proof on p.565 were verified separately. Preprint locators are used where that version is cited.}
}
'''
for k in ['CH03-Guletskii2025Bloch','CH03-GorchinskiyGuletskii2010']:
 assert '{'+k+',' not in s
b.write_text(s+'\n'+entries)
p=R/'chapters/00_ch03_new_findings.tex';fb=p.read_bytes();f=fb.decode()
addition=r'''
\paragraph{An inverse-Lefschetz construction of the surface input.}
An actual abelian correspondence and the surface-cover trace condition
are equivalent for the transcendental cohomology of every projective
complex K3 surface. Hyperplane cuts and an algebraic Lefschetz inverse
give both directions with exact codimension and normalization
(Proposition~\ref{prop:ch03-ks-geometric-cover},
proof on p.~\pageref{proof:ch03-ks-geometric-cover}).

\paragraph{Global algebraic specialization of the complete Clifford class.}
Under the stated very-general input hypothesis, a connected finite
level/spin cover, a fixed full-module tensor, and proper relative
Hilbert schemes produce actual cycles at every fiber. The Baire argument
retains the complete class and its specialization multiplicities;
source projectors then isolate every prescribed transcendental target
(Theorem~\ref{thm:ch03-ks-geometric-hilbert-baire}, proof on
p.~\pageref{proof:ch03-ks-geometric-hilbert-baire};
Corollary~\ref{cor:ch03-ks-geometric-every-prescribed-target}, proof on
p.~\pageref{proof:ch03-ks-geometric-every-prescribed-target}).
'''
assert 'An inverse-Lefschetz construction of the surface input.' not in f
p.write_text(f+addition)
receipt={'created_utc':datetime.now(timezone.utc).isoformat(),'authorization':'Parent final requests for two verified bibliography entries and at most two short findings entries','bibliography_before_sha256':sha(before),'bibliography_after_sha256':sha(b.read_bytes()),'new_findings_before_sha256':sha(fb),'new_findings_after_sha256':sha(p.read_bytes()),'source_openings':'Bibliography facts supplied by parent; no independent opening claimed by the integrating worker','new_findings_count':2,'production_fragment_unchanged':True,'build_run':False}
(R/'records/CH03_BLIND_KS_GEOMETRIC_FINAL_BIBLIOGRAPHY.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Added two requested bibliography entries and two distinct-method findings entries. No build.')
