# 翻译漂移：同一份购物车讲义，两种不同的错误

v1.0.0 · 20–30 分钟 · Python 3.10+ 标准库。离线完成，不用账号、模型或站点构建。练习 A 的读者会改错原件，练习 B 的读者拿不到清单；有人把两页都标成了“已审核”，但那是上一版的审核。

## 从坏到好

解压后打开本目录（能看到 `drift.py`）。下面使用 `python3`；Windows 如果使用 Python Launcher，将命令开头换成 `py -3`。按行运行；中间的退出码 1 是刻意保留的红灯。

1. `python3 drift.py init`：新建 `work/`，已有目录则退出 2，不覆盖。对照 `input/zh-before.md.txt` 与 `work/zh.md`：原件改为副本，清单从 v1 换到 v2。包内的 `.md.txt` 是 Markdown 模板，实际编辑的是 `work/*.md`。
2. `python3 drift.py check` → 退出 1。英文第二步改错目录（`EDIT_TARGET`），日文给共享下载加了语言前缀（`DOWNLOAD`）；两份 `reviewed` 所对应的 revision 都落后。
3. `python3 drift.py mark-stale` → 两份设为 `stale`，旧 revision 不动。此时 `python3 drift.py review en --date 2026-11-30` 仍退出 1：校验器不会给已知错误盖章。
4. 用编辑器仅在 `work/en.md` 第二步把 `starter/cart.js` 改为 `work/cart.js`。重跑 `check`：英文只剩 `REVIEW stale`。逐句对照中文，确认先复制、只改副本，再取清单。复核后运行 `python3 drift.py review en --date 2026-11-30`。再跑 `check`：英文 OK，日文仍红。示例日期可换成实际复核日。
5. 用编辑器仅在 `work/ja.md` 去掉下载路径的 `/ja`，实际打开 `work/public/downloads/cart-check-v2.txt` 对照清单。复核正文后运行 `python3 drift.py review ja --date 2026-11-30`。最后 `python3 drift.py check` → `en: OK`、`ja: OK`，退出 0。
6. 保存两次 `check` 的输出、改动的行、复核人和日期。想重做时另取一份解压目录。也可用 `python3 drift.py --work work-2 init` 创建另一副本，之后每条命令都加相同的 `--work work-2`。

## 如何判断已经完成

`reference/en.md.txt`、`reference/ja.md.txt` 是示例复核日的完整结果，仅在练习后对照。`python3 test_drift.py` 在系统临时目录重演红 → 一绿一红 → 全绿，再改中文并确认两份都重新过期；还会检查禁止覆盖和缺下载文件两种失败。它不读取或修改你自己的 `work/`。

只把这当一页讲义的窄检查器：它从中文和译文各取第 2 步里反引号括住的 JS 路径和一个 Markdown 下载链接，核对本地目标及复核元数据。任何新措辞、否定词、前置动作和其他语言质量都要人看；例如将 “only” 改成 “never” 未必触发脚本。7 位源指纹是练习的版本标签，不是翻译质量或真实性证明。退出 0 表示这几项通过；1 表示待修或待复核；2 表示输入或用法有误。文件都在本地，未开展独立译审。
