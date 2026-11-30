/** A project-only import rehearsal, not an importer. No HOME/config access. */
import { spawnSync } from 'node:child_process';
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { basename, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const [action, arg] = process.argv.slice(2);
const read = (path) => readFileSync(path, 'utf8');
const files = (dir, rel = '') => readdirSync(join(dir, rel), { withFileTypes: true }).flatMap(
  (entry) => {
    const name = rel ? rel + '/' + entry.name : entry.name;
    if (!entry.isDirectory() && !entry.isFile()) throw Error('Unexpected non-regular entry in lab: ' + name);
    return entry.isDirectory() ? files(dir, name) : [name];
  }
).sort();
function init(source) {
  const lab = mkdtempSync(join(tmpdir(), 'handbook-import-'));
  const before = join(lab, 'before'), trial = join(lab, 'trial');
  mkdirSync(before);
  // Keep ESM behavior explicit when copying the cart outside the handbook.
  writeFileSync(join(before, 'package.json'), '{"private":true,"type":"module"}\n');
  for (const file of ['cart.js', 'cart.test.js']) cpSync(join(here, 'solution', file), join(before, file));
  writeFileSync(join(before, 'AGENTS.md'), '# Cart team\nAfter changes, run `node --test cart.test.js`.\n');
  const rules = 'Include a ticket ID in every handoff (example: CART-17). If none was supplied, ask the author; do not invent one.\nAfter changes, run `npm test`.\n';
  if (source === 'claude') writeFileSync(join(before, 'CLAUDE.md'), rules);
  else {
    mkdirSync(join(before, '.cursor', 'rules'), { recursive: true });
    writeFileSync(join(before, '.cursor', 'rules', 'cart.mdc'), '---\ndescription: Cart handoffs\nalwaysApply: true\n---\n' + rules);
  }
  cpSync(before, trial, { recursive: true });
  console.log('lab: ' + lab + '\nsource snapshot: ' + before + '\nopen only: ' + trial);
}
function check(lab) {
  if (!basename(lab).startsWith('handbook-import-')) throw Error('Pass the lab printed by init');
  const before = join(lab, 'before'), trial = join(lab, 'trial');
  const original = files(before), now = files(trial);
  const changed = [...new Set([...original, ...now])].filter((name) => {
    const a = join(before, name), b = join(trial, name);
    return !existsSync(a) || !existsSync(b) || !readFileSync(a).equals(readFileSync(b));
  });
  const source = original.includes('CLAUDE.md') ? 'CLAUDE.md' : '.cursor/rules/cart.mdc';
  console.log('changed: ' + (changed.join(', ') || '(none)'));
  console.log('source unchanged: ' + !changed.includes(source));
  if (changed.some((name) => name !== 'AGENTS.md')) {
    console.log('project check: unexpected file changes; tests not run');
    process.exitCode = 1;
    return;
  }
  const report = existsSync(join(trial, 'AGENTS.md')) ? read(join(trial, 'AGENTS.md')) : '';
  const ticket = report.includes('CART-17');
  console.log('ticket rule marker: ' + ticket);
  const run = spawnSync(process.execPath, ['--test', '--test-reporter=tap', 'cart.test.js'], { cwd: trial, encoding: 'utf8' });
  console.log((run.stdout ?? '').split('\n').filter((line) => /^# (pass|fail) /.test(line)).join('\n'));
  console.log('test exit: ' + run.status);
  const ok = changed.length === 1 && changed[0] === 'AGENTS.md' && ticket &&
    report.includes('node --test cart.test.js') && !report.includes('npm test') && run.status === 0;
  console.log(ok ? 'project check: OK (read the final rule yourself)' : 'project check: pending');
  process.exitCode = ok ? 0 : 1;
}
if (action === 'init' && ['claude', 'cursor'].includes(arg)) init(arg);
else if (action === 'check' && arg) check(arg);
else {
  console.error('Usage: node prepare-agent-import.mjs init claude|cursor OR check "<lab>"');
  process.exitCode = 2;
}
