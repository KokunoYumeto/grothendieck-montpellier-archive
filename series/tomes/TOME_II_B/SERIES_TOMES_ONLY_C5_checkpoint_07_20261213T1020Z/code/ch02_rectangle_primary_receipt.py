#!/usr/bin/env python3
"""Rebuild the local provenance receipt; source originals stay outside TOME."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import urllib.request
import argparse

ROOT = Path('/workspace/scratch/5bf771930fc0')
HERE = Path(__file__).resolve().parent
SOURCES = [
    {
        'id': 'CH02-RECT-SAMUEL1960',
        'citation': "Samuel, P. (1960). Relations d'équivalence en géométrie algébrique. In J. A. Todd (Ed.), Proceedings of the International Congress of Mathematicians, 14–21 August 1958 (pp.470–487). Cambridge University Press.",
        'url': 'https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1958/ICM1958.ocr.pdf',
        'local_original': 'tmp_sources/samuel_icm1958_complete.pdf',
        'expected_sha256': '90f0cc69323c5deabdfe1293e93921b78d8de023d7bf7a3a912a2cc7a2d77ce2',
        'opened': 'Whole-volume title pages (PDF1–4); article p470; printed pp474–479 and485–487 text; printed pp485–486 rendered and inspected.',
        'exact_locators': '2.4 pp474–477; Prop9 pp476–477; Prop11 p479; 4.2 and Prop15 p485; Prop16 pp485–486; separate square/rational-equivalence discussion p486; 4.3 pp486–487.',
        'result_scope': 'Defines square equivalence and proves it is finer than abelian equivalence; abelian zero-cycle kernel is square-equivalent to zero; product stability. The general square=abelian question is posed historically, not solved there.',
        'boundary': 'Classical universal-domain framework; not a modern present-status/open-problem certification. Current fixed-field deductions are separately proved in the derivation.',
        'source_correction': 'Printed p486 single-curve rectangle has last sign minus; its degree-zero formula requires plus. Verified in rendering; not used as a proof premise.',
    },
    {
        'id': 'CH02-RECT-AKHTAR2005',
        'citation': 'Akhtar, R. (2005). Adequate equivalence relations and Pontryagin products. Journal of Pure and Applied Algebra,196(1),21–37. doi:10.1016/j.jpaa.2004.08.027.',
        'url': 'https://reza-akhtar.github.io/research/final/pont.pdf',
        'local_original': 'tmp_sources/akhtar_pontryagin_author.pdf',
        'expected_sha256': '88d1f26d710fc54e42963b713936af08bc2412b2b0384301bdffa83120b5f530',
        'opened': 'Author manuscript frontmatter/intro; Lem2.1, p6; Defs2.12–2.13 and Prop2.15, pp10–11; Th3.1 statement and displayed proof, pp11–14, via web PDF text.',
        'exact_locators': 'Lemma2.1 p6 (author pagination), Prop2.15 p11, Th3.1 pp11–14.',
        'result_scope': 'I/I^{*2}=A(k) and cubical-product formalism; general higher-power equality on abelian varieties has Beauville-conjecture hypothesis.',
        'boundary': 'Not a theorem identifying arbitrary-variety Albanese kernels with square equivalence; no full-paper proof audit.',
    },
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--derivation', type=Path,
                        default=HERE / 'ch02_rectangle_converse_before_new_audit.md')
    parser.add_argument('--output', type=Path,
                        default=HERE / 'CH02_RECTANGLE_PRIMARY_RECEIPTS.json')
    args = parser.parse_args()
    for row in SOURCES:
        path = ROOT / row['local_original']
        if not path.exists():
            with urllib.request.urlopen(row['url'], timeout=45) as response:
                data = response.read()
            if not data.startswith(b'%PDF'):
                raise ValueError(f"Not a PDF: {row['id']}")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != row['expected_sha256']:
            raise ValueError(f"Version mismatch: {row['id']}")
        row['sha256'] = digest
    result = {
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'worker': '/root/proof_structure',
        'phase': 'Before reading sibling new rectangle audit; canonical earlier exposure disclosed',
        'archive_freeze': 'Saved outside TOME under explicit root authorization',
        'sources': SOURCES,
        'web_only_additional_reading': [{
            'citation': 'Peláez, P. (2026). Some remarks on Chow correspondences. arXiv:2602.06185v1.',
            'url': 'https://arxiv.org/html/2602.06185v1',
            'opened': 'Introduction; Th4.3.1–4.3.2 and their short proofs (HTML lines293–310).',
            'scope': 'Only uses square-equivalence subset Albanese-kernel and the analogous H*H inclusion; supplies no converse equality in these opened passages.',
            'local_original': None,
            'sha256': None,
            'limitation': 'Web-local passage check, not an archived or full-paper proof audit.',
        }],
    }
    derivation = args.derivation
    result['before_audit_derivation_sha256'] = hashlib.sha256(derivation.read_bytes()).hexdigest()
    target = args.output
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'receipt': str(target), 'created_utc': result['created_utc'],
                      'derivation_sha256': result['before_audit_derivation_sha256']}, indent=2))


if __name__ == '__main__':
    main()
