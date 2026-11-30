#!/bin/sh
set -eu
# Only reverse the bundled patch in an explicitly supplied disposable copy.
if [ "$#" -ne 1 ]; then echo 'usage: ROLLBACK.sh DISPOSABLE_COPY' >&2; exit 2; fi
base=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
target=$(CDPATH= cd -- "$1" && pwd)
case "$target" in "$base"|"$base/starter"|"$base/solution"|"$base/proposed") echo 'use a disposable copy' >&2; exit 2;; esac
git -C "$target" apply --check -R "$base/validation/DIFF_FILE.patch"
git -C "$target" apply -R "$base/validation/DIFF_FILE.patch"
echo 'rollback: restored starter files'
