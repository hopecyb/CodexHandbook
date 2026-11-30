逐行抽查 app/__main__.py:3、app/router.py:10、app/services/task_service.py:6，并读相邻调用上下文。
在 starter/mini-service 用 PYTHONDONTWRITEBYTECODE=1 运行 README 的有效请求和 unittest，记录真实输出及退出码。
运行 python3 validation/check.py --map my-output/map.md（在练习包根目录）。
校验器仅检查必需引用、短片段、固定样本行为与输入哈希，不能证明所有文字结论正确。
逐条核对地图调用边，不改变源代码或校验器；将尚未核验的并发、部署、鉴权结论移到待确认项。
