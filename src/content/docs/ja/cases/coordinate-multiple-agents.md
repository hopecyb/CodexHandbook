---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: 複数の Agent を調整する：3 ファイルで分割と統合を練習する
description: 合成のタグ処理プロジェクトで、独立したファイル境界、個別の受け入れ確認、統合チェック、競合からの復旧を練習します。
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 著者が固定サンプルを実行しました。開始時は 4 件失敗、参照変更後は 4 件成功、逆パッチによる復元後は 4 件失敗。同一ファイルのパッチ競合は拒否され、復旧後は 4 件成功しました。モデルによる並列割り当ては実測していません。
  environment: macOS、Node.js v22.16.0、Python 3.12.11、Git 2.54.0。サードパーティー依存関係なし。
  evidence:
    - label: 演習コードと実行記録を見る
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: 3 ファイルを境界とする合成プロジェクト、分割テンプレート、競合サンプルとロールバックスクリプト
    license: CC0-1.0
    version: 1.0.0
locale: ja
source_locale: zh-CN
source_revision: '65444d2'
translation_status: draft
translated_at: 2026-11-30
---

3 人の実行者がそれぞれ「完了」と報告しても、組み合わせて使えるとは限りません。今回は 3 ファイルで構成された合成のタグ処理プロジェクトで、互いに上書きしない変更へタスクを分割し、共通の受け入れ条件で統合する練習をします。

読み終えると、ファイル境界と受け入れ確認コマンドを含む分担表を書き、2 つの Agent が同じ行を変更する競合に対処できます。所要時間 30～45 分は編集上の推定です。ファイルのコピーと Node.js、Python の実行が前提です。特定クライアントの自動割り当て機能に頼らず、最初は 1 人で順番に模擬実行できます。

![3 本の独立した作業レーンで部品が個別に検査を終え、同じ組み立て台に進む](/illustrations/ja/a2-parallel-lanes.webp)

## まず最小のタスクを完了する

[演習パッケージ一式 v1.0.0（ZIP）をダウンロード](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip)するか、[演習ディレクトリ](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split)から教材一式を取得し、その中で次の Bash コマンドを実行します。すでに `work/` がある場合は記録を残し、別の演習用コピーを用意してください。既存の成果物は上書きしません。

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

最後のコマンドは、開始時には**失敗する想定**です。まず 1 人の実行者に `work/normalize.mjs` だけを修正させ、同じテストが成功してから 3 人での分担を練習します。参考解答の成功を、そのまま自分の完了の証拠にしないでください。

## 全体タスク：インターフェースを固定してから並列に進める

このプロジェクトは `[' B ', 'a', 'b', ' ']` を `['b', 'a', 'b']` にクレンジングし、数を集計して並べ替え、`a: 1` と `b: 2` の 2 行を出力します。重複を除くと集計が 1 回分少なくなるため、必ず残します。入力は ASCII 英字と空白に限定し、本番データは扱いません。

教材は `brief.md`、`starter/`、`prompts/`、`solution/`、`failures/`、`validation/` を含み、すべて CC0 です。最初に全員で brief を読み、「配列 → カウント用オブジェクト → 文字列」のインターフェースを固定してから変更を始めます。

| 担当者 | 書き込み可能な唯一のファイル | 独立した受け入れ確認コマンド（演習ルート） | 期待結果 |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | 空要素を除去、小文字化、重複を維持。1 件成功 |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | 出現回数を加算。1 件成功 |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | ソートして出力。1 件成功 |
| 統合担当者 | 上記の成果物をファイル単位で受領 | `node --test work/*.test.mjs` | モジュールテスト 3 件と統合テスト 1 件がすべて成功 |

テンプレートは `prompts/split-template.md` にあります。実際のタスクに応用するときは、共通のベースライン、読み取り専用の依存先、停止条件、受け入れ条件を記入し、「バックエンド担当」のような曖昧な境界は使いません。テストは統合担当者が事前にコピーし、3 人の実行者は誰も編集しません。

### サブタスク A：クレンジング

```text
brief.md と validation/normalize.test.mjs を読み、solution は見ないでください。
work/normalize.mjs だけを変更し、前後の空白を削除、小文字化、空要素を削除して、重複は残してください。
インターフェースを変えず、他のファイルは読み取り専用とし、テストの変更、依存関係の追加、コミット、プッシュはしないでください。
node --test work/normalize.test.mjs を実行してください。
このファイルの差分、実際の出力と終了コード、未検証項目を提出し、境界の競合があれば中断して報告してください。
```

### サブタスク B：集計

