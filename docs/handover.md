# 引き継ぎまとめ（2026-11-16 時点）

別のAI・別のチャットがこのリポジトリを読んで続きを作るための記録です。**先に `CLAUDE.md` と `docs/rules.md` を読んでください。決定の正本は `docs/pm/DECISIONS.md`（資料と食い違うときはこちらを優先し、PMに確認）。**

## いまの状態
- 公開物：グアム編・ドバイ編・世界一周編（賢者・窓口・ナイロビ・ドーハ到着）・オープニングと世界マップ。ページ構成は `README.md` を参照。
- 世界一周編は `tour-src/data.py`（会話）と `tour-src/build.py`（場所・人物・背景・音）から `python3 tour-src/build.py` で生成する（`pip install cmudict` が必要）。
- 最新のコード変更：c833e47「おてほんの間は聞くのを止める(ドバイ本体・グアム)、券を買ったあとは賢者タブを出さない」（11/14）。そのあとは文書のコミット（最新は 5878034「007 ゲームルール全体の監査」、11/16）。この文書を更新した回で、docs の合わせ直し・006 段0（a〜d）・台本の食いちがい修正が入った。
- PM試行（11/15〜）：PM＝おちゃ、設計案づくり＝Fable、コード＝クロ。決定は `docs/pm/DECISIONS.md`、運用は `docs/pm/README.md`。
- 成果物（すべて**設計案であり決定ではない**。`docs/pm/deliverables/`）：003 冒頭（賢者＋窓口）、004 発音の弱点の把握、005 「飽きてきた」対策（台本の棚卸しつき）、006 強化合宿の設計レビュー（追補：筋トレの前提）、007 ゲームルール全体の監査（食いちがい22件）。

## 今回（12/14）タスク242（ルルの案内・英会話カフェ・その国のカフェ・ナイロビの友達）
- 案内とカフェは `tour-src/cafe242.js`＋`tour-src/cafe242_data.py`（build.py の school_patch が全ページに入れる）。案内は 24時間ルールで断られた紙を閉じたとき（trip.js showRef → WAIT242.ask）。「今日は寝る」は trip.js の bed（TRIP.bed）。
- 英会話カフェの先生31人はあいさつ2往復→メニュー（フリートーク／レッスン／帰る）。フリートークは freetalk.js（cafe モード）、中継 relay/worker.js の /chat に都市と先生名を渡す（デプロイは PM 側）。
- レッスンの単語は cafe242_data.WORDS（各都市5語、その都市の台詞に出てくる語だけ。test_task242 が確認）。カードの絵は仮の絵文字（art-fix-list 32）。
- その国のカフェは `<都市>_cafe242`（初回）・`b`（2回目）・`r`（3回目から顔なじみ）。来た回数は localStorage `kanpe-cafe242-v1`。
- ナイロビの友達 Amani は fr_data.FRIENDS の最後（ほかの友達の声・並びを動かさないため）。出会いは歌の場面のあと（song.js の終わり → evGate('song','hsong')、play_order の at='song'）。チャットはドーハ（fr_data.chat_host）。声は FR_SHARED でナイロビの人と共用。
- 恒常テスト `tour-src/tests/test_task242.py`。報告 `docs/pm/deliverables/242-report-v1.md`。

## 今回（12/14）タスク238（🌏・マップに戻る・設定の声の説明）
- 🌏 は出発の手続きの間（モード dep・hdep・air）だけ。`tour-src/ui238.js` が wbSync を置きかえる。ロビー・賢者の広間・到着・街には出ない。グアム編・ドバイ編は変えていない。
- 「マップに戻る」は15ページとも国の地図（showMap）。直す所なし。
- 声：Azure へ送るのは宣言（decl・decl_end）だけに直した（readback を外した）。設定の文はキングの文。下の説明を短く。同意の1枚の「声は保存されません」を実際に合わせた。
- 確認：`python3 -I -B tour-src/tests/test_task238.py`（ブラウザ不要）。報告 `docs/pm/deliverables/238-report-v1.md`。main 入りはキングの許可待ち。

## 今回（12/14）タスク213の追加（キング追加: マイクは固定サイズ・いつも右下）と、ブラウザでの確認
- 経緯：213 は先に main に入っていた（ee2bf4e。マイクはカンペのカードの中の右下・64px）。そのあとキングの追加（指示書の最後の行。2026-12-14「マイクは少し小さめの固定サイズにし、右下に置く。文字量に合わせて大きさが変わるのは気持ち悪いので固定。上にあると発音する番だと気づきにくい」）を、その上に足した。
- 足したもの：
  - マイクの置き場を1つに固定＝いつも画面の右下（ヘルプの右どなり）。`build.py` の `fix213`（`place()` の先頭でかかる。`body.micfix`）と `ui213.css` の `body.micfix` の指定。大きさは 64px のまま、光る間の伸び縮み（1.06倍）をやめた。下の列（ヘルプ・ボタンの列）が無い番は `#panel` の下をあける。
  - 不具合の修正：`gap213()` がページの本体（閉じた関数）の中にあり、`cards.js`・`conv.js`・`freetalk.js`・`ui197.js`・`window.js`・`diag.js` の「`window.gap213` があれば使う」からは見えず、14か所が元の待ち時間のまま動いていた（選んだあとの見本→カンペ 350ms など）。`window.gap213=gap213` を足して、表の値が効くようにした。
  - テスト用の合図 `window.__GAP213OLD=1`（`__CARDALL` と同じ位置づけ）：213より前の間合いで動かす。213より前に書いたブラウザのテスト84本に足した（「自分の番が出てから0.5秒のあいだに次の合図を仕込む」段取りのため）。
- 確認：`python3 -I -B tour-src/tests/test_task213b.py`（常設・ヘッドレス。マイクの場所と大きさ・先生の選択・間合い・先生えらびの画面を、実際に描いて測る）。ブラウザ不要の決まりは `test_task213.py`。報告は `docs/pm/deliverables/213-report-v1.md` の「追補」。スクショ：`213-shots/`。参考URL：なし。
- 未確認（実機でしか分からない）：マイクの見え方・光り方・親指の届きやすさ、間合いを詰めたあとの聞き取り。
- 次の候補：教室の絵の直し（art-fix-list-v1.md 25〜27）。グアム編・ドバイ編の間合いとマイク（213は世界一周編だけ）。

## 今回（12/13）チェック画面の古い「反映待ち」を解消（タスク149の続き）
- 変更点チェック（`?check=1` の上部）で「反映待ち」のままだった144・146を「反映済み」にした。2本とも報告書（`144-staff-art-batch2-report-v1.md`・`146-staff-art-batch45-report-v1.md`）と実装が main に入っている。直したのは正本の `tour-src/chk149_data.js` の st と src だけで、ページは `build.py` で作り直した（各ページの差分はデータの行だけ）。
- 144は仮置きの53場面（3都市の全場面）を、新しい絵の29人が出る26場面に絞った（ロヴァニエミ22・アテネ1・ローマ3）。話者は rvn_data.py・rvn_stay_data.py・ath_data.py・rom_data.py から導出し、`test_npc144.py` の話者と場面の組25と一致。サンタは rvn_santa2 にも出るので足した。146の20場面は `test_npc146.py` の組20と一致（変更なし）。全体は296件→269件。
- これで反映待ちは0件。check.js の印の仕組みはそのまま残っている。
- 未確認：`test_check149.py` はブラウザが要るので、この作業では実行していない。

## 今回（12/13）タスク210でやったこと（街の開放と出発ゲート・時間ルール）
- キング決定(指示書210＋追加 17:04・17:15・17:27)：実在の世界一周航空券の決まりに沿う。街は着いたら全部開く／出発は必須を全部終えると開く／着いてから24時間は出発できない(スタッフが時刻を言って断る)／日の区切りは都市の真夜中／1都市は最大2日(2回目の朝は出発の日・戻れない)／開かなかった日は数えない／閉じても同じ場所から。決まりのまとめは `docs/rules.md` の 3.5。
- 仕組み：`tour-src/trip.js` の「タスク210」の節。記録は `kanpe-trip-v1` の `c`={code,t0(着いた時刻),n(0=着いた日・1=次の日・2=出発の日),ld(都市の日付),ans,f,lg,lp}。必須=`REQ210`・出発=`DEP210`・時差=`TZ210`・宿泊費=`HOTEL210`・朝/夜/思い出の文=`MOR210`/`NL210`/`MEM210`。スター券だけ(`stayOn()`)。oneworld は今までどおり。
- 時計は `now210()`。テストだけ `window.__CLK210`(ms)でずらせる。都市の時刻の書き方は `clockText`(例 3:25 PM)で、地図のチップ(`onemap.js` の `clock`)・断る場面の時計・スタッフの台詞(`stayref_data.py` の `t24` の `{T}`)が同じ。
- 画面：断る場面(`showRef`。時計つき)／`dayOver`→`bed`→`night`→`stayMorning`→`stayAsk`(▶の選択)→`stayGo`(出発へ。ページの `TRIP.hooks.depart`)。券の説明=`rules210`(日本語)。地図の位置の記憶=`kanpe-pos210-v1`。
- ほか：カール1都市1回(`carl_count.js` の `carlCityOk`)／先生チェンジは208の英語スクールに210の決まりを入れた(`school208.js` の `after`=先生との会話の直後に聞く・何度でも・はなれた先生は `used` で選べない。`trip.js` の `night` はもう聞かない)／精算の内訳に Hotels の行(`ending.js`)／世界マップの「つづきから」は滞在中の都市の地図へ直接(`world/index.html` の `resume210`)。
- 確認：`python3 -I -B tour-src/tests/test_stay210.py`(常設)。報告：`docs/pm/deliverables/210-report-v1.md`(都市ごとの必須一覧・判断事項・DECISIONS との食い違い・直した既存テスト)。スクショ：`210-shots/`。参考URL：なし(外部の資料は使っていない。宿泊費は概算)。
- 未確認：実機の見え方・声(時刻入りの台詞は事前に作った声が無い)・端末の日本語の読み上げ・本当に日付をまたいだときの動き(テストは時計をずらして確認)。
- 次の候補：oneworld 券にも同じ決まりを入れるか決める／オーロラを出す時(夜だけにする等)を決める／宿泊費の値段を公式で確かめる。
## 今回（12/13）タスク208でやったこと（先生チェンジ・英語スクール）
- 指示書：各都市に英語スクール(ナイロビは既存カフェ流用)・先生30人(女15・男15。声は指示書)・自由時間の最後に一度だけ「Change teacher? ▶Yes ▶No」・Yes=最後に話した先生の声がカールの重ね聞きの左耳と宣言の相手に・未選択は先生ルル・賢者の冒頭に先生さがしの一言・進行/日付/お金に影響なし。
- 実装：`tour-src/teacher_data.py`(先生30人・都市への割り当て・声と速さ・場面・カード・名前札)・`school208.js`(入口▶・問い・保存・`window.TEACHER_NOW`・地図の場所・背景の登録)・`build.py` の `school_patch`(全15ページへ組みこみ)・`onemap_data.py`(`SCHOOL_XY`=地図の寄り道)・`azvoice.js`(`AZV.tsp/declT`)・`trip.js`(`night` の前に問い・`afterScene` 素通し)・`check.js`(点検パネルの行)・`chk165_index.py`・`window_data.py`(賢者5行目・字幕だけ)・`prep_teachers208.py`(絵と背景の変換)。
- 確認：`python3 -I tour-src/tests/test_school208.py`(常設)。報告：`docs/pm/deliverables/208-report-v1.md`(割り当て表・賢者の一言の提案・PM確認待ち・未確認)。参考URL：なし(指示書の同梱資料だけ)。
- 次の候補：都市への割り当てと賢者の一言のキング確認／Nia・Aled(cy-GB)の声を本物のAzureで聞く／賢者5行目の逆再生音声(211で逆再生を廃止・不要)／教室の背景の差し替え(`<都市>-school-v1.png`)。

## 今回（12/13）タスク209でやったこと（カール場面の作り直し）
- キング決定：紙を渡す→先生がお手本を読む→**お手本の直後にマイク(間なし)**→重ね聞き→「もう一度発音する」ボタン／終わるボタン無し・3秒で自然に終わる／紙は毎回ちがう種類(3〜5文)／お礼は具体的に助かったと言う。
- 実装：`mouth.js` の `mthStep1`〜`mthAgain`・`mthRecGo`(声が出たら録り、1.8秒の無音で終わる。短い声も録れる)、`carl.js` の紙9種(`CARL.scripts`＋`CARL.again`・`paper`・`thanks`)と字の自動縮小、`overlay.js`、`carl.css`。先生は `mthTeacher()`(`window.TEACHER_NOW`、無ければルル)。マイクは録音後に閉じ、ボタンを出すときだけ開き直す(iPhoneの再生音量対策・実機未確認)。
- 確認：`python3 -I -B tour-src/tests/test_carl209.py`(常設・35項目)。報告：`docs/pm/deliverables/209-report-v1.md`。参考URL：なし(外部の資料は使っていない)。
- 次の候補：先生チェンジ(208)がmainに入ったら `TEACHER_NOW` をつなぐ／紙を場所に合わせる／実機でマイクの間・声を確かめる。

## 今回（12/13）タスク206でやったこと（カール練習のシンプル化）
- キング決定(実機フィードバック)：単語を何個も階段みたいに発音するのがまどろっこしい／同じ単語が文に2回あると練習も2回出てバグに見える／1語ずつのフォニックスをやるならカールとは違う場面で(将来の別設計。いまは入れない)。
- 実装：カールの練習 = 「手紙の文を読む(録音1回) → 先生ルルと自分の声を重ねて聞く(204) → おわり」だけ(`mouth.js` の `mthStep1`)。単語練習・口の実演・聞き比べは外した(部品は `MTH.flow==='old'` のときだけ通る=常設テスト用)。マイク開始の合図(録音が始まった瞬間に表示＋短い「ピッ」)。カールの声は `voice_data.py` の `CARL`(Christopher −8%)。背景は練習と同じ黒板の教室、カールが手紙を渡す→ルルが出てきて「Let's read it together!」→練習へ(`carl.js` の `CARL.bridge`)。
- 確認：`python3 -I -B tour-src/tests/test_carl206.py`(常設)。報告：`docs/pm/deliverables/206-report-v1.md`(PM確認待ち3件・実機未確認)。

## 今回（12/13）タスク204でやったこと（カールの練習に「声を重ねて聞く」の試作）
- キング決定：試作ページで体験して「左右で音を出してるのがすごく良かった」「自動で流れてくる方が面白い」。イヤホンなし(スマホのスピーカー)でも行けるかを見たい。
- 実装：`tour-src/overlay.js`（新規）＋ `mouth.js` の mthStep5 の「次へ」の前に1段。アフター(文)を録った直後に、先生ルル(左)＋自分の録音(右)を自動で重ねて流す。無音カット・頭合わせ・音量揃え(先生0.8倍)・タップで飛ばす。録音が無い／先生の見本が作れないときは流さず先へ。単語の判定は録音しない作り(164)なので、重ねるのは文の録音だけ。判定・失敗の流れは変えていない。
- 確認用のURL(画面に出さない)：`?ov=st|mono|alt|off`・`?ovg=0.8`・`?ovt=before,after`。チェックモードのカール入口(1〜4回目)からも流れる(`?check=1&ov=alt` など)。
- 確認：`python3 -I -B tour-src/tests/test_overlay204.py`（常設。オフラインで波形を測る部分と、カールの練習を通しで流す部分）。報告：`docs/pm/deliverables/204-report-v1.md`（イヤホンなしの考え方・DECISIONS/README との食い違い・判断待ち）。
- 未確認：実機のスピーカー/イヤホンの聞こえ・iPhone でマイクのあとの音量・本物の Azure の声。参考にしたURL：報告の末尾。
## 今回（12/13）タスク205でやったこと（ホノルルの崖トランポリン・ミニゲーム）
- キング指示：ホノルルの寄り道イベント。トランポリンでタイミングよくタップして次へ跳び、最後はパラシュートで小島に着地。落ちても笑って終わり、進行・日数・所持金に影響なし。見た目の参照は `king-cliff-jump-v4.gif`（`docs/pm/deliverables/205-assets/`）。
- 仕組み：`tour-src/cliff.js`（`window.CLIFF205`）。地図のスポット `hncliff`（`onemap_data.py`・`branch='hncafe'`・203のカフェと同じ寄り道）→ `build.py` の `enterPlace` で `CLIFF205.open`。セーブに何も書かない。チェックモードは同じ地図・点検パネルの「開く」・全都市インデックス。
- 確認：`python3 -I tour-src/tests/test_cliff205.py`（81項目）。報告：`docs/pm/deliverables/205-report-v1.md`（スクショ・判断待ち：場所名が創作／「突然のイベント」でなく地図の寄り道）。
- 未確認：実機のタップ感・窓の秒数の妥当性・音。参考にしたURL：なし（指示書の GIF とリポジトリの実物で確認）。
- キングのルール（今回追加）：キングとルルは実スプライト（AIの似顔絵禁止）／拡大でぼかさない／失敗しても物語を止めない／「復習・テスト・測定」の語を出さない。
- 次の候補：街の散歩中に自動で出す形（イベント枠）／実在の場所名にする／窓の秒数を実機で調整。

## 今回（12/13）タスク203でやったこと（英会話カフェを通常プレイの寄り道に）
- キング決定：「昨日テストでカフェに行った。あれは絶対入れたい」。ナイロビの英会話カフェ（`nbo_eikaiwa1`・場所 `eikai`）が、通常プレイのナイロビの道型地図にも ☕英会話カフェ として出る。チェックモードも同じ見た目。
- 仕組み：`tour-src/onemap_data.py` の `S(..., branch='hsong')`（本道に入れず、ホテルのロビーから枝分かれする道でつなぐ寄り道）。`onemap.js` が寄り道を「今のスポット」・済み判定・本道の道の数え方から外し、場面のあとは元の MODE に戻す。`trip.js` の `afterScene` は `nbo_eikaiwa1` を素通し（夜の1枚・日付・お金・券に何も足さない）。台本・自由会話・先生の声・背景は不変。
- 確認：`python3 -I tour-src/tests/test_eikai203.py`。報告：`docs/pm/deliverables/203-report-v1.md`（通常モードの地図の前後スクショ・判断待ち）。台帳：`203-progress-ledger.md`。
- 未確認：実機の見え方・実マイク・自由会話の実AI（このサンドボックスは中継のサーバーに届かない）。他都市への展開はしていない。

