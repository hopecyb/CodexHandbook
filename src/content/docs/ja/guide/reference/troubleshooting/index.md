---
title: トラブルシューティング索引
description: 症状、失敗した段階、観察できる根拠に応じて、問題を調べる経路を選びます。
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: サイト内のCLI、認証、権限、Cloud、MCPのトラブルシューティングを相互に確認しました。本ページは症状別の案内であり、アカウントやクライアントの障害を再現したと主張するものではありません。
  evidence:
    - label: CLIのトラブルシューティング
      href: /guide/cli/troubleshooting/
    - label: ログインと認証
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Cloudのトラブルシューティング
      href: /guide/web-and-cloud/troubleshooting/
    - label: MCPのトラブルシューティング
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
locale: ja
source_locale: zh-CN
source_revision: '2532231'
translation_status: draft
translated_at: 2026-11-30
---

問題が起きてもApp、CLI、IDE、Cloudのどこを調べればよいかわからない場合は、この表から次のページを選びます。まず**最初に失敗した段階**を探してください。インストール、ログイン、起動、実行、受け入れ確認のどれでしょうか。再インストール、設定変更、モデル変更を同時に行わないでください。

## 症状 → 参照先

| 症状 | 先に確認する根拠 | 参照先 | まだ行わないこと |
|---|---|---|---|
| インストールできない、またはコマンドが見つからない | 使用クライアント、OS、インストール方法。CLIのヘルプを表示できるか | [CLIのインストール](/ja/guide/getting-started/install-cli/) · [デスクトップのトラブルシューティング](/ja/guide/desktop-app/troubleshooting/) · [IDEのトラブルシューティング](/ja/guide/ide/troubleshooting/) | すべてのクライアントをまとめて再インストールする |
| ログインできない、または認証に失敗する | 現在の認証情報、ワークスペース、機密情報を除いたエラー、発生段階 | [ログインと認証](/ja/guide/getting-started/sign-in-and-authentication/) | ログインファイルやキーを貼り付ける |
| ログイン済みだがモデルや機能を使えない | アカウントのアクセス権、プラン、ロール、使用量、管理者ポリシー | [アカウントとアクセス](/ja/guide/getting-started/account-plans-and-access/) · [モデルの選び方](/ja/guide/reference/model-selection/) | アクセス制限をインストール失敗とみなす |
| CLIの起動や設定に異常がある | バージョン、ヘルプ出力、直近の単一の設定変更 | [CLIのトラブルシューティング](/ja/guide/cli/troubleshooting/) · [設定の基礎](/ja/guide/customization/configuration/config-basics/) | 設定をすべて削除する |
| ファイルが見つからない、違うディレクトリを変更する | 実際の作業ディレクトリと入力の相対パス | [CLIのトラブルシューティング](/ja/guide/cli/troubleshooting/) | 不足した入力をAgentに作り直させる |
| ファイルの書き込みやツール操作が拒否される | 拒否された対象、操作、権限設定 | [権限と承認](/ja/guide/foundations/permissions-and-approvals/) · [CLIの承認とサンドボックス](/ja/guide/cli/approvals-and-sandbox/) | メッセージを消すためにすべての権限を開放する |
| 読み書きはできるがネットワークに失敗する | 接続が必要なドメイン、実行場所、失敗段階 | [サンドボックスとネットワーク](/ja/guide/foundations/sandbox-and-network/) · [Cloudのインターネットアクセス](/ja/guide/web-and-cloud/internet-access/) | ファイル権限からネットワーク権限を推測する |
| Cloudのクローンや環境準備に失敗する | リポジトリの認可と準備段階のログ | [GitHubの接続](/ja/guide/web-and-cloud/connect-github/) · [Cloudのトラブルシューティング](/ja/guide/web-and-cloud/troubleshooting/) | いきなり業務コードを変更する |
| Cloudで変数が不足する、またはPRに失敗する | 変数名と範囲、対象ブランチ、元のメッセージ | [Secretsと変数](/ja/guide/web-and-cloud/secrets-and-variables/) · [PRの作成](/ja/guide/web-and-cloud/create-pull-requests/) | secretを表示したり、ブランチ保護を解除したりする |
| MCPが起動しない、ツールが表示されない、またはタイムアウトする | 設定、起動、認証、呼び出しのどの層で失敗するか | [MCPのトラブルシューティング](/ja/skills/mcp/debugging-mcp/) | すべてのサーバーを同時に更新する |
| 長いタスクで制約を忘れる、コンテキストが混乱する | 現在の目標、必要なファイル、矛盾または重複した指示 | [焦点を保つ](/ja/guide/context/keep-context-focused/) · [コンテキストの圧縮](/ja/guide/context/compaction/) | 古い会話全文をさらに積み重ねる |
| 実行は終わったが結果が違う、またはexecに失敗する | 実際のdiff、終了ステータス、成果物、独立した検査 | [結果の確認](/ja/guide/getting-started/review-the-result/) · [非対話モード](/ja/guide/cli/non-interactive-mode/) · [プロンプトのトラブルシューティング](/ja/prompts/prompt-debugging/) | 「完了」だけを根拠に結果を受け入れる |
| ファイルを壊した、または範囲外を変更した | 変更前の状態、既存の作業、今回のdiff | [取り消しと復元](/ja/guide/getting-started/undo-and-recover/) | 作業スペース全体をリセットする |
| 移行後にルールが効かない、または権限が変わった | 元のルール、移行先のルール、適用範囲、移行差分 | [ほかのツールからの移行](/ja/guide/reference/migrate-from-other-tools/) | 名前を変えれば完全互換になると仮定する |
| 利用方法や課金方法を選べない | 作業場所、ログイン方法、課金方法 | [クライアントの選び方](/ja/guide/choose-your-client/) · [よくある質問](/ja/guide/reference/faq/) | ツールの選択を障害の修復とみなす |

