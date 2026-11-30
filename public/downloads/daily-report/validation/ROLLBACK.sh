#!/bin/sh
# Restore the two original case pages in an explicitly supplied independent copy.
set -eu
if [ "$#" -ne 1 ]; then
  printf '%s\n' 'usage: ROLLBACK.sh COPY_ROOT' >&2
  exit 2
fi
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python3 - "$HERE" "$1" <<'PY'
import hashlib
import sys
from pathlib import Path
here, root = map(Path, sys.argv[1:])
root = root.resolve()
# Do not restore in the live workspace; exercise rollback on another copy.
live = here.parents[4]
if root == live:
    raise SystemExit('rollback: pass an independent copy, not the live workspace')
expected = {
    'automate-a-daily-report.md': '5d08d237c4ef4d8d1b3f67d0d71e074fa4f1ba10645cccfcd2595394f327d858',
    'understand-a-codebase.md': 'f84aabf6de45d33a60f633ca29564c39736e08790376afb416080dbd1e865d3c',
}
for name, digest in expected.items():
    source = here / 'original' / name
    if hashlib.sha256(source.read_bytes()).hexdigest() != digest:
        raise SystemExit('rollback: original hash mismatch')
    target = root / 'src/content/docs/cases' / name
    if not target.is_file() or target.is_symlink():
        raise SystemExit('rollback: expected a regular copy of each page')
for name in expected:
    (root / 'src/content/docs/cases' / name).write_bytes((here / 'original' / name).read_bytes())
print('rollback: restored 2 original pages')
PY
