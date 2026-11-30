---
title: 修复 Bug：从哪里开始
description: 选择诊断、复现或合并审查入口，完整修复案例统一维护在带验证的 Bug 修复页。
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: 已收束为导航入口并核对权威案例路径；本页不重复维护可运行材料或声称重新验证权威案例。
---

这是一页短入口。**权威完整案例在[带验证的 Bug 修复](/cases/use-cases/software-development/fix-a-bug-with-verification/)**：任务简报、起始代码、逐阶段提示词、红绿测试与失败恢复都在那里统一维护。本页不重复步骤和测试数值。

## 按当前状态选择入口

| 你现在的情况 | 下一步 |
|---|---|
| 只有“结果不对”，还没有稳定复现 | [先诊断再修复](/cases/workflows/diagnose-before-fixing/) |
| 已能复现，准备定位与修复 | [带验证的 Bug 修复：权威完整案例](/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| 不熟悉相关模块 | [理解代码库](/cases/understand-a-codebase/) |
| 测试偶发失败，结果不稳定 | [运行测试](/guide/quality/run-tests/) |
| 已完成修复，准备合并 | [审查 PR](/cases/review-a-pr/) |

进入完整案例后，保留原件，在同一个工作副本中复现失败、完成最小修复并验证恢复。若没有复现红灯，先核对输入和测试，不把一次绿灯当成修复证据。
