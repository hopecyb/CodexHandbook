读取 starter/budgets.json、runs.csv 与 templates/weekly-report.md，在 my-output/weekly-report.md 写合成周报。
分别统计任务、运行、重跑、等待、复核、返工；逐任务说明停止理由，预算达到即停止追加运行。
未知费用留空并说明；不把订阅百分比换算成金额，不调用账户或 API。用脚本结果对照统计，并人工核对自然语言结论。
