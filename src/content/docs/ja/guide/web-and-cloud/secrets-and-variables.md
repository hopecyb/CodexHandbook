---
title: Secrets と環境変数
description: Cloud の直接の環境変数と network secret を区別し、元の値の可視性、proxy による置き換え、ネットワーク境界を理解します。
sidebar:
  order: 30
locale: ja
source_locale: zh-CN
source_revision: 'dbcba7c'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification:
  status: verified
  products: Cloud
  checkedAt: '2026-11-19'
---

現在の Cloud は、直接の environment variable と network secret を区別しています。重要なのは、もはや「setup の後に一律で削除される」ことではなく、タスク内のプログラムが元の値を読めるか、proxy がいつ置き換えるか、リクエストがどこへの送信を許可されているかです。

| 種類 | Agent／プログラムに見えるもの | 段階 | 適した内容 |
|---|---|---|---|
| Environment variable | 環境内のプログラムは元の値を読める | 環境設定に応じて setup とタスクの段階 | 機密でない設定。または、元の値を読む必要が本当にあり、権限がごく小さい一時的な認証情報 |
| Network secret | Agent には placeholder が見え、network proxy が一致するリクエストで実際の値に置き換える | setup とタスクの両段階で利用可能 | 明示的に許可したドメインに送る HTTPS 認証リクエスト |

Network secret は「タスク段階には存在しない」わけではなく、任意のプログラムが元の値を直接読める変数でもありません。proxy は許可された宛先への HTTPS リクエストでだけ placeholder を置き換えます。それでも、ドメイン、ポート、メソッド、認証情報の権限は最小限に絞ってください。

## 例：非公開パッケージレジストリへのアクセス

まず network secret を検討します。非公開 registry のドメインだけを許可し、パッケージマネージャーがその HTTPS の宛先へリクエストを送るときに proxy に placeholder を置き換えさせます。ログに変数を出力せず、無関係なドメインも開放しないでください。

ツールがプロセス内で token の元の値を読む必要があり、network proxy では完結できない場合にだけ、direct environment variable を検討します。その場合は、読み取り専用で短期間かつ範囲が最小の認証情報を使ってください。このとき、タスク内のプログラムと子プロセスが元の値に触れる可能性があることを明確にし、Agent の開始前に自動で消えると説明してはいけません。

## 誤った例

```text
本番の API_KEY を通常の環境変数に設定し、
Agent に外部 API を curl させて実際の注文を検証する。
```

こうすると機密値がタスクのプログラムに読まれ、ネットワークを開放したときに外部送信や誤操作のリスクが生じます。テスト用の fixture、mock、権限がごく小さい一時的な認証情報に置き換えてください。固定の HTTPS サービスへの認証だけが必要なら、ドメインを制限した network secret を優先します。

## 設定の確認

1. setup とタスクの各段階で本当に必要な値を列挙する。
2. 固定の HTTPS の宛先に認証するだけなら、network secret を優先する。
3. プログラムが元の値を読む必要がある場合にだけ direct environment variable を使い、認証情報の権限を絞る。
4. 値を prompt、issue、PR、リポジトリ、`AGENTS.md` に書かない。
5. secret scanner を実行し、setup のログを確認する。
6. 認証情報を定期的にローテーションし、使わなくなったものは削除する。

setup は独立した Bash セッションで実行され、スクリプト内の一時的な `export` は自動では環境設定になりません。後続のタスクで使う値は環境設定で宣言し、ある setup shell の一時的な状態に頼らないでください。

## CI との関係

GitHub Actions Secrets と Codex Cloud Secrets は別の保存システムで、自動では同期されません。ドキュメント化しやすいように変数の**名前**をそろえるのはかまいませんが、タスクに必要な権限を超える同じ本番 token をコピーしないでください。

## 漏洩後の対応

直ちに認証情報を失効またはローテーションし、その後でログ、チャット、issue、Git 履歴に露出した内容を消します。現在のファイルを削除するだけでは、すでに広まった Secret は取り戻せません。

## 公式情報

- [Cloud environments：variables and secrets](https://learn.chatgpt.com/docs/environments/cloud-environments)
