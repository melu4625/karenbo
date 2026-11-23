# 第1章 Git・GitHub・コードレビュー

## repository（名詞）

意味：コードと変更履歴をまとめて置いておく場所。会話ではほぼ「repo」と略す。
例文：The frontend and backend live in separate repos.
和訳：フロントエンドとバックエンドは別々のリポジトリにあります。
メモ：repo の発音は「リポ」。リポジトリを作るのは create a repo、手元に持ってくるのは clone。

## pull request（名詞）

意味：自分の変更をメインのコードに取り込んでもらうための依頼。普通は「PR」と略す。GitLabでは同じものを「MR（merge request）」と呼ぶ。
例文：I opened a PR for the login fix. Could you take a look?
和訳：ログイン修正のPRを出しました。見てもらえますか？
メモ：「PRを出す」は open a PR が一番普通の言い方。create や submit でも通じる。

## commit（名詞・動詞）

意味：変更をGitに記録すること。また、記録した1回分のこと。
例文：I'll commit this and push it before standup.
和訳：これをコミットして、朝会の前にプッシュしておきます。
メモ：commit には「約束する」の意味もある。会議で "I can't commit to Friday."（金曜とは約束できません）と言われたら、こちらの意味。

## branch（名詞）

意味：本流（main）から分かれて作業するための作業線。
例文：Please create a new branch from main for this feature.
和訳：この機能は、mainから新しいブランチを切って作業してください。
メモ：「ブランチを切る」は create a branch。古いリポジトリでは main ではなく master のこともある。

## merge（動詞）

意味：ブランチの変更を別のブランチに取り込むこと。普通はPRをmainに入れることを指す。
例文：Can I merge this, or are we waiting for QA?
和訳：これ、マージしていいですか？それともQA待ちですか？
メモ：PRが承認されてからマージするのが一般的な流れ。マージしたあとにブランチを消す（delete the branch）ことも多い。

## conflict（名詞）

意味：別々の人が同じ箇所を変更したため、Gitが自動で統合できない状態。
例文：There's a merge conflict in config.yaml. I'll resolve it now.
和訳：config.yamlでコンフリクトが出ているので、今解消します。
メモ：「解消する」は resolve。会議の調整では "I have a conflict at 3." のように「予定がかぶっている」の意味でも使う。

## rebase（動詞）

意味：自分のブランチの土台を、最新のブランチに付け替えること。
例文：Your branch is behind main. Could you rebase and push again?
和訳：ブランチがmainより古くなっているので、リベースしてプッシュし直してもらえますか？
メモ：merge と違い、履歴が一直線になる。リベースしたあとは force push が必要になるので、ほかの人と共有しているブランチでは注意する。

## push（動詞）

意味：手元のコミットを、GitHubなどのリモートに送ること。
例文：I pushed the fix. CI should be green in a few minutes.
和訳：修正をプッシュしました。数分でCIが通るはずです。
メモ：CIが通った状態を green、落ちた状態を red と言うことが多い。会議で push back と言うと「反対する」「後ろにずらす」の意味になる。

## pull（動詞）

意味：リモートの最新の変更を、手元に取り込むこと。
例文：Pull the latest main before you start; the schema changed.
和訳：作業を始める前にmainの最新をプルしてください。スキーマが変わっています。
メモ：pull request の pull も「取り込む」の意味。手元が古いまま作業すると、コンフリクトの原因になる。

## clone（動詞）

意味：リポジトリを丸ごと手元にコピーすること。
例文：Clone the repo and follow the setup steps in the README.
和訳：リポジトリをクローンして、READMEのセットアップ手順に従ってください。
メモ：新しく入った人が最初にやる作業。この意味では copy とは言わず clone と言う。

## fork（名詞・動詞）

意味：他人のリポジトリを、自分のアカウントに丸ごと複製すること。OSSに貢献するときによく使う。
例文：Fork the repo, make your changes, then open a PR upstream.
和訳：リポジトリをフォークして変更を入れ、元のリポジトリにPRを出してください。
メモ：社内の開発ではフォークより branch を使うことが多い。元のリポジトリのことを upstream と呼ぶ。

