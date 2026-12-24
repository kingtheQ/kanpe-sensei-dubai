# 空港えいご物語

空港を舞台にした英会話のリハーサルゲーム(試作・私用)。

## 声について

- このゲームは、声を外には保存しません。端末の中に置く声は2つだけです：(1) 旅のはじめと終わりの宣言の声（はじめと終わりを比べるため。ブラウザの IndexedDB `kanpe-decl-rec-v1`。設定の「声の記録を消す」で消えます。外には送りません）。(2) 最初の長距離フライトで機内アナウンスを読んだ声だけは、その便のあいだ、この端末の中（ブラウザの IndexedDB `kanpe-pa-rec-v1`）に置き、食事の場面で流します。外には一切送りません（Azure の経路とは別で、通信するコードがありません）。食事の場面が終わるか、便が終わると消えます。マイクが使えない・許可しない・「こえをださない」のときは、静かに飛ばします。
- 旅のはじめに「1. 遊び方」（声を使って遊ぶ／こえを ださない モード）と「2. 宣言の声を Microsoft へ送るか」を聞きます（2026-12-25）。どちらも設定でいつでも変えられます。文の前の版に答えた人にも、1回だけ出します。旅の記録は消えません。
- 「こえを ださない モード」では、マイクを開きません。声はどこへも送りません（台詞と手紙の文字は、声を作るために送ります）。
- 「声を使って遊ぶ」では、マイクの声を、ブラウザの音声認識で文字にします。ブラウザの種類によって、Google（Chrome）や Apple（Safari）のサーバーに声が送られます。宣言の声を Microsoft へ送らないときは、宣言もこのやり方で聞き取ります。
- 声のほかに送る文字：店員やルルの台詞・AIの返事・友だちの手紙の文字は、声を作るために Microsoft へ送ります（「ルル・あいての こえ」を0にすると送りません）。カフェの自由な会話で話した文字と、友だちの手紙に使う記録（回数と、つまずいた英文2つまで）は、AI（Cloudflare。使えないときは Groq）へ送ります。自由な会話の前に、相手がAIだと1回だけ知らせます。
- プレイヤーが「送ってOK」を選んだときだけ、旅の始めの宣言・旅の終わりの宣言の2つの場面（言い直したときの声も含む）で、声が、発音を調べるために Microsoft Azure に送られます。送らなくても、最後まで同じ物語を遊べます。選びは、設定でいつでも変えられます。
- 同意の画面（ゲーム内）は短い文にしてあります。くわしい内容は、ここに書きます：
  - 送るのは、旅のはじめの宣言・旅のおわりの宣言の2つの場面だけです（タスク238で窓口の読み上げを外しました。いまの窓口は短い返事だけです）。言い直したときの声も送ります。ほかの場面の声は Azure には送りません（ほかの場面では、ブラウザの音声認識が声を文字にします。Chrome なら Google、Safari なら Apple のサービスです）。
  - 送った声を、ゲームは外に保存しません。Microsoft は、リアルタイムの音声→文字では音声をサーバーのメモリ上で処理し、保存しないと説明しています（Microsoft Learn「Data and Privacy for Speech to text」）。
  - 結果は、この端末の中だけに残ります。送らなくても、ゲームは最後まで同じように遊べます。いつでも、設定で変えられます。
- Azure に送るときの合鍵は、Cloudflare の中継が渡します。声は中継を通りません。
- 発音の記録は、各自のブラウザ（localStorage）にだけ残り、ゲームの運営側には集まりません。設定の「声の記録を消す」で、始めと終わりの比べの記録を消せます。

## ページのならび

