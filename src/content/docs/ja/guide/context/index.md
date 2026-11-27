---
title: コンテキスト
description: プロジェクト、ファイル、会話コンテキストの管理。
sidebar:
  order: 16
locale: ja
source_locale: zh-CN
source_revision: "d2baf42"
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: '2026-10-26'
legacyVerification:
  status: verified
  products: App / CLI / IDE / Cloud
  basis: 本ページはコンテキストのレイヤー分けと読み順のみを説明する。サイト内リンクと概念表現は再確認済みであり、本文は製品バージョン、価格、UI など変わりやすい事実に依存しない。
  checkedAt: '2026-07-26'
---

コンテキストとは、モデルが「この瞬間に有効に使える情報」のことです。コンテキストを管理できないと、どんなに良いプロンプトでもノイズに埋もれます。

実際の使い方に置き換えると、Codex が現在実際に見ている情報、参照できる情報、判断の根拠にできる情報を指します。あなたが知っていても今回のタスクに提供していない内容は、コンテキストには含まれません。

![イラスト：プロジェクトのルール、選んだファイル、会話の三層がエージェントに流れ込み、無関係なものは漏斗で除かれる](/illustrations/ja/context-layers.webp)

## この章が特に重要な理由

「また理解を間違えた」という問題の多くは、最終的にはプロンプトが短いのではなく、コンテキストの管理が不十分だったことが原因です。

よくある状況は次のとおりです。

- 無関係な内容を与えすぎた
- 重要なファイルを渡していない
- 古い会話が新しいタスクをずらした
- 矛盾する情報について、どれを優先するか説明していない

## この章の読み方

初めて体系的に読む場合は、次の順序がおすすめです。

1. まずコンテキストに何が含まれるかを把握する
2. 次にプロジェクト、ファイル、会話の各レイヤーがどう分かれるかを見る
3. 最後に優先順位、圧縮、焦点の維持、機密情報を読む

## 本章ナビゲーション

- [プロジェクトコンテキスト](/ja/guide/context/project-context/)
- [ファイルとディレクトリのコンテキスト](/ja/guide/context/file-and-folder-context/)
- [会話コンテキスト](/ja/guide/context/conversation-context/)
- [コンテキストの優先順位](/ja/guide/context/context-priority/)
- [圧縮](/ja/guide/context/compaction/)
- [焦点を保つ](/ja/guide/context/keep-context-focused/)
- [機密コンテキスト](/ja/guide/context/sensitive-context/)

この章で繰り返し強調しているのは、コンテキストは「今回実際に本当に見えているもの」に依存するということです。知っているはずだと思っても、今回提供していなければ、コンテキストには含まれません。
