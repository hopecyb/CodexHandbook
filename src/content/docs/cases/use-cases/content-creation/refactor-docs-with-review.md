---
caseCategory: development
directoryOrder: 75
contentType: case
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: 一页中文、两份故意出错的译文、离线校验脚本和逐页复核参考
    license: CC0-1.0
    version: 1.0.0
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: Darwin arm64，Python 3.12.11 标准库。
  summary: 仅翻译漂移练习实跑。坏例退出 1，逐页复核后退出 0；三个回归测试通过。文档站构建步骤是示例，未做独立译审或客户端实测。
  evidence:
    - label: 离线检查命令、预期失败与实际结果
      href: /downloads/translation-drift/validation/run.md
title: 带审查地重构文档站
description: 小步重构 Astro/Starlight 文档站；用一页中文、两份译文练习标记过期、修正文和验证共享下载。
---

本案例演示**内容工程**类任务：多文件 Markdown、侧边栏配置、构建验证。技术栈与本手册类似，但场景可迁移到任意静态站。

只想练习更新译文？直接跳到[一页两译的离线实操](#translation-drift)，不需要先搭文档站。

## 元数据

| 项 | 值 |
|---|---|
| 领域 | 内容创作 / 文档工程 |
| 入口 | CLI 或 IDE |
| 风险 | 中（大量链接与导航） |
| 时长 | 1～3 小时（视规模） |

模板说明：[案例模板](/cases/use-cases/case-study-template/)

## 背景

文档站新增一章后，需要：

1. 更新 `astro.config` 侧栏 slug
2. 修正文内相对链接
3. `npm run build` 零错误

人工易漏 slug；适合 Agent **按清单执行 + 构建验收**。

## 准备

- [ ] 干净 git 分支
- [ ] 本地能跑通 `npm run build`
- [ ] 列出新增页面路径与目标 sidebar 位置

## 任务 prompt（示例）

```text
目标：为 12-reference 新增 environment-variables.md 并接入侧栏与 index 链接。
约束：只改 src/content/docs 与 astro.config.mjs；不升级依赖。
验收：npm run build 成功；无死链。
步骤：先改 config，再写 md，最后更新 12-reference/index.md。
```

## 执行要点

- **先 config 后内容**：避免 build 报 missing slug
- 每批 3～5 文件 commit，便于 review
- 用 [探索—计划—执行—验证](/cases/workflows/explore-plan-execute-verify/)

## 检查

- [ ] 侧栏每一项 slug 有对应文件
- [ ] 站内链接用相对路径规范
- [ ] build 日志无 Starlight 警告（若团队要求零警告）

<a id="translation-drift"></a>

## 改了中文源文，怎样让其他语言不再教旧步骤？

中文购物车讲义刚把“改原件”改成“先复制、只改副本”，下载清单也升到了 v2。英文读者依旧会改坏原件，日文读者则会在最后一步点到不存在的清单。两页都能构建；译文上写着 `reviewed`，也只代表上次有人看过。

<figure class="workshop-illustration">
  <img src="/illustrations/zh/translation-drift.webp" srcset="/illustrations/zh/translation-drift-560.webp 560w, /illustrations/zh/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="三张带有不同印记的卡片，用线连到源文件夹与下载托盘；放大镜正沿着连接处核对。" loading="lazy" decoding="async">
  <figcaption>版本标记能提醒你去查；教读者改哪个文件、到哪里下载，还得沿正文核对。</figcaption>
</figure>

[下载一页两译离线练习（ZIP，v1.0.0）](/downloads/translation-drift/translation-drift-1.0.0.zip)。解压后在有 `drift.py` 的目录打开终端；只需 Python 3.10+，约 20–30 分钟。以下命令逐条运行，Windows 可把 `python3` 换成 `py -3`。

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

第一条只建新的 `work/`，保留输入原件。第二条应退出 **1**：英文报 `EDIT_TARGET`，日文报 `DOWNLOAD`，两份均报 `REVIEW`。对比 `input/zh-before.md.txt` 与 `work/zh.md`，区分“改了操作对象”和“换了清单”两件事。第三条把两份过期译文标成 `stale`，**保留旧的 `source_revision`**；改标签不是改译文。

| 改哪一页 | 在副本里只改这一处 | 复核动作 |
|---|---|---|
| `work/en.md` | 第 2 步的 `starter/cart.js` → `work/cart.js` | 按译文读一遍：是先复制，再只改副本吗？不要遗漏“只”，更别把原件写成修改目标。 |
| `work/ja.md` | 下载目标 `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | 共享文件不加语言前缀。打开 `work/public/downloads/cart-check-v2.txt`，确认它确实是新版清单。 |

先修英文，运行 `python3 drift.py check`：目标错误消失，但 `stale` 应保留。人工逐句核对后，一次只确认一个语言；日期换成实际复核日：

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# 此时才修日文，并打开清单复核。
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

中间应是 `en: OK`、日文仍红，退出 **1**；最后才是 `en: OK`、`ja: OK`，退出 **0**。两次审核各自更新 `source_revision`、`translation_status` 和 `reviewed_at`。保存红绿输出与两处正文差异。跳过修复就运行 `review` 会失败，也不应靠批量刷新版本号“消红”。

**不要让绿灯替人读译文。** 比如把英文 “only” 改成 “never”，路径没变，校验器仍可能通过。它只核对这份练习的路径、链接和复核记录。包内 `reference/` 有两份参考结果；`python3 test_drift.py` 可在临时目录独立重演，不碰你的副本。迁移回本站时，把“列出受影响的页面 → 标过期 → 修正文并人工复核 → 逐语言确认”带回去，而不是把练习脚本拿来给全站译文盖章。

## 失败恢复

| 问题 | 处理 |
|---|---|
| Sidebar slug 报错 | 对照 astro 文档改 slug 或补 md |
| 死链 | `grep` 目标路径；改链接或补页 |
| 构建 OOM | 分批改；本地加 Node 内存 |

## 复盘

- 第三次同类「新章+侧栏」应沉淀为 Skill
- ROADMAP 勾选完成项，避免文档与计划脱节

## 参考来源
- 本仓库实际 M2 文档迭代流程
