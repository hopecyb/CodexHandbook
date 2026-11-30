# 合成标签流水线

输入为 ASCII 字母与普通空格组成的标签数组，只用于教学。输出按字母升序排列的计数文本。
接口冻结：normalize(tags) → 数组；summarize(tags) → 对象；format(counts) → 字符串。
normalize 去首尾空格、转小写、删除空标签，但保留重复项；summarize 累加重复项；format 排序，空对象输出空串。
例如 [' B ', 'a', 'b', ' '] → 'a: 1\nb: 2'。不增加依赖、不改变接口，不扩展为任意用户输入或生产系统。

起始代码可运行但不满足增强约定，starter 的 4 个测试预期全部失败。只在新建的 work/ 副本修改，不改 starter、solution、validation。

| 负责人 | 唯一可写文件 | 只读输入 | 单独验收 |
|---|---|---|---|
| A | work/normalize.mjs | brief、validation/normalize.test.mjs | normalize 测试 |
| B | work/summarize.mjs | brief、validation/summarize.test.mjs | summarize 测试 |
| C | work/format.mjs | brief、validation/format.test.mjs | format 测试 |
| 汇总者 | 接收三份补丁，不擅改接口 | 全部测试、各自交付记录 | 4 个测试全过、范围检查 |

复制本表时补上实际基线、依赖、阻塞条件。三人都先读同一份约定；接口不明确就停止分派。未知标签、原型键、非 ASCII 排序均不在本练习范围。
