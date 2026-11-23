# 第2章 設計・実装・テスト

## bug（名詞）

意味：プログラムの不具合。
例文：I found a bug: the total is wrong when the cart is empty.
和訳：バグを見つけました。カートが空のとき、合計がおかしいです。
メモ：「バグを入れてしまった」は introduce a bug。直すのは fix a bug。

## fix（動詞・名詞）

意味：直すこと。また、その修正。
例文：The fix is in staging. Can you verify it there?
和訳：修正はステージングに入っています。そこで確認してもらえますか？
メモ：コミットメッセージやPRのタイトルは "Fix ..." で始めるのが定番。根本的ではない一時しのぎの修正は quick fix と呼ぶ。

## feature（名詞）

意味：アプリの機能。特に、新しく追加する機能のこと。
例文：The export feature is done, but it needs more tests.
和訳：エクスポート機能はできましたが、テストがもっと必要です。
メモ：機能追加用のブランチは feature branch と呼ぶ。"It's not a bug, it's a feature."（バグじゃなくて仕様です）は定番のジョーク。

## requirement（名詞）

意味：要件。システムが満たすべき条件。
例文：One requirement is that the page loads in under two seconds.
和訳：要件のひとつは、ページが2秒以内に表示されることです。
メモ：要件は「何を満たすか」、仕様（spec）は「どう作るか」。複数形の requirements で使うことが多い。

## spec（名詞）

意味：仕様。specification の略。
例文：The spec doesn't say what happens if payment fails.
和訳：決済が失敗したときにどうなるか、仕様に書いてありません。
メモ：「仕様どおりの動き」は expected behavior や works as designed と言う。テストファイルの名前（user.spec.ts など）にも使われる。

## design doc（名詞）

意味：実装の前に、設計の方針とその理由をまとめた文書。
例文：Please write a short design doc before starting the migration.
和訳：移行作業を始める前に、簡単な設計ドキュメントを書いてください。
メモ：「なぜこの方法を選んだか」を残すのが目的。RFC と呼ぶ会社もある。

## architecture（名詞）

意味：システム全体の構成。どの部品がどうつながっているか。
例文：Can you draw the architecture so new members understand the data flow?
和訳：新しいメンバーがデータの流れを理解できるよう、構成図を描いてもらえますか？
メモ：図にしたものは architecture diagram。発音は「アーキテクチャ」。

## implement（動詞）

意味：設計や仕様を、コードとして実際に作ること。
例文：I'll implement the API first and do the UI tomorrow.
和訳：先にAPIを実装して、UIは明日やります。
メモ：名詞は implementation（実装）。会話では build も近い意味でよく使う。

## interface（名詞）

意味：部品同士の接点。外から見たときの使い方の取り決め。
例文：If we keep the interface the same, the callers don't need changes.
和訳：インターフェースを変えなければ、呼び出し側は修正不要です。
メモ：画面のことは UI（user interface）と言う。言語によっては interface という構文があるので、文脈で判断する。

## abstraction（名詞）

意味：細かい処理を隠して、使う側からはシンプルに見えるようにする仕組み。抽象化。
例文：This abstraction is overkill. We only have one database.
和訳：この抽象化はやりすぎです。データベースは1つしかありません。
メモ：必要以上に抽象化することを over-engineering と言う。

## module（名詞）

意味：機能ごとに分けたコードのまとまり。
例文：Move the date helpers into a separate module.
和訳：日付まわりのヘルパーを、別のモジュールに移してください。
メモ：package や library との境目は言語によってあいまい。会話では「コードのまとまり」くらいの意味で使われる。

## library（名詞）

意味：再利用できる部品として配布されているコード。
例文：Is there a library for this, or do we write it ourselves?
和訳：これ用のライブラリはありますか？それとも自分たちで書きますか？
メモ：略して lib。こちらから呼び出して使うのが library、決まった枠組みに沿って書くのが framework。

## framework（名詞）

意味：アプリを作るための枠組み。決まった書き方に沿ってコードを書く。
例文：We're moving to a new frontend framework next quarter.
和訳：来期から、新しいフロントエンドフレームワークに移行します。
メモ：Rails や Django などが代表例。React を library と呼ぶか framework と呼ぶかは、よく議論になる。

## dependency（名詞）

意味：プロジェクトが使っている外部ライブラリ。また、タスク同士の「あれが終わらないと進めない」関係。
例文：Dependabot opened a PR to update three dependencies.
和訳：Dependabotが、依存ライブラリを3つ更新するPRを出しています。
メモ：会話では deps と略す。タスク管理では "This task has a dependency on the API team."（APIチームの作業待ちです）のように使う。

## API（名詞）

