# 第3章 ビルド・リリース・インフラ

## build（名詞・動詞）

意味：ソースコードを、実行できる形に変換すること。また、その成果物。
例文：The build is broken on main. Who merged last?
和訳：mainのビルドが壊れています。最後にマージしたのは誰ですか？
メモ：「ビルドが壊れている」は The build is broken や The build is red。build には「（ものを）作る」という普通の意味もある。

## CI（名詞）

意味：プッシュするたびに、自動でビルドやテストを走らせる仕組み。Continuous Integration の略。
例文：Don't merge until CI passes.
和訳：CIが通るまでマージしないでください。
メモ：「CIが通る／落ちる」は pass / fail。デプロイまで含めた仕組みを CI/CD と呼ぶ。

## pipeline（名詞）

意味：ビルド、テスト、デプロイといった自動処理を、順番につないだ流れ。
例文：The deploy pipeline is stuck at the test stage.
和訳：デプロイのパイプラインが、テストの段階で止まっています。
メモ：途中の各段階は stage や step と呼ぶ。データ処理の流れ（data pipeline）の意味でも使うので、どちらの話かは文脈で判断する。

## artifact（名詞）

意味：ビルドで作られた成果物。実行ファイルやパッケージ、Dockerイメージなど。
例文：CI uploads the build artifacts, so you can download the APK there.
和訳：CIがビルド成果物をアップロードするので、そこからAPKをダウンロードできます。
メモ：日常英語では「遺物・工芸品」。開発では、何かの工程で生まれたファイルを広く指す。

## environment（名詞）

意味：アプリを動かす場所の種類。開発・ステージング・本番など。
例文：Which environment are you seeing the error in?
和訳：どの環境でエラーが出ていますか？
メモ：略して env。環境ごとに変える設定値は environment variable（環境変数）、略して env var。

## staging（名詞）

意味：本番とほぼ同じ構成で動かす、リリース前の検証環境。
例文：I deployed it to staging. Please test before Friday.
和訳：ステージングにデプロイしました。金曜までにテストしてください。
メモ：略して stg。会社によっては pre-prod や QA環境と呼ぶこともある。

## production（名詞）

意味：本番環境。実際のユーザーが使っている環境。会話ではほぼ「prod」と略す。
例文：It works on staging but fails in production.
和訳：ステージングでは動きますが、本番では失敗します。
メモ：「本番で」は in production や in prod。"Don't test in prod."（本番でテストするな）は定番の注意。

## deploy（動詞）

意味：作ったコードを、本番やステージングなどの環境に反映すること。
例文：We're deploying to production at 3 p.m. Please hold your merges.
和訳：15時に本番デプロイするので、マージは控えてください。
メモ：名詞は deployment で、会話では "a deploy" とも言う。release はユーザーに公開することなので、デプロイ済みでも未公開（機能フラグでオフ）の場合がある。

## release（名詞・動詞）

意味：新しいバージョンや機能を、ユーザーに公開すること。
例文：The next release is Thursday, so get your PRs in by Tuesday.
和訳：次のリリースは木曜なので、PRは火曜までに出してください。
メモ：会話では ship（出荷する）もほぼ同じ意味で使う。リリース内容の説明文は release notes。

## code freeze（名詞）

意味：リリース前の一定期間、新しい変更のマージを止めること。
例文：Code freeze starts Friday. Only critical fixes after that.
和訳：金曜からコードフリーズです。それ以降は重大な修正だけにしてください。
メモ：年末年始や大きなセールの前によく行われる。"We're in a code freeze." のように使う。

## bump（動詞）

意味：バージョン番号を1つ上げること。
例文：Can you bump the version to 1.4.0 before tagging?
和訳：タグを打つ前に、バージョンを1.4.0に上げてもらえますか？
メモ：Slackでは、埋もれたスレッドに返信して上に上げる意味でも使う（"Bumping this."）。

## feature flag（名詞）

意味：コードはデプロイしたまま、機能のオン・オフを切り替える仕組み。
例文：It's behind a feature flag, so users won't see it yet.
和訳：フィーチャーフラグで隠しているので、ユーザーにはまだ見えません。
メモ：「フラグで隠している」は behind a flag。feature toggle とも呼ぶ。

## rollout（名詞）

意味：新しい機能や設定を、ユーザーに段階的に広げていくこと。
例文：We're doing a gradual rollout: 10% of users today.
和訳：段階的に展開しています。今日はユーザーの10%です。
メモ：動詞は roll out（2語）。rollback と逆の方向、と覚えるとよい。

## canary（名詞）

