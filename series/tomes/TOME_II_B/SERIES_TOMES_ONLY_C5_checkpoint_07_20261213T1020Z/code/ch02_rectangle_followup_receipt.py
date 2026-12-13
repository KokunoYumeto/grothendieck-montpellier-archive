#!/usr/bin/env python3
"""Pin the three primary versions used in the rectangle follow-up.

Original PDFs are fetched only with --fetch and remain outside TOME_II_B.
The recorded reading scopes are a historical human/model audit receipt;
running this program validates hashes, not mathematical proof correctness.
"""
import argparse
import csv
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


SOURCES = [
    {
        'id': 'CH02-RECT-GGP2004',
        'bib_key': 'BCE-GreenGriffithsParanjape2004',
        'citation': 'Green, M., Griffiths, P. A., & Paranjape, K. H. (2004). Cycles over fields of transcendence degree 1. Michigan Mathematical Journal, 52(1), 181–187. https://doi.org/10.1307/mmj/1080837742',
        'url': 'https://publications.ias.edu/sites/default/files/cyclesoverfields.pdf',
        'local_original': 'tmp_sources/green_griffiths_paranjape2004.pdf',
        'expected_sha256': '8807aa69cf8f4c0238f316ccdb04f859fac18ebb43a046efe073dac049205b41',
        'version': 'Published journal PDF, 7 pages, printed pp.181–187',
        'opened': 'Full published text pp.181–187; local text of pp.181–185 reread; rendered pp.182,183,184 inspected.',
        'exact_locator': 'Proposition 1 p.182; Lemma 3 p.183; graph construction and Proposition 5 p.184; conclusion of Proposition 1 at opening p.185. Theorem 2 p.183 and its proof pp.185–186 were also read but are not the application input.',
        'known_input': 'Nontorsion zero-cycle in the Albanese kernel of Sym^2(C) over the algebraic closure of F(C), for a genus >=2 curve C over a number field F.',
        'local_application': 'The separately written genus-two Abel-map/localization argument transfers this nonzero class to a Jacobian surface; algebraically closed base-change injectivity then rules out universal abelian point additivity in characteristic zero and positive transcendence degree.',
        'limitations': 'No explicit formula for the nonzero Chow class is claimed. No all-variety converse over Qbar is supplied. The general-surface Theorem 2 and its deeper l-adic specialization proof are not needed.',
        'source_precision': 'The printed Theorem 2 has p_g(S) != 0; OCR loses the slash. In the Lemma 3 application, work first over overline{F(C)} so a witness descends to a finite extension; norm gives a fixed multiple. Do not infer this descent for arbitrary complex coefficients without the separate algebraically closed base-change injectivity lemma.',
    },
    {
        'id': 'CH02-RECT-KAHN-SUJATHA2016',
        'bib_key': 'BCE-KahnSujatha2016',
        'citation': 'Kahn, B., & Sujatha, R. (2016). Birational motives, I: Pure birational motives. Annals of K-Theory, 1(4), 379–440. https://doi.org/10.2140/akt.2016.1.379',
        'url': 'https://msp.org/akt/2016/1-4/akt-v1-n4-p02-p.pdf',
        'local_original': 'tmp_sources/kahn_sujatha2016_birational_motives.pdf',
        'expected_sha256': '8933ce06ccc8a2b8d5e49d5a6374dc1418262e8eb1061dd7033468dd40020f0f',
        'version': 'Published journal PDF',
        'opened': 'Introduction; Proposition 3.1.1 statement p.398 and adjacent pp.397–398; relevant section 8 pp.427–432 text; p.431 rendered and inspected. Lemma 8.2.3, Theorem 8.2.4 and Remarks 8.2.5 reread from local text.',
        'exact_locator': 'Proposition 8.2.1 pp.429–430; Lemma 8.2.3 and Theorem 8.2.4 p.431; Remarks 8.2.5 p.432.',
        'known_input': 'Rational equivalence of curve-generated pure birational motives with locally abelian schemes; inclusion composed with quasi-inverse is a right adjoint to Albanese, with the authors covariant motive convention.',
        'local_application': 'Checks and rejects the attempted reversal of the adjunction needed to control correspondences from Jacobians into arbitrary varieties.',
        'limitations': 'Does not identify arbitrary Albanese kernels with square equivalence. Does not make fixed-field CH_0 points a faithful functor. The right adjoint is explicitly not tensor.',
        'source_precision': 'The local proof of 8.2.4(b) repeats <=1 for M and curves X,Y. The announced adjunction is recovered by allowing arbitrary X and curve Y, exactly the scope of Lemma 8.2.3; its direction is unchanged.',
    },
    {
        'id': 'CH02-RECT-KAHN2021',
        'bib_key': 'BCE-Kahn2021AlbaneseKernels',
        'citation': 'Kahn, B. (2021). Albanese kernels and Griffiths groups. Tunisian Journal of Mathematics, 3(3), 589–656. https://doi.org/10.2140/tunis.2021.3.589. Appendix by Yves André.',
        'url': 'https://webusers.imj-prg.fr/~bruno.kahn/preprints/surface-and-curvewithYves-Acc.pdf',
        'local_original': 'tmp_sources/kahn2020_albanese_kernels_accepted.pdf',
        'expected_sha256': '49e55e55d8e406490f5dee22c1c40e6db98c7f1ee708ab9d9212b001c2477bf3',
        'version': 'Accepted author PDF dated 25 July 2020; use author pagination. Published metadata verified separately at https://msp.org/tunis/2021/3-3/p07.xhtml.',
        'opened': 'Author pp.3–5 main results/warning; pp.29–32 Abel–Jacobi setup and Proposition 9.3 proof; pp.37–44 Lefschetz proof and Theorem 11.5; pp.45–52 motivated-abelian-type specialization, through Theorem 12.21 and proof; pp.53–58 Appendix A through Corollaries A.10/A.11 (and adjacent Appendix B opening); bibliography pp.67–68. Author p.5 rendered and inspected. Render files for pp.51–52 were created earlier but no additional visual audit of those two is claimed.',
        'exact_locator': 'Author p.5 correction to the earlier unproved map h_1(C)->t_2(S) vanishing; section 1.3 p.5 credit to Green–Griffiths–Paranjape Theorem 2; Lemma 11.10 and Remark 11.11 pp.41–43; Theorem 12.21 pp.51–52; Appendix A pp.53–58.',
        'known_input': 'The paper explicitly corrects an earlier unsupported motivic vanishing and supplies a refined relation of surface Albanese kernels over curve function fields to Griffiths groups.',
        'local_application': 'Scope control against a weight/realization shortcut; points to the shorter GGP input actually used for the characteristic-zero reduction.',
        'limitations': 'The deeper specialization theorems are not needed for the completed reduction. No recursive audit of André or Cadoret–Tamagawa originals is claimed. No mapping of author pages to uninspected published pages is invented.',
        'source_precision': 'Theorem 1 is stated in the category of abelian groups localized by groups of finite exponent; do not silently identify every such statement with a claim of integral surjectivity. The official published PDF endpoints returned HTML in local attempts; the accepted author PDF is the hashed proof version.',
    },
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    deliverable = Path(__file__).resolve().parents[1]
    parser.add_argument('--workspace-root', type=Path, default=deliverable.parent)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    for row in SOURCES:
        path = args.workspace_root / row['local_original']
        if not path.exists():
            if not args.fetch:
                raise FileNotFoundError(f'{path}; use --fetch to retrieve the pinned original outside the deliverable')
            path.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(['curl', '-L', '--fail', '--max-time', '60', '--silent',
                            '--show-error', '--user-agent', 'Mozilla/5.0',
                            '--output', str(path), row['url']], check=True)
        if not path.read_bytes().startswith(b'%PDF'):
            raise ValueError(f'Not a PDF: {path}')
        actual = sha(path)
        if actual != row['expected_sha256']:
            raise ValueError(f'Pinned version mismatch for {row["id"]}: {actual}')
        row['sha256'] = actual

    original = deliverable / 'records/derivations/ch02_rectangle_converse_before_new_audit.md'
    current = deliverable / 'records/derivations/ch02_rectangle_motivic_route_and_char0_reduction.md'
    controls = deliverable / 'records/CH02_RECTANGLE_CHAR0_CONTROLS.json'
    assert sha(original) == '0d127784773b6c1b97678b81b81e02187ed0252e2aa8648358db898d148b10ed'
    result = {
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'worker': '/root/proof_structure',
        'phase': 'Post-comparison exposed continuation; not a blind proof',
        'original_before_new_audit_derivation_sha256': sha(original),
        'followup_derivation_sha256': sha(current),
        'exact_controls_sha256': sha(controls),
        'supplied_latex_check': 'No filename matching Paranjape, 0211270, transcendence.degree, or cycles.over.fields in source/latex_sources; downloaded primary publication used.',
        'sources': SOURCES,
        'prior_primary_dependency': {
            'receipt': 'records/CH02_DIAGONAL_PRIMARY_RECEIPT.json',
            'closure': 'records/CH02_DIAGONAL_PRIMARY_CLOSURE.md',
            'exact_scope': 'Injectivity, not surjectivity, of Chow base change between algebraically closed fields; finite-extension norm gives an annihilating degree, not a finite kernel.',
        },
        'failed_alternate_download': {
            'url': 'https://projecteuclid.org/journals/michigan-mathematical-journal/volume-52/issue-1/Cycles-over-fields-of-transcendence-degree-1/10.1307/mmj/1080837742.pdf',
            'result': 'Local response was HTML, not a PDF, and was not used as a version receipt.',
        },
        'mathematical_status': 'Characteristic-zero positive-transcendence-degree premise ruled out by the saved application. Conditional converse over Qbar and the general positive-characteristic conditional are not proved here.',
    }
    out = deliverable / 'records/CH02_RECTANGLE_FOLLOWUP_PRIMARY_RECEIPTS.json'
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')

    literature = deliverable / 'records/CH02_RECTANGLE_FOLLOWUP_LITERATURE_PROPOSED.tsv'
    fields = ['id', 'bib_key', 'citation', 'exact_locator', 'known_input',
              'local_application', 'limitations', 'source_precision', 'url', 'sha256']
    with literature.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter='\t', extrasaction='ignore')
        writer.writeheader()
        writer.writerows(SOURCES)
    print(json.dumps({'receipt': str(out), 'literature_fragment': str(literature),
                      'followup_derivation_sha256': sha(current),
                      'source_count': len(SOURCES)}))


if __name__ == '__main__':
    main()
