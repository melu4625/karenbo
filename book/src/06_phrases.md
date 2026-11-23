# 第6章 フレーズ：レビュー・GitHub

## LGTM（略語）

意味：Looks Good To Me の略。「問題ないと思います」。レビューでOKを出すときの合図。
例文：LGTM! Just one nit, but feel free to merge.
和訳：問題なしです！細かい指摘が1つありますが、マージして大丈夫です。
メモ：approve と一緒にコメントすることが多い。大事な変更では、何を確認したのかも書くと親切。

## PTAL（略語）

意味：Please Take A Look の略。「見てください」。
例文：PTAL when you have a moment. I updated the error handling.
和訳：手が空いたときに見てください。エラー処理を直しました。
メモ：レビューの依頼や、修正後の再依頼で使う。略語に慣れていない人には "Could you take a look?" と書くほうが親切。

## Good catch!（フレーズ）

意味：「よく気づきましたね！」。指摘やバグの発見に感謝するひとこと。
例文：Good catch! I missed the null case. Fixed.
和訳：よく気づきましたね！nullのケースを見落としていました。直しました。
メモ：レビューで指摘をもらったときの定番の返し。感謝と前向きさが伝わる。

## Is this intentional?（フレーズ）

意味：「これは意図的ですか？」。間違いかどうかを、角を立てずに聞く言い方。
例文：Is this intentional? The timeout changed from 30s to 3s.
和訳：これは意図したものですか？タイムアウトが30秒から3秒に変わっています。
メモ："This is wrong." と言うより柔らかく、相手に理由を説明する機会をあげられる。

## non-blocking（フレーズ）

意味：「マージを止めるほどではない」。必須ではない指摘であることを示す。
例文：Non-blocking, but we could cache this result.
和訳：必須ではないですが、この結果はキャッシュできそうです。
メモ：nit よりは少し大事な提案に使うことが多い。反対は blocking（直すまでマージしないでほしい）。

## Can you split this up?（フレーズ）

意味：「分けてもらえますか？」。大きすぎるPRを分割してほしいときの言い方。
例文：Can you split this up? The refactor and the bug fix are mixed.
和訳：分けてもらえますか？リファクタとバグ修正が混ざっています。
メモ：小さいPRのほうが、レビューが早く正確になる。"split it into smaller PRs" とも言う。

## Ship it!（フレーズ）

意味：「リリースしちゃおう！」。OKを出すときの、勢いのある言い方。
例文：Tests pass and QA is happy. Ship it!
和訳：テストは通ったし、QAもOKです。リリースしましょう！
メモ：ship は「出荷する」。LGTM よりくだけているので、チームの雰囲気に合わせて使う。

## It works on my machine.（フレーズ）

意味：「自分の環境では動くんだけど」。環境の違いで起きる問題の、定番の言い訳。
例文：It works on my machine, but CI keeps failing.
和訳：自分のマシンでは動くのに、CIでは落ち続けます。
メモ：エンジニアの間では有名な決まり文句で、半分ジョークとして使われる。言われたら、環境の違いを調べるのが次の一手。

## Thanks for the review!（フレーズ）

意味：「レビューありがとうございます」。
例文：Thanks for the review! I'll address the comments this afternoon.
和訳：レビューありがとうございます！午後にコメントへ対応します。
メモ：英語圏でも、レビューへのお礼はよく書く。いつ対応するかも書くとさらに親切。

## Good to go.（フレーズ）

意味：「準備OK」「進めて大丈夫」。
例文：Migration is done. You're good to go for the deploy.
和訳：マイグレーションが終わりました。デプロイして大丈夫です。
メモ：疑問形の "Good to go?" で「進めていい？」と確認する使い方も多い。

# 第7章 フレーズ：Slack

## Quick question:（フレーズ）

意味：「ちょっと質問です」。Slackで質問を切り出すときの定番。
例文：Quick question: which branch should I base my fix on?
和訳：ちょっと質問です。修正はどのブランチをベースにすればいいですか？
メモ：「時間は取らせません」というニュアンス。"Hi" だけ送って返事を待つより、用件まで1回で書くのがマナー。

## Sorry for the late reply.（フレーズ）

