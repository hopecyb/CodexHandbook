# 微型任务查询服务（合成）

这是离线的请求/响应模拟器，不监听端口、不需要网络或安装依赖。Python 3.10+，全部标准库。data/tasks.json 是合成只读数据。主路径练习从 stdin 请求到 stdout JSON，不覆盖真实 Web 服务器部署。

在本目录执行：

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

合法请求得到一个 JSON 响应，进程退出 0；JSON 或请求结构错误输出 400，进程退出 2。合法结构中的业务错误（如 owner 缺失）响应 400，但进程仍退出 0。详见 tests/test_flow.py；不要把进程退出码与业务状态混为一谈。

app/legacy_handler.py 与 app/audit.py 是故意保留的旁支，不代表运行入口；命名不能证明实际被调用。本项目没有数据库或鉴权，owner 过滤不是访问控制。不要把项目认知结论推广到生产系统。
