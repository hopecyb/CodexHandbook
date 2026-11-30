# 本地验证记录

日期：2026-11-30。环境：Darwin / arm64，Python 3.12.11。纯标准库，不监听网络端口。以下是作者实际执行的脚本检查，不是模型理解能力测试。机器捕获的完整命令、cwd、stdin、stdout、stderr、退出码见 run-output.json。

## 执行结果

1. 在 starter/mini-service 以 `PYTHONDONTWRITEBYTECODE=1 python3 -m app` 接收 stdin 请求 `{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}`。输出为：

```json
{"body": {"items": [{"id": "T01", "title": "检查灯塔"}, {"id": "T04", "title": "整理索引"}]}, "headers": {"content-type": "application/json"}, "status": 200}
```

退出 0，stderr 为空。

2. 同目录运行 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`，8 项测试均 ok，结尾为 `Ran 8 tests` 与 `OK`（原始耗时保留于 JSON），退出 0。
3. 练习包根目录运行 `python3 validation/check.py`，输出 `result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)`，退出 0。
4. 同目录运行 `python3 validation/check.py --map solution/wrong-map.md`，stderr 为 `result: FAIL: map lacks required anchor: app/__main__.py:3`，退出 1。该反例为设计的错误答案，不是模型对话记录。
5. 对完整地图的临时副本运行 --map 选项，同样 PASS，退出 0；向临时副本增加 `app/router.py:999` 后，stderr 为 `result: FAIL: citation out of range: app/router.py:999`，退出 1。原参考地图未改错。

## 引用与运行交叉核对

- app/__main__.py:3：`raise SystemExit(main())`；上方导入 cli.main，是进程入口而非 legacy_handler。
- app/router.py:10：`return list_tasks(request)`；上方导入 handlers.tasks，确认活动调用边。
- app/services/task_service.py:6：owner 与 not archived 联合条件；上游 load_tasks 读 JSON，下游投影 id/title。数据中 T02 已归档、T03 属 team-b，解释为什么结果仅 T01/T04。

完整参考地图有 32 次可匹配的文件行引用（含重复引用），自动校验确认位置存在；三条关键锚点自动比对短片段，其余调用与上下文通过阅读源码核对。自动检查无法证明自然语言的所有连接和结论正确，仍需人工审阅。

## 不变性与边界

输入文件清单恰好 20 项，每项 SHA-256 保存在 input-manifest.json，运行前后相同。测试均通过子进程设置 PYTHONDONTWRITEBYTECODE=1，不向 starter 写字节码缓存。

验证不覆盖网络部署、真实 HTTP 服务器、数据库、并发、身份认证、真实仓库复杂度和读者可用性。owner 过滤不是访问控制。错误数据文件目前没有友好的异常转换，地图明确保留这个未处理分支。

本次未运行整站构建、翻译或 ZIP 打包；插画只交付提示词，待主控生成与同步。全站链接检查的当次完整记录保存在日报材料 validation/links-output.txt；a1 的两处失败均为约定尚未生成的插画。
