# 任务简报

为虚构仓库 sample-lantern 生成固定窗口日报，读者要知道窗口内的提交、CI 运行和快照时的开放 PR；不要把待办推断为已经解决的问题。

输入为 starter/snapshot.json，具体字段见 starter/data-dictionary.md。仅在 my-output/ 写练习实现与结果；starter、solution、validation 保持原样。程序不调用 git、不连接网络、不修改仓库快照。

交付 my-output/generate-daily.py 与 my-output/daily.md。接口为 `python3 my-output/generate-daily.py starter/snapshot.json`，Markdown 通过 stdout 返回，诊断通过 stderr 返回。0 表示成功（含空数据）；1 表示输入文件缺失或不可读；2 表示格式错误。先验证全部输入再输出。

最小验收：两条提交、两次 CI（一成功一失败）、两个开放 PR（含一草稿）；上界不纳入；空数据不编造进展；乱码时间戳返回 2 且 stdout 为空。参考实现、静态参考结果、独立检查分别在 scripts、solution、validation。
