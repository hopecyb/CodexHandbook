# 验证说明

2026-11-30，作者在 macOS、Node.js v22.16.0、Python 3.12.11、Git 2.54.0 实跑：

```sh
python3 validation/check.py
```

实际结果：baseline 4 败；修改后 4 过；回滚后 4 败；冲突 B 检查退出 1；恢复后 4 过。校验脚本最终输出 `result: PASS; starter hashes unchanged; rollback restored baseline`，自身退出 0。

完整 stdout、stderr、命令、输入和退出码见 validation/run-output.json；四类产物路径与恢复状态见 VERIFICATION.txt。输入 SHA-256 见 validation/input-manifest.json，脚本验证原件前后未改。

脚本只检查随包固定样本，临时副本在结束时清理；重新运行会更新本地执行记录。它不验证读者交付、自然语言审查质量、真实多 Agent 并行操作或远程 CI。Windows 与浏览器未实测。合并前还需人工审查路径归属、意见分级和 diff。图像、ZIP 下载与多语言同步由发布者另行处理。

## 补充检查

作者重新打开了本目录全部文件，并实际运行每个 `.mjs` 的 `node --check`、`ROLLBACK.sh` 的 `sh -n`；用 Python AST 解析校验器，用 JSON 解析器检查所有记录，均通过。三篇正文的 frontmatter 已通过仓库 `handbookSchema` 校验；未运行整站构建。

另在临时副本实际执行 README 的准备命令：清洗测试起点退出 1；逐模块接收参考实现后各 1 过，集成命令 4 过、退出 0。故意改动临时 starter 后再次运行校验器，退出 1 并报告 `starter differs from recorded input hashes`；原始目录未改。
