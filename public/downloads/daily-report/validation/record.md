# 本地验证记录

日期：2026-11-30。环境：Darwin / arm64，Python 3.12.11，Node v22.16.0。仅标准库；所有输入为离线合成快照。以下是作者真实执行，不是模型对话、读者实测或真实仓库运行。

## 实际运行

命令均在 daily-report 练习根目录；逐条完整参数、stdin、stdout、stderr、退出码见 run-output.json。临时路径是执行时的真实路径，临时副本在检查结束后删除，不是下载链接。

| 命令 | 实际结果 |
|---|---|
| `python3 scripts/make-fixtures.py` | `fixtures: 3 written`，退出 0，生成随包 3 个 JSON |
| `python3 scripts/make-fixtures.py --output <本次临时目录>/regenerated` | `fixtures: 3 written`，退出 0，与随包三个 JSON 字节一致；实际路径见 JSON |
| `python3 scripts/generate-daily.py starter/snapshot.json` | 完整输出与 solution/daily.md 一致，提交 2、CI 2（1 成功 1 失败）、开放 PR 2，退出 0 |
| `python3 scripts/generate-daily.py starter/failures/empty.json` | 完整输出与 solution/empty.md 一致，零计数且无 CI 不推断通过，退出 0 |
| `python3 scripts/generate-daily.py starter/failures/bad-timestamp.json` | stdout 为空，stderr 为 `ERROR format: invalid snapshot`，退出 2 |
| `python3 scripts/generate-daily.py starter/no-such-file.json` | stdout 为空，stderr 为 `ERROR input: cannot read snapshot`，退出 1 |
| `python3 validation/check.py` | `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)`，退出 0 |

另用临时程序和报告副本实际运行 --program / --report 选项，输出同样 PASS，退出 0。将临时报告“提交数：2”改成“提交数：3”后再跑，输出 `result: FAIL: submitted report mismatch`，退出 1。随包参考答案没有被改错。

## 独立性与覆盖

校验器不导入 generate-daily.py，不共用统计函数。固定样本用同一 +08:00 时区字符串独立筛选 ID；参考实现使用带时区 datetime。检查器的字符串比较仅针对固定 fixture，不是通用时间算法。另以 UTC 表示相同下界时刻，实际验证输出不变。

19 个程序用例：正常、空数据、乱码、缺文件、坏 JSON、坏 UTF-8、无时区、无效日期、非法时区偏移、重复 ID、错误 CI 枚举、错误 draft 类型、缺字段、多字段、倒置/相等窗口、窗口外坏行、UTC 等价下界、pending CI、Markdown 转义。fixture 重建和哈希检查另计。

人工核对依据：a100001 等于下界纳入，a100004 等于上界排除；PR 22 state=open 且 draft=true。ci-102 为 failure，只能提示看日志，不能推断失败原因。快照数据没有被引用为真实开发活动。

## 页面改写与全站链接检查

页面基线、改写后及副本回退测试见 VERIFICATION.txt 和 editorial-run-output.json。原薄案例哈希保留于 VERIFICATION.txt；当前正式页面保持完整改写状态。

在手册仓库根目录实际运行 `node scripts/check-doc-links.mjs`，退出 1。完整输出见 links-output.txt；当次共 11 个缺失引用，全部为待生成插画，其中 a1 只有 a1-daily-report-gate.webp 与 a1-codebase-path.webp。本次输出未列出 a1 正文内链或材料 README 链接错误。其他 worker 的待生成图片不在本工作包修改范围。

## 尚未验证

没有运行整站构建、翻译、教学包 ZIP 打包或任何产品客户端；没有真实平台接入、定时任务、报告发送和读者计时。校验通过不意味着支持任意 Git/CI/PR 导出；实际接入时应先重新确认数据契约。本次未生成图片，只有 temp/img/a1.json 提示词待主控处理。
