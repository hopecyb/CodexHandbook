---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs:
- code
- tests
- markdown
legacyVerification:
  status: verified
  products: CLI / IDE
  basis: 開始サンプルは 3 件中 1 件が予期どおり失敗し、参考解答は 3 件すべて通過することを確認済みです。本ページは RED、根本原因、最小修正、GREEN、回帰、人によるレビューの証拠チェーンで構成しています。
  checkedAt: '2026-08-25'
title: 事例：検証付き Bug 修正
description: 実行可能な割引計算の Bug で、RED の再現、根本原因、最小修正、GREEN、回帰、diff レビューを行います。
locale: ja
source_locale: zh-CN
source_revision: '7b2fd73'
translation_status: draft
translated_at: '2026-12-22'
---

リポジトリにある買い物かごのコードをコピーして使います。まず手元のコピーでテストの失敗を再現し、自分の修正後に同じテストが通ることを確かめます。

## メタ情報

| 項目 | 内容 |
|---|---|
| 対象読者 | 開発者 |
| クライアント | CLI または IDE（ローカルリポジトリ） |
| 想定時間 | 25〜45 分 |
| 前提知識 | ターミナルで Node.js コマンドを 1 つ実行し、簡単な JavaScript を読めること |
| 依存関係 | Node.js 22.16+、Git（Windows は Git for Windows で可）。npm パッケージは不要 |
| 過去の検証記録 | [初期コードと参考解答のテスト結果](/downloads/developer-path/run-record.json)。自分のコピーは別途検証してください。 |

## 1. 目標と背景

**業務背景：** ショッピングカートの `calculateTotal` は割引率を受け取ります。割引なしでは正しく動きますが、`10` を 10% として渡すと、関数が `10` をそのまま倍率として扱い、負の値を生成します。

**目標：** 割引計算の誤りを特定し、最小修正を行い、同じテストで問題が RED から GREEN へ変わることを示します。

**成功基準：**

- 開始テストが安定して 1 件失敗し、アサーションが「期待値 36、実際値 -360」を示す
- 修正後に 3 件のテストがすべて通過する
- 修正は割引率の変換だけに限定し、ショッピングカート API を書き換えない
- 「修正後に GREEN」だけでなく「修正前に RED」も保存すべき理由を説明できる

**範囲外：** 金額精度ライブラリ、税、通貨換算、依存関係の更新、UI。

![検証付き Bug 修正ワークフロー](/illustrations/ja/flow-bug-fix.webp)

図で重要なのは 2 つの戻り経路です。関連テストが失敗したら最小修正へ戻り、全回帰または diff レビューが失敗したら根本原因分析へ戻ります。早く GREEN にするためにアサーションを削除したり、変更範囲を広げたりしないでください。

<a id="powershell-cart"></a>

## 2. 準備する資料

[リポジトリの演習ディレクトリ](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix)からコードを入手します。リポジトリのルートにいる場合は、先に演習ディレクトリへ移動します。

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

このディレクトリを Codex で開き、`brief.md` と `starter/` が見えることを確認します。以降のコマンドはすべてここで実行します。初回は作業用コピーを作ります。[開発者向け学習パス](/ja/guide/learning-paths/developer/)で `work/` を作成済みなら、コピーし直さずそのまま使ってください。

**Bash (macOS / Linux):**

