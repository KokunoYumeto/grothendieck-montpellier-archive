"""Relocatable launcher that prepares and delegates to the task-owned runtime."""
import subprocess
import sys
from setup_tex_runtime import setup

if __name__ == "__main__":
    fmt = setup()
    raise SystemExit(subprocess.run(
        [sys.executable, str(fmt.parent / "run_tex.py"), *sys.argv[1:]]
    ).returncode)
