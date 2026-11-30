# 验证说明

以下命令都在 `verified-bug-fix/` 练习根目录执行。先按 README 准备 `work/`，不要修改 `starter/` 和 `solution/`。

## 修复前后跑同一份测试

```sh
node --test work/cart.test.js
```

修复前预期退出码 1：2 过、1 败，折扣结果 `-360`，期望 `36`。只修正 `work/cart.js` 后，重跑同一命令，预期退出码 0、3 过。

再用 `diff -u starter/cart.test.js work/cart.test.js` 确认测试未变（无输出、退出码 0）。运行 `node --test starter/cart.test.js` 应仍有 1 个预期失败。作者答案在 `solution/`，只用来对照。

## 参考 diff

```diff
- const discount = subtotal * discountPercent;
+ const discount = subtotal * (discountPercent / 100);
```

## 为什么需要两次运行

修复后绿灯只能证明当前实现通过测试。修复前同一测试确实为红灯，才能证明它覆盖了原始缺陷。两份证据和最小 diff 合在一起，才构成完整回归证据。

