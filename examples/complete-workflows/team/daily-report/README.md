# 从离线快照生成日报

版本 1.0.0。此目录是可运行的合成练习，Python 3.10+，仅标准库，无网络、Git 命令或第三方服务。所有命令均在本目录执行。没有依赖真实手册仓库的提交、CI 或 PR。

## 建议练习顺序

1. 读 brief.md 和 starter/data-dictionary.md，先不打开 scripts/generate-daily.py 与 solution。
2. 将 prompts/01-explore.md 交给 Codex，核对窗口、字段和纳入 ID。
3. 按 prompts/02-implement.md，在 my-output/generate-daily.py 写自己的实现。
4. 运行 `mkdir -p my-output`，执行 `python3 my-output/generate-daily.py starter/snapshot.json > my-output/daily.md`。
5. 按 prompts/03-accept.md 验收，不改 starter、solution、validation。

退出码：0 成功（含空数组）；1 输入不存在或不可读；2 编码、JSON、字段或时间格式错误。CI failure 只是报告内容，不会使报告生成器返回 1/2。结果写 stdout，诊断写 stderr；错误时 stdout 为空。注意 shell 重定向仍可能截断目标，练习时只写自己的输出目录。

## 复现参考结果

```sh
python3 scripts/generate-daily.py starter/snapshot.json
python3 scripts/generate-daily.py starter/failures/empty.json
python3 validation/check.py
```

参考结果是 solution/daily.md 和 solution/empty.md；独立检查预期输出 `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)`，退出 0。

检查自己的产物：

```sh
python3 validation/check.py --program my-output/generate-daily.py --report my-output/daily.md
```

校验器不导入生成器，独立核对固定 ID、快照哈希、完整输出、19 个命令行用例和重建可重复性。它不是任意平台数据的通用验证器，也不能证明自然语言因果判断成立。

## 故意失败与恢复

```sh
python3 scripts/generate-daily.py starter/failures/bad-timestamp.json
python3 scripts/generate-daily.py starter/no-such-file.json
```

第一条预期失败，退出 2，stderr 为 `ERROR format: invalid snapshot`；第二条预期失败，退出 1，stderr 为 `ERROR input: cannot read snapshot`。两者 stdout 都为空。不要以为错误信息是正常日报正文。

空样本是有效格式，退出 0，但零条 CI 不意味着测试通过。乱码样本不能猜时区、删行或改成当前时间；应回源核对，练习时重新指定有效 snapshot.json。原失败文件保留用于回归检查。

重新生成合成 fixture 时，先写自己的目录：

```sh
python3 scripts/make-fixtures.py --output my-output/regenerated
```

生成三个 JSON，预期 `fixtures: 3 written`，退出 0。省略 --output 会覆盖本目录 starter 下三个合成样本（结果固定），不会读取真实 git；练习时优先指定临时目录。不要将这个生成器当成真实采集器。

## 材料组织与验证边界

- starter：原始快照、两个失败情境、字段字典。
- brief.md、prompts：任务与探索/实现/验收三段提示词。
- scripts：合成输入生成器及只读报告生成器。
- solution：正常与空数据静态参考答案。
- validation：独立校验、输入哈希、实际运行记录。

validation/original/、a1.diff、VERIFICATION.txt、ROLLBACK.sh、check-pages.py 为这次双案例改写的编辑自检材料，不是日报必需依赖。ROLLBACK.sh 只用于传入的独立仓库副本，恢复其中两篇原薄案例，不用于还原日报输入；执行方法和已实测结果见 VERIFICATION.txt。check-pages.py 的 --root 参数需要手册仓库根目录，不适用于只有教学材料的解压目录。

全部演示数据与代码按 CC0 1.0 公开，见 LICENSE.md。执行记录见 validation/record.md 与 run-output.json。尚未测试平台接入、定时调度、Skill 客户端行为或报告发布；本目录不包含真正的定时任务。后续 ZIP 打包由主控进行。