意味：プログラム同士がやりとりするための窓口や取り決め。
例文：The API returns a 500 when the user ID is missing.
和訳：ユーザーIDがないと、APIが500エラーを返します。
メモ：A・P・Iと1文字ずつ読む。Web APIだけでなく、ライブラリが用意している関数群も API と呼ぶ。

## endpoint（名詞）

意味：APIの個々のURL。/users や /orders など。
例文：We need a new endpoint to fetch order history.
和訳：注文履歴を取るための、新しいエンドポイントが必要です。
メモ：HTTPメソッドとセットで "the GET /users endpoint" のように言う。

## payload（名詞）

意味：リクエストやレスポンスで送られるデータ本体。
例文：The payload is too large. Can we paginate the response?
和訳：ペイロードが大きすぎます。レスポンスをページ分割できませんか？
メモ：request body とほぼ同じ意味で使われる。Webhookで届くデータも payload と呼ぶ。

## schema（名詞）

意味：データの構造の定義。データベースのテーブル定義や、JSONの形など。
例文：The schema change needs a migration before we deploy.
和訳：スキーマの変更があるので、デプロイ前にマイグレーションが必要です。
メモ：発音は「スキーマ」。GraphQLやAPIの型定義も schema と呼ぶ。

## query（名詞）

意味：データベースへの問い合わせ。SQL文のこと。
例文：This query is slow because there's no index on user_id.
和訳：user_idにインデックスがないので、このクエリが遅いです。
メモ：URLの ?page=2 の部分は query string や query parameter と呼ぶ。

## null（名詞）

意味：値が「ない」ことを表す特別な値。
例文：The app crashes when the address field is null.
和訳：住所の項目がnullのとき、アプリが落ちます。
メモ：英語の発音は「ナル」。null かどうかを確かめる処理は null check。

## exception（名詞）

意味：プログラムの実行中に起きた、想定外のエラー。例外。
例文：We're catching the exception but not logging it.
和訳：例外をキャッチはしていますが、ログに出していません。
メモ：例外を発生させるのは throw / raise、受け止めるのは catch。"with one exception" のように、普通の「例外」の意味でも使う。

## throw（動詞）

意味：例外を発生させること。
例文：This function throws if the token is expired.
和訳：この関数は、トークンの期限が切れていると例外を投げます。
メモ：Pythonでは raise を使う。"throws an error" のように error を目的語にすることも多い。

## validate（動詞）

意味：入力値が正しい形式や範囲かをチェックすること。
例文：We should validate the email on the server, not just the client.
和訳：メールアドレスは、クライアントだけでなくサーバー側でも検証すべきです。
メモ：名詞は validation。動作の確認には verify や test を使い、validate は主にデータのチェックに使う。

## parse（動詞）

意味：文字列やデータを読み取って、扱える形に変換すること。
例文：It fails to parse dates in the "2024/01/31" format.
和訳：「2024/01/31」形式の日付をパースできずに失敗します。
メモ：処理するプログラムは parser。"parse error" は、形式がおかしくて読み取れないエラー。

## config（名詞）

意味：設定。configuration の略で、現場ではほぼ略した形で言う。
例文：The bug was just a wrong value in the config file.
和訳：バグの原因は、設定ファイルの値が間違っていただけでした。
メモ：settings はアプリ画面の「設定」を指すことが多い。config は設定ファイルや環境変数など、開発者側の設定を指すことが多い。

## hardcode（動詞）

意味：設定にすべき値を、コードに直接書き込むこと。
例文：Don't hardcode the API key. Read it from an environment variable.
和訳：APIキーをハードコードしないでください。環境変数から読み込んでください。
メモ：ほぼ悪い意味で使う。受け身で "It's hardcoded." と言うことが多い。

## boilerplate（名詞）

意味：毎回同じように書く、決まりきった定型のコード。
例文：The generator creates most of the boilerplate for a new service.
和訳：新しいサービスの定型コードは、ジェネレーターがほとんど作ってくれます。
メモ：「中身が少なくて、書くのが面倒なコード」というニュアンスで使われることもある。

## refactor（動詞）

意味：動作は変えずに、コードの構造を読みやすく整理すること。
例文：Let's refactor this function after the release, not now.
和訳：この関数のリファクタは、今ではなくリリース後にやりましょう。
メモ：名詞は refactoring で、会話では "a refactor" とも言う。機能追加とは混ぜず、別のPRにするよう言われることが多い。

## legacy（形容詞・名詞）

意味：古くて今の方針に合っていないが、まだ動いているシステムやコード。
例文：The legacy billing system has no tests, so be careful.
和訳：古い課金システムにはテストがないので、注意してください。
メモ：元の意味は「遺産」。悪口というより、「触るのが怖い」というニュアンスで使われる。

## tech debt（名詞）

