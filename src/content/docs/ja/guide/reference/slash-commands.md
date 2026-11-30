---
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: "CLI の /title が端末タイトルを、/rename が保存済みチャット名を対象にすることを確認。"
  evidence:
    - label: "OpenAI 公式 CLI コマンドリファレンス"
      href: https://learn.chatgpt.com/docs/developer-commands?surface=cli
title: スラッシュコマンドとショートカット入口
description: / コマンドと $ Skill 呼び出し——学習向け早見。引数を網羅したマニュアルの代替ではない。
locale: ja
source_locale: zh-CN
source_revision: '98131db'
translation_status: reviewed
translated_at: 2026-08-26
sidebar:
  order: 40
reviewed_at: "2026-11-30"
legacyVerification:
  status: verified
  products: App / CLI / IDE
  basis: 現在の公式 Desktop App Slash commands と Developer commands を照合し、作業面ごとにコマンドの集合が異なることを明確にしました。掲載したコマンドは現在の公式一覧に基づきますが、最終的な利用可否は composer の補完を基準にしてください。
  checkedAt: "2026-11-19"
---

初見のスラッシュコマンドは、覚えるべき呪文のように感じられます。名前を指定して呼び出せるショートカット入口と考えると分かりやすいです。

固定モードや内蔵フローへ素早く入る用途が多いです。スラッシュコマンド（`/command`）と [Skill](/ja/skills/overview/) の `$name` 呼び出しは関連しますが同一ではありません。具体的な一覧は**製品とアクセス権限によって変わり**、デスクトップ App、CLI、IDE、ChatGPT Web でも異なります。使用前は、現在の composer の `/` 補完と公式ドキュメントを基準にしてください。

## 概念の区別

| 入口 | 誰が起動 | 典型用途 |
|---|---|---|
| `/review` などスラッシュコマンド | あなたが `/` 入力 | 内蔵または設定済み固定フロー |
| `$skill-name` | あなたまたはモデル | プロジェクトまたはユーザー Skill |
| 自然言語 | あなた | 汎用タスク |

## 三者の直接区別

- `/コマンド`：チャットで能動的にショートカット入口を選ぶ
- `$skill`：あなたまたはモデルが Skill を名前で指定する
- 自然言語：要件を直接伝え、モデルに判断させる

既知フローへ素早く入りたいなら `/コマンド` が直接的です。

## それは何か

- ターミナルコマンドではない
- 神秘の黒魔術ではない
- チャット UI の「ショートカットボタン入口」と考えてよい

向くシーン：

- 入りたいフローが既に分かっている
- 毎回同じ意図を言い直したくない

## よくある誤解

### 1. スラッシュコマンド＝ターミナルコマンド

チャット UI のショートカット入口。shell で実行する `codex ...` ではありません。

### 2. リストは固定不変

製品、バージョン、環境で利用可能コマンドが異なる。**現在環境の補完リスト**が最も信頼できます。

### 3. スラッシュコマンドは承認とサンドボックスの影響を受けない

背後でファイル書き込み、コマンド実行、ネットワーク等を起動するなら、現在方針の制約を受けます。

### 4. スラッシュコマンドが分からないと Codex を使いこなせない

自然言語で大半のタスクは可能。スラッシュコマンドは慣れてからの高速化と固定入口向きです。

## 操作画面別の主なコマンド

以下はよく使う例で、網羅的な一覧ではありません。まず `/` を入力し、利用中のクライアント、アカウント、ワークスペースで使えるコマンドを確認してください。

### デスクトップ App / IDE

- `/plan`：複数ステップの計画モードへ切り替える
- `/review`：未コミットの変更をレビューするか、基準ブランチと比較する
- `/status`：chat ID、コンテキスト使用量、rate limits を確認する
- `/mcp`：MCP の接続状態を確認する
- `/init`：現在のプロジェクト向けに `AGENTS.md` のひな型を生成する

### CLI 固有のセッション制御

- `/permissions`：現在のセッションの権限方式を調整する
- `/agents`：Agent スレッドを確認または切り替える
- `/model`：現在のモデルを選択する
- `/status`：現在のセッション設定を確認する
- `/pets` / `/pet`：対応クライアントや端末でペット選択画面を開く
- `/statusline`：ステータスバーを設定
- `/title`：端末のウィンドウやタブのタイトルに表示する項目を設定。チャット名は変わらない
- `/rename`：後から探しやすいよう、現在のチャットの保存名を変更 ([OpenAI 公式 CLI コマンドリファレンス](https://learn.chatgpt.com/docs/developer-commands?surface=cli))
- `/theme`：画面のテーマを選択
- `/export`：現在のセッションをエクスポート
- `/recap`：セッションの要約を生成
- `/debug-config`：統合後の設定を確認
- `/keymap`：キーボードショートカットを表示・設定

ChatGPT Web には独自の composer コマンドメニューがあります。デスクトップ App や CLI のコマンドが Web でも同じ名前で使えるとは限りません。

## 使用時の注意

1. **先に `/` で確認**。現在環境が何をサポートするか見る。リストを暗記しない
2. チーム固定フローは **Skill + 文書** を優先。「ベテランだけ知るコマンド名」を減らす
3. スラッシュコマンドが起動する書き込み操作も、サンドボックスと承認の制約を受ける

## 直接試す方法

1. `/` を入力
2. 現在環境の一覧を見る
3. 名前と用途が分かるものを一つ試す

## 初回の試し方

1. `/` で現在提供を確認
2. 用途が分かるコマンドを一つ試す
3. 「モード切替」か「フロー実行」か観察
4. チームが長期再利用するフローなら Skill 化を検討

スラッシュコマンドはショートカット入口、Skill は長期再利用フロー、という分担が見えやすくなります。

## CLI コマンドとの違い

| | チャット内 `/` | ターミナル `codex …` |
|---|---|---|
| コンテキスト | 現在のセッションと添付ファイル | `--cd` / `-C` で指定したディレクトリ |
| 向く用途 | 対話探索 | スクリプト、CI |

スラッシュコマンドはチャット内ショートカット入口。現在環境の実際の提供を見る方が、コマンド名の暗記より有用です。

CLI サブコマンドは [CLI 対話モード](/ja/guide/cli/interactive-mode/) と [非対話モード](/ja/guide/cli/non-interactive-mode/)。完全パラメータ表は [CLI コマンドリファレンス](/ja/guide/reference/commands/)。

## 公式資料

- [Developer commands](https://learn.chatgpt.com/docs/developer-commands)
- [CLI reference](https://learn.chatgpt.com/docs/cli/reference)
- [Commands](https://learn.chatgpt.com/docs/reference/commands)
