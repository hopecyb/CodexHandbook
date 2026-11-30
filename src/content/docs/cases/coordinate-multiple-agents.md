---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: 协调多 Agent：用三个文件练习拆分与汇总
description: 用合成标签项目练习独立文件边界、逐项验收、集成检查与冲突恢复。
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 作者实跑固定样本：起点 4 败、参考修改 4 过、逆补丁恢复 4 败；同文件补丁冲突被拒绝，恢复后 4 过。未实测模型并行分派。
  environment: macOS，Node.js v22.16.0、Python 3.12.11、Git 2.54.0；无第三方依赖。
  evidence:
    - label: 查看练习代码与实跑记录
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: 三个文件边界的合成项目、拆分模板、冲突样本与回滚脚本
    license: CC0-1.0
    version: 1.0.0
---

三个执行者各自说“完成”，不代表合在一起能用。这次用三个文件组成的合成标签项目，练习把任务拆成互不覆盖的修改，再用同一份验收约定汇总。

读完后，你能够写出带文件边界和验收命令的拆分表，并处理两个 Agent 同改一行的冲突。预计 30—45 分钟为编辑估计；需要会复制文件、运行 Node.js 与 Python。可以先由一个人依次模拟，不依赖某个客户端的自动分派功能。

![三条独立工作通道中的零件分别完成检查，再进入同一座装配台](/illustrations/zh/a2-parallel-lanes.webp)

## 先完成一个最小任务

[下载完整练习包 v1.0.0（ZIP）](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip)，或从[练习目录](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split)取得完整材料，在目录内运行下面的 Bash 命令。已有 `work/` 时保留旧记录，另取一份练习，不覆盖已有成果。

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

最后一条在起点**预期失败**。先让一个执行者只修 `work/normalize.mjs`，同一测试通过后，再练三人分工。不要直接把参考答案的绿灯当成自己的完成证据。

## 完整任务：冻结接口，再并行

项目把 `[' B ', 'a', 'b', ' ']` 清洗成 `['b', 'a', 'b']`，再计数、排序，输出两行 `a: 1` 与 `b: 2`。重复项必须保留，否则计数会少一次。输入限定 ASCII 字母与空格，不处理生产数据。

材料包含 `brief.md`、`starter/`、`prompts/`、`solution/`、`failures/` 与 `validation/`，全部 CC0。先共同阅读 brief，把“数组 → 计数对象 → 字符串”的接口定住，再开始修改。

| 负责人 | 唯一可写文件 | 独立验收命令（练习根目录） | 预期 |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | 去空项、转小写、保留重复；1 过 |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | 累加次数；1 过 |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | 排序并输出；1 过 |
| 汇总者 | 逐文件接收以上交付 | `node --test work/*.test.mjs` | 3 个模块测试与 1 个集成测试全过 |

模板在 `prompts/split-template.md`。迁移到真实任务时填写共同基线、只读依赖、阻塞条件和验收，不用“负责后端”这类宽泛边界。测试由汇总者提前复制，三位执行者都不编辑测试。

### 子任务 A：清洗

```text
读取 brief.md 与 validation/normalize.test.mjs，不看 solution。
只修改 work/normalize.mjs：去首尾空格、转小写、删空项，保留重复。
接口不变，其他文件只读，不改测试、不加依赖、不提交或推送。
运行 node --test work/normalize.test.mjs。
交付本文件差异、实际输出与退出码、未验证项；边界冲突时暂停并报告。
```

### 子任务 B：计数

```text
读取 brief.md 与 validation/summarize.test.mjs，不看 solution。
只修改 work/summarize.mjs：累计重复标签，空数组返回空对象。
接口不变，其他文件只读，不改测试、不加依赖、不提交或推送。
运行 node --test work/summarize.test.mjs。
交付本文件差异、实际输出与退出码、未验证项；接口冲突时暂停并报告。
```

### 子任务 C：格式化

```text
读取 brief.md 与 validation/format.test.mjs，不看 solution。
只修改 work/format.mjs：按 ASCII 标签升序输出 tag: count，以换行连接。
空对象输出空串；接口不变，其他文件只读，不改测试、不加依赖、不提交或推送。
运行 node --test work/format.test.mjs。
交付本文件差异、实际输出与退出码、未验证项；边界冲突时暂停并报告。
```

包内三份提示词可单独复制。若接口需要改动，由汇总者停止相关任务，更新统一约定后重新分派，不让每人自行兼容一套接口。

## 合并前的检查清单

- [ ] 每份交付基于同一原件哈希，只包含自己的文件。
- [ ] 三个模块的接口与重复项语义未变。
- [ ] 各自的命令、实际输出和未验证项齐全。
- [ ] 汇总副本逐文件接收，无覆盖他人的整目录替换。
- [ ] 在汇总副本跑完 4 个测试；不是拿三份独立绿灯拼成一个结论。
- [ ] 人工阅读 diff，无测试删改、额外依赖或无关格式化。

## 失败样本：两个 Agent 改同一文件

**设计反例，不是真实模型对话。** `failures/agent-a.patch` 保留重复项；`agent-b.patch` 在同一行增加去重。两人都认为自己完成“清洗”，但 B 破坏了计数约定。

作者脚本实际在临时副本先应用 A，再运行 `git apply --check` 检查 B，得到退出 1；B 在原始基线上可应用，证明失败来自交付基线已变化。文本能合并也不代表业务语义正确。

恢复步骤：

1. 暂停同文件写入，保存两份补丁和失败输出。
2. 对照 brief 确认重复项必须保留，指定 A 独占该文件。
3. 从新的起点副本接收 A，以及 B/C 原本负责的计数和格式化成果；拒绝去重补丁。
4. 跑集成测试，确认 `b` 的计数仍为 2；记录取舍后才继续汇总。

错误提示词“你们一起优化这个目录，谁先完成就覆盖”可改成：“每人只有一个可写文件；共享接口冲突交给汇总者，不自行覆盖。”

## 验证与失败恢复

在练习根执行：

```sh
python3 validation/check.py
```

实际运行结果：起点 4 败 → 修改后 4 过 → 另一副本回滚后 4 败；冲突检查退出 1 → 选定语义恢复后 4 过。脚本自身退出 0，末行是 `result: PASS; starter hashes unchanged; rollback restored baseline`。

记录在 `VERIFICATION.txt` 和 `validation/run-output.json`，原件哈希见 `validation/input-manifest.json`。这是固定样本自检，不证明三个模型真的并行工作，也不检查你的 `work/`；你的交付仍要运行上面的模块与集成测试。

若单测绿而集成红，核对接口与重复项语义；若补丁检查失败，核对共同基线，不强制套用；若测试没找到，确认当前目录和复制路径。恢复时保留已有工作，在新副本重做，不通过改测试消除失败。

分派入口和概念读[子 Agent 指南](/guide/agent-work/subagents/)；如何把这种分工变成长期流程，读[多 Agent 协作工作流](/cases/workflows/multi-agent-coordination/)。本页只负责这一次练习的交付与验收。
