#!/usr/bin/env python3
"""Independent fixed-fixture contract checks; never import the report implementation."""
import argparse
import copy
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--program", type=Path, default=ROOT / "scripts/generate-daily.py")
    parser.add_argument("--report", type=Path, default=ROOT / "solution/daily.md")
    args = parser.parse_args()
    program = args.program.resolve()
    tracked = sorted((ROOT / "starter").rglob("*.json"))
    before = {str(p.relative_to(ROOT)): digest(p) for p in tracked}
    manifest = json.loads((ROOT / "validation/input-manifest.json").read_text())
    assert before == manifest, "input hashes differ from manifest"
    source = json.loads((ROOT / "starter/snapshot.json").read_text())
    # Lexical comparison is independent here because the fixed fixture has one offset.
    lo, hi = source["window"]["start"], source["window"]["end"]
    assert [r["id"] for r in source["commits"] if lo <= r["timestamp"] < hi] == ["a100001", "a100002"]
    assert [r["id"] for r in source["ci"] if lo <= r["timestamp"] < hi] == ["ci-101", "ci-102"]
    assert [r["id"] for r in source["prs"] if r["state"] == "open"] == [21, 22]
    checks = 0

    def run(path, code=0):
        nonlocal checks
        result = subprocess.run([sys.executable, str(program), str(path)], capture_output=True, text=True, timeout=10)
        assert result.returncode == code, (path, result.returncode, result.stderr)
        if code:
            assert result.stdout == "" and result.stderr.startswith("ERROR "), (result.stdout, result.stderr)
        else:
            assert result.stderr == "", result.stderr
        checks += 1
        return result.stdout

    good = run(ROOT / "starter/snapshot.json")
    assert good == (ROOT / "solution/daily.md").read_text(), "reference mismatch"
    assert good == args.report.read_text(), "submitted report mismatch"
    assert "提交数：2" in good and "运行数：2；成功：1；失败：1；待定：0" in good and "开放数：2" in good
    assert "a100003" not in good and "a100004" not in good and "ci-100" not in good
    empty = run(ROOT / "starter/failures/empty.json")
    assert "提交数：0" in empty and "无 CI 记录，不推断测试通过" in empty
    assert empty == (ROOT / "solution/empty.md").read_text()
    run(ROOT / "starter/failures/bad-timestamp.json", 2)
    with tempfile.TemporaryDirectory() as temp:
        p = Path(temp)
        run(p / "missing.json", 1)
        for name, raw in (("invalid-json", b"{"), ("invalid-utf8", b"\xff")):
            target = p / name
            target.write_bytes(raw)
            run(target, 2)
        changes = [
            ("no-timezone", lambda d: d["commits"][0].update(timestamp="2026-11-29T09:00:00")),
            ("bad-date", lambda d: d["commits"][0].update(timestamp="2026-02-30T09:00:00+08:00")),
            ("bad-offset", lambda d: d["commits"][0].update(timestamp="2026-11-29T09:00:00+08:99")),
            ("duplicate-id", lambda d: d["commits"][1].update(id="a100001")),
            ("bad-ci", lambda d: d["ci"][0].update(status="green")),
            ("bad-draft", lambda d: d["prs"][0].update(draft="false")),
            ("missing-field", lambda d: d.pop("ci")),
            ("extra-field", lambda d: d.update(extra=1)),
            ("bad-window", lambda d: d["window"].update(end=d["window"]["start"])),
            ("bad-outside-row", lambda d: d["commits"][2].update(timestamp="乱码")),
        ]
        for name, change in changes:
            data = copy.deepcopy(source)
            change(data)
            target = p / (name + ".json")
            target.write_text(json.dumps(data))
            run(target, 2)
        data = copy.deepcopy(source)
        data["commits"][0]["timestamp"] = "2026-11-29T01:00:00Z"
        target = p / "utc.json"
        target.write_text(json.dumps(data))
        assert run(target) == good, "equivalent UTC boundary failed"
        data = copy.deepcopy(source)
        data["ci"][0]["status"] = "pending"
        target = p / "pending.json"
        target.write_text(json.dumps(data))
        assert "成功：0；失败：1；待定：1" in run(target)
        data = copy.deepcopy(source)
        data["commits"][0]["subject"] = "[合成](fake) | <tag>"
        target = p / "markdown.json"
        target.write_text(json.dumps(data))
        assert r"\[合成\]\(fake\) \| \<tag\>" in run(target)
        regenerated = subprocess.run([sys.executable, str(ROOT / "scripts/make-fixtures.py"), "--output", str(p / "regenerated")], capture_output=True, text=True, timeout=10)
        assert regenerated.returncode == 0 and regenerated.stdout == "fixtures: 3 written\n"
        for original in tracked:
            assert original.read_bytes() == (p / "regenerated" / original.relative_to(ROOT / "starter")).read_bytes()
    assert before == {str(p.relative_to(ROOT)): digest(p) for p in tracked}, "input changed"
    print(f"result: PASS ({checks} CLI cases; fixture regeneration; input hashes unchanged)")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"result: FAIL: {error}", file=sys.stderr)
        sys.exit(1)
