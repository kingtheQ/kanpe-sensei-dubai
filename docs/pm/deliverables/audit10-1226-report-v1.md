# 会話の監査 1〜10位の直し 報告（2026-12-26）

**結論：1〜10位を全部直しました。直したのは189場面（全1140場面のうち）で、場面の数・順番・開き方・記録は前と同じです。** 11位（ローマのピアノバー `rom_ev_merchant`）は一字も変えていません。
場面ごとの前と後は `audit10-1226-table-v1.md`（変わった792行を全部並べた表）。

依頼：キング 2026-12-26 8:05「1〜10位は監査の直し例どおりでよいです」「場面数・順番・解放条件・記録は変えないでください」「英語は初心者が意味を取れる崩し方にしてください」

## 直した数と例

| 位 | 内容 | 場面 | 前 | 後 |
|---|---|---|---|---|
| 1 | 街角の雑談が前の返事とつながらない | 42（2位と同じ場面） | （ナイロビ「どのくらいかかる？」のあと）Back again! Where are you going today? | One hour, sometimes two! And you, where are you going today? |
| 2 | 聞きっぱなしで次の質問へ移る | 42 | （キングの「娘はキリンとゾウが好き」のあと）Are you taking the matatu? | Take a photo for her, then! Are you going by matatu? |
| 3 | 日本語のままの札 | 31（札16種類） | カラクの店員 | Karak stall staff |
| 4 | その場にいない人に話している | 26（困りごと24・食事2） | （空港のチェックイン係が、地下鉄に乗っている前提で）No, this one goes downtown. | （地図を見せて聞く形に）On your map? No, that one goes downtown. |
| 5 | その国のカフェが14都市で同じ文 | 42（269文が全部ちがう） | How is it? | How's the tea? Proper cup, that.（ロンドン） |
| 6 | 友だちの返しが14人で同じ | 14（返し42文が全部ちがう） | Sure! Friends for life. | Legend. I'll make you a coffee heart.（リアム） |
| 7 | 手紙のフロントが11都市で同じ | 11 | A letter has come for you. | Post for you.（ロンドン）／Hey, you've got mail. A real letter.（ニューヨーク） |
| 8 | お金と体にかかわる決まり | 3 | （日本語なし） | この国の決まり：オーストラリアでは、食べ物は少しでも必ず申告。… |
| 9 | 前半4都市のルル | 4（1都市に1つ） | （なし） | Best friends? Nice! Hello, chapati. I'm Lulu!（ドーハ） |
| 10 | ローマの my friend（36回→14回） | 19 | Enjoy Rome, my friends!（案内所の女の人） | Enjoy Rome, signori! |

合計が189を超えるのは、同じ場面が2つの位に入るため（カラクの店と手袋は3位と9位、ジュリアは6位と10位、など）。

- 監査は1位を7場面・2位と4位を「など」「少なくとも」と書いていました。今のmainで全部数え直し、同じ型をまとめて直しました。
- 1位は、選んだきっかけごとに別の返しにしました（前は、どれを選んでも同じ文）。

## 前と同じことの確かめ（機械で比べた）

| 見たもの | 前 | 後 |
|---|---|---|
| 場面の数 | 1140 | 1140 |
| 場面の並び | — | 全部同じ順 |
| 台詞の行の数 | 10694 | 10694 |
| 番ごとの選択肢の数と種類 | — | 1140場面とも同じ |
| 開く順番の表 `play_order.json` | — | 変更なし |
| 地図の場所・記録・日の進みのコード | — | 変更なし（ページの中で変わったのは台詞・発音記号・友だちのデータ・8位の画面だけ） |
| キングの台詞 | — | 雑談の4文と、友だちの「連絡を取りあおう」だけ（下） |
| `rom_ev_merchant` | — | 一字も同じ |

### 変えたキングの台詞（相手の新しい文と合わせるため）
- アテネの雑談：Good morning! I'm from Japan. It's my first visit. → I'm from Japan. It's my first visit.（あいさつが2回になるため）
- ローマの雑談：Not yet! Maybe next time it will be usual. → Not yet! Ask me again next time.
- ロンドンの雑談：She's not mine. I'm just watching her for a friend. → No, but I look after a friend's dog sometimes.（犬を連れているのは相手なのに、キングの犬の話になっていた）
- ロンドンの雑談：I wish I had time. My job keeps me busy. → Not enough! My job keeps me busy.
- 友だち14人：Yes, please. Let us be friends! → Yes, please. Let's keep in touch!（監査の直し例）

