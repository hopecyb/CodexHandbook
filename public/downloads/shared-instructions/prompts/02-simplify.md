根据盘点，在 my-output/ 写 AGENTS.after.md、rules.json 和 CHANGELOG.md。
保留所有修改先验证的要求；将测试命令收敛到本练习存在的入口；删除空话与过期临时约定。
专项发布流程外移并给出触发条件。使用 templates/pr-checklist.md 自审，说明需要人工验证的 Skill 触发和回退行为。
验证：python3 validation/check.py --rules my-output/rules.json。保留真实输出与退出码，不改输入或校验器。
