按 input/rules.md 把三份文档映射和完整字段保存为 preview.json，带源文件哈希。
先向我展示三条源名→目标名映射及正文处理决定，等待我明确确认，不在同一轮自动执行。
我确认后再读取预览与当前输入：一致时才写新建 my-output/，有变动则重新预览。
交付 documents/、fields.csv、execution.json，表头为 id,date,title,owner，按 ID 排序。
不改原件；未知/缺字段、非法日期、重复 ID、已有目标均停止，不猜测或覆盖。
保留撤销所需的来源映射和输出哈希；不要为了演示撤销而删除最终交付。
