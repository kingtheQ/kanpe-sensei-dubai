# 固定の台詞の音声ファイル化 — 第1段階の報告（洗い出しと見積もり）v2

- 2026-12-24（日本時間）。数えた対象は main の **017874e2**（最初の報告は 2e55d03d。変わった分は下の表）。音声は1つも作っていない。中継（/token）も呼んでいない。ゲームの動きは変えていない。
- 数え直し: `node tour-src/voicefile/count.js`（約7秒・通信なし）。ほかの作業で台詞が変わったら、作る直前にもう一度これを回す。

| | 最初（2e55d03d） | 数え直し（017874e2） | 差 |
|---|--:|--:|--:|
| A1＋A2 の本数 | 17,169 | 18,424 | ＋1,255 |
| B の本数 | 5,762 | 6,379 | ＋617 |
| A1＋A2＋B の費用 | 3,098円 | 3,354円 | ＋256円 |
| A1＋A2＋B の容量 | 192MB | 207MB | ＋15MB |

- 増えたのは、成長と選択肢（grow1224）・英会話カフェの雑談・oneworld の日程の台詞。**増えたカンペの文は、ルルの代わり読み（A2）とキングのお手本（B）の両方で作る**うえ、ルルの速さと高さの指定も1本ごとに数えられるので、台詞の字数だけで計算するより費用が大きく増える。

## 1. 結論

| | 本数 | 課金文字数 | 費用 | 容量（Opus 24kbps） |
|---|--:|--:|--:|--:|
| A1 旅で鳴る固定の台詞 | 12,108 | 736,427 | $11.05 / 1,757円 | 120MB |
| A2 ルルがカンペを代わりに言う声 | 6,316 | 469,532 | $7.04 / 1,121円 | 39MB |
| **A1＋A2（おすすめの範囲）** | **18,424** | **1,205,959** | **$18.09 / 2,878円** | **159MB** |
| B キングのお手本・選んだ文を、専用の声1つで | 6,379 | 199,631 | $2.99 / 476円 | 48MB |
| A1＋A2＋B | 24,803 | 1,405,590 | $21.08 / 3,354円 | 207MB |

- 作るのは1回だけの費用。作り直しがあるので、全体の上限は **4,000円** と見ておく。
- 1都市で落ちてくる量は約7〜10MB（A1＋A2）と、最初だけの共通分 約25MB。鳴る行だけ順に読むので、一度に全部は落ちない。
- 1/4 に間に合うか: 台詞の数と道具の面では間に合う見込み。決め手は、有料の枠の鍵がいつ用意できるか。12/28 までにあれば、作る→機械検査→組み込み→CI→Android で聞く、の余裕がある（この日付は作業の順から決めた目安）。

## 2. 決めてほしいこと（おすすめつき）

1. **作る範囲** → おすすめ: A1＋A2。A3（先生30人ぶん 2,280本・398円）と A4（道で会う知らない人 10,986本）は、今までどおりその場で作る。
   - A4 は同じ話題を27の声ぜんぶで作ると 2,048円・111MB。**話題ごとに話す人を1人に決めれば**、約1,900本・約280円（概算）になる。見え方が変わるので別に決める。
2. **キングの台詞（お手本・選んだ文）の声** → おすすめ: 登場人物に使っていない男性の声を1つ専用にする（候補 en-US-Andrew。作る前に2〜3声の聞き比べを出す）。自分の声のパックが入っている端末では、今までどおりそちらが先。
   - 案2: A2でできるルルの声を使い回す（追加0円。ただしゆっくり用に引きのばす） / 案3: 今のまま端末の読み上げ
3. **声の重なりを先に直すか** → おすすめ: 同じ場所の16組だけ、作る前に声を変える。となりの場所の51組はそのまま。
4. **声が付いていない人（商人6都市・店番の客8人・放送など 257文）** → おすすめ: 声を割り当てて一緒に作る（追加は約30円）。

## 3. キングがする操作（Azure と GitHub で2つ）

**F0（無料）か S0（有料）か: こちらからは分からない。** 枠の種類は鍵の持ち主の画面にしか出ない。リポジトリにも中継の答えにも書かれていない。

- 見方: Azure の Speech のリソースの「Resource Management」→「Pricing tier」（Microsoft の回答者の説明: https://learn.microsoft.com/en-us/answers/questions/1522066/quota-exceeded-with-speech-to-text-cognitive-servi ）。日本語の画面での並びと、Android のブラウザでの見え方は確かめられていない。
- F0 のままでは作れない。理由は2つ。
  - 月50万文字まで（ https://azure.microsoft.com/en-us/pricing/details/speech/ ）。A1＋A2 だけで約121万文字。
  - 作った音声を使ってよいと書いてあるのは「paid tier（有料の枠）の客だけ」（Microsoft 製品規約 https://www.microsoft.com/licensing/terms/product/MicrosoftAzureServices/all ・Foundry Tools の Text-to-Speech の項。これは条文の読み取りで、法律の専門家の確認ではない）。
- **おすすめ: 今の Speech はそのまま残し、「音声ファイルを作る専用」の Speech を S0 で1つ新しく作る。**
  - ゲームの中継は公開のページから使えるので、中継のほうを S0 にすると、使われたぶんだけ請求が増える。作る専用なら、請求は作った文字数だけで止まる。終わったら鍵を作り直すか、リソースを消せばよい。
  1. Azure で Speech のリソースを S0 で新しく作る（場所は今と同じ East US）。
  2. 鍵を GitHub の Secrets に入れる（公式の手順 https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets ）。**鍵はチャットに貼らない。** 名前は第2段階で決めて伝える。
- 予算アラート: 今の設定はこちらから見えない。作るなら Subscriptions →（契約）→ Budgets → Add（ https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets ）。**知らせるだけで、使うのは止まらない**。知らせは最大1日ほど遅れる。
- 課金の設定は、こちらでは何も変えていない。

## 4. 費用の出典

| 項目 | 値 | 出典・確認日 |
|---|---|---|
| ニューラル音声（標準） | 100万文字 15ドル / 2,386.425円（東日本） | Microsoft の価格表 Retail Prices API「S1 Neural Text To Speech Characters」。**2026-12-16 に確認した値**（experience-design-v2.md 13-1）。12-24 は、この作業場所から価格表に届かず、料金ページの数字の欄も「$-」表示だったので、今日の値としては確かめ直せていない |
| 文字の数え方 | 空白・記号も1文字。漢字は2文字。速さ・高さの指定の文字も数える（`<speak>` `<voice>` は数えない） | https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech （更新 2026-01-31） |
| 作れる速さ | F0 は60秒に20回、S0 は1秒に30回 | https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-services-quotas-and-limits （更新 2026-12-08） |

