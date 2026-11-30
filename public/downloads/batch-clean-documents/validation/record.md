# 实际运行记录

日期：2026-11-30。作者自检，非真实 Codex 会话或读者测试。环境：Darwin arm64 / Python 3.12.11。仅标准库，无网络。

命令均从本案例目录执行。临时路径为本次实际测试目录，运行后已清理；可用新的空目录复现。

```sh
python3 solution/clean.py preview --plan /var/folders/65/9k8n7s1d7rdgmry47ctb9ydc0000gn/T/workpack-b-4bn_w_ip/preview.json
```

```text
PREVIEW PASS: 3 mappings; no documents written
```

退出状态：0。

```sh
python3 solution/clean.py apply --plan /var/folders/65/9k8n7s1d7rdgmry47ctb9ydc0000gn/T/workpack-b-4bn_w_ip/preview.json --output /var/folders/65/9k8n7s1d7rdgmry47ctb9ydc0000gn/T/workpack-b-4bn_w_ip/reproduced
```

```text
APPLY PASS: 3 documents; originals unchanged
```

退出状态：0。

```sh
python3 validation/check.py --output /var/folders/65/9k8n7s1d7rdgmry47ctb9ydc0000gn/T/workpack-b-4bn_w_ip/reproduced
```

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

退出状态：0。

```sh
python3 solution/clean.py rollback --output /var/folders/65/9k8n7s1d7rdgmry47ctb9ydc0000gn/T/workpack-b-4bn_w_ip/reproduced
```

```text
ROLLBACK PASS: generated directory removed; originals unchanged
```

退出状态：0。

恢复状态：临时产物目录已删除；随后默认校验通过，随包参考产物保留，输入哈希不变。

```sh
python3 validation/check.py
```

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

退出状态：0。

```sh
python3 validation/test_failures.py
```

```text
NEGATIVE PASS: edited/stale plan, invalid fields/date/ID, overwrite, changed/extra-output rollback rejected (exit 1 each)
ROLLBACK PASS: temporary output removed; input hashes restored/unchanged
```

退出状态：0。

负向子进程的退出 1 是预期拒绝；父测试断言通过后退出 0。具体失败构造见 test_failures.py 和 failure.md。

未验证：真实客户端交互、普通读者计时、第二位人工语义复核、浏览器和移动端视觉、站点构建、ZIP 打包与下载发布、其他语言同步。插画仅提交提示词，待主控生成。

## 页面与发布前检查

实际运行 `node scripts/check-doc-links.mjs`：退出 1。当时全仓报告 9 处待生成插画引用，其中本工作包为 b-chart-zero-baseline.webp、b-document-preview-gate.webp、b-balanced-evidence.webp；本工作包没有报告正文页面链接错误。其余属于并行工作包，未改动。该工具不核对锚点语义。

实际运行 `node --input-type=module` 内联检查：用 js-yaml 读取三页 frontmatter，调用 handbookSchema.parse，三页 SCHEMA PASS；同时确认 verification 锚点、首个二级标题前的图片位置与 temp/img/b.json 的三条提示词，PROMPTS PASS。退出 0。这不是站点构建。
