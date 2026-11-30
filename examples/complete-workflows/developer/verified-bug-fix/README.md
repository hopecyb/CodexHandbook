# 带验证的 Bug 修复

这个案例用 Node.js 内置测试演示完整证据链：先证明起始代码失败，再做最小修复，最后证明同一组测试通过。

## 目录

```text
verified-bug-fix/
├── brief.md
├── starter/      # 故意保留 Bug，练习从这里开始
├── prompts/      # 探索、修复、Review 三段提示词
├── solution/     # 独立可运行的参考答案
└── validation.md
```

## 核对随仓库提供的原件与参考答案（选做）

从仓库根目录运行：

```bash
# 预期失败：3 个测试中 1 个失败
node --test examples/complete-workflows/developer/verified-bug-fix/starter/cart.test.js

# 预期通过：3 个测试全部通过
node --test examples/complete-workflows/developer/verified-bug-fix/solution/cart.test.js
```

第一条命令返回非零状态是案例设计的一部分，不代表仓库测试损坏。

## 练习方式

[开发者路径配套材料](path-materials/README.md)提供代码阅读、修复审查与交接模板，以及作者填写的参考和本次测试记录。它们配合本目录代码使用，不是另外一套练习。

1. 阅读 [`brief.md`](brief.md)，不要先看 `solution/`。
2. 在此练习根目录运行 `test ! -e work && cp -R starter work`；如果已有 `work/` 就沿用它，从头练请另取干净目录。
3. 运行 `node --test work/cart.test.js` 保存红灯，再用 [`prompts/01-explore.md`](prompts/01-explore.md) 只读定位根因。
4. 用[修复提示词](prompts/02-fix-and-verify.md)只改 `work/cart.js`，重跑同一条命令并保存绿灯。
5. 用 Review 提示词检查是否通过修改测试“伪造绿灯”。
6. 最后与 `solution/` 对照。

对应教程：[案例：带验证的 Bug 修复](../../../../src/content/docs/cases/use-cases/software-development/fix-a-bug-with-verification.md)。

Windows PowerShell 首次创建副本用 `Copy-Item starter work -Recurse`（已有 work 就停止，不要覆盖）。完整案例在每一步同时给出 Bash 和 PowerShell 命令。若要独立验证 Windows 路线，在本目录运行 `.\verify-windows.ps1`。它只在新建的系统临时目录修改文件、保存三次测试和两份 diff，遇到非预期结果则抛错；结束时自行检查脚本打印的目录。此入口不是一次已完成的 Windows 测试记录。

另一道练习用 `node prepare-agent-import.mjs init claude` 或 `init cursor` 生成临时购物车项目和迁入前快照。它不读取本机的个人 Agent 配置、不执行导入。步骤见[从 Claude Code 或 Cursor 迁入 Codex](../../../../src/content/docs/guide/choose-your-client.md#agent-import)。
