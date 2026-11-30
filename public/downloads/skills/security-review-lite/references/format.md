# 输入与报告约定

命令使用 `--project` 指定真实目录，默认 `fixtures/positive`。只读取 UTF-8 的 `.py` 文件；拒绝树中的符号链接、无 Python 文件、单文件超过 100000 字节或超过 200 个 Python 文件。文件解析失败时整次检查退出 2。

规则一检查普通/带注解赋值中变量名含 secret/token/password/api_key 的非空字符串字面量，忽略 YOUR_/EXAMPLE_ 前缀占位值；规则二匹配 eval、exec、os.system、subprocess.* 且 shell=True 的调用。输出 file/line/severity/rule/reason/next，不回显字面量值。

仅 AST 语法筛查，无别名解析、数据流、可达性分析、依赖漏洞扫描；注释中的命令不是调用。属性/字典赋值、动态拼接和改名导入可能漏报，普通 token 文本变量可能误报。

## 退出状态

正常完成检查并输出报告：退出 0。发现问题或漂移也可以退出 0，必须读取报告状态与发现列表。缺文件、非法枚举、解析失败等输入或执行错误：退出 2，stderr 以 ERROR 开头，不输出完整报告。命令行参数错误也由 argparse 返回 2。

## 固定样本

`positive/app.py` 是应检出问题的正例：第 4 行疑似凭据 high，第 6 行 eval 与第 9 行 os.system 为 medium；不是供执行的演示程序。`negative/app.py` 是不应命中这两类规则的对照，不是“安全项目”证明。

确认每个发现是否真是凭据、是否可达、输入是否不可信；不要把示例假值当真实事件。核对 checked 文件清单，记录非 Python、配置、依赖及别名调用均未覆盖。