A2 は文字数19.8万に対して課金が47.0万文字になる。ルルの速さと高さの指定（1本43文字）も数えられるため。

## 5. 容量と読み込み

- 形式のおすすめ: **Opus 24kHz・24kbps**（Azure がそのまま出せる `webm-24khz-16bit-24kbps-mono-opus`）。MP3 48kbps（318MB）の約半分。Android の Chrome は対応、iPhone は iOS 18.4 から全対応（ https://caniuse.com/opus ）。鳴らせない古い iPhone は、今までどおりその場で作る。
  - 入れ物（WebM か Ogg）は、最初の数行を作ったときに端末で鳴らして決める。
- 長さは1文字0.079秒の多めの見こみ。少なめ（0.0606秒）なら容量は約4分の3。
- 置き場所: 今の `tour/assets/voice/` の下を都市ごとに分ける（共通・羽田・14都市）。目録も都市ごと。
- GitHub Pages: 公開サイトは1GBまで、通信は月100GBが目安（ https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits ）。今のリポジトリの中身は687MB。A1＋A2＋B で約894MB。入るが、残りは約106MBになる。絵がこの先も増えると足りなくなる。
  - 余りを増やす手: 公開しなくてよい docs（254MB）と tour-src（74MB）を公開の対象から外す。必要になったら提案する。
- Google Play: 本体の上限は圧縮後500MB、追加の素材パックは1つ1.5GB（ https://support.google.com/googleplay/android-developer/answer/9859372 ）。いまの tour だけで348MB。全部を本体に入れると約555MBで超えるので、**声は都市ごとの素材パックに分ける**。Webページを開くだけのアプリにするなら、声は本体の大きさに入らない。申請の形はまだリポジトリに書かれていない。

## 6. 今の仕組み（azvoice.js）を土台にできるか

できる。鍵の作り方・目録・「ファイル→その場で作る」の順はもう入っている。足りないのは次の6つ。

1. 目録を見る前に「中継が使えるか」で止まるので、電波がないとき・Azure が止まったときに**ファイルがあっても使われない**。順番を直す。
2. 目録が全都市で1つ。都市ごとに分ける。
3. `voice_pregen.py` は相手の台詞の一部しか数えない（あとの一言・相槌・聞き返し・ルル・賢者・日本語・カール・友達などが抜ける）。今回の `count.js` の一覧を元に作る形へ替える。
4. タイトルの語りは別の仕組み（narr220.js）なので、ファイルを使う道を足す。
5. お手本（端末の読み上げ）にはファイルを使う道がない（Bをやるとき）。
6. ファイルにした行が、その場で作る・端末の読み上げに落ちたら赤くなるテストがない。

別に1つ: Microsoft の行動規範は「作った声だと分かるように示すこと」を求めている（ https://learn.microsoft.com/en-us/legal/cognitive-services/speech-service/text-to-speech/code-of-conduct ・2026-05-01）。登場人物の声についての表示は、ゲームの画面に見当たらない。設定画面に1行足すのがおすすめ（第2段階で一緒にできる）。

## 7. 探し方（どこを見たか）

- 生成済みの15ページ（`tour/` 14都市＋`tour/ending`）と `world/index.html`。ページをブラウザなしで開き、ゲーム本体の関数でどの文がだれの声・どの速さで鳴るかを決めた。
- **本物の読み上げの関数（sayVoiced）が求める鍵と、1件ずつ突き合わせた: 324,564回・違い0。**
- 見た仕組み: 場面（返事・選択肢・時間帯や再訪の言いかえ・あとの一言・締めの一言・相槌・聞き返し・ゆっくりの言い直し）、窓口と日本語スタッフ、ルル（褒め言葉・合いの手・地図・ミニゲーム・カンペの代わり読み）、賢者（広間・夢・水晶）、カールの手紙17通、英会話カフェ・フリートーク・地元のカフェ、友達のチャットと再会、道で会う人、出発を断るスタッフ、発音の練習、終わりのアルバム、タイトルの語り。
- **声が出ないと分かったもの**: 朝・夜の一言と NOTICE、手紙の紙の文（読み上げは「お手本」だけ）、ナイロビのホテルの5場面、ルルの日本語の合いの手、選択肢そのもの（選んだ文だけ鳴る）。単語カードの発音は6語だけで、端末の読み上げ。
- 空港の環境放送（ざわめきの中の放送）は、もう音のファイルになっている。
- 数えていないもの: `guam/` と `dubai/`（Azure の声を使っていない古いページ）、いまの流れで通らない窓口の25場面、フォニックスの「苦手だった語」（プレイヤーごとに変わる）。

## 8. C ファイルにできない文

| 文 | 理由 |
|---|---|
| 先生・地元の人とのフリートークの返事、言い直しの提案 | その場の会話から作られる |
| 友達から届く、旅の出来事に合わせた手紙 | その場で作られる |
| 「Sorry, X?」「Oh, X!」（聞き返しと合点） | 聞こえた単語が入る |
| 「You can go after …」（出発できる時刻） | 時刻が入る |
| 「We spent ¥… It was worth it.」 | 合計金額が入る |
| 「Day N. …」（アルバムの日ごとの一文） | 日数と、その人の旅の内容が入る |
| 「前回、…に行きたいと言っていましたね。」など2文 | 前の旅の内容が入る |
| フォニックスの苦手な語 | その人が言えなかった語 |
| 未来の声の水晶 | その人の声を端末の中で作る |
| フリートークの予備の返事（相槌8×話題）・知らない人の「I'm visiting from …」つき | 文は決まっているが、組み合わせが多い（後者は21,460通り）。前半と後半を分けて鳴らせばファイルにできるので、やるなら第2段階のあと |

## 9. 声の割り当ての問題（何も変えていない）

**絵と性別が合わない声: 登録の上では0件。** ビルドが毎回確かめている。ただし次の33人は、性別が絵からはっきりせず**推測**で登録されている: ナイロビ 7（traveler・lounge_guest・ev_runner・ev_wet・safari_guide・ev_ribbon・market_vendor）、ドーハ 3（c_walker・d_photo・d_seat）、ロヴァニエミ 2（r_nguest・rvn_keeper）、アテネ 3（a_officer・a_ck・a_gate）、ホノルル 2（h_guard・h_ranger）、ローマ 4（m_bag・m_rail・m_tk・m_gelato2）、チューリッヒ 3（z_zone・z_lost・z_quiet）、ロンドン 1（l_tube）、友達 5（Giulia・Lena・Tiago・Liam・Mei Ling）、困りごとの相手 3（チューリッヒ・ニューヨーク・バンコク）。人物の絵の差し替えが進んでいるので、作る直前にもう一度確かめる。