## 今回（12/12）タスク202でやったこと（チェックモードから旧デモの入口を全部消した）
- キング決定：「【旧デモ】強化合宿のボタンは消してほしい、テストは本番の見た目をみたいから」。地図の「強化合宿」ボタン（`boothBtn` はHTMLごと削除）・合宿のタブ/地図ノード・点検パネルの場面一覧と全都市インデックスの合宿行（nbo 72→71件）・点検パネルの「リズムタップ」「口の形」・`?check=1&camp=1`・チェックモードのスパルタ呼び出しを消した。チェックモードの地図は 🌏・⚙・🔊・場所の丸＋CHECK だけ（チェック専用ボタンを足さない）。
- 残したもの：点検パネル・CHECK・カール入口・`chk1:` のセーブ分離。合宿の場面データ（`camp_demo1`・`PBY.camp`。名前は「合宿(マッチョルル教室)」）はカールおじさんの練習が使う部品なので残し、どこにも出さない。`rhythm.js` は入口が無く到達不能の部品。
- 確認：`python3 -I tour-src/tests/test_check202.py`（172項目）。報告：`docs/pm/deliverables/202-report-v1.md`（判断待ち：英会話カフェのノード・賢者メニューの逆再生・決まりのカードがチェックモードだけにある件）。台帳：`202-progress-ledger.md`。
- 変えたテスト：入口が無くなったので balance187・carl167・carl168・check056・check165・entry174・phocard128・rest032・sparta032 を更新。合宿の部品を開いていた gasshuku078・mouth161・noresult086・rhythm155・voice171 は、テスト用の直接呼び出し（`window.__campOpen/__mthOpen/__rhyOpen`）に差し替え。
- 未確認：実機の見え方。参考にしたURL：なし（リポジトリの実物で確認）。

## 今回（12/12）タスク192でやったこと（単語カードは「初めての種類の選択」だけ＋英語の単語に）
- 単語カード（`cards.js` の `cardsOpts`）は、選択の**種類**ごとの最初の場面だけ出る。種類は20（座席・支払い・旅の目的・書類の見せ方・手伝い・状況・申告・持ち物・荷物の置き場所・注文・買い物・値段・交通・質問・食べる場所・ホテル・快適さ・行き先や予定・雑談・時間）。**表は `tour-src/cardlabel_data.py` の1か所**（`場面ID:番号 種類 | 選択肢キー=英語ラベル | …`。215か所すべて）。`build.py` が `cardlabel_data.apply(data.D)` で台本に `ck`(種類)と `en`(英語ラベル)を足す。表に無いカードの番・余った行・英字でないラベル(1〜3語)があるとビルドが止まる。新しいカードの番を台本に足すときは、この表にも1行足す。
- 画面：カードの文字は `o.en`（英語。アイコンは今まで通り）。同じ種類の2回目以降は `arrowOpts`（既存の▶選択と同じ見た目・英文だけ・順に読み上げ・日本語なし）。選んだあとは今まで通り（`cardPick`→見本の音声→カンペ。M-Pesa の説明・支払いの演出も同じ）。裏の反応時間(forkNote)は**カードを出した場面だけ**（▶の場面では測らない）。
- 記録：見た種類は `save.ck`（`{pay:1,…}`）。`common()` で読み戻し（英小文字・値1だけ通す）。タイトルの「はじめから」は保存ごと消すので、また最初から出る。点検・テスト用に `window.__CARDALL=1` で、いつもカードを出す（ふつうの遊びでは立たない）。既存テストは共通の init（`tests/flow025/play.py` と各テストの init）でこれを立てて、場面ごとにカードの流れを確かめる。
- 確認：`python3 -I tour-src/tests/test_cards192.py`（常設。`--quick` で短く）。報告：`docs/pm/deliverables/192-report-v1.md`。台帳：`192-progress-ledger.md`。
- 変えたテストの文言：`test_flow061.py` の A2（カードは日本語→英語の単語）。
- 未確認：実機（▶の英文選択の手ざわり・マイク）。

## 今回（12/12）タスク190でやったこと（タイトルの整理・設定の見せ方・GO！・地の文の言語選択）
- 報告：`docs/pm/deliverables/190-report-v1.md`。台帳：`190-progress-ledger.md`。テスト：`tour-src/tests/test_title190.py`。
- タイトル(`world/index.html`)は はじめから・つづきから の2つだけ。モード・せつめい・うたは設定(`#sSet`)へ。隅の ⚙(`#tSet`)が再訪の入口。選んだ直後の設定は端末で1回だけ(`kd_prefs_v1.setSeen`)。
- 設定「場面の説明」＝ `kd_prefs_v1.intro`（0=日本語／1=英語だけ）。world の設定と旅の中の⚙にある。読む側は `tour-src/build.py` の `GO190_JS`（`INTRO190`）。
- GO！は `save.go`（`都市:場所`）で2回目以降なし。作り方は `build.py` の SHARED 末尾と `song.js`（部屋・プール）。
- 判断待ち（報告の第5章）：設定を出すのは端末で1回か・毎回の「はじめから」か／歌・合宿の GO！を残したこと／看板の無い場面を無言にしたこと。

## 今回（12/11）タスク184でやったこと（後半10都市の型破り）
- ローマ〜バンコクの10都市で、同じ型の場面（ホテル・みやげ屋・出発）と街の場面 51本に、条件を1つずつ付けた。**表は `tour-src/break184_data.py` の1か所**（場面ごとに1行。外すときは行を消す）。種類は6つ：その街でしかできないこと8／相手が先回り9／自分が先に言う4／立場の入れかえ2／早口の相手8／カンペが見えない番18。
- 仕組みは2つだけ足した（`build.py` の `break184_patches`・台本の `fast`／`nk`）：①早口＝その場面の相手の台詞を速く読む（ロンドン・シンガポール 1.12、ニューヨーク 1.2。吹き出しを押して聞き直すとふつうの速さ）②カンペなし＝その番だけ耳学のカードにする（お手本の声→言う。1回つまずくとカンペが出る。「こえを ださない モード」と音声認識のないブラウザでは使わない）。新しい画面・ボタンは足していない。
- 街の場面を1つ差し替えた（8都市。場面IDと背景と話者は同じ・店の人が街のことを教えてくれる形）：ローマ＝コロッセオの時間指定・名前入りの券／チューリッヒ＝飲める噴水／フランクフルト＝正義の女神の像／ロンドン＝大道芸／リスボン＝28番の路面電車／ニューヨーク＝当日の割引券／ホノルル＝ダイヤモンドヘッドの予約／シドニー＝フェリー。シンガポール（マーライオンの写真）とバンコク（渡し船）は元からあるので変えていない。出典は `docs/sources.md` の「タスク184」。
- 自分の台詞の長さの坂：街3＋出発3の平均音節が、ローマ 9.4 → バンコク 12.3 と旅の順に下がらない（アテネは 7.3）。
- 確認：`python3 tour-src/tests/test_break184.py`（常設）。テストの偽の音声認識 `tests/flow025/play.py` は、カンペなしのカード（class `nk`）で直前のお手本を返すようにした。報告：`docs/pm/deliverables/184-report-v1.md`（判断待ち・絵が要る場面もここ）。
- 未確認：実機（早口の速さがちょうどよいか・カンペなしの番の手ざわり・マイク）。
## 今回（12/12）タスク189でやったこと（エンディングに旅の内訳ページを足す）
- 精算の1文「We spent ◯◯ yen. It was worth it.」は金額入りのまま確定（変えていない）。そのあいだ、パネルに入口ボタン「Where did it go?」（1つ・サブボタンの見た目）を出す。**押さなければ、1文のあと6秒（`MONEYHOLD`）待って、これまでどおり One month later. → アルバムへ進む**（`test_settle032` (4) の自動進行を保つため）。押すと内訳の紙（アルバムのメモと同じ黄色い紙）が開き、›で閉じるまで待つ。閉じるとき1文「That was our whole trip.」だけ言う。内訳は読み上げない。
- 内訳の中身（`tour-src/ending.js` の `moneyPage`）：合計・券・いちばん使った日と金額・日ごとの金額（棒の長さ＝金額。0円の日は出さない）・メトロで得した額・手数料・別切符・タクシー／メトロの回数。データの無い項目は出ない。記録が1円もないときは入口自体を出さない。写真はアルバムの「いちばん高かった日」のまま上に残る。
- `TRIP.settle()` の返り値に `ticket`（券の合計）と `perDay`（日ごとの合計）を**足しただけ**（計算は同じ足し算の途中経過を返すだけ。既存の項目は不変）。
- 確認：`python3 tour-src/tests/test_money189.py`（常設）。宣言のビフォーアフター（E4／E4v／E5／E6）・流れの順番は未変更。報告：`docs/pm/deliverables/189-report-v1.md`（判断待ちあり）。
- 注意：指示書にある `test_ending185.py` は main に存在しない（185の報告には「新規追加」とあるが、履歴にも無い）。
  - → 2026-12-13 に作り直した（`tour-src/tests/test_ending185.py`。A＝台本と生成ページ・ブラウザなしで動く／B＝ブラウザ）。同時に `syd_ev_dateline` を友達の困りごとより先に出るよう直した。報告：`docs/pm/deliverables/ending185-restore-report-v1.md`。

## 今回（12/11）タスク187でやったこと（1日の量のむらを直す：DAY 5 の分割・休養日の1場面・ホノルルの海の日）
- **スター券の表は31日になった**（`tour-src/trip.js` の `ROWS.star`）。旧5日目を、5日目＝ナイロビの空港（`nbo_air`。朝の1文「Nairobi. Our flight is delayed.」＝4日目の知らせ「ストライキ」とつながる）と、6日目＝出発とドーハ到着（`nbo_dep`＋`doh_arr`。「Our flight to Doha is today.」）に分けた。旧6日目以降は +1（区間 `LEGS.star` の表の日・`SPARTA.star`＝23・`NOTICES` の star17／star22 も付け替え）。**oneworld は触っていない（30日のまま）**。
- 表の最後の2日（精算の日・One month later）は、券ごとに末尾から数える（`lastTd()`）。スター＝30・31日目、oneworld＝29・30日目。
- **保存の移行**：`kanpe-trip-v1` に版 `rev`（187）を足した。版の無い／古いスター券の保存は、読み込み時（`clean()`→`shift187()`）に新しい表へ写してすぐ書き戻す。旧5日目の保存は、遊んだ場面（`kanpe-tour-save-v1` の seen）を見て、新5日目か新6日目に置く。DAY n（`day`・`days[].d`・`legs[].d`）は「朝の1枚を開いた回数」なので変えない。新しい保存や oneworld の保存の表の日は動かさない。
- **休養日の1場面**（朝の1枚→場面→夜の1枚。入口は出さない＝決定020-7と両立。日本語なし）：4日目＝写真を1枚選ぶ（これまでの日の写真3枚から）／17日目＝ルルと変顔を撮る（3・2・1→シャッター）／22日目＝友達の手紙を読む（端末の `kanpe-letters-v1` の未読→最新。無ければ差出人を決めない短い手紙）。選んだ・撮った写真が夜の1枚になる。**ホノルルの海の日**（23日目）＝波が動く1枚を3タップで見る（音楽は `Snd.go('beach')`、終わったら `hooks.sndBack` で元の画面の音楽へ）。場面は trip.js の `CALM`（キー＝券＋表の日）で割り付け、スター券だけ。
- 途中で閉じて開き直しても、場面→夜の順が崩れない（`cur.cs`＝場面済み・`cur.cph`＝その日の写真）。
- 確認：`python3 -I tour-src/tests/test_balance187.py`（常設）。報告：`docs/pm/deliverables/187-report-v1.md`。台帳：`187-progress-ledger.md`。
- 未確認：実機（音・指の感触）。海のドット絵と手紙の封筒の絵は、PMの目で見て差し替えてよい（`RAW.sea`／`RAW.letter`。`TRIP.setRaw` で差し替え可）。
- 古くなった記述：この下の「タスク157」の表（`ROWS.star` の日番号・「22日目＝スパルタ」・NOTICES のキー）は旧30日表のもの。いまの表は trip.js が正。

## 今回（12/11）タスク180でやったこと（冒頭を半分にする）
- 通常モードの流れから sage_2（賢者の2つめ）を外した（賢者の選択肢は sage_1 と sage_3 の2つ。データは残す）。
- ticket_star（券を渡す会話）を無音で終える形にした。券の記録（958,900円・台帳に1回）・搭乗券の演出・羽田への切り替えは今までどおり。チェックモードでは会話が見られる。
- win_route（ルートの規則）を19発話→5発話。スタッフの吹き出しは1文ずつ（089）。MOVES 16/16・STOPS 15/15 の表示は残した（途中の 1,2,3,8 や 5,10 は出さない）。元は win_route_full に残してある。
- win_rb_star の読み上げ（58語）を3文（33語）に。元は readback_full。
- 搭乗までの発話 88→64、DAY 1（A想定）約42→約31分（較正した推定。実機計測ではない）。詳細は docs/pm/deliverables/180-report-v1.md。
- 新しい恒常テスト test_opening180.py。期待値を直した既存テスト：star088・ticket041・window089・sagecur052。
- 未決（判断待ち）は報告に書いた：約50に届いていない、STOPSの段階表示、規則4・5の口頭、など。

## 今回（12/11）タスク181でやったこと（夜の1枚の改修：写真＋ルルの一言）
- 夜の1枚（`tour-src/trip.js` の `night()`）の主役を「その日の写真＋ルルの一言1行」に。出費の行と「Good night, King.」は外した。一言の表は `NIGHTLINE`（券の種類×表の日。スター1〜28日目・ow の作ってある日）・`NIGHTBG`（同じ日に性質のちがう場面があるとき写真の場面で言い分け）・`nightLine()`（表にない日は翌日の朝のひとこと＝予告）。場面のない日（休養日・スター22日目）は翌日への予告。
- 写真の暗いかぶせ（明るさ .35 → 3.4秒で戻す）を外し、0.8秒の不透明度だけで浮かぶ。写真の幅 `min(86vw,360px)` → `min(92vw,400px)`。出費の記録（`led`）は残り、29日目の精算・アルバム（`albumPages`）は今までどおり。朝の1枚は変えていない。
- **未決（PMへ）**：アテネ〜バンコクの夜の写真16日ぶんが、実画の場面ではなく代用の絵（「HOTEL」の字だけの平らな背景）になっている。詳細・提案は報告の判断待ち1。
- 確認：`python3 -I tour-src/tests/test_night181.py`（常設）。「Good night」を見ていた既存テスト6本（conv053・entry174・rest032・sparta032・stay058・e2e162/check162）は新しい一言に合わせて期待値を直した。報告：`docs/pm/deliverables/181-report-v1.md`。
## 今回（12/11〜12）タスク179でやったこと（オーロラの夜：DAY 9・ロヴァニエミ）
- ホテルの夜（`rhotel`＝rvn_hotel1／rvn_hotel2）の場面がオーロラの夜（`rvn_night` の日。指示書の「DAY 9」は187でずれて、いまはスター10日目。oneworld は12日目）を終えるとき、夜の1枚の前に全画面のオーロラをはさむ。ルル「Look.」→ オーロラ（約105秒。タップで次の段階・✕で抜ける）→ いつもの夜の1枚。保存・進行・日数には何も書かない。旅程・台本・夜の1枚のしくみは変えていない。夜の1枚の一言（181の `NIGHTLINE` のスター10・oneworld 12）だけ、「…The sky was full of stars.」→ 仮の「We waited, and the lights came.」に差し替えた（オーロラを見せた直後に食い違うため。文面は判断待ち）。
- 本体は `tour-src/aurora.js`（ロヴァニエミのページだけ。`build.py` で `finishScene` に `__aurGate` を通す）。シェーダは承認済みの試作v13のまま（`tour-src/tests/fixtures/aurora-proto-v13.html`）。描く画素は最大90万・遅いと自動で軽くする・WebGL が使えないときは静止画。二人は既存の後ろ姿（同梱の確定画は使っていない）。
- キングの決定（12/11）：入口は「DAY 9 を終える場面のあと」（指示書の「rvn_hotel2 から」は、DAY 9 に出る版が無作為なので変更）。`docs/pm/DECISIONS.md` に記録。
- 確認：`python3 -I tour-src/tests/test_aurora179.py`（常設37項目）。実機で見る直行口：`tour/rovaniemi/?check=1&aurora=1`（静止画は `aurora=fb`）。報告：`docs/pm/deliverables/179-aurora-report-v1.md`（判断待ち11件は第8章）。
- 未確認：実機の速さ・音・指の感触（GPUのない環境で作った）。参考にしたURL：なし。
## 今回（12/11）タスク182でやったこと（荷物ロストの回収）
- 荷物が出てこない出来事は、全編で**ニューヨーク `nyc_bag1` の1回だけ**。次の都市ホノルルのホテル（`hnl_ev_bag`・置き場 `bagback`）で届く。ローマ・リスボン・ホノルルの bag1 は別の小さな困りごとに差しかえ（ベルトの番号が変わる／似たスーツケースを札で確かめる／カートを借りる）。
- 「まだ届いていない」の手がかり＝ニューヨークのホテル `nyc_hotel1` の最後の相手の台詞（`nyc_bag1` を遊んだ人にだけ差しかえ）。実装・決まりは `tour-src/lost_bag_data.py` の冒頭。生成物は `python3 tour-src/build.py` で作り直す。
- 確認：`python3 -I tour-src/tests/test_lostbag182.py`（常設・27項目）。期待値を決定に合わせて直したのは `test_rome094.py`・`test_lisbon099.py` の各1項目だけ。報告：`docs/pm/deliverables/182-report-v1.md`（判断待ちあり）。

## 今回（12/11）タスク178でやったこと（カラオケ統合：受付132＋ボックス176・ボタン英語化）
- シンガポールのカラオケの入口は受付（`sgktv`／`sin_ktv1`）ひとつ。受付の会話とSpeak練習は132のまま、終わると部屋 `sin_box1`（176：選曲→ズーム→全画面テロップ再生）へ進む（`build.py` の `finishScene` 差し替え。`startVid(S.pl,'sin_box1','ev')`）。地図スポット `sgbox` は廃止、`sin_box1` はどの場所にも属さない（登場順だけ `SGROOM` で受付の後ろ）。
- 132の旧プレイヤー `ktv.js`・`ktv_data.py` は撤去（両モードから届かない）。176の「旧プレイヤーで✕後も伴奏が鳴り続ける」は解消。ボックス内のボタンは「Stop」「Next ▶」。掛け合い・JOYSOUND台詞・採点なし・保存なしは変更なし。
- 確認：`python3 -I tour-src/tests/test_karaoke_merge178.py`（常設：入口の一本化・旧プレイヤー不達・ボタン文言）。報告：`docs/pm/deliverables/178-karaoke-merge-report-v1.md`。範囲外の日本語ボタンとDECISIONS.mdの食い違いは報告のみ（直していない）。参考にしたURL：なし。
- 注意：このファイルの下の「タスク132」の節は、旧プレイヤー ktv.js の説明が古い（撤去済み）。

