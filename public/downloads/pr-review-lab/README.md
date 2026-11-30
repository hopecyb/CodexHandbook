# 分级审查合成 PR

版本 1.0.0。原创合成项目，CC0，见 LICENSE.md。预计 20—40 分钟为编辑估计，未经过读者计时。验证需要 Node.js 22.16+、Python 3.10+、Git，无 npm 依赖或网络。

## 练习顺序

1. 阅读 brief.md。starter 是基线；review.patch 是唯一审查范围；proposed 是对应目标快照。
2. 使用 prompts/review.md，只读审查。不把手册仓库的 git diff 当成这份 PR。
3. 提交分级意见，列出位置、触发条件、影响、建议、范围与验证缺口。
4. 再对照 solution/review.md、solution/rubric.md 人工评分；failures/looks-good.md 是设计反例。

## 实跑固定样本

在本目录执行：

```sh
python3 validation/check.py
```

脚本把 starter 复制到临时目录，运行 git apply --check 后应用 review.patch 的等价副本 validation/DIFF_FILE.patch，并逐文件对比 proposed。旧测试在 baseline 与 PR 快照都 1 过；加两条探针后 1 过 2 败；solution 的旧测试加探针共 3 过。另建副本逆补丁，文件哈希和旧测试恢复至基线。脚本自身退出 0，末行 result: PASS；原始日志和精确命令见 VERIFICATION.txt 与 validation/run-output.json。

探针失败是故意暴露问题，不等于校验器坏了。它不检查你的自然语言意见，也不声称模型已找全问题。

## 衔接 scoped-review

这套练习审查离线补丁，不要求安装 Skill，也不把 patch 参数传给 collect_diff.py。现有 examples/skills/scoped-review 的收集器用于 Git 仓库里的 staged、unstaged、working-tree 或 branch 差异，不收集离线文件。

迁移到真实 PR 时显式调用 $scoped-review，并提供真实目标分支；branch 范围为该基线的唯一 merge-base 到 HEAD，不混入本地未提交修改。不猜 main、不为练习改写收集器；审查仍不自动修复、提交或推送。findings 在前、范围与验证在后，风格不冒充阻断，与本练习保持一致。

## 故障恢复

补丁检查失败时确认使用完整 starter 副本，保留已有工作另开目录；不要把补丁应用到手册根目录。旧测试绿但意见泛泛时，对照 brief 逐项推导默认 0 与 80。不要改 proposed 或 starter 后再声称原 PR 通过；参考修复在 solution 单独验证。未运行命令的意见应标静态推导。
