# 第5章 会議・Slack・チームの仕事

## issue（名詞）

意味：課題、不具合、タスクのチケット。また、単に「問題」。
例文：I created an issue for this. Let's discuss it there.
和訳：これについてissueを立てたので、そちらで議論しましょう。
メモ：GitHubでは issue、Jiraでは ticket と呼ぶことが多い。"No issues." は「問題なし」。

## blocker（名詞）

意味：作業を止めている問題。それが解決しないと、先に進めないもの。
例文：My only blocker is access to the staging DB.
和訳：唯一のブロッカーは、ステージングDBへのアクセス権がないことです。
メモ：朝会で "Any blockers?" と聞かれる。形容詞の blocking は、レビューで「マージを止めるほどの」という意味で使う。

## backlog（名詞）

意味：まだ手を付けていないタスクの一覧。
例文：It's not urgent. Let's put it in the backlog.
和訳：急ぎではないので、バックログに入れておきましょう。
メモ：「やらない」とは言わずにバックログに入れる、というやんわりした断り方としても使われる。

## estimate（名詞・動詞）

意味：作業にかかる時間や工数の見積もり。
例文：My rough estimate is three days, including tests.
和訳：テスト込みで、ざっくり3日の見積もりです。
メモ：ざっくりした見積もりは rough estimate や ballpark。名詞の発音は「エスティメット」、動詞は「エスティメイト」。

## scope（名詞）

意味：作業や議論の対象範囲。
例文：Mobile support is out of scope for this release.
和訳：モバイル対応は、今回のリリースの対象外です。
メモ：「範囲外」は out of scope。作業範囲がどんどん広がっていくことを scope creep と呼ぶ。

## ETA（名詞）

意味：Estimated Time of Arrival の略。作業が終わる見込みの時刻。
例文：What's the ETA on the fix? Support is asking.
和訳：修正の完了見込みはいつですか？サポートチームから聞かれています。
メモ：E・T・Aと読む。もとは「到着予定時刻」で、現場では「いつ終わりそう？」の意味で使う。

## heads-up（名詞）

意味：前もって知らせておくこと。事前の一報。
例文：Just a heads-up: I'm restarting the staging server at 3.
和訳：先にお知らせです。3時にステージングサーバーを再起動します。
メモ："Thanks for the heads-up." は「知らせてくれてありがとう」。heads down（作業に集中している）と混同しないこと。

## sync（名詞・動詞）

意味：状況をすり合わせるための短い打ち合わせ。
例文：Can we do a quick sync after lunch about the API changes?
和訳：APIの変更について、昼のあとに少し打ち合わせできますか？
メモ：synchronize の略。"Let's sync up." も同じ意味。ファイルやデータの「同期」の意味でも使う。

## stakeholder（名詞）

意味：そのプロジェクトに関わる人や、影響を受ける人たち。
例文：We need sign-off from all stakeholders before changing the pricing page.
和訳：料金ページを変える前に、関係者全員の承認が必要です。
メモ：エンジニア以外（営業、法務、経営など）を指すことが多い。

## standup（名詞）

意味：毎日短い時間で行う、進捗共有の朝会。
例文：Let's discuss it after standup so we don't hold everyone up.
和訳：みんなを待たせないよう、それは朝会のあとで話しましょう。
メモ：daily standup や daily scrum とも言う。昨日やったこと・今日やること・ブロッカーを話すのが定番。

## retro（名詞）

意味：retrospective の略。スプリントやプロジェクトの振り返り会。
例文：Let's bring up the slow review process in the retro.
和訳：レビューが遅い件は、振り返り会で話しましょう。
メモ：うまくいったことと改善したいことを話し合う。障害の振り返りは postmortem と呼ぶことが多い。

## sprint（名詞）

意味：1〜2週間ほどの、区切られた開発期間。
例文：We can't fit this into the current sprint.
和訳：これは今のスプリントには入りきりません。
メモ：スクラムの用語。始めに sprint planning、終わりに retro を行う。

## story point（名詞）

意味：タスクの大きさや難しさを、相対的に表す数字。
例文：I'd give this five story points. The API part is tricky.
和訳：これは5ポイントだと思います。APIの部分が難しいです。
メモ：時間ではなく相対的な大きさを表す。1、2、3、5、8 のような数列を使うことが多い。

## assign（動詞）

意味：タスクやPRを、担当者に割り当てること。
例文：I assigned the bug to myself. I'll look at it today.
和訳：そのバグは自分にアサインしました。今日見ます。
メモ：担当者は assignee。"Who's assigned to this?" は「これの担当は誰？」。

## priority（名詞）

