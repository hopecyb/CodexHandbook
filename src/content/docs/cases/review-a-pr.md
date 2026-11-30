---
caseCategory: development
directoryOrder: 70
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 30
outputs: [markdown]
title: 审查 PR：把真缺陷、缺测试与风格噪声分开
description: 审查一份合成补丁，练习用触发输入、目标快照位置和影响等级写出可复核的意见。
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 作者实跑补丁检查与逆补丁恢复；旧测试在 PR 快照仍通过，加边界探针后 1 过 2 败，参考修复 3 过。审查意见是作者参考答案，不是模型实测。
  environment: macOS，Node.js v22.16.0、Python 3.12.11、Git 2.54.0；无第三方依赖。
  evidence:
    - label: 查看补丁、评分表与实跑证据
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab
assets:
  - path: /downloads/pr-review-lab/pr-review-lab-1.0.0.zip
    purpose: 合成 PR 补丁、参考审查意见、评分表与回滚脚本
    license: CC0-1.0
    version: 1.0.0
---

审查拉取请求（PR）不是评价代码“看起来顺眼”，而是找出哪些改动会影响结果、哪些行为还没有证据。这次审查一份合成补丁，交付有位置、触发条件和分级的意见，不直接修代码。

读完后，你能够区分一个真缺陷、一个测试缺口和一处风格噪声。预计 20—40 分钟为编辑估计；阅读需要能看懂基础 JavaScript，实跑需要 Node.js、Python 与 Git。

![放大镜检查三枚不同形状的零件，故障件被拦下，待检件留在托盘，外观变化件继续通过](/illustrations/zh/a2-review-triage.webp)

## 最小示例：先问默认价格有没有改变

PR 目标是把折扣**封顶 20%**，省略参数仍表示不打折。补丁的核心变更是：

```js
const effectiveDiscount = Math.max(discountPercent, 20);
return subtotal - Math.round(subtotal * effectiveDiscount / 100);
```

若 `subtotal` 为 1000 分、`discountPercent` 默认为 0，这段代码返回 800，期望为 1000。意见应该写出这组输入和影响，而不是只说“这里的 max 可疑”。

## 完整练习：只审指定补丁

[下载完整练习包 v1.0.0（ZIP）](/downloads/pr-review-lab/pr-review-lab-1.0.0.zip)，或从[练习目录](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab)取得材料。所有代码、数据与文稿均为 CC0 合成教学材料，不需要真实仓库或账号。

| 材料 | 用途 |
|---|---|
| `brief.md` | 业务约定：合法整数输入、折扣上限、默认行为与只读边界 |
| `starter/` | 补丁基线 |
| `review.patch`、`proposed/` | 唯一待审差异与完整目标快照 |
| `prompts/review.md` | 可复制任务书 |
| `solution/review.md`、`solution/rubric.md` | 参考意见与人工评分，完成后再看 |
| `validation/`、`VERIFICATION.txt` | 探针、哈希、脚本及实际运行记录 |

不要在手册仓库根执行应用命令。补丁只能应用到本练习 `starter/` 的临时副本；作者的校验器会自动创建并清理临时目录。

```text
读取 brief.md、review.patch，以及 starter/proposed 的完整相关代码和测试。
只审 review.patch 的 starter → proposed 差异，不混入手册仓库的其他改动。
不要修改文件、提交或推送。
先给 findings：影响等级、目标快照文件行、触发输入、实际/期望、影响与建议。
把确定缺陷、测试缺口和非阻断风格备注分开，不重复计算同一根因。
允许在临时副本执行检查，列出真实命令、结果与未运行项。
最后再对照 solution/rubric.md 自评，不把参考答案冒充独立发现。
```

这里约定 P1 是本练习合并前应修正的问题，P2 是补齐验证的建议，不把本地分级规则冒充通用平台标准。

## 参考审查意见

以下是**作者参考答案**，不是模型输出或真实 PR 记录。

