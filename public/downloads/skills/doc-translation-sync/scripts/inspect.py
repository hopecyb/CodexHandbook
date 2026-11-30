"""Compare a restricted Markdown fixture; report drift without rewriting."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

import re
from collections import Counter


def parts(text):
    # Fenced blocks must occupy separate lines. Nested Markdown is not supported.
    lines = text.splitlines()
    prose, code, block = [], [], []
    marker = None
    for line in lines:
        fence = re.fullmatch(r'\s*(`{3,}|~{3,})(.*)', line)
        if fence and marker is None:
            marker = fence.group(1)
            block = [line.strip()]
        elif marker and fence and fence.group(1)[0] == marker[0] and len(fence.group(1)) >= len(marker) and not fence.group(2).strip():
            block.append(line.strip())
            code.append('\n'.join(block))
            marker = None
            prose.append('')
        elif marker:
            block.append(line)
        else:
            prose.append(line)
    if marker:
        raise ValueError('unclosed code fence')
    prose = '\n'.join(prose)
    paragraphs = [b for b in re.split(r'\n\s*\n', prose.strip()) if b.strip() and not b.lstrip().startswith('#')]
    links = sorted(Counter(re.findall(r'!?\[[^\]]*\]\(([^)\s]+)\)', prose)).items())
    return len(paragraphs), links, code


def inspect(data):
    findings, seen = [], set()
    for pair in data['pairs']:
        identity = pair['id']
        if identity in seen:
            raise ValueError('duplicate pair id')
        seen.add(identity)
        source, target = pair['source'], pair['translation']
        left, right = parts(source), parts(target)
        for index, rule in enumerate(('paragraph-count', 'link-targets', 'code-blocks')):
            if left[index] != right[index]:
                findings.append({'pair': identity, 'rule': rule, 'source': left[index], 'translation': right[index]})
        for term, expected in data['glossary'].items():
            if term in source and expected not in target:
                findings.append({'pair': identity, 'rule': 'term-missing', 'term': term, 'expected': expected})
    return {'status': 'drift' if findings else 'aligned-structure', 'findings': findings,
            'boundary': '仅比较约定 Markdown 子集；结构一致不代表译文正确。', 'rewritten': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT / 'fixtures/positive.json')
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8'))
        result = inspect(data)
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
