---
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: 交付判断题已与练习会议中 M04 的原话核对；提供两种选择及逐项理由。
  evidence:
    - label: 会议行动项原始记录
      href: /downloads/meeting-actions/starter/notes.md
title: 完成定义
description: 团队与个人共用的完成清单思路。
sidebar:
  order: 60
---

“完成定义”的意思很直接：提前说明做到什么程度，才算这次真的完成。

如果没有这一步，常见情况就是：

- 你觉得还差一点
- Codex 觉得已经做完
- 双方都没有错，只是标准没对齐

<span id="delivery-verdict"></span>

## 这份结果你会直接交付吗？

你正准备把[会议行动项](/cases/workflows/artifact-first-work/#meeting-actions)发给团队。下面是原文和待发的一行。**先选一个判断，再点开该选项看理由。**

<figure class="workshop-illustration">
  <img src="/illustrations/zh/delivery-verdict.webp" srcset="/illustrations/zh/delivery-verdict-560.webp 560w, /illustrations/zh/delivery-verdict.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="一份尚未寄出的信封、两张并排的选项卡和一支还没有落下的笔。" loading="lazy" decoding="async">
  <figcaption>先用原话核对待发的那一行，再选你的决定。</figcaption>
</figure>

> M04 陈屿：小卡如果要印，可能请林舟问印厂；他今天没来，还没答应。

| 事项 | 状态 | 负责人 | 期限 | 依据 |
| --- | --- | --- | --- | --- |
| 询问印厂 | 已承诺 | 林舟 | 未定 | M04 |

<details name="delivery-choice">
<summary>直接交付，这一行已经注明依据</summary>

先别发。编号证明能找到这句话，并不证明表里的判断正确。陈屿说“可能请”，林舟没有在场；把他的名字写进“已承诺”，团队就可能误以为印厂已经有人联系。

</details>

<details name="delivery-choice">
<summary>退回修改，这一行还不能当成承诺</summary>

你的判断有原话支持。把状态改为“待确认”、负责人和期限都写“未定”，保留 M04；下一步写“若决定印制，再向林舟确认是否接手”。不必删掉这个线索，也不必替他答应。

</details>

## 为什么这一步重要

很多返工，问题都出在“完成”的标准一开始没说清楚。

例如：

- 是只要文案改了就行，还是还要页面预览正常？
- 是只要跑通构建，还是还要手工验证按钮可点击？
- 是只要功能能用，还是还要补充说明文档？

这些如果不提前说清楚，最后就很容易各说各话。

个人最小完成定义示例：

- [ ] 差异已审
- [ ] 验收标准逐条勾选
- [ ] 测试或手工验证完成
- [ ] 无密钥进入仓库
- [ ] 需要跟进的问题已记下

团队版将在后续治理里程碑扩展。

## 常见误会

### 1. 完成定义不一定很正式，也不一定很复杂

第一阶段，哪怕只写三条也有用：

- 改哪里
- 怎么验收
- 什么情况算没做完

### 2. 它和“目标”不是一回事

可以这样区分：

- **目标**：你想要什么结果
- **完成定义**：怎样证明这个结果已经达到

比如：

- 目标：修复首页按钮文案
- 完成定义：只改首页；按钮文案变成新版本；页面预览正常

### 3. 不需要每次都写很长

不用。

写清楚比写很长更重要。

## 一个简版模板

先用这版也可以：

```text
完成标准：
1. 只修改指定范围
2. 结果符合我给出的要求
3. 验证步骤完成，并告诉我如何检查
```

“完成定义”主要是把“做到什么程度才算做完”讲清楚，免得你和 Codex 的判断不一致。