**同じ声が近くに出る所。** 必須の流れ（到着・街・出発）には無い。寄り道の場所は点検の対象から外れていて、重なっている。

### 同じ場所に、同じ声の別人がいる（16組）

| 都市 | 場所 | 人1 | 人2 | 同じ声 |
|---|---|---|---|---|
| アテネ | アクロポリス | Entrance staff（`ath_x_acro_ticket`） | Museum desk（`ath_x_museum_desk`） | en-GB-Olivia |
| アテネ | アクロポリス | Entrance staff（`ath_x_acro_ticket`） | Cafe staff（`ath_x_museum_cafe`） | en-GB-Olivia |
| アテネ | アクロポリス | Site staff（`ath_x_acro_guard`） | Visitor at the viewpoint（`ath_x_acro_view`） | en-GB-Elliot |
| アテネ | アクロポリス | Museum desk（`ath_x_museum_desk`） | Cafe staff（`ath_x_museum_cafe`） | en-GB-Olivia |
| ローマ | 夕日の遺跡 | Traveler at sunset（`rom_x_forum_view`） | Local on an evening walk（`rom_x_evening_walk`） | en-GB-Hollie |
| ニューヨーク | 図書館 | Library guide（`nyc_x_library_lions`） | Gallery staff（`nyc_x_library_pooh`） | en-US-Michelle |
| ホノルル | 東の浜辺 | Lifeguard（`hnl_x_beach_relax`） | Man at the shower（`hnl_x_shower`） | en-US-Davis |
| ホノルル | ワイキキの浜辺 | Walker（`hnl_x_beach_breakfast`） | Next table（`hnl_x_sunset`） | en-US-Nancy |
| ホノルル | ワイキキの浜辺 | Walker（`hnl_x_beach_breakfast`） | Hula dancer（`hnl_x_hula`） | en-US-Nancy |
| ホノルル | ワイキキの浜辺 | Next table（`hnl_x_sunset`） | Hula dancer（`hnl_x_hula`） | en-US-Nancy |
| シドニー | オペラハウスと港 | Tour guide（`syd_x_opera_tour`） | Photographer（`syd_x_chair`） | en-AU-Darren |
| シドニー | オペラハウスと港 | Tour guide（`syd_x_opera_tour`） | Passenger（`syd_x_manly`） | en-AU-Darren |
| シドニー | オペラハウスと港 | Photographer（`syd_x_chair`） | Passenger（`syd_x_manly`） | en-AU-Darren |
| シドニー | ハーバーブリッジ | Walker（`syd_x_bridgewalk`） | Stargazer（`syd_x_observatory`） | en-AU-Darren |
| シドニー | ボンダイ | Lifeguard（`syd_x_flags`） | Fish and chips shop staff（`syd_x_chips`） | en-AU-Darren |
| シンガポール | 巨大な木 | Garden guide（`sin_x_supertree`） | Visitor（`sin_x_rhapsody`） | en-GB-Ethan |

### となりの場所で同じ声（51組）

<details><summary>一覧</summary>