意味：優先順位。どの仕事を先にやるか。
例文：The payment bug is top priority. Everything else can wait.
和訳：決済のバグが最優先です。ほかは後回しで大丈夫です。
メモ：P0〜P3 や high / medium / low で表すことが多い。動詞は prioritize、優先度を下げるのは deprioritize。

## deadline（名詞）

意味：締め切り。
例文：The deadline is tight. Can we cut the export feature?
和訳：締め切りが厳しいです。エクスポート機能を削れませんか？
メモ：厳しい締め切りは tight、絶対にずらせない締め切りは hard deadline。延ばすのは extend the deadline。

## milestone（名詞）

意味：プロジェクトの途中にある、大きな区切りの目標地点。
例文：Our next milestone is the beta launch at the end of March.
和訳：次のマイルストーンは、3月末のベータ版公開です。
メモ：GitHubには、issue を milestone ごとにまとめる機能がある。

## roadmap（名詞）

意味：この先、何をいつ作るかという中長期の計画。
例文：Is offline mode on the roadmap for this year?
和訳：オフラインモードは、今年のロードマップに入っていますか？
メモ：「予定に入っている」は on the roadmap。確定した約束ではないことも多い。

## MVP（名詞）

意味：Minimum Viable Product の略。最低限の機能だけを持つ、最初に出すバージョン。
例文：For the MVP, we only need email login.
和訳：MVPでは、メールでのログインだけあれば十分です。
メモ：スポーツの「最優秀選手（Most Valuable Player）」と同じ略なので、文脈で判断する。

## kickoff（名詞）

意味：プロジェクトを始めるときの、最初の顔合わせや説明の会議。
例文：The kickoff is Monday. Please read the design doc before then.
和訳：キックオフは月曜です。それまでに設計ドキュメントを読んでおいてください。
メモ：動詞は kick off（2語）で「始める」。"I kicked off the build." のようにも使う。

## agenda（名詞）

意味：会議で話す議題の一覧。
例文：I added two items to the agenda for tomorrow's meeting.
和訳：明日の会議の議題に、2つ追加しました。
メモ：「スケジュール」ではなく「議題」の意味。"What's on the agenda?" は「今日は何を話す？」。

## action item（名詞）

意味：会議で決まった、誰かがやるべき具体的なタスク。
例文：Action item for me: update the docs by Friday.
和訳：私のアクションアイテムは、金曜までにドキュメントを更新することです。
メモ：会議の最後に、担当者と期限をセットで確認する。

## takeaway（名詞）

意味：会議や話から得られた要点。持ち帰るべき学び。
例文：The main takeaway is that we need better alerts.
和訳：一番の学びは、アラートをもっと改善すべきだということです。
メモ：日常英語では「持ち帰りの食べ物」の意味もある（主にイギリス英語）。

## recap（名詞・動詞）

意味：話の要点を、短くまとめ直すこと。
例文：Quick recap for those who joined late: we're delaying the launch.
和訳：遅れて入った人向けにまとめると、公開を延期することになりました。
メモ：会議の最後や、会議のあとのSlackで "Recap:" と書いて投稿することが多い。

## 1:1（名詞）

意味：one-on-one。上司やメンターとの、1対1の定期的な面談。
例文：I'll bring up my career goals in my 1:1 with my manager.
和訳：上司との1on1で、キャリアの目標について話すつもりです。
メモ：「ワンオンワン」と読む。1on1 は日本でよく見る書き方で、英語では 1:1 や 1-on-1 が多い。

## OOO（略語）

意味：Out Of Office の略。休暇などで不在。
例文：I'll be OOO next Monday. Ping Sara if anything breaks.
和訳：来週の月曜は不在です。何か壊れたらサラさんに連絡してください。
メモ：Slackのステータスやカレンダーによく書く。O・O・Oと読む。

## PTO（略語）

意味：Paid Time Off の略。有給休暇。
例文：I'm taking PTO from the 20th to the 24th.
和訳：20日から24日まで有給を取ります。
メモ：主にアメリカの会社で使う。体調不良での休みは sick day や sick leave。

## FYI（略語）

意味：For Your Information の略。参考までに。
例文：FYI, the staging DB will be reset tonight.
和訳：参考までに、ステージングのDBは今夜リセットされます。
メモ：「返事はいらないけど、知っておいて」という合図。メールの件名の頭に付けることもある。

## ASAP（略語）

意味：As Soon As Possible の略。できるだけ早く。
例文：Can you review this ASAP? It's blocking the hotfix.
和訳：これ、なるべく早くレビューしてもらえますか？ホットフィックスが止まっています。
メモ：強い言い方なので、多用すると急かしている印象になる。急ぎでなければ "when you get a chance"（手が空いたら）を使う。

