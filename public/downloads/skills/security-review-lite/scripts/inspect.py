"""Read Python source using AST; never execute the inspected project."""
import argparse
import ast
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def inspect(project):
    if project.is_symlink() or not project.is_dir():
        raise ValueError('project must be a real directory')
    findings, checked = [], []
    project = project.resolve()
    root = project
    for path in sorted(project.rglob('*')):
        if path.is_symlink():
            raise ValueError('symlink rejected: ' + str(path.relative_to(root)))
        if not path.is_file() or path.suffix != '.py':
            continue
        name = str(path.relative_to(root))
        if path.stat().st_size > 100000:
            raise ValueError('file too large: ' + name)
        if len(checked) >= 200:
            raise ValueError('too many Python files')
        text = path.read_text(encoding='utf-8')
        tree = ast.parse(text, filename=name)
        checked.append(name)
        for node in ast.walk(tree):
            if isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                value = node.value
                for target in targets:
                    if isinstance(target, ast.Name) and any(t in target.id.lower() for t in ('secret', 'token', 'password', 'api_key')):
                        if isinstance(value, ast.Constant) and isinstance(value.value, str) and value.value and not value.value.startswith(('YOUR_', 'EXAMPLE_')):
                            findings.append({'file': name, 'line': node.lineno, 'severity': 'high', 'rule': 'literal-secret',
                                             'reason': '疑似硬编码凭据；仅报告位置，不回显值', 'next': '人工确认；真实泄露时撤销并轮换，改用受控注入'})
            if isinstance(node, ast.Call):
                function = ast.unparse(node.func)
                shell = any(k.arg == 'shell' and isinstance(k.value, ast.Constant) and k.value.value is True for k in node.keywords)
                if function in ('eval', 'exec', 'os.system') or (function.startswith('subprocess.') and shell):
                    findings.append({'file': name, 'line': node.lineno, 'severity': 'medium', 'rule': 'dangerous-call',
                                     'reason': function + ' 需要人工追踪不可信输入', 'next': '核对输入来源和可达性；优先移除动态执行或 shell 拼接'})
    if not checked:
        raise ValueError('no Python files checked')
    findings.sort(key=lambda f: (f['file'], f['line'], f['rule']))
    return {'status': 'findings' if findings else 'no-rule-match', 'checked': checked, 'findings': findings,
            'boundary': '不是完整安全审计；仅两类 Python AST 规则，未做数据流、别名解析、依赖漏洞或运行时验证。'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=ROOT / 'fixtures/positive')
    args = parser.parse_args()
    try:
        result = inspect(args.project.absolute())
    except (OSError, UnicodeError, SyntaxError, ValueError) as error:
        # SyntaxError can contain the original secret-bearing line; do not echo it.
        print('ERROR: inspection incomplete (' + type(error).__name__ + ')', file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
