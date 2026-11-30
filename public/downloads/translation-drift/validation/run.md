# 离线运行记录

2026-11-30，Darwin arm64，Python 3.12.11，标准库。作者从一份新的临时工作目录开始，只在工作副本修正文、逐语言确认。不是独立译者验收或模型运行记录。

| 步骤 | 退出码 | 观察 |
|---|---:|---|
| `python3 drift.py init` | 0 | 生成工作副本，不改输入。 |
| `python3 drift.py check` | 1 | en 报 EDIT_TARGET、ja 报 DOWNLOAD；两者都是旧版 reviewed@7fc9906，当前源为 6f31eba。 |
| `python3 drift.py mark-stale` | 0 | 两份改为 stale，但都保留 7fc9906。 |
| 还没修英文就 `python3 drift.py review en --date 2026-11-30` | 1 | 输出 review withheld，指出 starter/cart.js 应为 work/cart.js。 |
| 只修 en 的编辑目标，`python3 drift.py check` | 1 | 英文内容错误消失，只剩 REVIEW stale。 |
| 复核英文后运行同一条 en review 命令，再 `check` | 0 / 1 | en: OK；ja 仍为 DOWNLOAD 和 REVIEW stale。 |
| 只修 ja 的前缀，再 `python3 drift.py review ja --date 2026-11-30` | 0 | ja 对应的复核版本更新为 6f31eba。 |
| `python3 drift.py check` | 0 | en: OK；ja: OK。 |

`python3 test_drift.py`：3 个测试通过。测试另行修改中文，确认两份 reviewed 都会因 revision 变化被重新列出；缺下载时中止，已有 work 不覆盖。复核是否准确传达“只改副本”仍要人工读句子；脚本不理解自然语言。