## TL;DR（略語）

意味：Too Long; Didn't Read の略。長文の冒頭や末尾に付ける「要約」。
例文：TL;DR: the bug is fixed, but we need to backfill the data.
和訳：要約すると、バグは直りましたが、データの補完が必要です。
メモ：長いSlackの投稿の先頭に付けると、読む人に親切。backfill は「過去のデータを後から埋める」。

## IMO（略語）

意味：In My Opinion の略。私の意見では。
例文：IMO we should ship without the export feature.
和訳：個人的には、エクスポート機能なしでリリースすべきだと思います。
メモ：意見をやわらかく伝える前置き。より控えめな IMHO（In My Humble Opinion）もある。

## AFAIK（略語）

意味：As Far As I Know の略。私の知る限りでは。
例文：AFAIK nobody uses that endpoint anymore, but let me check the logs.
和訳：知る限りではもう誰もそのエンドポイントを使っていませんが、ログを確認します。
メモ：「確証はない」ことを示す前置き。断定を避けたいときに便利。

## thread（名詞）

意味：Slackなどで、1つの投稿にぶら下がる返信のまとまり。スレッド。
例文：Let's keep the discussion in this thread so the channel stays clean.
和訳：チャンネルが散らからないよう、議論はこのスレッドでやりましょう。
メモ：「スレッドで返信する」は reply in thread。GitHubのレビューコメントのまとまりも thread と呼ぶ。

## DM（名詞・動詞）

意味：Direct Message の略。個人あてのメッセージ。
例文：I'll DM you the details. It includes customer data.
和訳：詳細はDMで送ります。お客様のデータが含まれるので。
メモ：ほかの人の役にも立つ質問は、DMではなくチャンネルで聞くよう勧めるチームも多い。

## ping（動詞・名詞）

意味：Slackなどで、軽く声をかけること。連絡すること。
例文：Ping me when the deploy is done.
和訳：デプロイが終わったら声をかけてください。
メモ：もとはネットワークの疎通を確かめるコマンド。"Just pinging on this." は「この件、念のため再送です」。

## reach out（動詞）

意味：（相手に）連絡を取ること。
例文：Feel free to reach out if you have any questions.
和訳：質問があれば、気軽に連絡してください。
メモ：contact より柔らかい言い方で、ビジネスでよく使う。"reach out to the vendor" は「業者に問い合わせる」。

## cc（動詞）

意味：関係者に情報を共有すること。メールのCCから来ている。
例文：cc @yuki since this affects the mobile app.
和訳：モバイルアプリにも影響するので、ユキさんにも共有です。
メモ：Slackでは、投稿の最後に「cc @名前」と書いて関係者に通知を飛ばす使い方が多い。

## clarify（動詞）

意味：あいまいな点をはっきりさせること。
例文：Can you clarify what "done" means for this ticket?
和訳：このチケットでの「完了」の意味を、はっきりさせてもらえますか？
メモ：質問するときの丁寧な言い方として使える。名詞は clarification。

## confirm（動詞）

意味：事実や予定を確かめて、確定させること。
例文：Can you confirm the fix works on Android too?
和訳：その修正がAndroidでも動くか、確認してもらえますか？
メモ：自分で調べるのは check、相手に「確かだ」と言ってもらう・確定させるのが confirm。日本語の「確認」はこの両方を含むので注意。

## align（動詞）

意味：考えや方向性をそろえること。認識を合わせること。
例文：Let's align on the API design before anyone starts coding.
和訳：誰かがコードを書き始める前に、APIの設計について認識を合わせましょう。
メモ："We're aligned." は「認識が合っている」。"align with ..." は「～と足並みをそろえる」。

## bandwidth（名詞）

意味：（人の）手の空き具合。対応できる余力。
例文：I don't have the bandwidth for this until next sprint.
和訳：次のスプリントまでは、これに対応する余裕がありません。
メモ：もとは「通信帯域」。人について使うのは少しくだけた言い方。

## workload（名詞）

意味：抱えている仕事の量。
例文：My workload is heavy this week. Can someone else take the review?
和訳：今週は仕事が多いので、誰か代わりにレビューしてもらえますか？
メモ：多いのは heavy、少ないのは light。サーバーにかかる負荷の意味でも使う。

## context switch（名詞・動詞）

意味：作業を切り替えること。頭の切り替えにかかる手間を含めて言う。
例文：Too many meetings mean too much context switching.
和訳：会議が多すぎると、作業の切り替えが多くなりすぎます。
メモ：もとはOSの用語。集中をさまたげるものとして、否定的に使うことが多い。

