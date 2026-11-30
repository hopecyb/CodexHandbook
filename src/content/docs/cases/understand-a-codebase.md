---
caseCategory: development
directoryOrder: 60
contentType: case
title: 理解代码库：画出可核对的请求主路径
description: 在 20 个文件的合成 Python 项目中只读探索，用文件行号、输入输出和反例纠偏验证请求到响应地图。
audiences: [developer, beginner]
task: codebase-tour
casePreparation: repository
level: beginner
estimatedMinutes: 60
outputs: [markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 20 文件合成项目、参考地图、3 条必需引用和 8 项请求测试已本地核对；未验证真实仓库、网络部署或模型理解成功率。
  environment: Darwin / arm64，Python 3.12.11；标准库离线请求模拟，无第三方依赖。
  evidence:
    - label: 查看本页实际运行记录
      href: "#实际运行记录"
prev:
  link: /cases/
  label: 选择实战任务
next:
  link: /cases/workflows/explore-plan-execute-verify/
  label: 探索—计划—执行—验证
assets:
  - path: /downloads/codebase-tour/codebase-tour-1.0.0.zip
    purpose: 20 个文件的合成项目、参考路径地图、引用核对脚本与反例
    license: CC0-1.0
    version: 1.0.0
---

第一次接手一个项目时，目录树能告诉你“有哪些文件”，却不能证明“请求经过哪些文件”。这页用一个 20 文件的合成小项目练习只读探索，交付一张从请求到响应的主路径地图，让别人能沿着代码复查，而不是相信一段听起来合理的架构介绍。

目标读者是能阅读少量 Python、但还不熟悉这个项目的开发者。预计 45—75 分钟，为编辑预估，尚未经过读者计时。运行参考命令需要 Python 3.10+；不安装依赖，不连接网络，也不需要先理解所有文件。

![放大镜沿相连的模块追踪一颗小球经过的路径，旁边未连接的模块保持暗色](/illustrations/zh/a1-codebase-path.webp)

## 最小示例

打开 `examples/complete-workflows/developer/codebase-tour/starter/mini-service/`，在该目录执行：

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
```

这条命令模拟一个任务查询请求。输入来自标准输入，输出为一行 JSON，正文应包含 `T01`“检查灯塔”和 `T04`“整理索引”，业务状态 `status` 为 `200`，进程退出 `0`。它不启动浏览器、监听端口或真实 HTTP 服务。

`PYTHONDONTWRITEBYTECODE=1` 用来避免 Python 在输入项目里写字节码缓存。这里的“只读”不仅是不改函数，也包括不在原项目补配置、安装依赖或生成临时文件。自己的地图写在练习包的 `my-output/`，不写回 `starter/`。

这次练习要回答的最小问题是：为什么 `team-a` 得到 T01、T04，却没有得到 T02、T03？如果答案只有“因为服务层负责处理”，还不足以指导修改。合格答案应指出过滤表达式、数据来源、调用方以及返回输出的位置。

## 材料与交付约定

[查看材料 README](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/developer/codebase-tour/README.md)。也可[下载完整练习包 v1.0.0（ZIP）](/downloads/codebase-tour/codebase-tour-1.0.0.zip)。所有请求、任务标题与模块均为教学合成，许可见材料 `LICENSE.md`。

```text
codebase-tour/
├── README.md、LICENSE.md、brief.md
├── starter/mini-service/       # 恰好 20 个项目文件
│   ├── app/                   # 入口、路由、处理器、业务、数据访问
│   ├── data/tasks.json
│   ├── tests/test_flow.py
│   └── README.md
├── prompts/01-explore.md、02-map.md、03-verify.md、04-correct.md
├── solution/map.md、wrong-map.md
└── validation/check.py、anchors.json、input-manifest.json、record.md
```

`starter/mini-service/` 才是陌生仓库的边界，不要把教材的 `solution/` 当成项目实现。先完成自己的地图，再读参考答案。需要运行命令时确认当前目录；项目内的命令和练习包根目录的校验命令并不相同。

交付 `my-output/map.md`，包含入口、七步左右的主路径、文件行号、数据筛选、失败分支、旁支与未确认问题。行号相对于 `starter/mini-service/`，例如 `app/router.py:10`。不要把行号当装饰：每个重要跳转应能定位到真实调用或导入。

## 完整练习

### 1. 从运行方式找到入口，而非从目录名猜入口

将 `prompts/01-explore.md` 交给 Codex，或使用下面的短提示词：

```text
只读 starter/mini-service，不读 solution，先列出 20 个文件。
从 README 的 python3 -m app 找实际入口，追踪给定请求到 JSON 响应。
先给阅读顺序，再给 8 步以内主路径，每条调用边附文件:行和短代码片段。
没有看到调用就标待确认，不因 handler、memory、audit 的名字而补线。
不改源代码、不安装依赖、不启动网络服务，只在 my-output 写地图。
```

本例的运行方式是 `python3 -m app`。模块入口 `app/__main__.py:1` 导入 `cli.main`，第 3 行执行 `raise SystemExit(main())`。这一事实比“项目里存在一个叫 handler 的文件”更能决定探索起点。

接下来读 `app/cli.py`：它从标准输入读取 JSON，调用 `parse_request`，再调用 `dispatch`，最后序列化响应。看到函数定义不等于确认主路径，必须回到调用处核对参数与返回值；否则地图可能把同目录中的旧代码也串进去。

阅读目录可以帮助定位，但第一轮不必逐文件总结。把问题收窄到给定输入，先跟进确实执行的路径，再补异常分支。这样能够减少把“未来可能用到的组件”误写成“当前已经运行的组件”。

### 2. 交付一张能逐边复查的地图

继续使用 `prompts/02-map.md`：

```text
在 my-output/map.md 写给定请求的主路径，不修改输入项目。
覆盖入口、解析、分发、owner 校验、业务筛选、数据读取、响应封装与序列化。
每条调用边写出文件:行、短片段、输入和输出；主路径不超过 8 步。
解释 T01/T04 保留与 T02/T03 排除，说明至少两条失败分支。
把已读事实、推断、待确认分开；核实 legacy_handler、audit 是否真的被调用。
```

参考主路径为七步。下表不是目录职责表，而是以这次请求实际经过的位置为骨架：

| 步骤 | 证据位置 | 输入或状态怎样变化 |
|---|---|---|
| 入口 | `app/__main__.py:3` | 调用 `main()`，最终返回进程退出码 |
| 解析 | `app/cli.py:11`、`app/http.py:12` | JSON 文本成为 `Request` 对象 |
| 分发 | `app/cli.py:15`、`app/router.py:10` | 路径与方法通过后进入 `list_tasks` |
| 字段校验 | `app/handlers/tasks.py:8`、`app/validation.py:5` | query 中 owner 被限制为两个已知值 |
| 数据读取 | `app/services/task_service.py:5`、`app/repositories/memory.py:7` | 从配置指向的本地 JSON 读取任务列表 |
| 筛选与投影 | `app/services/task_service.py:6`、`:7` | 排除其他 owner 和归档项，按 ID 排序，只留下 id/title |
| 输出 | `app/responses.py:2`、`app/cli.py:16` | 字典封装状态和正文，再序列化到标准输出 |

要特别分清两个返回层次：`responses.response` 返回的是 Python 字典，`cli.main` 才将它转成 JSON 字符串。把“返回字典”写成“已发送网络响应”，会夸大本例实际实现。

完整参考地图 `solution/map.md` 为每一步补了调用片段和来源。它的作用不是要求逐字照抄，而是展示证据密度：别人看着地图应当能沿参数走一遍，而不是在几个模块名称间自行脑补连接。

### 3. 用具体记录解释业务规则

`data/tasks.json` 有四条合成任务：T01 与 T04 属于 `team-a`，没有归档；T02 也属于 `team-a`，但已经归档；T03 属于 `team-b`，没有归档。

主路径中的关键表达式在 `app/services/task_service.py:6`：

```python
visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
```

对这条请求，`owner` 是 `team-a`，因此 T02 因归档排除，T03 因 owner 不同排除。下一行将结果按 ID 排序，再投影为 id/title 两个字段；“投影”在这里是只保留要交给调用者的字段，不把所有原始字段原样返回。

数据访问模块虽然叫 `memory.py`，却每次用 `DATA_FILE.read_text` 读取 JSON。`app/config.py:3` 决定文件位置；名字中没有数据库不能证明无数据库，名字中有 memory 也不能证明有缓存，必须读实际实现。

### 4. 补上会改变路径的错误分支

一张只有成功路径的地图可以作为起点，但不足以说明排障入口。本项目至少需要区分以下情况：

| 输入 | 代码中的决定位置 | 业务状态 / 进程退出码 |
|---|---|---|
| JSON 无法解析或 query 不是对象 | `app/cli.py:12` 的异常分支 | `400` / `2` |
| 缺少 owner 或 owner 值不合法 | `app/handlers/tasks.py:9` 的异常分支 | `400` / `0` |
| 路径不是 `/tasks` | `app/router.py:6–7` | `404` / `0` |
| `/tasks` 使用非 GET 方法 | `app/router.py:8–9` | `405` / `0` |

业务状态用于表达请求结果，进程退出码用于表达模拟器这次命令是否按输入结构正常处理。不要把所有 `400` 都说成程序退出 `2`。这也说明“运行没有报错”不能证明业务成功。

读取数据失败尚未被友好捕获。如果数据文件损坏，当前实现可能抛异常退出；参考地图把它列为待确认的健壮性问题，不编造一个不存在的 `500` 响应处理器。理解阶段发现缺口，记录即可，不在本任务中顺手重构。

## 错误示例与改写

`solution/wrong-map.md` 是作者设计的反例，不是真实模型对话：

> 命令先进入 legacy_handler，再经 audit 写日志；memory 从数据库读取任务，router 把所有 owner 的任务返回。

这段话的问题不是“不够详细”，而是核心连接没有源码依据。`legacy_handler.py` 定义了一个旧处理器，但 `router.py` 导入的是 `handlers.tasks.list_tasks`。`audit.py` 有格式化函数，却没有接入当前主路径。读取源码也找不到数据库连接。

| 错误说法 | 应查证据 | 更正 |
|---|---|---|
| legacy_handler 是入口 | `__main__.py` 与 `cli.py` 的导入和调用 | 入口调用 `cli.main` |
| 每次请求都会记录审计日志 | audit 的定义及项目内引用 | 文件存在，当前主路径没有调用 |
| memory 读数据库 | `repositories/memory.py:7` 与 `config.py:3` | 实际读本地 JSON |
| 返回所有 owner 的任务 | `services/task_service.py:6` | 同时按 owner 与 archived 过滤 |

纠偏提示词在 `prompts/04-correct.md`，核心做法是回到调用证据，而不是让模型再发挥一遍：

```text
这份地图把文件名当成了执行关系。请从 app/__main__.py 重新沿实际调用追踪。
对 legacy_handler、audit、数据库和“所有 owner”四个主张逐一查找证据。
输出“旧说法 / 文件:行与短片段 / 更正”，没有证据的主张撤回或列待确认。
只重写 my-output/map.md，不增补源代码来让旧地图变正确；保留错误样本。
```

若想删除“没用的文件”，那是另一项变更任务。本页只要求说明这条路径没有经过它们；不能从一次请求没调用，直接推断它们对所有未来用途都无意义。

## 验证方式

先进行三个明确的行号抽查，而不是笼统问 Codex“这张图对吗”：

1. 打开 `app/__main__.py:3`，核对 `raise SystemExit(main())`，再向上确认 main 从 `cli` 导入。它检验入口与进程退出来源。
2. 打开 `app/router.py:10`，核对 `return list_tasks(request)`，再看导入目标确实是 `handlers.tasks`。它检验地图的一条真实调用边。
3. 打开 `app/services/task_service.py:6`，核对完整联合条件，同时看第 5 行数据来源、第 7 行返回投影。它检验筛选规则，而不仅是函数名。

使用 `prompts/03-verify.md`，在 `starter/mini-service/` 运行：

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

8 项测试覆盖 team-a 成功路径、team-b、缺 owner、未知 owner、额外查询字段、路由与方法错误、坏 JSON 和坏请求结构。路由与方法在同一项测试里各发一次请求，测试数量不是请求数量。

回到练习包根目录，再运行：

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

第一条核对参考地图；第二条检查自己的地图包含三个必需锚点与代码片段，所有匹配到的引用行号都在文件范围内，并重新执行固定请求和测试、核对 20 文件哈希。

这个检查器不是自然语言理解裁判。它不能证明两个正确引用之间的箭头就一定正确，也不会发现每一条未带引用的错误主张。即使通过，仍需人工逐边读调用处，并把没有证据的“缓存、鉴权、部署”结论移到待确认部分。

## 失败恢复

| 现象 | 先检查 | 下一步 |
|---|---|---|
| `No module named app` | 是否在 `starter/mini-service/` | 更正当前目录，不先安装第三方包 |
| `400` 但退出 `0` | 是业务字段错误还是 JSON 结构错误 | 对照处理器分支，不擅改退出码 |
| 行号不匹配 | 是否读了别的版本或其他目录同名文件 | 回到随包源码，重新定位并更新自己的地图 |
| 输入哈希变化 | 是否改源码、补文件或生成缓存 | 比较差异，在练习副本移走自行生成文件后重新读取原材料 |
| 错误地图校验失败 | 是否缺入口、路由、过滤锚点 | 使用纠偏提示词重新追踪，不往答案机械粘贴三段代码 |
| 数据文件损坏后异常 | 实现是否确实有异常捕获 | 记录为未处理分支，不在地图里编造恢复机制 |

地图本身错了时，保留上一版和纠偏记录，在新产物中重画；源项目保持不变。如果已经误改源项目，先确认差异再从干净材料副本恢复本练习文件，不运行会波及其他工作的整仓库重置命令。

## 实际运行记录

2026-11-30，在 Darwin / arm64、Python 3.12.11 实际运行了有效请求、8 项 unittest 和独立检查。参考检查输出：

```text
result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)
```

进程退出 `0`。有效请求返回 T01 与 T04；输入项目在运行前后保持 20 文件哈希一致。执行记录与机器捕获输出保存在材料的 `validation/record.md` 和 `validation/run-output.json`。

参考地图的三处关键行与相邻调用已对照源码；反例用于教学纠偏，不代表某个模型的实际失误。未测试网络服务器、数据库、并发、真实身份认证或普通读者完成率；没有用一次脚本通过来代替这些结论。

## 完成条件与下一步

- 地图从实际运行入口开始，每条重要调用边有可复查的位置。
- 能解释两条保留记录与两条排除记录，区分业务状态和进程退出码。
- 旁支明确标为未经过，不把文件名当执行证据。
- 三条引用、一个成功请求与错误分支完成核对，输入哈希不变。
- 已读事实、实际执行、推断与待确认各有位置，没有凭空补全系统能力。

保留自己的 `map.md`，下一次改动前先更新相关路径，再缩小到一个可验证变更。继续阅读[理解模板](/prompts/templates/understand/)或[探索—计划—执行—验证](/cases/workflows/explore-plan-execute-verify/)，把认知地图作为计划的证据，而不是直接跳过探索开始改代码。
