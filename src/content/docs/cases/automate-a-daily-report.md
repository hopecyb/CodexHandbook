---
caseCategory: team
directoryOrder: 110
contentType: case
title: 自动化日报：从离线快照到可核对的报告
description: 用合成提交、CI 与 PR 快照练习日报自动化，包含参考实现、空数据与乱码时间戳、独立校验和恢复流程。
audiences: [team, developer]
task: daily-report
casePreparation: repository
level: beginner
estimatedMinutes: 75
outputs: [markdown, python]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Python 参考实现和独立校验已实跑，覆盖 19 个 CLI 用例及输入哈希；只验证离线合成材料，未测试真实平台接入、定时执行或普通读者操作。
  environment: Darwin / arm64，Python 3.12.11；仅使用标准库，无网络和第三方依赖。
  evidence:
    - label: 查看本页实际运行记录
      href: "#实际运行记录"
prev:
  link: /cases/
  label: 选择实战任务
next:
  link: /skills/examples/automation-skill/
  label: 沉淀自动化 Skill
assets:
  - path: /downloads/daily-report/daily-report-1.0.0.zip
    purpose: 离线快照、参考日报脚本、校验脚本与失败样本
    license: CC0-1.0
    version: 1.0.0
---

这页解决一个重复劳动：每天从提交、持续集成（CI，自动执行检查的流程）和合并请求（PR）中整理日报，但不把“没有记录”写成“一切正常”。读完后，你能够交付一份带来源口径的 Markdown 日报，并让同一脚本遇到坏输入时明确停止。

练习使用虚构仓库 `sample-lantern`，不读取当前手册仓库，也不要求真实平台账号。预计 60—90 分钟，为编辑预估，尚未经过读者计时。能运行终端命令即可开始；运行参考实现需要 Python 3.10+，不需要安装第三方包。

![三组记录经过带闸门的漏斗汇成报告，异常记录留在闸门外等待核对](/illustrations/zh/a1-daily-report-gate.webp)

## 最小示例

先观察完整输入与输出的关系，不急着接入每天运行。打开仓库中的 `examples/complete-workflows/team/daily-report/`，以下命令都在该目录执行：

```sh
python3 scripts/generate-daily.py starter/snapshot.json
```

命令把 Markdown 打印到标准输出，也就是终端显示结果的位置，不会自动保存文件。正常输出的关键行是：

```text
提交数：2
运行数：2；成功：1；失败：1；待定：0
开放数：2
```

这里的 CI 有一次失败，但生成器退出码仍为 `0`：它成功报告了失败状态，不代表测试全部通过。输入、报告生成、项目检查是三个不同层次，不要共用一个“成功”来解释。

练习暂不包含实时采集器。所谓“仓库快照”，是一个 JSON 文件里装着某个固定时刻能看到的提交、CI 运行和 PR 状态。它由脚本合成，不是执行 `git log` 的结果；这样能在任何同版本材料上重复检查同一批边界数据。

## 材料与交付约定

[查看材料 README](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/team/daily-report/README.md)。也可[下载完整练习包 v1.0.0（ZIP）](/downloads/daily-report/daily-report-1.0.0.zip)。不要把下面的仓库路径误认为浏览器中的站内页面。

```text
daily-report/
├── README.md、LICENSE.md、brief.md
├── starter/
│   ├── snapshot.json、data-dictionary.md
│   └── failures/empty.json、bad-timestamp.json
├── prompts/01-explore.md、02-implement.md、03-accept.md
├── scripts/make-fixtures.py、generate-daily.py
├── solution/daily.md、empty.md
└── validation/check.py、input-manifest.json、record.md
```

`brief.md` 是任务简报；`starter/` 是原始输入；`prompts/` 把探索、实现、验收分开；`solution/` 保存静态参考输出；`validation/` 保存独立检查与实际证据。目录还保留编辑前后的差异与回退自检材料，见 README，不是日报运行依赖。

练习时只在 `my-output/` 写自己的实现和报告，保留参考材料不变。全部演示输入均为合成数据，材料许可见 `LICENSE.md`。不需要把真实仓库历史、工作日志或平台凭据复制进来。

## 完整练习

### 1. 先探索输入，确认“日报”统计什么

把下面提示词交给 Codex，先让它读材料，不要直接写代码：

```text
读取 brief.md、starter/data-dictionary.md 和 starter/snapshot.json。
先不看 scripts、solution。列出输入路径、字段、窗口和纳入/排除的 ID。
区分提交、CI 的时间筛选与 PR 的快照口径。
说明空数组、缺文件、坏时间戳各自应如何处理。
给出输出章节与退出码表，不猜测快照里没有的 CI 失败原因。
```