## stash（動詞）

意味：作業途中の変更を、一時的に退避しておくこと。
例文：I stashed my changes and switched branches to check the bug.
和訳：変更をスタッシュして、バグ確認のためにブランチを切り替えました。
メモ：急な割り込み作業のときに便利。退避した変更は `git stash pop` で戻す。

## cherry-pick（動詞）

意味：別のブランチから、特定のコミットだけを選んで取り込むこと。
例文：Can you cherry-pick the fix into the release branch?
和訳：その修正を、リリースブランチにチェリーピックしてもらえますか？
メモ：hotfix をリリースブランチに入れるときによく使う。会話では「いいとこ取りする」の意味でも使う。

## revert（動詞）

意味：特定のコミットを打ち消す新しいコミットを作り、変更を取り消すこと。
例文：That commit broke the build. Let's revert it first.
和訳：あのコミットでビルドが壊れました。まずリバートしましょう。
メモ：履歴を消すのではなく、「取り消した記録」が残るのが特徴。環境全体を前のバージョンに戻すのは rollback。

## squash（動詞）

意味：複数のコミットを1つにまとめること。
例文：Please squash your commits before merging.
和訳：マージ前に、コミットを1つにまとめてください。
メモ：GitHubの "Squash and merge" ボタンでもできる。"Fix typo" のような細かいコミットを残さないために使う。

## diff（名詞）

意味：変更前と変更後の差分。
例文：The diff is huge. Can you split this into smaller PRs?
和訳：差分が大きすぎます。小さいPRに分けてもらえますか？
メモ：大きな差分はレビューで嫌がられる。大きさは "a 2,000-line diff" のように行数で言う。

## patch（名詞）

意味：小さな修正。または差分をまとめたもの。バージョン番号 1.2.3 の一番右の数字も patch と呼ぶ。
例文：The security patch is out. We should upgrade this week.
和訳：セキュリティパッチが出ています。今週中にアップグレードしましょう。
メモ：major.minor.patch のうち、patch はバグ修正だけの更新を表すことが多い。動詞で "patch it" と言えば「とりあえず直す」。

## tag（名詞・動詞）

意味：特定のコミットに付ける名前。主にリリースのバージョン番号に使う。
例文：I tagged v2.3.0 and kicked off the release build.
和訳：v2.3.0のタグを打って、リリースビルドを走らせました。
メモ：「タグを打つ」は tag や create a tag。Slackで「メンションする」の意味で tag を使う人もいる。

## upstream（名詞・形容詞）

意味：元のリポジトリや、自分たちが使っているライブラリの本家のこと。
例文：This bug is in the library itself. Let's report it upstream.
和訳：このバグはライブラリ自体にあるので、本家に報告しましょう。
メモ：反対語は downstream（それを使っている側）。Gitでは、ローカルのブランチが追いかけるリモートのブランチも upstream と呼ぶ。

## blame（名詞・動詞）

意味：git blame のこと。各行を最後に変更した人とコミットを調べる機能。
例文：I ran git blame to find out why this check was added.
和訳：このチェックがなぜ追加されたのか知るために、git blame を見ました。
メモ：元の意味は「責める」だが、現場では人を責めるためではなく、経緯を調べるために使う。GitHubの画面では Blame ボタンから見られる。

## hook（名詞）

意味：コミット前やプッシュ前など、決まったタイミングで自動実行される処理。
例文：The pre-commit hook runs the linter, so commits take a while.
和訳：コミット前のフックでリンターが走るので、コミットに少し時間がかかります。
メモ：Gitの hook のほか、外部サービスに通知を送る webhook もよく出てくる。

## review（名詞・動詞）

意味：他人のコードを読んで、問題点や改善点を指摘すること。
例文：I left a few comments in my review. Nothing major.
和訳：レビューでいくつかコメントを残しました。大きな問題はないです。
メモ：「レビューを頼む」は request a review や ask for a review。

## reviewer（名詞）