## 今回（12/08）タスク157でやったこと（旅の進行表をスター券の正本ルートへ・B1 の修正）
- `tour-src/trip.js` の `LEGS.star`（16区間。羽田→ナイロビ→ドーハ→ロヴァニエミ→アテネ→ローマ→(鉄道)チューリッヒ→(鉄道)フランクフルト→(鉄道)ロンドン→リスボン→ニューヨーク→ホノルル→(オークランド乗継)→シドニー→シンガポール→バンコク→羽田）と `ROWS.star`（30日の表。全都市の到着・街・出発を1回ずつ）を差し替えた。AKL は乗継専用で AIRP にだけ追加。休養日はナイロビ4・ロンドン16・ホノルル21、スパルタはホノルル22日目（`SPARTA.star=22` のまま）。`LEGS.ow`・`ROWS.ow` は2周目用で触っていない。
- 順次プレイ（通常モード）でタイトル→…→バンコク出発（DAY 27）まで通った（282場面・エラー0）。道具は `tour-src/tests/e2e157/play157.py`（156 の写し＋🌏・合宿・チャットを閉じる操作）。
- **残りの行き止まり（PMへ）**：B10 バンコクから羽田へ帰る道が世界マップに無い（`NEI.bangkok`・羽田は `url:null`）／B11 エンディングへの入口がどこにも無い。ナイロビ→ドーハの会社を Qatar Airways にした件（スター統一と合わない）。窓口の `ROUTE_STOPS` の最後がグアムのまま。ドーハ出発の台詞の行き先が Helsinki のまま。
- 報告：`docs/pm/deliverables/157-trip-table-fix-report-v1.md`。期待値を直したテスト5本（zurich096・arrival065・rovaniemi072・stay058・hnd059）の理由も報告にある。

## 今回（12/07）タスク155でやったこと（合宿リズムタップ・テスト版／チェックモード限定）
- 点検パネル「リズムタップ(合宿)」からだけ入る（通常プレイに入口なし）。5語（about／cake／child／elevator／from）：リズム譜 → 手拍子2周（強1.0・弱0.45）→ タップでなぞる（裏側のゆるい判定だけ・表示なし・うなずきだけ）→ お手本 → 発音（合宿の既存の経路）。
- 部品は `tour-src/rhythm.js`（camp.js の `GS` を使う）。手拍子の音源は `RHY_CLAP`（`tour/assets/snd/clap.mp3`、仮音源）の1か所だけ。判定の値は `RHY.tol`（間隔の差 ≦ max(140ms, 手本の60%)）。確認は `python3 -I tour-src/tests/test_rhythm155.py`（19項目）。報告：`docs/pm/deliverables/155-rhythm-tap-report-v1.md`。
- 未確認：実機（指の感触・音の遅れ・iPhone の消音スイッチ）。未決：elevator の4つ目の強弱・判定のゆるさ・通常プレイへ出す入口。参考にしたURL：なし（本の資料はリポジトリに無い）。
- 注意：この作業では cmudict が入れられず、tour/ の再生成は「変更前後の一時ビルドの差分を当てる」方法にした（報告書の「ビルドについて」）。次に build.py を回すときは `pip install cmudict` を先に。

## 今回（12/07）タスク148でやったこと（無声モード＝単語タップ・友達からの手紙）
- 無声（PREF.silent）の発話ターンは、おてほん自動再生のあと「単語チップを正しい順にタップ」で合格（`setupChips`・`dubai/index.html`）。間違いは戻るだけ、3回続くと既存の失敗ルール（おてほん→もう一度→ルル代行・noteWeak）。長押し（`setupActionTimer`）は全撤去。音声認識なし・マイク拒否も単語タップ。診断ターン（宣言）は録音せず単語タップ。無声でも Azure の声は止めない（`A.enabled` から silent を外した）。
- 友達からの手紙：Worker `POST /letter`（`relay/worker.js`・契約は `relay/SETUP.md`）＋クライアント `tour-src/letters.js`・データ `letter_data.py`・`country_facts.py`。ホテル初入場でフロント場面（`<国>_ltfront`）→手紙の画面。保存は新キー `kanpe-letters-v1` だけ。失敗は静かに、通算3回で友達の一言（`fb:1`）。**Worker はデプロイしていない（PMが Cloudflare API で行う）。**
- 確認：`python3 tour-src/tests/test_silent148.py`・`test_letters148.py`、Worker は `node relay/test/worker.test.mjs`。報告：`docs/pm/deliverables/148-silent-mode-letters-report-v1.md`。
- 未確認：実機（マイク・指の感触・声）、本物の Worker／AI の手紙。国の事実は各町2件（ドーハは0件→友達の一言）。pm-kit はリポジトリに無い。参考にしたURL：`docs/sources.md` の各都市の出典。
- 次の候補：チャレンジ手紙（フェーズ2）・フォニックスの「聞くカード」・ドーハの町の事実の出典・シンガポール／バンコクの友達の手紙の渡し場所。

## 今回（12/07）タスク142でやったこと（大きさの残り：24場面・歩行中28場面・小さいままの場面・doh_sim2）
- 報告：`docs/pm/deliverables/142-size-followup-report-v1.md`。確認は `tour-src/tests/test_task142.py`（(a)24場面の頭の比 (b)歩行中28場面の頭px (c)100px未満だった場面の一覧 (d)doh_sim2）。
- 仕組みは `art.js`：`big2`（約2倍の大きい版。ドーハ・ナイロビの横長の場面と、各都市の大きい後ろ姿の場面に一括で付く）・`npcZ`（相手の拡大）・窓口の `s`/`so`・歩行中の頭 `walkH`・自動配置 `artBigLay`。大きくしない場面は `ART_NOBIG142`（いまは lon_hotel1 の `lonhotel`）。
- 138の訂正：hexit-officer の頭は65でなく約117（ath/rom は相手が大きかった＝2.17、hnd_exit は0.78）。
- doh_sim2 の相手は既存の `t2-woman-hijab-front`（×1.3）に差し替えた。新しい絵は作っていない。
- そろえていない14場面（nbo_immig1・2、ath_immig2、nbo_bag1・2、sage_1〜3、羽田の搭乗口5、lon_hotel1）の理由は報告にある。実機は未確認。
- 既存テストの期待値を新しい大きさ・位置に更新したもの：arrival065, rovaniemi072, doha064, souq071, npc131, task138, eikaiwa068, gasshuku078。参考にした外部URL：なし。

## 今回（12/07）タスク146でやったこと（スタッフ絵 ロンドン10人・リスボン10人）
- 専用絵20人を配線。元絵は `tour-src/art/npc146-src/`（`lon_`／`lis_` の接頭辞つき。ロンドンとリスボンは話者コードが同じ l_ 始まりで同名が4点あるため）。下処理は `tour-src/art/prep_npc146.py`（切り抜き→3ゾーンで約1.9頭身→2サイズ）。確認は `python3 tour-src/tests/test_npc146.py`。
- 表示は `art.js` の `ART.lon*`／`ART.lis*` の `npcS`（大 `n146h56-…`）と `build.py` の SP.png（小 `n146-…`）。性別の登録は `speaker_gender.py`（値は変えていない）。
- 未決：新しい絵の見た目と登録の性別が合わない人（報告のPMへの質問1）。バッチ1の頭身の遡及は未着手。報告：`docs/pm/deliverables/146-staff-art-batch45-report-v1.md`。参考にした外部URL：なし。

## 今回（12/04）タスク140でやったこと（ルルの光・部屋の配置・キングの無音化）
- ルルの音声中の光は `azvoice.js` の `SPK`＋`art.js` の `artLit`。ホテルの部屋は左の床。キングの台詞は無音。確認は `tour-src/tests/test_task140.py`。
- 報告と未決・PMへの質問：`docs/pm/deliverables/140-lulu-glow-room-kingvoice-report-v1.md`。実機は未確認。参考にした外部URL：なし。
- キングのルール（今回の決定）は `docs/pm/DECISIONS.md` のタスク140。

## 今回（12/04）タスク138でやったこと（大きさ・カンペ枠・カードの切れ）
- 報告と大きさの棚卸し：`docs/pm/deliverables/138-size-cue-chips-report-v1.md`。確認は `tour-src/tests/test_task138.py`。
- 共通UIは `tour-src/ui138.css` と `build.py` の `ev_patches`。大きさは `art.js` の `cast:'room'`・`walkH`・`ART_BIG`。
- 未決：基準外の残りの場面・歩くコマの頭の小ささ・doh_sim2 の人形の差し替え（報告のPMへの質問）。実機のマイクは未確認。
- キングのルール（今回の決定）は `docs/pm/DECISIONS.md` のタスク138。参考にした外部URLはなし。

## 今回（12/04）タスク139でやったこと（スタッフ28人の絵）
- 正式な絵に差し替え。下処理は `tour-src/art/prep_npc139.py`、確認は `python3 tour-src/tests/test_npc139.py`。
- 注意：`test_routes` は中継URLをテスト用に書き換えたページを残す。テストの後は `python3 tour-src/build.py` を回してからコミット。
- 未決・未確認・PMへの質問は `docs/pm/deliverables/139-staff-art-report-v1.md`。参考にしたURL：なし。

## 今回（12/02）タスク130でやったこと（世界一周デスク）
- 賢者のあと・窓口の会話の前に「Round the World Desk」の1枚（`win_desk`）。背景 `tour/assets/art/ticket-place-v1.png`（ART `deskrtw`）。決まり5つ＋eチケットの一言。数字は088の確定値だけ（`window_data.py` の `desk_rows()`）。実装は `tour-src/window.js`（`deskDue`/`winDesk`/`deskScene`）。セーブは `save.win.dk` を足しただけ。
- 流れ：賢者 → win_desk → 窓口の会話 → 発券（ticket_star）→ 羽田出発。チェックモードは「窓口の流れ」の先頭の `win_desk`。確認：`python3 -I tour-src/tests/test_desk130.py`。報告：`docs/pm/deliverables/130-desk-report-v1.md`。
- 未決（PMへ）：デスクの位置（窓口の前／発券のあと）、背景の看板「NATURE WORLD」の権利確認、ルート（LEGS）と088の食い違い。
- 参考にしたURL：なし（数字は088で確認済みのものを再利用。HISの窓口名は `docs/sources.md` にある既存の出典）。
- 注意：`python3 tour-src/build.py` を回すと、都市ページ10本（athens/frankfurt/honolulu/lisbon/london/newyork/rome/rovaniemi/sydney/zurich）の中継URLが `relay-url.txt` の値に変わる（コミット済みの10本は古い仮の値）。130のコミットには入れていない。


## 今回（12/02）タスク122でやったこと（天気の表示と重ね絵）
- 世界マップの都市に気温・湿度（Open-Meteo の実況・取れなければ「~」つきの典型値）。場面は屋外=色づけ+雨/雪、室内=窓だけ。時間帯は旅の中の時刻（117/032）のまま混ぜない。部品は `tour-src/weather.js`、表は `OUTRE`/`OUTBG`/`WIN`。
- 報告は `docs/pm/deliverables/122-weather-report-v1.md`。未確認: 実通信・CORS・実機の見え方・典型値の概数の出典。商用化（広告・購読）の前に Open-Meteo の有料プランの要否を判断。出典は世界マップに表示済み。

## 今回（12/01）タスク127でやったこと（音声のAzure化）
- 場面のNPC・ルル（Ana −6%）・英会話カフェの先生（Thomas）を Azure Speech で読む。正本は `docs/voice-assignment.md`、話者→声は `tour-src/voice_data.py`（build.py が `AZV_MAP` として埋め込み、`docs/pm/deliverables/127-voice-speakers.md` を自動生成）、再生は `tour-src/azvoice.js`（voice.js のトークン/SDKを共用）。失敗は静かに従来の読み上げ。キングの台詞は Azure にしない。報告は `docs/pm/deliverables/127-azure-voice-report-v1.md`。
- 未決: 設定画面の文面（外へ送る内容の説明）の承認・事前ファイル生成（`SPEECH_KEY=… python3 tour-src/voice_pregen.py`）・歌い手／放送／賢者の声・実機確認。

## 今回（11/11〜11/14）決まったこと
詳細は `docs/rules.md` の第9章。要点：
- 世界一周編の名前は KING & LULU WORLD JOURNEY。空港が主役、空港50％・観光ほか50％、約30日、5000語、何度でも遊べる（券＝ルールセットの入れ替え）。
- 広告のキャッチは「100万円の世界一周航空券、まずゲームで買ってみた。」。
- 始まり：賢者（心構え・後悔しない助言）＋チケット窓口（希望を聞いて券をすすめ、買う流れで決まりを学ぶ）。聞き取りは12種類の「旅のしかた」を係員の質問にする。
- 51空港を最終的に全部作る。リサーチは2周目（リスボン・アテネ）でしめ、組み立てに入る。
- 組み立ては1周目→2周目。まず「A 流れを1周つなぐ」（トップ→世界マップ⇄世界一周編→ナイロビ出発・機内→次の空港の到着）。ナイロビの次は仮にドーハ。世界マップからの入口は「羽田の搭乗ゲートで西の？？の国を選ぶ」（新しいボタンは足さない）。
- 到着・出発は順番に開く／国クリア後は世界マップへ戻す／券購入後のナイロビに賢者を出さない／会話で「東京へ行く」と言わせない。
- グアム編をドバイ編に合わせる（設定・文字色・自動で聞き始める・強化合宿）。世界マップ上の「いまの ばしょ」枠は枠なし・薄い黄色・黒文字。

## 11/15〜11/16 に決まったこと（`docs/pm/DECISIONS.md`）
- 日本語はなるべく使わない。「復習」の言葉・画面は入れない（くり返しは物語の必然の中で）。
- 文字を打つ入力なし／NPCに近づいてタップなし（イベントはプレイヤーの方に来る）。
- 既存の英語アプリの型（並べ替え、英単語→日本語3択、聞き取り→選択肢のくり返し）は流用しない。Word Battle の3択は廃止の方向で、タイマーは選別装置。
- 単語5,000語（最初の2,809語は NGSL）。場面は空港5割・市内5割。
- 到着は「国旗＋国の色＋ふざけた一言＋現地の挨拶」の1枚画面。スタンプは自作。
- 発音の合格ラインは今のまま（7割）。冒頭の診断は「まとまった文」を物語の中で話させる。
- 発音は「筋トレ」（口の筋肉を動かせば覚える）。目的は勉強から脱して楽しく旅すること（11/16）。
- 相棒ルルは「英語が得意なロボット」（キングの前提。ゲームの中の言葉にはまだ出していない）。

## 今回（11/16）コードでやったこと
- 強化合宿（006 段0 a〜d）：合宿で言えたものを記録に戻して「言えなかった」から外す／続けて同じ音・単語を出さない／マップから入っても言えた文を消す／Word Battle の間違い・時間切れの記録（出口は未作成）。
- 世界一周編の台本の食いちがい：スーツケースを青・黄タグに統一（ドーハ側を直した）、ナイロビのラウンジ会話を出発前の内容に、搭乗ゲートを「出発」タブのチェックイン・保安検査のあとへ、nbo_java2 の話者を「となりのお客さん」に。

## 今回（11/17）タスク016でやったこと
- 声の同意の1枚・設定・Azure接続（`tour-src/voice.js`、長いカンペの読み取りは `diag.js`）、記録 `kanpe-voice-v1`、終わりの場面 `tour/ending/`（`tour-src/ending.js`）。詳細と対応表は `docs/pm/deliverables/016-ending-impl-report-v1.md`
- 中継 URL は `tour-src/relay-url.txt` の1か所（空なら Azure 無効・同意の1枚も出ない）。確認は `python3 tour-src/tests/test_routes.py`
- 未確認：マイクと Azure 実通信（実機）。決めた区切り（色 80/60、良くなった5点）と4数字の式は仮

## 今回（11/18）タスク030でやったこと（旅の骨組み）
- `tour-src/trip.js`（新規）：DAY（朝の1枚を開いた回数）・券の束（つづり）・日ごとの記録 `kanpe-trip-v1`・夜の1枚・精算とアルバムの1日1ページ。ビルドが tour/・tour/doha/・tour/ending/ に入れ、world/index.html は `/*TRIPJS-BEGIN*/…/*TRIPJS-END*/` の間に入れる（手書きの world はこの間だけ生成）。
- 世界マップ：「クリア n / 20」をやめ、旅の中は「区間 n / 13」、旅の外は「スタンプ n」。未実装の行き先（次の区間だけ）は「もうすぐ」で出し、入れない。
- 既存場面の割り当て（oneworld：1窓口／2ナイロビ到着4／6ナイロビ空港4+出発4+ドーハ到着4／7ドーハ市内5+ホテルの朝1／9ドーハ出発5。スター：1窓口／3ナイロビ到着4／6ナイロビ空港4）。表は `trip.js` の `ROWS` と `GROUPS`。
- 確認：`python3 tour-src/tests/test_trip030.py`（はじめから→券→つづり→ナイロビ）、`test_trip030_ending.py`（精算・アルバム）、`test_trip030_doha.py`（日の鍵）。報告は `docs/pm/deliverables/030-journey-structure-impl-report-v1.md`。
- 決まったこと（DECISIONS.md「旅の骨組み」に記録済み）：020-1〜12 すべて／スターはナイロビで止まるまま（アディスアベバは後で作る）／未実装の日は飛ばす／夜の1枚は自動／搭乗券にちぎった実日付を出す／ホテルの朝は7日目／タクシー・メトロの値段は目安のまま。
- まだ実装していないこと：場面の現地時刻の切り替え、休養日に単語バトル・合宿の入口を隠す、スパルタ時間（休養の翌日の★）、何もない日の写真（素の瞬間の絵）、29日目の読み上げ5項目のうち 手数料・別切符 と 選んだ重さ（3項目までは入っている）。表の9日目「空港12本」と既存8本の差も未確認。
- 守ること：画面に「復習」「テスト」「測定」を出さない／連続記録を使わない／写真・声・個人情報は記録に入れない（写真は場面の名前だけ）。

