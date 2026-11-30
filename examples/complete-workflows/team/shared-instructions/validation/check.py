#!/usr/bin/env python3
"""Fixed synthetic fixture checks; no model, account, or deployment calls."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]


def check_rules(rules):
    if {r['id'] for r in rules} != {f'R{i:02}' for i in range(1, 7)} or len(rules) != 6:
        raise ValueError('six unique rule IDs required')
    actions = {r['id']: r['action'] for r in rules}
    if actions['R02'] == actions['R03'] == 'active':
        raise ValueError('conflicting active rules: R02/R03')
    expected = dict(R01='keep', R02='retire', R03='active', R04='remove', R05='move', R06='retire')
    if actions != expected:
        raise ValueError('rule disposition mismatch')
    for r in rules:
        if any(not r.get(k, '').strip() for k in ('owner', 'replacement', 'review_on')):
            raise ValueError('missing owner, replacement, or review date')
    # Active count includes retained common rule and the moved workflow, not only action=active.
    return sum(r['action'] in ('keep', 'active', 'move') for r in rules)


def decision(rows, budget):
    if not rows:
        return 'stop'
    if any(r['billing_route'] not in ('subscription', 'api') for r in rows):
        return 'stop'
    try:
        values = [[float(r[k]) for r in rows] for k in
                  ('elapsed_seconds', 'human_review_minutes', 'human_rework_minutes')]
    except (ValueError, KeyError):
        return 'stop'
    if any(not (0 <= x < float('inf')) for values_per_field in values for x in values_per_field):
        return 'stop'
    elapsed, _, rework = map(sum, values)
    reruns = sum(bool(r['retry_of']) for r in rows)
    if (elapsed >= budget['wall_seconds'] or rework >= budget['rework_minutes']
            or reruns > budget['max_reruns']):
        return 'stop'
    if rows[-1]['result'] == 'accepted':
        return 'accepted'
    if reruns >= budget['max_reruns'] or rows[-1]['result'] == 'paused':
        return 'stop'
    return 'continue'


def self_test(rules, budget):
    import copy
    count = 0
    for change in ('conflict', 'missing_owner', 'missing_replacement', 'missing_review'):
        bad = copy.deepcopy(rules)
        if change == 'conflict':
            bad[1]['action'] = 'active'
        else:
            field = {'missing_owner': 'owner', 'missing_replacement': 'replacement',
                     'missing_review': 'review_on'}[change]
            bad[4][field] = ''
        try:
            check_rules(bad)
        except ValueError:
            count += 1
        else:
            raise ValueError(f'self-test missed {change}')
    row = dict(billing_route='subscription', elapsed_seconds='1', human_review_minutes='0',
               human_rework_minutes='0', result='failed', retry_of='')
    cases = [({}, 'continue'), ({'elapsed_seconds': '900'}, 'stop'),
             ({'human_rework_minutes': '10'}, 'stop'), ({'retry_of': 'prior'}, 'stop'),
             ({'billing_route': 'unknown'}, 'stop'), ({'elapsed_seconds': ''}, 'stop'),
             ({'elapsed_seconds': '-1'}, 'stop'), ({'elapsed_seconds': 'nan'}, 'stop'),
             ({'result': 'accepted'}, 'accepted'), ({'result': 'paused'}, 'stop')]
    for changes, expected in cases:
        assert decision([row | changes], budget) == expected, changes
        count += 1
    assert decision([], budget) == 'stop'
    print(f'SELF-TEST: PASS ({count + 1} cases)')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--rules', default='solution/rules.json')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    manifest = json.loads((BASE / 'validation/input-manifest.json').read_text())
    for name, expected in manifest.items():
        if hashlib.sha256((BASE / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'input hash changed: {name}')
    rule_path = Path(args.rules)
    rules = json.loads((rule_path if rule_path.is_absolute() else BASE / rule_path).read_text())
    active = check_rules(rules)
    budget = json.loads((BASE / 'starter/budgets.json').read_text())
    with (BASE / 'starter/runs.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    decisions = {task: decision([r for r in rows if r['task_id'] == task], budget)
                 for task in sorted({r['task_id'] for r in rows})}
    assert decisions == dict(T01='stop', T02='accepted', T03='stop')
    assert len(rows) == 4 and sum(bool(r['retry_of']) for r in rows) == 1
    assert [sum(float(r[k]) for r in rows) for k in
            ('elapsed_seconds', 'human_review_minutes', 'human_rework_minutes')] == [1320, 8, 9]
    print(f'PASS: rules={len(rules)} active={active}; ' + ' '.join(f'{k}={v}' for k, v in decisions.items()))
    if args.self_test:
        self_test(rules, budget)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, AssertionError) as exc:
        print(f'FAIL: {exc}')
        raise SystemExit(1)
