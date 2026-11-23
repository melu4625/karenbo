# 第4章 障害対応・調査

## incident（名詞）

意味：対応が必要な障害や問題の発生。インシデント。
例文：We declared an incident at 2:10 because logins were failing.
和訳：ログインが失敗していたので、2時10分にインシデントを宣言しました。
メモ：「インシデントを宣言する」は declare an incident。outage より広い意味で、セキュリティ事故なども含む。

## outage（名詞）

意味：サービスが止まって使えなくなる障害。
例文：The outage lasted 40 minutes and affected all users in Japan.
和訳：障害は40分続き、日本の全ユーザーに影響しました。
メモ：一部だけが使えない場合は partial outage。incident のうち、特に「止まった」ものを指す。

## alert（名詞）

意味：監視システムから飛んでくる警告の通知。
例文：I got an alert for high CPU, but it recovered on its own.
和訳：CPU使用率が高いというアラートが来ましたが、自然に回復しました。
メモ：「アラートが鳴る」は fire、go off、trigger などで表す。

## on-call（形容詞・名詞）

意味：障害が起きたときに対応する当番。
例文：I'm on-call this week, so I'll keep my laptop with me.
和訳：今週はオンコール当番なので、ノートPCを持ち歩きます。
メモ：当番表は on-call rotation。当番の人は on-call engineer と呼ぶ。

## page（動詞）

意味：当番の人を、電話や通知で呼び出すこと。
例文：If the DB goes down, page the on-call engineer immediately.
和訳：DBが落ちたら、すぐにオンコールのエンジニアを呼び出してください。
メモ：昔のポケベル（pager）が由来。"I got paged at 3 a.m." は「夜中の3時に呼び出された」。

## reproduce（動詞）

意味：同じ不具合を、もう一度起こしてみること。再現。
例文：I can't reproduce it locally. Does it only happen on iOS?
和訳：手元では再現できません。iOSでだけ起きますか？
メモ：会話では repro と略す。再現手順は steps to reproduce や repro steps。

## investigate（動詞）

意味：問題の原因を調べること。
例文：We're investigating reports of slow page loads.
和訳：ページの表示が遅いという報告について、調査中です。
メモ：ステータスページの定番の書き出し。会話では、もっとくだけた look into を使うことが多い。

## workaround（名詞）

意味：根本的な修正ではないが、問題を避ける方法。回避策。
例文：As a workaround, users can log out and log in again.
和訳：回避策として、ユーザーはログインし直せば使えます。
メモ：根本的な修正は permanent fix や proper fix。動詞は work around（2語）。

## mitigate（動詞）

意味：問題の影響を小さくすること。完全に直す前の応急対応。
例文：We mitigated the issue by disabling the new search feature.
和訳：新しい検索機能を無効にして、影響を抑えました。
メモ：mitigated（影響を抑えた）と resolved（解決した）は、区別して報告する。

## root cause（名詞）

意味：問題の根本的な原因。
例文：The root cause was an expired SSL certificate.
和訳：根本原因は、SSL証明書の期限切れでした。
メモ：根本原因を探る分析は root cause analysis（RCA）と呼ぶ。

## postmortem（名詞）

意味：障害が落ち着いたあとに、原因や再発防止策をまとめる振り返り。また、その文書。
例文：Let's write the postmortem while everything is still fresh.
和訳：記憶が新しいうちに、ポストモーテムを書きましょう。
メモ：post-mortem とも書く。元は「検死」の意味なので、incident review などと呼ぶ会社もある。

## escalate（動詞）

意味：自分で解決できない問題を、上の人や専門のチームに引き上げること。
例文：If it's not fixed in 30 minutes, escalate to the platform team.
和訳：30分で直らなければ、プラットフォームチームにエスカレーションしてください。
メモ：名詞は escalation。日常英語では「（争いなどが）悪化する」の意味もある。

## log（名詞・動詞）

意味：システムの動きを記録したもの。また、記録すること。
例文：There's nothing useful in the logs. Can we add more logging?
和訳：ログに役立つ情報がありません。ログ出力を増やせますか？
メモ：ログを出す処理は logging。ログの重要度は debug / info / warn / error などの level で分ける。

## timeout（名詞）

意味：決められた時間内に応答がなく、処理が打ち切られること。
例文：The API call times out after 30 seconds.
和訳：そのAPI呼び出しは、30秒でタイムアウトします。
メモ：名詞は timeout（1語）、動詞は time out（2語）。

## latency（名詞）

意味：リクエストを送ってから、応答が返ってくるまでの遅れ時間。
例文：Latency jumped from 200ms to 2 seconds after the deploy.
和訳：デプロイ後、レイテンシが200ミリ秒から2秒に跳ね上がりました。
メモ：平均ではなく、p95 や p99（遅いほうから5%目・1%目の値）で見ることが多い。

## error rate（名詞）

意味：全リクエストのうち、エラーになった割合。
例文：The error rate is back under 0.1%. I think we're good.
和訳：エラー率が0.1%未満に戻りました。もう大丈夫だと思います。
メモ：障害対応の判断で、一番よく見る数字のひとつ。HTTPの5xxエラーの割合で見ることが多い。

## spike（名詞・動詞）

意味：数値が急に跳ね上がること。
例文：We saw a spike in 500 errors around 10:15.
和訳：10時15分ごろ、500エラーが急増しました。
メモ：グラフがとがるイメージ。反対に急に落ちるのは drop や dip。

## degraded（形容詞）

意味：止まってはいないが、遅い・一部が使えないなど、品質が落ちている状態。
例文：Search is degraded, but checkout is working fine.
和訳：検索は不安定ですが、購入手続きは正常に動いています。
メモ：ステータスページの "Degraded performance" は「性能低下」。止まっている outage とは区別する。