## 今回（11/18）タスク035でやったこと（冒頭の発音の結果を、鍛える音に反映）
- `trainSounds()`（`dubai/index.html`、build で `tour/` へ）：`kanpe-pron-v1` から音ごとの弱さ＝(X+0.5)/(N+2)を毎回計算（新しい保存キーなし）。「弱い音」は2つ以上の違う単語・2つ以上の場面で失敗した音だけ。上位3つが「鍛える音」。合宿の記録（camp）は出た回数に入り（言えるほど弱さが下がる）、場面の数には入れない。何も聞こえなかった回（hd が空）は数えない。
- 反映：合宿（`pickLessons`）は鍛える音の中から選ぶ（直近の音は後ろ）。単語バトル（`startWords`）は、場面の語のうち鍛える音をふくむ語を最大2つ先に出す（語は増減しない）。記録が無い・少ないときは変更前と同じ。
- 確認：`OLDROOT=<変更前の作業コピー> python3 tour-src/tests/test_train035.py`（集計・式・上位3つ・src の印・壊れた記録・変更前との同一性）。画面には何も足していない。
- 未実装：場面の語を、鍛える音の語へ言い分けで差し替える（設計004 4-1 規則1）。単語バトルは場面の語が固定なので、いまは出す順だけ。

## 今回（11/18）タスク033でやったこと（つづりの点滅）
- 原因：世界マップ（world/）の `.star`（きらめきの点：2px四方・明滅アニメ）と、Star Alliance 券のクラス名 `star` が衝突。券が高さ2pxに潰れ、文字が重なって点滅していた（oneworld 券は無事）。`.top`（世界マップの上の帯）も、ちぎる動きの `top` と衝突していた。
- 直し：券とちぎる動きのクラスを `tp-` 付きに変更（`tour-src/trip.js`）。数えの表示：上は `Landed 0 / 13`、券の角は `FLIGHT 1 / 13`。
- 確認：`python3 tour-src/tests/test_bundle033.py`（Android Chrome 相当の画面。実機は未確認）。
- ビルドには `pip install cmudict` が必要（なしだと発音記号が変わる）。

## 今回（11/18）タスク032でやったこと（決まったのに骨組みに入っていなかった5項目）
- ブランチ `task-032-trip-gaps`（1項目1コミット）。詳細と未確認は `docs/pm/deliverables/032-trip-gaps-report-v1.md`。
- 020-3 時刻：`TRIP.hourNow`（旅の途中の昼の間は、その場所の旅の中の時刻。それ以外は実時計）。表は `TRIP.HOUR`（物語上の時刻。実在の便ではない）。
- 020-7 休養日：単語バトル・合宿の入口なし、場所は全部閉じる、朝の1枚に NOTICE。飽きサインは数えない。
- 020-10 精算：手数料（`TRIP.addFee`）と別切符（95 USD・架空）の読み上げ。保存は `led` に入る（形式は変えていない）。
- 020-8 スパルタ時間：★の入口の枠（`TRIP.spartaDone` / `isSparta`）。中身は今の合宿。作り直しはタスク017。
- 020-9 写真：`TRIP.RAW`（face/sleep/snack）。`TRIP.setRaw` / `setRawImage` で差し替え。
- テスト：`tour-src/tests/test_{time,rest,settle,sparta,raw}032.py`（ヘッドレス。マイク・実機は未確認）。

## 今回（11/20）タスク045でやったこと（ナイロビの荷物受取）
- 手荷物受け取り（`nbo_bag1/2`、bg=baggage）が新しい背景＋荷物アニメで出る。荷物6個が楕円（中心(800,660)・356×56）を1周24秒、奥の荷物は島のうしろ（`tour-src/art.js` の `artBelt`、ART `bagclaim`）。素材の作り方は `tour-src/art/prep_baggage.py`（荷物の外の画素が素材と一致しなければ止まる）。雨もり出来事ではベルトが止まる。ドーハの手荷物は今のまま。
- 確認：`python3 tour-src/tests/test_bag045.py`（周期の実測24.0秒ほか）。報告と**会話文の下書き（PM確認待ち・未組み込み）**は `docs/pm/deliverables/045-baggage-report-v1.md`。
- 未確認：実機での見え方・滑らかさ。指示書 `pm-kit/tasks/045-…md` と `kanpe-assets-baggage-045.zip` はリポジトリに無く、依頼文と素材の zip の中身で実装した。

## 今回（11/20）タスク046でやったこと（荷物受取の会話文の本組み込み）
- PM決定の案A：`nbo_bag1` を、045の下書き（同じ便の旅行者と5往復・青+黄タグのスーツケースを見つけて取る）に**置き換え**。id は `nbo_bag1` のまま（trip.js・場所の並び・セーブのキーは無変更）。雨もりを遊んだあとは**1行目**が「雨でベルトが止まっていた」を受ける（`event_data.py` の VARIANTS）。
- 旅行者 `SP.traveler`：声 pitch=1.0、見た目は d_metrop 系。専用スーツケース（青+黄タグ）はスプライト2行目を差し替え（`tour-src/art/prep_hero_bag.py`）。台詞3のあいだ緑の板のとなりに来て、台詞5・`nbo_bag2` ではベルトから消える（`art.js` の `artHeroTh`）。
- 確認：`python3 tour-src/tests/test_bag046.py`。報告は `docs/pm/deliverables/046-baggage-dialogue-report-v1.md`。未確認：実機の見え方・音。

## 今回（11/21）タスク049でやったこと（宣言文ソング）
- オープニングのチャント版（`sage_1`、DAY 1 のあとの最初の GO！で1回・音量0.2）と、ナイロビのホテルロビーの歌手の「聴く」場面（`nbo_song`／場所 `hsong`、到着タブ・任意）を組み込んだ。キングの決定：完了条件に入れない・曲の途中でも離れられる。テーマ曲はこの場面だけ。詳細と数字は `docs/pm/deliverables/049-song-impl-report-v1.md`。
- 未確認：実機の音量・iPhone・マイクとの重なり。Suno曲の公開利用の権利はキングが確認。新しい参考URLなし。

## 今回（11/21）タスク048でやったこと（CAアナウンス・イベント）
- 最初の長距離便（羽田→ドーハ=oneworld／→イスタンブール=Star）の機内のあと、CAが放送を頼む → マイク画面（カンペを意味のまとまりで区切って表示。ボタン: おてほん／はなす→もういちど・これでOK）→ 食事の場面でチャイム→自分の声の放送→ルルの反応、の順。
- 声は端末内だけ（IndexedDB `kanpe-pa-rec-v1`。`kanpe-pron-v1` とは別）。通信するコードなし（`tour-src/pa.js`）。「これでOK」まで保存せず、食事の場面が終わる／便が終わると消す。6時間たった物・再生済みの物は起動時に捨てる。
- マイク不許可・MediaRecorderなし・こえをださないモードでは静かに飛ばす。1回きり（`save.ev.fired.pa1`）。`?ev=off` で無効。
- 変更点（PMに報告）: 放送文の到着時刻は「in the morning」（PM案は evening。ドーハ到着の現地時刻に合わせた）／おてほんボタンを追加／プライバシーの注意書きを旅編だけ書き換え（`SNOTE_TOUR`）／SDのCA絵は使わず資産として保管。
- 作った物: `tour-src/pa.js` `pa.css` `pa_data.py` `tests/test_pa048.py`、`art.js` に機内アップの背景2枚。実機（iPhone/Android）のマイク・録音形式・音量は未確認。

## 今回（11/22）タスク056でやったこと（実機点検用のチェックモード）
- `tour/`・`tour/doha/` に `?check=1` を付けた時だけ動く点検モード。全場所ロックなし／左端の「CHECK」で場面一覧（各場所の場面・割りこみ・窓口の各段）から直接開始／券は一覧で切りかえ・前の場面は満たした扱い／進行は専用キー `chk1:` で通常のセーブに触れない／旅の骨組み（TRIP）は動かさない。パラメータなしは従来どおり（生成物の差分はゲート付きの追加だけ）。
- 確認：`tour-src/tests/test_check056.py`（通常時の不変・全場面の直接開始・通常セーブの不変）。既存テストは通る（trip030・people047 は変更前の main でも同じく失敗＝今回の変更とは無関係）。未確認：実機の見え方・マイク。点検モードのまま 世界マップ(🌏)・強化合宿へ行くと、そのページは通常モードになる。対象外：`tour/ending/`。

## 今回（11/24）タスク070でやったこと（ドーハのコルニーシュの実画 ccorn）
- 対象は bg ccorn の4場面（doh_city_c1/c2/c3・doh_ev_j_ask、すべて doha 側）。ART `dcorn`（tour-src/art.js）：背景 doha-corniche-v1.png・wide・足もと y=884・ルル x=1060・キング x=1180・ふたりは右から歩いて入る(dir:-1)・スーツケースは左どなり(x=960)・相手は左の舗道(x=800)
- 結びは doha 側 artIdFor（build.py）だけ。doh_city_h1→'hotel' は据え置き。ナイロビ側 artIdFor は触っていない
- 別素材 strips：きらめき(0,372,4コマ,0.5秒)・ダウ舟(700,258,2コマ,0.8秒・その場で揺れる)。実画の表示中はドット描画(BGS.ccorn)のキャンバスが隠れるので舟は二重に出ない。実画が読めないときだけ BGS.ccorn に落ちる
- 台詞は変更なし。テスト: tour-src/tests/test_corniche070.py
- 参考: 同梱の指示書 070-doha-corniche-binding.md（正本は pm-kit/tasks/）

## 今回（11/22）タスク060でやったこと（ホテル歌場面のステージと観客）
- 歌場面（`nbo_song`）の背景を歌場面版（`nairobi-hotel-lobby-song-v1.png`、art 設定 `nsong`）に。歌手は台の上、観客5人は半円、ルル・キングは中央。入りは「観客の絵→つぎへ→ルルの一言（英語のみ）→GO！→歌」。歌・曲後の会話・ほかの場面は変更なし。通常のロビー（`nlobby`）は残してある。詳細・数字・プレビューとの違いは `docs/pm/deliverables/060-song-stage-report-v1.md`。

## 今回（11/24）タスク071でやったこと（ドーハ・スークの実画）
- bg `calley`（夜の路地）= `doh_city_t1/t2/t3` と割りこみ `doh_ev_h_prayer` に ART `dalley`、bg `csouq`（昼の広場）= `doh_city_s1/s2/s3`（店の3場面は「店先の広場」の絵で統一・PM判断）に ART `dsouq` を結んだ。結びは doha 側ビルドの `artIdFor`（build.py）だけ。`doh_city_h1`→'hotel' は不変。ナイロビ側 artIdFor は触っていない。
- 別素材: 路地=ランタン(step1)・吊り布(step0.8)とも全面(0,0)・1536×960、広場=屋台布 (0,452) 1536×176 step0.8・鳥 (0,36) 1536×120 step0.4（その場の羽ばたきのみ）。素材は `tour/assets/art/doha-souq-*`、配置の正本プレビューは `docs/materials/071/`。
- art.js に `nosuit` を追加（プレビューにスーツケースが無いので出さない。既存の場面は影響なし）。`doh_city_t3` のルル不在は既存の `lvis` の出し分けのまま。台詞・会話・セーブ形式は変えていない。
- テスト `test_souq071.py`（背景・2コマの動きを素材との画素一致で確認、?check=1 経由）。相手の人（既存のドット絵の顔）の位置は路地=x228（プレビューの人の位置）・広場=x980（プレビューに人がいないので仮）。広場の x980 はキング確認の余地あり。
- 実機の見え方は未確認。`test_doha023.py` は今回の変更の前から200秒で終わらない（最新main単体でも同じ）ため、今回の確認には使えていない。

## 今回（11/23）タスク059でやったこと（羽田の秘密イベントの回収場面）
- 28日目の羽田（oneworld）に `hnd_return` を追加。1日目に拾った落とし物（木のおもちゃの飛行機）を持ち主に返す。保存の `keep.hnd1` があるセーブだけに出る（`trip.js` の `GCOND`）。新しい保存キーなし。カバンの記録帳の1行が「ひろった」→「かえした」に変わる。
- 背景は既存の出発ゲート。会話は053の分かれ目の型（英語のみ・日本語訳なし）。テスト `test_hnd059.py`（25 OK）。詳細は `docs/pm/deliverables/059-haneda-return-report-v1.md`。
- 実機（マイク・音・見え方）は未確認。途中の日（10〜27日）はまだ作っていないため、28日目へ自然に進む通し遊びは未確認（テストは保存を直接つくって確認）。
- 参考にしたURL：なし。

## 今回（11/24）タスク064でやったこと（ドーハ入国審査の実画）
- bg が dimmig の3場面（doh_immig1 / doh_immig2 / doh_dep_passport）の背景を、コード描画から実画 `doha-immigration-v1.png` に差し替え。art id は dimmig（doh_immig2 だけ dimmig2＝話し相手が右の窓口）。artIdFor は本編側・ドーハ側の両方に結び、vid が doh_ のときだけ効く（ナイロビの immig・羽田の同名 bg は変わらない）。
- 係官は3窓口とも同じ絵（o-front-officer-blue）を ×0.93（表示51×127）、top=511・clip=600 で頭と肩だけ。表示灯は `doha-immigration-lights-strip.png`（2コマ・(0,300)・1秒ごと）。ガラス越しの薄い色（190,215,226 の22%）と、ロープの中の後ろ姿2人・ふたりの立ち位置は、同梱の正本プレビューに合わせた。
- 倍率つきの窓口（booths の `s`）とガラス（`glass`）は art.js に足した汎用の部品。ナイロビの immig は変わらない。テスト `test_doha064.py`（全OK）。
- 未確認：実機の見え方。ふたりの荷物はナイロビの入国審査と同じ簡易の絵（正本プレビューの青いスーツケースとは形が違う）。指示書 064-doha-immigration-binding.md は添付・リポジトリになかったため、README とキングの要点・正本プレビューを仕様にした。
- 参考にしたURL：なし。

## 今回（11/22）タスク058でやったこと（ナイロビ滞在の観光2場面）
- 「滞在」タブ（🦒）にサファリ `nbo_safari`・マサイマーケット `nbo_market` を追加。oneworld は3日目＝市場・4日目＝サファリ、スターは4日目に両方。053の分かれ目の会話・裏の計測・夢への持ち越し。テスト `test_stay058.py`（49 OK）。詳細は `docs/pm/deliverables/058-stay-safari-market-report-v1.md`。
- 実機（マイク・音・見え方）は未確認。`pages.yml` が `tour/assets/` を公開に入れていない件は未確認のまま報告のみ。
- 参考にしたURL：なし（素材は同梱パックのみ）。

## 今回（11/26）タスク094でやったこと（ローマ全10場面）
- **ローマ10場面**（`tour-src/rom_data.py`、`data.py` で `rom_data.add(D)`）。すべて新形式（flow2・conv・選択は場面に1回・カード式。失敗時は074の統一ルール）。生成物は `tour/rome/index.html`（`build.py` の MAIN_ROM）。
  - 到着(4): rom_bag1 荷物が出てこない／rom_info1 客引きを断る／rom_taxi1 定額55ユーロの確認／rom_train1 レオナルド・エクスプレスの切符。背景 rome-arrival-v2。**入国審査の場面は無い（シェンゲン圏内）**。
  - 街(3): rom_cafe1 ジェラテリア／rom_shop1 おみやげ屋／rom_hotel1 ホテル。背景 rome-street-v2・rome-hotel-v2。
  - 出発(3): rom_dep_ticket1 窓口／rom_dep_platform1 発車標とホーム／rom_dep_train1 車内。背景 rome-departure-v2。**鉄道。チューリッヒは直通ではなくミラノで1回乗り換え**（台詞で「no direct train」「change in Milan」）。
  - 発車標の中身は背景に描かれていないので、別素材 `rome-departure-board-strip.png`(2コマ、ミラノ行きのホーム欄が点滅)を `prep_rome_board.py` で作り、rom_dep_platform1 にだけ重ねる(art.js の fx strip)。時刻は「--:--」、ホームは「--」。チューリッヒの行は出さない。
  - 数字は指示にあるものだけ：forty euros(客引き)・fifty-five euros(定額)・thirty minutes(空港電車)・about three hours(ローマ〜ミラノ、下調べで確認)・twelve(ベルトの番号、背景の看板どおり)。運賃・最終便・ホーム番号・商品の値段は入れていない。
  - 場所：rombag/rominfo/romtaxi/romtrain・romcafe/romshop/romhotel・romdtick/romdplat/romdtrain。アテネの次の都市として世界マップ(AP/NEI)・旅の骨組みの GROUPS/PLACEGRP/MODEGRP/HOUR/THEME・IMPL(FCO)に追加。チェックモード `tour/rome/?check=1` から10場面すべて選べる。アテネのチェック画面に「ローマへ」のリンク。
  - 人物の絵は既存の仮の絵を流用(話者ごとに声のピッチを変え、`cx` で切り替え)。
- テスト：`tour-src/tests/test_rome094.py` を追加(10場面を最後まで通す・声の切替・発車標の画素・数字の許可表・世界マップ)。`test_rollout057_3.py` の S0 をローマ10場面ぶん(92)に直した。
- **未決（PMへ）**：旅の骨組みの `LEGS`/`ROWS` にローマの便がまだない(アテネと同じ扱い)。ローマ空港の手荷物窓口の細部、ホーム番号が出る正確なタイミングは未確認。
- **参考にしたURL**：`docs/sources.md` の「タスク094」に記載。
- **ルール**：既存場面は変えていない。画面に「復習/テスト/測定」を出さない。未確認の数字は台詞に入れない。マイク・実機の見え方・実機の音は未確認。

## 今回（11/26）タスク098でやったこと（ロンドン全10場面）
- **ロンドン10場面**（`tour-src/lon_data.py`、`data.py` で `lon_data.add(D)`）。新形式（flow2・conv・選択は場面に1回・カード式。失敗時は074の統一ルール）。生成物は `tour/london/index.html`（`build.py` の MAIN_LON）。
  - 到着(4): lon_arr1 セントパンクラスに着く／lon_tube1 地下鉄／lon_info1 案内所／lon_luggage1 荷物預かり。**入国審査の場面は無い（ユーロスターでブリュッセルで済み）**。背景 london-arrival-v1。
  - 街(3): lon_cafe1 コヴェント・ガーデンのカフェ／lon_shop1 おみやげ屋／lon_hotel1 ホテル。背景 london-street-v1・london-hotel-v1。
  - 出発(3): lon_dep_board1 出発案内／lon_dep_ticket1 チェックイン／lon_dep_gate1 保安検査と搭乗口。背景 london-departure-v1。**ヒースロー第2ターミナルから飛行機でリスボンへ**。出発は順に開く(seq)。
  - 出発案内の中身は別素材 `london-departure-board-strip.png`(2コマ、リスボン行が点滅)を `tour-src/art/prep_london_board.py` で作り、lon_dep_board1 にだけ重ねる。時刻は「--:--」、ゲート欄は「Wait in lounge」。
  - 台詞に数字・値段・時刻・ゲート番号は無し。数の言葉は「Terminal Two」だけ。
  - 世界マップ(AP)にロンドンを追加。チェックモード `tour/london/?check=1` から10場面すべて選べる。ローマ⇄ロンドンの点検リンクあり。
