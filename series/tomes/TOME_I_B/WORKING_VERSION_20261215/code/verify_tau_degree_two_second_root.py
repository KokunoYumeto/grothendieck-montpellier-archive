from pathlib import Path
import datetime, difflib, hashlib, json, re, subprocess

ROOT = Path('/workspace/scratch/318630248380')
REC = ROOT / 'SERIES_BOOK_I/TOME_I_B/records'
PACK = REC / 'independent/TAU_DEGREE_TWO_SECOND_REVIEW'
def binding(path):
    b = path.read_bytes()
    return {'path': str(path), 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}

started = datetime.datetime.now(datetime.timezone.utc).isoformat()
manifest = json.loads((PACK / 'MANIFEST.json').read_text())
checked = []
for item in manifest['files']:
    actual = binding(Path(item['path']))
    assert actual == item, (item, actual)
    checked.append(actual)
seal = json.loads((PACK / 'FINAL.seal.json').read_text())
for key in ['initial', 'final', 'actual_diff', 'manifest']:
    assert binding(Path(seal[key]['path'])) == seal[key], key

initial = (PACK / 'INITIAL.md').read_text().splitlines(keepends=True)
final = (PACK / 'FINAL.md').read_text().splitlines(keepends=True)
delta = (PACK / 'INITIAL_TO_FINAL.diff').read_text()
regenerated = ''.join(difflib.unified_diff(initial, final, fromfile='INITIAL.md', tofile='FINAL.md'))
assert delta == regenerated, 'real unified diff differs from independently regenerated diff'
# Apply the displayed unified diff independently of the producing script.
out = []
cursor = 0
lines = delta.splitlines(keepends=True)
i = 2
hunks = 0
while i < len(lines):
    m = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', lines[i])
    assert m, lines[i]
    old_start = int(m.group(1)) - 1
    out.extend(initial[cursor:old_start])
    cursor = old_start
    i += 1
    hunks += 1
    while i < len(lines) and not lines[i].startswith('@@ '):
        line = lines[i]
        prefix, body = line[0], line[1:]
        if prefix == ' ':
            assert initial[cursor] == body
            out.append(body)
            cursor += 1
        elif prefix == '-':
            assert initial[cursor] == body
            cursor += 1
        elif prefix == '+':
            out.append(body)
        else:
            raise AssertionError(line)
        i += 1
out.extend(initial[cursor:])
assert out == final, 'applying actual diff did not reconstruct FINAL'

js = "const p=require(process.argv[1]);process.stdout.write(JSON.stringify(p.runOwnQuadraticChecks()));"
replay = subprocess.run(['node', '-e', js, str(PACK / 'checks_from_definitions.js')], check=True, text=True, capture_output=True)
observed = json.loads(replay.stdout)
expected = json.loads((PACK / 'CHECKS_OUTPUT.json').read_text())
assert observed == expected, 'exact Node replay changed'

target = ROOT / 'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/papers/paper_09/VOL_III_C_PICARD_papers_09.tex'
target_binding = binding(target)
assert target_binding['sha256'] == '6f7f53825a8552777a83696be532afedf2312ec130f9febd278039d8fdd247fe'
source = target.read_text()
question = re.search(r'\\begin\{question\}\s*\\label\{ques-p09-degree\}.*?\\end\{question\}', source, re.S)
if question is None:
    label_at = source.index('\\label{ques-p09-degree}')
    start = source.rfind('\\begin{', 0, label_at)
    env = re.match(r'\\begin\{([^}]+)\}', source[start:]).group(1)
    end = source.index('\\end{' + env + '}', label_at) + len('\\end{' + env + '}')
    question_text = source[start:end]
else:
    question_text = question.group()
question_hash = hashlib.sha256(question_text.encode()).hexdigest()
assert question_hash == 'e20de7af0a0f16d8ccc3e3978253e13db75331e0d4ec9ce982340d58a849989e', question_hash

receipt = {
    'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
    'effort': 'non exposé ; aucune inférence',
    'root_started_at_utc': started,
    'root_verified_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'result': 'PASS',
    'manifest_file_bindings_verified': checked,
    'manifest': binding(PACK / 'MANIFEST.json'),
    'final_seal': binding(PACK / 'FINAL.seal.json'),
    'diff': {'independently_regenerated_equal': True, 'actual_diff_applied_exactly': True, 'hunks': hunks},
    'code': {'node_version': subprocess.check_output(['node', '--version'], text=True).strip(), 'all_assertions_passed': observed['all_assertions_passed'], 'output_structurally_identical': True, 'finite_checks_are_not_uniform_proof': True, 'jet_points': observed['jet_points_checked'], 'incidence_dimensions': observed['incidence_dimensions']},
    'original_target': target_binding,
    'question_environment_sha256': question_hash,
    'historical_statement_only_packet': {'restored': False, 'new_hash_not_fabricated': True, 'original_scope_compared_from_restored_target': True},
    'central_mutation': False,
    'scope': 'Mechanical verification receipt; mathematical comparison and human-provenance decision are separate records.'
}
dest = REC / 'TAU_DEGREE_TWO_ROOT_SECOND_REVIEW_VERIFICATION_01.json'
dest.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'receipt': binding(dest), 'result': receipt['result'], 'manifest_files': len(checked), 'diff_hunks': hunks, 'replay_identical': True, 'verified_at_utc': receipt['root_verified_at_utc']}, ensure_ascii=False))