快照的窗口是北京时间 `2026-11-29T09:00:00+08:00` 至 `2026-11-30T09:00:00+08:00`，左闭右开：包括开始时刻，不包括结束时刻。这样两期相接时，上界的一条提交不会被重复计算。

| 数据 | 纳入方式 | 固定样本的结果 |
|---|---|---|
| 提交 | 提交时间在窗口内 | `a100001`、`a100002`，共 2 条 |
| CI | 运行时间在窗口内，每次运行单独计数 | `ci-101` 成功、`ci-102` 失败 |
| PR | 快照时 `state=open`，包含草稿 | 21 待审、22 草稿，共 2 个 |

`a100003` 比开始早一秒；`a100004` 恰好在结束时刻；二者都排除。`ci-100` 在窗口前，不因为它成功就拿来覆盖窗口内的失败。PR 20 已关闭，不进入开放列表。

PR 没有创建时间字段，因此报告只能说“当前开放”，不能写“今日新增两个 PR”。同样，CI 快照没有日志、耗时或提交关联，不能写“代码质量问题导致检查失败”或“这条提交已经通过测试”。数据缺口应保留，不用顺畅的叙述填满。

### 2. 把统计口径变成可重复执行的程序

确认口径后，使用 `prompts/02-implement.md`。核心要求可以复制为：

```text
仅用 Python 标准库，在 my-output/generate-daily.py 实现日报生成器。
接口：python3 my-output/generate-daily.py starter/snapshot.json。
先验证全部字段、类型、唯一 ID 与带时区时间，再按左闭右开窗口筛选。
stdout 输出固定章节 Markdown，stderr 输出诊断；格式错误不输出半份报告。
退出码 0：成功，含空数组；1：输入缺失或不可读；2：编码/JSON/结构/时间错误。
稳定排序，保留 CI failure、草稿 PR 和数据来源说明。
不改输入、参考答案或校验器，不执行 git、不联网、不发送消息。
```

参考实现位于 `scripts/generate-daily.py`。它不是让模型每天重新解释数据，而是把已经确认的规则交给确定性的代码。输入完全相同，输出字节应相同，便于对照和发现意外变化。

校验在筛选之前发生。即使乱码出现在窗口外记录，也返回格式错误，不能先丢弃再假装数据完整。时间必须带时区并精确到秒；日期本身也须有效。程序接受等价的 UTC 写法，但不会猜测没有时区的“昨天九点”。

文本字段要求非空单行，Markdown 特殊字符会转义，避免标题意外变成链接或表格。输入顶层及各行字段按字典严格匹配，遇到字段演进要先修订版本与测试，而不是默默丢掉新字段。

### 3. 对照参考报告，不只比一个总数

参考答案 `solution/daily.md` 包含五部分：来源与窗口、变更、CI、开放 PR、待办。待办只要求人工查看 `ci-102` 日志，并写明快照没有失败原因；不会宣称已经定位或修复。

将自己的输出保存到独立目录：

```sh
mkdir -p my-output
python3 my-output/generate-daily.py starter/snapshot.json > my-output/daily.md
```

如果先练习复现参考实现，可将第二条命令中的程序换成 `scripts/generate-daily.py`。不要覆盖 `solution/daily.md`，否则会把“我的结果”和“参考答案”混在一起，失去可比较的基线。

注意：终端的 `>` 会先创建或截断输出文件。生成器虽然不输出半份正文，失败命令仍可能留下空文件。因此这条重定向命令适合练习目录，不应直接覆盖已经发布的日报。正式流程要先检查临时结果和退出码，再人工确认是否替换已发布版本。

## 错误示例与改写

### 反例一：空数据被写成“今天测试全部通过”

`starter/failures/empty.json` 保留仓库名和有效窗口，但三个数组都为空。这是为教学设计的失败情境，不是一次真实模型对话。输入合法，生成器应退出 `0`，报告三项计数均为零，并写“无 CI 记录，不推断测试通过”。

```sh
python3 scripts/generate-daily.py starter/failures/empty.json
```

错误做法是退出 `1`，或者为了让日报看起来充实而从昨天复制提交与测试结论。前者混淆了“没有活动”和“输入不存在”，后者制造并不存在的工作记录。

纠偏提示词：

```text
空数组只说明当前快照没有记录，不能证明测试通过或服务正常。
保留原窗口，输出零计数及无记录说明；不要复用上一期记录。
把“输入是否完整”留作人工确认项，不添加未经证实的进展。
```

恢复时先检查导出过程是否真的没有活动。如果源数据缺失，应由采集环节重新提供文件；生成器不负责凭空补齐。不要为了让报告有内容，直接把 `empty.json` 替换成别的日期快照。

### 反例二：乱码时间戳被自动猜成当天上午

`starter/failures/bad-timestamp.json` 将一条时间改成 `昨日九点�`。预期退出码为 `2`，标准输出为空，标准错误为 `ERROR format: invalid snapshot`。

