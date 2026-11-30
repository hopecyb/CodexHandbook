---
caseCategory: development
casePreparation: own-input
directoryOrder: 70
contentType: case
outputs: [markdown]
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "OpenAI Developers の現在の Codex use cases には「Review GitHub pull requests」が含まれており、人間のレビュー前に回帰と潜在的な問題を捕捉することを強調しています。本ページの例は diff の構造化レビューと P0/P1 およびファイルパスの出力のみを要求し、特定の UI や固定コマンドに依存しません。"
  checkedAt: "2026-07-26"
title: PR をレビューする
description: マージ前に Codex で構造化された diff レビューを行う。
locale: ja
source_locale: zh-CN
source_revision: '632adcb'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


## メタ情報

| 項目 | 内容 |
|---|---|
| 対象読者 | 開発者 / チーム |
| クライアント | CLI / IDE / Cloud |
| 所要時間の目安 | 20–40 分 |

## 1. 目標と背景

**目標：** マージ前にスコープの拡大、セキュリティリスク、テストの欠落を発見する。

**成功基準：** レビュー出力が具体的なファイル/行に遡れ、P0 は対処済みまたはマージをブロックしていること。

## 2. 推奨プロンプト

```text
まずこの PR の実際のマージ先ブランチを確認してください。そのブランチと現在のブランチの共通祖先から HEAD までのコミット済みの差分だけをレビューし、ローカルの未コミット変更は含めず、コードも変更しないでください：
1. issue の範囲を超えていないか
2. 明らかなセキュリティリスク（シークレット、インジェクション、権限）があるか
3. テストやドキュメントが不足していないか
チェックリストを出力し、P0/P1 を付け、ファイルパスを添付してください。
```

## 3. チームへの蓄積

- [本書のレビュー用 Skill](/ja/skills/examples/review-skill/) をインストールしたら、`$scoped-review` を明示的に呼び出し、PR の実際のマージ先を指定します。マージ先が `main` でない場合は、そのブランチ名を使います。
- CI 統合は [コードレビュー自動化](/ja/guide/developer-platform/ci-cd/code-review-automation/) を参照

## 4. 関連

- [レビューテンプレート](/ja/prompts/templates/review/)
- [マージ前レビュー](/ja/cases/workflows/review-before-merge/)
