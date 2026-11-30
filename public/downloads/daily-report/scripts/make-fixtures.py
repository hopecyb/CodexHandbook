#!/usr/bin/env python3
"""Generate synthetic snapshots only; never invoke git or query a remote service."""
import argparse
import copy
import json
from pathlib import Path


def build():
    return {
        "schema_version": 1,
        "repository": "sample-lantern",
        "window": {"start": "2026-11-29T09:00:00+08:00", "end": "2026-11-30T09:00:00+08:00"},
        "commits": [
            {"id": "a100001", "timestamp": "2026-11-29T09:00:00+08:00", "subject": "增加任务筛选"},
            {"id": "a100002", "timestamp": "2026-11-30T00:30:00+08:00", "subject": "补充边界测试"},
            {"id": "a100003", "timestamp": "2026-11-29T08:59:59+08:00", "subject": "窗口前的提交"},
            {"id": "a100004", "timestamp": "2026-11-30T09:00:00+08:00", "subject": "留给下一期的提交"}
        ],
        "ci": [
            {"id": "ci-101", "timestamp": "2026-11-29T10:00:00+08:00", "workflow": "unit", "status": "success"},
            {"id": "ci-102", "timestamp": "2026-11-30T01:00:00+08:00", "workflow": "lint", "status": "failure"},
            {"id": "ci-100", "timestamp": "2026-11-29T08:00:00+08:00", "workflow": "unit", "status": "success"}
        ],
        "prs": [
            {"id": 21, "title": "任务筛选", "state": "open", "draft": False},
            {"id": 22, "title": "边界测试", "state": "open", "draft": True},
            {"id": 20, "title": "旧版清理", "state": "closed", "draft": False}
        ]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "starter")
    args = parser.parse_args()
    data = build()
    empty = copy.deepcopy(data)
    for key in ("commits", "ci", "prs"):
        empty[key] = []
    bad = copy.deepcopy(data)
    bad["commits"][0]["timestamp"] = "昨日九点�"
    for name, value in (("snapshot.json", data), ("failures/empty.json", empty), ("failures/bad-timestamp.json", bad)):
        target = args.output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("fixtures: 3 written")


if __name__ == "__main__":
    main()
