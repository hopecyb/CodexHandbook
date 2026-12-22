---
title: 調査と学習
description: 出典付き調査、比較、学習事例の入口——検索、引用、結論の境界。
locale: ja
source_locale: zh-CN
source_revision: '40f2b17'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11。同梱のローカルサンプル。"
  summary: "固定サンプルで 20 件のフィードバックと 14 人のユーザーを番号で照合。母集団や技術的な根本原因は推定しない。"
  evidence:
    - label: "サンプル、検収基準、再実行方法"
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: "フィードバック 20 件、空の表、分類の解答、確認スクリプト"
    license: CC0-1.0
    version: 1.0.0
---

調査タスクと通常の Q&A の最大の違いは、次の点です。

> **答えだけでなく、どう到達したか、信頼できるかを知りたい。**

## 本グループの事例

- [競合機能マトリクス](/ja/cases/use-cases/research-and-learning/competitive-feature-matrix/)：架空の2製品の資料と空の表をダウンロードし、6つのセルを埋めてから、結論と引用元の文を照合します。

<span id="feedback-evidence"></span>

## ユーザーフィードバック 20 件を問題表にまとめる

「アップロードが最後で止まる」と「支払いが手動確認待ちで止まる」はどちらも「止まる」ですが、同じ問題でしょうか。[ユーザーフィードバック演習パック（ZIP）をダウンロード](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip)してください。入力は `starter/feedback.csv` で、各行にフィードバック番号、ユーザー番号、原文があります。出力は、番号から原文をたどれる問題表です。資料は簡体字中国語です。

<figure class="workshop-illustration">
  <img src="/illustrations/en/feedback-evidence.webp" srcset="/illustrations/en/feedback-evidence-560.webp 560w, /illustrations/en/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="同じ印の付いた複数のフィードバック票がまとめて留められ、固有の印の票一枚は別に保管されている。" loading="lazy" decoding="async">
  <figcaption>一人が複数件を書くこともあります。一度しか出ていない意見も、残して探せるようにします。</figcaption>
</figure>

```text
starter/issues-template.csv の見出しに従い、starter/feedback.csv を my-issues.csv にまとめてください。具体的な工程と現象で分類し、各フィードバックは主な問題一つだけに入れます。フィードバック件数とグループ内のユーザー実数は分けて書き、フィードバック番号をすべて（空白区切りで）列挙し、グループごとに原文を一つ番号付きで引用してください。一人しか挙げていない問題も残し、未確認の原因は確認すべき問いに書き換えてください。元の表の簡体字の列名を使い、引用は一字一句そのままで字体を変換しないでください。表全体の重複を除いた人数も報告してください。
```

**件数の確かめ方：** F01 と F08 は同じ人がアップロードの問題を二度報告したもので、2 件・1 人です。F02 は支払いの話なので、アップロードの問題には入れません。F06 は一人だけの指摘ですが、スクリーンリーダー利用者が入口を見つけられるかに関わるため、「その他」に埋もれさせないでください。

`solution/issues.csv` と照合します。6 つの問題で計 20 件、表全体のユーザー実数は 14 人です。U03 が二つのグループに出るため、グループごとの人数を足すと 15 になります。`python3 scripts/check.py my-issues.csv` で、各番号がちょうど一度使われ、引用が一字一句一致するかを確認できます。問題の深刻さは別に判断が必要です。

## 本グループの強調点

- 出典と引用をどう要求するか
- 「そう思う」を「調べて得た証拠がある」に変える
- 結論を資料が実際に支える範囲に留める
