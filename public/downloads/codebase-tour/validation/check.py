#!/usr/bin/env python3
"""Check fixed source hashes, citations and executable behavior; not a prose fact checker."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "starter/mini-service"


def hashes():
    return {str(p.relative_to(PROJECT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(PROJECT.rglob("*")) if p.is_file()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--map", type=Path, default=ROOT / "solution/map.md")
    args = parser.parse_args()
    expected = json.loads((ROOT / "validation/input-manifest.json").read_text())
    assert hashes() == expected, "source changed or extra files exist"
    assert len(expected) == 20, "expected exactly 20 project files"
    document = args.map.read_text()
    anchors = json.loads((ROOT / "validation/anchors.json").read_text())
    for anchor in anchors:
        location = f"{anchor['file']}:{anchor['line']}"
        source_line = (PROJECT / anchor["file"]).read_text().splitlines()[anchor["line"] - 1]
        assert anchor["snippet"] in source_line, "source anchor changed: " + location
        assert location in document and anchor["snippet"] in document, "map lacks required anchor: " + location
    citations = re.findall(r"((?:app|data|tests)/[\w/.-]+\.(?:py|json)):(\d+)", document)
    assert len(citations) >= 3
    for name, line in citations:
        source = (PROJECT / name).read_text().splitlines()
        assert 1 <= int(line) <= len(source), "citation out of range: " + name + ":" + line
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    request = '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}'
    result = subprocess.run([sys.executable, "-m", "app"], cwd=PROJECT, env=env, input=request, capture_output=True, text=True, timeout=10)
    assert result.returncode == 0 and result.stderr == "", result.stderr
    expected_response = {"status": 200, "headers": {"content-type": "application/json"}, "body": {"items": [{"id": "T01", "title": "检查灯塔"}, {"id": "T04", "title": "整理索引"}]}}
    assert json.loads(result.stdout) == expected_response, result.stdout
    tests = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], cwd=PROJECT, env=env, text=True, capture_output=True, timeout=30)
    assert tests.returncode == 0 and "Ran 8 tests" in tests.stderr and tests.stderr.rstrip().endswith("OK"), tests.stderr
    assert hashes() == expected, "source changed during tests"
    print(f"result: PASS (20 files; 3 anchors; {len(citations)} citations in range; 8 tests; source hashes unchanged)")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"result: FAIL: {error}", file=sys.stderr)
        sys.exit(1)
