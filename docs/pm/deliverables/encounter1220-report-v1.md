# ルル呼び出しの出来事（カール・友達・知らない人）と、行くたびに変わる単語カード（報告書 v1・2026-12-20）

## 結論
- **カール**：1つの国に1回だけ。その国の出来事の2〜4回目（3回目がいちばん多い）に出る。国の最初の出来事は必ずカール以外。
- **カール以外の回**：前の国の友達とばったり会うか、まだ行っていない国から来た知らない人に声をかけられる（友達に会える国では半分くらいが友達）。1つの国の出来事は4回まで。
- **知らない人**：最初に「英語できる？」→ ▶A little. ▶Sorry, no. ▶Yes, I do.。話せないと相手は「わかった」と言って何も聞いてこない。少し＝短い文、話せる＝普通の長めの文。
- **英文**：話題28・声のかけ方6・締め7・自己紹介4・話せないときの返し4。国12×声21通りと組み合わせて約24,696通り。道案内の話題は1つだけ。
- **単語カード**：全15都市を15語にし、1回のレッスンは5語。行くたびに、まだ出ていない語から選ぶので、3回目まで毎回ちがうカードになる。カタカナ語なし・都市間でダブりなしは維持。
- **人物登録**：減らしていない（絵の性別の登録532→532、話者と絵の対応454→454、コード描画の話者302→302）。声の表の話者は488→509（知らない人の声21を追加）。
- **未確認**：ブラウザ・Android実機で見ていない（作業環境にブラウザがない）。多言語の声（韓国・日本・中国・台湾）がいまのAzureの無料枠で鳴るかは実機で確認が要る。鳴らないときは端末の英語の読み上げに落ちる。

## 1. 出来事の出し方（carl_count.js・carl.js）
- 次の出来事の目安：ルル呼び出し（ルルに言わせた回数＝ヘルプと3回目の自動の代行）2〜3回（旅の最初は2回）、またはルルを呼ばない人は進めた場面6〜8（最初は6）。届いたら次の移動で1つ起きる。
- 国ごとに数え直す（`save.carl.ek`＝その国の何回目、`save.carl.slot`＝その国のカールの番。2・3・3・4から1つ）。
- 番に届いたらカール（`CARLC.city=1`で1つの国に1回）。それ以外は `ENC.meet`（enc1220.js）。友達も知らない人も出せないときはカール。
- カールを「あとで」で断ったら、その国ではもう出ない（1か国に1回のまま）。
- 点検モードと `?ev=off`（出来事を全部切る設定）は今までどおり（カールだけ・目安5/45）。点検パネルに「知らない人に声をかけられる」「友達とばったり」のボタンを足した。「次の移動で出す」はカール。
- 出来事の場面は寄り道（割りこみ場面 ev）。進み具合・日付・お金・場面の数えに何も足さない。おわると行こうとしていた場所に入る（カールと同じ）。

## 2. 友達の再登場
- 前の国で友達になった人（kanpe-friends-v1 の met）。いまの国の友達と、この国でチャットとイベントがある友達（host）は出さない。1つの国で1回まで。
- 友達の声と絵は友達の場面と同じ（fr_<国>）。流れ：名前を言って驚く → ▶2択（再会の一言）→ 旅の質問 → ▶2択 → お別れ。台詞は声かけ4・再会3・質問4・お別れ3からランダム。

## 3. 知らない人
- 国の候補（ランダム）：韓国・インド・中国・日本・トルコ・ベトナム・イギリス系・台湾・フィリピン・インドネシア・タイ・オーストラリア。いまいる国・もう行った国（イギリス・タイ・オーストラリア）の人は出ない。日本人は出る（お互い日本人と気づかず英語で聞いてくる。日本人は「日本から来た」と言わない）。すぐ前と同じ国・最近の話題は避ける。
- 流れ：声のかけ方（英語できる？）→ ▶A little. ▶Sorry, no. ▶Yes, I do. → 話題の質問（少し＝短い文／話せる＝長い文。ときどき「I'm visiting from Korea.」などの自己紹介から）→ ▶答え2〜3（相手の返し）→ 締め1往復。怪しい人の話題（3つ）は逃げる・断る答えで締めなしで終わる。
- 選択肢は文字だけ見せ、選んだ文だけ見本の声→カンペ→マイク（ふつうの場面と同じ evOpts）。札は「Traveler」。