## 8位は、形が監査の文と少しちがいます
監査は「訳の画面に1行足す」でしたが、この3場面（シドニーの検疫・ニューヨークの税関・ボンダイの旗）は会話だけの場面で、**訳の画面がもともと出ません**。
そこで、会話が終わったあとに、訳の画面と同じ見た目で1枚だけ出し、「つぎへ」か12秒で地図へもどる形にしました。英語の台詞は変えていません。

出典（どれも2026-12-26に確認）：
- オーストラリアの食べ物の申告・罰金・ビザ取り消し：[農業省](https://www.agriculture.gov.au/travelling/to-australia/studying-in-australia)（更新日の表示なし）、[国境警備隊](https://www.abf.gov.au/entering-and-leaving-australia/can-you-bring-it-in/categories/food)（2026-10-09更新）
- アメリカの食べ物の申告・没収・罰金：[税関・国境警備局](https://www.cbp.gov/travel/clearing-cbp/bringing-agricultural-products-united-states)（2024-05-01更新）
- 旗のあいだで泳ぐ：[healthdirect（オーストラリア政府の健康案内）](https://www.healthdirect.gov.au/beach-safety)（2024年11月確認の表示）
- クラゲにさわらない・ライフガードへ：[healthdirect](https://www.healthdirect.gov.au/jellyfish-stings)（2024年10月確認の表示）

## ローマの my friend を残した所
客引き（到着ホール・コロッセオの前・再訪のタクシー）、ピアノバーの商人（11位）、ジュリアの決めぜりふ「One scoop is never enough, my friend!」（手紙にも使っている合言葉）、キング自身の台詞。

## クロが決めたこと（キングが後から変えてよい）
- 9位で「おっちょこちょいは中盤から」という前の決まりを、前半4都市だけゆるめました（監査の直しに必要なため）。
- シドニーのリアムのチャットの別れの一言も、I will make you a heart. → I'll make you a coffee heart. にそろえました。
- 4位は、話し手の絵を増やさず、今そこにいる人が答えられる言い方に直しました。アテネの配車だけは運転手、ローマの美術館だけは案内の人に、今ある絵と声で替わります。**新しく要る絵はありません。**

## 直した試験
- `test_char_rollout.py`：札の比べ方だけ。日本語の札16種を英語にしたため、基準の札も同じ表で英語にして比べる（基準のファイルは変えていない。声は前と同じ）。
- `test_grow1224.py`：前半4都市のルルの一言を 0→1 に。
- 新しい恒常テスト `test_audit10_1226.py`（直しがもどらないように見張る）と、390pxの写真を撮る `test_audit10_shots.py`。

## 最後の点検
- お金：8位の3つは公式ページで確認。値段・金額は台詞に足していない。
- 健康：クラゲの1行は「さわらない・ライフガードへ」だけで、手当ての方法や診断は書いていない。
- 個人情報・鍵・声のファイル：入れていない。
- 権利：台詞はすべて書きおろし。新しい絵・音・実在の店名は足していない。
- 画面に「復習」「テスト」「測定」は出ない（恒常テストで確認）。
- 会話の相手の言葉がAIや自動処理に入る所は増えていない（全部、固定の台詞）。

## 状態（2026-12-26 11:30）
- **CI（枝）**：`audit10-1226` の 457bea20 で、全16分割が緑（[実行の記録](https://github.com/kingtheQ/kanpe-sensei-dubai/actions/runs/51877204732)）。
  - 1回目（2128d7da）は2分割が赤。1つは新しい撮影テストの待ち方（試験側の直しで緑）。もう1つは main に前からあった `test_kanpefit158` の時間切れで、この直しとは無関係。試験を2本に分けた枝 `kanpefit1226` を取り込んで緑になった（測る中身は同じ）。
- **main入り**：最新の main（5c217b7a、手紙・放送・チャット）を取り込んでページを作り直した。直した189場面・全1140場面の並びは取り込んだ後も同じ。取り込んだ版で、ブラウザの要らない試験を全部と、手紙・友だち・撮影のブラウザ試験を回し、新しい失敗は0。
- **実機（Android）**：未確認。見てほしい所は3つ：①ローマかナイロビの2回目の雑談（返事のつながり）②シドニーの検疫のあとに出る「この国の決まり」③手紙のフロントの一言。
- 390pxの写真13枚は、CIのブラウザで撮って目で確かめた（文のはみ出し・重なりなし）。
