import test from 'node:test';
import assert from 'node:assert/strict';
import { format } from './format.mjs';
test('format contract', () => {
  assert.equal(format({ b: 1, a: 2 }), 'a: 2\nb: 1');
  assert.equal(format({}), '');
});