```bash
# 初回の練習。ディレクトリがすでにあれば中止して、前回の記録を確認する。
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (同じターミナルで実行):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| ディレクトリ | 用途 |
|---|---|
| `starter/` | バグを含む元のコード。比較用にそのまま残します。 |
| `work/` | 自分の作業用コピー。失敗の再現、修正、テストはここで行います。 |
| `solution/` | 著者の参考解答。最後に比較するためのもので、ここでテストが通っても自分のコピーを検証したことにはなりません。 |

まず `brief.md` を読みます。以前の `work/` に変更があり、最初からやり直したい場合は、演習ディレクトリ全体を別に用意し、既存の成果を残してください。

<figure class="workshop-illustration">
  <img src="/illustrations/en/powershell-cart.webp" srcset="/illustrations/en/powershell-cart-560.webp 560w, /illustrations/en/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="同じテストカードの組にショッピングカートの印があり、原本は封印され、二つのテスト枠に×と✓が表示されている。" loading="lazy" decoding="async">
  <figcaption>赤も緑も同じ作業コピーをテストします。参考解答を自分の修正の代わりに提出しないでください。</figcaption>
</figure>

## 3. 第 1 歩：RED を再現する

演習ディレクトリのルートから未変更の作業用コピーをテストし、端末に出る失敗の概要を控えます。

**Bash:**

```bash
node --test work/cart.test.js > evidence/red.txt 2>&1
echo "red exit=$?"
cat evidence/red.txt
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/red.txt
"red exit=$LASTEXITCODE"
Get-Content evidence/red.txt
```

期待される結果：コマンドは非ゼロで終了し、3 件中 1 件が失敗します。重要な証拠は次のようになります。

```text
Expected values to be strictly equal:

-360 !== 36
```

失敗しなければ、先に進まないでください。誤って `solution/` をテストしていないか確認し、`work/` の実装とテストを `starter/` と比較します。修正前に失敗を再現できることが前提です。

## 4. 第 2 歩：読み取り専用で探索する

### 探索

```text
まずファイルを変更しないでください。次を読んでください。
- brief.md
- work/cart.js
- work/cart.test.js

次の 6 点以内で説明してください。
1. どの入力が失敗を引き起こすか
2. 期待値と実際値
3. パーセントと倍率の式での違い
4. 最小修正を置くべき行
5. 変更してはいけない公開動作
6. 修正後に実行すべき検証
```

適切な根本原因の説明では、呼び出し側の `10` が 10% を表すのに、実装が `subtotal * 10` を直接計算し、`/ 100` の変換を欠いていることを指摘します。

## 5. 第 3 歩：計画して最小修正を実行する

```text
work/cart.js の割引率変換だけを変更してください。
starter/ と solution/ は変更しないでください。
関数名、引数、テストのアサーション、ファイル構造は変更せず、依存関係も追加しないでください。