## handoff（名詞）

意味：作業や担当を、別の人やチームに引き継ぐこと。
例文：I'll write handoff notes before I go on leave.
和訳：休みに入る前に、引き継ぎメモを書いておきます。
メモ：handover とも言う（イギリス英語寄り）。オンコール当番の交代も handoff。

## onboarding（名詞）

意味：新しく入った人が、仕事に慣れるまでの受け入れや立ち上げ。
例文：Your onboarding buddy will help you set up your dev environment.
和訳：オンボーディングの担当者が、開発環境の準備を手伝ってくれます。
メモ：サービスの新規ユーザー向けの案内画面も onboarding と呼ぶ。

## documentation（名詞）

意味：仕様書や手順書などの文書。会話ではほぼ「docs」と言う。
例文：The docs say the limit is 100, but it's actually 50.
和訳：ドキュメントには上限100とありますが、実際は50です。
メモ：数えられない名詞なので、a documentation とは言わない。"Check the docs." は「ドキュメントを見て」。

## feedback（名詞）

意味：意見や感想、改善点の指摘。
例文：Any feedback on the new onboarding flow is welcome.
和訳：新しいオンボーディングの流れについて、どんな意見でも歓迎です。
メモ：数えられない名詞なので、feedbacks とは言わない。1つの意見は a piece of feedback。

## concern（名詞）

意味：懸念。気になっている点。
例文：My main concern is that this adds another database call.
和訳：一番の懸念は、DBへの呼び出しがまた1つ増えることです。
メモ：反対意見を、角を立てずに伝える定番の言い方。"Any concerns?" は「何か気になる点はありますか？」。

## tentative（形容詞）

意味：仮の。まだ確定していない。
例文：The release date is tentative. We'll confirm it next week.
和訳：リリース日は仮です。来週確定させます。
メモ：カレンダーの招待に "Tentative"（仮承諾）と返すこともできる。

## reschedule（動詞）

意味：予定を変えて、別の日時にすること。
例文：Something came up. Can we reschedule our 1:1 to Thursday?
和訳：急用が入りました。1on1を木曜に変更できますか？
メモ：前倒しは move up、後ろ倒しは push back。"Something came up." は、理由をぼかすときの定番の言い方。

## overkill（名詞）

意味：やりすぎ。必要以上の対策や作り込み。
例文：Kubernetes is overkill for a simple internal tool.
和訳：簡単な社内ツールにKubernetesはやりすぎです。
メモ：設計の議論でよく使う。似た言い方に over-engineering がある。

## best practice（名詞）

意味：一般に「こうするのがよい」とされているやり方。
例文：It's best practice to never commit secrets to the repo.
和訳：秘密情報をリポジトリにコミットしないのは、基本のベストプラクティスです。
メモ：複数形の best practices で使うことも多い。理由の説明なしに振りかざすと、反発されることもある。

## nice-to-have（名詞）

意味：あればうれしいが、なくても困らないもの。
例文：Dark mode is a nice-to-have. Let's focus on the must-haves.
和訳：ダークモードは、あればうれしい程度のものです。必須の機能に集中しましょう。
メモ：反対は must-have（必須）。優先順位を決める会議でよく出てくる。

## deliverable（名詞）

意味：成果物。期限までに出すと約束したもの。
例文：The deliverable for this sprint is a working prototype.
和訳：このスプリントの成果物は、動くプロトタイプです。
メモ：多くの場合は複数形の deliverables で使う。資料、コード、デモなど、形は問わない。

## status（名詞）

意味：進捗状況。今どうなっているか。
例文：What's the status of the login bug?
和訳：ログインのバグの進捗はどうですか？
メモ：進捗の共有は status update。発音は「ステイタス」に近い。

## sign-off（名詞）

意味：正式な承認。「これでOK」というお墨付き。
例文：We have design sign-off, so we can start building.
和訳：デザインの承認が取れたので、作り始められます。
メモ：動詞は sign off（2語）。approve よりも、関係者からの正式な承認というニュアンスが強い。

## demo（名詞・動詞）

意味：実際に動かして見せること。デモ。
例文：I'll demo the new dashboard at the end of the sprint.
和訳：スプリントの最後に、新しいダッシュボードのデモをします。
メモ：動詞としてもよく使い、"Can you demo it?" は「実際に動かして見せてもらえる？」。

## walkthrough（名詞）

意味：手順やコードを、順を追って説明しながら見せること。
例文：Can you give me a quick walkthrough of the deploy process?
和訳：デプロイの手順を、ざっと順を追って説明してもらえますか？
メモ：動詞は walk through（2語）。"Let me walk you through it." は「順を追って説明しますね」。