| 都市 | 場所 | 人1 | 人2 | 同じ声 |
|---|---|---|---|---|
| アテネ | アクロポリス→プラカ | Entrance staff（`ath_x_acro_ticket`） | Lost traveler（`ath_x_plaka_walk`） | en-GB-Olivia |
| アテネ | アクロポリス→プラカ | Museum desk（`ath_x_museum_desk`） | Lost traveler（`ath_x_plaka_walk`） | en-GB-Olivia |
| アテネ | アクロポリス→プラカ | Cafe staff（`ath_x_museum_cafe`） | Lost traveler（`ath_x_plaka_walk`） | en-GB-Olivia |
| アテネ | リカヴィトス→市場 | Traveler at sunset（`ath_x_lyca_sunset`） | Olive seller（`ath_x_market_olive`） | en-GB-Ethan |
| アテネ | 通りのカフェ→屋上 | Cafe staff（`ath_x_coffee_freddo`） | Hotel guest（`ath_x_hotel_roof`） | en-GB-Olivia |
| チューリッヒ | 塔が2本の教会→シャガールの窓 | Church guide（`zur_x_grossmunster`） | Church desk（`zur_x_fraumunster`） | en-GB-Libby |
| チューリッヒ | 湖→チョコの博物館 | Pier staff（`zur_x_lake_boat`） | Chocolate museum staff（`zur_x_lindt_museum`） | en-GB-Elliot |
| チューリッヒ | 湖→チョコの博物館 | Lakeside cafe staff（`zur_x_lake_swim`） | Chocolate shop staff（`zur_x_ev_lulu_choc`） | en-GB-Libby |
| チューリッヒ | チョコの博物館→朝の市場 | Chocolate museum staff（`zur_x_lindt_museum`） | Cheese seller（`zur_x_market_cheese`） | en-GB-Elliot |
| フランクフルト | 鉄の橋→ゲーテの家 | Local on the bridge（`fra_x_eisernersteg`） | Goethe House desk（`fra_x_goethe_house`） | en-GB-Abbi |
| フランクフルト | 展望台→ホテルの部屋 | Viewing platform ticket staff（`fra_x_main_tower_ticket`） | Night staff（`fra_x_hotel_night_skyline`） | en-GB-Abbi |
| ロンドン | ロンドン塔→タクシー乗り場 | Yeoman Warder（`lon_x_tower_ravens`） | Taxi driver（`lon_x_taxi`） | en-GB-Oliver |
| ロンドン | バス停→ホテルの部屋 | Bus driver（`lon_x_ev_lulu_bus`） | Front desk（`lon_x_hotel_night_tea`） | en-GB-Libby |
| リスボン | 路面電車→展望台とお城 | Tram driver（`lis_x_tram_ticket`） | Local at the viewpoint（`lis_x_view_luzia`） | en-GB-Elliot |
| リスボン | 展望台とお城→ファド | Local at the viewpoint（`lis_x_view_luzia`） | Fado house host（`lis_x_fado_house`） | en-GB-Elliot |
| リスボン | 展望台とお城→ファド | Castle staff（`lis_x_castle_peacock`） | Fado museum desk（`lis_x_fado_museum`） | en-GB-Abbi |
| リスボン | 坂道→ベレン | Local on the hill（`lis_x_ev_lulu_hill`） | Belem pastry shop staff（`lis_x_belem_nata`） | en-NZ-Molly |
| リスボン | ベレン→川と橋 | Belem pastry shop staff（`lis_x_belem_nata`） | Local by the river（`lis_x_river_bridge`） | en-NZ-Molly |
| リスボン | ベレン→川と橋 | Belem Tower guide（`lis_x_belem_tower`） | Ferry staff（`lis_x_river_ferry`） | en-GB-Elliot |
| ニューヨーク | 自由の女神→橋と夜景 | Ferry passenger（`nyc_x_liberty_ferry`） | Local on the bridge（`nyc_x_brooklyn_bridge`） | en-US-Eric |
| ニューヨーク | 案内所→搭乗口 | Information desk（`nyc_x_arr_welcome`） | Gate staff（`nyc_x_dep_group`） | en-US-Michelle |
| ホノルル | レンタカー→東の浜辺 | Rental car staff（`hnl_x_arr_rental`） | Snorkeler（`hnl_x_snorkel`） | en-US-Nancy |
| ホノルル | 東の浜辺→ワイキキの浜辺 | Lifeguard（`hnl_x_beach_relax`） | Surfboard rental staff（`hnl_x_duke`） | en-US-Davis |
| ホノルル | 東の浜辺→ワイキキの浜辺 | Snorkeler（`hnl_x_snorkel`） | Walker（`hnl_x_beach_breakfast`） | en-US-Nancy |
| ホノルル | 東の浜辺→ワイキキの浜辺 | Snorkeler（`hnl_x_snorkel`） | Next table（`hnl_x_sunset`） | en-US-Nancy |
| ホノルル | 東の浜辺→ワイキキの浜辺 | Snorkeler（`hnl_x_snorkel`） | Hula dancer（`hnl_x_hula`） | en-US-Nancy |
| ホノルル | 東の浜辺→ワイキキの浜辺 | Man at the shower（`hnl_x_shower`） | Surfboard rental staff（`hnl_x_duke`） | en-US-Davis |
| ホノルル | ワイキキの浜辺→ダイヤモンドヘッド | Walker（`hnl_x_beach_breakfast`） | Preserve staff（`hnl_x_hanauma`） | en-US-Nancy |
| ホノルル | ワイキキの浜辺→ダイヤモンドヘッド | Next table（`hnl_x_sunset`） | Preserve staff（`hnl_x_hanauma`） | en-US-Nancy |
| ホノルル | ワイキキの浜辺→ダイヤモンドヘッド | Hula dancer（`hnl_x_hula`） | Preserve staff（`hnl_x_hanauma`） | en-US-Nancy |
| ホノルル | ワイキキの浜辺→ダイヤモンドヘッド | Surfboard rental staff（`hnl_x_duke`） | Park ranger（`hnl_x_diamond`） | en-US-Davis |
| ホノルル | ダイヤモンドヘッド→真珠湾 | Park ranger（`hnl_x_diamond`） | Memorial staff（`hnl_x_pearl`） | en-US-Davis |
| ホノルル | 真珠湾→レンタカー返却所 | Memorial staff（`hnl_x_pearl`） | Rental car staff（`hnl_x_dep_rental_return`） | en-US-Davis |
| シドニー | 到着ラウンジ→オペラハウスと港 | Lounge staff（`syd_x_arr_lounge`） | Walker（`syd_x_opera_night`） | en-AU-Elsie |
| シドニー | オペラハウスと港→ハーバーブリッジ | Tour guide（`syd_x_opera_tour`） | Walker（`syd_x_bridgewalk`） | en-AU-Darren |
| シドニー | オペラハウスと港→ハーバーブリッジ | Tour guide（`syd_x_opera_tour`） | Stargazer（`syd_x_observatory`） | en-AU-Darren |
| シドニー | オペラハウスと港→ハーバーブリッジ | Photographer（`syd_x_chair`） | Walker（`syd_x_bridgewalk`） | en-AU-Darren |
| シドニー | オペラハウスと港→ハーバーブリッジ | Photographer（`syd_x_chair`） | Stargazer（`syd_x_observatory`） | en-AU-Darren |
| シドニー | オペラハウスと港→ハーバーブリッジ | Passenger（`syd_x_manly`） | Walker（`syd_x_bridgewalk`） | en-AU-Darren |
| シドニー | オペラハウスと港→ハーバーブリッジ | Passenger（`syd_x_manly`） | Stargazer（`syd_x_observatory`） | en-AU-Darren |
| シドニー | オペラハウスと港→ハーバーブリッジ | Walker（`syd_x_opera_night`） | Market stallholder（`syd_x_market`） | en-AU-Elsie |
| シドニー | ハーバーブリッジ→ボンダイ | Walker（`syd_x_bridgewalk`） | Lifeguard（`syd_x_flags`） | en-AU-Darren |
| シドニー | ハーバーブリッジ→ボンダイ | Walker（`syd_x_bridgewalk`） | Fish and chips shop staff（`syd_x_chips`） | en-AU-Darren |
| シドニー | ハーバーブリッジ→ボンダイ | Stargazer（`syd_x_observatory`） | Lifeguard（`syd_x_flags`） | en-AU-Darren |
| シドニー | ハーバーブリッジ→ボンダイ | Stargazer（`syd_x_observatory`） | Fish and chips shop staff（`syd_x_chips`） | en-AU-Darren |
| シンガポール | 巨大な木→セントーサ | Garden guide（`sin_x_supertree`） | Cable car staff（`sin_x_cable_ticket`） | en-GB-Ethan |
| シンガポール | 巨大な木→セントーサ | Dome staff（`sin_x_cloud`） | Beach shuttle staff（`sin_x_sentosa_beach`） | en-GB-Abbi |
| シンガポール | 巨大な木→セントーサ | Visitor（`sin_x_rhapsody`） | Cable car staff（`sin_x_cable_ticket`） | en-GB-Ethan |
| バンコク | お寺→マッサージ店 | Temple staff（`bkk_x_marble`） | Massage student（`bkk_x_massage_day`） | en-US-Amber |
| バンコク | お寺→マッサージ店 | Restaurant staff（`bkk_x_chom_sunset`） | Massage staff（`bkk_x_massage_night`） | en-PH-Rosa |
| バンコク | マッサージ店→ガネーシャ(遠出) | Massage staff（`bkk_x_massage_night`） | Temple shop staff（`bkk_x_gan_temple`） | en-PH-Rosa |

</details>

### 1つの声を4人以上で使っている都市

