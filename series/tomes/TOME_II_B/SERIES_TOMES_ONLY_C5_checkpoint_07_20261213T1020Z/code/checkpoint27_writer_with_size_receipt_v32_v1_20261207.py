"""Run the unchanged v32 writer under its reviewed 192 MiB external gate.
Only the exact pre-ZIP size rejection gains a bounded integer receipt.
"""
from pathlib import Path
import hashlib,json,resource,runpy,sys

R=Path(__file__).resolve().parents[1]
TARGET=R/'code/checkpoint27_lossless_reuse_writer_v32_20261207.py'
EXPECTED='41f6b90d81f199b7a397e7b3c512e5e91232fd5b17252a96a9ed079ac5873308'
MESSAGE='Frozen size plan exceeds 512 MiB minus 1 MiB; no ZIP started. An explicit lossless audit-bundle plan is required.'
assert R.name=='TOME_II_B'
assert resource.getrlimit(resource.RLIMIT_AS)==(192*1048576,192*1048576)
assert hashlib.sha256(TARGET.read_bytes()).hexdigest()==EXPECTED
sys.argv=[str(TARGET)]+sys.argv[1:]
try:
 runpy.run_path(str(TARGET),run_name='__main__')
except Exception as error:
 if str(error)==MESSAGE:
  tb=error.__traceback__
  while tb is not None:
   frame=tb.tb_frame
   if Path(frame.f_code.co_filename).resolve()==TARGET.resolve() and frame.f_code.co_name=='main':
    values=frame.f_locals
    predicted=values.get('predicted')
    limit=frame.f_globals.get('LIMIT')
    archive=values.get('archive')
    if type(predicted) is int and type(limit) is int and isinstance(archive,Path):
     print(json.dumps({'phase':'exact rejected frozen size plan',
                       'predicted_archive_bytes':predicted,
                       'required_maximum_bytes':limit,
                       'excess_bytes':predicted-limit,
                       'archive_exists_at_failure':archive.exists(),
                       'writer_sha256':EXPECTED,
                       'exception_preserved':True}),flush=True)
     break
   tb=tb.tb_next
 raise