- **097・096・099との旅のつなぎ**：097(フランクフルト)・096(チューリッヒ)・099(リスボン)はmainに入っていたので取り込んだ。世界マップは frankfurt⇄london⇄lisbon の道をつなぎ(NEI)、旅の骨組み(AIRP/IMPL/GROUPS/PLACEGRP/MODEGRP/THEME)にロンドンを足した。チェックモードはフランクフルト→ロンドン、ロンドン→フランクフルトのリンクがある。リスボン側の点検画面のリンクは変えていない。
- テスト：`tour-src/tests/test_london098.py` を追加。`test_rollout057_3.py` の S0 をロンドンぶん(112)に直した。
- **参考にしたURL**：`docs/sources.md` の「タスク098」。
- **未確認**：マイク・実機の見え方・実機の音。ターミナル/チェックインのゾーンの割り当ては変わりうる。

## 今回（11/26）タスク090・091でやったこと（アテネ到着4＋街3＋出発3、マイク画像の差し替え）
- **マイク**：`MICBIG_IMG` を同梱の `tour/assets/art/mic-large-v1.png` に差し替え（`window.js`）。表示のタイミング(`.on`)と箱の大きさ(84×119)は変更なし。正方形の絵は `object-fit:contain`(下そろえ)で収めた(`window.css`)。画像が読めないときは従来のコード描画(`declMicPix`)に戻る。
- **アテネ10場面**（`tour-src/ath_data.py`、`data.py` の最後で `ath_data.add(D)`）。すべて新形式（flow2・conv・選択は場面に1回・カード式）。生成物は `tour/athens/index.html`（`build.py` の MAIN_ATH）。
  - 到着(4): ath_immig1・ath_immig2(EES：顔写真と指紋、スタンプなし)・ath_taxi1(客引き→定額)・ath_transit1(地下鉄の空港用切符。**金額は台詞に出さない**)。背景 athens-arrival-v1。
  - 街(3): ath_cafe1(タベルナ)・ath_shop1(おみやげ屋)・ath_hotel1(チェックインと朝食)。背景 athens-street-v1 / athens-hotel-v1。
  - 出発(3): ath_checkin1・ath_depimmig1(出発30分前の優先)・ath_gate1(時刻変更)。背景 athens-departure-v1。**時刻・搭乗口番号・値段は台詞に入れていない**。
  - 数字の例外は2つだけ：taxi の「forty euros」（PM指示の定額）と depimmig の「thirty minutes」（指示の場面設定）。
  - 場所：aimmig/ataxi/ametro・acafe/ashop/ahotel・acheck/adepimm/agate。ロヴァニエミ(072)の次の都市として世界マップ(`world/index.html` の AP/NEI)・旅の骨組みの GROUPS/PLACEGRP/MODEGRP/HOUR/THEME・IMPL(ATH)に追加。
  - チェックモード：`tour/athens/?check=1` から10場面すべて選べる。ロヴァニエミのチェック画面に「アテネへ」のリンクを追加(`check.js` の `/*CHKX*/`)。
  - 人物の絵はアテネ専用がなく、既存の仮の絵を流用している（客引き・運転手は話者ごとに `cx` で切り替え）。ホテル名・店名は出していない。
- **未決（PMへ）**：旅の骨組みの `LEGS`/`ROWS`（30日表）にアテネの便がまだない。旅モードから飛行機でアテネへ行く道はない（世界マップと点検モードから入る）。また `LEGS.star` は088の統一ルート（ロヴァニエミの次がアテネ）と食い違ったまま。既存テスト(13区間など)を壊さないため触っていない。決めてもらったら表を直す。
- **参考にしたURL**（2026-11-26確認、`docs/sources.md` にも記載）：https://www.aia.gr/en/traveller/international-travellers ／ https://www.mfa.gr/ireland/en/new-eu-digital-entryexit-system-takes-full-effect-on-the-10th-of-april-2026/ ／ https://www.mfa.gr/missionsabroad/en/ireland-en/news/greece-to-start-using-eu-digital-entryexit-system-on-12-october-2025.html
- **ルール**：既存場面の台詞・流れは変えていない。画面に「復習/テスト/測定」を出さない。未確認の数字は台詞に入れない。マイク・実機の見え方・実機の音は未確認。
- テスト：`tour-src/tests/test_athens090.py` を追加。既存テストのうち、057系(flow2の場面数にアテネを含めない)・072(MODEGRPの文字列)・065(NEIの文字列)を、アテネ追加に合わせて直した。

## 今回（11/26）タスク093でやったこと（アテネ背景 v1→v2 差し替え）
- 背景4枚を v2（実写真を下絵に描き直した版）に差し替えた：`athens-arrival-v2`（到着4場面）・`athens-street-v2`（街2場面＝cafe/shop）・`athens-hotel-v2`（ath_hotel1）・`athens-departure-v2`（出発3場面）。置き場所は v1 と同じ `tour/assets/art/`（v1 は削除せず残した）。台詞・流れ・場面の順番・チェックモードの出し方は変えていない。変更は `tour-src/art.js` の `ART.ath*` だけ（生成物の `tour/*/index.html` は build.py で作り直し）。
- **v2 は構図が変わったため、配置を直した**（1536×960 の座標）：
  - 到着(ath_immig1・2)：窓口が3→5つ(6〜10番)になり、中央(8番)は x=769 のまま。カウンター上面が y=648→585。入国審査官の切り位置 clip 648→585、top を 63px 上へ(immig1 522→459・immig2 512→449)、吹き出しの予備位置 y480→417。
  - 街 cafe：タベルナが右→左の戸口(x30〜240)になった。店員を (1112,800) → (150,775) へ。
  - 街 shop：左の家の戸口が無くなり、おみやげの壁が右(x1212〜)になった。おみやげ屋の人を (271,780) → (1140,915) へ。
  - ホテル：v2 は手前が一面のベッド(y745〜)で床がない。ルル・キング・フロントの人の足もとを y=900 → 752（ベッドの奥の縁）へ。x は変更なし。
  - 出発 checkin：受付が3カウンター→1本の長い受付になり、上面が y=612→595。係員を x768→775（看板「123」と「eTicket」の隙間）、top 490→473、clip 612→595、吹き出しの予備位置 (768,450)→(775,433)。
  - 到着のタクシー・地下鉄・出発の出国審査・搭乗口(athtaxi/athmetro/athdep)と、ルル(x700)・キング(x836)の足もと y=884 は、v2 でも重ならず床の上なので変更なし。
- MOVES/STOPS の札と区間番号の札は、窓口の「線を引く地図」(`artRoute`)だけで描かれ、アテネの10場面には出ない。マイク(`.declmic`)はステージ右下に固定の別部品で、v2 でも置き去りにならない（右下は受付・床・壁で、人物と重なるのは到着のタクシー運転手(x1250)の左はしだけ。v1 のときと同じ位置関係）。
- テスト：`test_athens090.py` を v2 に更新（背景の対応・1536×960・配置の値の確認を追加。65 OK）。`test_eikaiwa068.py`・`test_gasshuku078.py` は「既存の ART が変更前(HEAD)と同じ」を見るガードで、意図して変えたアテネの `ath*` を除外に追加した（過去の nroom・ticket と同じ扱い）。
- 変更前(HEAD)から落ちていて今回の変更と無関係のテスト：`test_people047`（PM同梱の `nbo-bag1-traveler-preview.png` が必要）・`test_departure054`（085 の cabinQ の期待値が古い）・`test_time032`（空の昼夜）・`test_trip030`。
- 実機の見え方・マイク・音は未確認。参考にしたURL：なし（素材は同梱パックのみ）。

### 台詞全文（アテネ10場面）
### ath_immig1
- 係員: Hello, hello! A Japanese passport? No automatic gate for you today. Come to the window, please!
  - ルル/キング: Hello. Thank you. Here I come.
- 係員: Hat off, sunglasses off, please! I need to see your face. And the passport, open at the photo page!
  - ルル/キング: Sorry. Here is my passport.
- 係員: Good, good. Why are you visiting Greece?
  - 選択: We are here for sightseeing. → 係員: Sightseeing! The best reason. We have a lot of old stones here, my friend!
  - 選択: We are traveling around the world. → 係員: Around the world! Wonderful. Greece is a very good stop!
- 係員: And how long will you stay in Athens?
  - ルル/キング: We will stay for a few days.
- 係員: Perfect! Enjoy the sun and the old stones. Welcome to Greece, my friends!
  - ルル/キング: Thank you very much!
### ath_immig2
- 係員: Next, please! This is the new system. First, look at the camera. Straight, my friend, straight!
  - ルル/キング: Like this? Okay.
- 係員: Good photo! Now your fingers. Put them on the glass, please. Flat, flat!
  - ルル/キング: Is this right?
- 係員: Perfect. The machine is happy! Do you know the new system? It is called EES.
  - 選択: No, I didn't know. What is it? → 係員: It keeps a digital record of your face and fingers when you come in. Easy!
  - 選択: Yes, I read about it. → 係員: Smart traveler! Then you know the rule.
- 係員: So, no stamp in your passport now. The computer keeps the record, not the paper.
  - ルル/キング: No stamp? That is a little sad.
- 係員: Ha! I know, I know. Many travelers say so. Maybe next time it will be faster. Welcome to Athens!
  - ルル/キング: Thank you. See you!
### ath_taxi1
- 係員: Taxi, taxi, my friend! Good price, good price! Come, come with me!
  - 選択: No, thank you. We will go to the taxi rank. → 係員: Okay, okay, no problem! Have a nice day!
  - 選択: No, thank you. We only take the official taxi. → 係員: Okay, okay. You are smart! Have a nice day!
- 係員: Welcome! This is the taxi rank, the real one. Where to, my friends?
  - ルル/キング: To the city center, please.
- 係員: No problem! Please get in. The luggage goes in the back.
  - ルル/キング: Thank you. It is a fixed price of forty euros to the center, right?
- 係員: Yes, yes, correct! Forty euros to the center, a fixed price. No surprise, my friend!
  - ルル/キング: Good. Thank you for telling us.
- 係員: Sit back and relax. Welcome to Athens!
  - ルル/キング: Thank you. Efharisto!
### ath_transit1
- 係員: Hello, hello! You look lost, my friends. Can I help you?
  - ルル/キング: Yes, please. We want to go to the city by metro.
- 係員: Great choice! Look at the machine. There are many tickets. Which one do you want?
  - 選択: Which one is the airport ticket? → 係員: This one! Many people choose the wrong one, so you are smart to ask!
  - 選択: I want the cheapest ticket. → 係員: No, no, no! The cheap city ticket does not go to the airport. You need the airport ticket!
- 係員: Press the button for the airport ticket here. Then pay, and take your ticket.
  - ルル/キング: This button? Okay. Can I pay by card?
- 係員: Yes, a card is fine. The machine will tell you what to do. Easy, easy!
  - ルル/キング: Thank you. Which way is the train to the city?
- 係員: Follow the signs for the metro! The train comes soon. Have a good trip, my friends!
  - ルル/キング: Thank you very much. Bye!
### ath_cafe1
- 係員: Yia sas, my friends! Come, come! You look hungry!
  - ルル/キング: Yes, we are. What do you recommend?
- 係員: Gyros! Everybody loves it. Meat, tomato, onion, and pita, all together. Here, or to go?
  - 選択: We'll eat here, please. → 係員: Wonderful! Fresh and hot, coming right up!
  - 選択: To take away, please. Could you wrap it? → 係員: Of course! I wrap it nicely, no problem!
- 係員: Anything else? Try the loukoumades! Little fried sweets with honey. Very good!
  - ルル/キング: Sounds nice. We will try the loukoumades too.
- 係員: Excellent choice! Everything is almost ready. Please wait just a little.
  - ルル/キング: Thank you. It smells so good.
- 係員: Enjoy, enjoy! Come back again, my friends!
  - ルル/キング: We will. Thank you!
### ath_shop1
- 係員: Welcome, welcome! Look, touch, smell! Everything is made with love!
  - ルル/キング: Thank you. We like your sandals. Can we try a pair?
- 係員: Of course! Leather sandals, very comfortable. Try this pair. How do they feel?
  - 選択: They fit well. This size is good. → 係員: Perfect! Greek feet, I think!
  - 選択: They are a little tight. Do you have a bigger size? → 係員: Of course! Wait, wait, I bring the bigger ones!
- 係員: Good, good. Now look here. Mastic soap, and natural cosmetics. Very Greek!
  - ルル/キング: They smell nice. What is mastic?
- 係員: Mastic comes from a tree on a Greek island. We use it in sweets, and in cosmetics. Very special!
  - ルル/キング: Interesting. How much are the sandals?
- 係員: The price is on the little tag, my friend. And for two pairs, I make you a better price. Okay?
  - ルル/キング: Okay. We will think about it. Thank you!
### ath_hotel1
- 係員: Good evening, and welcome to Athens! Do you have a reservation?
  - ルル/キング: Yes, we do. Here is my passport.
- 係員: Perfect! I make your check-in, one moment! Please sign here.
  - ルル/キング: Here you are. Thank you.
- 係員: Done! Your room has a beautiful view of the Acropolis. You will love it, I promise!
  - ルル/キング: Wonderful! What time is breakfast tomorrow?
- 係員: Breakfast is in the restaurant, early in the morning. Do you prefer the restaurant, or your room?
  - 選択: We'll have breakfast in the restaurant. → 係員: Good choice! Fresh bread, fresh fruit, and good coffee!
  - 選択: Could we have breakfast in our room? → 係員: Of course! Just tell me tonight, and I arrange everything.
- 係員: Enjoy your stay, my friends! If you need anything, call me!
  - ルル/キング: Thank you. Good night!
### ath_checkin1
- 係員: Hello! Passport and ticket, please. Let's go, let's go!
  - ルル/キング: Here you are.
- 係員: Thank you. You want to check this bag, yes? Put it on the belt, please.
  - ルル/キング: Yes. Just this one suitcase.
- 係員: Good! Now, window seat, or aisle seat?
  - 選択: A window seat, please. → 係員: Window! You will see the clouds!
  - 選択: An aisle seat, please. → 係員: Aisle! Easy to stand up and walk!
- 係員: Here is your boarding pass. Now listen to me, my friends: passport control takes time today. Please go early!
  - ルル/キング: Is the line long today?
- 係員: It can be very long! Don't take your time. Go now, go, go!
  - ルル/キング: I see. We will go right now. Thank you!
### ath_depimmig1
- 係員: Next, next! Passport and boarding pass, please!
  - ルル/キング: Here you are. Our flight leaves in thirty minutes.
- 係員: Thirty minutes? Oh my! The line is long today. What do you need?
  - 選択: Is there a priority lane, please? → 係員: A priority lane? Not always, my friend. But your flight is soon, so I help you. Come, come!
  - 選択: We are in a hurry. Can we go first, please? → 係員: I understand, I understand. Okay, okay, come with me, quickly!
- 係員: This way! Please stand here. Passport open at the photo page.
  - ルル/キング: Thank you so much.
- 係員: Camera, please. Then your fingers. Fast, fast! Good!
  - ルル/キング: Okay. Is that all?
- 係員: All done! Now walk fast, but don't fall! Go, go, go!
  - ルル/キング: Thank you! Goodbye!
### ath_gate1
- 係員: Attention, my friends! Your flight has a change. The time is different now!
  - ルル/キング: Oh no. What is the new time?
- 係員: The flight leaves later than before. Please look at the screen. The new time is there. Very clear!
  - ルル/キング: Thank you. And the gate? Is it the same?
- 係員: The gate changed too! Please check the board. Do you want me to show you?
  - 選択: Yes, please show us the way. → 係員: Of course! Come, I show you. Follow me!
  - 選択: No, thank you. We will check the screen. → 係員: Good, good! The board is right there. You are very quick!
- 係員: Don't worry. You have time. Sit, drink some water, relax!
  - ルル/キング: Thank you. We will wait here.
- 係員: I call everyone when we board. Please listen for the announcement!
  - ルル/キング: Okay. Thank you very much!

## 未決・考え中
- ナイロビ・ドーハまで遊んで「飽きてきた」。どの国も入国審査・手荷物受け取りなど同じ場面が続くため。対策案は 005。どうするかは未決定。
- 強化合宿の作り直しの方向は未決定（006）。006 の e（開けない「発音教室」画面と古い合宿の整理）はキングの判断待ちで、まだやっていない。
- Word Battle（英単語→日本語3択）と Meaning!（日本語で答え合わせ）の実物の置き換えは別依頼（置き換え先の設計が先に必要）。
- 未決定のまま触っていないもの：イベント発火確率、飽きサインの定義、先に作る券、5,000語の配り方、出発の月、29日目の中身。
- 設計図の「キングが決めること7つ」のうち、先に作る券（クロの案：oneworld）、5000語の配り方、出発の月、「はじめから」で消す範囲、券の選び直しの可否は、まだキングの返事が記録に残っていない（`docs/world-tour-design.md` 末尾）。
- 新しい画面の提案（日にち表示・記録帳のお金・アルバム・読む場面・聞く場面）を受けるか。
- 「できていない流れ」23件のうち、どこまで直したかの最新の再確認（設計図は 6090947 時点）。
- マイクの動作は実機でしか確認できない。実機で確認できるまで「未確認」。
- 湾岸の空域制限（2026年2月末〜）の最新状況。便・時刻・金額は作る直前に公式で再確認。

## 次の候補
1. 「できていない流れ」の①②③（トップをオープニングに／世界マップ⇄世界一周編の入口と戻り口／ナイロビの出発・機内・ドーハ到着までの接続）。
2. 窓口（聞き取り→おすすめ→購入）の新しい会話約10本と、新しい見た目2つ（▶で複数選択、係員が線を引く地図）。見た目は作る前に提案して確認を取る。
3. 「飽きてきた」への対策案を出す（同じ場面の繰り返しを、国・空港の規模ごとに変える）。キングの了承を取ってから。
4. 3周目15空港・4周目8空港の素材集め（作る順が近づいたら）。

