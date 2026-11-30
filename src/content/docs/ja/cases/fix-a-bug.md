---
title: Bug 修正：どこから始めるか
description: 診断、再現、マージ前レビューの入口を選びます。完全な修正ケースは「検証付き Bug 修正」で一元管理しています。
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: ナビゲーションの入口に整理し、正本となるケースのパスを確認しました。本ページでは実行用教材を重複管理せず、正本のケースを再検証したとも主張しません。
locale: ja
source_locale: zh-CN
source_revision: '677624e'
translation_status: draft
translated_at: 2026-11-30
---

このページは短い案内です。**正本となる完全なケースは[検証付き Bug 修正](/ja/cases/use-cases/software-development/fix-a-bug-with-verification/)**です。タスクの概要、開始時のコード、段階別プロンプト、失敗・成功のテスト、失敗からの復旧は、すべてそちらで一元管理しています。本ページでは手順やテストの数値を重複して掲載しません。

## 現在の状態に合わせて入口を選ぶ

| 現在の状況 | 次のステップ |
|---|---|
| 「結果がおかしい」だけで、安定して再現できていない | [修正の前に診断する](/ja/cases/workflows/diagnose-before-fixing/) |
| 再現できており、原因の特定と修正に進む | [検証付き Bug 修正：正本となる完全なケース](/ja/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| 関連モジュールに詳しくない | [コードベースを理解する](/ja/cases/understand-a-codebase/) |
| テストがときどき失敗し、結果が安定しない | [テストを実行する](/ja/guide/quality/run-tests/) |
| 修正が完了し、マージの準備をしている | [PR をレビューする](/ja/cases/review-a-pr/) |

完全なケースに進んだら、原本を残し、同じ作業用コピーで失敗を再現して、最小限の修正と復旧の検証を行ってください。失敗を再現できなければ、まず入力とテストを確認します。一度の成功を修正の証拠にしないでください。