修正後、次の順で実行してください。
1. node --test work/cart.test.js を実行する
2. 実際のテスト概要を表示する
3. 変更した行と理由をまとめる
4. Git の commit や push はしない
```

最小修正の中心は次の行です。

```js
const discount = subtotal * (discountPercent / 100);
```

テストの `36` を `-360` に変更して GREEN にしないでください。それは期待値を書き換えただけで、業務ルールを修正していません。

## 6. 第 4 歩：GREEN を検証する

演習ディレクトリのルートで先ほど失敗したコマンドをもう一度実行し、元のファイルと比較します。

**Bash:**

```bash
node --test work/cart.test.js > evidence/green.txt 2>&1
echo "green exit=$?"
cat evidence/green.txt
diff -u starter/cart.js work/cart.js
echo "implementation diff exit=$?"
diff -u starter/cart.test.js work/cart.test.js
echo "test diff exit=$?"
node --test starter/cart.test.js > evidence/original.txt 2>&1
echo "original exit=$?"
git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-after.txt
cmp evidence/starter-before.txt evidence/starter-after.txt && echo 'original unchanged'
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/green.txt
"green exit=$LASTEXITCODE"
Get-Content evidence/green.txt
git --no-pager diff --no-index -- starter/cart.js work/cart.js
"implementation diff exit=$LASTEXITCODE"
git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js
"test diff exit=$LASTEXITCODE"
node --test starter/cart.test.js *> evidence/original.txt
"original exit=$LASTEXITCODE"
$after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
if (Compare-Object (Get-Content evidence/starter-before.txt) $after.Hash -SyncWindow 0) { throw "Original changed" }
"original unchanged"
```

どちらの経路も同じコードを読みます。緑は **3 件成功、終了コード 0**、実装の diff は百分率の換算だけ（終了コード 1 は差分あり）、テストの diff は出力なしで終了コード 0 になるはずです。`evidence/original.txt` を開くと、原本の再実行はなお **2 件成功 1 件失敗、終了コード 1** で、原本 2 つの指紋も開始時と同じはずです。ファイルの存在や終了コードだけを見て、アサーションと差分を読まなければ合格とは言えません。

**検証範囲：** 著者はこの一連を macOS/Bash で実行しました。Windows では実行していません。Windows の読者は演習ルートで `.\verify-windows.ps1` を実行できます（PowerShell、Node、Git が必要）。新しい一時ディレクトリで参考の変更を適用し、赤、緑、diff、原本の指紋を一つずつ検証します。スクリプトの成功はあなた自身の修正の合格ではないので、上の手作業の記録は残してください。

検証記録には少なくとも次を含めます。

| 証拠 | 答えるべき質問 |
|---|---|
| 修正前の失敗コマンド | 元の問題を安定して再現できるか？ |
| 失敗したアサーション | テストは本当にこの Bug を対象にしているか？ |
| コード diff | 変更は根本原因だけに触れているか？ |
| 修正後の関連テスト | 同じ動作は今、正しくなったか？ |
| より広い範囲のテスト | 周辺機能を壊していないか？ |

この練習ディレクトリには 1 組のテストしかありません。実際のプロジェクトでは、`AGENTS.md` に従って lint、型チェック、全テストを実行します。

## 7. 第 5 歩：Review

```text
この修正をレビューしてください。ファイルは変更せず、まず findings を列挙してから結論を出してください。
- 割引率の変換を本当に修正しているか。テストを緩めていないか
- 関数シグネチャや無関係なロジックを変更していないか
- 空のカート、割引なし、10% 割引をすべてカバーしているか
- このケースの範囲外に残る金額精度のリスクは何か
```

人のレビューでは、追加依存関係、デバッグログ、ファイル全体の整形、Git 操作がないことも確認します。

## 8. 失敗と回復

| 問題 | 対処 |
|---|---|
| 開始テストが失敗しない | 実行したのが `work/cart.test.js` か確認します。変更済みのファイルを残し、未変更の原本から別の演習ディレクトリを用意します。 |
| テストを変更したら GREEN になった | 元のテストと比較してコピー内のアサーションを元に戻し、`work/cart.js` だけを修正します。 |
| 関連テストがまだ失敗する | 失敗値を比較し、`/ 100` の位置を確認する |
| 全テストで新しい失敗が出る | 根本原因分析に戻り、公開動作と変更範囲を確認する |
| テストが時々失敗する | まずテスト環境を安定させ、1 回の GREEN を証拠にしない |

## 9. 練習から実際のリポジトリへ移す

サンプルのパスを自分のファイルへ置き換えます。ただし、証拠の構造は維持してください。

```text
目標：【観測可能な誤動作】を修正する。
再現コマンド：【正確なコマンド】。現在の安定した失敗は【重要なアサーション】。
範囲：【実装ファイル】と必要なテストだけを変更する。リファクタリングや依存関係更新はしない。
受け入れ：元の失敗テスト、新しい境界テスト、【全テストコマンド】が通過し、diff に無関係な変更がない。
権限：push、公開、本番データの変更は禁止。追加権限が必要なら停止して説明する。
まず読み取り専用で根本原因とリスクを特定し、私が計画を確認してから変更する。
```

## 10. 蓄積

- 同種の Bug が繰り返す場合は `AGENTS.md` に規約を追加する
- `regression-guard` Skill として抽出し、RED、GREEN、回帰の証拠を必須にする
- 頻出する境界テストを会話だけに残さず CI に追加する

## 11. 関連章

- [先に診断してから修正する](/ja/cases/workflows/diagnose-before-fixing/)
- [開発者の学習パス](/ja/guide/learning-paths/developer/)
- [テストを実行する](/ja/guide/quality/run-tests/)
- [差分をレビューする](/ja/guide/quality/review-diffs/)
- [完了条件を定義する](/ja/prompts/define-done/)
