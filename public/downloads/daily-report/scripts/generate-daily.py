#!/usr/bin/env python3
"""Read a JSON snapshot and print Markdown; 0 success, 1 missing input, 2 invalid input."""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path


def timestamp(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})", value):
        raise ValueError("timestamp must be ISO 8601 with timezone")
    if value[-6:-5] in ("+", "-") and (int(value[-5:-3]) > 23 or int(value[-2:]) > 59):
        raise ValueError("invalid timezone offset")
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def text(value):
    if not isinstance(value, str) or not value.strip() or any(ord(c) < 32 or ord(c) == 127 for c in value):
        raise ValueError("expected nonempty single-line text")
    return value


def esc(value):
    return re.sub(r"([\\`*_{}\[\]()<>#+.!|])", r"\\\1", str(value))


def rows(data, name, fields):
    values = data[name]
    if not isinstance(values, list):
        raise ValueError(name + " must be an array")
    seen = set()
    for row in values:
        if not isinstance(row, dict) or set(row) != set(fields):
            raise ValueError(name + " has invalid fields")
        ident = row["id"]
        if name == "prs":
            if type(ident) is not int or ident <= 0:
                raise ValueError("PR id must be a positive integer")
        else:
            text(ident)
        if ident in seen:
            raise ValueError(name + " has duplicate id")
        seen.add(ident)
    return values


def render(data):
    if not isinstance(data, dict) or set(data) != {"schema_version", "repository", "window", "commits", "ci", "prs"}:
        raise ValueError("invalid top-level fields")
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        raise ValueError("unsupported schema_version")
    text(data["repository"])
    window = data["window"]
    if not isinstance(window, dict) or set(window) != {"start", "end"}:
        raise ValueError("invalid window")
    start, end = timestamp(window["start"]), timestamp(window["end"])
    if start >= end:
        raise ValueError("window start must precede end")
    commits = rows(data, "commits", ("id", "timestamp", "subject"))
    ci = rows(data, "ci", ("id", "timestamp", "workflow", "status"))
    prs = rows(data, "prs", ("id", "title", "state", "draft"))
    for row in commits:
        timestamp(row["timestamp"])
        text(row["subject"])
    for row in ci:
        timestamp(row["timestamp"])
        text(row["workflow"])
        if row["status"] not in ("success", "failure", "pending"):
            raise ValueError("unknown CI status")
    for row in prs:
        text(row["title"])
        if row["state"] not in ("open", "closed") or type(row["draft"]) is not bool:
            raise ValueError("invalid PR state or draft")
    selected_commits = sorted((r for r in commits if start <= timestamp(r["timestamp"]) < end), key=lambda r: (timestamp(r["timestamp"]), r["id"]))
    selected_ci = sorted((r for r in ci if start <= timestamp(r["timestamp"]) < end), key=lambda r: (timestamp(r["timestamp"]), r["id"]))
    opened = sorted((r for r in prs if r["state"] == "open"), key=lambda r: r["id"])
    lines = ["# 合成仓库日报", "", f"仓库：{esc(data['repository'])}", f"窗口：[{window['start']}, {window['end']})", "口径：提交与 CI 按窗口筛选；PR 为快照时的开放列表，不代表今日新增。", "", "## 变更", f"提交数：{len(selected_commits)}"]
    lines += [f"- {esc(r['id'])}：{esc(r['subject'])}" for r in selected_commits] or ["- 无变更记录。"]
    lines += ["", "## CI", f"运行数：{len(selected_ci)}；成功：{sum(r['status'] == 'success' for r in selected_ci)}；失败：{sum(r['status'] == 'failure' for r in selected_ci)}；待定：{sum(r['status'] == 'pending' for r in selected_ci)}"]
    lines += [f"- {esc(r['id'])} / {esc(r['workflow'])}：{r['status']}" for r in selected_ci] or ["- 无 CI 记录，不推断测试通过。"]
    lines += ["", "## 开放 PR", f"开放数：{len(opened)}"]
    lines += [f"- PR {r['id']}：{esc(r['title'])}（{'草稿' if r['draft'] else '待审'}）" for r in opened] or ["- 无开放 PR 记录。"]
    lines += ["", "## 待办"]
    failed = [r for r in selected_ci if r["status"] == "failure"]
    lines += [f"- 人工查看 {esc(r['id'])} 的日志；快照不含失败原因。" for r in failed] or ["- 无失败 CI 记录；仍需人工确认数据是否完整。"]
    lines += ["", "数据来源：离线合成快照；没有访问 Git、CI 服务或 PR 平台。"]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        raw = args.input.read_text(encoding="utf-8")
    except UnicodeError:
        print("ERROR format: input must be UTF-8", file=sys.stderr)
        return 2
    except OSError:
        print("ERROR input: cannot read snapshot", file=sys.stderr)
        return 1
    try:
        report = render(json.loads(raw))
    except (ValueError, KeyError, TypeError, OverflowError):
        print("ERROR format: invalid snapshot", file=sys.stderr)
        return 2
    sys.stdout.write(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
