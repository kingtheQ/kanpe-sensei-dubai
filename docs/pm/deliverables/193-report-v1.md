# タスク193 報告：サファリの餌やりを3択の出来事にする（v1）

## 結論
「スタッフが断る → ルルが餌やりたがる → キングが▶で3つから選ぶ」の出来事を作り、サファリのあとに1回だけ出るようにした。3つの枝は実ブラウザで最後まで遊べて、3枝を遊んだあとの保存データは完全に同じ（進行・セーブ・お金に差なし）。旧カード「Did you feed them?」は生成ページのどこにも残っていない。
ただし **置き場所について指示書と食い違う点がある（判断待ち1）**。

開始時点の main 先頭：8fa877c（台帳に記録）。プッシュ前に取り込んだ最新 main：930f31f（タスク189）。生成ファイルは取り込み後に `python3 tour-src/build.py` で作り直した。

## 何を作ったか
| 場所 | 内容 |
|---|---|
| tour-src/event_data.py | 出来事 `nbo_ev_feed`（レンジャー→ルル→▶3択→レンジャー→ルルの4番）と、置き場（サファリのあと・固定の出会い・1回だけ） |
| tour-src/data.py | nbo_lounge2 のカードを、餌やりに触れない問い（Did you see them up close?）に差し替え。語は feed → close |
| tour-src/tests/test_feed193.py | 恒常テスト（下記） |
| docs/pm/deliverables/193-progress-ledger.md / 193-shots/choice.png | 台帳・3択の画面 |

## 場面の流れと台詞（英語が画面に出る文。日本語は設定で出る訳）
**共通の前半**
1. レンジャー：Look, the giraffes are coming close! But please remember one rule. We cannot feed the animals here.（規則を先に言う）／キング：I understand. Thank you for telling us.
2. ルル：King, look at her big eyes! I have a green leaf here. What should we do?
   ▶ Let's not feed her. Just watching is enough.（諦める）
   ▶ Excuse me, could we feed her, just a little?（餌やりしたい）
   ▶ Quick, Lulu! Give her the leaf!（勝手にやる）

**枝A 諦める**（穏やかに終わる）
- ルル：Okay. You are right. A rule is a rule.
- レンジャー：Thank you for understanding. The animals stay wild and healthy. Now, let's enjoy the view.／キング：Yes. This is a nice view.
- ルル：Look, she is looking at us. Watching is nice, too.／キング：Yes. It is a good memory.

**枝B 餌やりしたい**（秘密裏に今回だけ。規格外）
- ルル：Please, please, Mr. Ranger!
- レンジャー：Hmm... A rule is a rule. But today is special. Shh! Just this once. It is our secret. One small leaf only.／キング：Thank you! We will keep the secret.
- ルル：She took the leaf! Her tongue is so long and so soft! It is our special secret, King.／キング：Yes. I will never forget it.

**枝C 勝手にやる**（怒られる。怖くしない。罰の仕組みなし）
- ルル：Okay! Here you go, giraffe!
- レンジャー：Hey, stop! Please do not feed the animals. It is the rule. You are not in big trouble. But please remember.／キング：I am sorry. We will not do it again.
- ルル：Oh no... I am sorry, Mr. Ranger. But her tongue was so long!／キング：It is okay, Lulu. Let's remember the rule next time.

どの枝も4つの番を同じ順に通って終わる。枝ごとの出し分けは、その場面の中だけ（持ち越しなし）。各番の終わりに、既存の仕組みでレンジャー／ルルの短い相づち（Okay. / Got it. など）が自動で入る。

## 規則の確認（調べた事実）
国立公園で餌やりが禁止なのは本当：KWS（ケニア野生生物公社）のナイロビ国立公園ページに「Feeding wildlife is prohibited, as it disrupts their diet and leads to human dependency.」とある（https://kws.go.ke/park/nairobi-national-park/ 、確認日 2026-12-12、ページに公開日の表示なし）。レンジャーの「動物は野生のまま元気でいられる」はこの趣旨に合わせた。

## 測定（見本と同じ指標＝既存テストと同じ形式で測った数）
- 新テスト test_feed193.py：全項目OK（A1〜A4・B1〜B3・C1〜C11・D1〜D3・E1〜E3・F1・H）。
  - ▶の選択肢3つ（英文のみ・日本語なし）／3枝すべてで4つの番に到達／話す人が レンジャー→ルル→レンジャー→ルル に切り替わる／3枝の台詞はすべて別。
  - 3枝（各回、新しい保存領域から開始）を遊んだ後の保存データ全体が 3つとも完全一致。追加の保存キーなし。
  - サファリを終えると自動で出来事が始まり、終わると地図に戻る。save.ev.fired.feed=1（1回きり）。
  - JSエラー 0。
