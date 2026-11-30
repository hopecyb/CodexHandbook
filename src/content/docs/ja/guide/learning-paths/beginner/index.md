---
title: 初心者パス
description: 同じ合成資料を使って通知の作成、確認、復元を行う。5 つのステップにはそれぞれ入力と完了条件がある。
contentType: path
audiences:
- beginner
level: beginner
editorialStatus: review
sidebar:
  order: 40
prev: false
next:
  link: /ja/guide/learning-paths/beginner/01-talk-to-codex/
  label: 資料をダウンロードして最初のステップを始める
verification:
  kind: editorial
  checkedAt: '2026-09-18'
  summary: 一時ディレクトリでの 6 項目のファイル操作検証に合格した。モデルの出力、読者の所要時間、独力での完了はまだ検証していない。
assets:
- path: /downloads/first-project/first-project-1.0.0.zip
  purpose: 3 つの開始ファイル、筆者の参考資料、誤りのある例、記入用テンプレート 2 点
  license: CC0-1.0
  version: 1.0.0
locale: ja
source_locale: zh-CN
source_revision: '1cd6d28'
translation_status: reviewed
translated_at: '2026-09-20'
reviewed_at: "2026-11-30"
---

架空のイベント資料一式を使い、ファイルの読み取りから検証可能な通知の提出まで練習する。事前に Git やプログラミングを学んだり、依存関係をインストールしたりする必要はない。

[演習パッケージ一式をダウンロード](/downloads/first-project/first-project-1.0.0.zip) · [資料の説明](/downloads/first-project/README.md)

展開後、starter を新しい work フォルダーへコピーし、Codex で work を開く。元のファイルと筆者の参考資料を残し、演習を終えてから解答と比較する。クライアントのインストールやログインで困った場合は、[クイックスタート](/ja/guide/getting-started/)と[トラブルシューティング](/ja/guide/reference/troubleshooting/)を参照する。

| ステップ | すること | 完了の証拠 |
|---|---|---|
| [1. Codex と対話する](/ja/guide/learning-paths/beginner/01-talk-to-codex/) | 3 つのファイルを読むだけにし、用途と不明点を説明する | 申込方法の確認が必要と分かり、ファイルが変わっていない |
| [2. ファイルを扱う](/ja/guide/learning-paths/beginner/02-work-with-files/) | 通知に状態の注記だけを追加する | 1 つのファイルに 1 行だけ増える |
| [3. 明確なタスクを与える](/ja/guide/learning-paths/beginner/03-give-clear-tasks/) | 事実に基づいて通知を整理する | 事実が一致し、不明点を残し、範囲が正しい |
| [4. 結果をレビューする](/ja/guide/learning-paths/beginner/04-review-results/) | 誤りのある例を確認し、自分の成果物も点検する | 4 項目の誤りを特定し、実際の点検を記録する |
| [5. 最初の小さなプロジェクトを終える](/ja/guide/learning-paths/beginner/05-complete-first-project/) | コピーで復元を練習し、引き継ぎを書く | 復元したファイルが一致し、引き継ぎを追跡できる |

## パッケージの内容

ZIP に入っているのは `README.md`、`LICENSE.md` と、次の三つの教材フォルダーです。

- `starter/`：事実をまとめた資料、お知らせの下書き、変更してはいけない架空のメモ。このフォルダーだけを `work/` にコピーします。
- `references/`：著者の記入例と、わざと誤りを入れたお知らせ。該当するステップを終えてから照合します。
- `templates/`：レビュー記録と引き継ぎ記録の空のひな型です。

五つのステップにスクリプトは不要です。著者の自己検証用ディレクトリ `validation/` は公開 ZIP に含まれません。

イベントと場所はすべて架空で、資料のライセンスは CC0-1.0。演習で扱うのはローカルファイルだけであり、実際の申込、公開、メッセージ送信は行わない。

## 検証の範囲

筆者は一時ディレクトリで、最初のコピー、単一ファイルの変更、元ファイルの保護、障害の発生、復元の照合を実行した。スクリプトはモデルを呼び出しておらず、参考通知は筆者が作成した。本サイトではモデルの成功率、学習所要時間、読者による独力での完了をまだ測定していない。完了は、自分のファイルと点検記録で示す必要がある。