## ファイルの案内
| ファイル | 中身 |
|---|---|
| `CLAUDE.md` / `AGENTS.md` | 最初に読む入口 |
| `docs/rules.md` | プロジェクト指示文＋キングの決定（守るルール） |
| `docs/world-tour-design.md` | 世界一周編 全体設計図 第2版の要点（ルート・30日・窓口・分岐・5000語・できていない流れ23件） |
| `docs/materials/event-materials.md` | イベント素材集（20空港・実在の出来事524件、行ける51空港の表、賢者のアドバイス81件、船旅との比べ） |
| `docs/sources.md` | 参考にしたURL |

## まだこのリポジトリに入っていないもの
- **ルール案の全文**（claude.ai 上のドキュメント「空港えいご物語 世界一周編 ルール案」、2026-11-11作成）。要点（運賃の決まり方・大陸のくくり・区間数・日付変更・乗り遅れ・手数料・旅の組み方・体験談から拾った教訓）は `docs/world-tour-design.md` に反映済みだが、全文のコピーはない。claude.ai の画面からMarkdownで書き出して `docs/` に置けば完全になる。
- **設計図の元アーティファクト**（見た目つきの版）。内容は `docs/world-tour-design.md` に書き起こしてある。
- 素材集の「機種・一時帰国・ラウンジ・会話の種・最後の点検」の各節は未作成（3周目の調査のときに足す予定）。
- シート「空港一覧」（素材の列）。素材集の件数表とは別に管理されていた。
- キング本人の好みや決定のうち、この計画に関係しないもの（このリポジトリは公開なので入れない）。

## 参考にしたURL
`docs/sources.md` を参照。

## 今回（11/21）タスク051でやったこと（ナイロビ到着まわりの新背景）
- SIM（art id `simshop`）・タクシー（`nairobi` の差し替え）に新しい背景。回転台とOPEN看板の strip アニメは汎用部品 `artStrips`（`art.js`。`strips:[{img,x,y,n,fw,fh,step}]`）。SIMとタクシーに旅行者2人ずつ。
- 新しい場所「ホテルの部屋」`hroom`（`nbo_room`。読み上げ＋表示だけ・v 空・完了条件に入らない）。tour だけ `lockedPlace` を「場面の数が空の場所は飛ばして次を開く」に補正。TV画面の矩形は `ART.nroom.tv` に記録（未使用）。
- 詳細・数値・未確認は `docs/pm/deliverables/051-nairobi-arrival-backgrounds-report-v1.md`。確認は `tour-src/tests/test_arrival051.py`。

## 今回（11/22）タスク061でやったこと（カフェ試作 nbo_java1 の新しい会話の流れ）
- この場面だけ（`d.flow2=1`）：店員が英語 → 日本語の単語カードで1回選ぶ（カード払い／現金／M-Pesa）→ 見本の英語が音声だけ → カンペ → 間違えたら自動おてほん→言い直し（おてほんボタンなし）→ 発音の数値なし（店員の反応で返す）→ 支払いの演出（払ってコーヒーとケーキが出る）。M-Pesa は「What is M-Pesa?」と聞いて、短い説明のあと支払い。
- 実装：`tour-src/cards.js`・`cards.css`（新規）、`data.py` の nbo_java1、`build.py` の SHARED。確認は `python3 tour-src/tests/test_flow061.py`（30項目）と `test_conv053.py`。報告と「クロが決めたこと」は `docs/pm/deliverables/061-cafe-flow-impl-report-v1.md`。
- 裏の反応時間→持ち越し→夢（053）は継続（shillings だけ。iced・slice の計測は選択がなくなったため外れた）。ルルの代行回数・ポイント・スパルタ教室は未決定のため入れていない（詰んだときは既存ヘルプ）。
- 未確認：実機のマイク・声・見え方。参考にしたURL：なし（新しい外部URLは使っていない）。

## 今回（11/24）タスク065でやったこと（ロヴァニエミ到着まわり）
- 新しい到着のまとまり `rvn_arr`（入国審査・手荷物・到着ロビー・無料Wi-Fi・バス乗り場 × 各2場面）と新ページ `tour/rovaniemi/`。台詞は `tour-src/rvn_data.py`、場所・背景・音は `build.py`、旅程は `trip.js`（10日目・両ルート）。到着ロビーだけ実画＋オーロラstrip（`art.js` の `rvnlobby`）。
- 詳細・数値・要確認（指示書が見当たらない／oneworldの入国審査／23時／Wi-Fi名が公式で未確認／バス8番の扱い／tour/assets未公開）は `docs/pm/deliverables/065-rovaniemi-arrival-report-v1.md`。確認は `tour-src/tests/test_arrival065.py`。

## 今回（11/24）タスク072でやったこと（ロヴァニエミ第2弾：滞在＋出発）
- 新しいまとまり `rvn_stay`（村の広場・郵便局・サンタ・トナカイ×各2）と `rvn_night`（ホテルのオーロラ待ち×2）と `rvn_dep`（チェックイン・保安・ギフトショップ Napapiirin Lahja・Ahkio・ゲート×各2）。両ルート11日目に滞在、oneworld12日目に夜、出発は oneworld13日目・Star12日目。`rvn_night` はStarの旅程に入らずチェックモードから入る。計20場面。台詞は `tour-src/rvn_stay_data.py`、場所・背景は `build.py`、旅程は `trip.js`。
- 実画は村の広場（`ART.rvillage`＝オーロラ・煙・きらめき）と郵便局（`ART.rpostoffice`＝炎）だけ。ほかはコード描画（実画は後続タスクで差し替え）。トナカイは静止のドット絵を背景のコード描画の中に描いた（別素材なし）。ホテルのオーロラ strip は出していない。
- 詳細・全文・数値・PMへの確認事項は `docs/pm/deliverables/072-rovaniemi-stay-departure-report-v1.md`。確認は `tour-src/tests/test_rovaniemi072.py`（194項目）。
- 未確認：実機のマイク・声・音・見え方。参考にしたURL：新しい外部URLなし。

## 今回（11/24）タスク066でやったこと（ロビーを通常版に・ショータイムはプールサイド）
- ホテルのロビー（`hsong`）は受付スタッフの案内の3択（ショータイム／プール／Balcony Bar。英文だけ）。ショータイムを選ぶと別場面のプールサイド（背景 `npool`）で歌う（歌手は高さ250）。ロビーの真ん中で歌う060の形は廃止（素材と `nsong` 設定は残置）。
- プールサイドの照明ストリップは、テーマ曲が鳴っているあいだは曲の再生位置の拍（`song_data.py` の `beats`）に合わせて点滅、鳴っていないときはゆっくり明滅。
- 指示書 066-lobby-showtime.md は届いていなかったため、案内の英文・「プール」「Balcony Bar」の動き（スタッフの一言→選択にもどる）・場面idは私が決めた。詳細・数字は `docs/pm/deliverables/066-lobby-showtime-report-v1.md`。実機（音・見え方）は未確認。
- 参考にしたURL：なし。

## 今回（11/24）タスク068でやったこと（ナイロビの英会話カフェ・予行練習の試作）
- 新場面 `nbo_eikaiwa1`（場所 `eikai`・art id `eikai`）。**チェックモード（`?check=1`）の一覧からだけ入る**。通常は「☕ 英会話」のタブも隠れ、`TOUR_IDS`・到着/空港の完了条件・旅の骨組み（`trip.js`）・セーブの進行に入らない。本編のどこに置くか（お試し券をもらう導入など）はキングが後日決める。`nbo_java` は無変更。
- 絵：背景 `nairobi-eikaiwa-cafe-v1.png`＋別素材3点（ランプ／窓の外の影／湯気。`strips`）。先生（キング制作）は素材の ×0.791（160×285・アフロ幅156px）、中心 x=800・底辺 y=706、**y=648 より下は描かない**（天板で下半身が隠れる）。キング（左）・ルル（右）は `hall-*-back` を 148×248／129×200 に拡大（足もと y=932・影なし）。先生の素材9点（ポーズ8＋宝箱アイコン）は `tour/assets/art/` に入れた（将来の場面用）。
- 実装：`tour-src/art.js`（ART `eikai`、`artSwayZ`＝大きさ指定の揺れ描き、`artNpcSrc`＝名前が `@` で始まる絵は art/ 直下から読む、strips の `over:1`＝人物より手前）、`build.py`（`EIKAI`・MODES `eikai`・`BGS.eikaiK`・`SP.eikai_teacher`）、`tour-src/eikaiwa_data.py`（会話。新規）。
- 会話：先生と5往復（挨拶→飲み物の注文→ミルクの確認→ひとこと雑談→おわり）。日本語の訳は台本にも画面にもない（`words=[]`・`conv=1`＝Word Battle と Meaning! は出ない）。実在の店名・メニュー名なし。自由会話AIなし。
- 確認：`EIKAI_PREVIEW=<teacher-cafe-preview.png> python3 tour-src/tests/test_eikaiwa068.py`（30項目）。報告は `docs/pm/deliverables/068-eikaiwa-cafe-report-v1.md`。`test_departure054.py` の出発まわりの絞り込みに `eikai` を足した。
- 未確認：実機のマイク・声・見え方。並び（キング左・ルル右）は同梱プレビューのとおりで、`docs/rules.md` の「ルルが左・キングが右」とは逆（PM確認待ち）。参考にしたURL：なし（新しい外部URLは使っていない）。

## 今回（11/25）タスク083でやったこと（合宿デモv2：体の高さをそろえる・カード1枚・言えなかったときの流れ・口パーツを出さない）
- ルルの大きさのばらつき: コマごとに体の高さ(頭のてっぺん→足の裏)が違った(素材でコマ1・2=340px、コマ3・4=334px)のが原因。コマごとの倍率を 340÷(foot_y−12) にして、画面での体の高さを全コマで同じにした(足もと・中心も同じ。0.66倍・左下固定は変えない)。
- 1回の合宿=カード1枚(camp_data.CARDS[0]=ill)。選ぶ画面なし。thr のデータは残してある。
- 短文を変更: ill=「Drills are good for my skills.」/ thr=「I can throw it through.」(カードの画像を同梱の新版に差し替え。短文の枠 SENT_BOX=(110,1480,860,300) は新カードの文字を測って決めた)。
- 短文は意味のまとまり(chunks)ごと: ill=「Drills are good / for my skills.」thr=「I can / throw it / through.」→最後に全文1回。
- 言えなかったとき(合宿だけ。build.py が onFail を差しかえ): 単語・全文=自分の声→お手本(自動・ふつうの速さ)→言い直し。3回続けて外れたらルルが代わりに言って先へ。まとまり=2回続けて外れたらお手本をもう一度流して次へ。言えたときは自分の声を流さない。ほかの場面は074のまま。
- 自分の声: camp.js の gsRec*/gsOwn*。端末のメモリだけ。1回鳴らしたら捨てる。通信・保存の命令なし。pa.js(IndexedDB保存)・voice.js(Azure)とは別系統。実機のマイク(音声認識と録音が同じマイクを同時に使えるか。特にiOS)は未確認。
- 口パーツの表示を外した(素材ファイルは残す)。
- テスト: tests/test_gasshuku078.py(58項目。偽のマイク・録音・通信監視つき)。
- 未決: 実機での録音の同時利用。

## 今回（11/25）タスク081＋082でやったこと（合宿デモの仕上げ。キングの実機感想への対応）
- 081 ルル：通常のルル代用をやめ、**マッチョルルのダンベル・アニメ**に。`tour-src/camp_data.py` の `LULU_FRAMES`（4コマ。ファイル名・画像の大きさ・足もと `foot_y`／`foot_x`）・`LULU_SEQ`（[0,1,2,1]＝1→2→3→2→1…）・`LULU_FRAME_SEC`（0.45）・`LULU_SCALE`（0.66）の1か所。足もとは素材から測った値で全コマそろえる（`test_gasshuku078.py` が同じ式で照合）。`camp.js` の `gsLuluGo` が時間だけでコマ送り（読み上げ中も続く・動きを減らす設定では1コマ目で止まる）。素材16枚は `tour/assets/art/camp/`（今回使うのは dumbbell だけ。exercise／rope／barbell は将来用）。
- 081 大きさ：ルル＝従来の表示の高さ×0.66（基準は従来の計算をそのまま残して出す）。カード＝ステージ幅の55%（`CARD_SHARE`。従来は約46%）。小さい画面（高さが足りない）はステージを画面の高さの58%まで伸ばして幅を確保。ハイライト枠は従来どおり % 指定でカードに追従。
- 081 口パーツ：ルルの頭の上に重ねる。ルルは左下に固定で、口の出入りで位置も大きさも変えない（旧「カラムの高さをルルと口で分け合う」計算は廃止）。口はルルが読む間だけ。
- 082 背景：`tour/assets/art/camp.png`（1536×960・ゴールドジム風・人なし）。`artIdFor`（`build.py`）に `campK→camp` を足し、`ART.camp`（`camp.js`）で既存の画像背景の仕組みに乗せた。紺の手順描画 `BGS.campK` は camp_demo1 だけが使っていたので、背景画が出せないとき（読み込み失敗・服の設定が通常でないとき）の保険として残した。
- 変えていない：合宿の流れ・カードの中身（v3）・失敗ルール（074）・口パーツの仕組み。新しい保存キーなし。
- 確認：`python3 tour-src/tests/test_gasshuku078.py`（49項目）。未確認：実機の見え方（ルルの大きさの好み・カードの文字の読みやすさ・背景の切り取り位置）、実機のマイク・声。参考にしたURL：なし（新しい外部URLは使っていない）。

## 今回（11/25）タスク078でやったこと（合宿＝マッチョルル教室のデモ版）
- 新場面 `camp_demo1`（場所 `camp`）。**チェックモード（`?check=1`）の一覧（「💪 合宿」）からだけ入る**。本編の進行・セーブ・完了の数えに入れず、新しい保存キーなし。入口の仕組み（案B第4項）は未決定のまま。
- 画面：大きなルル（左・078では通常のルルで代用。081でマッチョルルのアニメに置き換え済み＝下の081の節）＋カード（右・1080×1920を1枚ずつ・青い枠で今の単語）＋口パーツ（ルルの真下・読み上げ中だけ）＋今の単語（既存のカンペ表示）。
- 流れ：導入→全単語を1語ずつ2回ずつ→Repeat after me!→1語ずつ→短文（2回→Repeat→丸ごと）→2枚目→締め。発音判定・失敗ルール（074）は既存の `showCue`／`onFail`／`autoRescue` を流用。
- 実装：`tour-src/camp_data.py`（データ）・`camp.js`（進行）・`camp.css`、`build.py` に差しこみ。確認：`python3 tour-src/tests/test_gasshuku078.py`（42項目）。報告は `docs/pm/deliverables/078-gasshuku-demo-report-v1.md`。
- 未確認：実機のマイク・単語1語の判定の感触・声・見え方。同梱の `mouth-open` / `mouth-round` は実寸480×384（ファイル名は160x128）。

## 今回（11/24）タスク074でやったこと（タイトルの3モード・失敗ルール統一・オープニングの語り）
- モード：`PREF.mode`（`kd_prefs_v1` の数値キー。0＝カンペ／1＝耳学＆カンペ／2＝耳学）。出し分けは土台 `dubai/index.html` の `npcHide()`（相手の台詞の文字）・`cueBlind(T)`（自分のカンペ）・`npcMsg()`・`showCue()`（耳学で見本の自動再生）。`tour-src/build.py` の生成で tour／doha／rovaniemi／ending 全ページに入る。台本データは変更なし。
- 失敗ルール：`onFail()`→`failDemo()`（自動おてほん）→3回目 `autoRescue()`（ルルが代行・save.help は減らさない・noteWeak）。`luSayCue()` は手動ヘルプ `useHelp()` と共通。強化合宿（G.camp）だけ従来の assist。061 専用だった `f2Fail`（cards.js）は全場面共通の onFail に統合して削除。
- 数字のスコア（「3/5語 60%」など）は `hideNum()` で強化合宿以外は出さない。
- world：タイトルのコマンド窓にモード選択（`#mSel`）と「せつめいを きく」（`#cNarr`）。「はじめから」→語り（`playOpeningNarration`）→語り終えたら（または「すすむ」）tour/ へ。チャントは `CHANT.narr()` で語りのあいだ一時停止。
- 確認：`python3 tour-src/tests/test_modes074.py`。チェックモード（?check=1）の保存は専用の名前 `chk1:kd_prefs_v1` になる（タイトルで選んだモードはチェックモードへ引き継がない。チェックモードの設定から3モードを確認できる）。
- 未確認：実機の日本語読み上げの声質、実マイクでの3モードの流れ（耳学モードの「お手本→マイク」）。

## 今回（11/24）タスク076＋077でやったこと（プールサイドのショータイム格上げ／ロビーの3択を行き先につなぐ・コードのみ）
- 076：歌手は再生中 [sing1→正面→sing2→正面] を拍ごとに（正面は既存素材 `s-stand-front`・新規素材なし）。GO！のあと呼びかけ "Come on, everybody — sing with me!" を読み上げてから曲。歌詞は `song_data.py` の `SONG_SCENE['lyrics']`（21行・`[開始秒, 行]`）を曲の再生位置に連動して画面下に1行ずつ（英語のみ）。ステージ照明（光の円錐・足もとの光だまり・拍で脈打つキラキラ）は art.js の `artSpot`（`npool` の stage に `spot:1`）。**歌詞タイミングは初版近似・実機調整前提**（直すのは表の秒だけ）。
- 077：ロビーの「The swimming pool」は実在の場面 `nbo_pool1`（art `npoolq`・ルルとキングだけ・聞くだけ型・終わるとマップへ）。「The Balcony Bar」は枠組みのみ（`nbo_bar1`・art `nbar`＝PLACEHOLDER・台本 `BAR_SCENE`）で**背景素材待ち**。有効化は `song_data.py` の `BAR_READY = True` の1か所だけ（背景 nairobi-balcony-bar-v1.png・別ストリップ・座標確定のあと、後続の素材結びタスクで）。それまでは「スタッフの一言→メニューに戻る」。
- 確認：`tour-src/tests/test_showtime076.py`・`test_lobby077.py`・更新した `test_lobby066.py`。詳細は docs/pm/DECISIONS.md の 076・077。
- 未確認：実機の曲と歌詞の同期・照明の見え方・読み上げの聞こえ方・iPhone の自動再生。参考にしたURL：なし。

