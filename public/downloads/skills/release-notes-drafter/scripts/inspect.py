"""Draft release notes from supplied records without publication."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]



def inspect(data):
    groups = {'user': [], 'internal': [], 'unconfirmed': []}
    seen = set()
    for entry in data['entries']:
        identity = entry['id']
        if not isinstance(identity, str) or not identity or identity in seen:
            raise ValueError('duplicate or empty record id')
        seen.add(identity)
        visibility = entry['visibility']
        if visibility not in ('user', 'internal', 'unknown'):
            raise ValueError('invalid visibility')
        if entry['type'] not in ('added', 'fixed', 'changed'):
            raise ValueError('invalid change type')
        if not isinstance(entry['summary'], str) or not entry['summary'].strip():
            raise ValueError('empty summary')
        group = 'unconfirmed' if visibility == 'unknown' else visibility
        groups[group].append({'source': identity, 'type': entry['type'], 'summary': entry['summary']})
    return {'release': data['release'], 'groups': groups,
            'status': 'draft-not-published',
            'boundary': '原样保留输入摘要，不推断收益、上线状态或兼容性；仍需人工事实复核。'}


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
