# 共享规则维护与任务预算练习

v1.0.0，CC0。先读 brief.md。Python 3.10+，仅标准库，不联网、不调用 Codex、不读取账户。

- starter/：故意矛盾的规则、规则登记表、任务预算与四条合成运行记录。
- prompts/：盘点、精简、预算复核三段提示词。
- solution/：精简规则、规则处置登记、变更记录与参考周报。
- templates/：可复制 CHANGELOG、PR 检查清单、周报。
- validation/：脚本、输入哈希、实际脚本执行记录。脚本检查固定教学约定，不判断模型是否服从指令。

在本目录运行：

```sh
python3 validation/check.py --rules starter/rules.json
# 预期失败：FAIL: conflicting active rules: R02/R03，退出码 1
python3 validation/check.py
# 参考结果：PASS: rules=6 active=3; T01=stop T02=accepted T03=stop，退出码 0
python3 validation/check.py --self-test
# 自检规则冲突、缺失迁移信息、各预算阈值与未知值分支
```

页面见手册的“共享指令与 Skill 的维护”和“成本与用量护栏”。当前源材料在仓库目录内，尚未提供下载 ZIP；打包后应保留整个目录结构。

仅在本手册仓库内可额外运行 `node examples/complete-workflows/team/shared-instructions/validation/check-pages.mjs`（从仓库根目录），复查两页元数据与图片提示词结构；它依赖仓库现有 Node 模块，不是解压练习包的独立脚本。