## 今回（11/25）タスク079でやったこと（英会話カフェ自由会話の実機フィードバック改善・コードのみ）
- 対象：`tour-src/freetalk.js`・`freetalk.css`、`relay/worker.js` の /chat、先生の声（`build.py` の `SP.eikai_teacher`）。台本パート（068）と他の場面は触っていない。
- 聞き取りは continuous＋final の蓄積＋自動再開。送るのは「最後の発話から約2.8秒の沈黙（`FT.silenceMs`）」か「🎤タップ＝言い終わり」だけ。聞き取り中は🎤が脈打ち、先生の考え中は吹き出しに「…」。
- /chat は `{reply, fix, via}`。fix（直した1文・はっきりした間違いのときだけ）があるときは、先生がお手本を読み→本人が言い直し（ゆるい一致・2回合わなければ先生がもう一度お手本を言って進む）→先生が短く受けて reply。fix なし／旧形式の応答は従来どおり。**カフェ（予行練習の場）に限った設計変更（キング決定 2026-11-25）**で、本編の「日常会話は止めない・採点しない」は変えていない。
- 先生プロンプトを強化（具体的な中身に触れる・毎回質問で終えない・同じ言い出しを繰り返さない・出力は `FIX:`／`REPLY:` の2行）。reask・nudge は各8種で、直近に使った文を避ける。
- 先生の声：pitch 1.1 → **0.6**（ほかの最低は r_santa 0.72・ルル 1.35）。
- **中継のデプロイはPM待ち**（`relay/worker.js` が変わった）。確認：`python3 tour-src/tests/test_eikaiwa073.py`（78項目）・`node relay/test/worker.test.mjs`（30項目）。報告：`docs/pm/deliverables/079-freetalk-improvements-report-v1.md`。
- 未確認：実機のマイク（continuous・自動再開・2.8秒の感触）・声の聞こえ方・実際のモデルが `FIX:`／`REPLY:` の形で返すか。

## タスク089（2026-11-26）窓口と宣言場面の分かりやすさ
- 内容と決定は `docs/pm/DECISIONS.md` の2026-11-26。窓口の流れ・マイク・地図の区間番号・再訪の飛ばし方は `tour-src/window.js`（WSTEP・declMic）、台本は `tour-src/window_data.py`（win_decl・win_c1・win_route・win_back）、地図の絵は `tour-src/art.js`（ticket の route）。
- 参考にしたURL：なし（スターアライアンスの決まりの数字は088で確認済みのものをそのまま使用。確認日2026-11-25）。
- PMに確認したいこと：win_c8・win_rec も1周目から外した（流れの図に無かったため）。マイクの素材（PM作成）が来たら `MICBIG_IMG` に入れる。実機のマイクの動きは未確認。

## タスク096（2026-11-26）チューリッヒ10場面（到着4・街3・出発3）
- 前提：到着も出発も鉄道（チューリッヒ中央駅）。到着はローマ発・ミラノ乗り換え。出発はフランクフルト行き直通ICE（乗り換えなし・約4時間。時刻表サイト2つの一致）。シェンゲン圏内なので入国審査の場面は無い。
- 場面：`tour-src/zur_data.py`（zur_arr1/locker1/tram1/info1・cafe1/shop1/hotel1・dep_board1/dep_ticket1/dep_train1）。新形式（flow2・選択は場面に1回・日本語カード）。台詞に数字・値段・時刻・ホーム番号・トラム番号・店名は出さない（例外：切符の窓口の four hours）。生成物は `tour/zurich/index.html`。
- 背景：`tour/assets/art/zurich-{arrival,street,hotel,departure}-v1.png`（PM制作・1536×960）。配置は `tour-src/art.js` の `ART.zur*`。
- 発車標の別素材：`zurich-board-fra-v1.png`（432×44。`tour-src/art/prep_096.py` で生成）を zur_dep_board1 の絵だけに still で重ねる（x=232,y=226）。行き先「Frankfurt (Main) Hbf」とホーム番号9のみ・発車時刻なし。**番号9は物語の中の架空**（背景の9番線の灰色の列車に合わせた。台詞には出さない）。
- つなぎ：旅の骨組み（`trip.js` の AIRP/IMPL/GROUPS/PLACEGRP/MODEGRP/HOUR/THEME）・世界マップ（`rome:['athens','zurich']`・`zurich:['rome']`。ローマ(094)の次がチューリッヒ）・チェックモード（ローマ⇄チューリッヒのリンク、タブは到着4・街3・出発3）。LEGS/ROWS（日ごとの表）にはアテネ・ローマ同様まだ入れていない（PM確認待ち）。
- 確認：`python3 tour-src/tests/test_zurich096.py`。未確認：実機のマイク・声・見え方。店名・ホテル名は出していない（PM確認の点）。
- 参考にしたURL：時刻表（Omio・Trainline）の直通確認は zurich-prep.md（PM・確認日2026-11-26）。公式（SBB/DB）は未確認。

## 今回（11/27）タスク101でやったこと（ホノルル10場面）
- **10場面**（`tour-src/hon_data.py`、`data.py` で `hon_data.add(D)`）。新形式（flow2・conv・選択は場面に1回・カード式）。到着4(hnl_form1 農産物申告書／hnl_bag1 荷物が出ない／hnl_lei1 レイ／hnl_trolley1 ワイキキへ)・街3(hnl_cafe1 シェイブアイス／hnl_shop1 おみやげ屋／hnl_hotel1 ホテル)・出発3(hnl_dep_board1 案内板／hnl_dep_ticket1 チェックイン／hnl_dep_gate1 保安検査)。到着は国内線なので入国審査なし。出発はシドニー行きで出国審査なし。航空会社名・便名・店名・数字は出さない。
- **案内板**：背景の青い板は保安検査の「WAIT TIMES」板で行き先の欄がないため、板の中を「DEPARTURES」の表に描き直した別素材 `tour/assets/art/honolulu-board-rows-strip.png`(916×254・2コマ・1秒ごと)を `tour-src/art/prep_honolulu101.py` で作り、`ART.honboard.strips` で重ねた。時刻「--:--」・ゲート「-」。Sydney の行が光る。
- **事実の更新**：PMメモは「電車はない街」だが、スカイラインの空港駅は2025-10に開業済み(ワイキキにはまだ)。trolley1 の台詞はそれに合わせた。ワイキキ・トロリーは空港に行かない(観光用)。
- 生成：`tour/honolulu/`(`build.py`)。チェックモード `tour/honolulu/?check=1` で10場面すべて選べる。フランクフルトのチェック画面にホノルルへのリンク、ホノルルからフランクフルトへのリンクを追加。
- **100との接続(未)**：タスク100(ニューヨーク)がmainにないので、世界マップにホノルルの点だけ追加(`NEI honolulu:[]`・道なし)。ニューヨーク出発 nyc_dep_* の後につなぐのは100のあと。ROWS(30日表)・LEGS は触っていない。
- 人物の絵は既存の仮の絵の流用。実機(マイク・音・見え方)は未確認。申告書が紙か画面かは未確認(台詞は「this form」)。
- テスト：`tour-src/tests/test_honolulu101.py` を追加(68項目)。`test_rollout057_3.py` のflow2場面数にホノルル10を加えた。
- 参考にしたURL：`docs/sources.md` の「タスク101」。

## 今回（11/26）タスク097でやったこと（フランクフルト10場面）
- **10場面**（`tour-src/fra_data.py`、`data.py` で `fra_data.add(D)`）。新形式（flow2・conv・選択は場面に1回・カード式）。到着4(fra_arr1・fra_bakery1・fra_tram1・fra_info1)・街3(fra_cafe1・fra_shop1・fra_hotel1)・出発3(fra_dep_board1・fra_dep_ticket1・fra_dep_train1)。鉄道で着いて鉄道で出る。入国審査なし。
- ロンドンは直通でなく、ブリュッセルまでICE→ユーロスターで乗り換え(info1・出発3場面)。りんご酒は聞くだけ、頼むのはりんごジュース(cafe1)。台詞に数字・€・$なし。
- **発車標**：背景に中身がないので、別素材 `tour/assets/art/frankfurt-board-rows-strip.png`(2692×118・2コマ)を `tour-src/art/prep_frankfurt097.py` で作り、`ART.frafboard.strips` で重ねた。時刻は「--:--」、ホームは「-」(未確認の数字を入れない)。
- 生成：`tour/frankfurt/`(`build.py`)。チェックモード `tour/frankfurt/?check=1` で10場面すべて選べる。アテネのチェック画面に「フランクフルトへ」のリンク。
- **096との接続(未)**：チューリッヒ(096)がmainにないので、世界マップにフランクフルトの点だけ追加(`NEI frankfurt:[]`、道なし)。096が入ったら `zurich↔frankfurt` の道と旅の骨組み(`LEGS`/`ROWS`)を足す。
- 人物の絵は既存の仮の絵の流用(話者ごとに `cx` で切り替え)。実機(マイク・音・見え方)は未確認。
- テスト：`tour-src/tests/test_frankfurt097.py` を追加。`test_rollout057_3.py` のflow2場面数をフランクフルト10を含めて92に更新。
- 参考にしたURL：`docs/sources.md` の「タスク097」。


