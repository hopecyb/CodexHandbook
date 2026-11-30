"""Plan against a supplied synthetic snapshot; never install dependencies."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

import re


def inspect(data):
    package = data['package']
    targets = data['targets']
    files = data['files']
    if not isinstance(files, dict) or not all(isinstance(v, str) for v in files.values()):
        raise ValueError('files must map paths to text')
    if not targets:
        raise ValueError('targets must not be empty')
    dependencies = dict(package.get('devDependencies', {}))
    dependencies.update(package.get('dependencies', {}))
    plans = []
    for name, target in sorted(targets.items()):
        if name not in dependencies:
            raise ValueError('unknown dependency: ' + name)
        current = dependencies[name]
        if not all(isinstance(v, str) and v for v in (name, current, target)):
            raise ValueError('dependency and version must be nonempty strings')
        # This is a literal text search, not an import graph or semver resolver.
        affected = sorted(p for p, text in files.items() if name in text)
        major = re.match(r'^[~^]?(\d+)\.', current)
        next_major = re.match(r'^(\d+)\.', target)
        risk = ('major-change' if major.group(1) != next_major.group(1) else 'same-major') if major and next_major else 'unknown-version'
        plans.append({'dependency': name, 'current': current, 'target': target,
                      'risk': risk, 'affected': affected,
                      'checks': ['人工核对目标版本迁移说明', '在隔离副本运行已有测试与构建，记录命令和退出码'],
                      'rollback': ['先保存 package.json 与锁文件的同一基线副本', '失败时成对恢复清单与锁文件；依赖环境按项目约定重建']})
    return {'scope': 'supplied-snapshot-only', 'plans': plans,
            'unknowns': ['未解析传递依赖、peer 依赖和运行环境', '未读取注册表或确认目标版本真实存在'],
            'executed_install': False}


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
