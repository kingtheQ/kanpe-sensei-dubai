# タスク212 報告: 引きの手紙・都市ごとの一言・つづきから写真

## 結論

3つとも入れた。スターの券の旅で、各都市の最後の夜に次の都市から短い英語の手紙が届き、各都市で1回スタッフが上達に気づく一言を言い、タイトルの「つづきから」の上に前回の最後の写真が出る。数値・スコアは出さない。「復習」「テスト」「測定」は画面に出さない。チェックモードで14都市ぶんの手紙と一言、つづきから写真を見られる。ブラウザ不要の恒常テスト `tour-src/tests/test_task212.py` を足した(全項目OK)。実際の見え方・声は、この作業環境にブラウザがないため未確認。

## 変えたこと

- `tour-src/trip.js`(全都市・世界マップ・終わりの場面に入る)
  - 引きの手紙 `L212`: 都市の最後の夜、夜の1枚を閉じたあと(夢の前)に封筒→タップで手紙。読んだら旅の記録 `l212` に残り、二度と出ない。
    - 届く夜: その都市の必須を全部終えた夜、または着いた次の日の夜(次の日は出発の日なので、ここが最後の夜)。
    - 夜を通らずに出発するとき(着いた次の朝に「次の国へ」を選んだ・地図から飛んだ)は、出発のときに渡す。アプリを閉じている間に夜が過ぎたときは、開いたときに手紙→朝の1枚。
  - 上達の一言 `U212`: 到着の手続きを終えたあと、街の場面を1つ終えた直後に、その場面のスタッフが一言(絵=その場面のスタッフ、声=そのスタッフ)。都市ごとに1回(記録 `u212`)。到着・出発の場面、先生・英会話カフェ、ルルだけの場面では出ない。
  - `lastPhoto()`: 前回の最後の写真(夜なら今夜の写真、昼ならその日の写真、朝ならアルバムの最後の1枚)。
  - 字幕: 設定「場面の説明」が「日本語」なら英語の下に日本語、「英語だけ」なら英語だけ。
- `world/index.html`: タイトルの「つづきから」の上に写真の枠。地図から飛ぶ前に、未読の手紙があれば渡す。
- `tour-src/check.js`: チェック画面に「引きの手紙・上達の一言・つづきから写真(212)」。都市ごとに手紙・一言の見本(記録には書かない)と、いまの旅の記録の最後の写真。
- `tour-src/tests/test_task212.py`: 恒常テスト(ブラウザ不要。node と小さな作り物のページで trip.js を動かす)。
- 生成ページ(build.py で作り直し)。

## 文言の一覧(キング確認用)

### 1. 引きの手紙(14通)

都市の最後の夜に届く。見出しは「A letter from 〇〇.」、開くと英語の本文・差出人(From …)・日本語の字幕(設定が「日本語」のとき)。

**1. ナイロビの最後の夜 → Dohaから**　差出人: From the tea stall in the old market（旧市場のお茶の屋台より）

| 英語 | 字幕 |
|---|---|
| Hello, King and Lulu! | キング、ルル、こんにちは！ |
| I heard you are coming to Doha. | ドーハに来るって聞いたよ。 |
| Come to my tea stall in the old market. | 旧市場の、わたしのお茶の屋台においで。 |
| Milk tea or mint tea? You can choose when you come. | ミルクティー？ミントティー？来たときに選んでね。 |

**2. ドーハの最後の夜 → Rovaniemiから**　差出人: From the post office in Santa Claus Village（サンタクロース村の郵便局より）

| 英語 | 字幕 |
|---|---|
| Dear King and Lulu, | キングとルルへ |
| Snow is falling in Rovaniemi. | ロヴァニエミは雪が降っています。 |
| The reindeer are waiting for you. | トナカイたちが待っていますよ。 |
| Bring warm gloves! | あたたかい手袋を持ってきてね！ |

**3. ロヴァニエミの最後の夜 → Athensから**　差出人: From a taverna in Athens（アテネのタベルナより）

| 英語 | 字幕 |
|---|---|
| King! Lulu! | キング！ルル！ |
| It is warm and sunny here. | こっちはあたたかくて、よく晴れているよ。 |
| Leave the snow behind. | 雪は置いておいで。 |
| I will save a table for you in the sun. | 日なたのテーブルをとっておくね。 |

**4. アテネの最後の夜 → Romeから**　差出人: From the gelato shop near the Colosseum（コロッセオの近くのジェラート屋より）

| 英語 | 字幕 |
|---|---|
| Ciao, King and Lulu! | チャオ、キング、ルル！ |
| So many flavors are waiting for you. | たくさんの味が、きみたちを待っているよ。 |
| Can you pick only one? | ひとつだけ選べるかな？ |
| I don't think so! | むりだと思うな！ |

**5. ローマの最後の夜 → Zurichから**　差出人: From a cafe in Zurich（チューリッヒのカフェより）

