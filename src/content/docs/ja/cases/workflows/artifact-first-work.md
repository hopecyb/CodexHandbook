---
title: 成果物優先
description: まず最終成果物の形とパスを約束し、ステップを逆算する——ドキュメント、設定、レポートなどの成果物に適する。
locale: ja
source_locale: zh-CN
source_revision: 'db770b2'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11。同梱のローカルサンプル。"
  summary: "固定サンプル 4 件。約束、提案、担当者、期限を確認し、自由記述の表現は評価しない。"
  evidence:
    - label: "サンプル、検収基準、再実行方法"
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: "会議の発言、空の行動項目表、参考解答、項目チェック"
    license: CC0-1.0
    version: 1.0.0
---

**成果物優先**は、まず成果物の形と配置を明確にし、Codex にステップを逆算させる方法です。Markdown ドキュメント、OpenAPI、マイグレーションスクリプト、スライドアウトラインなど出力が明確なタスクに適し、[仕様駆動](/ja/cases/workflows/specification-driven-work/) と組み合わせても使えます。

## このページの重点

- プロセスの詳細ではなく成果物構造の記述方法
- 複数ファイル成果物の一貫性チェック
- [ファイルと成果物](/ja/guide/files-and-artifacts/) 機能との整合

<span id="meeting-actions"></span>

## 会議メモを追跡できる行動項目にする

会議後に同僚へ送る表では、「私が担当する」と「あの人に聞いてみては」を区別する必要があります。[会議の行動項目演習パック（ZIP）をダウンロード](/downloads/meeting-actions/meeting-actions-1.0.0.zip)して展開し、`starter/notes.md` の会議メモ 5 文を Codex に渡します。表では中国語資料の固定の状態を 3 つ使います：`已承诺`（約束済み）、`提议`（提案）、`待确认`（要確認）。

<figure class="workshop-illustration">
  <img src="/illustrations/en/meeting-actions.webp" srcset="/illustrations/en/meeting-actions-560.webp 560w, /illustrations/en/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="会議机のそばの空席。机には、誰かが記入したタスクカードと、まだ引き受け手のないメモが置かれている。" loading="lazy" decoding="async">
  <figcaption>誰が何を言ったかを記録してから、約束か、提案か、要確認事項かを判断します。</figcaption>
</figure>

```text
starter/actions-template.csv の見出しに従い、会議メモを my-actions.csv にまとめてください。原稿は変更しないでください。各項目に内容、状態（README.md の 3 つの状態の原文をそのまま使う）、担当者、期限、元の文の番号と原文を書き、次にどうフォローするかも記してください。担当者や時期が確定していなければ「未定」とし、提案した人を実行者にしないでください。資料の簡体字の見出し、状態、引用は字体を変換せずそのまま使ってください。確定した期限は YYYY-MM-DD HH:MM で書きます。
```

**検収では行数を数えるだけにしないでください。** M02 では方晴が申込ページの文案を引き受け、締め切りも示しています。M05 では周禾がロードマップの確認を約束していますが、日付はありません。どちらも約束ですが、期限を書けるのは最初の行だけです。さらに 2 行を確認します。M03 は提案で、M04 で名前が出た林舟は仕事を引き受けていません。

まず出力を自分の言葉で読み、それから `solution/actions.csv` と照合するか、演習フォルダーで `python3 scripts/check.py my-actions.csv` を Codex に実行させて、4 件の引用と主要項目を確認します。次は[納品判定の問題](/ja/guide/quality/definition-of-done/#delivery-verdict)に進めます。

## 最小限の実践方法

```text
目標成果物：
- docs/api/auth.md（3 セクション：概要、エンドポイント、エラーコード）
- スタイルは @docs/api/users.md と一致

まず目次アウトラインと各節の要点を出力してください。全文は書かないでください。
確認後に生成し、内部リンクが有効か自己チェックしてください。
```

## 推奨ワークフロー

```text
成果物リストの定義（パス + 形式 + サンプル参照）
    → アウトラインまたは骨格ファイル
    → 人間による確認
    → 内容の充填 + 相互リンク
    → 検証（lint、リンクチェック、プレビュー）
```

視覚的成果物にはスクリーンショットまたはプレビュー説明を要求できる。[成果物の検証](/ja/guide/quality/verify-artifacts/) を参照。

## よくある誤り

- 成果物パスがリポジトリ規約と不一致（誤ったディレクトリに配置）
- 単一ファイルのみ生成し、ナビゲーションと index 更新を無視
- サンプルと照合せず、スタイルが不統一
- バイナリ成果物（pptx/docx）の人間による開いて検収する方法を説明しない

## 安全境界

- 生成物に第三者の著作権コンテンツが含まれる場合、人間によるコンプライアンスチェックが必要
- 本番設定パスを上書きせず、まずブランチまたは `draft/` で成果物を作成する

## 受け入れチェックリスト

- [ ] 宣言されたすべてのファイルが存在し、開ける
- [ ] 形式と参照サンプルが一致する
- [ ] リンク/目次/Frontmatter が有効
- [ ] [完了の定義](/ja/prompts/define-done/) に合致する