| 都市 | 声のある人 | 使っている声の数 | 4人以上の声 |
|---|--:|--:|---|
| ナイロビ・羽田 | 39 | 25 | en-TZ-Imani=4 |
| ドーハ | 35 | 18 | — |
| ロヴァニエミ | 31 | 16 | — |
| アテネ | 31 | 11 | en-GB-Olivia=10 en-GB-Ethan=4 en-GB-Elliot=5 |
| ローマ | 33 | 15 | en-GB-Hollie=7 en-GB-Oliver=5 en-GB-Noah=5 |
| チューリッヒ | 31 | 10 | en-GB-Libby=9 en-IE-Connor=4 en-GB-Elliot=6 |
| フランクフルト | 32 | 13 | en-GB-Abbi=7 en-ZA-Luke=5 en-IE-Connor=4 |
| ロンドン | 30 | 10 | en-GB-Libby=7 en-GB-Oliver=6 en-GB-Olivia=6 |
| リスボン | 31 | 10 | en-GB-Hollie=4 en-GB-Abbi=4 en-GB-Elliot=8 en-NZ-Molly=6 |
| ニューヨーク | 30 | 9 | en-US-Michelle=8 en-US-Tony=6 en-US-Cora=4 en-US-Eric=4 |
| ホノルル | 29 | 10 | en-US-Davis=9 en-US-Nancy=9 |
| シドニー | 31 | 9 | en-AU-Darren=11 en-AU-Freya=4 en-AU-Joanne=4 en-AU-Elsie=4 |
| シンガポール | 31 | 15 | en-GB-Ethan=5 en-GB-Abbi=4 |
| バンコク | 39 | 13 | en-US-Guy=5 en-US-Amber=5 en-US-Jason=4 en-PH-Rosa=6 |

ほかに、主要な人と同じ声: 賢者の Alfie をロヴァニエミの入国審査官・村の客、アテネの客引き・会計の店員が使っている。カールの Christopher は、ニューヨークの友達と先生1人と同じ（カールは高さを8%下げている）。

## 10. 数えた表（道具の出力そのまま）

「行数」は台本の行（同じ文でも話す人・場面が違えば別）。「ファイル」は同じ文・声・高さ・速さを1つにまとめた数。

#### Aの中の分け方

| 分け方 | 行数 | ファイル | 文字数 | 課金文字数 | 費用(ドル) | 費用(円) | 長さ(時間) | MP3 48k(MB) | Opus 24k(MB) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| A1 旅で鳴る固定の台詞 | 18,547 | 12,108 | 506,983 | 736,427 | 11.05 | 1,757 | 11.1 | 240 | 120 |
| A2 ルルがカンペを代わりに言う声 | 6,316 | 6,316 | 197,944 | 469,532 | 7.04 | 1,121 | 3.6 | 78 | 39 |
| A3 英語の先生30人ぶんの声(手紙・フリートーク) | 2,280 | 2,280 | 147,066 | 166,774 | 2.50 | 398 | 3.2 | 70 | 35 |
| A4 道で会う知らない人(27の声×88話題) | 11,766 | 10,986 | 470,021 | 858,291 | 12.87 | 2,048 | 10.3 | 223 | 111 |
| **合計** | 38,909 | 31,690 | 1,322,014 | 2,231,024 | 33.47 | 5,324 | 28.2 | 610 | 305 |

#### A1 を都市別

| 都市 | 行数 | ファイル | 文字数 | 課金文字数 | 費用(ドル) | 費用(円) | 長さ(時間) | MP3 48k(MB) | Opus 24k(MB) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 羽田(冒頭・窓口をふくむ) | 293 | 232 | 8,336 | 13,618 | 0.20 | 32 | 0.2 | 5 | 2 |
| ナイロビ | 614 | 576 | 25,180 | 36,202 | 0.54 | 86 | 0.6 | 12 | 6 |
| ドーハ | 630 | 597 | 24,531 | 36,255 | 0.54 | 87 | 0.5 | 12 | 6 |
| ロヴァニエミ | 693 | 680 | 31,684 | 45,389 | 0.68 | 108 | 0.7 | 15 | 7 |
| アテネ | 569 | 554 | 28,436 | 37,925 | 0.57 | 91 | 0.6 | 13 | 7 |
| ローマ | 587 | 566 | 27,798 | 37,242 | 0.56 | 89 | 0.6 | 13 | 7 |
| チューリッヒ | 552 | 544 | 26,359 | 33,227 | 0.50 | 79 | 0.6 | 12 | 6 |
| フランクフルト | 630 | 619 | 30,386 | 39,369 | 0.59 | 94 | 0.7 | 14 | 7 |
| ロンドン | 563 | 552 | 30,486 | 37,961 | 0.57 | 91 | 0.7 | 14 | 7 |
| リスボン | 613 | 593 | 30,057 | 38,571 | 0.58 | 92 | 0.7 | 14 | 7 |
| ニューヨーク | 642 | 622 | 29,897 | 39,219 | 0.59 | 94 | 0.7 | 14 | 7 |
| ホノルル | 613 | 588 | 28,738 | 37,143 | 0.56 | 89 | 0.6 | 14 | 7 |
| シドニー | 603 | 584 | 27,871 | 36,364 | 0.55 | 87 | 0.6 | 13 | 7 |
| シンガポール | 569 | 555 | 29,055 | 36,710 | 0.55 | 88 | 0.6 | 14 | 7 |
| バンコク | 568 | 555 | 31,144 | 38,201 | 0.57 | 91 | 0.7 | 15 | 7 |
| 終わりのアルバム | 12 | 12 | 733 | 1,249 | 0.02 | 3 | 0.0 | 0 | 0 |
| タイトル | 3 | 3 | 54 | 196 | 0.00 | 0 | 0.0 | 0 | 0 |
| 共通(どの都市でも使う) | 9,793 | 3,676 | 96,238 | 191,586 | 2.87 | 457 | 2.1 | 45 | 22 |
| **合計** | 18,547 | 12,108 | 506,983 | 736,427 | 11.05 | 1,757 | 11.1 | 240 | 120 |

#### A2 を都市別

| 都市 | 行数 | ファイル | 文字数 | 課金文字数 | 費用(ドル) | 費用(円) | 長さ(時間) | MP3 48k(MB) | Opus 24k(MB) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 羽田(冒頭・窓口をふくむ) | 102 | 102 | 2,667 | 7,053 | 0.11 | 17 | 0.0 | 1 | 1 |
| ナイロビ | 358 | 358 | 10,258 | 25,652 | 0.38 | 61 | 0.2 | 4 | 2 |
| ドーハ | 384 | 384 | 11,669 | 28,181 | 0.42 | 67 | 0.2 | 5 | 2 |
| ロヴァニエミ | 444 | 444 | 14,158 | 33,250 | 0.50 | 79 | 0.3 | 6 | 3 |
| アテネ | 366 | 366 | 11,319 | 27,057 | 0.41 | 65 | 0.2 | 4 | 2 |
| ローマ | 392 | 392 | 12,330 | 29,186 | 0.44 | 70 | 0.2 | 5 | 2 |
| チューリッヒ | 397 | 397 | 12,530 | 29,601 | 0.44 | 71 | 0.2 | 5 | 2 |
| フランクフルト | 405 | 405 | 13,390 | 30,805 | 0.46 | 74 | 0.2 | 5 | 3 |
| ロンドン | 404 | 404 | 13,312 | 30,684 | 0.46 | 73 | 0.2 | 5 | 3 |
| リスボン | 393 | 393 | 12,542 | 29,441 | 0.44 | 70 | 0.2 | 5 | 2 |
| ニューヨーク | 422 | 422 | 13,366 | 31,512 | 0.47 | 75 | 0.2 | 5 | 3 |
| ホノルル | 412 | 412 | 13,331 | 31,047 | 0.47 | 74 | 0.2 | 5 | 3 |
| シドニー | 413 | 413 | 13,634 | 31,393 | 0.47 | 75 | 0.2 | 5 | 3 |
| シンガポール | 404 | 404 | 14,002 | 31,374 | 0.47 | 75 | 0.3 | 5 | 3 |
| バンコク | 426 | 426 | 16,308 | 34,626 | 0.52 | 83 | 0.3 | 6 | 3 |
| 共通(どの都市でも使う) | 594 | 594 | 13,128 | 38,670 | 0.58 | 92 | 0.2 | 5 | 3 |
| **合計** | 6,316 | 6,316 | 197,944 | 469,532 | 7.04 | 1,121 | 3.6 | 78 | 39 |

