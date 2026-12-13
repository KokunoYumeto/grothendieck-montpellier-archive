"""Integrate the reviewed known incidence degrees and retain exact rerun evidence.

This program was written after the source comparison. It is not a first-freeze
derivation. It refuses to overwrite its dated integration receipt.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import shutil
import subprocess
import tempfile

R = Path(__file__).resolve().parents[1]
receipt = R / 'records/CH03_MORETTI_DEGREES_ROOT_INTEGRATION.json'
assert not receipt.exists(), 'Refusing to overwrite an integration event'
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

target = R / 'chapters/03_moretti_incidence.tex'
proposal = R / 'records/derivations/ch03_moretti_incidence_degrees_proposed.tex'
before = target.read_text()
addition = proposal.read_text()
assert 'known:ch03-incidence-degree-functional' not in before
proofs = list(re.finditer(r'\\begin\{proof\}.*?\\end\{proof\}', addition, re.S))
assert len(proofs) == 2
explanations = [r'''The normalization can be read from the ordered-point cover
$p:\operatorname{Bl}_{\Delta_S}(S^2)\to S^{[2]}$ and its first-point
evaluation $q$. If $E$ denotes the blowup exceptional divisor, then
$p^*\delta=E$ and $\rho_*E^2=-[\Delta_S]$. The three corresponding
pushforwards of $h^2,h\delta,\delta^2$ are respectively
$2d[S],0,-[S]$. These identities explain both the half-exceptional
convention and the absence of the mixed coefficient in the degree.''',
r'''In the Pell construction the surface class is $AF/w$; applying the
degree functional gives $\epsilon dxy/w$. The relation
$x^2-dy^2=1$ also gives $q(A)=2d$, $q(e)=-2$, and $(A,e)=0$.
For the square construction the same functional takes $D^2$ to
$2d-k^2=d$. When $d=1$, the universal family over the plane of
double-cover fibres is $S$ itself, so evaluation has degree one.''']
for m, explanation in reversed(list(zip(proofs, explanations))):
    addition = addition[:m.start()] + explanation + addition[m.end():]
history = R / 'records/HISTORY_CH03_MORETTI_BEFORE_EXPLICIT_DEGREES.tex'
assert not history.exists()
history.write_text(before)
target.write_text(before.rstrip() + '\n\n' + addition.rstrip() + '\n')

program = R / 'code/ch03_moretti_degree_controls.py'
original = json.loads((R/'records/CH03_MORETTI_DEGREES_EXACT_CONTROLS.json').read_text())
with tempfile.TemporaryDirectory(prefix='tome_moretti_degrees_') as td:
    temp = Path(td)
    (temp/'code').mkdir()
    (temp/'records').mkdir()
    shutil.copyfile(program, temp/'code'/program.name)
    subprocess.run(['python', str(temp/'code'/program.name)], check=True)
    rerun = json.loads((temp/'records/CH03_MORETTI_DEGREES_EXACT_CONTROLS.json').read_text())
assert original['checks'] == rerun['checks']
surface_original = json.loads((R/'records/CH03_FRESH_SURFACE_CONTROLS.json').read_text())
surface_path = R.parent/'tmp_sources/ch03_fresh_surface_root_rerun_20261205T1925.json'
surface_rerun = json.loads(surface_path.read_text())
surface_fields = ['positive_controls', 'negative_controls', 'nonrank_survivors']
assert all(surface_original[k] == surface_rerun[k] for k in surface_fields)
data = {
    'created_at_utc': datetime.now(timezone.utc).isoformat(),
    'actor': '/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
    'evidence_class': 'Exposed source comparison and unchanged exact program reruns; no new statement-only proof claimed',
    'proposal_sha256': sha(proposal), 'before_sha256': sha(history),
    'after_sha256': sha(target),
    'primary_opened': {
        'path_outside_deliverable': 'tmp_sources/ch03_moretti2610.17536v1_source/hyperelliptic-K3-MMP_12.tex',
        'sha256': sha(R.parent/'tmp_sources/ch03_moretti2610.17536v1_source/hyperelliptic-K3-MMP_12.tex'),
        'scope': 'Lines342–452: complete Lemma1.1 proof, Pell degree formula, flop boundary, square construction. Exact PDF locators supplied by proof_structure: Lemma1.1/(1.9)p7; §2.1/(2.1)pp7–8; §2.2p8.'},
    'editorial_decision': 'Both results are known. Replace duplicated proof environments by the short normalization mechanisms needed to use the formulas. Preserve w and the model restriction; no certification of the later coprime series.',
    'moretti_rerun': rerun, 'moretti_checks_identical': True,
    'surface_rerun': surface_rerun, 'surface_checks_identical': True,
    'surface_note_read_in_full': {
        'path': 'records/derivations/ch03_fresh_surface_negative_controls_and_correction.md',
        'sha256': sha(R/'records/derivations/ch03_fresh_surface_negative_controls_and_correction.md')},
    'chapter3_admitted': False,
}
receipt.write_text(json.dumps(data, indent=2)+'\n')
print(json.dumps({'receipt': str(receipt), 'moretti_sha256': sha(target),
                  'moretti_controls': [rerun['positive'], rerun['negative_controls']],
                  'surface_controls': [surface_rerun['positive_count'], surface_rerun['negative_count']]}))