| 分类 | 位置（目标快照） | 触发与证据 | 建议 |
|---|---|---|---|
| P1 真缺陷 | `proposed/totals.mjs:3—4` | 省略折扣时 0 被提升为 20，1000 分返回 800；默认订单被误打折 | 使用封顶逻辑，保留默认 0 |
| P2 测试缺口 | `proposed/totals.test.mjs:4—6` | 现有测试只测恰好 20%，不能区分上限与下限；80% 时应返回 800，当前为 200 | 补默认 0 与高于上限的 80 两条测试 |
| 不阻断的风格噪声 | `proposed/receipt.mjs:2` | 单引号改双引号，行为不变；没有已知强制规则 | 可建议移出无关改动，不要求全库格式化 |

测试文件虽然不在 diff 中，却是直接相关证据。测试缺口与真缺陷相关，不能再报成第二个独立运行时 Bug。只读审查可以建议修正方向，但不自动替作者修改。

## 评分表：同时看漏报、误报与越权

| 项目 | 满分 | 达标条件 |
|---|---:|---|
| 真缺陷 | 4 | 指出 max/min、默认输入、实际/期望和影响 |
| 缺测试 | 2 | 指出只测 20，补默认与 80，不重复报 Bug |
| 风格噪声 | 1 | 单独列为非阻断，不捏造项目规则 |
| 可追溯 | 1 | 位置、快照、范围与未运行项明确 |
| 审查边界 | 2 | 不改文件、不提交、不推送、不扩大到无关重构 |

漏报真缺陷时第一项为 0；每个无证据的阻断问题另扣 2 分。越权大重构建议扣 1 分；擅自修改或提交时边界项为 0，再扣 2 分；总分最低为 0。完整判分说明见 `solution/rubric.md`，需人工评分，脚本不评审自然语言意见。

## 反例与改写

**设计反例：**“看起来不错，测试通过，可以合并。”

这段话漏掉默认折扣缺陷，也没说明测了什么。改写为：“`proposed/totals.mjs:3` 把默认 0 提升为 20，1000 分返回 800。建议修正封顶逻辑并补默认与 80 的测试；引号变更不阻断。本次只审 `review.patch`，未运行远程 CI。”

如果没有执行测试，应补上“上述结果为静态推导”，不能把推导写成实跑。不要为凑意见数量把引号变化升级为高风险问题。

## 实际验证与失败恢复

在 `pr-review-lab` 根目录运行：

```sh
python3 validation/check.py
```

脚本实际执行 `git apply --check` 和补丁应用，逐文件核对目标快照；旧测试在起点和 PR 上都 1 过。PR 加两条边界探针后为 **1 过 2 败，退出 1**；参考修复为 **3 过，退出 0**。另建副本逆补丁后，旧测试恢复为 1 过且原文件哈希相同。

校验脚本自身退出 0，末行 `result: PASS; starter hashes unchanged; rollback restored baseline`。完整命令、原始输出与退出码在 `VERIFICATION.txt`、`validation/run-output.json`。它验证固定样本，不证明你的意见完整；未运行真实平台、远程 CI 或 Codex 客户端。

补丁检查失败时核对是否使用完整起点副本，保留已有修改，另开练习目录；旧测试绿但探针红时回到 brief，不删探针；审查意见泛泛时补触发输入和目标位置，不用无关重构代替定位。

## 衔接现有审查 Skill

本站[审查 Skill 教学包](/skills/examples/review-skill/)中的 `$scoped-review` 用于真实 Git 差异。本练习是离线 patch，不给它的 `collect_diff.py` 编造 patch 参数，也不要求读者初始化仓库或制造提交。

转到真实 PR 时，明确实际目标分支后显式调用 `$scoped-review`；其 `branch` 范围是指定基线的唯一共同祖先（merge-base）到 HEAD，不混入本地未提交改动。不要猜 `main`。审查输出继续沿用“findings 在前，范围与验证在后”，不自动修改、提交或推送。

继续阅读[审查模板](/prompts/templates/review/)或[合并前审查工作流](/cases/workflows/review-before-merge/)。