#### A1 を種類別

| 種類 | 行数 | ファイル | 文字数 | 課金文字数 | 費用(ドル) | 費用(円) | 長さ(時間) | MP3 48k(MB) | Opus 24k(MB) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 場面の台詞 | 5,686 | 5,595 | 309,160 | 404,830 | 6.07 | 966 | 6.8 | 147 | 74 |
| 聞き返し(共通) | 857 | 94 | 2,496 | 5,472 | 0.08 | 13 | 0.1 | 1 | 1 |
| 相槌(共通) | 4,462 | 496 | 3,875 | 4,575 | 0.07 | 11 | 0.1 | 2 | 1 |
| 場面の台詞(あとの一言) | 1,568 | 1,482 | 68,114 | 89,967 | 1.35 | 215 | 1.5 | 32 | 16 |
| 会話の締めの一言 | 906 | 629 | 7,418 | 7,589 | 0.11 | 18 | 0.2 | 4 | 2 |
| ルルが代わりに言う(カンペの文) | 14 | 7 | 106 | 407 | 0.01 | 1 | 0.0 | 0 | 0 |
| ルルの合いの手 | 59 | 59 | 1,777 | 4,315 | 0.06 | 10 | 0.0 | 1 | 0 |
| ルルの褒め言葉 | 100 | 100 | 2,542 | 6,842 | 0.10 | 16 | 0.0 | 1 | 0 |
| ルルの一言(地図・ミニゲーム) | 50 | 50 | 1,330 | 3,420 | 0.05 | 8 | 0.0 | 1 | 0 |
| 入口の一言 | 1 | 1 | 47 | 78 | 0.00 | 0 | 0.0 | 0 | 0 |
| 賢者 | 22 | 22 | 949 | 1,631 | 0.02 | 4 | 0.0 | 0 | 0 |
| ルルの日本語の案内 | 1 | 1 | 46 | 96 | 0.00 | 0 | 0.0 | 0 | 0 |
| 賢者(夢) | 33 | 33 | 2,336 | 3,326 | 0.05 | 8 | 0.1 | 1 | 1 |
| カール | 53 | 53 | 2,735 | 5,014 | 0.08 | 12 | 0.1 | 1 | 1 |
| 手紙の読み方(ルル) | 21 | 21 | 2,919 | 3,822 | 0.06 | 9 | 0.1 | 1 | 1 |
| フリートークの決まり文(地元の人) | 504 | 432 | 15,828 | 28,788 | 0.43 | 69 | 0.3 | 8 | 4 |
| 先生の見送り | 30 | 30 | 1,034 | 1,276 | 0.02 | 3 | 0.0 | 0 | 0 |
| 友達のメッセージ(🔊を押すと鳴る) | 150 | 150 | 6,543 | 11,193 | 0.17 | 27 | 0.1 | 3 | 2 |
| 知らない人(声は毎回くじ引き) | 1,135 | 192 | 2,093 | 3,053 | 0.05 | 7 | 0.0 | 1 | 0 |
| 友達とばったり | 2,208 | 2,008 | 58,633 | 116,249 | 1.74 | 277 | 1.3 | 28 | 14 |
| 出発を断るスタッフ | 70 | 66 | 3,712 | 3,712 | 0.06 | 9 | 0.1 | 2 | 1 |
| 上達の一言(場面の人) | 137 | 137 | 5,764 | 5,796 | 0.09 | 14 | 0.1 | 3 | 1 |
| 窓口の一言 | 6 | 6 | 104 | 320 | 0.00 | 1 | 0.0 | 0 | 0 |
| 機内のマイクの場面 | 2 | 2 | 70 | 70 | 0.00 | 0 | 0.0 | 0 | 0 |
| 発音の練習(強化合宿) | 390 | 361 | 3,349 | 18,872 | 0.28 | 45 | 0.1 | 1 | 1 |
| 発音の練習(フォニックス) | 22 | 21 | 98 | 1,001 | 0.02 | 2 | 0.0 | 0 | 0 |
| 聞き直し(枠をタップ) | 45 | 45 | 3,118 | 3,268 | 0.05 | 8 | 0.1 | 1 | 1 |
| 終わりのアルバムのルル | 12 | 12 | 733 | 1,249 | 0.02 | 3 | 0.0 | 0 | 0 |
| タイトルの語り | 3 | 3 | 54 | 196 | 0.00 | 0 | 0.0 | 0 | 0 |
| **合計** | 18,547 | 12,108 | 506,983 | 736,427 | 11.05 | 1,757 | 11.1 | 240 | 120 |

#### A全体を言語別

| 言語 | 行数 | ファイル | 文字数 | 課金文字数 | 費用(ドル) | 費用(円) | 長さ(時間) | MP3 48k(MB) | Opus 24k(MB) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 英語 | 38,761 | 31,591 | 1,319,855 | 2,225,581 | 33.38 | 5,311 | 28.1 | 608 | 304 |
| 日本語 | 148 | 99 | 2,159 | 5,443 | 0.08 | 13 | 0.1 | 2 | 1 |
| **合計** | 38,909 | 31,690 | 1,322,014 | 2,231,024 | 33.47 | 5,324 | 28.2 | 610 | 305 |

#### A1+A2 を声別