```text
brief.md と validation/summarize.test.mjs を読み、solution は見ないでください。
work/summarize.mjs だけを変更し、重複タグの回数を加算し、空配列には空オブジェクトを返してください。
インターフェースを変えず、他のファイルは読み取り専用とし、テストの変更、依存関係の追加、コミット、プッシュはしないでください。
node --test work/summarize.test.mjs を実行してください。
このファイルの差分、実際の出力と終了コード、未検証項目を提出し、インターフェースの競合があれば中断して報告してください。
```

### サブタスク C：書式化

```text
brief.md と validation/format.test.mjs を読み、solution は見ないでください。
work/format.mjs だけを変更し、ASCII タグの昇順に tag: count を出力して改行でつないでください。
空オブジェクトには空文字列を出力してください。インターフェースを変えず、他のファイルは読み取り専用とし、テストの変更、依存関係の追加、コミット、プッシュはしないでください。
node --test work/format.test.mjs を実行してください。
このファイルの差分、実際の出力と終了コード、未検証項目を提出し、境界の競合があれば中断して報告してください。
```

パック内の 3 つのプロンプトは個別にコピーできます。インターフェースの変更が必要なら、統合担当者が関連タスクを停止し、共通の取り決めを更新してから再割り当てします。各自で別々のインターフェースに対応させないでください。

## マージ前のチェックリスト

- [ ] すべての成果物が同じ原本ハッシュに基づき、各自のファイルだけを含む。
- [ ] 3 モジュールのインターフェースと重複の扱いが変わっていない。
- [ ] 各自のコマンド、実際の出力、未検証項目が揃っている。
- [ ] 統合用コピーへファイル単位で受け取り、他者の作業を上書きするディレクトリ丸ごとの置換をしていない。
- [ ] 統合用コピーで 4 件のテストを実行済みであり、3 つの個別の成功をつなぎ合わせて結論にしていない。
- [ ] diff を人が読み、テストの削除・変更、追加の依存関係、無関係な整形がない。

## 失敗サンプル：2 つの Agent が同じファイルを変更する

**設計された反例であり、実際のモデル対話ではありません。** `failures/agent-a.patch` は重複を残しますが、`agent-b.patch` は同じ行で重複除去を追加します。両者とも「クレンジング」を完了したつもりでも、B は集計の取り決めを壊しています。

著者のスクリプトは一時コピーにまず A を適用し、`git apply --check` で B を確認して、終了コード 1 を得ました。B は元のベースラインには適用できるため、成果物のベースラインが変わったことによる失敗だと確認できます。テキストをマージできても、業務上の意味が正しいとは限りません。

復旧手順：

1. 同一ファイルへの書き込みを中断し、両方のパッチと失敗出力を保存します。
2. brief と照合して重複の維持が必須だと確認し、A をそのファイルの専任にします。
3. 新しい開始時点のコピーに A と、B/C が本来担当した集計・書式化の成果物を受け取り、重複除去パッチを拒否します。
4. 統合テストを実行して `b` の回数が引き続き 2 であることを確認し、判断を記録してから統合を続けます。

誤ったプロンプト「全員でこのディレクトリを最適化し、先に終わった人が上書きして」は、「各自が書き込めるファイルは 1 つだけです。共有インターフェースの競合は統合担当者へ渡し、独断で上書きしないでください」に改められます。

## 検証と失敗からの復旧

演習ルートで実行します。

```sh
python3 validation/check.py
```

実行結果は、開始時 4 件失敗 → 変更後 4 件成功 → 別コピーでロールバック後 4 件失敗、競合チェックは終了コード 1 → 意味を選び直して復旧後 4 件成功でした。スクリプト自体の終了コードは 0 で、最終行は `result: PASS; starter hashes unchanged; rollback restored baseline` です。

記録は `VERIFICATION.txt` と `validation/run-output.json`、原本ハッシュは `validation/input-manifest.json` にあります。これは固定サンプルの自己検証であり、3 つのモデルが実際に並列作業した証明ではなく、あなたの `work/` も検査しません。自分の成果物には、上記のモジュールテストと統合テストを実行する必要があります。

単体テストが成功して統合テストが失敗する場合は、インターフェースと重複の扱いを確認します。パッチの確認に失敗したら共通のベースラインを確認し、強制適用しません。テストが見つからなければ現在のディレクトリとコピー先を確認します。復旧時は既存の作業を残し、新しいコピーでやり直します。テストを書き換えて失敗を消さないでください。

割り当ての入口と概念は[Subagent ガイド](/ja/guide/agent-work/subagents/)、この分担を継続的なプロセスにする方法は[複数 Agent の協働ワークフロー](/ja/cases/workflows/multi-agent-coordination/)を読んでください。本ページは今回の演習の提出と受け入れ確認だけを扱います。