- `/` : オープニング(`world/`)へ自動で移る。
- `world/` : オープニングと世界マップ。羽田から、グアム・ナイロビ(世界一周編)へ飛ぶ。
- `guam/` : グアム編(時計版)。20空港の現地時刻と日本時間を時計に表示する。天気は Open-Meteo(個人情報なし)から取得し、取れないときは月ごとの平均で表示する。
- `dubai/` : ドバイ編(以前はトップにあった)。世界一周編の元になる本体。
- `tour/` : 世界一周編 賢者・窓口・ナイロビ(到着・空港・出発)。機内の会話を終えると、世界マップの飛ぶ画面をはさんでドーハへ。
- `tour/doha/` : 世界一周編 ドーハ(到着)。
- 空港イベント(2026-12-17): ナイロビ以外の13都市に、空港の寄り道を1都市2か所・4場面(計52場面)。台本 `tour-src/apt_<都市>.py`、説明は `docs/pm/deliverables/airport-events-report-v1.md`。
- `tour/rovaniemi/` : 世界一周編 ロヴァニエミ(到着)。ホテルの夜の流れ(2026-12-15): ロビーのあと▶オーロラ／▶部屋→外のオーロラ(無作為3段階)→ベッドで寝る前の会話(`tour-src/rvnnight.js`・テスト `test_rvnnight.py`)。部屋の絵は `tour/assets/art/rovaniemi-hotel-room-v1.png`(と任意で `rovaniemi-hotel-bed-v1.png`)を置けば差し替わる。オーロラの夜(タスク179): ホテルの夜(`rhotel`)の場面がその日(`rvn_night` の日＝スター10日目・oneworld 12日目。指示書179の「DAY 9」)を終えるとき、夜の1枚の前に全画面のオーロラ(約105秒・タップで次の段階・✕で抜ける・保存なし)。本体は `tour-src/aurora.js`(WebGL。使えないときは静止画)、テスト `tour-src/tests/test_aurora179.py`。点検用の直行口は `?check=1&aurora=1`(静止画は `aurora=fb`)。
- `tour/honolulu/` : 世界一周編 ホノルル(到着4・街3・出発3の10場面。到着は国内線で入国審査なし・出発はシドニー行き)。`tour/frankfurt/` の次(ニューヨーク100との接続は未)。
- `tour/frankfurt/` : 世界一周編 フランクフルト(鉄道の到着・街・出発の10場面。入国審査なし)。`tour/athens/` の次。
- `tour/sydney/` : 世界一周編 シドニー(到着4=SmartGate・ゲートと窓口・検疫・空港の駅／街3／出発3の10場面)。出発案内板の中身は別素材(`tour/assets/art/sydney-board-sin-strip.png`、作り方 `tour-src/art/prep_sydney102.py`)。探知犬は別素材(`tour/assets/art/sydney-dog-strip.png`・8コマ・背84px・タスク129)を検疫 `sydquar` の strips で(862,758)に重ねた。ホノルル(101)の次。
- `tour/singapore/` : 世界一周編 シンガポール(到着4=SG Arrival Cardと列・自動ゲート・税関(ガムと電子タバコ)・MRT／街4=カラオケ(受付→Travel Togetherを歌う)・ホーカー・マリーナベイの写真・ホテル／寄り道=カラオケボックス(タスク176。入るとルルが選曲を聞き、3曲からテロップ動画＋フルミックス音源で歌う。採点・保存なし。`tour-src/box.js`・`box_data.py`・素材 `tour/assets/song/karaoke-box/`・テスト `tour-src/tests/test_karaoke_box176.py`)／出発3=チェックイン・出発案内板・搭乗口の保安検査の10場面)。出発案内板の中身は別素材(`tour/assets/art/singapore-board-bkk-strip.png`、作り方 `tour-src/art/prep_singapore103.py`)。シドニー(102)の次。
- `tour/lisbon/` : 世界一周編 リスボン(飛行機の到着4・街3・出発3の10場面。到着は入国審査EES・出発は出国審査あり)。ロンドンの次(ロンドン=タスク098がmainに入ったあとでつなぐ)。
- `tour/newyork/` : 世界一周編 ニューヨーク(到着4=入国審査・荷物・税関・タクシー／街3=デリ・みやげ屋・ホテル／出発3=案内板・チケット・保安検査の10場面。出発はホノルル行きの国内線なので出国審査の場面は作らない)。出発案内板の中身は別素材(`tour/assets/art/newyork-board-hnl-strip.png`、作り方 `tour-src/art/prep_newyork100.py`)。リスボン(099)の次・ホノルルとは道でつないだ。
- `tour/maptest/` : テスト用(本編とつながっていない)。都市マップ画面の「道型UI」試作・ニューヨーク。全10スポットを1枚の地図に置き、物語順の道でつなぐ。画面タップでキングとルルが次へ移動し、離れたスポットにスタンプ(最後のあとは最初の状態に戻る)。背景 `tour/assets/art/newyork-map-bg-v1.png`。
- `tour/rome/` : 世界一周編 ローマ(到着4・街3・出発3の10場面。入国審査なし、出発は鉄道)。発車標の中身は背景に描かず別素材(`tour/assets/art/rome-departure-board-strip.png`、`python3 -I tour-src/art/prep_rome_board.py` で生成)を重ねる。点検: `tour/rome/?check=1`、テスト: `tour-src/tests/test_rome094.py`。
- `tour/london/` : 世界一周編 ロンドン(到着4・街3・出発3の10場面。ユーロスターでブリュッセル経由の到着なので入国審査なし、出発はヒースロー第2ターミナルから飛行機でリスボンへ)。出発案内の中身は背景に描かず別素材(`tour/assets/art/london-departure-board-strip.png`、`python3 -I tour-src/art/prep_london_board.py` で生成)を重ねる。点検: `tour/london/?check=1`、テスト: `tour-src/tests/test_london098.py`。
- `tour/bangkok/` : 世界一周編 バンコク(到着4・街3・出発3の10場面。1周目ルートの最終の寄港地で、到着も出発も飛行機=スワンナプーム空港。出発先はグアムではなく羽田の帰国便)。出発案内の行と別棟への無人電車は背景に描かず別素材(`tour/assets/art/bangkok-departure-board-strip.png`・`bangkok-sat1-train-strip.png`、`python3 -I tour-src/art/prep_bangkok_overlays.py` で生成)を重ねる。点検: `tour/bangkok/?check=1`、テスト: `tour-src/tests/test_bangkok104.py`。