## pair（動詞）

意味：2人で1つの画面を見ながら、一緒に開発すること。ペアプログラミング。
例文：Want to pair on this bug after lunch?
和訳：昼のあと、このバグを一緒にペアでやりませんか？
メモ：pair programming の意味で動詞として使う。"pair with ..." は「～とペアを組む」。

## tech lead（名詞）

意味：チームの技術的な判断に責任を持つエンジニア。
例文：Check with the tech lead before adding a new dependency.
和訳：新しい依存ライブラリを追加する前に、テックリードに確認してください。
メモ：略して TL。人の管理をする engineering manager（EM）とは役割が違うことが多い。

## PM（名詞）

意味：Product Manager の略。何を作るかを決める人。
例文：Let's ask the PM whether this edge case matters to users.
和訳：このケースがユーザーにとって重要か、PMに聞いてみましょう。
メモ：会社によっては Project Manager（進行管理の担当）の意味になる。どちらの PM かは確かめたほうがよい。

## QA（名詞）

意味：Quality Assurance の略。品質保証。テストを担当するチームや工程。
例文：QA found two more bugs in the checkout flow.
和訳：QAが、購入手続きの流れでさらに2つバグを見つけました。
メモ：Q・Aと読む。工程の意味で "It's in QA."（テスト中です）とも言う。

## use case（名詞）

意味：ユーザーがその機能を使う、具体的な場面や目的。
例文：What's the use case? Who actually needs bulk delete?
和訳：どういう場面で使うのでしょう？一括削除が必要なのは誰ですか？
メモ：機能を作る理由を確かめる質問でよく使う。edge case と形は似ているが、意味は違う。

## timeline（名詞）

意味：スケジュール。いつまでに何をするかの、時間の見通し。
例文：What's a realistic timeline for the migration?
和訳：移行作業の、現実的なスケジュールはどれくらいですか？
メモ：deadline は1点の締め切り、timeline は全体の流れ。障害報告では「時系列」の意味でも使う。

## punt（動詞）

意味：（判断や作業を）先送りにすること。
例文：Let's punt on the caching question until we have real traffic.
和訳：キャッシュをどうするかは、実際のアクセスが来るまで先送りにしましょう。
メモ：アメリカンフットボールで、ボールを蹴って陣地を戻すプレーが由来。主にアメリカの会社で聞く、くだけた言い方。

## low-hanging fruit（名詞）

意味：手間が少なく、すぐに成果が出せる仕事。
例文：Let's start with the low-hanging fruit, like adding indexes.
和訳：インデックスの追加のような、すぐ効果が出るところから始めましょう。
メモ：「低い枝の果物はすぐ取れる」という比喩。quick win もほぼ同じ意味。

## pushback（名詞）

意味：反対意見。押し返されること。
例文：We got some pushback from sales on removing the old plan.
和訳：古いプランを廃止することに、営業から反対がありました。
メモ：動詞は push back（2語）。日付について使うと「後ろにずらす」の意味になる。

## caveat（名詞）

意味：注意点。但し書き。
例文：One caveat: this only works for accounts created after 2023.
和訳：注意点がひとつあります。これは2023年以降に作られたアカウントでしか動きません。
メモ：発音は「キャヴィアット」。説明のあとに付け加える注意として使う。

## assumption（名詞）

意味：前提。確かめずに、正しいとみなしていること。
例文：My assumption was that the IDs are unique. Is that wrong?
和訳：IDは一意だと思い込んでいました。それは違いますか？
メモ：バグの原因は、間違った前提であることが多い。動詞は assume。

## visibility（名詞）

意味：状況が関係者から見えていること。共有されていること。
例文：Post updates in the channel so the whole team has visibility.
和訳：チーム全員に見えるよう、進捗はチャンネルに投稿してください。
メモ：DMではなく公開チャンネルで話すべき理由として、よく使われる。"for visibility" は「共有までに」。

## ack（動詞・名詞）

意味：acknowledge の略。「了解しました」「確認しました」。
例文：Ack. I'll take a look after this meeting.
和訳：了解です。この会議のあとで見ます。
メモ：アラートを「確認した」と押す操作も ack と呼ぶ。Slackでは絵文字のリアクションで代わりにすることも多い。

## huddle（名詞）

意味：Slackの音声通話の機能。また、その場で集まってする短い話し合い。
例文：This is getting complicated. Want to jump on a huddle?
和訳：話が複雑になってきました。ハドルでちょっと話しませんか？
メモ：もとはアメリカンフットボールの作戦会議。"jump on a call" と同じように、「さっと通話する」感覚で使う。
