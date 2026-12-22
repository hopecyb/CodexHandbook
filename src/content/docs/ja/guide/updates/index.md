---
title: ハンドブックの更新と訂正
description: ハンドブックの変更、影響を受ける演習、検証の範囲を確認し、特定のページに結び付く問題を報告できます。
contentType: reference
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: 現在のリポジトリ内容と実行記録から整理しました。これはハンドブックの変更履歴であり、OpenAI 製品のリリース記録でも、公開サイトへのデプロイ完了を示すものでもありません。
locale: ja
source_locale: zh-CN
source_revision: 'dc211fe'
translation_status: draft
translated_at: '2026-12-22'
---

このページには、ハンドブックの変更点、影響する操作、検証した範囲を記録します。日付は内容を整理した日です。実際の公開状況は、閲覧中のサイトの版を基準にしてください。製品機能の変更は、対応するチュートリアルにある公式の出典を確認してください。

<span id="twelve-topics"></span>

## 2026-11-30：追加した 12 項目の読み方

最初から通読する必要はありません。使い始めなら最初の 3 つ、扱うファイルがすでにあるなら課題で選んでください。新しい演習パック 6 つは各本文にあり、ログインも自分の資料のアップロードも不要です。

| 種類 | あなたの困りごと | 読む・試すと得られるもの |
|---|---|---|
| 原理図解 | [チャットを閉じた後、何が残る？](/ja/guide/foundations/threads-tasks-and-projects/#state-after-close) | 会話履歴、作業ディレクトリ、Git コミット、クラウドの結果を区別する 1 枚の図 |
| 判断ガイド | [Codex に任せる、スクリプトを書く、自分でやる？](/ja/guide/start-here/what-is-codex/#choose-human-script-or-codex) | 影響、検証しやすさ、繰り返し頻度で任せる部分を切り分ける |
| バージョン早見 | [以前はこうしていた。今は変える必要がある？](/ja/guide/updates/#migration-quick-reference) | 旧表現、対象クライアント、実タスクを走らせない確認方法 |
| 開発 | [Windows で買い物カゴのバグを直す](/ja/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | PowerShell の作業コピーで赤と緑のテストを確認 |
| 文書 | [翻訳が古い、リンク切れ、それとも意味の変化？](/ja/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | 機械チェックと人の判断を分けた改訂記録 |
| 読解 | [PDF の 2 版で実際に変わった条項はどれ？](/ja/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | 実質的な変更、ページ移動のみ、根拠不足を分けて列挙 |
| 移行 | [Claude Code や Cursor から Codex へ移る](/ja/guide/choose-your-client/#agent-import) | 1 項目を移行し、新しいクライアントで効くか確認 |
| ファイル演習 | [ファイル整理で名前が重なったら？](/ja/guide/context/file-and-folder-context/#organize-files) | プレビューでき、同名を上書きしない整理案と復元手順 |
| 協働演習 | [会議の発言を行動項目にする](/ja/cases/workflows/artifact-first-work/#meeting-actions) | 約束、提案、未決を区別し、他人の分を勝手に引き受けない |
| 調査演習 | [20 件のフィードバックは誰の声？](/ja/cases/use-cases/research-and-learning/#feedback-evidence) | ユーザー単位で重複排除し、同じ言葉で原因が違う声と少数意見を残す |
| Web 演習 | [マウスなしでイベントページを検収する](/ja/cases/build-a-website/#keyboard-event) | 再現できるキーボード経路と修正前後のフォーカス記録 |
| 納品判断 | [この結果をそのまま納品しますか？](/ja/guide/quality/definition-of-done/#delivery-verdict) | 先に納品を判断し、原文で重要項目を照合 |

<span id="migration-quick-reference"></span>

## 以前はこうしていた。今は変える必要がある？

まず、変化が**製品のバージョン**によるものか**ハンドブックの訂正**かを見ます。下の表は 2026-11-30 時点で照合したもので、全機能がその日に公開されたという意味ではありません。CLI は `codex --version` を実行してから自分のクライアントのヘルプと比べます。使い方を調べるだけならタスク送信も権限変更も不要です。

<figure class="workshop-illustration">
  <img src="/illustrations/en/migration-quick-reference.webp" srcset="/illustrations/en/migration-quick-reference-560.webp 560w, /illustrations/en/migration-quick-reference.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="版の違う機械図面 2 枚が並び、手元のゲージで新しい図を照合している。" loading="lazy" decoding="async">
  <figcaption>図面の校正のように版を照合します。旧い説明、新しい使い方、自分の環境は分けて見ます。</figcaption>
</figure>

| 旧い使い方・説明 | 今のやり方 | 影響する入口 | 確認方法 |
|---|---|---|---|
| 古いスクリプトが `codex exec --full-auto` を使う | CLI 0.147.0 でこの引数は削除されました。ワークスペース書き込みが必要なら、リリースノートに従い `--sandbox workspace-write` を使います。承認ポリシーは別に確認し、承認スキップに変えないでください。 | 非対話の CLI スクリプト。デスクトップアプリには写すべきコマンドラインがありません。 | スクリプトが実際に動く環境で、タスクを渡さず `codex exec --help` のサンドボックス項目を見ます。[0.147.0 リリースノート](https://github.com/openai/codex/releases/tag/rust-v0.147.0)参照。 |
| ツールを替えるには設定を全部手で移すしかない | インポート対応版では必要な項目だけ選べます。まず機密情報を含まないルール 1 件で試します。 | デスクトップの Import と CLI の `/import` は同じ画面ではありません。 | インポートのプレビューで出所と種類を確認し、入口がなければ元の設定を残します。[8 月 11 日の更新](https://learn.chatgpt.com/docs/changelog)と[移行手順](/ja/guide/choose-your-client/#agent-import)参照。 |
| 「`/title` でチャット名を変える」「`codex queue` でキューを見る」 | 前者は端末タイトルの設定で、チャット名は `/rename`。後者は既存セッションへメッセージを送るもので、読み取り専用の照会ではありません。 | CLI の対話コマンドと端末サブコマンド。Web のボタンではありません。**ハンドブックの訂正です。** | 入力欄で `/` を打って説明を見ます。端末では `codex queue --help` の `--thread` と `--message` を読むだけにし、試し送りはしません。[公式コマンド一覧](https://learn.chatgpt.com/docs/developer-commands?surface=cli)参照。 |
| 承認ダイアログが出れば書き込まれた証拠だと待つ | 追加の承認が必要かはワークスペースと権限設定で決まります。ダイアログではなく実際のファイルや差分を見ます。 | ローカル CLI / デスクトップアプリ。管理環境では組織ポリシーにも従います。**これもハンドブックの訂正です。** | まず現在のモードとディレクトリを確認し、タスク後に対象ファイルを読み取り専用で見ます。[公式の承認説明](https://learn.chatgpt.com/docs/agent-approvals-security)と[最初のタスク](/ja/guide/getting-started/run-your-first-task/)参照。 |

## 2026-11-30 · 承認、演習ディレクトリ、機能比較表

- [最初のタスク](/ja/guide/getting-started/run-your-first-task/)では、依頼を送る前にフォルダーとファイルを確認し、実行後に差分を見ます。書き込みのたびに承認画面が出るわけではありません。[承認とサンドボックス](/ja/guide/cli/approvals-and-sandbox/)でモードの違いを確認してください。
- [買い物かごのバグ修正](/ja/cases/use-cases/software-development/fix-a-bug-with-verification/)と[開発者向け学習パス](/ja/guide/learning-paths/developer/)はどちらも演習のルートで作業します。`starter/` を `work/` にコピーし、修正の前後で同じ `work/cart.test.js` を実行します。旧版で作業した場合はその変更を残し、上書きせずに新しいコピーから始めてください。
- [事例一覧](/ja/cases/)に準備方法を掲載し、[初心者向け学習パス](/ja/guide/learning-paths/beginner/)はダウンロードに含まれるものだけを列挙します。[プロンプト比較](/ja/prompts/comparison-lab/)では、12 回の実行記録と一般的な性能の主張を区別しています。
- [競合製品の機能比較表](/ja/cases/use-cases/research-and-learning/competitive-feature-matrix/)に、オフラインの資料、空のワークシート、解答例を追加しました。六つのセルのうち、一つは資料が矛盾し、もう一つは情報不足です。それぞれ何を確認すれば解決するかを書きます。
- [CLI コマンド](/ja/guide/reference/commands/)ではメッセージの送信とキューの照会を、[スラッシュコマンド](/ja/guide/reference/slash-commands/)では端末のタイトルとチャット名を区別します。[PR レビュー](/ja/cases/review-a-pr/)では配布パッケージに記載された `$scoped-review` を使います。

## 2026-09-18：実践できる資料と検証範囲

| 変更 | 読者への影響 | 検証記録 |
|---|---|---|
| [週次売上レポート](/ja/cases/analyze-a-spreadsheet/)に入力と成果物一式を追加 | 46 行の合成データをダウンロードし、返金、重複排除、前期比を練習できる | [独立した計算確認](/downloads/sales-weekly-report/record.md) |
| [出典付き記事](/ja/cases/write-an-article/)に事実の対応表と矛盾する資料を追加 | 不明点を残し、合成インタビューを実際の証言として扱わない練習ができる | [出典と構造の確認](/downloads/source-backed-article/validation/record.md) |
| [スライド資料](/ja/cases/create-a-slide-deck/)に PPTX、PDF、8 ページのプレビューを用意 | 編集可能な文字と画面を確認できるが、すべてのソフトウェアとの互換性は保証しない | [ソフトウェアと描画の記録](/downloads/article-to-slides/validation/record.md) |
| [クリエイター向け経路](/ja/guide/learning-paths/creator/)と[開発者向け経路](/ja/guide/learning-paths/developer/)を成果物中心の手順に変更 | 各手順に資料、受け入れ条件、次の一歩があり、開発者は失敗から成功へのテストを記録できる | [開発者の再実行記録](/downloads/developer-path/run-record.json) |
| [四種類の Skill](/ja/skills/examples/)に完全なダウンロードパッケージを用意 | レビュー、執筆、調査、自動化に参照資料と確認方法がある。起動用サンプルはルーティングの実測ではない | 各詳細ページの「検証環境と証拠」 |
| [Issue 振り分け](/ja/cases/use-cases/team-automation/issue-triage-suggestions/)の schema と導入基準を修正 | 「3 サンプルで一致率 80%」を導入根拠とせず、人による確認を勧める | [ドライラン記録](/downloads/issue-triage/validation/record.md) |
| [リンク検査](/ja/cases/use-cases/team-automation/scheduled-link-check/)と[失敗からの復旧](/ja/guide/reference/troubleshooting/failure-recovery-lab/)に実行資料を追加 | ローカルのエラーと復旧を再現できる。外部リンク、実際のスケジュール実行、ログイン障害は未検証 | [復旧記録](/downloads/failure-recovery/validation/record.md) |

## 2026-09-18：ケースの絞り込みと学習経路のナビゲーション

[ケース一覧](/ja/cases/)ではタスクの種類とキーワードで絞り込み、条件を含む URL を共有できます。カードの成果物と検証状況はケースのメタデータを参照します。簡体字と繁体字の中国語版では、学習経路のサイドバーに現在の経路、手順、関連ヘルプだけを表示します。初心者向け概要を先頭に置き、五つの手順に番号を付けました。結果が空なら条件をリセットでき、スクリプトを無効にしても全ケースを読めます。

## 2026-09-18：プロンプト比較の実行 12 回

[三組のプロンプト比較](/ja/prompts/comparison-lab/)には、週次売上レポート、出典付き記事、バグ修正について A/B それぞれ 2 回の実際の成果物、所要時間、項目別採点が追加されました。[結果パッケージ](/downloads/prompt-comparison-results/prompt-comparison-results-1.0.0.zip)にはツールエラー、ログの欠落、パスを伏せたハッシュも残しています。主担当 Agent のレビューは盲検ではなく、実際のモデル名は不明です。一般的な成功率や時間短縮を示す結果ではありません。

## 2026-09-18：ウェブサイトの完成演習

[ウェブサイト構築](/ja/cases/build-a-website/)には固定要件、HTML の開始ページ、参照完成品、受け入れ用テンプレート、ボタンのアンカー不具合を追加しました。参照ページはデスクトップと幅 375px の画面で確認し、実際の修正とリンクのログを保存しています。デプロイ、登録者獲得、モデルの効果を主張するものではありません。

## 2026-09-18：中国語版の入口を整理

ホームページはタスク、役割別経路、問題の調べ方、再利用できる資料で構成し、位置付けや能力の重複説明を削除しました。簡体字と繁体字の中国語版の主ナビゲーションは、タスク、学習経路、参照情報を強調します。ロードマップはリソースメニューに移し、モバイルでも同じ入口を使います。

## 2026-09-18：初心者向け固定資料と復旧演習

[初心者向け五段階の経路](/ja/guide/learning-paths/beginner/)では、一組の合成イベント資料、参照用のお知らせ、四つのエラー例、レビューと引き継ぎのテンプレートを使います。閲覧だけの作業、単一ファイルの編集を経て、コピーを実際に復旧します。作者のスクリプト記録が証明するのはファイル操作の流れだけであり、独立したモデル評価や読者が最後まで完了したという結果はありません。

## 2026-09-18：ロードマップの日付と実践への入口

[AI アプリケーションのロードマップ](/ja/ai-roadmap/)は、論文、製品発表、技術記事、初出日に並べていないプロジェクトの話題を区別するようになりました。各項目に具体的な出典と実践への入口があります。記事一本の日付を業界全体への普及時期とみなさず、Skill パッケージの構造検査もクライアントでの起動実測とは扱いません。元の URL は残し、歴史的な年月は現在の出来事の日付ではありません。各項目の本文に出典リンクと適用上の制限を記載しています。

## 2026-09-18：誤解を避けるための説明の修正

- 価格への入口は「価格の参考資料」としました。出典のある元通貨のスナップショットと不明点を分け、見積もりで世界の価格を安い順に比較しません。購入前には提供元に実際に表示される価格を確認してください。
- 関連ページでは、出典、適用範囲、実際に実行した範囲を本文で直接説明するようになりました。「実行済み」は記載されたスクリプトと環境にだけ当てはまり、モデル出力の信頼率ではありません。
- [指示の優先順位](/ja/guide/context/context-priority/)はメッセージの役割、プロジェクト指示の発見方法、実行権限を区別し、「新しい、または厳しい指示が常に優先」とは一括りにしません。
- [SDK](/ja/guide/developer-platform/sdk-overview/)と[Webhook](/ja/guide/developer-platform/webhooks/overview/)はローカル実行、自前のサービス、コールバック設計を区別し、設計上のインターフェースを公式の契約として書きません。
- [タスクの区分](/ja/prompts/ask-for-a-plan/)は直接実行、先に計画、操作前の承認を区別し、すべての段階で無差別に停止しません。

関連ページでは、出典と適用上の制限を本文に記載しています。この更新概要は完全なインターフェース文書ではありません。

## ページの問題を見つけた場合

手引きの各ページ下部には、ローカライズされた問題報告用の GitHub 下書きリンクがあります。ページの題名とサイト内パスだけを含み、まだ送信されていない公開 Issue の下書きを開きます。送信前に内容を確認してください。GitHub アカウントが必要です。

該当箇所、期待する内容と現在の内容、必要な環境、公開情報を記載します。API キー、アカウント情報、非公開のパス、顧客データ、未匿名化のログは削除してください。下書きがタスクのデータを収集したり、ページのクエリ文字列を含めたりすることはありません。

GitHub アカウントがない場合は、ページのパスと問題の説明をローカルに保存し、権限のある共同作業者に送信を依頼してください。応答時間の保証はなく、メッセージが自動送信されることもありません。

## メンテナーの対応

問題を再現するか出典を確認したら、受け入れ、修正、まだ確認できない理由を記録します。製品の事実を変更した場合は本文と根拠を更新し、無関係なページを更新済みとして扱いません。演習を変えたら元資料、ダウンロードパッケージ、本文をそろえます。以前の結論が無効になった場合は、単に「内容を改善した」とするのではなく、旧方法の影響と移行手順を説明してください。

このページを更新するときは、影響を受けるページと公開情報へのリンクを示し、未テストの範囲を明記します。これはコミュニティハンドブックの変更履歴であり、OpenAI の公式リリースノートではありません。
