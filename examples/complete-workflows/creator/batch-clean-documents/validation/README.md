# 验证范围

`check.py` 不导入 solution 的计算/整理函数，独立检查本练习固定输入、产物和关键结果。默认检查参考答案，`--output my-output` 检查练习产物。
`test_failures.py` 在临时目录修改副本并验证预期拒绝，结束时自动清理临时目录。

- 人工验收：checklist.md。
- 设计失败样本与改写：failure.md。
- 原输入指纹：input-manifest.json。
- 实际命令、输出和退出状态：record.md。

哈希只能证明输入字节与教学基准一致，不能证明真实世界的内容为真。通过固定关键词也不能证明所有自然语言结论正确。
