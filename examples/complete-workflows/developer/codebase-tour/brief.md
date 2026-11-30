# 任务简报

你接手一个完全合成的 20 文件 Python 项目。目标不是改进代码，而是在改动前说明一条有效请求如何从标准输入进入、解析、分发、查询并返回 JSON。

成功请求：`{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}`。应返回 T01、T04，排除归档的 T02 与其他 owner 的 T03。输入在 starter/mini-service，产物只写 my-output/map.md；源代码、数据、solution、validation 不变。

地图交付：入口与运行方式、8 步以内主路径、每条边的调用证据（文件:行）、数据流和过滤规则、至少两条失败分支、明确不在主路径的模块、待确认问题。每个引用附短代码片段，不从文件名推断调用关系。

抽查 app/__main__.py:3、app/router.py:10、app/services/task_service.py:6 三条引用；逐行阅读上下文，运行一次有效请求和测试，再说明测试覆盖与未验证项。运行证据与静态推断分开。禁止安装包、联网、重构或给输入项目补文档；用 PYTHONDONTWRITEBYTECODE=1 避免写入字节码缓存。