### 話題の一覧（28）
| 名前 | 種類 | 少し（短い文） | 話せる（長い文） |
|---|---|---|---|
| food | ask | Do you know a good restaurant here? | Sorry to ask, but do you know any good restaurants around here? I'm really hungry, and everything smells so good. |
| hat | nice | Wow, I love your hat! | Wow, I really love your hat! It looks great on you. Where did you get it? |
| charger | shady | Hey. You have a phone charger? | Hey, hey, wait! Do you have a phone charger? My phone is dead. Can I take yours for a while? |
| photo | ask | Can you take my photo, please? | Excuse me, could you take a photo of me in front of this? I want to send it to my family back home. |
| way | ask | Which way is the old town? | Hi, sorry, I think I'm a little lost. Do you know which way the old town is? My map is not helping at all. |
| parrot | odd | Did you see a green bird? | This is strange, but did you see a small green bird? It flew out of my hotel window this morning! |
| candy | nice | Do you want some candy? | I bought way too much candy at the market. Do you want some? Please, take one. The red ones are the best. |
| practice | ask | Can I practice English with you? | Can I practice my English with you for a minute? I'm a little nervous, but I really want to get better. |
| eat | ask | What are you eating? It looks good. | Sorry, I have to ask. What are you eating? It looks so good, and I want to order the same thing. |
| dropped | nice | Excuse me, you dropped this! | Excuse me! I think you dropped this glove back there. Is it yours? I ran all the way to catch you. |
| seat | ask | Is anyone sitting here? | Hi, is anyone sitting here? I walked all day, and I really need to sit down for a minute. |
| sunset | ask | Where can I see the sunset? | Do you know a nice place to watch the sunset around here? I want to take a beautiful picture tonight. |
| gift | ask | What gift is good for my mom? | I'm looking for a gift for my mother. She likes cute things. Do you have any ideas? |
| hello | ask | How do I say hello here? | Sorry, do you know how to say hello in the local language? I want to say it to the people at my hotel. |
| watch | shady | Can you watch my bag? | Hey, can you watch my bag for a few minutes? I'll be right back. Don't worry, there is nothing in it. |
| lost_friend | ask | Did you see a man in red? | I lost my friend in the crowd. Did you see a tall man in a red coat? He has my phone and my ticket! |
| weather | talk | Is it always like this here? | Is the weather always like this here? I packed all the wrong clothes for this trip, I think. |
| like | talk | Do you like this city? | So, what do you think of this city? I just got here yesterday, and I'm already in love with it. |
| pigeon | odd | That bird is looking at me. | Okay, this is a strange question. Do you think that bird is following me? It's been behind me all morning. |
| alone | shady | Are you alone? Come with me. | Hey, are you traveling alone? Come with me. I know a very special shop. Very cheap, just for you. |
| map | odd | Sorry, you are on my map! | Oh, sorry, sorry! I dropped my map, and I think you are standing on it right now. Could you move a little? |
| festival | talk | Are you here for the festival? | Are you here for the festival, too? I heard there is music and dancing in the square tonight. |
| water | ask | Can I drink the water here? | Do you know if the tap water here is safe to drink? I don't want to buy water bottles every day. |
| shoe | odd | Your shoe is untied! | Hey, careful! Your shoe is untied. I almost fell yesterday because of that. Please don't fall like me! |
| souvenir | talk | What did you buy here? | I see your shopping bag! What did you buy? I'm looking for something special to take home. |
| song | odd | Do you know this song? | Listen, that music! Do you know this song? I've heard it in every shop today, and now I can't stop singing it. |
| bus_late | talk | Is the bus late today? | Excuse me, have you been waiting long, too? I think the bus is late today. I hope it comes soon. |
| glasses | odd | Have you seen my glasses? | Sorry, this is silly. Have you seen my glasses? I can't find them anywhere, and I can't see very well. |

種類：ask=聞いてくる・nice=褒める/親切・talk=雑談・odd=少し変・shady=怪しい（逃げる選択肢あり）。

### 例（実際の組み立て）
- 話せる（インド・女性）："Excuse me! Do you speak English?" → Yes, I do. → "I'm a traveler from India. Sorry to ask, but do you know any good restaurants around here? I'm really hungry, and everything smells so good." → Maybe ask at the hotel? → "Good idea. I'll do that." → "Nice talking to you! Take care!" → Nice to meet you, too!
- 少し（トルコ・女性）："Excuse me, sorry! English? Do you speak English?" → A little. → "Wow, I love your hat!" → Thank you! I got it in Japan. → "Japan! I want to go there someday."
- 怪しい人：“Hey. You have a phone charger?” → Sorry, I have to go! → "Hey, wait..."（ここで終わる）
- 話せない："Hi! Sorry, do you speak English?" → Sorry, no. → "Oh, no worries. Enjoy your day!"（何も聞いてこない）

