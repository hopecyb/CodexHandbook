按已确认字典实现 my-output/generate-daily.py，仅用 Python 标准库。
接口是 python3 my-output/generate-daily.py starter/snapshot.json；标准输出为固定章节 Markdown。
先验证所有字段和带时区时间，再筛选左闭右开窗口；稳定排序，保留 CI failure 与草稿 PR。
0 成功（含空数组），1 文件不可读，2 JSON/编码/结构/时间错误；错误写 stderr，不输出半份日报。
原输入、solution、scripts、validation 不动；不执行 git、不联网、不发送消息。
生成 my-output/daily.md，写明每个统计数字来自哪些 ID，不编造 CI 失败原因。