| 英語 | 字幕 |
|---|---|
| Hello from Zurich. | チューリッヒから、こんにちは。 |
| Our trams are always on time. | ここの路面電車は、いつも時間どおりです。 |
| Please be on time, too. | あなたも時間どおりにね。 |
| And bring an empty bottle. Our water has a secret. | それから、空のボトルを持ってきて。ここの水には秘密があるの。 |

**6. チューリッヒの最後の夜 → Frankfurtから**　差出人: From the bakery in the station hall（駅のホールのパン屋より）

| 英語 | 字幕 |
|---|---|
| Guten Tag, King and Lulu! | こんにちは、キング、ルル！ |
| Our pretzels come out of the oven every morning. | うちのプレッツェルは、毎朝オーブンから出てくるよ。 |
| Come early. | 早めにおいで。 |
| They go fast! | すぐになくなっちゃうから！ |

**7. フランクフルトの最後の夜 → Londonから**　差出人: From a cafe in Covent Garden（コヴェント・ガーデンのカフェより）

| 英語 | 字幕 |
|---|---|
| Hello, King and Lulu! | やあ、キング、ルル！ |
| There is a street show outside my window every day. | ぼくの店の窓の外では、毎日大道芸をやっているよ。 |
| Yesterday, a man juggled on a very tall unicycle! | きのうは、とても背の高い一輪車の上でジャグリングする人がいたんだ！ |
| Come and see what is next. | 次は何かな。見においで。 |

**8. ロンドンの最後の夜 → Lisbonから**　差出人: From a cafe on the hill（坂の上のカフェより）

| 英語 | 字幕 |
|---|---|
| Ola, King and Lulu! | オラ、キング、ルル！ |
| The yellow tram climbs our hill very slowly. | 黄色い路面電車は、ゆっくりゆっくり坂をのぼるの。 |
| There is no hurry here. | ここでは急がなくていいのよ。 |
| Sit down, have a coffee, and look at the river. | 座って、コーヒーを飲んで、川をながめてね。 |

**9. リスボンの最後の夜 → New Yorkから**　差出人: From the deli near Times Square（タイムズスクエア近くのデリより）

| 英語 | 字幕 |
|---|---|
| Hey, King! Hey, Lulu! | やあ、キング！やあ、ルル！ |
| New York is loud and fast. | ニューヨークは、にぎやかで速いよ。 |
| Talk fast, walk fast, eat fast! | 早く話して、早く歩いて、早く食べる！ |
| I will have a sandwich ready for you. | サンドイッチを用意しておくよ。 |

**10. ニューヨークの最後の夜 → Honoluluから**　差出人: From the lei stand in the arrival hall（到着ホールのレイの店より）

| 英語 | 字幕 |
|---|---|
| Aloha, King and Lulu! | アロハ、キング、ルル！ |
| When you land, look for the flowers. | 着いたら、花をさがしてね。 |
| I am making a lei for each of you. | ふたりにひとつずつ、レイを作っているよ。 |
| It smells sweet. Take it slow. | あまい香りだよ。のんびりおいで。 |

**11. ホノルルの最後の夜 → Sydneyから**　差出人: From the cafe by the ferry wharf（フェリー乗り場のそばのカフェより）

| 英語 | 字幕 |
|---|---|
| Hello from Sydney! | シドニーから、こんにちは！ |
| On your way here, you cross the date line. | ここへ来る途中で、日付変更線をこえるよ。 |
| One day goes missing! | 一日が消えちゃうんだ！ |
| That is OK. The ferries and my coffee will be here. | だいじょうぶ。フェリーもぼくのコーヒーも、ちゃんと待っているよ。 |

**12. シドニーの最後の夜 → Singaporeから**　差出人: From the chicken rice stall in the hawker centre（ホーカーセンターのチキンライスの屋台より）

| 英語 | 字幕 |
|---|---|
| Hello, King and Lulu! | キング、ルル、こんにちは！ |
| Our hawker centre has many, many stalls. | ホーカーセンターには、たくさんの屋台があるよ。 |
| Can you find mine? | ぼくの屋台を見つけられるかな？ |
| Look for the chicken rice. I will save you a plate! | チキンライスをさがしてね。ひと皿とっておくよ！ |

**13. シンガポールの最後の夜 → Bangkokから**　差出人: From the pad thai stall（パッタイの屋台より）

| 英語 | 字幕 |
|---|---|
| Sawasdee, King and Lulu! | サワディー、キング、ルル！ |
| The boats on the river are busy today. | 今日は、川のボートが大いそがし。 |
| My pad thai is waiting for you. | わたしのパッタイが待っているよ。 |
| Spicy or mild? Tell me when you come! | 辛くする？ひかえめにする？来たら教えてね！ |

**14. バンコクの最後の夜 → Tokyoから**　差出人: From the ticket counter at Haneda Airport（羽田空港のきっぷの窓口より）

| 英語 | 字幕 |
|---|---|
| Dear King and Lulu, | キングとルルへ |
| Tokyo is quiet tonight. | 今夜の東京は、静かです。 |
| Your long trip is almost over. | 長い旅も、もうすぐおしまいですね。 |
| Please bring your photos. We want to hear everything. | 写真を持ってきてください。ぜんぶ聞かせてね。 |

