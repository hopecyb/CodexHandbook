---
title: 構造化出力
description: exec の結果を機械が解析可能に——下流ステップ、ダッシュボード、ゲート向け。
locale: ja
source_locale: zh-CN
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
legacyVerification:
  status: verified
  products: CLI / API
  basis: 現在の Non-interactive mode と CLI reference に照合し、`--output-schema`、`-o/--output-last-message`、`--json` の JSONL イベントストリームの用途を確認済みです。
  checkedAt: '2026-11-19'
---

自動化を初めて組むと、Codex に「それらしい文章」を出させる前提にしがちです。人が読むには足りますが、スクリプトには不向きです。

構造化出力が解くことは単純です：Codex に規定フォーマットで返させること。

非対話タスクが自由文だけだと、下流は「通過か失敗か」「何件見つかったか」「深刻度は何か」を自動判断しにくいです。構造化出力は結果を機械処理向きにします。

## 本ページの内容

- いつ JSON / Markdown 表 / 固定フィールドを要求するか
- `--output-schema` で JSON Schema を指定する方法
- 解析失敗時のフォールバック

## よくある誤解

### 構造化出力は次のステップが受け取るため

JSON、schema は実装上の細部へのこだわりではなく、次がスクリプトで成否判定、ボットがコメント、ダッシュボード表示するなら安定フォーマットが必要だからです。

### 形式が安定しても、結論が正確とは限らない

構造化出力は「要求した形に見える」ことを保証するだけで、タスク理解の正しさは自動保証しません。出力インターフェースの問題を解き、タスク定義と結果検証の代替ではありません。

## 単純な区別

- 自由文：人向け
- 構造化出力：プログラム向け

次が `jq`、スクリプト、ダッシュボード、ゲートルール、自動コメントボットなら、毎回自由な自然言語だけに頼らない。

## 最小実用手順

まず、出力インターフェースをバージョン管理する JSON Schema として保存します。たとえば `schemas/review-output.json` です。

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["pass", "findings"],
  "properties": {
    "pass": { "type": "boolean" },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["severity", "file", "message"],
        "properties": {
          "severity": { "enum": ["P0", "P1", "P2"] },
          "file": { "type": "string" },
          "message": { "type": "string" }
        }
      }
    }
  }
}
```

CLI に最終メッセージを検証させてファイルに書き出し、下流で業務上の条件を検証します。

```bash
mkdir -p artifacts
tmp=$(mktemp artifacts/.review.XXXXXX)
if codex exec --cd . \
    --output-schema schemas/review-output.json \
    --output-last-message "$tmp" \
    "$(cat prompts/structured-review.md)" \
  && jq -e '.pass == true' "$tmp" >/dev/null; then
  mv "$tmp" artifacts/review.json || {
    status=$?
    rm -f "$tmp"
    exit "$status"
  }
else
  status=$?
  rm -f "$tmp"
  exit "$status"
fi
```

一時ファイルは正式な artifact と同じディレクトリに置き、コマンド、schema、業務条件のすべてが通った場合にだけアトミックに置き換えます。失敗時は非ゼロの終了コードを保ち、古い artifact を今回の結果と取り違えることもありません。prompt には引き続きフィールドの意味を書きますが、形式の制約は schema が基準です。

## 三つの出力を区別する

| 入口 | 得られるもの | 向く用途 |
|---|---|---|
| デフォルトの stdout | 人が読める最終メッセージ | ターミナルでの確認、単純なパイプ |
| `-o` / `--output-last-message` | 最終メッセージだけを指定ファイルに書き出す | artifact、`--output-schema` との併用 |
| `--json` | 実行過程の JSONL イベントストリーム | 進捗、ツール呼び出し、テレメトリの処理。単一の業務 JSON オブジェクトではない |

## よくある落とし穴

### 1. prompt で「JSON を出力して」と言うだけに頼る

結果に説明が混ざったり、フィールドがずれたりすることがあります。現在の CLI では `--output-schema` を優先してください。prompt だけの方法は、古いバージョンとの互換用にとどめます。

### 2. 今日と明日でフィールド名が違う

スクリプトがあるフィールドに依存したら、schema はその場で気軽に変えず、インターフェースとして保守してください。

### 3. 構造化出力で曖昧な問題を全部解決できると思う

解けるのは「形式の安定」です。タスク自体の定義が曖昧なら、JSON でも曖昧な結果が安定して返るだけです。

## 推奨ワークフロー

```text
schema を定義（バージョン v1）
    → prompt が schema ファイルを参照 @schemas/review-output.json
    → exec を実行
    → jq / カスタム validator で検証
    → 不合格なら exit 1
```

大きな出力はファイルパスのフィールドを要求し、Agent に `artifacts/` へ書かせて、CI で artifact をアップロードできます。

## 判断方法

出力を「次のプログラム」が引き続き使うなら、できるだけ構造化します。  
主に人が読んで議論する結果なら、自由文の方が自然なのが普通です。

結果をプログラムに渡して処理し続ける限り、決めておいたフィールドで Codex に安定して返させるべきです。

## SDK との比較

| | CLI + output schema | SDK |
|---|---|---|
| 統合コスト | 低 | 中 |
| 型安全 | 約束 + 検証 | SDK の型を利用可 |
| 向く用途 | CI スクリプト | マルチテナントサービス |

[SDK 概要](/ja/guide/developer-platform/sdk-overview/) を参照。

## よくあるミス

- prompt だけで JSON を制約し、モデルが説明を混ぜて解析に失敗する
- Schema を変更してもバージョンを上げず、古い CI が誤解析する
- 秘密鍵を JSON フィールドに入れてログに返す
- 解析失敗時の明確な終了動作を設計していない

## 受け入れチェックリスト

- [ ] schema ファイルまたは文書化されたフィールドがある
- [ ] CI が解析失敗を明示的に失敗扱いにする
- [ ] サンプル出力を回帰用に `fixtures/` に保存している
- [ ] [終了コード](/ja/guide/developer-platform/non-interactive/exit-codes-and-retries/)の方針と一致している

## 参考ソース
- [OpenAI：Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI：CLI reference](https://learn.chatgpt.com/docs/cli/reference)
