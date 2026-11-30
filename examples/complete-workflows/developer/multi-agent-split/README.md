# 三个文件的并行拆分练习

版本 1.0.0。合成 ASCII 标签项目，CC0，见 LICENSE.md。预计 30—45 分钟是编辑估计，未经过读者计时。运行需要 Node.js 22.16+、Python 3.10+ 与 Git，无第三方依赖、账号或联网需求。

## 材料

- brief.md：冻结的输入与接口、拆分表。
- starter/：可运行但不满足新约定的代码，4 个测试预期失败。
- prompts/：拆分表模板、A/B/C 三份独立任务书。
- solution/：参考实现和合并前检查表，不作为你自己的交付。
- failures/：两个 Agent 改同一行的设计失败补丁及恢复说明。
- validation/：独立测试、补丁、输入哈希、运行脚本和原始记录。
- VERIFICATION.txt、ROLLBACK.sh：实际执行证据及逆补丁工具。

## 从最小任务开始

在本目录的 Bash 终端运行。work 已存在时，保留记录，另取一份练习目录，不覆盖它。

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

最后一条预期失败。把 prompts/a-normalize.md 交给一个执行者，修复后用同一命令验证。再练完整版本：按 brief 表把三个提示词分给三个执行者，或手动依次模拟；本练习不依赖客户端自动分派入口。

```sh
node --test work/*.test.mjs
```

完成后预期 4 过，退出 0。汇总者逐文件核对边界与 solution/merge-checklist.md，不因各自单测通过就省略集成测试。

## 复核作者样本

```sh
python3 validation/check.py
```

脚本在临时副本中验证 baseline 4 败 → 应用 DIFF_FILE.patch 后 4 过 → 另一副本逆补丁后 4 败；并证明 A 后接收 B 的检查失败、按约定恢复后 4 过。成功打印 result: PASS；预期失败都被脚本断言，脚本自身退出 0。它不读取你的 work，不代表你已完成练习。

执行记录见 validation.md、VERIFICATION.txt、validation/run-output.json。不要修改测试来消除红灯。

## 故障恢复

找不到文件先确认当前目录有 brief.md；补丁检查失败先核对基线，不强制覆盖；接口冲突按 failures/recovery.md 重新指定唯一负责人。ROLLBACK.sh 只用于显式指定的可丢弃副本，先逆向检查补丁；不用它抹掉自己的成果。
