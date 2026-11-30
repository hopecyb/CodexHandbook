import test from 'node:test';
import assert from 'node:assert/strict';
import { summarize } from './summarize.mjs';
test('summarize contract', () => {
  assert.deepEqual(summarize(['a', 'b', 'a']), { a: 2, b: 1 });
  assert.deepEqual(summarize([]), {});
});
