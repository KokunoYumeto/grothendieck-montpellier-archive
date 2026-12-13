from c2_31 import *
import shutil
outdir=B/'code/record_programs'
programs=[]
for p in sorted((B/'records').glob('C2_*/**/*')):
 if not p.is_file() or p.is_symlink() or p.suffix.lower()not in ('.py','.sh','.js','.mjs','.sage','.gp','.r','.pl'):continue
 q=outdir/p.relative_to(B/'records')
 q.parent.mkdir(exist_ok=True,parents=True)
 shutil.copyfile(p,q)
 programs.append(dict(original=p.relative_to(B),mirror=q.relative_to(B),sha256=digest(p)))
write(outdir/'INDEX.tsv',programs)
(outdir/'README.md').write_text('Programs of the continuation are mirrored by directory. Run from the locations named in the original column of INDEX.tsv, following the notes in those directories. Relative source paths refer to the working tree described in BUILD.md.\n')
print(len(programs))