## intermittent（形容詞）

意味：毎回ではなく、ときどき起きる。断続的。
例文：The errors are intermittent, so they're hard to reproduce.
和訳：エラーが断続的に起きるので、再現が難しいです。
メモ：flaky はテストなどに、intermittent は障害やエラーに使うことが多い。

## impact（名詞・動詞）

意味：障害などによる影響。どれだけのユーザーや機能に及んだか。
例文：What's the customer impact? Can users still place orders?
和訳：お客様への影響はどうですか？ユーザーはまだ注文できますか？
メモ：影響を受けたユーザーは affected users や impacted users。障害報告で最初に伝えるべき情報。

## severity（名詞）

意味：障害の深刻度。会話では sev と略し、sev1、sev2 のように数字で表す。
例文：This is a sev2. Users are affected, but there's a workaround.
和訳：これはsev2です。ユーザーに影響はありますが、回避策があります。
メモ：数字が小さいほど深刻なことが多い。ただし、基準は会社によって違う。

## triage（動詞・名詞）

意味：たくさんの問題を、緊急度や担当ごとに振り分けること。
例文：Can you triage the new bug reports before the planning meeting?
和訳：計画ミーティングの前に、新しいバグ報告を振り分けてもらえますか？
メモ：もとは医療の「トリアージ」。発音もそのまま「トリアージ」。

## symptom（名詞）

意味：表に見えている現象。原因（cause）と区別して使う。
例文：Slow pages are just a symptom. The real issue is the database.
和訳：ページが遅いのは症状にすぎません。本当の問題はDBです。
メモ：「症状ではなく原因を直そう」という話で、root cause とセットで出てくる。

## culprit（名詞）

意味：問題を引き起こした原因。犯人。
例文：Found the culprit: a missing index on the orders table.
和訳：犯人が見つかりました。ordersテーブルのインデックス漏れです。
メモ：人ではなく、コミットや設定などのモノに使うことが多い。少しくだけた言い方。

## isolate（動詞）

意味：問題の範囲を絞り込んで切り分けること。また、問題のある部分を切り離すこと。
例文：Let's isolate whether it's the app or the network.
和訳：アプリの問題かネットワークの問題か、切り分けましょう。
メモ：日本の現場の「切り分け」に近い。壊れたサーバーをサービスから外す意味でも使う。

## restore（動詞）

意味：止まっていたサービスや消えたデータを、元の状態に戻すこと。
例文：Service was restored at 4:30. We're still monitoring.
和訳：4時30分にサービスが復旧しました。引き続き監視しています。
メモ：バックアップから戻すのも restore。障害報告では "Service has been restored." が定番。

## retry（動詞・名詞）

意味：失敗した処理を、もう一度試すこと。
例文：The job failed, but it should succeed on retry.
和訳：ジョブは失敗しましたが、再実行すれば成功するはずです。
メモ：自動で再試行する仕組みは retry logic。間隔を少しずつ空けて再試行するやり方を exponential backoff と呼ぶ。

## crash（動詞・名詞）

意味：アプリやプログラムが異常終了すること。落ちること。
例文：The app crashes when you rotate the screen.
和訳：画面を回転させると、アプリが落ちます。
メモ：「サーバーが落ちる」は go down を使うことが多い。crash はアプリやプロセスに使う。

## hang（動詞）

意味：プログラムが止まって、反応しなくなること。固まる。
例文：The deploy script hangs at the database step.
和訳：デプロイスクリプトが、DBの段階で固まります。
メモ：crash は落ちる、hang は落ちずに固まる。stuck も近い意味でよく使う。

## rate limit（名詞）

意味：一定時間あたりに送れるリクエスト回数の上限。
例文：We're hitting the GitHub API rate limit. Let's add caching.
和訳：GitHub APIのレート制限に引っかかっています。キャッシュを入れましょう。
メモ：「引っかかる」は hit the rate limit。HTTPでは 429 Too Many Requests が返ってくる。

## health check（名詞）

意味：サーバーやアプリが正常に動いているかを、定期的に確かめる仕組み。
例文：The health check is failing, so the load balancer removed the server.
和訳：ヘルスチェックが失敗しているので、ロードバランサーがそのサーバーを外しました。
メモ：/health や /healthz といったエンドポイントを用意することが多い。

## status page（名詞）

意味：サービスの稼働状況を、利用者に知らせる公開ページ。
例文：Please update the status page every 30 minutes until it's resolved.
和訳：解決するまで、30分ごとにステータスページを更新してください。
メモ：状況は investigating → identified → monitoring → resolved の順で更新するのが一般的。

## false positive（名詞）

意味：問題がないのに、問題ありと判定されること。誤検知。
例文：That alert was a false positive. The service was fine.
和訳：あのアラートは誤検知でした。サービスは正常でした。
メモ：反対は false negative（問題があるのに見逃すこと）。誤報は false alarm とも言う。

## noisy（形容詞）

意味：（アラートなどが）どうでもいい通知が多すぎる。
例文：This alert is too noisy. Let's raise the threshold.
和訳：このアラートは鳴りすぎです。しきい値を上げましょう。
メモ：noisy なアラートが続くと、みんなが無視するようになる。この状態を alert fatigue と呼ぶ。

## blameless（形容詞）

意味：個人を責めないこと。障害の振り返りで「誰が悪いか」ではなく、「仕組みのどこが悪いか」に注目する考え方。
例文：Remember, this is a blameless postmortem. Focus on the process.
和訳：これは誰も責めないための振り返りです。プロセスに注目しましょう。
メモ：blame（責める）+ less（ない）。若手が安心して報告できる文化として大事にされている。
