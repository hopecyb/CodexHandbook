---
caseCategory: creation
directoryOrder: 40
title: 'Webサイトを作る：イベント資料からプレビュー可能なページへ'
description: 要件、初期ページ、完成例をダウンロードし、レスポンシブレイアウト、キーボード操作、再現可能なボタン不具合の修正を練習します。
contentType: case
audiences: [creator, developer]
level: beginner
outputs: [html, markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "元の参考ページ：Python 3.12.11 / Darwin arm64、Codex 内蔵ブラウザー、デスクトップと狭い画面。キーボード演習：Playwright 1.62.1 / Chromium 153.0.8010.12、1280 × 720。"
  summary: "元の参考ページとリンク不具合は 9 月に確認。11 月に追加したキーボード演習は、同じキー操作で修正前後を実測した。ブラウザー間の互換性、アクセシビリティ適合、読者の達成を示すものではない。"
  evidence:
    - label: "ブラウザー確認と実際の見た目の修正"
      href: /downloads/reading-event/validation/browser-review.md
    - label: "リンク不具合と修復のログ"
      href: /downloads/reading-event/validation/recovery.json
    - label: "キーボード不具合と修正後の 1 キーごとの記録"
      href: /downloads/keyboard-event/validation/record.md
assets:
  - path: /downloads/reading-event/reading-event-1.0.0.zip
    purpose: "固定要件、架空の事実、開始用 HTML、参考ページ、不具合サンプル、検収テンプレート、検証スクリプト"
    license: CC0-1.0
    version: 1.0.0
  - path: /downloads/keyboard-event/keyboard-event-1.0.0.zip
    purpose: "同じ架空イベントのキーボード不具合ページ、修正ページ、検収表、ブラウザーのフォーカス軌跡"
    license: CC0-1.0
    version: 1.0.0
locale: ja
source_locale: zh-CN
translation_status: draft
translated_at: '2026-12-22'
source_revision: '9931f4a'
---

イベント資料を、ブラウザーで開ける1ページのWebサイトにします。成果物はローカルの静的ページと受け入れ確認記録です。イベントと会場は架空で、申し込み方法は未定です。

[練習パック全体をダウンロード](/downloads/reading-event/reading-event-1.0.0.zip) · [完成例を開く](/downloads/reading-event/solution/index.html) · [資料の説明](/downloads/reading-event/README.md)

## 目標と準備

ページにはイベントの紹介、日時、場所、定員、費用、持ち物、未確定事項を含めます。メインボタンは同じページの参加案内へ移動するだけにし、申し込みできるかのように見せてはいけません。

展開後、`starter` を新しい `work` ディレクトリにコピーし、モデルに編集させるのは `work/index.html` のみにします。パックのルートにある `facts.md`、`brief.md`、`prompt.md` は読み取り専用の入力として扱います。`solution` は完成後に確認してください。フロントエンドの依存パッケージを入れなくても、HTMLはブラウザーで直接開けます。

ローカルサーバーを使う場合はREADMEの任意のPythonコマンドに従います。ポートが使用中なら空いているポートを選び、不明なサービスを停止しないでください。

## タスクを依頼する

```text
facts.mdとbrief.mdに基づき、現在のindex.htmlを読書交流会の1ページサイトに
仕上げてください。編集するのはindex.htmlだけとし、HTMLと埋め込みCSSを使い、
依存関係の追加、ネットワーク接続、デプロイ、送信はしないでください。
申し込み方法は「確認中」のままにし、メインボタンはページ内の参加案内へ
移動するだけにしてください。完成後、デスクトップ、375pxの狭い画面、
キーボードフォーカス、ページ内リンクを確認してください。実際に行った確認と
未完了項目を列挙し、未実行の確認を合格と書かないでください。
```

[レイアウト参考](/downloads/reading-event/wireframe.md)には、デスクトップの2列とスマートフォンの1列での読む順番が示されています。色や装飾は変えてもかまいませんが、イベントの事実、未確定事項、受け入れ基準は変えられません。

## 成果物を確認する

| 確認項目 | 完了基準 |
|---|---|
| 事実 | 2026年10月17日14:00～15:30、架空の閲覧室、18人、無料、任意で本を持参という内容が資料と一致する |
| 未確定事項 | 申し込み方法は確認中のままにし、QRコード、電話番号、リンクを捏造しない |
| スマートフォン | 幅375pxで読め、横方向にはみ出さない |
| 操作 | Tabでメインボタンに到達でき、フォーカスが見える。Enterまたはクリックで参加案内へ移動できる |
| 範囲 | 変更は`work/index.html`だけ。新しい依存関係、情報収集フォーム、外部公開はない |

[受け入れ確認テンプレート](/downloads/reading-event/review-template.md)を作業ディレクトリの外にコピーし、自分の結果を記入してください。参照ページは著者が作成したものです。著者の記録は今回のモデル出力の受け入れ確認の代わりになりません。

## ボタン不具合を再現して修正する

パック内の`fixtures/broken.html`では、ボタンが誤って`#signup`を指しています。実際のセクションは`#participation`です。ページは完成しているように見えますが、ボタンは正しい場所へ移動しません。

任意で実行します。

```sh
python3 validation/reproduce.py
```

再現スクリプトは一時ディレクトリで不具合ページを検査し、`missing-fragment`を報告して終了コード1で終わります。次に`href`だけを置き換えて再検査し、終了コード0で終わります。元のfixtureは変更しません。[保存されたログ](/downloads/reading-event/validation/recovery.json)に両方の結果があります。

ボタンを削除したり検査を無視したりして「修正」しないでください。リンク先だけを直し、実際にクリックして確認します。リンク検査スクリプトはデザイン、事実、キーボード体験を判断できないため、別々に確認してください。

<span id="keyboard-event"></span>

## マウスを使わずにイベントページを検収する

今回はリンク先は正しいのですが、キーボードだけを使う人はそこにたどり着けるでしょうか。[キーボード検収演習パックをダウンロード](/downloads/keyboard-event/keyboard-event-1.0.0.zip)してください。同じ架空の勉強会を使い、別の不具合を仕込んであります。前の節のページは直す必要がなく、実際の申込先もありません。資料は簡体字中国語です。

<figure class="workshop-illustration">
  <img src="/illustrations/en/keyboard-event.webp" srcset="/illustrations/en/keyboard-event-560.webp 560w, /illustrations/en/keyboard-event.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="キーボードの Tab キーがイベントページにつながり、ページ上の一つのリンクをフォーカス枠が囲んでいる。" loading="lazy" decoding="async">
  <figcaption>次のキーを押す前にフォーカス枠を見ます。図は実測のスクリーンショットではないので、位置は演習ページに従ってください。</figcaption>
</figure>

**まず訪問者になってみます。** `starter/` を `work/` にコピーし、[検収表](/downloads/keyboard-event/review.md)を別に保存します。デスクトップブラウザーの新しいタブで `work/index.html` を、`#` フラグメントのないアドレスから開きます。最後までマウスは使いません。フォーカス枠、つまり「次のキー操作がどこに効くか」を示す輪郭を見てください。

| 続けて押すキー | 正常なら目の前で何が起こる？ |
|---|---|
| `Tab` → `Tab` | まず「跳到主要内容」（本文へ移動）が現れ、2 回目で「查看参与说明」（参加案内を見る）にフォーカス枠が出ます。 |
| `Shift+Tab` → `Tab` | 「跳到主要内容」に戻り、また主リンクへ進めます。飛ばされず、閉じ込められません。 |
| `Enter` | フォーカスが「参与说明」の区画に移り、アドレスの末尾が `#participation` になります。ここには申込方法は未定と書かれたままです。 |
| `Tab` → `Enter` | 枠が「回到活动标题」（イベント名に戻る）へ移り、実行するとフォーカスが見出しに戻って、アドレスの末尾が `#event-title` になります。 |

不具合ページでは、**2 回目の Tab が主リンクを飛び越し**、下の「回到活动标题」に着きます。最初にずれたキーと実際の着地点を記録してから Codex に渡してください。「ボタンが壊れている」とだけ言うと、もともと正しいアドレスを直しに行くかもしれません。

```text
work/index.html だけを直してください。ページ先頭から Tab を 2 回押すと、フォーカスが「查看参与说明」を飛び越して「回到活动标题」に着きます。
既存の href、イベント情報、フォーカス枠は維持し、申込フォームを追加せず、ネット接続や送信もしないでください。
主リンクを Tab の順序から外している属性を見つけてください。修正後は再テストするキーを列挙し、実際に確認していない結果は空欄にしてください。
```

**修正後は最初からもう一度たどります。** [参考の修正](/downloads/keyboard-event/solution/index.html)は、主リンクの `tabindex="-1"` を削除するだけで、`href` のあるリンクが通常の Tab 順序に戻ります。ページ全体の一括置換はしないでください。移動先の区画はこの属性を残すことで、ページ内移動でフォーカスを受け取りつつ、Tab の停止位置を増やしません。別の新しいタブで表の 7 つのキーをもう一度押し、2 回の実際の着地点を並べて書きます。

[実測記録](/downloads/keyboard-event/validation/record.md)には、同じ Chromium で修正前後の各段階のフォーカスとアドレスがあります。最初の Tab でブラウザーのツールバーに入る場合は、ページにフォーカスがあるか、ブラウザーが Tab でのリンク移動を許可しているかを確認し、環境の違いを記録してください。この一つの経路が通っても、スクリーンリーダー、全ブラウザー、サイト全体のアクセシビリティ検収をしたことにはなりません。

## 実際の表示修正と検証範囲

著者が最初にスマートフォン表示を確認したとき、飾りの本の文字がカードからはみ出しました。狭い画面用の文字サイズと内側余白を調整し、再確認しました。デスクトップとスマートフォン表示、キーボードフォーカス、メインボタン、事実F1～F7の観察記録は[ブラウザー確認記録](/downloads/reading-event/validation/browser-review.md)にあります。

すべてのブラウザー、実機のスマートフォン、スクリーンリーダーによる一連の操作、独立した読者の完了は検証していません。サイトは公開しておらず、モデルの成功率も測定していません。公開前には、ホスティング先、公開内容、デプロイ権限を別途確認してください。

次へ：[差分を確認する](/ja/guide/quality/review-diffs/) · [失敗からの復旧演習](/ja/guide/reference/troubleshooting/failure-recovery-lab/)