| 声 | 行数 | ファイル | 文字数 | 課金文字数 | 費用(ドル) | 費用(円) | 長さ(時間) | MP3 48k(MB) | Opus 24k(MB) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| en-US-AnaNeural -6% | 7,063 | 7,013 | 213,308 | 514,807 | 7.72 | 1,229 | 3.9 | 84 | 42 |
| en-GB-LibbyNeural | 1,057 | 587 | 28,113 | 36,402 | 0.55 | 87 | 0.6 | 13 | 7 |
| en-GB-OliviaNeural | 968 | 559 | 27,722 | 36,309 | 0.54 | 87 | 0.6 | 13 | 7 |
| en-GB-ElliotNeural | 1,002 | 537 | 27,067 | 32,289 | 0.48 | 77 | 0.6 | 13 | 6 |
| en-GB-HollieNeural | 927 | 541 | 25,734 | 31,676 | 0.48 | 76 | 0.6 | 12 | 6 |
| en-GB-NoahNeural | 843 | 475 | 23,179 | 29,601 | 0.44 | 71 | 0.5 | 11 | 5 |
| en-GB-ThomasNeural | 405 | 384 | 18,606 | 29,498 | 0.44 | 70 | 0.4 | 9 | 4 |
| en-GB-OliverNeural | 744 | 408 | 20,991 | 25,528 | 0.38 | 61 | 0.5 | 10 | 5 |
| en-GB-AbbiNeural | 816 | 432 | 23,199 | 25,338 | 0.38 | 60 | 0.5 | 11 | 5 |
| en-GB-EthanNeural | 715 | 388 | 19,457 | 23,419 | 0.35 | 56 | 0.4 | 9 | 5 |
| en-IE-ConnorNeural | 504 | 288 | 12,359 | 19,711 | 0.30 | 47 | 0.3 | 6 | 3 |
| en-PH-RosaNeural | 449 | 256 | 10,080 | 17,072 | 0.26 | 41 | 0.2 | 5 | 2 |
| en-US-NancyNeural | 433 | 264 | 12,147 | 15,509 | 0.23 | 37 | 0.3 | 6 | 3 |
| en-AU-DarrenNeural | 405 | 233 | 10,188 | 14,210 | 0.21 | 34 | 0.2 | 5 | 2 |
| en-NZ-MollyNeural | 280 | 193 | 8,401 | 13,503 | 0.20 | 32 | 0.2 | 4 | 2 |
| en-US-TonyNeural | 325 | 227 | 9,916 | 13,068 | 0.20 | 31 | 0.2 | 5 | 2 |
| en-GB-RyanNeural | 275 | 225 | 7,892 | 12,885 | 0.19 | 31 | 0.2 | 4 | 2 |
| en-KE-AsiliaNeural | 255 | 203 | 7,041 | 12,662 | 0.19 | 30 | 0.2 | 3 | 2 |
| en-US-MichelleNeural | 336 | 198 | 10,012 | 11,194 | 0.17 | 27 | 0.2 | 5 | 2 |
| en-US-AriaNeural | 209 | 183 | 5,870 | 11,043 | 0.17 | 26 | 0.1 | 3 | 1 |
| en-US-ChristopherNeural | 204 | 178 | 5,605 | 10,598 | 0.16 | 25 | 0.1 | 3 | 1 |
| en-IE-EmilyNeural | 217 | 178 | 5,576 | 10,389 | 0.16 | 25 | 0.1 | 3 | 1 |
| en-GB-SoniaNeural | 200 | 178 | 5,550 | 10,363 | 0.16 | 25 | 0.1 | 3 | 1 |
| en-GB-MiaNeural | 204 | 178 | 5,547 | 10,360 | 0.16 | 25 | 0.1 | 3 | 1 |
| en-IN-PrabhatNeural | 186 | 173 | 5,407 | 10,251 | 0.15 | 24 | 0.1 | 3 | 1 |
| en-AU-WilliamNeural | 203 | 177 | 5,419 | 10,232 | 0.15 | 24 | 0.1 | 3 | 1 |
| en-ZA-LeahNeural | 198 | 172 | 5,370 | 10,183 | 0.15 | 24 | 0.1 | 3 | 1 |
| en-NZ-MitchellNeural | 198 | 172 | 5,316 | 10,129 | 0.15 | 24 | 0.1 | 3 | 1 |
| en-US-DavisNeural | 345 | 184 | 8,835 | 10,127 | 0.15 | 24 | 0.2 | 4 | 2 |
| en-SG-LunaNeural | 198 | 172 | 5,259 | 10,072 | 0.15 | 24 | 0.1 | 2 | 1 |
| en-GB-BellaNeural | 185 | 172 | 5,215 | 10,028 | 0.15 | 24 | 0.1 | 2 | 1 |
| en-GB-AlfieNeural | 200 | 135 | 6,699 | 9,874 | 0.15 | 24 | 0.1 | 3 | 2 |
| en-HK-YanNeural | 189 | 163 | 4,909 | 9,479 | 0.14 | 23 | 0.1 | 2 | 1 |
| en-US-RogerNeural | 209 | 122 | 6,004 | 8,112 | 0.12 | 19 | 0.1 | 3 | 1 |
| en-US-CoraNeural | 249 | 145 | 6,762 | 7,639 | 0.11 | 18 | 0.1 | 3 | 2 |
| en-IN-KunalNeural | 145 | 124 | 4,277 | 7,579 | 0.11 | 18 | 0.1 | 2 | 1 |
| en-US-SaraNeural | 259 | 139 | 6,475 | 7,293 | 0.11 | 17 | 0.1 | 3 | 2 |
| en-TZ-ElimuNeural | 165 | 123 | 4,102 | 7,284 | 0.11 | 17 | 0.1 | 2 | 1 |
| en-ZA-LukeNeural | 187 | 100 | 4,800 | 7,112 | 0.11 | 17 | 0.1 | 2 | 1 |
| en-US-EricNeural | 218 | 124 | 5,743 | 7,101 | 0.11 | 17 | 0.1 | 3 | 1 |
| en-US-BrandonNeural | 200 | 114 | 5,496 | 6,728 | 0.10 | 16 | 0.1 | 3 | 1 |
| en-AU-ElsieNeural | 175 | 109 | 4,843 | 6,435 | 0.10 | 15 | 0.1 | 2 | 1 |
| en-US-JaneNeural | 190 | 111 | 5,194 | 6,366 | 0.10 | 15 | 0.1 | 2 | 1 |
| en-US-AmberNeural | 213 | 120 | 6,112 | 6,354 | 0.10 | 15 | 0.1 | 3 | 1 |
| en-SG-WayneNeural | 161 | 84 | 3,447 | 5,339 | 0.08 | 13 | 0.1 | 2 | 1 |
| en-US-ChristopherNeural -8% | 53 | 53 | 2,735 | 5,014 | 0.08 | 12 | 0.1 | 1 | 1 |
| en-IN-NeerjaNeural | 98 | 75 | 3,132 | 4,904 | 0.07 | 12 | 0.1 | 1 | 1 |
| en-US-GuyNeural | 147 | 80 | 4,373 | 4,825 | 0.07 | 12 | 0.1 | 2 | 1 |
| en-TZ-ImaniNeural | 133 | 74 | 2,993 | 4,645 | 0.07 | 11 | 0.1 | 1 | 1 |
| en-KE-ChilembaNeural | 89 | 64 | 2,744 | 4,186 | 0.06 | 10 | 0.1 | 1 | 1 |
| en-IN-AnanyaNeural | 107 | 66 | 2,593 | 4,035 | 0.06 | 10 | 0.1 | 1 | 1 |
| en-HK-SamNeural | 96 | 62 | 2,646 | 4,028 | 0.06 | 10 | 0.1 | 1 | 1 |
| en-IN-ArjunNeural | 103 | 66 | 2,412 | 3,944 | 0.06 | 9 | 0.1 | 1 | 1 |
| en-US-JasonNeural | 138 | 73 | 3,858 | 3,920 | 0.06 | 9 | 0.1 | 2 | 1 |
| en-AU-JoanneNeural | 138 | 84 | 3,851 | 3,913 | 0.06 | 9 | 0.1 | 2 | 1 |
| en-US-GuyNeural -12% | 45 | 45 | 1,922 | 3,710 | 0.06 | 9 | 0.0 | 1 | 0 |
| en-AU-FreyaNeural | 103 | 64 | 2,933 | 3,355 | 0.05 | 8 | 0.1 | 1 | 1 |
| ja-JP-ShioriNeural | 84 | 58 | 1,337 | 3,286 | 0.05 | 8 | 0.1 | 1 | 1 |
| en-AU-CarlyNeural | 88 | 49 | 2,050 | 2,322 | 0.03 | 6 | 0.0 | 1 | 0 |
| ja-JP-DaichiNeural | 58 | 35 | 654 | 1,721 | 0.03 | 4 | 0.0 | 1 | 0 |
| en-PH-JamesNeural | 56 | 30 | 1,152 | 1,634 | 0.02 | 4 | 0.0 | 1 | 0 |
| en-CA-ClaraNeural | 41 | 28 | 754 | 816 | 0.01 | 2 | 0.0 | 0 | 0 |
| en-US-JennyNeural | 19 | 19 | 378 | 620 | 0.01 | 1 | 0.0 | 0 | 0 |
| en-US-MonicaNeural | 19 | 19 | 406 | 468 | 0.01 | 1 | 0.0 | 0 | 0 |
| en-CA-LiamNeural | 19 | 19 | 403 | 465 | 0.01 | 1 | 0.0 | 0 | 0 |
| en-US-BrianNeural | 19 | 19 | 389 | 451 | 0.01 | 1 | 0.0 | 0 | 0 |
| en-US-ElizabethNeural | 19 | 19 | 378 | 440 | 0.01 | 1 | 0.0 | 0 | 0 |
| en-AU-KenNeural | 19 | 19 | 363 | 425 | 0.01 | 1 | 0.0 | 0 | 0 |
| en-US-AshleyNeural | 19 | 19 | 356 | 418 | 0.01 | 1 | 0.0 | 0 | 0 |
| en-AU-NatashaNeural | 19 | 19 | 352 | 414 | 0.01 | 1 | 0.0 | 0 | 0 |
| en-US-JacobNeural | 19 | 19 | 351 | 413 | 0.01 | 1 | 0.0 | 0 | 0 |
| ja-JP-AoiNeural +5% | 4 | 4 | 100 | 292 | 0.00 | 1 | 0.0 | 0 | 0 |
| ja-JP-NanamiNeural | 2 | 2 | 68 | 144 | 0.00 | 0 | 0.0 | 0 | 0 |
| **合計** | 24,863 | 18,424 | 704,927 | 1,205,959 | 18.09 | 2,878 | 14.7 | 317 | 159 |

