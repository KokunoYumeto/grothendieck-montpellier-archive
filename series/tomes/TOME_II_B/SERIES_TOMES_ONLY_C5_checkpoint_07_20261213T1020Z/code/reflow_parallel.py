"""Rebuild two independent editions in parallel; settle aux changes before release."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import argparse, hashlib, json, os, re
from build import ROOT, run
from local_tex import tex_environment

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source_root', type=Path)
    args = ap.parse_args()
    source = args.source_root.resolve()
    assert (source / 'index/ENTRIES_TOME.tsv').is_file()
    report = ROOT / 'records/BUILD_REPORT.json'
    if report.exists():
        prior = report.read_text()
        with (ROOT / 'records/BUILD_REPORT_HISTORY.jsonl').open('a') as f:
            f.write(json.dumps({'recorded_at_utc': datetime.now(timezone.utc).isoformat(),
                'stage': 'before parallel prose reflow',
                'report_sha256': hashlib.sha256(prior.encode()).hexdigest(),
                'report': json.loads(prior)}) + '\n')
    env = tex_environment()
    env['TEXINPUTS'] = str(ROOT/'tools') + os.pathsep + str(source/'tools') + os.pathsep + env.get('TEXINPUTS', '')
    def edition(name):
        command = ['lualatex', '-interaction=nonstopmode', '-halt-on-error', name+'.tex']
        for pass_number in range(1, 4):
            before = (ROOT/(name+'.aux')).read_bytes()
            run(command, name+'_parallel_reflow_'+str(pass_number)+'.txt', env)
            if before == (ROOT/(name+'.aux')).read_bytes():
                break
        else:
            raise RuntimeError(name + ': auxiliary references did not settle')
        log = (ROOT/(name+'.log')).read_text(errors='replace')
        widths = [float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)', log)]
        heights = [float(x) for x in re.findall(r'Overfull \\vbox \(([\d.]+)pt too high\)', log)]
        return name, {'horizontal_overflows': widths,
            'horizontal_overflows_above_2pt': [x for x in widths if x > 2],
            'vertical_overflows': heights,
            'missing_characters': [s for s in log.splitlines() if 'Missing character:' in s],
            'unresolved_references': [s for s in log.splitlines() if 'undefined' in s.lower() and ('Reference' in s or 'Citation' in s)],
            'reflow_passes': pass_number, 'auxiliary_bytes_stable': True,
            'visual_review': 'pending separate rendered-page inspection'}
    with ThreadPoolExecutor(max_workers=2) as pool:
        result = dict(pool.map(edition, ['TOME', 'TOME_WITH_HIS_TEXT']))
    report.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
