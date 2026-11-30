# 本地验证记录

日期：2026-11-30。环境：Python 3.12.11 / Darwin arm64。标准库、原创合成材料；未访问网络、未调用模型、未安装依赖、未运行被审项目或执行发布动作。

## 实际命令

以下命令均在本包目录执行。Skill Creator quick_validate 是作者环境工具，不随包分发，不是读者依赖。

| 命令 | 退出码 | 结果 |
|---|---|---|
| `python3 scripts/inspect.py` | 0 | JSON 报告，完整内容见 run-output.json |
| `python3 validation/test_checks.py` | 1 | FAILED (failures=1) |
| `python3 /Users/hope/.codex/skills/.system/skill-creator/scripts/quick_validate.py .` | 0 | Skill is valid! |
| `python3 scripts/inspect.py --project fixtures/negative` | 0 | JSON 报告，完整内容见 run-output.json |
| `python3 scripts/inspect.py` | 0 | JSON 报告，完整内容见 run-output.json |
| `python3 validation/test_checks.py` | 0 | Ran 8 tests; OK |
| `python3 scripts/inspect.py --project fixtures/negative` | 0 | JSON 报告，完整内容见 run-output.json |

默认样本三项发现：app.py 第 4 行 high、第 6/9 行 medium；无命中对照状态 no-rule-match。默认样本与对照都退出 0，不能仅凭退出码判断发现数量。

`solution/expected.json` 保存默认脚本的实际 stdout，不是模型输出。`run-output.json` 保存完整 stdout、stderr、退出码、运行环境与 fixtures 的 SHA-256；测试临时副本不会覆盖原输入。

## 八项回归覆盖

定位/分级/凭据值脱敏；无规则命中对照；语法错误不回显源码；符号链接拒绝；shell=True 与别名漏报盲点；包结构；设计触发用例分类；只读与重复运行一致。

测试采用 unittest、TemporaryDirectory、复制样本与子进程，沿用已有 Skill 包的方式。子进程使用 Python -O，验证逻辑使用 unittest 断言而非裸 assert；超时为 10 秒。只读测试逐字节比较包内文件，并比较两次 stdout。触发测试只核对设计数据包含三种预期，不是实际自动路由评估。

## 首轮失败与恢复

首轮八项回归中一项失败：测试使用 macOS 临时目录，路径包含 /var 与 /private/var 的不同拼写；扫描器把未规范化的路径相对已规范化根路径计算，触发 ValueError。CLI 读取普通相对路径对照时成功，但临时目录子进程对照退出 2。

已在确认输入目录不是符号链接后统一 resolve，再扫描。重跑默认巡检、八项回归和无命中对照，均退出 0。run-output.json 保留首轮失败与修正后三条运行记录，没有将首轮写成通过。符号链接拒绝测试仍通过。

## 限制与人工复核

脚本与 Skill Creator 结构检查通过，不证明模型已按 Skill 工作、自然语言判断正确或客户端安装成功。没有自动路由测量、端到端模型实验、第二位人工审稿、读者成功率、性能统计或真实上线验证。失败样本为教学设计，不是模型对话轨迹。

站内检查实际运行 `node scripts/check-doc-links.mjs`，退出 1：当次报告 15 处缺失图片，其中本工作包四张 f 前缀图按任务约定待生成；没有新增缺失页面目标。未构建站点，未检查渲染、图片视觉质量或 ZIP 内容。主控需生成配图、打包及同步下载入口后再做发布验证。
