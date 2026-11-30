# 先预览，再批量整理杂乱文档

版本 1.0.0。全部输入、角色、金额和场景为本站原创合成材料，采用 CC0 1.0，见 LICENSE.md。预计 40 分钟（编辑估算，未做读者计时）。

## 练习路线

1. 在本目录阅读 brief.md 和 input/；不要先看参考答案。
2. 把 prompts/01-inspect.md、02-produce.md、03-verify.md 依次交给 Codex。所有练习产物放入新建 my-output/，input、solution、validation 不改。
3. 按 validation/checklist.md 人工检查，遇到问题参考 validation/failure.md。

阅读不要求编程；运行下面脚本需要 Python 3.10+，仅标准库，无账号、第三方依赖或网络要求。命令从本目录运行，不声称所有客户端都会自动执行。

## 复现参考实现

```sh
python3 solution/clean.py preview --plan preview.json
# 人工审阅 preview.json 后再执行下面两条
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

随包参考产物位于 `solution/reference/`，参考预览为 `solution/preview.json`。需要撤销未修改的练习产物时，运行 `python3 solution/clean.py rollback --output my-output`，它删除新建目录而不修改原件；已有后续改动会拒绝。

## 独立验收与失败演示

```sh
python3 validation/check.py
python3 validation/test_failures.py
```

第一条检查随包参考结果。第二条在临时副本构造错误，子命令预期退出 1，测试确认拒绝后退出 0，不改参考结果。完整实际运行记录在 validation/record.md；输入指纹见 validation/input-manifest.json。

这些检查面向固定教学样本，不替代人工判断。缺文件时先确认当前目录，不重建假输入；校验失败只修自己的产物，不改校验器迎合结果。未运行的检查应写未运行，不编造模型对话或成功率。