意味：PRをレビューする人。
例文：I added Ken as a reviewer since he wrote the original code.
和訳：元のコードを書いたのがケンさんなので、レビュアーに追加しました。
メモ：GitHubでは Reviewers 欄で指定する。「レビュアーをお願いする」は request a reviewer。

## approve（動詞）

意味：レビューの結果、「マージしてOK」と承認すること。
例文：I approved the PR, so feel free to merge it.
和訳：PRは承認したので、マージしてしまって大丈夫です。
メモ：GitHubのレビューは Approve / Request changes / Comment の3つから選ぶ。"Changes requested" の状態なら、修正しないとマージできない。

## nit（名詞）

意味：「直してもいいけど、必須ではない」細かい指摘。nitpick（あら探し）の略。
例文：nit: this variable name could be clearer, but not blocking.
和訳：細かい点ですが、この変数名はもう少し分かりやすくできそうです。必須ではないです。
メモ：コメントの頭に「nit:」と付けて使うのが定番。直すかどうかは、PRを出した人の判断に任されることが多い。

## address（動詞）

意味：レビューの指摘や問題に「対応する」。住所の意味ではない。
例文：I've addressed all your comments. Could you take another look?
和訳：いただいたコメントにはすべて対応しました。もう一度見てもらえますか？
メモ：レビューのやりとりで最もよく使う動詞のひとつ。"address the issue" で「問題に対処する」。

## resolve（動詞）

意味：問題やコンフリクトを解消すること。GitHubでは、レビューコメントのスレッドを「解決済み」にすること。
例文：Please don't resolve threads yourself. Let the reviewer do it.
和訳：スレッドは自分で解決済みにせず、レビュアーに任せてください。
メモ：誰が resolve するかはチームによってルールが違う。障害が直ったときの "The issue is resolved." もこの語。

## suggestion（名詞）

意味：レビューでの修正提案。GitHubでは、そのまま取り込める修正案のコメントを指す。
例文：I left a suggestion. You can just click "Commit suggestion."
和訳：修正案を書いておきました。「Commit suggestion」を押せばそのまま入ります。
メモ：命令ではなく「提案」なので、必須かどうかは文脈で判断する。少し強めに言うときは "I'd suggest ..." を使う。

## readability（名詞）

意味：コードの読みやすさ。
例文：This works, but splitting it into two functions would help readability.
和訳：動きはしますが、関数を2つに分けたほうが読みやすくなります。
メモ：レビューで「動くけど直してほしい」ときの理由としてよく使う。形容詞は readable。

## naming（名詞）

意味：変数・関数・クラスなどの名前の付け方。
例文：Naming is hard. Is "userData" too vague here?
和訳：名前付けは難しいですね。ここで "userData" は曖昧すぎますか？
メモ：レビューで一番もめやすい話題のひとつ。"Naming is hard." は定番のジョーク。

## convention（名詞）

意味：チームやコミュニティで決まっている書き方の決まり。
例文：Our convention is snake_case for database columns.
和訳：うちのルールでは、DBのカラム名はスネークケースです。
メモ：文書にまとめたルールは style guide と呼ぶことが多い。"by convention" で「慣例として」。

## lint（名詞・動詞）

意味：コードの書き方の問題を自動でチェックすること。そのツールが linter。
例文：CI failed on lint. You have an unused import.
和訳：CIがlintで落ちています。使っていないimportがあります。
メモ：lint は書き方のチェック、test は動作のチェック。自動で見た目を整えるツールは formatter と呼んで区別する。

## typo（名詞）

意味：打ち間違い。誤字。
例文：Small typo in the README: "recieve" should be "receive."
和訳：READMEに小さな誤字があります。"recieve" ではなく "receive" です。
メモ：直すときのコミットメッセージは "Fix typo" が定番。発音は「タイポ」。

## draft（名詞・形容詞）

意味：まだレビューの準備ができていない、下書き状態のPR。GitHubには Draft PR という機能がある。
例文：I opened it as a draft. Early feedback is welcome.
和訳：ドラフトとして出しました。早めのフィードバック歓迎です。
メモ：準備ができたら "Ready for review" に切り替える。下書きの段階で、方向性だけ確認してもらうのに便利。