意味：「返信が遅くなってすみません」。
例文：Sorry for the late reply. I was in meetings all morning.
和訳：返信が遅くなってすみません。午前中ずっと会議でした。
メモ：謝る代わりに "Thanks for your patience."（待ってくれてありがとう）と言うこともできる。

## No worries.（フレーズ）

意味：「気にしないで」「大丈夫ですよ」。
例文：No worries! The deadline isn't until next week.
和訳：気にしないでください！締め切りは来週ですから。
メモ：謝られたときや、お礼を言われたときの返し。"No problem." よりカジュアルで柔らかい。

## Sounds good.（フレーズ）

意味：「いいですね」「それでいきましょう」。同意の返事。
例文：Sounds good. I'll start on the backend today.
和訳：了解です。今日バックエンドから始めます。
メモ：Slackで一番よく見る同意の返事のひとつ。SGTM（Sounds Good To Me）と略すこともある。

## On it.（フレーズ）

意味：「今やってます」「すぐ取りかかります」。
例文：On it. I'll post an update in 15 minutes.
和訳：取りかかります。15分後に状況を投稿します。
メモ：障害対応で「自分が対応する」と名乗り出るときにも使う。"I'm on it." とも言う。

## Will do.（フレーズ）

意味：「やっておきます」「了解です」。
例文：Will do. I'll add the test before merging.
和訳：了解です。マージ前にテストを追加しておきます。
メモ：頼まれたことへの短い返事。"I will do it." を短くした形。

## Thanks in advance.（フレーズ）

意味：「よろしくお願いします」。頼みごとの最後に付ける。
例文：Could someone review my PR today? Thanks in advance!
和訳：今日どなたか私のPRをレビューしてもらえませんか？よろしくお願いします！
メモ：日本語の「よろしくお願いします」に一番近い使い方。TIA と略すこともある。

## Friendly reminder:（フレーズ）

意味：「念のためのお知らせです」。相手を責めずにリマインドする言い方。
例文：Friendly reminder: code freeze starts tomorrow at noon.
和訳：念のためのお知らせです。コードフリーズは明日の正午からです。
メモ：friendly を付けることで、催促のトゲをやわらげる。

## Any updates on this?（フレーズ）

意味：「この件、何か進展ありましたか？」。
例文：Any updates on this? The customer is asking again.
和訳：この件、進展ありましたか？お客様からまた問い合わせが来ています。
メモ：催促の定番。理由も一緒に書くと、相手が優先度を判断しやすい。

## Keep me posted.（フレーズ）

意味：「進捗を教えてください」「何かあれば知らせて」。
例文：Keep me posted on the investigation.
和訳：調査の状況を、随時教えてください。
メモ：post は「最新情報を知らせる」の意味。"I'll keep you posted." は「随時お知らせします」。

## Thanks for flagging.（フレーズ）

意味：「知らせてくれてありがとう」。問題を指摘・報告してくれた人へのお礼。
例文：Thanks for flagging this. I'll take a look today.
和訳：知らせてくれてありがとうございます。今日見てみます。
メモ：flag は「旗を立てて注意をうながす」。"I want to flag that ..." は「～の点、気にしておいてください」。

## Hope that helps.（フレーズ）

意味：「お役に立てば」。説明や回答の最後に添えるひとこと。
例文：Here's the link to the runbook. Hope that helps!
和訳：手順書のリンクです。お役に立てば！
メモ：質問への回答の締めくくりの定番。runbook は運用や障害対応の手順書。

## FWIW（略語）

意味：For What It's Worth の略。「参考になるか分からないけど」。
例文：FWIW, we had the same error last year. It was DNS.
和訳：参考までに、去年も同じエラーが出ました。DNSが原因でした。
メモ：控えめに情報を差し出すときの前置き。IMO と同じく、文の頭に置くことが多い。

## Sorry to bother you, but ...（フレーズ）

意味：「お忙しいところすみませんが」。忙しそうな人に話しかけるときの前置き。
例文：Sorry to bother you, but do you know who owns this service?
和訳：お忙しいところすみませんが、このサービスの担当が誰かご存じですか？
メモ：何度も使うと卑屈に聞こえるので、普段は "Hi, quick question:" でも十分。

## loop in（フレーズ）

意味：（人を）話に加える。巻き込んで情報を共有する。
例文：Let me loop in Mika from the security team.
和訳：セキュリティチームのミカさんにも入ってもらいますね。
メモ："loop someone in" の形で使う。話に入っていない状態は out of the loop。

