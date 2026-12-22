---
title: AI アプリケーションロードマップ
description: 論文、製品発表、技術記事、筆者の学習提案を区別し、各テーマから実践へ進みます。
locale: ja
source_locale: zh-CN
source_revision: '95054c7'
translation_status: draft
translated_at: '2026-12-22'
prev: false
next:
  link: /ja/ai-roadmap/timeline/
  label: 出来事とテーマの索引
verification:
  kind: source-checked
  checkedAt: "2026-11-19"
  summary: ロードマップの出来事は引き続き一次資料に基づいて整理しています。テーマの歴史を製品の更新履歴と取り違えないよう、現在の製品変更への入口を別に追加しました。
  evidence:
    - label: OpenAI Changelog
      href: https://learn.chatgpt.com/docs/changelog
    - label: OpenAI What's new
      href: https://learn.chatgpt.com/docs/whats-new
---

このマップでは、確認可能な公開上の出来事と学習上の提案を分けています。**日付が示すのは表に載せた論文、発表、記事だけです。概念の誕生、業界への普及、機能の成熟を自動的に意味するものではありません。** 異なる技術は併用でき、時系列が必須の学習順序になるわけでもありません。

各テーマのページには一次資料、適用範囲の限界、サイト内の演習があります。出典の確認はソフトウェアの実行テストではありません。元の URL は維持しているため、URL 内の年月と修正後の出来事の日付が異なる場合があります。本文の日付を基準にしてください。

## 現在の製品変更への入口

このページはテーマと公開された出来事のロードマップであり、**2026 年の製品更新履歴ではありません**。2026-11-19 時点の現行製品には、このほかに GPT‑6.2 Sol/Astra、Hooks GA、対応する App のイベントをトリガーにする Automations/Team Tasks、Record & Replay、Appshots、ブラウザーの annotations、モバイルからのリモート操作などの機能があります。プラン、地域、クライアント、成熟度はそれぞれ異なるため、このロードマップだけで自分のアカウントで使えるかを判断しないでください。

- モデル選び：[ChatGPT と Codex のモデルの選び方](/ja/guide/reference/model-selection/)
- 自動化：[Scheduled tasks](/ja/skills/automations/)
- 公式の最新情報：[Changelog](https://learn.chatgpt.com/docs/changelog) · [What’s new](https://learn.chatgpt.com/docs/whats-new)
- 新機能の公式ページ：[Hooks](https://learn.chatgpt.com/docs/hooks) · [Record & Replay](https://learn.chatgpt.com/docs/extend/record-and-replay) · [Appshots](https://learn.chatgpt.com/docs/appshots)

製品に関する事実は、上記の日付付きの入口で確認してください。以下の年表は、引き続きテーマの歴史と学習の道案内だけを扱います。

![AI アプリケーション工学ロードマップ：Harness Engineering、Skills、コンテキスト工学、マルチエージェント協調、ツール利用、MCP、関数呼び出し、プロンプト工学、RAG を新しい順に並べ、日付は下の表と一致](/illustrations/ja/roadmap-ai-application.webp)

## 確認可能な出来事

| 日付 | 種類 | テーマと具体的な出来事 |
|---|---|---|
| 2026-02-11 | 技術記事 | [Harness Engineering（実行ハーネス工学）](/ja/ai-roadmap/timeline/2026-02-harness-engineering/): Harness engineering の技術記事 |
| 2025-10-16 | 技術記事 | [Skills（スキル）](/ja/ai-roadmap/timeline/2026-04-skills/): Agent Skills の公開紹介 |
| 2025-09-29 | 技術記事 | [Context Engineering（コンテキスト工学）](/ja/ai-roadmap/timeline/2025-09-context-engineering/): コンテキスト工学の記事 |
| 2025-06-13 | 技術記事 | [Multi-agent（マルチエージェント協調）](/ja/ai-roadmap/timeline/2025-06-multi-agent/): マルチ Agent 調査システムの技術記事 |
| 2025-03-11 | 製品発表 | [Tool Use（ツール利用）](/ja/ai-roadmap/timeline/2025-03-tool-use/): Agent ツールの発表 |
| 2024-11-25 | プロトコル公開 | [MCP（モデルコンテキストプロトコル）](/ja/ai-roadmap/timeline/2024-11-mcp/): MCP の公開発表 |
| 2023-06-13 | 製品発表 | [Function Calling（関数呼び出し）](/ja/ai-roadmap/timeline/2023-06-function-calling/): Function Calling の公開発表 |
| 2022-11-30 | 製品発表 | [Prompt Engineering（プロンプト工学）](/ja/ai-roadmap/timeline/2022-11-prompt-engineering/): ChatGPT の公開発表 |
| 2020-05-22 | 論文発表 | [RAG（検索拡張生成）](/ja/ai-roadmap/timeline/2023-11-rag/): RAG の原論文と投稿履歴 |

## 個別のプロジェクト

次のプロジェクトは、確認できていない初公開日によって順序を付けず、個別に読んでください。

- [OpenSpec（仕様駆動開発）](/ja/ai-roadmap/timeline/2026-01-openspec/): プロジェクトの公式リリースページには v1.0.0（The OPSX Release）のリリースノートがあります。今回の確認では、このバージョンからプロジェクトの初公開日を推定せず、証拠で確認できない npm の初公開日も採用しません。
- [OpenClaw（個人向け AI アシスタントプロジェクト）](/ja/ai-roadmap/timeline/2026-01-openclaw/): このページでは、OpenClaw の公式リポジトリをプロジェクトの同定と説明の情報源とします。初公開を確認するのに十分な証拠が得られなかったため、初公開日は表示しません。

## 現在のタスクに合わせて演習を選ぶ

- 初めて使う場合：[初心者パス](/ja/guide/learning-paths/)から始めましょう。先に年表をすべて学ぶ必要はありません。
- タスクの指示を改善する場合：[プロンプト比較教材](/ja/prompts/comparison-lab/)で出力と採点を保存します。このサイトにはモデルの有効性を実測した結論はまだありません。
- 資料による裏付けが必要な場合：[出典付き記事](/ja/cases/write-an-article/)で結論と証拠の対応を練習します。
- 安定した再利用が必要な場合：[Skill の例](/ja/skills/examples/)を選び、入力、境界、検証記録を確認します。
- 実行が繰り返し失敗する場合：[失敗復旧ラボ](/ja/guide/reference/troubleshooting/failure-recovery-lab/)でログを読み、一度に一つの変数だけを修正する練習をします。

テーマの学習価値は現在のタスクで決まります。この欄では、共通の測定根拠がない「rising」「emerging」などのラベルで業界全体を段階分けしません。