```sh
python3 scripts/generate-daily.py starter/failures/bad-timestamp.json
```

错误做法是把乱码记录删掉后继续出报告，或按电脑当前时区猜一个时间。它可能让一条提交越过窗口边界，而且读者无法从报告中知道数据已被悄悄修补。

纠偏提示词：

```text
不要猜测或删除坏时间戳，列出出错字段并停止生成。
回到数据来源核对编码、原始时间与时区，再提供新的快照文件。
练习目录保留失败样本和原始材料，不把修改后的样本冒充原输入。
```

恢复练习时可以重新选择有效的 `starter/snapshot.json`；若想复现材料生成，在临时目录运行 `python3 scripts/make-fixtures.py --output my-output/regenerated`。它会生成三个文件，不会调用 Git；不要用重建失败样本来掩盖真实采集错误。

## 验证方式

将 `prompts/03-accept.md` 交给 Codex，并实际运行独立校验：

```sh
python3 validation/check.py
python3 validation/check.py --program my-output/generate-daily.py --report my-output/daily.md
```

第一条检查随包参考实现与参考结果，第二条检查自己的实现。通过时输出 `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)`，退出 `0`。失败时读取诊断，只修自己的实现，不改原输入或参考答案来迎合检查。

校验器不导入生成器的统计函数：它根据固定 fixture 的 ID 清单独立核对纳入结果，再比较完整 Markdown、退出码、标准错误和输入哈希。19 个命令行用例包括正常、空数据、缺文件、乱码、坏 JSON、坏编码、重复 ID、错误 CI 状态、错误草稿类型、无效窗口、UTC 等价下界与文本转义等情境。

仍应手动核对三处：下界 `a100001` 确实纳入；上界 `a100004` 确实排除；PR 22 是开放草稿而非已合并。再逐句检查报告是否凭空加入工作量评价、失败原因或责任人。固定样本检查通过，不意味着生成器已适配任意企业导出格式。

## 失败恢复

| 现象 | 先核对 | 恢复动作 |
|---|---|---|
| 退出 `1` | 是否在练习根目录，输入能否读取 | 找到原文件并更正路径，不让模型重建“差不多”的数据 |
| 退出 `2` | JSON、编码、字段类型、时间格式 | 保留错误文件，在副本定位问题，回来源重新导出 |
| 空数组退出 `0` | 是否确实无记录，采集是否完整 | 保留零计数和完整性待确认，不写全绿结论 |
| 计数多一条 | 是否把上界作为闭区间 | 按字典修筛选，重跑边界用例 |
| PR 标成今日新增 | 是否忽略了快照口径 | 改成“快照时开放”，不补造时间字段 |
| 校验报告缺失或不一致 | 命令是否失败后留下空文件 | 先检查退出码，再重新生成自己的输出 |

回退日报时，保留上一份已经核对的报告，不将空文件或半成品替换过去。参考生成器没有发布、发送或删除步骤，练习中恢复的主要对象是自己的输出，不是业务系统。

## 实际运行记录

2026-11-30，在 Darwin / arm64、Python 3.12.11 实际执行：

| 命令（练习目录） | 结果 |
|---|---|
| `python3 scripts/make-fixtures.py` | `fixtures: 3 written`，退出 `0` |
| `python3 scripts/generate-daily.py starter/snapshot.json` | 与 `solution/daily.md` 相同，2 / 2 / 2，退出 `0` |
| `python3 scripts/generate-daily.py starter/failures/empty.json` | 与 `solution/empty.md` 相同，零计数，退出 `0` |
| `python3 validation/check.py` | 19 用例通过，输入哈希不变，退出 `0` |

完整命令、标准输出与错误在材料 `validation/record.md` 和 `validation/run-output.json`。这些是作者对脚本的本地自检，不是对 Codex 回答准确率的评测；也没有实测真实平台、消息发送、调度器或读者耗时。

## 完成条件与下一步

- 原始快照哈希不变，输出含窗口、来源和三个数据口径。
- 正常、空数据与乱码样本均按约定退出，不猜补数据。
- 完整报告与独立校验一致，人工抽查三条边界事实。
- 实际执行与尚未验证的部分分开记录，不把报告生成成功写成项目全绿。

流程稳定后，再参考[自动化 Skill 示例](/skills/examples/automation-skill/)沉淀输入契约、脚本入口、验证命令和失败恢复。Skill 在这里是一套可复用的操作说明，不会让缺失数据自行变正确。

准备按时运行时，继续阅读[定时任务](/skills/automations/scheduled-tasks/)，重新确认实际运行环境、数据来源、时区、失败处理与人工复核。本案例没有配置任何定时任务；先证明手动运行可靠，再决定怎样采集、保存和发布，避免把同一错误每天自动重复。
