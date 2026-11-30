---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs: [code, tests, markdown]
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "起始示例已验证为 3 个测试中 1 个预期失败，参考答案已验证为 3 个全部通过；页面按红灯、根因、最小修复、绿灯、回归与人工审查组织证据链。"
  checkedAt: "2026-08-25"
title: 案例：带验证的 Bug 修复
description: 用可运行的折扣计算 Bug 完成红灯复现、根因定位、最小修复、绿灯回归和 diff 审查。
---

这不是一份把文件名换掉就算完成的提示词模板。你将使用仓库中的真实起始代码，先在副本里看到一个测试失败，再验证自己的修复能让同一组测试通过。

## 元信息

| 字段 | 内容 |
|---|---|
| 适用读者 | 开发者 |
| 客户端 | CLI 或 IDE（本地仓库） |
| 预估耗时 | 25–45 分钟 |
| 前置知识 | 会在终端运行一条 Node.js 命令；能阅读简单 JavaScript |
| 示例依赖 | Node.js 22.16+、Git（Windows 可用 Git for Windows）；无需安装 npm 包 |
| 原案例记录 | [参考起点与答案的历史运行摘要](/downloads/developer-path/run-record.json)；自己的副本需另行验证 |

## 1. 目标与背景

**业务背景：** 购物车 `calculateTotal` 接收折扣百分比。无折扣时结果正确，但传入 `10` 表示九折时，函数把 `10` 当成比例直接相乘，产生负数。

**目标：** 找到折扣计算错误，做最小修复，并用同一组测试证明问题从红灯变为绿灯。

**成功标准：**

- 起始测试稳定出现 1 个失败，断言显示“期望 36，实际 -360”
- 修复后 3 个测试全部通过
- 修复只改变折扣百分比换算，不重写购物车 API
- 能解释为什么“修复后绿灯”必须和“修复前红灯”一起保存

**不在范围：** 金额精度库、税费、货币换算、依赖升级和 UI。

![带验证的 Bug 修复工作流](/illustrations/zh/flow-bug-fix.webp)

图中最关键的是两条返回路径：相关测试失败时回到最小修复；全量回归或 diff 审查失败时回到根因分析。不要为了尽快变绿而删除断言或扩大改动。

<a id="powershell-cart"></a>

## 2. 准备材料：Bash 或 Windows PowerShell

从[手册仓库的练习目录](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix)取得代码。若从仓库根目录开始，先进入练习根目录：

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

让 Codex 打开这个练习目录（能看到 `brief.md` 和 `starter/`）。以下命令都在这里运行。第一次做，用一个全新的副本准备好工作文件；如果已跟随[开发者路径](/guide/learning-paths/developer/)建好 `work/`，沿用它，不重复复制。

**Bash（macOS / Linux）：**

```bash
# 首次练习；如果目录已存在，停止并检查上一次的记录。
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell（在同一个终端中完成）：**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| 目录 | 用途 |
|---|---|
| `starter/` | 带 Bug 的原件，保留不动，供前后比较 |
| `work/` | 你的副本：在这里复现、修改和验证 |
| `solution/` | 作者参考答案，最后才看；它的测试结果不算你的结果 |

先读 `brief.md`。如果上一次的 `work/` 已经改过，又想从头练，请另取一份完整练习目录，保留旧成果。

<figure class="workshop-illustration">
  <img src="/illustrations/zh/powershell-cart.webp" srcset="/illustrations/zh/powershell-cart-560.webp 560w, /illustrations/zh/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="购物车标记出现在同一组测试卡上，原件封存，两个测试槽分别显示叉和勾。" loading="lazy" decoding="async">
  <figcaption>红灯和绿灯都要测同一份工作副本，别用参考答案替自己的修复交卷。</figcaption>
</figure>

## 3. 第一步：复现红灯

在练习根目录测试尚未修改的副本，保留终端中的失败摘要：

**Bash：**

```bash
node --test work/cart.test.js > evidence/red.txt 2>&1
echo "red exit=$?"
cat evidence/red.txt
```

**Windows PowerShell：**

```powershell
node --test work/cart.test.js *> evidence/red.txt
"red exit=$LASTEXITCODE"
Get-Content evidence/red.txt
```

预期：命令以非零状态退出，3 个测试中 1 个失败。关键证据类似：

```text
Expected values to be strictly equal:

-360 !== 36
```

如果测试没有失败，先停下。检查是否误用了 `solution/`，并比较 `work/` 与 `starter/` 中的实现和测试是否相同。没有稳定红灯，就没有原问题的基线证据。

## 4. 第二步：只读探索

### 探索

```text
先不要修改文件。阅读：
- brief.md
- work/cart.js
- work/cart.test.js

请用不超过 6 条说明：
1. 哪个输入触发失败；
2. 期望值与实际值；
3. 百分比和比例在公式中的差异；
4. 最小修复应落在哪一行；
5. 哪些公开行为不能改变；
6. 修复后要运行哪些验证。
```

合格的根因解释应指出：调用方传入 `10` 表示 10%，实现却直接计算 `subtotal * 10`，缺少除以 `100` 的换算。

## 5. 第三步：计划并执行最小修复

```text
只修改 work/cart.js 中折扣百分比换算。starter/ 和 solution/ 保持原样。
不要更改函数名、参数、测试断言或文件结构，不要增加依赖。

