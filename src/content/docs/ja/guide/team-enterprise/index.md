---
legacyVerification:
  status: "verified"
  products: "組織向けプラン / チーム機能（プランによる）"
  basis: "OpenAI の現在のヘルプセンターと Plugin・アプリのドキュメントでは、チームへの Codex/ChatGPT 導入に、ロール別アクセス、Plugin の有効化、操作の承認、データ境界、監査責任などのガバナンス機能が必要であることが引き続き強調されています。本ページはチームとエンタープライズ章の案内に限定し、ガバナンスモデルと読む順序を中心に扱い、特定の管理画面の経路には依存しません。"
  checkedAt: "2026-07-26"
title: チームとエンタープライズ
description: 導入、標準、管理、セキュリティガバナンスを整え、制御を保ちながら Codex の利用を拡大します。
sidebar:
  order: 70
locale: ja
source_locale: zh-CN
source_revision: '62b8606'
translation_status: draft
translated_at: 2026-11-30
---

**チームとエンタープライズ**の章は、エンジニアリング責任者、プラットフォーム・セキュリティチーム向けです。Codex を個人が使える状態から、チームで管理・監査・振り返りができる状態に進めることを重視します。[学習パス · チーム](/ja/guide/learning-paths/team/)と併せて読む場合、この章ではガバナンスと導入実務を中心に扱います。

現在は個人で使っている方や、基本的な使い方を学んでいる方は、後回しにして構いません。ここでは、多人数で利用するときの境界、手順、責任の整理を主に扱います。

主に扱うのは次の問題です。

- 誰が使えるか
- どの範囲まで操作できるか
- 問題が起きたときにどう追跡するか
- 高リスクの拡張をどう承認するか

![チームと複数の Agent が共有ルールを囲んで協働し、周囲にはガードレールがあり、審査台では人が署名して確認しているイラスト](/illustrations/ja/team-guardrails.webp)

## この章の内容

- [共有指示と Skill のメンテナンス](/ja/guide/team-enterprise/shared-instructions-maintenance/)：レビュー、バージョン、廃止・回収、四半期の点検。
- [コストと使用量のガードレール](/ja/guide/team-enterprise/cost-and-usage-guardrails/)：タスクの予算、停止条件、チームの週報。

- 小規模チームの試行から組織全体への展開までの道筋
- セキュリティ、コンプライアンス、拡張（Plugin/MCP）のリスク
- 本ハンドブックの他の章への相互参照

## 想定読者

| ロール | 最初に読むページ |
|---|---|
| EM / 責任者 | [脅威モデル](/ja/guide/team-enterprise/security/threat-model/) · [許容される利用](/ja/guide/team-enterprise/governance/acceptable-use/) |
| プラットフォームエンジニア | [チームルール](/ja/guide/customization/rules/team-rules/) · [Hooks](/ja/skills/hooks/hooks-overview/) |
| セキュリティ担当 | [Plugin と MCP のリスク](/ja/guide/team-enterprise/security/plugin-and-mcp-risk/) · [プロンプトインジェクション](/ja/guide/team-enterprise/security/prompt-injection/) |

## ガバナンスモデル（概念）

```text
ポリシー（組織管理、AUP）
    ↓
標準（AGENTS.md、承認済み拡張リスト）
    ↓
実行（ルール、サンドボックス、Hooks、CI）
    ↓
観測（監査、指標、振り返り）
```

## この章の案内（最初の一歩）

| テーマ | ページ |
|---|---|
| セキュリティ | [脅威モデル](/ja/guide/team-enterprise/security/threat-model/) · [Plugin/MCP のリスク](/ja/guide/team-enterprise/security/plugin-and-mcp-risk/) · [プロンプトインジェクション](/ja/guide/team-enterprise/security/prompt-injection/) |
| ガバナンス | [許容される利用のポリシー](/ja/guide/team-enterprise/governance/acceptable-use/) |

ロードマップでは adoption、administration、deployment-patterns などの詳細を追加する予定です。[chapter-outline](https://github.com/hopecyb/CodexHandbook/blob/main/docs/planning/chapter-outline.md)（リポジトリの計画文書）を参照してください。

## パーソナライズ設定との関係

- [AGENTS.md の優先順位](/ja/guide/customization/agents-md/scope-and-precedence/)における組織管理層
- [チームルールのポリシー](/ja/guide/customization/rules/team-rules/)

## よくある誤り

- シートを購入するだけで、研修や標準を用意しない
- 個人用に緩和したサンドボックス設定を組織の既定値にする
- 管理リストを用意せず、すべてのコミュニティ Plugin を承認する

## 受け入れチェックリスト

- [ ] 書面の AUP または同等のポリシーがある
- [ ] 高リスクの拡張に承認手順がある
- [ ] インシデントの連絡先（セキュリティ / プラットフォーム）が明確である

## よくある誤解

### 1. 今は一人で使っていますが、この章も必要ですか？

今すぐ詳しく読む必要はありません。  
ただし、Codex が個人のツールからチームのシステムになると、課題はプロンプトの書き方だけではなくなることを知っておくと役立ちます。

### 2. 監査、ガバナンス、ポリシーの話が多いのはなぜですか？

チームでは、多人数が長期にわたって使ううちに境界が曖昧になっていくことが、より大きなリスクになるためです。

### 3. 最初は概念だけ把握したい場合、何から読めばよいですか？

まずは次を読んでください。

- [Plugin と MCP のリスク](/ja/guide/team-enterprise/security/plugin-and-mcp-risk/)
- [許容される利用のポリシー](/ja/guide/team-enterprise/governance/acceptable-use/)

今は個人で使い始めることが主な関心なら、この章は後回しにし、チームへの展開、権限管理、リスク管理を始めるときに戻ってきてください。