- 場面数：ナイロビの一覧 70 → 71（chk165）。
- 既存テスト（tour-src/tests の 133 本）：
  - 結果：133本すべてに結果が出た。NGが残るものは、**開始時点の main（930f31f）で同じ場所が同じNG**（または同じ場所でクラッシュ）で、今回の変更による新しいNGは0。
    - 開始時点と同じNG：break184・check062・corniche070・departure054・eikaiwa068・eikaiwa073・friends123・gasshuku078・hnd043・hotelroom075・lisbon099（元より1件少ない）・lobby066・lobby077b・people047（同梱素材の欠け）・rollout057_1（S0 の1件のみ）・rollout057_2・task141・time032・trip030（同じ所でクラッシュ）。原因は環境（外部への通信が遮断されている・素材の欠け）や元からの数値差。
    - 負荷で揺れたが単独で再実行して合格：clarify119・npc152。
    - 重いテストも完走して合格：rollout057_3・rollout057_4・task170・readback024・routes・rovaniemi072・kanpefit158・npc139〜147・camp158・check165・doha023 ほか。
  - 注意：bangkok104 の「既存台詞が変わっていない」は、HEAD との比較なので、コミット前は台詞を直した分でNGになり、コミット後は合格。

## 判断待ち（勝手に決めていない点）
1. **置き場所**：指示書は「nbo_lounge2 の餌やりカードを作り替え」と書くが、lounge2 は空港ラウンジで隣席の客と話す場面で、スタッフが餌やりを断る舞台にならない（動物も近くにいない）。そこで、餌やりの出来事は **サファリの直後の新しい出来事場面（舞台＝サファリ、レンジャーが断る）** に置き、lounge2 のカードは餌やりに触れない問い（「近くで見られましたか」）に差し替えた。lounge2 の中に置く案（ラウンジの客が「公園では餌やり禁止」と話す回想にする等）もある。どちらにするか。
2. **声の自動割り当ての入れ替わり**：新しい場面が再生順に入ったため、声の自動割り当てが再計算され、既存の3話者の声が変わった（lounge_guest：en-KE→en-TZ、duty_staff：en-TZ→en-KE、fr_n_ath：別の男声）。国は東アフリカ内で、台詞は変わらない。docs/pm/deliverables/127-voice-speakers.md に反映済み。元の声に固定するか、このままでよいか。
3. **「諦める」の枝の位置づけ**：穏やかに終わるだけにして、報酬は作っていない（指示どおり）。ルルの「見ているだけでもすてき」で締めた。これでよいか。

## 最後の点検
- お金：金額・価格・課金・景品なし。保存データ・お金の差なし（テストで確認）。
- 健康情報・診断：なし。
- 個人情報：なし（個人名・メール・通知先・鍵なし。レンジャーは役名のみ）。
- 権利：台詞は新規の創作。実在の店・番組名は使っていない。KWS の文は引用せず趣旨だけ使用。
- 公開物：新規ファイルは台帳・報告・テスト・スクリーンショット1枚のみ。

## 未確認
- 実機（スマホ）での見え方・声・マイク：未確認（このテストの音声認識は偽物。▶の選択は押して確認）。
- 画面は390px幅のヘッドレスで3択画面を確認（193-shots/choice.png）。ほかの場面の見た目は既存と同じ作り。
- 実機以外で未確認のものはなし（既存テストは全133本の結果が出た。下の「回帰」参照）。

## 参考URL
- https://kws.go.ke/park/nairobi-national-park/（餌やり禁止の規則）
- 補助：https://www.the-star.co.ke/news/2025-09-25-kws-issues-strict-park-rules-ahead-of-saturday-free-entry（KWSの注意の報道）

## キングのルール（この作業で守ったもの）
決めたことを聞き直さない／実物を確認してから実装／「できました」に数字を添える／公開物に個人情報を入れない／UI変更は提案してから（今回は指示書で決まった形のみ。▶の表示は既存の出来事と同じ）／最新 main を取り込んでから作り直す。

## 次の候補
- 判断待ち1の回答を受けて、置き場所の調整（lounge2 内に置く／サファリ直後のまま）。
- 実機で▶の選択と声の確認。