#### B キングの台詞・お手本・選択肢(いまは端末の読み上げ)

| 文(重複なし) | 文字数 | 速さちがいも別に数えると | 1つの声で1回ずつ作る費用(ドル / 円) | 長さ(時間) | MP3 48k(MB) |
|--:|--:|--:|--:|--:|--:|
| 6,379 | 199,631 | 8,037 | 2.99 / 476 | 4.4 | 95 |

このうち、A2でルルの声のファイルができる文: 6,333

#### 相手の台詞なのに、いま端末の読み上げで鳴っているもの

| 話す人 | 文 | 文字数 | 場面 |
|---|--:|--:|---|
| 放送(空港・機内) | 9 | 680 | nbo_gate2・nbo_ev_e_gate・nbo_ev_f_captain・doh_ev_i_board |
| 話者の指定なし | 32 | 1,267 | nbo_ev_e_gate・nbo_ev_f_captain・nbo_song・(入口の一言)・doh_ev_i_board |
| nbo:nbo_c1 | 10 | 348 | nbo_ev_shop1 |
| nbo:nbo_c2 | 21 | 428 | nbo_ev_shop1 |
| nbo:nbo_c3 | 21 | 488 | nbo_ev_shop1 |
| nbo:nbo_c4 | 22 | 491 | nbo_ev_shop1 |
| rvn:rvn_c1 | 22 | 492 | rvn_ev_shop2 |
| rvn:rvn_c2 | 21 | 552 | rvn_ev_shop2 |
| rvn:rvn_c3 | 21 | 418 | rvn_ev_shop2 |
| rvn:rvn_c4 | 21 | 500 | rvn_ev_shop2 |
| ath:merchant | 15 | 497 | ath_ev_merchant |
| rom:merchant | 8 | 423 | rom_ev_merchant |
| zur:merchant | 9 | 505 | zur_ev_merchant |
| lon:merchant | 8 | 488 | lon_ev_merchant |
| nyc:merchant | 8 | 405 | nyc_ev_merchant |
| nyc:nyc:n_skate | 1 | 31 | skate |
| bkk:merchant | 8 | 480 | bkk_ev_merchant |
| **合計** | 257 | 8,493 | |

#### C ファイルにできない・しない文(道具が見つけたぶん)

| 種類 | 組み合わせの数 | 例 |
|---|--:|---|
| 知らない人の自己紹介つき | 21,460 | I'm visiting from Korea. Sorry to ask, but do you know any good restaurants around here? I |
| 出発を断るスタッフ | 28 | Your ticket says twenty-four hours here, my friend. You can go after {T}. |
| 前の旅のメモ(窓口) | 2 | 前回、…に行きたいと言っていましたね。 |
| 旅の合計金額 | 1 | We spent ¥… It was worth it. |
| 旅の日ごとのメモ | 1 | Day N. … |

数えなかった、いまの流れで使わない窓口の場面: 25

本物の読み上げ(sayVoiced)が求める鍵と突き合わせた回数: 324,564(違い 0)