## 実機の点検用「チェックモード」

`tour/` と全都市ページ(`tour/<都市>/`。`tour/ending/` は対象外)のURLに `?check=1` を付けた時だけ動く(付けなければ従来どおり)。全場所がロックなしで開き、左端の「CHECK」から場面一覧を開いて、どの場面も直接始められる(券は Star / oneworld を一覧で切りかえ、前の場面・券・お金は満たした扱い。割りこみは自動では入らず、一覧から始める)。進行は専用キー `chk1:…` にだけ入り、通常のセーブ(`kanpe-…`)は読みも書きも消しもしない。旅の骨組み(DAY・お金・場所の鍵)は動かさない。**常に最新にする決まり(タスク199・キング決定 2026-12-12)**: チェックモードの表示は通常プレイと同じにする(ヘルプは「ヘルプ」だけで回数を出さない・「強化合宿」の語を出さない)。**タスク202(キング決定 2026-12-12「テストは本番の見た目をみたい」)**: 旧デモの入口(マップの「強化合宿」ボタン・合宿タブ・点検パネルの合宿の場面一覧/リズムタップ/口の形・全都市インデックスの合宿行・`?camp=1`)は、チェックモードからも全部消した。チェックモードの地図に出るのは通常と同じ(🌏・⚙・🔊・場所の丸)＋点検用の「CHECK」だけで、**チェック専用の大きなボタン・バナーを足してはいけない**(`test_check202.py` が見張る)。合宿の場面データ(`camp_demo1`・`PBY.camp`)はカールおじさんの練習が裏で使うので残してある(どこにも出さない)。点検パネルの「前の都市／次の都市」は全都市インデックス(CIDX)の並びから作り、手書きの隣り合わせは置かない。カールおじさんのテスト入口は全ページの点検パネルの上のほう(都市インデックスのすぐ下)にある。実装は `tour-src/check_shim.js`(記録の向きかえ)と `tour-src/check.js`(一覧)、build.py の `window.__CHK` の分岐。確認は `python3 -I tour-src/tests/test_check202.py`(旧デモ入口の不在・地図のボタン・セーブ分離)、`test_check199.py`(リンク切れ・旧表示・カール入口・全インデックス)、`test_check056.py`。

## 声を重ねて聞く(タスク204・試作)

カールおじさんの練習(`tour-src/mouth.js`)で、アフター(文)を録った直後に、先生ルルの見本(左)と自分の録音(右)を同時に自動で流す(`tour-src/overlay.js`)。ボタンは出さず、どこをタップしても飛ばせる。録音が無い・先生の見本(Azure のルルの声)が作れないときは、何も流さず先へ進む。録音の無音は自動で切り、頭を合わせ、2つの声の大きさを揃えてから先生を少し小さく(既定0.8倍)する。声はメモリの中だけ(保存しない・自分の声は送らない)。発音の判定・失敗の流れは変えていない。チェックモードのカール入口(1〜4回目)からも同じに流れる。確認用のURL(画面には出さない): `?ov=st|mono|alt|off`(左右／真ん中に重ねる／先生→自分の交互／流さない)・`?ovg=0.8`(先生の音量の倍率)・`?ovt=before,after`(どの録音のあとに流すか。既定は after)。テスト `tour-src/tests/test_overlay204.py`。報告 `docs/pm/deliverables/204-report-v1.md`。

