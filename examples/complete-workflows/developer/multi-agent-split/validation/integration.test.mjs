import test from 'node:test';
import assert from 'node:assert/strict';
import { normalize } from './normalize.mjs';
import { summarize } from './summarize.mjs';
import { format } from './format.mjs';
test('pipeline', () => {
  assert.equal(format(summarize(normalize([' B ', 'a', 'b', ' ']))), 'a: 1\nb: 2');
});
