# 设计反例：按名字猜出的错误地图

这是为纠偏教学编写的错误样本，不是真实模型运行记录。

错误主张：命令先进入 legacy_handler.handle_request，再经 audit 写日志，memory 从数据库读取任务，最后 router 把所有 owner 的任务返回。没有给代码引用。

错误原因：看见 handler、audit、memory 这些名字就假设执行次序，忽略 __main__、实际 import 和 DATA_FILE；没有解释被过滤的 T02/T03。

预期处置：保留此反例，使用 prompts/04-correct.md 回到真实调用链，在 my-output/map.md 写纠偏结果。不能新增调用或数据库来迁就错误答案。