## I can pick this up.（フレーズ）

意味：「これ、私がやります」。タスクを引き受けるときの言い方。
例文：Nobody's on this yet? I can pick this up.
和訳：まだ誰も担当していませんか？これ、私がやります。
メモ：pick up は「拾い上げる」。若手が積極性を見せるのに使いやすいひとこと。

# 第8章 フレーズ：会議

## Can you see my screen?（フレーズ）

意味：「画面、見えていますか？」。画面共有を始めたときの確認。
例文：Can you see my screen? I'm on the Grafana dashboard.
和訳：画面見えていますか？今Grafanaのダッシュボードを開いています。
メモ：画面を共有するのは share my screen。

## You're on mute.（フレーズ）

意味：「ミュートになっていますよ」。
例文：Sorry, you're on mute. Could you say that again?
和訳：すみません、ミュートになっています。もう一度言ってもらえますか？
メモ：自分がミュートのまま話していたら、"Sorry, I was on mute." と言えばよい。

## Just to clarify, ...（フレーズ）

意味：「確認ですが、…」。認識がずれていないか確かめる前置き。
例文：Just to clarify, are we dropping support for iOS 15?
和訳：確認ですが、iOS 15のサポートはやめるということですか？
メモ：聞き返すのは失礼ではない。あいまいなまま進めるほうが問題になる。

## Correct me if I'm wrong, but ...（フレーズ）

意味：「間違っていたら訂正してほしいのですが」。自信がないことを言うときの前置き。
例文：Correct me if I'm wrong, but isn't this API deprecated?
和訳：間違っていたらすみませんが、このAPIって非推奨じゃなかったですか？
メモ：先輩の発言に疑問を出すときにも、角を立てずに言える。

## Does that make sense?（フレーズ）

意味：「伝わりましたか？」「ここまで大丈夫ですか？」。
例文：So we retry three times, then alert. Does that make sense?
和訳：つまり3回リトライして、それでもダメならアラートです。ここまで大丈夫ですか？
メモ：説明する側がよく使う。"That makes sense." と返せば「なるほど、分かりました」。

## Let's take this offline.（フレーズ）

意味：「これは会議のあとで別に話しましょう」。
例文：This is getting into details. Let's take this offline.
和訳：細かい話になってきたので、これはあとで別に話しましょう。
メモ：offline は「ネットにつながっていない」ではなく「この会議の外で」の意味。一部の人にしか関係ない話を切り上げるときに使う。

## Let's circle back to this.（フレーズ）

意味：「この件は、あとでまた話しましょう」。
例文：We're out of time. Let's circle back to this on Monday.
和訳：時間切れなので、この件は月曜にまた話しましょう。
メモ：いったん保留にして、あとで戻ってくるという意味。

## on the same page（フレーズ）

意味：同じ認識を持っている。話がかみ合っている。
例文：Before we start, let's make sure we're on the same page.
和訳：始める前に、認識がそろっているか確認しましょう。
メモ：「同じページを見ている」という比喩。"Are we on the same page?" は「認識は合っていますか？」。

## out of the loop（フレーズ）

意味：情報が回ってきていない。蚊帳の外。
例文：Sorry, I was out of the loop. When did we change the plan?
和訳：すみません、把握していませんでした。いつ計画が変わったんですか？
メモ：自分が知らなかったときは、素直にこう言えばよい。人を話に加えるのは loop in。

## touch base（フレーズ）

意味：軽く連絡を取り合う。状況を確認し合う。
例文：Let's touch base on Thursday to see how the migration is going.
和訳：木曜にちょっと連絡を取って、移行の状況を確認しましょう。
メモ：野球の「ベースにタッチする」が由来。会議というほどではない、軽い確認に使う。

## Let's wrap up.（フレーズ）

意味：「そろそろまとめましょう」。会議を締めくくるときの言い方。
例文：We have five minutes left. Let's wrap up and review action items.
和訳：残り5分なので、まとめてアクションアイテムを確認しましょう。
メモ：wrap は「包む」。作業について "I'm wrapping up the PR." と言えば「PRの仕上げ中です」。

## Off the top of my head, ...（フレーズ）

