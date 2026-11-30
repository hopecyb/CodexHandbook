# Findings

- [P1，本练习分级] proposed/totals.mjs:3—4：折扣上限被写成下限。
  - 触发：total([{ cents: 1000, quantity: 1 }])；默认 0 被 Math.max 提升为 20，返回 800，期望 1000，所有默认订单被误打折。
  - 修正方向：按 brief 使用上限逻辑，保留默认 0。这里不自动改文件。

# 测试缺口

- [P2，测试建议，非第二个运行时缺陷] proposed/totals.test.mjs:4—6 仅测恰好 20%。该文件未出现在 diff，但它是变更直接相关的现有测试。补上默认 0 和高于 20 的 80；后者期望 800，当前为 200。不要因为旧测试绿灯而声称上限生效。

# 非阻断备注

- proposed/receipt.mjs:2 单引号改双引号与目标无关，行为不变。可建议移出补丁，但不当成 P1、不要求全库格式化。项目没有给出强制引号规则。

# 范围与验证

本报告是作者参考答案，不是模型输出。范围是 review.patch 的 starter → proposed 快照，不含手册工作树。
check.py 在临时目录实际检验补丁可应用、旧测试 1 过、两条探针 0 过 2 败、参考修复 3 过，以及逆补丁后原件恢复。
具体命令、原始输出和退出码见 validation/run-output.json 与 VERIFICATION.txt。没有运行真实 PR 平台、远程 CI 或 Codex 客户端，也没有评估任意输入。