意味：技術的負債。急いで作った結果、あとで直す必要がある部分。
例文：We'll ship it now and track the tech debt in a ticket.
和訳：今はこれでリリースして、技術的負債はチケットで管理します。
メモ：technical debt の略。放っておくと「利子」がふくらむ、という比喩で語られる。

## dead code（名詞）

意味：どこからも呼ばれず、実行されることのないコード。
例文：This function is dead code. Nothing calls it anymore.
和訳：この関数はデッドコードです。もうどこからも呼ばれていません。
メモ：見つけたら消すのが基本。消すPRには "Remove dead code" のようなタイトルを付ける。

## duplicate（動詞・形容詞・名詞）

意味：重複している（させる）こと。コピーされた同じ内容。
例文：This logic is duplicated in three places. Can we extract it?
和訳：このロジックが3か所で重複しています。切り出せませんか？
メモ：略して dup や dupe。issue で "Closing as duplicate of #123." と書かれていたら、「#123と同じ内容なので閉じます」の意味。

## deprecate（動詞）

意味：「もう使わないでください。いずれ削除します」と、非推奨にすること。
例文：This API is deprecated. Please use v2 instead.
和訳：このAPIは非推奨です。代わりにv2を使ってください。
メモ：ほとんど "be deprecated" の形で使う。deprecated の段階ではまだ動く。完全に消えたら removed。

## backward compatible（形容詞）

意味：古いバージョンを使っている側が、変更後もそのまま動くこと。後方互換。
例文：Is this change backward compatible with the old mobile app?
和訳：この変更は、古いモバイルアプリとの後方互換を保てていますか？
メモ：backwards compatible とも書く。名詞は backward compatibility。

## breaking change（名詞）

意味：互換性を壊す変更。使う側にも修正が必要になる変更。
例文：Renaming this field is a breaking change. We need a new version.
和訳：このフィールド名の変更は破壊的変更です。新しいバージョンが必要です。
メモ：ライブラリでは、breaking change があるとメジャーバージョンを上げる（1.x → 2.0）のが一般的。

## edge case（名詞）

意味：入力が空、0件、極端に大きい値など、まれにしか起きない境界の条件。
例文：Did you test the edge case where the list is empty?
和訳：リストが空になるケースはテストしましたか？
メモ：レビューでよく出る言葉。corner case もほぼ同じ意味で使われる。

## side effect（名詞）

意味：関数が、戻り値以外に外の状態を変えてしまうこと。副作用。
例文：This getter has a side effect. It writes to the database.
和訳：このゲッターには副作用があります。データベースに書き込んでいます。
メモ：日常英語では薬の「副作用」。コードでも「思わぬ影響」という悪い意味で使われることが多い。

## idempotent（形容詞）

意味：同じ処理を何回実行しても、結果が1回目と同じになる性質。冪等（べきとう）。
例文：Make the webhook handler idempotent. We may get the same event twice.
和訳：同じイベントが2回届くことがあるので、Webhookの処理は冪等にしてください。
メモ：発音は「アイデムポウテント」。リトライしても安全な処理を作るときの大事な考え方。

## race condition（名詞）

意味：複数の処理が同時に走ったとき、順番によって結果が変わってしまう不具合。
例文：It's a race condition. Two requests update the same row.
和訳：競合状態です。2つのリクエストが同じ行を更新しています。
メモ：再現しにくいバグの代表。race は「競争」の意味。

## memory leak（名詞）

意味：使い終わったメモリが解放されず、少しずつ増え続ける不具合。
例文：Memory usage keeps growing. I think we have a memory leak.
和訳：メモリ使用量が増え続けています。メモリリークがありそうです。
メモ：「時間がたつと落ちる」障害の原因になりやすい。動詞の leak は「漏れる」。

## performance（名詞）

意味：処理の速さや効率。性能。
例文：Performance dropped after we added the new filter.
和訳：新しいフィルターを追加してから、性能が落ちました。
メモ：「パフォーマンス改善」は performance improvement。人事評価の意味でも使うので注意。

## bottleneck（名詞）

意味：全体の処理を遅くしている、一番の原因箇所。
例文：The bottleneck is the image resize, not the database.
和訳：ボトルネックはデータベースではなく、画像のリサイズです。
メモ：仕事の流れについても "Reviews are the bottleneck." のように使う。

## cache（名詞・動詞）

意味：一度取得したデータを一時的に保存して、次から速く返す仕組み。
例文：Clear your cache. You're probably seeing the old version.
和訳：キャッシュを消してください。たぶん古いバージョンを見ています。
メモ：発音は cash と同じ「キャッシュ」。キャッシュを消すのは clear、システム側で無効にするのは invalidate。

## async（形容詞）

