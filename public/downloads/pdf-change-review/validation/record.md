# 四页样本怎样做、怎样查

2026-11-30，macOS arm64，Python 3.12.14、ReportLab 4.4.9、Pillow 13.0.0、pdfplumber 0.11.9、Poppler 26.11.0。两份通知、活动和扫描条均为教学合成；没使用第三方合同。

**制作。**用 ReportLab 在每页画出标题、条号、页码和普通条款，嵌入 Noto Sans SC Regular 的中文字形子集。新第 2 页的第三条正文是 Pillow 合成的单张扁平图片：前后可见文字之间直接绘制颗粒缺损区，从未写入一个待猜的数量。没有 OCR 层，也没有盖在可选文字之上的方块。作者的制作命令可按本机字体路径在包根重跑（目标必须是新目录）：

```sh
python3 validation/make.py --font "/本机字体目录/NotoSansSC-Regular.ttf" rebuilt
```

**复核。**作者实际用 `pdfinfo` 打开两份文件，并用 Poppler 把全部 4 页渲染成图，再用 pdfplumber 独立解析文字和图片区。已有对应依赖时可在包根重跑：

```sh
pdfinfo input/old.pdf
pdfinfo input/new.pdf
mkdir -p rendered
pdftoppm -r 110 -png input/old.pdf rendered/old
pdftoppm -r 110 -png input/new.pdf rendered/new
python3 validation/check.py
```

- pdfinfo：两份均为 2 页，每页 420 × 400 pt。全部页面渲染成功；打开拼图（`contact.png`，左 A 右 B、上 1 下 2），核对四个页标、条号与标点。仅新版的签收数量处为故意缺损。
- 旧 1／新 1：读到“12 月 8 日”与“12 月 10 日”，两页的“16:00”一致；提取文本与渲染图相符。
- 旧 1／新 2：均读到“外箱右上角标注展品编号。”；提取检查确认该句在每版各出现于一个页面。
- 旧 2：签收句可选取。新 2：第三条标题可选取，正文为 1 张图片，图像边界内提取到 0 个文本字符；放大实际像素只读到“签收记录留存…份。”。这不是删除条款的证据。
- `check.py` 退出 0，末行为 `PASS: anchors, page move and image-only strip. Read the pixels separately.`。旧版 SHA-256：`35bf96e98eb5b556d4a44a177cc32459c0e4bac1777e256b7437e09676ecb762`；新版：`42cb70d91cb968c0025abee7042338a9473f0fc0e119f1c85c0c968902bc1781`。

这个检查针对这两份固定材料，不判断读者工作单的质量，也不代表全部阅读器、OCR 引擎或真实合同的审阅结果。