### カールの練習の流れ(タスク209。204・206を上書き)
紙(`CARL.scripts`・`CARL.again`)→先生のお手本→お手本の終わりと同時に録音(`mthRecGo`)→重ね聞き(`overlay.js`)→「もう一度発音する」(3秒で自然に終了・終わるボタンなし)。常設テストは `tour-src/tests/test_carl209.py`。

## 先生チェンジ・英語スクール(タスク208)

各都市の地図に「英語スクール」(寄り道。ナイロビは既存の英会話カフェが入口)。先生は30人(女15・男15)で、`tour-src/teacher_data.py` に名前・声・速さ・都市への割り当て・場面がある。入口(`tour-src/school208.js`)は▶の先生えらび→短い会話(進行・日付・お金に影響なし)。スクールへ行った日の夜の前に一度だけ「Change teacher? ▶Yes ▶No」。Yes=最後に話した先生の声が、カールの練習の左耳(`window.TEACHER_NOW`・209)と宣言の相手になる(未選択は先生ルル。選んだ先生は端末の `kanpe-teacher-v1` だけに保存)。絵は `tour/assets/art/teacher/`(30枚)・`tour/assets/art/<都市>-school-v1.png`(教室の背景15枚。差し替えは同じ名前で置くだけ)。素材の変換は `tour-src/prep_teachers208.py`。チェックモードは CHECK パネルの「先生チェンジ(208)」と「場面一覧: 🏫」から。常設テスト: `python3 -I tour-src/tests/test_school208.py`。

## 世界一周編の作り方

`tour-src/data.py` に会話、`tour-src/build.py` に場所・人物・背景・音を書き、`python3 tour-src/build.py` で `dubai/index.html` から `tour/index.html` と `tour/doha/index.html` を作る(`pip install cmudict` が必要)。環境音(`tour/assets/amb/*.mp3`)を作り直すときは `pip install numpy espeakng-loader` と ffmpeg が要る(`python3 tour-src/amb236_gen.py <音の名前>`。空港・駅の音の現地語＋英語の放送は `tour-src/pa_ann_data.py` の台本から合成)。
旅の骨組み(DAY・券の束・日ごとの記録 `kanpe-trip-v1`・精算とアルバム)は `tour-src/trip.js` 1か所。ビルドが tour/・tour/doha/・tour/ending/ と、`world/index.html` の `/*TRIPJS-BEGIN*/…/*TRIPJS-END*/` の間に入れる。どの日にどの場面を載せるかは `trip.js` の `ROWS`(30日の表)と `GROUPS`(場面のまとまり)。確認は `tour-src/tests/test_trip030*.py`。

## 移動音(2026-12-17)

地図で移動するときの音は、手段ごとに分けてある(タクシー=ブーン／電車=ガタゴト／歩き=足音／飛行機=離陸・着陸。路面電車・バス・船も)。部品は `tour-src/movesnd.js` 1か所(すべてコードで作る。録音・外部の音源なし)。`python3 tour-src/build.py` が、全都市ページの `Snd.move` と、世界マップ(`world/index.html` の `MOVESND` の間)に入れる。確認は `python3 -I -B tour-src/tests/test_move_snd1217.py`。手段と音の一覧は `docs/handover.md` の「12/17・移動音」。

## 発音記号について

強化合宿の発音記号は、CMU Pronouncing Dictionary(米国英語の公開辞書)から、このゲームの会話に出る単語分を作って埋め込んでいます。

## 開発の記録・ルール（AIも人も最初に読む）

`CLAUDE.md`（入口）、`docs/rules.md`（ルール）、`docs/handover.md`（引き継ぎ）、`docs/world-tour-design.md`（世界一周編の設計図）、`docs/materials/`（イベント素材集）、`docs/sources.md`（参考URL）。

- 商人(タスク124): `tour-src/merchant_data.py`、確認用 `?mr=1`(必ず出る)/`?mr=0`(出ない)、絵の縮小 `tour-src/art/prep_merchant.py`、テスト `tour-src/tests/test_merchant124.py`。
