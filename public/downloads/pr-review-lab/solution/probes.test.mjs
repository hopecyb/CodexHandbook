import test from 'node:test';
import assert from 'node:assert/strict';
import { total } from './totals.mjs';
const items = [{ cents: 1000, quantity: 1 }];
test('default keeps full price', () => assert.equal(total(items), 1000));
test('discount is capped at twenty', () => assert.equal(total(items, 80), 800));
