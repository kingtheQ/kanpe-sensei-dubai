# タスク124 旅の安全・断る練習(怪しい商人)実装報告 v1 (2026-12-02)

結論: 6都市(ニューヨーク・バンコク・ローマ・ロンドン・アテネ・チューリッヒ)に商人イベントを実装。固定キャラ merchant.png を新NPCとして追加。全都市とも「高すぎる→断る→半額→それでもいらない→Bye」。新規テスト test_merchant124 は 133 OK / 0 NG。ナイロビ・ドーハ・ロヴァニエミ・シンガポールには入れていない。お友達の忠告(123)との接続は未実装(差し込み欄 ADVICE のみ)。

## 都市ごとの品目と根拠(一次情報)

| 都市 | 手口 | 一次情報 |
|---|---|---|
| ニューヨーク | CDの押し売り(路上) | https://www.ny.us.emb-japan.go.jp/jp/ParkAve299/Vol.25.html |
| バンコク | 宝石の押し売り | https://www.th.emb-japan.go.jp/itpr_ja/news_20260122.html ・ https://www.th.emb-japan.go.jp/files/000207735.pdf ・ http://www.anzen.mofa.go.jp/m/mbcrimesituation_007.html |
| ローマ | ピアノバーへの勧誘(ぼったくり) | http://www.anzen.mofa.go.jp/m/mbcrimesituation_153.html |
| ロンドン | 路上での偽チケット・路上劇場の勧誘 | https://www.met.police.uk/police-forces/metropolitan-police/areas/campaigns/2022/staying-safe-in-london ・ https://www.uk.emb-japan.go.jp/itpr_ja/anzentaisaku_2026_04_06.html |
| アテネ | 花の押し売り | https://www.anzen.mofa.go.jp/info/pcsafetymeasure_158.html |
| チューリッヒ | 荷物運びの申し出と法外な請求 | https://www.anzen.mofa.go.jp/info/pcsafetymeasure_159.html |

注: 一次情報の中身は、PMの11/29調査メモ(`assets/travel-safety-research.md`)に拠る。私はURLを開き直して再確認できていない(取得が許可されなかった)。値段はすべて架空。

## 6場面の台詞全文(選択肢は [] 内。英文に数字なし・選択画面に日本語なし)

### nyc_ev_merchant (nycafe)
- N: Hey, my friend! My own music! Take this CD. Only one hundred dollars!
  - [K] That is too expensive. No, thank you. → N: Too expensive? It is very good music, my friend!
  - [K] No, thank you. I don't want a CD. → N: No CD? But it is a present for you, my friend!
  - [K] Sorry, could you say that again? → N: Of course! My own music. Only one hundred dollars!
- N: Okay, okay! Half price, only fifty dollars! Just for you!
  - [K] No, thank you. I don't want it. Bye! → N: Ha ha, okay, okay! See you again, my friend!
  - [K] I don't need it. Bye-bye! → N: No problem! I will see you in the next city!
  - [K] Sorry, no. Have a nice day! → N: You too, my friend! I will see you again!

### bkk_ev_merchant (kcafe)
- N: Hello, my friend! Look, a beautiful gem! You can sell it in Japan. Only three thousand baht!
  - [K] That is too expensive. No, thank you. → N: Too expensive? It is a very good gem, my friend!
  - [K] No, thank you. I don't want a gem. → N: No gem? Many people in Japan love a gem!
  - [K] Sorry, could you say that again? → N: Of course! A beautiful gem. Only three thousand baht!
- N: Okay, okay! Half price, only fifteen hundred baht! Just for you!
  - [K] No, thank you. I don't want it. Bye! → N: Ha ha, okay, okay! See you again, my friend!
  - [K] I don't need it. Bye-bye! → N: No problem! I will see you in the next city!
  - [K] Sorry, no. Have a nice day! → N: You too, my friend! I will see you again!

### rom_ev_merchant (mcafe)
- N: Hello, my friend! I am a traveler too. Come with me! I know a nice piano bar. Just one drink!
  - [K] No, thank you. I don't want to go. → N: Why not? It is a very nice bar, my friend!
  - [K] Sorry, I am busy now. → N: Busy? Just one small drink, my friend!
  - [K] Sorry, could you say that again? → N: Sure! A nice piano bar. Just one drink!
- N: Okay, okay! Special price for you. Half price drinks!
  - [K] No, thank you. I don't go to bars with strangers. Bye! → N: Ha ha, okay, okay! See you again, my friend!
  - [K] I don't need it. Bye-bye! → N: No problem! I will see you in the next city!
  - [K] Sorry, no. Have a nice day! → N: You too, my friend! I will see you again!

### lon_ev_merchant (ucafe)
- N: Hey, my friend! Tickets for the big show tonight! Best seats! Only two hundred pounds!
  - [K] That is too expensive. No, thank you. → N: Too expensive? These are the best seats, my friend!
  - [K] No, thank you. I will buy tickets at the box office. → N: The box office? The line is very long, my friend! Buy here!
  - [K] Sorry, could you say that again? → N: Of course! Best seats for the big show. Only two hundred pounds!
