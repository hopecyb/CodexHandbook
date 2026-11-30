# 只读理解一个陌生代码库

版本 1.0.0。starter/mini-service 是恰好 20 个文件的合成 Python 项目，无外部依赖；数据、任务与组织标识均虚构。需要 Python 3.10+。项目通过 stdin/stdout 模拟请求，不启动网络服务、不需要安装包。

## 先练习，再对照

1. 在练习包根目录读 brief.md，不先看 solution。
2. 用 prompts/01-explore.md 找实际入口，再按 02-map.md 在 my-output/map.md 产出主路径。
3. 使用 03-verify.md，逐行抽查三条锚点、运行请求和测试。
4. 打开 solution/map.md 对照；用 solution/wrong-map.md 和 prompts/04-correct.md 练习纠偏。

不要改源代码、数据、参考答案和校验器，不在输入项目里创建配置或说明。设置 PYTHONDONTWRITEBYTECODE=1 避免运行时生成 __pycache__。校验器会检查文件数量和哈希，额外文件也会报告变化。

## 命令与当前目录

在 starter/mini-service 中执行：

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

有效请求输出 JSON：status=200，body.items 仅 T01/T04，进程退出 0；测试为 8 项，预期 OK。业务状态不是进程退出码：合法结构里的未知 owner 得到 400/0，坏 JSON 或结构得到 400/2。

回到练习包根目录执行：

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

默认检查参考地图，输出 `result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)`，退出 0。自己的地图引用数量可能不同，其他检查仍须通过。

这个脚本独立运行固定请求和测试，不从参考地图推导预期响应。它检查三条必需锚点、片段、引用范围与源文件哈希；不能证明所有自然语言与调用边正确，必须人工沿 import、调用参数和返回值核对。

故意检查错误地图（预期失败）：

```sh
python3 validation/check.py --map solution/wrong-map.md
```

退出 1，报告 `map lacks required anchor: app/__main__.py:3`。这只是错误地图缺证据的第一处，不意味着粘贴三个锚点就能使其正确。

## 人工抽查清单

- app/__main__.py:3 是 `raise SystemExit(main())`；向上确认 main 从 cli 导入。
- app/router.py:10 是 `return list_tasks(request)`；导入来自 handlers.tasks，不是 legacy_handler。
- app/services/task_service.py:6 同时检查 owner 与 archived；上游 load_tasks 读本地 JSON，下游只返回 id/title。
- T02 被归档规则排除，T03 被 owner 规则排除；不是数据丢失。
- audit 和 legacy_handler 的存在不等于被调用；不要从名字推断缓存、数据库或鉴权。

## 恢复与边界

找不到 app 时切换到 starter/mini-service，不先安装包。行号不符时核对随包版本；输入哈希变化时先看差异，从干净副本恢复自己误改的练习文件，不重置整个工作仓库。运行产生缓存时，只清理自己确认是此次生成的文件，不修改 manifest 来掩盖差异。

运行证据见 validation/record.md 与 run-output.json。反例为教学设计，不是真实模型答错记录；未测网络部署、并发、鉴权、真实仓库规模或读者完成时间。全部合成材料与代码按 CC0 1.0 公开，见 LICENSE.md。后续 ZIP 打包由主控进行。