### 2. 上達の一言(14本)

到着の手続きを終えたあと、街の場面を1つ終えた直後に、その場面のスタッフが言う。都市ごとに1回。

| 都市 | 英語 | 字幕 |
|---|---|---|
| ナイロビ | Your English sounds so easy now. Well done, my friend! | 英語、すっかり楽そうになったね。よくやったね、友よ！ |
| ドーハ | You speak very clearly now. It is a pleasure. | いまは、とてもはっきり話されますね。うれしいです。 |
| ロヴァニエミ | Short and clear. Good English. | 短くて、はっきり。いい英語だ。 |
| アテネ | Look at you! You talk like you live here! | ほら！まるでここに住んでいるみたいに話すね！ |
| ローマ | Bravo! Your English gets better and better! | ブラボー！英語がどんどんうまくなっているね！ |
| チューリッヒ | Your answers come quickly now. Very precise. | 答えがすぐに出てくるようになりましたね。とても正確です。 |
| フランクフルト | Clear and correct. Good. | はっきり、正しい。よし。 |
| ロンドン | Sorry, but I must say, your English is rather good. | すみません、言わせてください。あなたの英語、なかなかですよ。 |
| リスボン | You speak so calmly now. It is lovely to hear. | とても落ち着いて話すようになったね。聞いていて、うれしいわ。 |
| ニューヨーク | Whoa, you keep up with me! Nice! | おっ、ちゃんとついてくるね！いいね！ |
| ホノルル | Your English flows like the waves now. Nice and easy. | 英語が、波みたいに流れているね。ゆったり、いい感じ。 |
| シドニー | Hey, you sound like a local now, mate! | ねえ、もう地元の人みたいに聞こえるよ！ |
| シンガポール | Fast and clear. You are ready for anything now. | 速くて、はっきり。もう何でもできるね。 |
| バンコク | You speak so nicely now. A big smile for you! | とても上手に話すようになったね。とびきりの笑顔をどうぞ！ |

### 3. ルルの一言・見出し(手紙のまわり)

- 封筒の見出し: A letter from 〇〇.
- ルル(文字の欄): Look, King! A letter came from 〇〇.
- 開いたとき(文字の欄): See you in 〇〇!
- 手紙の見出し: A LETTER FROM 〇〇

## テスト

- `test_task212.py`(新規・恒常): 全項目OK。
  - 文言: 14都市そろう・次の都市はスターの券の順・英語に数字なし・3語なし・都市ごとに違う文・一言は12語まで・友達の決まり文句(G'day / No worries / Come hungry)と重ならない。
  - 動き: 着いた日の夜(必須が残る)は手紙なし／次の日の夜は 夜の1枚→手紙→次の朝の1枚／二度と出ない／記録は読み直しで残り「はじめから」で消える／一言は到着後の街の場面だけ・スタッフの声・1都市1回／英語だけの設定で字幕なし／チェックの見本は記録しない／つづきから写真(夜・昼・朝・記録なし)／夜を通らない出発で1回だけ手紙。
- ブラウザ不要の既存テスト: test_haneda211・test_hotelrooms125・test_script186・test_size_sch・test_song060・test_task194・test_mapnight1213・measure180 はOK。全ページの script を node で構文チェックしてOK。
- ブラウザが要るテスト(Playwright。test_size171 など)は、この環境では動かせず未実行。

## 指示書との違い・判断したこと

1. 「都市の終わり」は、その都市の最後の夜にした(必須を終えた夜か、着いた次の日の夜)。夜を通らずに出る日は、出発のときに渡す。
2. 「字幕設定に従う」は、設定「場面の説明」(日本語／英語だけ)に合わせた。
3. 滞在の決まりがあるスターの券の旅だけに入れた(oneworld の2周目には出ない)。
4. 羽田→ナイロビの便(イスタンブール乗り継ぎ)には手紙を付けない(羽田は滞在の都市ではないため)。バンコクの最後の夜は、羽田のきっぷの窓口から「写真を持ってきて」の手紙にした。
5. 差出人は人の名前を書かず、場所と役目だけにした。中身は各都市にすでにある場面(ドーハのお茶の屋台、サンタ村の郵便局、ローマのジェラート屋など)に合わせた。
6. 手紙は声で読まない(夜の1枚と同じく文字だけ)。上達の一言は、スタッフの声で読む。

## 確かめられていないこと(ブラウザで見る必要あり)

- 手紙・一言・つづきから写真の実際の見え方(小さい画面の収まり、字幕の長さ)。
- 一言のカードの絵: 場面によって実画のスタッフが出るか、点の絵になるか、絵なしになるか。
- 一言の声が、場面と同じスタッフの声になっているか。
- ロヴァニエミのオーロラの場面・夢の場面との順番。

## プッシュ

この報告と同じコミットで main へプッシュ(コミットの題「タスク212 …」)。プッシュ前に最新の main を取り込んで作り直した。