意味：「ぱっと思いつく限りでは」。正確に調べていないことを示す前置き。
例文：Off the top of my head, I think the limit is 1,000 requests.
和訳：ぱっと思いつく限りでは、上限は1,000リクエストだったと思います。
メモ：正確さは保証しない、という予防線。あとで確認して、違っていたら訂正すればよい。

## It depends.（フレーズ）

意味：「場合によります」。
例文：It depends. How much traffic do we expect?
和訳：場合によりますね。どれくらいのアクセスを見込んでいますか？
メモ：エンジニアの定番の答え。言いっぱなしにせず、何によるのかを続けて言うと議論が進む。

## for now（フレーズ）

意味：「とりあえず今は」「当面は」。
例文：Let's hardcode it for now and move it to config later.
和訳：とりあえず今はハードコードして、あとで設定ファイルに移しましょう。
メモ：一時的な対応であることを示す。for now のまま放っておくと、技術的負債になる。

# 第9章 フレーズ：障害対応・進捗報告

## Looking into it.（フレーズ）

意味：「調べています」「確認中です」。
例文：Looking into it. Will update here in 10 minutes.
和訳：確認中です。10分後にここで状況を共有します。
メモ：look into は「調べる」。障害の第一報への返事として、自分が対応していることをまず示すのに使う。

## We're seeing ...（フレーズ）

意味：「～が起きています」。障害や現象を報告するときの書き出し。
例文：We're seeing elevated 500 errors on the checkout API.
和訳：購入手続きのAPIで、500エラーが増えています。
メモ："There is ..." より、「今まさに観測している」というニュアンスが伝わる。elevated は「（いつもより）高い」。

## narrow down（フレーズ）

意味：（原因や範囲を）絞り込む。
例文：I narrowed it down to one commit from last Tuesday.
和訳：原因を、先週火曜の1つのコミットまで絞り込みました。
メモ：調査の進捗報告でよく使う。"narrow it down" のように、it を間に入れる形が多い。

## I'm blocked on ...（フレーズ）

意味：「～のせいで作業が止まっています」。
例文：I'm blocked on the API key. Who can create one for me?
和訳：APIキーがなくて作業が止まっています。誰か発行してもらえますか？
メモ：朝会でブロッカーを報告するときの定番。何が必要かを一緒に言うと、解決が早い。

## by EOD（フレーズ）

意味：End Of Day の略。「今日中に」「今日の業務終了までに」。
例文：I'll have the PR ready by EOD.
和訳：今日中にPRを出せるようにします。
メモ：時差のあるチームでは誰の終業時刻かがずれるので、タイムゾーンも書くと確実。週末までなら EOW。

## heads down（フレーズ）

意味：（作業に）集中している。話しかけないでほしい状態。
例文：I'm heads down on the release today, so replies may be slow.
和訳：今日はリリース作業に集中しているので、返信が遅れるかもしれません。
メモ：heads-up（事前の知らせ）とはまったく違う意味なので注意。

## ramp up（フレーズ）

意味：（新しい仕事やプロジェクトに）慣れて、立ち上がっていく。
例文：I'm still ramping up on the payment system.
和訳：まだ決済システムを把握している途中です。
メモ：新しく入ったばかりのときに使える。"ramp up on ..." で「～をキャッチアップ中」。

## back to normal（フレーズ）

意味：「正常に戻った」。障害の復旧を伝える言い方。
例文：Error rates are back to normal. We'll keep monitoring for an hour.
和訳：エラー率は正常に戻りました。1時間ほど監視を続けます。
メモ：復旧した直後は、再発しないかしばらく監視を続けるのが一般的。

## Kudos to ...（フレーズ）

意味：「～さん、お見事」「～さんのおかげです」。仲間をたたえる言い方。
例文：Kudos to Ryo for catching this before it hit production.
和訳：本番に出る前に見つけてくれたリョウさん、お見事です。
メモ：Slackの公開チャンネルでよく使われる。障害対応やリリースのあとに言うと、チームの雰囲気がよくなる。

## Let me get back to you.（フレーズ）

意味：「確認して、あとで返事します」。
例文：Good question. Let me get back to you after I check the logs.
和訳：いい質問ですね。ログを確認してから折り返し返事します。
メモ：その場で答えられないときの定番。言ったら、必ずあとで返事をすること。
