---
title: Automations と Scheduled tasks
description: ChatGPT で、時刻または対応する App のイベントに応じて、検証済みのタスクを実行します。
locale: ja
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification:
  status: verified
  products: "ChatGPT Web / モバイル App / デスクトップ App。CLI と IDE は準備とテストにのみ使用し、管理画面は提供しません"
  checkedAt: '2026-11-19'
---

Automations は時刻に従って実行できるほか、対象となるアカウントでは、対応する App のイベントをトリガーにすることもできます。定期レポート、継続的なフォローアップ、範囲を限定したイベントの流れに向きます。それでも、任意の webhook や汎用の CI 自動化と同じではありません。

![イラスト：大きな時計とカレンダーの下を回るループコンベヤー。検証済みのタスクカードが予定どおり実行されてレポートを出し、人間のレビュアーが確認して承認し、いつでも一時停止できる](/illustrations/ja/automations-schedule.webp)

## 適しているかを先に判断する

| 適している | 適していない |
|---|---|
| 入力元が安定し、出力をレビューできる | 実行のたびに問題を定義し直す必要がある |
| 時刻や間隔で起動する、または対応する App のイベントで起動する | 任意の独自 webhook、未対応のリポジトリイベント |
| 読み取り専用の確認、要約、下書き | 無人で main ブランチへマージする、または一括削除する |
| 「変更なし」と停止条件が明確 | 失敗後に無限に再試行する |

## 現在の管理画面

- ChatGPT Web、モバイル版、デスクトップ App の現在利用できる入口で作成と管理を行う。具体的な入口はアカウント、プラン、提供状況による。
- Codex CLI と IDE 拡張機能には Scheduled の管理画面がない。先にプロンプト、Skill、スクリプトをテストする用途に向く。
- デスクトップ App ではローカルプロジェクトまたは隔離された worktree をタスクで利用できるが、PC の電源が入り、App が実行中で、プロジェクトがディスク上に残っている必要がある。
- Web の定期タスクは、アップロードしたコンテキスト、接続ツール、Skills、Plugins を利用できるが、ローカル PC のフォルダへ直接アクセスできない。

## 三つのトリガーの境界

| 種類 | 例 | 適した入口 |
|---|---|---|
| 時刻トリガー | 毎週月曜にレポートを生成 | Scheduled task |
| 対応する App のイベント | GitHub の PR review、comment、commit update、merge。Gmail や Slack などの対応済みイベント | Automation / Team Task。現在のコネクターのメニューが基準 |
| 任意のリポジトリ／システムイベント | 独自の webhook、任意の push pipeline | CI、GitHub Actions、webhook、SDK |

## このグループの入口

- [定期タスクの完全ガイド](/ja/skills/automations/scheduled-tasks/)：実行方法の選択、長期間使えるプロンプト、権限、検収を扱う

## 公式情報

- [OpenAI：Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI：What’s new](https://learn.chatgpt.com/docs/whats-new)
