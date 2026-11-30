---
prev: false
next:
  link: /ja/prompts/basics/
  label: プロンプトの基本
title: プロンプト
description: タスク、背景、入力、制約、受け入れ基準を明確に伝える方法を学ぶ。
locale: ja
source_locale: zh-CN
source_revision: '7cf021d'
translation_status: reviewed
translated_at: 2026-09-20
reviewed_at: "2026-11-30"
---

プロンプトの章では、Codexが目的、背景、範囲、完了条件を理解できるようにタスクを伝える方法を扱います。実行中に不確実な点を明らかにし、必要な確認を求め、検証できる結果を返せるようにすることも大切です。

![イラスト：目的・コンテキスト・制約・完了条件の四つのピースが組み合わさり、完成したタスクカードがエージェントに渡る](/illustrations/ja/task-brief.webp)

## 推奨順序

1. [プロンプトの基礎](/ja/prompts/basics/)
2. [直接実行する場合と先に計画する場合](/ja/prompts/ask-for-a-plan/)
3. [タスクの構造](/ja/prompts/task-anatomy/)
4. [目標とコンテキスト](/ja/prompts/goals-and-context/)
5. [制約と境界](/ja/prompts/constraints-and-boundaries/)
6. [完了基準の定義](/ja/prompts/define-done/)
7. [画像プロンプト](/ja/prompts/prompting-with-images/)
8. [長時間タスクのプロンプト](/ja/prompts/long-running-tasks/)
9. [プロンプトのトラブルシューティング](/ja/prompts/prompt-debugging/)
10. [アンチパターン](/ja/prompts/anti-patterns/)
11. よくあるタスクには [プロンプトテンプレート](/ja/prompts/templates/) を使う

## 固定入力による比較

[三つのタスクでのプロンプト比較](/ja/prompts/comparison-lab/)では、週報、記事、バグ修正について、同じ入力と採点基準で A/B を比べます。各タスクで A/B をそれぞれ 2 回、合計 12 回実行しました。[所要時間の記録](/downloads/prompt-comparison-results/runs.json)と[項目別の評価](/downloads/prompt-comparison-results/review.md)を確認できます。少数のサンプルで、どちらのプロンプトを使ったかを伏せた評価でもないため、どちらが常に速い、あるいは優れているとは言えません。

## 持ち帰れる資料

- [プロンプトのテンプレート集](/ja/prompts/templates/)：タスクの種類から選び、変数を置き換えます。
- [タスク構造のチェックリスト](/ja/prompts/task-anatomy/)：目的、背景、入力、制約、完了条件が揃っているか確認します。
- [プロンプトの問題を調べる方法](/ja/prompts/prompt-debugging/)：結果が安定しないとき、原因が目的、コンテキスト、範囲のどこにあるか調べます。
