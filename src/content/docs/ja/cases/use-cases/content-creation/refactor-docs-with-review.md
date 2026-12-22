---
title: レビュー付きドキュメント改修
description: "Astro/Starlight のドキュメントサイトを小さく改修します。中国語 1 ページと訳文 2 つで、期限切れの印付け、本文の修正、共有ダウンロードの検証を練習します。"
locale: ja
source_locale: zh-CN
source_revision: '6873734'
translation_status: draft
translated_at: '2026-12-22'
caseCategory: development
directoryOrder: 75
contentType: case
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Darwin arm64、Python 3.12.11 標準ライブラリ。"
  summary: "実行したのは翻訳ずれの演習のみ。不良例は終了コード 1、ページごとの確認後は 0。回帰テスト 3 件が成功。サイトのビルド手順は例示で、独立した翻訳レビューやクライアント実測はしていない。"
  evidence:
    - label: "オフライン確認コマンド、想定される失敗、実際の結果"
      href: /downloads/translation-drift/validation/run.md
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: "中国語 1 ページ、意図的に誤った訳文 2 つ、オフライン検証スクリプト、ページごとの確認用参考"
    license: CC0-1.0
    version: 1.0.0
---

本事例では、複数の Markdown ファイル、サイドバー設定、ビルド検証を扱う **コンテンツエンジニアリング** のタスクを紹介します。技術構成は本ハンドブックと似ていますが、この手順は任意の静的サイトに応用できます。

訳文の更新だけを練習したい場合は、[1 ページ 2 訳のオフライン演習](#translation-drift)へ直接進んでください。先にドキュメントサイトを作る必要はありません。

## メタデータ

| 項目 | 値 |
|---|---|
| 領域 | コンテンツ制作 / ドキュメントエンジニアリング |
| 入口 | CLI または IDE |
| リスク | 中（リンクとナビゲーションが多い） |
| 所要 | 1〜3 時間（規模による） |

テンプレート参照：[事例テンプレート](/ja/cases/use-cases/case-study-template/)

## 背景

新章追加後、次が必要：

1. `astro.config` のサイドバー slug 更新
2. ページ内相対リンク修正
3. `npm run build` がエラーゼロ

人は slug を見落としがち——Agent の**チェックリスト実行 + ビルド検証**に向く。

## 準備

- [ ] クリーンな git ブランチ
- [ ] ローカル `npm run build` が動作
- [ ] 新ページパスとサイドバー配置先のリスト

## タスクプロンプト（例）

```text
目標：12-reference 配下に environment-variables.md を追加し、サイドバーとインデックスリンクに接続する。
制約：src/content/docs と astro.config.mjs のみ変更。依存はアップグレードしない。
受け入れ：npm run build 成功。死リンクなし。
手順：先に設定、次に md、最後に 12-reference/index.md を更新。
```

## 実行メモ

- **設定がコンテンツより先**：slug 欠落のビルドエラーを避ける
- 3〜5 ファイル単位でコミットしレビューしやすく
- [探索—計画—実行—検証](/ja/cases/workflows/explore-plan-execute-verify/) を使用

## チェック

- [ ] 各サイドバー slug に対応ファイルがある
- [ ] 内部リンクが相対パス規約に従う
- [ ] ビルドログに Starlight 警告なし（チームがゼロ警告を要求する場合）

<a id="translation-drift"></a>

## 中国語の原文を直した。他の言語に古い手順を教えさせないには？

中国語のショッピングカート教材で「原本を直す」が「先にコピーし、コピーだけを直す」に変わり、ダウンロードするチェックリストも v2 になりました。英語の読者はなおも原本を壊し、日本語の読者は最後の手順で存在しないリストをクリックします。どちらのページもビルドは通ります。訳文に `reviewed` とあっても、前回誰かが見たという意味にすぎません。

<figure class="workshop-illustration">
  <img src="/illustrations/en/translation-drift.webp" srcset="/illustrations/en/translation-drift-560.webp 560w, /illustrations/en/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="異なる印の付いた 3 枚のカードが、原文フォルダーとダウンロードトレイに線でつながり、虫眼鏡がつなぎ目を確認している。" loading="lazy" decoding="async">
  <figcaption>版の印は確認を促すだけです。読者がどのファイルを直し、どこからダウンロードするかは本文をたどって確かめます。</figcaption>
</figure>

[1 ページ 2 訳のオフライン演習（ZIP、v1.0.0）をダウンロード](/downloads/translation-drift/translation-drift-1.0.0.zip)してください。展開して `drift.py` のあるディレクトリでターミナルを開きます。必要なのは Python 3.10+ だけで、約 20〜30 分です。次のコマンドを一つずつ実行します。Windows では `python3` を `py -3` に置き換えられます。演習のページは中国語、英語、日本語です。

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

1 つ目は新しい `work/` を作るだけで、入力の原本は残ります。2 つ目は終了コード **1** になるはずです。英語は `EDIT_TARGET`、日本語は `DOWNLOAD`、両方に `REVIEW` が出ます。`input/zh-before.md.txt` と `work/zh.md` を比べ、「操作対象が変わった」と「リストが変わった」を区別します。3 つ目は期限切れの訳文 2 つを `stale` にし、**古い `source_revision` は残します**。ラベルを変えても訳文を直したことにはなりません。

| どのページ | コピーで直すのはここだけ | 確認の動作 |
|---|---|---|
| `work/en.md` | 手順 2 の `starter/cart.js` → `work/cart.js` | 訳文を読みます。先にコピーしてコピーだけを直す内容になっていますか。「だけ」を落とさず、原本を修正対象にしないでください。 |
| `work/ja.md` | ダウンロード先 `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | 共有ファイルに言語の接頭辞は付けません。`work/public/downloads/cart-check-v2.txt` を開き、新版のリストであることを確認します。 |

まず英語を直して `python3 drift.py check` を実行します。対象の誤りは消えますが、`stale` は残るべきです。一文ずつ照合した後、一度に一言語だけ確認します。日付は実際の確認日に変えてください。

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# ここで初めて日本語を直し、リストを開いて確認する。
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

途中は `en: OK` で日本語はまだ赤、終了コード **1**。最後に `en: OK`、`ja: OK` で **0** になります。各レビューで `source_revision`、`translation_status`、`reviewed_at` が更新されます。赤と緑の出力、本文の差分 2 か所を保存してください。直さずに `review` を実行すると失敗します。版番号を一括更新して赤を消すのもやめましょう。

**緑の表示に訳文を読ませないでください。** 英語の “only” を “never” に変えてもパスは同じで、検証は通るかもしれません。確認するのはこの演習のパス、リンク、レビュー記録だけです。パック内の `reference/` に参考結果が 2 つあり、`python3 test_drift.py` は一時ディレクトリで独立して再現するので、あなたのコピーには触れません。自分のサイトに持ち帰るのは「影響ページを洗い出す → 期限切れにする → 本文を直して人が確認する → 言語ごとに確定する」という手順で、演習スクリプトで全サイトの訳文に合格印を押すことではありません。

## 失敗回復

| 問題 | 対応 |
|---|---|
| サイドバー slug エラー | slug 修正または astro ドキュメントに従い md 追加 |
| 死リンク | `grep` で対象パス。リンク修正またはページ追加 |
| ビルド OOM | 分割変更。ローカルで Node メモリ増 |

## 振り返り

- 3 回目の同種「新章 + サイドバー」は Skill 化を検討
- ROADMAP 項目をチェックしドキュメントと計画を整合

## 参考
- 本リポジトリの実際の M2 ドキュメント反復フロー