## 4. 国ごとの声
| 国 | 男性 | 女性 | メモ |
|---|---|---|---|
| 韓国 | ko-KR-HyunsuMultilingualNeural | （なし） | Azureにこの国の英語の声がないため、この国の多言語の声で英語を読む（SSMLのlang） |
| インド | en-IN-ArjunNeural | en-IN-AnanyaNeural |  |
| 中国 | zh-CN-YunyiMultilingualNeural | zh-CN-XiaoxiaoMultilingualNeural | Azureにこの国の英語の声がないため、この国の多言語の声で英語を読む（SSMLのlang） |
| 日本 | ja-JP-MasaruMultilingualNeural | （なし） | Azureにこの国の英語の声がないため、この国の多言語の声で英語を読む（SSMLのlang） |
| トルコ | en-GB-EthanNeural | en-GB-HollieNeural | Azureにこの国の英語の声・多言語の声がないため、近い英語の声で代用 |
| ベトナム | en-SG-WayneNeural | en-SG-LunaNeural | Azureにこの国の英語の声・多言語の声がないため、近い英語の声で代用 |
| イギリス | en-GB-NoahNeural | en-GB-AbbiNeural |  |
| 台湾 | （なし） | zh-CN-XiaochenMultilingualNeural | Azureにこの国の英語の声がないため、この国の多言語の声で英語を読む（SSMLのlang）。Azureにこの国の英語の声・多言語の声がないため、近い英語の声で代用 |
| フィリピン | en-PH-JamesNeural | en-PH-RosaNeural |  |
| インドネシア | en-SG-WayneNeural | en-PH-RosaNeural | Azureにこの国の英語の声・多言語の声がないため、近い英語の声で代用 |
| タイ | en-HK-SamNeural | en-HK-YanNeural | Azureにこの国の英語の声・多言語の声がないため、近い英語の声で代用 |
| オーストラリア | en-AU-DarrenNeural | en-AU-ElsieNeural |  |

- 韓国は ko-KR（大韓民国）の声。韓国・日本は多言語の声が男性1つだけなので男性だけ。台湾は女性だけ（中国本土の多言語の声 Xiaochen で代用）。
- 英語の声は全部 docs/voice-assignment.md の表にある声で、性別も表と同じ（voice_data.py が確かめる）。カール・賢者・サンタ・ルル・先生の声は使っていない。
- 声の名前の出典：英語の声＝docs/voice-assignment.md（PMの割り当て表）。多言語の声＝Microsoftの発表（2023-12-19公開、2024-11-28更新）https://techcommunity.microsoft.com/t5/ai-azure-ai-services-blog/introducing-more-multilingual-ai-voices-optimized-for/ba-p/4012832（zh-CN-Xiaoxiao/Xiaochen/YunyiMultilingualNeural）と、Azureの声の一覧を載せている json2video の一覧（確認日2026-12-20）https://json2video.com/ai-voices/azure/languages/korean/ ・ https://json2video.com/ai-voices/azure/languages/japanese/（ko-KR-HyunsuMultilingualNeural・ja-JP-MasaruMultilingualNeural）。Microsoftの公式の声の表（learn.microsoft.com の language-support）は、この作業環境から声の表の部分が読めなかった。Azureの声の一覧API（voices/list）は鍵が要り、中継の /token は許可したサイトからしか使えないので呼んでいない。

## 5. 単語カード（cafe242_data.py・cafe242.js）
- 原因：レッスンが毎回その都市の全部の語（多くの都市で1〜11語）を出していたので、2回目も同じカードだった。
- 直し方：全都市15語に増やし、1回のレッスンは5語。端末に語ごとの出た回数を残し（kanpe-les1220-v1）、出た回数の少ない語から選ぶ。15語なら3回で15枚ぜんぶちがうカード、4回目からまた少ない順。
- 台詞に出る名詞だけでは15語に届かない（前回の報告 words15-katakana-report-v1.md のとおり）。足りない分は、その都市に合う絵で伝わる名詞を足した（`THEME`。カタカナ語の除外リスト413語に当たらないことと、都市間でダブらないことはテストで確かめた）。
- 絵はすべて仮の絵文字（15都市×15語＝225枚）。

| 都市 | 足した語（THEME） |
|---|---|
| hnd | chopsticks, shrine, kite, blossoms, bamboo, goldfish, frog, fox, pond, crow, envelope, carp |
| nbo | hippo, leopard, warthog, hut, vulture, nest, ostrich, antelope |
| doh | dunes, incense, lizard, scorpion, pomegranate, goat, sheep, beard |
| rvn | owl, icicle, woodpecker, chimney |
| ath | ruins, donkey, figs, bees |
| rom | chestnuts, dough, cobblestones, sparrow, puddle, awning, bricks, vines |
| zur | cow, glacier, marmot, ducks, meadow, hedgehog, acorns |
| fra | barge, stork, broom, dumplings, pears, crumbs, rooster, goose |
| lon | fog, drizzle, raven, robin, badger, postbox, moat, drawbridge, crumpet, busker, moss, horse, dustbin |
| lis | seagull, lighthouse, cliff, rooftops, alley, fisherman, crab, squid, peacock, hilltop |
| nyc | skyscraper, raccoon, hydrant, crosswalk, sidewalk, doorman, carousel, newsstand, mural, pothole, ladder, lamppost, chipmunk, squirrel |
| hnl | turtle, whale, volcano, seaweed, coral, shark, sandcastle, gecko |
| syd | possum, cockatoo, magpie, ibis, pebbles, crayfish, flies, sunflower |
| sin | parrot, otter, skewers, lightning, kingfisher, hornbill, waterfall, ferns, lotus, bicycle, butterflies, mosquito |
| bkk | eel, canal, wok, spire, pottery, raft, dragonfly, prawns, riverbank, tortoise, doorway, fireflies, orchard, longboat |