意味：新しいバージョンを、一部のサーバーやユーザーだけに先に出して様子を見るやり方。
例文：The canary looks healthy. Let's promote it to all servers.
和訳：カナリアは正常そうです。全サーバーに展開しましょう。
メモ：炭鉱でカナリアを使って危険を先に察知した話が由来。canary release や canary deployment とも言う。

## rollback（名詞）

意味：問題が起きたときに、前のバージョンに戻すこと。
例文：Error rates are up. Let's do a rollback and investigate later.
和訳：エラー率が上がっています。ロールバックして、調査はあとでやりましょう。
メモ：動詞は roll back（2語）。コミット単位で打ち消すのは revert、環境ごと戻すのは rollback と使い分けることが多い。

## hotfix（名詞）

意味：本番の問題を直すための、通常の流れを飛ばした緊急修正。
例文：We need a hotfix tonight. Checkout is down for some users.
和訳：今夜ホットフィックスが必要です。一部のユーザーが購入手続きをできません。
メモ：緊急なので、レビューやテストを簡略化することもある。そのぶん、あとで振り返りをする。

## migration（名詞）

意味：データベースの構造変更や、システム・データの移行作業。
例文：Run the migration before deploying, or the app will crash.
和訳：デプロイ前にマイグレーションを実行してください。でないとアプリが落ちます。
メモ：DBの構造を変えるためのファイルも migration と呼ぶ。大規模なシステム移行も同じ言葉なので、文脈で判断する。

## downtime（名詞）

意味：サービスが止まって使えない時間。
例文：The migration needs about 10 minutes of downtime.
和訳：このマイグレーションには、約10分のサービス停止が必要です。
メモ：止めずにデプロイするのは zero-downtime deployment。前もって予定した停止は scheduled downtime。

## maintenance（名詞）

意味：システムの保守やメンテナンス作業。
例文：We'll announce the maintenance window to customers a week ahead.
和訳：メンテナンスの時間帯は、1週間前にお客様に告知します。
メモ：作業の時間帯を maintenance window と呼ぶ。発音は「メインテナンス」に近い。

## server（名詞）

意味：サービスを提供するコンピューター。または、そこで動くプログラム。
例文：One server ran out of disk space last night.
和訳：昨夜、サーバーの1台でディスクがいっぱいになりました。
メモ：「ディスクがいっぱいになる」は run out of disk space。物理マシンでも仮想マシンでも server と呼ぶ。

## instance（名詞）

意味：クラウド上で動いている、仮想サーバー1台1台のこと。
例文：Let's add two more instances before the campaign starts.
和訳：キャンペーン開始前に、インスタンスをあと2台増やしましょう。
メモ：プログラミングでは「クラスから作ったオブジェクト」の意味もある。どちらの意味かは文脈で判断する。

## container（名詞）

意味：アプリとその動作環境をまとめて、どこでも同じように動かせるようにしたもの。Dockerが代表。
例文：The container keeps restarting. Check the logs.
和訳：コンテナが再起動を繰り返しています。ログを見てください。
メモ：コンテナの元になるものは image。落ちては再起動を繰り返す状態を crash loop と呼ぶ。

## cluster（名詞）

意味：複数のサーバーをまとめて、1つのシステムとして動かすグループ。
例文：The staging cluster is shared, so tell us before you restart it.
和訳：ステージングのクラスタは共用なので、再起動する前に知らせてください。
メモ：Kubernetes の話で特によく出てくる。

## load balancer（名詞）

意味：アクセスを、複数のサーバーに振り分ける仕組み。
例文：The load balancer is sending all traffic to one server.
和訳：ロードバランサーが、すべてのアクセスを1台のサーバーに送っています。
メモ：略して LB。アクセスのことは、英語では traffic と言うことが多い。

## database（名詞）

意味：データベース。会話ではほぼ「DB」と言う。
例文：Don't run that query on the production DB during peak hours.
和訳：混雑する時間帯に、本番DBでそのクエリを流さないでください。
メモ：D・Bと読む。メインのDBは primary、読み取り用のコピーは replica と呼ぶ。

## backup（名詞）

意味：万一に備えて取っておく、データのコピー。
例文：Did we take a backup before dropping the table?
和訳：テーブルを削除する前に、バックアップは取りましたか？
メモ：動詞は back up（2語）。バックアップから戻すのは restore。

## region（名詞）

意味：クラウドのデータセンターがある地域。
例文：The outage only affects the us-east-1 region.
和訳：障害は us-east-1 リージョンだけで起きています。
メモ：AWSやGoogle Cloudでよく出てくる。同じリージョンの中にある独立した設備は availability zone（AZ）と呼ぶ。

## provision（動詞）