意味：asynchronous の略。処理の完了を待たずに次に進むこと。非同期。
例文：Make the email sending async so the request doesn't time out.
和訳：リクエストがタイムアウトしないよう、メール送信は非同期にしてください。
メモ：仕事の進め方にも使い、"Let's discuss async." は「会議ではなく、Slackなどで各自の都合のよいときにやりとりしよう」という意味。

## scalable（形容詞）

意味：利用者やデータが増えても、作りを大きく変えずに対応できること。
例文：Polling every second isn't scalable. Let's use webhooks.
和訳：毎秒ポーリングするやり方はスケールしません。Webhookにしましょう。
メモ：名詞は scalability。"It doesn't scale." という言い方もよく使う。

## trade-off（名詞）

意味：何かを得るために、別の何かをあきらめること。
例文：It's a trade-off between speed and accuracy.
和訳：速さと正確さのトレードオフです。
メモ：tradeoff と1語でも書く。設計の議論で「どちらにも長所と短所がある」と言いたいときの定番。

## unit test（名詞）

意味：関数やクラスなど、小さな単位ごとに動作を確かめるテスト。
例文：Please add unit tests for the new validation logic.
和訳：新しいバリデーション処理に、ユニットテストを追加してください。
メモ：単体テストとも訳す。レビューで "Tests?" とだけコメントされたら、「テストはどこ？」という意味。

## integration test（名詞）

意味：複数の部品をつないだ状態で、正しく連携するかを確かめるテスト。
例文：Unit tests pass, but the integration test fails against the real DB.
和訳：ユニットテストは通りますが、本物のDBにつなぐ結合テストが落ちます。
メモ：結合テストとも訳す。画面操作まで含めた全体のテストは E2E（end-to-end）テストと呼ぶ。

## mock（名詞・動詞）

意味：テストで、本物の代わりをする偽物の部品。
例文：Mock the payment API so tests don't hit the real service.
和訳：テストで本物のサービスを叩かないよう、決済APIはモックにしてください。
メモ：似た言葉に stub や fake がある。現場では区別せずに mock と呼ぶことも多い。

## coverage（名詞）

意味：テストがコードのどれだけを実行しているかの割合。
例文：Coverage dropped to 70% with this PR. Can you add tests?
和訳：このPRでカバレッジが70%に下がりました。テストを追加できますか？
メモ：正式には test coverage や code coverage。数字だけを追いかけても意味がない、という議論もよくある。

## flaky（形容詞）

意味：コードを変えていないのに、通ったり落ちたりして結果が安定しない。主にテストに使う。
例文：CI failed again, but I think it's just a flaky test.
和訳：CIがまた落ちましたが、たぶん不安定なテストのせいだと思います。
メモ：再実行すると通ることが多い。ただし放っておくと、本当の失敗を見逃す原因になる。

## regression（名詞）

意味：前は動いていた機能が、新しい変更のせいで壊れること。日本の現場でいう「デグレ」。
例文：This looks like a regression from yesterday's deploy.
和訳：これは昨日のデプロイで起きたデグレっぽいですね。
メモ：「デグレ」は和製の言い方。英語で degradation と言うと「性能が落ちること」の意味に取られやすいので、壊れた場合は regression を使う。再発を防ぐテストは regression test。

## debug（動詞）

意味：不具合の原因を探して直すこと。
例文：I spent all morning debugging a timezone issue.
和訳：午前中ずっと、タイムゾーンの問題をデバッグしていました。
メモ：そのためのツールは debugger。printで値を出して調べるやり方は print debugging と呼ぶ。

## breakpoint（名詞）

意味：デバッグのときに、プログラムを一時停止させる場所。
例文：Set a breakpoint here and check what the user object looks like.
和訳：ここにブレークポイントを置いて、userオブジェクトの中身を見てください。
メモ：「ブレークポイントを置く」は set a breakpoint や add a breakpoint。

## stack trace（名詞）

意味：エラーが起きたとき、どの関数を通ってきたかを表示したもの。
例文：Can you paste the full stack trace? The first line isn't enough.
和訳：スタックトレースを全部貼ってもらえますか？最初の1行だけでは分かりません。
メモ：質問するときに貼ると話が早い。Slackではコードブロックで囲んで貼るのがマナー。

## sanity check（名詞）

意味：明らかなおかしさがないかの、ざっくりとした確認。
例文：Can you do a quick sanity check before I deploy?
和訳：デプロイ前に、ざっと確認してもらえますか？
メモ：本格的なレビューやテストではなく、「最低限の確認」の意味。sanity は「正気」。

## hacky（形容詞）

意味：その場しのぎで、きれいではないやり方。
例文：It's a bit hacky, but it unblocks the release.
和訳：ちょっと強引なやり方ですが、これでリリースを進められます。
メモ：自分のコードについて、謙遜して使うことも多い。名詞の hack は「応急処置」。
