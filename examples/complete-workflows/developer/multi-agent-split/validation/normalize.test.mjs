import test from 'node:test';
import assert from 'node:assert/strict';
import { normalize } from './normalize.mjs';
test('normalize contract', () => {
  assert.deepEqual(normalize([' A ', '', 'b', 'a']), ['a', 'b', 'a']);
  assert.deepEqual(normalize([]), []);
});
