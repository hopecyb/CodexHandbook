# 输入与报告约定

输入 JSON 含 `release` 与 `entries`。条目字段：唯一非空 `id`、`type`（added/fixed/changed）、`visibility`（user/internal/unknown）、非空 `summary`。这些标签是合成记录给定的判断，不是脚本从自然语言推断的结果。

输出 `groups.user`、`groups.internal`、`groups.unconfirmed`，条目保留 `source`、`type`、原摘要；状态为 `draft-not-published`。脚本不润色、不验证摘要真假、不验证是否真的合并或上线。Skill 写作时应回查原记录，避免把原文夸大转抄为可信事实。

## 退出状态

正常完成检查并输出报告：退出 0。发现问题或漂移也可以退出 0，必须读取报告状态与发现列表。缺文件、非法枚举、解析失败等输入或执行错误：退出 2，stderr 以 ERROR 开头，不输出完整报告。命令行参数错误也由 argparse 返回 2。

## 固定样本

正例中 PR-101/102 进入用户可见，PR-103 进入内部，PR-104 进入待确认。`negative.json` 使用无效分类 `everyone`，预期退出 2。

逐条把草稿反查到来源编号；确认内部项没有变成用户承诺，未知项没有消失，版本范围和上线状态没有混淆。脚本会原样复制夸大摘要，所以人工事实审阅不可省略。