## 今回（12/01）タスク103でやったこと（シンガポール10場面）
- **10場面**（`tour-src/sin_data.py`、`data.py` で `sin_data.add(D)`）。新形式（flow2・conv・5往復・語5つ・選択は場面に1回・日本語のカード）。到着4(sin_immig1 SG Arrival Card・sin_immig2 列と自動ゲート・sin_customs1 税関・sin_mrt1 MRT)・街3(sin_hawker1 ホーカー・sin_street1 マリーナベイで写真・sin_hotel1 ホテル)・出発3(sin_dep_checkin1・sin_dep_board1 出発案内板・sin_dep_gate1 搭乗口の保安検査)。雰囲気は「てきぱき・短い文・Can!」。税関の係員だけ、やさしい言い方のまま決まりにはきびしい。
- **台詞に出していないもの**（指示書どおり）：航空会社名・便名・運賃・罰金額・値段・時刻・搭乗口の番号・手数料の金額・出発ターミナル。台詞に数字(0〜9)・€・$・%は1つもない。店名は出していない(ホーカーは一般名)。ホテル名は台詞に1回だけ「Mandarin Oriental, Singapore」(フロントの最初の一言)。他の都市はホテル名を出していないので、**PM確認の点**。
- **公式で再確認したこと**(`docs/sources.md`「タスク103」)：SG Arrival Card は無料・到着前3日以内・ICAのウェブサイトかMyICAアプリ。出していない人は出してから列に並び直す。自動ゲートは国籍を問わず全員の外国人旅行者が使える(国の条件は台詞に入れない)。ガム(歯科・医療用の承認品だけ例外)と電子タバコは持ち込み禁止。チャンギのT1〜T3は搭乗口で保安検査(T4は出国のあと)。T1〜T3はパソコンを別のトレイ・液体はトレイに別に出す。MRTは飲食禁止(水も)。**ターミナルは台詞で断定していない**。
- **出発案内板**：出発の背景には板の枠がなく、壁のガラスに薄い黄色の四角が4つあるだけだった。そこで板まるごとを別素材 `tour/assets/art/singapore-board-bkk-strip.png`(744×128・372×128の2コマ)として描き、`tour-src/art/prep_singapore103.py` で作った。`ART.sinboard.strips` で(56,540)に重ねる(蘭の鉢より左、左の黄色い四角を隠す)。クアラルンプール/バンコク/ジャカルタ/香港の4行、時刻は「--:--」・搭乗口は「-」(未確認の数字を入れない)。2コマ目でバンコクの行が光り▶が出る。等幅で描いて2倍の点(粒2px)。
- **背景**：同梱の4枚(`singapore-arrival-v1/street-v1/hotel-v2/departure-v1.png`・1536×960、加工なし)。ホテルはv2。人物は既存の仮の絵の流用(営業中の絵が届いたら `art.js` の `ART.sin*` の `npcS` を差し替える)。ホーカーの背景は指示書どおり街(ベイ)の絵。
- **102(シドニー)との接続(済)**：世界マップに点と道(`sydney:['honolulu','singapore']`・`singapore:['sydney']`)、`trip.js` にSIN(AIRP・IMPL・GROUPS・PLACEGRP・MODEGRP・HOUR)、チェックモードはシドニー→シンガポールのリンク(シンガポール側はシドニーへ戻る)。バンコク(104)が先にmainに入っていたので、**シンガポール⇄バンコクの道も足した**(`singapore:['sydney','bangkok']`・`bangkok:['singapore']`)。チェックモードもシンガポール⇄バンコクで行き来できる(バンコク側の「前の寄港地」リンクをシドニーからシンガポールに直した)。日ごとの表 `LEGS`/`ROWS` は他の新都市と同様まだ入れていない(PM確認待ち)。
- 生成：`tour/singapore/`(`build.py`)。チェックモード `tour/singapore/?check=1` で10場面すべて選べる。最後の場面(搭乗口)が終わると世界マップへ。地図の色は赤系(#a01c28)。
- 声(127 Azure)：mainのタスク127(声の対応表)に合わせ、場面IDの国の判定(`voice_data.py`・`azvoice.js`)に `sin` を足した。シンガポールの話者10人(`sg_*`)すべてに声が付く(`127-voice-speakers.md` は build が作り直す)。絵の性別と声の性別が違う話者に ⚠ が6人(案内係・駅・屋台など)。人物の絵は仮の流用なので、絵が決まったときにPMが表か絵を直す。
- 音：`K.sin`(ゆったりした五音の音階と低い背景音。シャカシャカした高い音なし)。実機の音は未確認。
- テスト：`tour-src/tests/test_singapore103.py` を追加(100項目)。既存テストへの影響は下の「テスト」を参照。
- 未確認(実機)：マイク・声・音・小さい画面での見え方。ホーカー・ホテルの細部は創作。
- 次の候補：①(バンコクとの接続は済) ②日ごとの表 `LEGS`/`ROWS` へのホノルル・シドニー・シンガポールの追加(PM確認) ③ホテル名・店名を台詞に出す方針のPM確認 ④人物の専用の絵。
- 参考にしたURL：`docs/sources.md` の「タスク103」。

## 今回（11/27）タスク102でやったこと（シドニー10場面）
- **10場面**（`tour-src/syd_data.py`、`data.py` で `syd_data.add(D)`）。新形式（flow2・conv・5往復・語5つ・選択は場面に1回・日本語のカード）。到着4(syd_immig1 SmartGate・syd_immig2 ゲートと窓口・syd_quarantine1 検疫・syd_train1 空港の駅)・街3(syd_cafe1・syd_shop1・syd_hotel1)・出発3(syd_dep_checkin1・syd_dep_exit1・syd_dep_gate1)。雰囲気は「明るく気さく(G'day・No worries)」。検疫の係員だけ、やさしいが決まりにはきびしい。
- **台詞に出していないもの**（指示書どおり）：航空会社名・便名・運賃・罰金額・商品の値段・時刻・搭乗口の番号・駅アクセス料や最低チャージの金額。台詞に数字(0〜9)・€・$は1つもない。店名・ホテル名・個人名も出していない。
- **指示書と実際の食い違い（PM確認の点）**：指示書は「出国の機械のあとに保安」だが、シドニー空港T1国際線は**保安検査が出国(パスポート)より先**に並ぶ配置に変わっている(公式・docs/sources.md「タスク102」)。実際に合わせて、保安→出国の順にし、1場面(syd_dep_exit1)の中で係を保安→出国に切り替えた(`cx`)。チェックインの係も「保安、そのあと出国」と案内する。
- **検疫と探知犬**：検疫は「係員との会話だけ」で成立(全部申告→チョコとビスケットは大丈夫→干し柿は預かるが、申告したので問題なし)。犬は台詞で「ときどき荷物のそばを通る。ふつうのこと」と触れるだけで、犬の絵に頼らない。犬の絵が届いたら、`art.js` の `ART.sydquar` の `strips` に1行足すだけ(絵が読めなくても場面は落ちない)。いまは犬の素材名を参照していない(404なし)。
- **探知犬(タスク129・2026-12-02)**：`tour/assets/art/sydney-dog-strip.png`(1424×140・8コマ・背84px=中サイズで確定・変更しない)を `ART.sydquar.strips` に `{x:862,y:758,n:8,fw:178,fh:140,step:0.6}` で追加。嗅ぐ×6→座る合図×2のループ(4.8秒)。ヘッドレスで8コマとも描かれることを確認。実機の見え方は未確認。台詞は犬の絵に頼らない(変更なし)。
- **出発案内板**：背景に中身がないので、別素材 `tour/assets/art/sydney-board-sin-strip.png`(620×114・2コマ)を `tour-src/art/prep_sydney102.py` で作り、`ART.syddgate.strips` で(206,396)に重ねた。メルボルン/シンガポール/オークランド/ロサンゼルスの4行、シンガポールの行が2コマ目で光る。時刻は「--:--」、搭乗口は「-」(未確認の数字を入れない)。等幅フォントで描いて2倍の点にしたドット風。
- **背景**：同梱の4枚(`sydney-arrival/street/hotel/departure-v1.png`・1536×960)。人物は既存の仮の絵の流用。街は右が海なので、ふたりを左(x520/656)に寄せた。
- **101(ホノルル)との接続(済)**：作業中に101(ホノルル10場面)がmainに入ったので、取り込んだうえで接続した。世界マップに `honolulu:['sydney']`・`sydney:['honolulu']` の道(NEI)、旅の骨組み(`trip.js`)にSYD(AIRP・IMPL)・GROUPS・PLACEGRP・MODEGRP・HOUR、チェックモードは ホノルル→シドニー のリンク(シドニー側はホノルルへ戻る)。ホノルル(101)の「シドニー行き出発」から物語としてシドニーの到着につながる。日ごとの表 `LEGS`/`ROWS` には、新しい都市は他と同様まだ入れていない(PM確認待ち)。
- 生成：`tour/sydney/`(`build.py`)。チェックモード `tour/sydney/?check=1` で10場面すべて選べる。フランクフルト⇄シドニーのリンクを追加。最後の場面(搭乗口)が終わると世界マップへ。
- 音：`K.syd`(ゆっくりしたつま弾きと低い背景音。シャカシャカした高い音なし)。実機の音は未確認。
- テスト：`tour-src/tests/test_sydney102.py` を追加(75項目)。既存テストへの影響は下の「テスト」を参照。
- 未確認(実機)：マイク・声・音・小さい画面での見え方。
- 次の候補：①日ごとの表 `LEGS`/`ROWS` へのシドニー・ホノルルの追加(PM確認) ②探知犬の素材(→タスク129で組み込み済み) ③シンガポール(次の寄港地) ④シドニーの到着後の入国カード(デジタル申告に切り替わったら台詞を見直す)。
- 参考にしたURL：`docs/sources.md` の「タスク102」。
## 今回（11/26）タスク099でやったこと（リスボン10場面）
- **10場面**（`tour-src/lis_data.py`、`data.py` で `lis_data.add(D)`）。新形式（flow2・conv・選択は場面に1回・カード式）。到着4(lis_immig1・lis_immig2・lis_bag1・lis_metro1)・街3(lis_cafe1・lis_shop1・lis_hotel1)・出発3(lis_dep_checkin1・lis_dep_exit1・lis_dep_gate1)。台詞に数字・€・$なし、店名・航空会社名なし。
- 前提：飛行機の旅。ロンドンはシェンゲン圏外なので到着は入国審査(EES)あり、出発は免税店のあとに出国審査。日本のパスポートが自動ゲートに行けるかは「聞いて確かめる」形で断定しない(immig1)。
- 背景はPM制作v1の4枚(`tour/assets/art/lisbon-{arrival,street,hotel,departure}-v1.png`)。人物は既存の仮の絵の流用(`tour-src/art.js` の `ART.lis*`)。ホテルの床は細い帯(y904〜)なので3人は y=936 に立たせた。
- 生成：`tour/lisbon/`(`build.py`)。チェックモード `tour/lisbon/?check=1` で10場面すべて選べる。フランクフルトのチェック画面に「リスボンへ」のリンク、リスボンからフランクフルトへ戻るリンク。
- **098との接続(未)**：ロンドン(098)がmainにないので、世界マップにリスボンの点だけ追加(`NEI lisbon:[]`、道なし)・旅の骨組みには `LIS`・場所の鍵・時刻だけ追加。098が入ったら `london↔lisbon` の道と、ロンドン出発(lon_dep_*)の次にリスボン到着が来るつなぎを足す。リスボン最後の場面(lis_dep_gate1)は世界マップへ戻る(次の寄港地ニューヨークの土台)。
- 未確認：実機(マイク・音・見え方)。LIS→JFK の便の実在・便名・時刻(台詞に出していない)。
- テスト：`tour-src/tests/test_lisbon099.py` を追加。`test_rollout057_3.py` のflow2場面数をリスボン10を含めて更新。
- 参考にしたURL：`docs/sources.md` の「タスク099」。

## 今回（12/01）タスク100でやったこと（ニューヨーク10場面）
- **場面**(`tour-src/nyc_data.py`・5往復・単語5・分かれ道1)：到着4=`nyc_immig1`(CBP)/`nyc_bag1`/`nyc_customs1`/`nyc_taxi1`、街3=`nyc_cafe1`(デリ)/`nyc_shop1`/`nyc_hotel1`、出発3=`nyc_dep_board1`/`nyc_dep_ticket1`/`nyc_dep_gate1`(保安検査)。出発はホノルル行きの国内線なので**出国審査の場面は作っていない**(指示書どおり)。
- **台詞に入れていないもの**(指示書どおり・未確認扱い)：運賃・タクシー代・チップの割合・値段・便名・時刻・ターミナル名・航空会社名・店名・ホテル名・数字全般(テストで数字・$・%を禁止)。ESTAの話も入れていない。
- **出発案内板**：背景に行き先の表がないので、別素材 `tour/assets/art/newyork-board-hnl-strip.png`(492×108・2コマ・1秒ごと)を `tour-src/art/prep_newyork100.py` で作り、`ART.nycboard.strips` で重ねた。板の内側(x646–891・y472–579)を4行(各24px・すき間4px)に描き直し、2コマ目はHonoluluの行を光らせる。時刻「--:--」・ゲート「-」。
- **背景**：同梱の4枚(`newyork-arrival/street/hotel/departure-v1.png`・1536×960)。タクシーの場面は車が見える街の背景を使用。人物は既存の仮の絵の流用(座標は画像を見て確認)。
- **099(リスボン)との接続(済)**：作業中に099(リスボン10場面)と125(ホテル背景v2)がmainに入ったので取り込んだうえで接続した。世界マップに `lisbon:['newyork']`・`newyork:['lisbon','honolulu']`・`honolulu:['newyork','sydney']` の道(NEI)とニューヨークの点、`trip.js` に JFK(AIRP・IMPL)・GROUPS・PLACEGRP・MODEGRP(arr/city/dep)・HOUR、チェックモードは リスボン⇄ニューヨーク⇄ホノルル のリンク。リスボン(099)の出発(`lis_dep_*`)の次にニューヨーク到着が来る形(場面IDの連結ではなく、世界マップの道と旅の骨組みでつなぐ。他都市と同じ)。日ごとの表 `LEGS`/`ROWS` は101・102・099と同じくPM確認待ちで未更新。
- 生成：`tour/newyork/`(`build.py`)。チェックモード `tour/newyork/?check=1` で10場面すべて選べる。時刻の切り替えは America/New_York。
- 音：`K.nyc`。実機の音は未確認。
- テスト：`tour-src/tests/test_newyork100.py` を追加(93項目)。`test_rollout057_3.py`(142→152)・`057_4.py`(→182)のflow2場面数、`test_eikaiwa068.py` のART比較(nyc*を除外)、`test_sydney102.py` のホノルルの道を更新。
- 未確認(実機)：マイク・声・音・小さい画面での見え方。CBP・TSA・空港のタクシーの公式ページは、WebSearchの検索結果で内容を確認(ページ本体は開けていない)。
- 次の候補：①`LEGS`/`ROWS` への追加(PM確認) ②ホテルの背景を実在ホテル版(v2)に替える(125の方式。今回の同梱は v1 のみ) ③人物の絵(入国審査官・税関・TSAなど専用)
- 参考にしたURL：`docs/sources.md` の「タスク100」。

## 今回（12/01）タスク104でやったこと（バンコク10場面）
- `tour/bangkok/` を新設(到着4:入国審査2・タクシー・空港電車／街3:船着き場・屋台・ホテル／出発3:税関・チェックイン・無人電車と搭乗口)。台本は `tour-src/bkk_data.py`、形式は新形式(5往復・選択1回・日本語カード)。到着も出発も飛行機(スワンナプーム空港)。**出発先はグアムではなく羽田(帰国便)**(2026-11-27の決定で、1周目からグアムを外した)。
- 出発の順は 税関 → チェックイン → 無人電車(指示書はチェックインが先だが、税金の払い戻しは荷物を預ける前にスタンプが要るので、税関を先にした)。
- 背景は実画4枚(`bangkok-arrival-v1`・`street-v1`・`hotel-v2`・`departure-v1`)。出発案内の行(羽田の枠が点滅)と別棟SAT-1への無人電車(3両・左右に往復)は別素材として重ねる(`tour-src/art/prep_bangkok_overlays.py`)。
- **103(シンガポール)との接続(未)**:103がmainにないので、世界マップはバンコクの点だけ追加(`NEI bangkok:[]`・道なし)。`NEI` に haneda や未登録の singapore を入れると、バンコクが常に開いてしまう/壊れるため。103が入ったら シンガポール⇄バンコク を足し、チェックモードのリンクも直す(今はシドニーに仮のリンク)。
- 最後の場面(bkk_dep_gate1)が終わると世界マップへ戻る。羽田の帰国・エンディングは作っていない(別タスク)。
- `tour-src/window_data.py` のコメントにある旧ルート(13 シンガポール→14 バンコク→15 グアム→16 羽田)は、既存の流れを変えないため触っていない。
- 参考にしたURL: `docs/sources.md` の「タスク104」。
- 未確認: 実機(マイク・音・見え方)。Rabbitカードの件は二次情報(確認レベルC)。

## 今回（12/02）タスク117でやったこと（場所×時間帯ハブ）
- 時間帯の仕組み：`tour-src/tod.js`(判定は既存 `TRIP.hourNow`)・`tour-src/tod_data.py`(ハブ表・挨拶・台詞の出し分け)。ロビー(hsong)は 朝・昼=プール(昼版の絵)／バー閉店、夕・夜=ショー／バー。ほかのハブは全時間帯で同じ。
- 台詞は行ごとに `tod` で言い換え可。挨拶は自動で出し分け(89行)。チェックモードに時間帯ボタン。本編は時間帯で止めない。
- 報告書：`docs/pm/deliverables/117-tod-report-v1.md`、全表：`117-tod-table-v1.md`(`python3 -I tour-src/tod_report.py` で再生成)。
- ロビーの選択肢は2つに(プール・バー)。旧テスト(lobby066/077/077b・bangkok104)は時計固定・`tod` 除外に直した。`test_lobby077b` のバーテンダー描画(77.3%)は変更前から落ちている。
- 次の候補：ロンドンの HOUR 登録、場所移動で時間を進めるか(PM決定)、挨拶の食い違い3か所、safari-night・rovaniemi-hotel-night の夜版。
- 未確認(実機)：マイク・音・小さい画面での見え方。
## 今回（12/02）タスク124でやったこと（旅の安全・断る練習の商人）

- 6都市に商人場面(各1本・2ラウンド×3択)。`tour-src/merchant_data.py`。確率 p=0.30×入場場所2か所、1都市最大1回。`?mr=1`必ず/`?mr=0`なし。
- 決まったこと: 商人だけ確率で出す／ナイロビなし／123との接続は後(差し込み欄 `ADVICE` は空)／一次情報がある都市だけ。
- 未決: 商人の声(1つ決める)。未確認: 実機(マイク・音・見え方)、一次情報URLの私による再確認。
- 次の候補: 123の実装後に忠告文を `ADVICE` へ接続。
- 参考URL・台詞全文: docs/pm/deliverables/124-merchant-report-v1.md
## 今回（12/02）タスク120でやったこと（店番イベント2本）
- `tour-src/shop_data.py` を新設。`nbo_ev_shop1`（ナイロビ雑貨屋・ルルあり）と `rvn_ev_shop2`（ロヴァニエミお土産屋・途中でルルが離れ、キングひとり）。割りこみ（ev）の型で、置き場は SLOTS: マーケットの後／村の広場の後・1回きり。
- build.py に追加: 客のターンの `slow`（失敗1・2回目でゆっくり言い直し、3回目の受け）、`nh`（ルル不在の間ヘルプなし）、ルル不在時の自動救済（客が受ける）。
- 絵: `ART.nzakka` / `ART.rsouv`、店主は `tour/assets/art/npc/`（原本は `docs/materials/120/`）。客は既存NPCの流用。
- テスト: `test_shop120.py`（43項目）。詳細は `docs/pm/deliverables/120-shop-event-report-v1.md`。
- 未確認: 実機のマイク・声・見え方。PMへ: 店名を出すか／客の専用絵／置き場。
## 今回（12/02）タスク132でやったこと（シンガポールの街にカラオケ sin_ktv1）
- 街の4場面目として `sin_ktv1` を1場面追加(103の10場面は変更なし)。前半=受付で部屋を頼む会話(新形式: 5往復・語5つ・選択1回カード式・flow2/conv。台詞に数字・店名なし)、後半=会話が終わったら部屋で Travel Together を歌う(`tour-src/ktv.js`。受付の finishScene の中で `__ktvStart` が呼ばれ、終わるとマップへ)。
- 歌詞枠は横長・会話より大きい文字(32px)・歌い終わった部分から色が変わるカラオケ式。マイク判定・採点・点数なし。ルルは丸かっこの答えを声(say)で答える。「うたう」を押すと伴奏(`tour/assets/song/travel-together-instrumental.mp3`)が鳴る。
- **118のカラオケ部品は main に入っていなかった**ため、指示の仕様どおりの部品を ktv.js に新規で作った(表を渡せば別の曲でも使える)。118が入ったら統合を検討。
- 行タイミング表=`tour-src/ktv_data.py`(21行・初版の概算。数字 t だけ直せばよい)。作り方=`tour-src/art/analyze_travel_together132.py`(歌入り版から伴奏を引いて声の谷を見た)＋手で割り当て。
- 背景=`tour/assets/art/singapore-ktv-v1.png`(1536×960・2px粒・人なし・画面は無地)、動く別素材=`singapore-ktv-lights-strip.png`(天井ライト・夜景のまたたき4コマ)。作成=`tour-src/art/prep_ktv132.py`。下絵=実在のKTV室内写真(Mothership 2018-10「パノラマ・ルーム」: https://mothership.sg/2018/10/kstar-singapore-ktv-themed-rooms )。写真の画素は使わず、配置と空気感をドットで描き直した。店名・ロゴは描いていない。
- 未確認: 実機のマイクは使わない部分だが、実機での伴奏の鳴り方・音量、ルルの声が歌詞のどこで入るか、小さい画面での見え方。
- 次の候補: 行タイミング表を実際に聞いて合わせる(数字だけ)。

## 今回（12/02）タスク116でやったこと（賢者が声を預かる）
- 宣言の声を端末内にだけ録音（`tour-src/dvoice.js`・IndexedDB `kanpe-decl-rec-v1`）。賢者 `sage_1` の水晶が残響で返し、`dream_1` の夢で「預かる」、エンディングで初日と今を聞きくらべ。
- **未決**：同意カード（036）の「声は保存されません」との食い違い（案は `docs/pm/deliverables/116-sage-keeps-voice-report-v1.md`）。決まるまで main へ出さない（ブランチ `task116-sage-keeps-voice`）。
- 未確認：実機のマイク同時使用・Azure経路・9文の自動分割・水晶の絵（仮）。

## 今回（12/02）タスク123でやったこと（世界の友達とスマホチャット）
- 友達13人（国ごと1人。ドーハはKarakの店主）。友達Aのチャットは「次の国B」に着いたとき届き、困りごと・イベントもBで起きる（キング回答）。バンコクの友達は羽田側でお別れのチャットだけ。
- 流れ：友達になる場面→チャット3通（最後に小さな忠告）→返信は声が主（候補タップ・文字は任意・✕でいつでも閉じられる。読んだ時点で先へ進める）→困りごと→友達のイベント。各1回。
- 新規：`tour-src/fr_data.py`（友達・台本・場面37）、`tour-src/chat.js`（チャット画面）、`tour-src/prep_friends123.py`（同梱の絵を高さ210に）、`tour-src/tests/test_friends123.py`。build.py は割りこみ枠・音楽 `K.fr_*` ・ページごとの差し込みを追加。保存キーは `kanpe-friends-v1`。`?fr=off` / `?fr=quiet` あり。
- 出典：`docs/sources.md`「タスク123」。報告：`docs/pm/deliverables/123-friends-chat-report-v1.md`。
- 決まったこと：声の割り当ては未決のため友達の読み上げは従来のまま（test_azure127・test_bangkok104 は fr_ を除外）。ヨガ（ホノルルの友達）は立ったままの3ポーズ。
- 未確認：実機のマイク・音・小さい画面での見え方・友達の声。出典未確認の忠告は sources.md に明記。
- 次の候補：友達13＋困りごと相手12の声の割り当て（PM）／124の商人の `ADVICE` への忠告文の接続／バンコクの友達の置き場／ヨガの公園の絵。

## 今回（12/03）タスク136でやったこと（ルルの声 聞き比べ）
- `?check=1` →「CHECK」→「ルルの声 聞き比べ」（`tour-src/check.js`）。7候補を同じ台詞で聞ける。ゲーム内のルルは Ana・−6% のまま（キングが選ぶまで変えない）。
- 確認: `python3 tour-src/tests/test_voicecmp136.py`。報告: `docs/pm/deliverables/136-lulu-voice-compare-report-v1.md`。未確認: 実機の音。
- 参考にしたURL: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support

## 今回（12/04）タスク137でやったこと（Ana の速い版の聞き比べ）
- 聞き比べページに Ana 速め 1.10／1.15 を追加（全9候補）。キングは声は Ana 継続の方向。ゲーム内のルルは変えていない（速さの本番反映はキングの決定後）。
- 本番反映の方法と、ルルの rate の現状: `docs/pm/deliverables/137-lulu-ana-speed-report-v1.md`。未確認: 実機の音。
- 参考にしたURL: なし（リポジトリの実物で確認）。

## 今回（12/07）タスク143でやったこと（CAの声＋相槌の二重防止）
- 羽田のマイク画面のCA台詞2行（×2場面）を本人の声に（`tour-src/pa.js` の crew()）。吹き出しタップは現行mainですでに本人の声（307組すべて）で、修正なし。端末の声のままなのは放送の行（`nbo_gate2` など。放送の声は127から未決）と、単語バトル・お手本。
- 発音後の相槌は、直後の台詞が相槌で始まるとき省く（`dubai/index.html`・`guam/index.html` の `ackSkip`。世界一周編・ドバイ編282番、グアム38番。一覧 `docs/pm/deliverables/143-ack-skips.md`）。Yes・Thank you・「Oh, close!」は対象外。
- 確認：`python3 -I tour-src/tests/test_task143.py`（`--list` で一覧を再生成）。報告：`docs/pm/deliverables/143-ack-voice-report-v1.md`。
- 未確認：実機（CAの声・相槌を省いたときの間）。参考にしたURL：なし（リポジトリの実物で確認）。
- 次の候補：放送の声の決定（nbo_gate2・機内放送）／Yes・Thank you の前の扱い。

## 今回（12/07）タスク145でやったこと（スタッフ絵バッチ3：チューリッヒ11人・フランクフルト11人）
- 専用絵22点を 3ゾーン法（頭は無加工・胴×0.9・足は一人ずつ解く。f_info のみ腰68%・胴×0.60）で約1.9頭身に整形。作り方 `tour-src/art/prep_npc145.py`、元絵 `tour-src/art/npc145-src/`、出力 `tour/assets/art/npc/n145-*`（頭25px）と `n145h56-*`／`n145h114-*`（場面用。114 は ART_BIG の4人 z_info2・z_shop・z_window・z_board）。
- 配線：`art.js` の ART.zur～・ART.fraf～、`build.py` の SPZ・SPF（`SP[k].png`）、`speaker_gender.py`（SPRITE_GENDER 44点・SPEAKER_ART 22話者）。声の性別との食い違いは0人。
- 確認：`python3 -B tour-src/tests/test_npc145.py`（頭身の実測一覧つき）。報告：`docs/pm/deliverables/145-staff-art3-report-v1.md`。作り直しには `pip install cmudict` が要る（無いと全ページの発音データが欠ける）。
- 未確認：実機の見え方・マイク。参考にしたURL：なし（リポジトリの実物で確認）。

## 今回（12/12）タスク196でやったこと（滞在日の出発を断る場面）
- `tour-src/trip.js` に `stayRefusal/refuseTab/gateRefusal`、台詞データは `tour-src/stayref_data.py`（14都市×4本＋ルル）。出発タブとワールドマップのゲートで断る。保存は `kanpe-stay196-v1` のみ。
- 確認：`python3 -B tour-src/tests/test_stayref196.py`（183 OK）。報告：`docs/pm/deliverables/196-report-v1.md`（判断待ち5件）。
- 未確認：実機の声・見え方、事前生成MP3（Azureの鍵が必要）。参考にしたURL：なし（リポジトリの実物で確認）。
