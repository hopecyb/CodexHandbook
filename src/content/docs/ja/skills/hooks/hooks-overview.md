---
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-18"
  summary: Checked against the OpenAI Hooks documentation and the public source, license, and Codex integration documentation for HOL Guard 3.x. The third-party section is source-checked only; this site did not install it or independently test its blocking behavior.
  evidence:
    - label: OpenAI Hooks documentation
      href: https://learn.chatgpt.com/docs/hooks
    - label: HOL Guard source and Apache-2.0 license
      href: https://github.com/hashgraph-online/hol-guard
    - label: HOL Guard Codex 3.x integration guide
      href: https://hol.org/guard/docs/guard/codex-harness
    - label: HOL Guard local and Cloud boundary
      href: https://github.com/hashgraph-online/hol-guard/blob/main/docs/guard/local-vs-cloud.md
legacyVerification:
  status: verified
  products: ローカル Codex ホストを使用する環境。CLI は信頼管理用の `/hooks` を提供
  checkedAt: "2026-08-25"
title: Hooks の概要
description: Hook の設定の検出、信頼審査、ハンドラー、安全上の境界を理解する。
locale: ja
source_locale: zh-CN
source_revision: '595bd2a'
translation_status: reviewed
translated_at: "2026-09-20"
reviewed_at: 2026-11-19
---

Hooks を使うと、Codex の Agent ループ中にコマンドスクリプトや、接続済み MCP サーバーのツールを実行できます。代表的な用途は、プロンプト内の秘密情報の検査、ツール呼び出しの制御、監査ログ、セッションの要約、終了前の検証です。

![Codex Hook のライフサイクル：セッション、ターン、ツール呼び出し、コンテキスト圧縮、サブエージェントのイベント](/illustrations/ja/flow-hook-lifecycle.webp)

図で最も重要な違いは、`PreToolUse` は対応するローカルツールの実行前に入力を拒否または変更できる一方、`PostToolUse` は実行後に発生し、すでに生じた副作用を取り消せないことです。

## 設定の検出元

Codex は有効な設定レイヤーの近くで次を探します。

- `~/.codex/hooks.json`
- `~/.codex/config.toml` 内の `[hooks]`
- `<repo>/.codex/hooks.json`
- `<repo>/.codex/config.toml` 内の `[hooks]`
- 有効な Plugin に同梱された Hook
- システムポリシー、MDM、Cloud、`requirements.toml` を通じて管理者が配布する managed Hook

プロジェクトの `.codex/` は、そのプロジェクトが信頼されている場合にのみ読み込まれます。複数の出所から一致する Hook があればすべて実行されます。優先度の高い設定レイヤーが低いレイヤーの Hook 一式を上書きするわけではありません。

同じレイヤーに `hooks.json` とインラインの `[hooks]` がある場合、Codex は両者を統合し、起動時に警告を表示します。可能な限り、1 つのレイヤーではどちらか一方の形式を使ってください。

## 非管理 Hook は必ず審査する

Codex は Hook 定義の hash に基づいて信頼を記録します。新規または変更された非管理 Hook は審査待ちとして扱われ、利用者が新しい定義を信頼するまでスキップされます。

CLI では `/hooks` を使って出所を確認し、変更を審査し、個別の非管理 Hook を信頼または無効化できます。Plugin に同梱された Hook も同じ信頼手続きを通ります。Managed Hook は組織ポリシーによって信頼されるため、利用者は個人用の Hook ブラウザーから無効化できません。

## 実行可能な 2 種類のハンドラー

| ハンドラー | 用途 | 主な境界 |
|---|---|---|
| `command` | stdin でイベントの JSON を受け取るローカルスクリプトを実行 | スクリプト自体がローカルプロセスの権限を持つため、依存関係と出力を審査する |
| `mcp_tool` | 接続済み MCP サーバーのツールを呼び出す | サーバーの起動や再接続は行わず、`SessionEnd` では使用できない |

現在の公式説明では、`prompt` と `agent` のハンドラーは設定として解析されても実行時にはスキップされます。動作する設定として記載しないでください。

## 実行時の動作