修复后依次：
1. 从练习根目录运行 node --test work/cart.test.js；
2. 展示实际测试摘要；
3. 总结修改行及其原因；
4. 不要提交或推送 Git。
```

最小修复的核心是：

```js
const discount = subtotal * (discountPercent / 100);
```

不要通过把测试中的 `36` 改成 `-360` 获得绿灯，那只是在改写期望，并没有修复业务规则。

## 6. 第四步：验证绿灯

仍在练习根目录，重跑刚才失败的同一条命令，并对比原件：

**Bash：**

```bash
node --test work/cart.test.js > evidence/green.txt 2>&1
echo "green exit=$?"
cat evidence/green.txt
diff -u starter/cart.js work/cart.js
echo "implementation diff exit=$?"
diff -u starter/cart.test.js work/cart.test.js
echo "test diff exit=$?"
node --test starter/cart.test.js > evidence/original.txt 2>&1
echo "original exit=$?"
git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-after.txt
cmp evidence/starter-before.txt evidence/starter-after.txt && echo 'original unchanged'
```

**Windows PowerShell：**

```powershell
node --test work/cart.test.js *> evidence/green.txt
"green exit=$LASTEXITCODE"
Get-Content evidence/green.txt
git --no-pager diff --no-index -- starter/cart.js work/cart.js
"implementation diff exit=$LASTEXITCODE"
git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js
"test diff exit=$LASTEXITCODE"
node --test starter/cart.test.js *> evidence/original.txt
"original exit=$LASTEXITCODE"
$after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
if (Compare-Object (Get-Content evidence/starter-before.txt) $after.Hash -SyncWindow 0) { throw "Original changed" }
"original unchanged"
```

两条路线读的是同一份代码。绿灯应为 **3 过、退出 0**；实现 diff 应只改百分比换算（退出 1 表示有差异），测试 diff 应无输出、退出 0。打开 `evidence/original.txt`：原件重跑仍应 **2 过 1 败、退出 1**，两份原件的指纹也应与开始时相同。只看文件存在或退出码、没读断言和差异，都不算通过。

**验证范围：** 作者在 macOS/Bash 实跑上述链路；未在 Windows 上运行。Windows 读者可在练习根目录执行 `.\verify-windows.ps1`（需要 PowerShell、Node 和 Git）。它在全新的临时目录应用参考改动，逐项断言红灯、绿灯、diff 和原件指纹；脚本的成功不是你自己的修复通过，仍应保留上面的手工记录。

验证记录至少包含：

| 证据 | 要回答的问题 |
|---|---|
| 修复前失败命令 | 原问题能稳定复现吗？ |
| 失败断言 | 测试真的覆盖这个 Bug 吗？ |
| 代码 diff | 改动是否只触及根因？ |
| 修复后相关测试 | 同一个行为现在正确吗？ |
| 更大范围测试 | 是否破坏相邻功能？ |

这个练习目录只有一组测试；在真实项目中，还要按 `AGENTS.md` 运行 lint、类型检查和全量测试。

## 7. 第五步：Review

```text
审查这次修复，不要改文件。先列 findings，再给结论：
- 是否真的修复百分比换算，而不是放宽测试；
- 是否改变了函数签名或无关逻辑；
- 空购物车、无折扣和 10% 折扣是否都有覆盖；
- 还剩哪些金额精度风险不在本案例范围。
```

人工还要确认：没有额外依赖、调试日志、格式化整文件或 Git 操作。

## 8. 失败与恢复

| 问题 | 处理 |
|---|---|
| 起始测试不失败 | 核对运行的是 `work/cart.test.js`；保留已有改动，从一份未改过的原件另开练习 |
| 修改测试后变绿 | 把副本测试与原件逐行比较，恢复副本的原断言，只修复 `work/cart.js` |
| 相关测试仍失败 | 对比失败值，检查是否把 `/ 100` 放错位置 |
| 全量测试出现新失败 | 回到根因分析，检查公开行为和改动范围 |
| 测试偶发失败 | 先稳定测试环境，不能把一次绿灯当证据 |

## 9. 从练习迁移到真实仓库

把示例路径替换成你的文件，但保留证据结构：

```text
目标：修复【可观察的错误行为】。
复现命令：【精确命令】；当前稳定失败为【关键断言】。
范围：只修改【实现文件】和必要测试；不做重构或依赖升级。
验收：原失败测试通过；新增边界测试通过；【全量命令】通过；diff 无无关改动。
权限：不得 push、发布或修改生产数据；需要额外权限时先停下说明。
先只读定位根因和风险，等我确认计划后再改。
```

## 10. 沉淀

- 若此类 bug 重复出现，在 `AGENTS.md` 加一条约定
- 可提取 `regression-guard` Skill：强制记录红灯、绿灯和回归证据
- 将高频边界测试加入 CI，而不是只保留在对话里

## 11. 相关章节

- [先诊断再修复](/cases/workflows/diagnose-before-fixing/)
- [开发者学习路径](/guide/learning-paths/developer/)
- [运行测试](/guide/quality/run-tests/)
- [审查差异](/guide/quality/review-diffs/)
- [定义完成标准](/prompts/define-done/)
