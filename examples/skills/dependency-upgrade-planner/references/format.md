# 输入与报告约定

输入是 JSON 对象：`package` 含 `dependencies`/`devDependencies`，`targets` 为非空的依赖名→目标版本映射，`files` 为相对路径→文件文本快照。依赖版本使用非空字符串。包名是虚构的，目标版本不代表真实发布。

输出 `plans` 含当前与目标版本、`risk`、`affected`、`checks`、`rollback`；另含 `unknowns` 和 `executed_install: false`。只做字面文本查找和粗粒度主版本比较，不解析锁文件、版本范围、peer 或传递依赖。主版本不变仍需迁移核对与实测。

## 退出状态

正常完成检查并输出报告：退出 0。发现问题或漂移也可以退出 0，必须读取报告状态与发现列表。缺文件、非法枚举、解析失败等输入或执行错误：退出 2，stderr 以 ERROR 开头，不输出完整报告。命令行参数错误也由 argparse 返回 2。

## 固定样本

正例命中 `src/app.js` 与 `tests/app.test.js`，标为 `major-change`。`negative.json` 请求一个清单中不存在的依赖，预期退出 2，而不是默默补造它。

逐项核对引用位置、迁移资料是否真的读过、测试通过标准是否可观察、回退是否覆盖清单与锁文件。记录版本标签来源；不要把待执行命令写成“已通过”。
