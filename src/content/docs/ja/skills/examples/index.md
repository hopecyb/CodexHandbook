---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "このページは例のナビゲーションページです。掲載する執筆、レビュー、調査、自動化の例は、いずれも現在の Codex/Skills で扱える一般的な workflow の種類です。"
  checkedAt: "2026-07-26"
title: Skill の例
description: 執筆、レビュー、調査、自動化、アップグレード計画、リリースノート、セキュリティ点検、翻訳同期の例への入口です。
locale: ja
source_locale: zh-CN
source_revision: 'f706ad4'
translation_status: draft
translated_at: 2026-11-30
---

まず教材の状態を確認してから、例を選んでください。完全パッケージには入力、参考資料、検証スクリプトが含まれます。ひな形はリソースの追加と実際の検査が必要で、そのまま検証済みワークフローとして扱うことはできません。

| 例 | 教材の状態 | 検査済みの範囲 |
|---|---|---|
| [執筆 Skill](/ja/skills/examples/writing-skill/) | source-backed-writer の完全ダウンロードパッケージ | 構造の回帰テスト 8 項目に合格。事実と文体は著者による自己確認で、モデルの品質は未測定 |
| [レビュー Skill](/ja/skills/examples/review-skill/) | scoped-review の完全ダウンロードパッケージ | 差分範囲の回帰テスト 7 項目に合格。モデルのルーティングと検出率は未測定 |
| [調査 Skill](/ja/skills/examples/research-skill/) | evidence-research の完全ダウンロードパッケージ | 出典と証拠構造の回帰テスト 8 項目に合格。モデルの調査品質は未測定 |
| [自動化 Skill](/ja/skills/examples/automation-skill/) | quiet-link-monitor の完全ダウンロードパッケージ | 状態テスト 8 項目に合格。実際のスケジューリングと配信は未測定 |
| [依存関係のアップグレード計画](/ja/skills/examples/dependency-upgrade-planner/) | dependency-upgrade-planner のソース教材パッケージ | 読み取り専用計画の回帰テスト 8 項目に合格。実際のインストールと互換性は未測定 |
| [リリースノートの下書き](/ja/skills/examples/release-notes-drafter/) | release-notes-drafter のソース教材パッケージ | 分類と境界の回帰テスト 8 項目に合格。文章の事実確認と実際の公開は未測定 |
| [軽量セキュリティ点検](/ja/skills/examples/security-review-lite/) | security-review-lite のソース教材パッケージ | 静的ルールの回帰テスト 8 項目に合格。完全なセキュリティ監査ではなく、検出率は未測定 |
| [翻訳のずれのレポート](/ja/skills/examples/doc-translation-sync/) | doc-translation-sync のソース教材パッケージ | 構造のずれの回帰テスト 8 項目に合格。訳文の意味的な品質は未測定 |

関連ページ：[最初の Skill を作る](/ja/skills/create-your-first-skill/)。

[ワークフローの評価方法](/ja/guide/quality/workflow-evaluation/)を使い、起動、境界、形式、品質、所要時間をそれぞれ記録してください。例のスクリプトが合格しても、モデル全体の成功率を示すものではありません。