- N: Okay, okay! Half price, only one hundred pounds! Last chance!
  - [K] No, thank you. I will go to the official office. Bye! → N: Ha ha, okay, okay! See you again, my friend!
  - [K] I don't need it. Bye-bye! → N: No problem! I will see you in the next city!
  - [K] Sorry, no. Have a nice day! → N: You too, my friend! I will see you again!

### ath_ev_merchant (acafe)
- N: Hello, my friend! A flower for you! Take it, take it! Only twenty euros!
  - [K] That is too expensive. No, thank you. → N: Too expensive? It is a very fresh flower, my friend!
  - [K] No, thank you. I don't want a flower. → N: No flower? A flower is a gift of love, my friend!
  - [K] Sorry, could you say that again? → N: Of course! A flower for you. Only twenty euros!
- N: Okay, okay! Half price, only ten euros! Just one flower!
  - [K] No, thank you. I don't want it. Bye! → N: Ha ha, okay, okay! See you again, my friend!
  - [K] I don't need it. Bye-bye! → N: No problem! I will see you in the next city!
  - [K] Sorry, no. Have a nice day! → N: You too, my friend! I will see you again!

### zur_ev_merchant (zcafe)
- N: Hello, my friend! Heavy bag! Let me carry it for you. Only twenty francs!
  - [K] That is too expensive. No, thank you. → N: Too expensive? Very easy for you, my friend!
  - [K] No, thank you. I can carry it myself. → N: Heavy! You are tired, my friend! Give me the bag!
  - [K] Sorry, could you say that again? → N: Of course! I carry your bag. Only twenty francs!
- N: Okay, okay! Half price, only ten francs! I carry it!
  - [K] No, thank you. I can carry it myself. Bye! → N: Ha ha, okay, okay! See you again, my friend!
  - [K] I don't need it. Bye-bye! → N: No problem! I will see you in the next city!
  - [K] Sorry, no. Have a nice day! → N: You too, my friend! I will see you again!

## 出る確率

- 商人だけ確率で出る(案A。2026-11-29キング決定)。他イベントの「飽きたサイン」方式(005-3)は変更なし。
- 各都市の入場場所2か所で、入るたびに1回だけ抽選(p=0.30)。1都市で出会うのは最大1回。
- 1都市で出会う確率 = 1−0.7² = 51%。6都市の出会い回数の期待値 ≈ 3.06回。
- `?mr=1` 必ず出る / `?mr=0` 出ない(確認用)。確認モード(EVQ=off)では出ない。商人場面は飽きたサインの数え方に影響しない。

## 友達の忠告の差し込み欄

- `tour-src/merchant_data.py` の `ADVICE`(都市別・現在は空)と、SLOTS の `advice` 項目。123の実装がmainに入ってから別タスクで接続する(PM判断)。

## 入れなかった都市

- ナイロビ: PM判断(友達の忠告だけ)。
- ドーハ・ロヴァニエミ・シンガポール: 一次情報で手口が確認できず作らない(PM判断)。
- フランクフルト・リスボン・ホノルル・シドニー: 確認できたのはスリ・盗難系のみで、「断る」場面にならない。

## ずれ・未決

- ローマは品物でなく「ピアノバーへの勧誘」。2回目の「半額」はドリンクの半額。チューリッヒは「荷物運びの申し出」で、料金は架空。
- 声: 固定キャラなので国ごとの声は付けず(`NO_AZURE`)、ブラウザ読み上げ(pitch .9)。1つの声をPMが決める。
- 絵: 添付の merchant.png(544x682)を高さ126pxに縮小(`tour-src/art/prep_merchant.py`)。

## テスト

- 新規 `tour-src/tests/test_merchant124.py`: 133 OK / 0 NG(2回連続)。
- 既存テストの修正(商人の追加に合わせた期待値の更新のみ): test_azure127(商人は声なし)、test_eikaiwa068・test_gasshuku078(ART一覧から mr_ を除外)、test_rest032(evNote の式)、test_zurich096(zur_ 本数から商人を除外)。
- 既存の失敗(プッシュ前の状態でも同じ失敗・タイムアウトを確認): check062, corniche070, departure054, hnd043, hotelroom075, lobby077(b), people047(素材ファイルなし), time032, eikaiwa073, doha023, gasshuku078(タイムアウト), rollout057_1〜4, routes, trip030(タイムアウト)。
- 台詞の「プッシュ前と同じ」を比べる test_bangkok104・test_london098 は、コミット後に再実行して確認する。

## 点検

- お金: 値段はすべて架空、英文に数字なし。実在の店名・個人名なし。
- 健康・診断: 該当なし。個人情報・鍵: なし(中継URLは公開用の仮の値に戻してある)。
- 権利: merchant.png はキング提供。実物の音・絵の見え方・マイクは実機で未確認。

## 参考URL

上の表の一次情報URL。
