# 从请求到响应的参考地图

这是作者阅读合成源码后写的参考答案，不是模型对话。路径均相对于 starter/mini-service，行号对应随包版本。这里只解释离线 stdin/stdout 主路径，不代表网络服务器架构。

## 运行与输入

在 starter/mini-service 中运行 `python3 -m app`，stdin 提供 `{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}`。运行时设置 `PYTHONDONTWRITEBYTECODE=1` 保持目录只读。

## 主路径（7 步）

1. 模块入口：app/__main__.py:1 导入 `from .cli import main`，app/__main__.py:3 执行 `raise SystemExit(main())`，进程退出码来自 main 返回值。
2. 解析请求：app/cli.py:11 执行 `request = parse_request(json.loads(sys.stdin.read()))`。app/http.py:4 的 `def parse_request(raw):` 校验结构，在 app/http.py:12 以 `return Request(raw["method"], raw["path"], query)` 构造 Request；app/models.py:5 是 `class Request:`。这不是从 URL 解析查询串，而是读取 JSON 的 query 对象。
3. 路由分发：app/cli.py:15 的 `result = dispatch(request)` 进入 app/router.py:5 的 `def dispatch(request):`。路径、方法通过后，app/router.py:10 执行 `return list_tasks(request)`，没有进入 legacy_handler。
4. 校验业务字段：app/handlers/tasks.py:8 执行 `owner = owner_from_query(request.query)`。app/validation.py:5 的 `if owner not in {"team-a", "team-b"}:` 限定 owner。app/handlers/tasks.py:11 执行 `return response(200, {"items": find_visible_tasks(owner)})`，连接处理器、业务查询与响应封装。
5. 读取数据：app/services/task_service.py:5 执行 `tasks = load_tasks()`；app/repositories/memory.py:7 执行 `return json.loads(DATA_FILE.read_text(encoding="utf-8"))`。app/config.py:3 的 `DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "tasks.json"` 指向 JSON 文件，不是数据库，也没有持久写入。
6. 过滤与排序：app/services/task_service.py:6 的 `visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]` 排除其他 owner 和归档项。app/services/task_service.py:7 的 `return [{"id": task["id"], "title": task["title"]} for task in sorted(visible, key=lambda task: task["id"])]` 按 id 排序并仅投影 id/title。data/tasks.json:2、data/tasks.json:5 分别提供 T01、T04；T02 归档，T03 属于 team-b。
7. 输出响应：app/responses.py:2 的 `return {"status": status, "headers": {"content-type": "application/json"}, "body": body}` 返回字典；app/cli.py:16 的 `print(json.dumps(result, ensure_ascii=False, sort_keys=True))` 才序列化并写 stdout。app/cli.py:17 的 `return 0` 表示这次合法结构请求已处理。

## 响应与失败分支

成功正文是 `{"items": [{"id": "T01", "title": "检查灯塔"}, {"id": "T04", "title": "整理索引"}]}`，业务状态为 200，进程退出 0。

- JSON 或请求结构错误：app/cli.py:12 的 `except (ValueError, TypeError):` 捕获解析错误，响应 400，app/cli.py:14 的 `return 2` 结束进程。
- 缺少或非法 owner：app/handlers/tasks.py:9 的 `except ValueError as error:` 返回 400；请求结构合法，外层 main 返回 0。
- 路径不存在：app/router.py:7 的 `return response(404, {"error": "not found"})`；方法错误：app/router.py:9 的 `return response(405, {"error": "method not allowed"})`。二者进程退出均为 0。
- 数据文件不可读或损坏：当前主路径没有捕获，可能以异常退出；不把它描述为已经实现的友好 500 分支。

## 不在主路径与待确认

app/legacy_handler.py:4 定义 `def handle_request(request):`，app/audit.py:4 定义 `def format_event(event):`；当前模块没有从主路径导入或调用它们。源码里保留定义不等于活动功能；移除这两个文件前仍需重新检查整个项目。

已读事实：配置指向本地 JSON，业务规则是 owner 与 archived 的联合过滤，响应投影去掉 owner/archived。待确认：部署方式、并发、数据损坏处理和鉴权策略。本练习没有网络监听或数据库，owner 过滤不是身份认证，不能推断生产环境具有访问控制。

## 抽查与运行证据

抽查 app/__main__.py:3 的 `raise SystemExit(main())`、app/router.py:10 的 `return list_tasks(request)`、app/services/task_service.py:6 的完整过滤条件，分别验证入口、调用边与业务规则；同时阅读相邻 import，避免片段脱离上下文。

实际脚本、样本输出和测试结果见 ../validation/record.md（相对本参考答案）；命令在练习包根目录是 `python3 validation/check.py`。校验通过不代表任意新增文字结论都已证实。
