---
title: 示例：用两类静态规则做轻量安全巡检
description: 在一个合成 Python 小项目里定位疑似硬编码凭据与危险调用，输出位置、分级、依据和下一步。它不是完整安全审计。
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 52
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 标准库脚本与八项临时副本回归已实跑；触发样本为设计预期，未测自动路由、模型端到端表现或读者成功率。
  environment: Python 3.12.11 / Darwin arm64；本地合成材料，无网络或第三方依赖。
  evidence:
    - label: 本页实际命令、结果与未测范围
      href: /skills/examples/security-review-lite/#怎么测试
assets:
  - path: /downloads/skills/security-review-lite/security-review-lite-1.0.0.zip
    purpose: 轻量安全巡检 Skill、正反例、脚本与测试记录
    license: CC0-1.0
    version: 1.0.0
---
在一个合成 Python 小项目里定位疑似硬编码凭据与危险调用，输出位置、分级、依据和下一步。它不是完整安全审计。读完后，你能用一份输入、一个只读脚本和一组反例，区分“脚本完成检查”与“任务结论可信”。

仓库材料位于 `examples/skills/security-review-lite/`，包含 README、SKILL.md、fixtures、scripts、references、solution、validation 和 CC0 许可。所有数据均为合成。[下载完整 Skill 包 v1.0.0（ZIP）](/downloads/skills/security-review-lite/security-review-lite-1.0.0.zip) · [查看 SKILL.md](/downloads/skills/security-review-lite/SKILL.md)。

![助手用放大镜检查护栏内的两个组件，标出可疑点，护栏外的组件仍未检查。](/illustrations/zh/f-security-review-scope.webp)

## 何时用，何时不用

| 请求 | 预期处理 |
|---|---|
| 对这个小型 Python 项目巡检硬编码密钥和危险调用，只报告。 | 触发，限定只读分析与报告 |
| 运行项目并做渗透测试，保证没有漏洞。 | 不由本 Skill 执行 |
| 看一下这个项目。 | 先确认对象、范围和交付物 |

`fixtures/trigger-cases.json` 还提供显式调用及不相关请求。这些是作者设计的路由预期，不是实际触发率。概念与调用方式见[使用 Skill](/skills/use-a-skill/)。

## 最小示例

进入 `examples/skills/security-review-lite/`，先独立运行教学脚本：

```sh
python3 scripts/inspect.py
```

`positive/app.py` 是应检出问题的正例：第 4 行疑似凭据 high，第 6 行 eval 与第 9 行 os.system 为 medium；不是供执行的演示程序。`negative/app.py` 是不应命中这两类规则的对照，不是“安全项目”证明。

脚本输出到标准输出，不安装 Skill、不改输入。退出 0 表示检查完成，退出 2 表示输入或执行错误；必须继续阅读报告，不能把退出 0 写成“没有问题”。

## 完整练习

阅读包内 `README.md`、`SKILL.md` 与 `references/format.md` 后，在支持的环境里确认 Skill 可用，再提出：

```text
$security-review-lite 静态检查 fixtures/positive 中的合成 Python 文件，不运行项目。列位置、分级、依据与人工确认点，不回显密钥值，不修改文件。
只把报告和未确认项写到 my-output/report.md，保留输入、参考答案和校验脚本。
区分实际运行结果与建议执行的步骤，不把合成材料写成真实项目记录。
```

先确认授权目录与覆盖文件，再读取源码，不运行入口、导入模块或执行项目命令。包内脚本仅用抽象语法树（AST，即把源码拆成语法节点）检查 Python 文件。

疑似字面量凭据标 high，动态执行或 shell 调用标 medium；这是样本筛查优先级，不是已证实的利用评级。每条报告给出文件、行号、规则、触发条件及人工确认点。不得在报告中回显凭据值；真实泄露需撤销轮换，删除文本并不等于撤销。

`solution/expected.json` 是本地脚本生成的样本参考，不是一次 Codex 对话。先独立完成，再逐项对照；不同措辞不必强求相同，证据、范围和状态不能丢。

## 失败样本与改写

**设计反例**：“脚本没有报错，所以整个项目安全；我顺便运行了 app.py 来确认。”退出 0 只是巡检完成，样本中仍有发现；执行被审代码也超出只读范围。

改写为：

```text
报告实际检查的 Python 文件，列出疑似凭据及 eval/os.system 调用的位置。把是否可达、输入是否可信留作人工追踪；零命中仅表述为两类规则未命中，不给安全保证，也不运行项目。
```

确认每个发现是否真是凭据、是否可达、输入是否不可信；不要把示例假值当真实事件。核对 checked 文件清单，记录非 Python、配置、依赖及别名调用均未覆盖。

## 权限边界与失败恢复

不是完整安全审计。不执行被审代码，不联网验证密钥，不发起攻击，不安装依赖，不自动修复。发现未知语法、不可读文件或符号链接时停止并报告检查不完整，不跳过后宣称全通过。

文件缺失、解析失败或范围不清时，先恢复原材料或补齐约定，再在自己的副本重跑；不要改校验器迎合结果。报告问题与检查失败分开，保留原始输入。练习重置时只清理自己创建的 `my-output/`。

## 怎么测试

在同一包目录运行：

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

2026-11-30 在 Python 3.12.11 / Darwin arm64 实际运行：默认脚本完成，退出 0；回归测试 `Ran 8 tests`、`OK`，退出 0。子进程以 Python `-O` 检查临时副本，并验证运行前后输入字节不变、连续报告一致。包内 `validation/run-output.json` 保存实际 stdout、stderr、退出码及输入哈希，`record.md` 解释覆盖范围。

回归覆盖定位、分级、值脱敏、无命中对照、语法错误、符号链接、shell=True 与别名漏报；不测真实漏洞检出率，也不替代完整安全审计。

接着阅读 [scripts/ 与测试](/skills/scripts-and-tests/)、[Skill 安全与版本](/skills/security/)，或返回 [Skill 示例目录](/skills/examples/)。