意味：サーバーやアカウントなどを用意して、使える状態にすること。
例文：Terraform provisions the new database in about ten minutes.
和訳：新しいDBは、Terraformで10分ほどで用意されます。
メモ：日常英語の「供給する」より、インフラでは「構築する・払い出す」の意味で使う。名詞は provisioning。

## scale（動詞）

意味：負荷に合わせて、サーバーの数や性能を増やしたり減らしたりすること。
例文：We need to scale up the DB before Black Friday.
和訳：ブラックフライデーの前に、DBをスケールアップする必要があります。
メモ：性能を上げるのが scale up、台数を増やすのが scale out。自動で増減させる仕組みは autoscaling。

## upgrade（動詞）

意味：ライブラリやシステムを、新しいバージョンに上げること。
例文：We have to upgrade Node before it reaches end of life.
和訳：サポートが切れる前に、Nodeをアップグレードしないといけません。
メモ：サポート終了は end of life（EOL）。古いバージョンに戻すのは downgrade。

## credentials（名詞）

意味：ログインやAPI接続に使う認証情報。IDとパスワード、APIキーなど。
例文：Never paste credentials in Slack, even in a DM.
和訳：認証情報は、DMであってもSlackに貼らないでください。
メモ：ほぼ複数形で使い、略して creds。外に漏れてしまったら、すぐに rotate（新しいものに交換）する。

## permission（名詞）

意味：操作やアクセスの権限。
例文：I don't have permission to view the production logs.
和訳：本番のログを見る権限がありません。
メモ：エラー文の "Permission denied" は「権限がありません」。複数形の permissions で「権限の設定」の意味になる。

## access（名詞・動詞）

意味：システムやデータに入れること。または、その権利。
例文：Can you give me access to the staging database?
和訳：ステージングのDBへのアクセス権をもらえますか？
メモ：「アクセス権がある」は have access to。入社直後によく使う。permission は権限の種類、access は「入れるかどうか」の話をするときに使うことが多い。

## monitoring（名詞）

意味：システムの状態を常に見張ること。また、その仕組み。
例文：We don't have monitoring on this job, so nobody noticed it failed.
和訳：このジョブには監視がないので、失敗しても誰も気づきませんでした。
メモ：Datadog や Grafana などのツールが代表。異常を知らせる通知が alert。

## dashboard（名詞）

意味：状態や数値を、グラフでまとめて見られる画面。
例文：Check the dashboard. CPU spiked right after the deploy.
和訳：ダッシュボードを見てください。デプロイ直後にCPUが跳ね上がっています。
メモ：障害対応のとき最初に開く画面。ほかの人に共有するときは、URLと一緒に時間帯も伝えると親切。

## metrics（名詞）

意味：システムの状態を数字で表した指標。CPU使用率、応答時間など。
例文：The metrics look normal, but users are still reporting errors.
和訳：メトリクスは正常に見えますが、ユーザーからはまだエラーの報告があります。
メモ：ほぼ複数形で使う。log・metrics・trace の3つをまとめて、システムを観察する三本柱と呼ぶ。

## threshold（名詞）

意味：アラートなどが反応する境目の値。しきい値。
例文：The alert threshold is too low. It fires every hour.
和訳：アラートのしきい値が低すぎて、毎時間鳴っています。
メモ：発音は「スレッショルド」。fire は「アラートが鳴る」の意味でよく使う。

## uptime（名詞）

意味：サービスが止まらずに動いている時間や、その割合。稼働率。
例文：Our uptime last month was 99.95%.
和訳：先月の稼働率は99.95%でした。
メモ：反対は downtime。99.9% のことを "three nines" と言うこともある。

## SLA（名詞）

意味：Service Level Agreement の略。稼働率などのサービス品質を、顧客と約束したもの。
例文：If we're down for an hour, we'll breach the SLA.
和訳：1時間止まると、SLAを守れなくなります。
メモ：社内で決める目標値は SLO（Service Level Objective）と呼んで区別する。breach は「違反する」。

## cron job（名詞）

意味：決まった時刻や間隔で、自動実行される処理。
例文：The nightly cron job didn't run. Can you check the scheduler?
和訳：夜間のcronジョブが実行されていません。スケジューラーを確認してもらえますか？
メモ：単に cron とも言う。`0 3 * * *` のような実行時刻の書き方は cron expression と呼ぶ。

## batch（名詞）

意味：データをまとめて一括で処理すること。また、その処理。
例文：The batch job takes three hours, so it runs overnight.
和訳：バッチ処理に3時間かかるので、夜間に動かしています。
メモ：日本の現場の「バッチ」とほぼ同じ意味。"in batches" は「何回かに分けて」。