- 一致する複数の `command` Hook は並行して起動します。1 つの Hook が、すでに一致した別の Hook の起動を阻止することはできません。
- 多くの Hook の `timeout` はデフォルトで 600 秒です。`SessionEnd` はデフォルト 1 秒、最大 3 秒です。本番環境のガードスクリプトでも、短いタイムアウトを明示的に設定してください。
- `command` Hook の作業ディレクトリはセッションの `cwd` です。サブディレクトリから起動しても相対パスが壊れないよう、リポジトリのスクリプトは Git のルートからパスを解決します。
- 非同期 Hook はログや分析に適していますが、トリガーとなった操作をブロック、承認、変更、制御することはできません。

## 他の安全レイヤーとの関係

| レイヤー | 担当すること |
|---|---|
| サンドボックス | ファイル、ネットワーク、システム機能の境界 |
| 承認 | 高リスク操作の実行前に人が判断すること |
| コマンドルール | 既知のコマンドパターンに対する宣言的な許可・拒否 |
| Hook | ライフサイクル上の節目で実行する、カスタムのテスト可能なロジック |
| サーバー側の権限 | 外部システムで最終的に許される読み書き |

Hook がカバーするツールの範囲は、完全な安全境界ではありません。公式文書によると、一部の専用ツールの経路はデフォルトの Hook 経路を通らない場合があります。WebSearch のような Hosted tool も、ローカルの `PreToolUse` / `PostToolUse` を通りません。

## 導入する順序

1. まず `PostToolUse` または `SessionEnd` で機密情報を除いたログを取り、実際の動作を観察します。
2. 確度の高い問題には、`systemMessage` または追加コンテキストで注意を促します。
3. ルールが明確で、スクリプトに fixture があり、誤検知を許容できる場合に限って `PreToolUse` でブロックします。
4. Hook を CI、コミット前チェック、サーバー側の権限と整合させ、矛盾するポリシーを作らないようにします。

## サードパーティ製ツールの参考情報

保護用スクリプトを一から書きたくない場合は、[HOL Guard](https://github.com/hashgraph-online/hol-guard)を候補として評価できます。Apache-2.0 ライセンスのサードパーティ製オープンソースプロジェクトです。[Codex 3.x 統合ガイド](https://hol.org/guard/docs/guard/codex-harness)によると、インストーラーは `PreToolUse` や `PermissionRequest` などの Hook を登録します。また、起動 shim と一部の MCP プロキシを使い、対応するシェルコマンド、機密情報の読み取り、MCP 呼び出し、パッケージ操作を、ローカルポリシーに従って拒否、警告、または人による承認へ送ります。すべての操作を一律に停止して確認を求める仕組みではありません。Guard Cloud は別途提供される任意の有料サービスで、ローカル保護に Cloud へのログインは必要ありません。

これは OpenAI の公式ツールではなく、このサイトもブロック率や安全性を独自に検証していません。試す前に `hol-guard install codex --dry-run` を実行し、`~/.codex/config.toml`、起動コマンド、MCP 設定への変更を確認してください。さらに、現行バージョンの[対象範囲と障害時の動作](https://github.com/hashgraph-online/hol-guard/blob/main/docs/guard/harness-support.md)を確認し、Hook のエラーやタイムアウト、不正な戻り値によって操作が許可される可能性、アンインストールとロールバック手順をテストします。自作 Hook と同様に Codex のツール対象範囲に制限されるため、サンドボックス、最小権限、秘密情報の管理、サーバー側の制御の代わりにはなりません。

## 検収チェックリスト

- [ ] イベント名は現在の公式リストにあるものを使用している。
- [ ] matcher は必要なツールまたは出所だけを対象にしている。
- [ ] スクリプトには固定入力のテストと理解しやすいエラーメッセージがある。
- [ ] ログには token、完全なプロンプト、機密性の高いツール引数を保存しない。
- [ ] Hook の失敗、タイムアウト、無効化の経路を試している。
- [ ] チームが `/hooks` に表示される信頼状態の変化を理解している。

## 公式情報

- [OpenAI：Hooks](https://learn.chatgpt.com/docs/hooks)