## 6. 必要な絵（PM側・art-fix-list-v1.md に enc-1〜を追加）
- 知らない人の立ち絵：話者ごとに1人（21人）。いまは仮の絵（アテネ・シンガポール・ローマの旅行者の絵を借用）。
  - enc_kor_m：韓国からの旅行者（男性）・正面・全身
  - enc_ind_m：インドからの旅行者（男性）・正面・全身
  - enc_ind_f：インドからの旅行者（女性）・正面・全身
  - enc_chn_m：中国からの旅行者（男性）・正面・全身
  - enc_chn_f：中国からの旅行者（女性）・正面・全身
  - enc_jpn_m：日本からの旅行者（男性）・正面・全身
  - enc_tur_m：トルコからの旅行者（男性）・正面・全身
  - enc_tur_f：トルコからの旅行者（女性）・正面・全身
  - enc_vnm_m：ベトナムからの旅行者（男性）・正面・全身
  - enc_vnm_f：ベトナムからの旅行者（女性）・正面・全身
  - enc_gbr_m：イギリスからの旅行者（男性）・正面・全身
  - enc_gbr_f：イギリスからの旅行者（女性）・正面・全身
  - enc_twn_f：台湾からの旅行者（女性）・正面・全身
  - enc_phl_m：フィリピンからの旅行者（男性）・正面・全身
  - enc_phl_f：フィリピンからの旅行者（女性）・正面・全身
  - enc_idn_m：インドネシアからの旅行者（男性）・正面・全身
  - enc_idn_f：インドネシアからの旅行者（女性）・正面・全身
  - enc_tha_m：タイからの旅行者（男性）・正面・全身
  - enc_tha_f：タイからの旅行者（女性）・正面・全身
  - enc_aus_m：オーストラリアからの旅行者（男性）・正面・全身
  - enc_aus_f：オーストラリアからの旅行者（女性）・正面・全身
- 単語カードの絵：225枚（仮の絵文字のまま）。

## 7. 確かめたこと
- 恒常テスト `tour-src/tests/test_enc1220.py`（ブラウザ不要・生成ページを node で動かす `enc1220_harness.js`）：全14ページで部品が入る・全話題×3つの答えで場面が組み立つ・話せないと何も聞いてこない・少し/話せるで文が変わる・怪しい人は締めなしで終わる・友達14人の場面・国ごとの振り分け（1国でカール1回・2〜4回目・3回目が最多・4回まで）・レッスンが3回で15語ちがう。
- `test_words15.py`・`test_task242.py` を15語と THEME に合わせて更新。
- 既知の失敗（CIで前から落ちている）`test_carl167`・`test_carl168`・`test_familiar183`・`test_stay210` は、点検モードと ?ev=off では今までどおりの動きなので、目安の値は変わらない。

## 8. 未対応・判断が要ること
- 多言語の声（韓国・日本・中国・台湾）が実機で鳴るか（Azureの無料枠・地域）。鳴らないなら近い英語の声に替える。
- トルコ・ベトナム・インドネシア・タイ・台湾は、Azureにその国の英語の声がない。いまは近い英語の声で代用。
- 知らない人の絵（21人）と単語カードの絵（225枚）。
- 雑談の中継（kanpe-speech-relay）は変えていない（この作業は決まった台詞だけで、中継を使わない）。

## 9. CI（GitHub Actions）
- 1回目（作業の枝 4f90e45）：新しい失敗6本。test_voice253・test_azure127（多言語の声が声の表にない）→ docs/voice-assignment.md に知らない人の声を記し、テストに「知らない人の多言語の声だけ」の例外。test_feed193（セーブのカールの番がランダムに書かれる）→ 国に入って最初の出来事のときに作る。test_doha023・test_carlcrystal（長い流れ・カールのテストが知らない人に当たる）→ ?enc=off と「次の移動で出す」(arm)。test_size237 は main でも落ちていて、main の c119aa9 で直った。
- 2回目（ab1df52、run 50648371975）：全16分割とワークフローの点検が成功（新しい失敗0）。同じコミットを main へ入れた。
