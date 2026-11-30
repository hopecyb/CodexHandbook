"""Offline, deliberately narrow exercise. No API, translator or HTML build."""
import argparse
import hashlib
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCALES = ("en", "ja")


def revision(source):
    # Normalize OS newlines to LF for the downloadable cross-platform fixture.
    return hashlib.sha1(source.encode("utf-8")).hexdigest()[:7]


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, content):
    path.write_text(content, encoding="utf-8")


def split(page):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", page, re.S)
    if not m:
        raise ValueError("Missing frontmatter")
    fields = dict(line.split(": ", 1) for line in m[1].splitlines())
    for field in ("locale", "translation_status", "source_revision", "reviewed_at"):
        if field not in fields:
            raise ValueError(f"Missing {field}")
    return fields, m[2]


def save(path, fields, body):
    meta = "\n".join(f"{key}: {value}" for key, value in fields.items())
    write(path, f"---\n{meta}\n---\n{body}")


def markers(body):
    # This lesson has a numbered editing step and a single public download.
    step = re.findall(r"^2\. .*?`([\w./-]+\.js)`", body, re.M)
    links = re.findall(r"\[[^\]]+\]\(([^)\s]+)\)", body)
    return step, links


def findings(work, src, body):
    expected, wanted = markers(src)
    actual, links = markers(body)
    if len(expected) != 1 or len(wanted) != 1 or not re.fullmatch(r"/downloads/[\w.-]+", wanted[0]):
        raise ValueError("Source must have exactly one edit target and one shared download")
    if not (work / "public" / wanted[0].lstrip("/")).is_file():
        raise ValueError(f"Source download is absent: {wanted[0]}")
    problems = []
    if actual != expected:
        problems.append(f"EDIT_TARGET {actual} -> {expected}")
    if links != wanted:
        problems.append(f"DOWNLOAD {links} -> {wanted}")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, default=Path("work"))
    cmd = parser.add_subparsers(dest="command", required=True)
    for action in ("init", "mark-stale", "check"):
        cmd.add_parser(action)
    review = cmd.add_parser("review")
    review.add_argument("locale", choices=LOCALES)
    review.add_argument("--date", type=date.fromisoformat, required=True)
    args = parser.parse_args(argv)
    work = args.work
    if args.command == "init":
        if work.exists():
            raise ValueError(f"Directory already exists; keep prior work: {work}")
        work.mkdir()
        downloads = work / "public/downloads"
        downloads.mkdir(parents=True)
        shutil.copyfile(ROOT / "input/cart-check-v2.txt", downloads / "cart-check-v2.txt")
        for name in ("zh", *LOCALES):
            shutil.copyfile(ROOT / f"input/{name}.md.txt", work / f"{name}.md")
        print("Created work copy; original templates kept.")
        return 0

    src = read(work / "zh.md")
    current = revision(src)
    issues = 0
    for locale in (LOCALES if args.command != "review" else (args.locale,)):
        path = work / f"{locale}.md"
        fields, body = split(read(path))
        if fields["locale"] != locale:
            raise ValueError(f"Locale mismatch in {path}")
        status = fields["translation_status"]
        old = fields["source_revision"]
        if args.command == "mark-stale":
            if old != current:
                fields["translation_status"] = "stale"
                save(path, fields, body)
            print(f'{locale} {fields["translation_status"]} (revision kept: {old})')
            continue
        problems = findings(work, src, body)
        if args.command == "review":
            if problems:
                print(f"{locale} review withheld: {'; '.join(problems)}")
                return 1
            fields.update(translation_status="reviewed", source_revision=current,
                          reviewed_at=args.date.isoformat())
            save(path, fields, body)
            print(f"{locale} reviewed at {fields['reviewed_at']} for {current}")
            continue
        if status != "reviewed" or old != current:
            problems.append(f"REVIEW {status}@{old}; need reviewed@{current}")
        try:
            date.fromisoformat(fields["reviewed_at"])
        except ValueError:
            problems.append("REVIEW invalid reviewed_at")
        print(f"{locale}: {'; '.join(problems) if problems else 'OK'}")
        issues += len(problems)
    return int(issues != 0)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        sys.exit(2)