## WIP（略語）

意味：work in progress の略。作業中で、まだ完成していないこと。
例文：Please don't merge it. It's still WIP.
和訳：マージしないでください。まだ作業中です。
メモ：PRのタイトルの頭に「[WIP]」と付けて使うことも多い。読み方は「ウィップ」か、W・I・Pとそのまま読む。

## changelog（名詞）

意味：バージョンごとの変更内容をまとめた記録。
例文：Add a line to the changelog so users know about the breaking change.
和訳：互換性のない変更があることがユーザーに伝わるよう、チェンジログに1行足してください。
メモ：ファイル名は CHANGELOG.md が定番。GitHubでは Release notes として公開することも多い。

## README（名詞）

意味：リポジトリの説明書。最初に読まれるファイル。
例文：The setup steps in the README are outdated. I'll update them.
和訳：READMEのセットアップ手順が古くなっているので、更新しておきます。
メモ：outdated（古くなった）とセットでよく使われる。手順どおりに動かなかったら、新人が直すと喜ばれる。

## label（名詞）

意味：issue やPRに付ける分類用の札。bug、enhancement などがある。
例文：I added the "good first issue" label to a few easy tasks.
和訳：簡単なタスクいくつかに「good first issue」ラベルを付けました。
メモ：good first issue は、新人や初めての貢献者向けの簡単なタスクに付ける定番のラベル。

## mention（動詞・名詞）

意味：@を付けて相手の名前を書き、通知を飛ばすこと。
例文：Mention me on the PR when it's ready.
和訳：PRの準備ができたら、メンションしてください。
メモ：Slackでは tag や ping とも言う。@channel や @here は全員に通知が行くので、使いどころに注意。

## owner（名詞）

意味：そのコードや機能に責任を持つ人やチーム。
例文：Who's the owner of the payment service? I need a review.
和訳：決済サービスのオーナーは誰ですか？レビューをお願いしたいです。
メモ：GitHubでは CODEOWNERS ファイルで、自動でレビュアーに指定できる。"take ownership" は「責任を持って引き受ける」。

## monorepo（名詞）

意味：複数のサービスやパッケージを、1つのリポジトリでまとめて管理する構成。
例文：Since we moved to a monorepo, CI only runs on changed packages.
和訳：モノレポに移行してからは、変更のあったパッケージだけCIが走ります。
メモ：反対に、サービスごとにリポジトリを分ける構成は polyrepo や multi-repo と呼ぶ。

## rubber-stamp（動詞）

意味：中身をよく見ずに承認すること。
例文：Please don't just rubber-stamp it. This touches billing.
和訳：中身を見ずに承認しないでください。これは課金まわりを触っています。
メモ：もとは「ハンコを押すだけ」の意味。悪い意味で使う言葉なので、自分のレビューがこう言われないよう注意。

## bikeshedding（名詞）

意味：本質的でない細かい点ばかりが議論されること。
例文：We're bikeshedding on button colors. Let's focus on the API design.
和訳：ボタンの色の話ばかりになっています。APIの設計に集中しましょう。
メモ：「自転車置き場の屋根の色なら誰でも意見を言える」という話が由来。脱線した議論を戻したいときに使える。

## force push（名詞・動詞）

意味：リモートの履歴を上書きしてプッシュすること。
例文：Never force push to main. Only do it on your own branch.
和訳：mainには絶対にフォースプッシュしないでください。自分のブランチだけにしてください。
メモ：rebase のあとに必要になる。他人の変更を消すおそれがあるので、`--force-with-lease` を使うほうが安全。

## follow-up（名詞・形容詞）

意味：あとから追加でやる対応。また、その連絡。
例文：Let's merge this now and fix the naming in a follow-up PR.
和訳：これは今マージして、命名は後続のPRで直しましょう。
メモ：動詞は follow up（2語）。会議のあとに "I'll follow up by email." と言えば「メールで追って連絡します」。
