import test from 'node:test';
import assert from 'node:assert/strict';
import { total } from './totals.mjs';
test('twenty percent discount', () => {
  assert.equal(total([{ cents: 1000, quantity: 1 }], 20), 800);
});