## 最小限の記録から単一変数の再確認へ

最小限の例：「CLIのヘルプは表示できますが、演習用のコピーから `README.md` を読むとファイルが見つからないと表示されます。」すぐに再ログインするのではなく、先にディレクトリを確認します。

完全な記録には、個人情報を除いて次のテンプレートをコピーできます。

```text
クライアントとバージョン：
OSと作業ディレクトリ：
入力ファイルと変更を許可する範囲：
実際のコマンドまたは最短の操作：
期待する結果：
実際の結果、終了ステータス、機密情報を除いたログ：
最初に失敗した段階：
今回変更した1項目：
再確認の結果と未検証項目：
```

悪い例：「動かないので、モデルもネットワークも設定も変更済みです。」書き直し：「元のエラーを残します。モデル、入力、ネットワークは固定し、起動ディレクトリだけを修正して再試行します。」

検証では、同じ最小入力で変更前後の結果を比較します。効果がなければ今回の1項目の変更を取り消し、根拠を残します。既存の作業を上書きしないでください。具体的な操作は[エラーとメッセージのリファレンス](/ja/guide/reference/error-reference/)、短い問答は[FAQ](/ja/guide/reference/faq/)を参照します。

## ログを見ながら練習する

[5種類の失敗からの復旧記録](/ja/guide/reference/troubleshooting/failure-recovery-lab/)には、ダウンロードできる入力と実際のコマンドログがあります。出典の誤変更、引用番号、提案する入力との対応付け、ディレクトリの範囲、状態の破損を練習できます。各例に単一変数の修正と復元の記録があります。これらはローカルで設計した演習であり、クライアントのログインやネットワークの事故ではありません。

## まだ原因を特定できない場合

上記の機密情報を除いた記録を持って[公式リソース](/ja/guide/reference/official-resources/)を調べます。原因が不明なものを確認済みの製品不具合と書いたり、実行していない復旧手順を成功記録として書いたりしないでください。
