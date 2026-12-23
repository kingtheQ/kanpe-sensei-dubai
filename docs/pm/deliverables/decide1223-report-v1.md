# 直しパックの決めごと5つを台本に入れる 報告 v1（2026-12-23）

キング 2026-12-23「おすすめどおりで進める」(本番テスト直しパック報告 `fix1221-pack-report-v1.md` の「キングに決めてほしいこと」5件。推し案・現行の形を採る)。
作業の枝: work/decide5-1223(最新 main の上)。差しかえは、下の「入れた場所」を書きかえて `python3 tour-src/build.py` をやり直すだけ。

## 1 水晶の日本語の録音の文
- 入れた場所: `tour-src/window_data.py` の `CRYS_JP_TEXT`(4行・画面に1行ずつ)・`CRYS_LU`(ルルの合いの手)。`None` に戻すと宣言Aの日本語5文に戻る。
  - 「知ってますか。」「英語では、同じ言葉でも、強く読む場所で意味が変わります。」「前に力を入れると『記録』、後ろに力を入れると『記録する』。」「強さの場所を聞くと、意味が見えてきますね。」
  - ルル「誰かに教えてあげるみたいに、ゆっくり読んでね。（声はこのスマホの中だけに記録されます）」
  - 中身の確認: record の名詞は前(ˈre-kərd)、動詞は後ろ(ri-ˈkȯrd)を強く読む(Merriam-Webster「record」 https://www.merriam-webster.com/dictionary/record )。
- 変えていない: 水晶の場面は日本語の録音だけ(英語のビフォーは誓いの声 DREC)。日本語を声に出すのは最初の1回(読み直しは作り直しを頼んだときだけ)。作り直しは3こまで(NMAX=3)・3こめは「最後の1こ」と伝える。
- いっしょに直した所: 作り直しの説明が「日本語の5文を…読み直してね」のままだと4行と合わないので、確定の文が入っているときは「日本語の文」と言う(`tour-src/crystal.js` の REMK のすぐ下。差しかえ口が None なら今までどおり)。録音のルールの文は前から「上の文を読んでね」に切りかわる作り。

## 2 各国の豆知識14件
- 入れた場所: `tour-src/conv_data.py` の `DREAM_TIP1221`(キーは空港のコード)。1件 = 賢者の英語＋日本語の字幕、そのあとキングの「I see.(なるほど。)」1往復(最初の夢と同じ形。賢者だけの夢は場面が空になって止まるため)。国ごとに書きかえ・消すだけで差しかえられる。オークランドは候補が無いので出ない。
- 出し方(前からの作り・変えていない): 1つの国で1回、その国で見る賢者の夢の最初に。最初の夢(229)の夜と水晶の夢の夜には出さない(聞いた記録もつけず、次の夢へ残る)。

| 国 | 入れた文(賢者の英語) | 確かめた出典 | 直した所 |
|---|---|---|---|
| ナイロビ NBO | In Swahili, "safari" means "journey". English took this word from East Africa. | Merriam-Webster「safari」(Swahili, journey, from Arabic safarī) https://merriam-webster.com/dictionary/safari | なし |
| ドーハ DOH | "Coffee" and "sugar" came into English through Arabic. In Arabic, they were "qahwa" and "sukkar". | Etymonline「sugar」(Sanskrit→Persian→Arabic sukkar→…) https://www.etymonline.com/word/sugar ・「coffee」(Dutch koffie←Turkish kahveh←Arabic qahwah) https://www.etymonline.com/it/word/coffee | 候補「first came from Arabic(もとはアラビア語)」は sugar の大もとがサンスクリット語なので、「アラビア語を通って英語に入った」に直した。字幕も同じ |
| ロヴァニエミ RVN | "Sauna" is a Finnish word. Many English speakers say "SAW-na", but in Finland it sounds like "SOW-na". | Merriam-Webster「sauna」(ˈsȯ-nə が先) https://merriam-webster.com/medical/sauna ・Finlandia Foundation「How do you say sauna?」 https://finlandiafoundation.org/?p=12347 | なし |
| アテネ ATH | "Telephone" is made of two Greek words. "Tele" means far, and "phone" means sound. | Etymonline「tele-」(far off)・「phone」(phōnē sound, voice) https://www.etymonline.com/word/tele- https://www.etymonline.com/word/phone | 古代のギリシャ語の1語ではないので「is two Greek words」を「is made of two Greek words(2つからできた)」に |
| ローマ FCO | "Piano" is an Italian word. In English, say the middle part strongly: pi-A-no. | Merriam-Webster「piano」(pē-ˈa-nō、Italian, short for pianoforte) https://www.merriam-webster.com/dictionary/piano | なし |
| チューリッヒ ZRH | "Muesli" comes from Swiss German. A Swiss doctor created it over a hundred years ago. | Merriam-Webster「muesli」(Swiss German Müesli) https://merriam-webster.com/dictionary/muesli ・スイス国立図書館(チューリッヒの医師 Bircher-Benner、1900年ごろ) https://www.nb.admin.ch/snl/en/home/recherche/r-monat/birchermueesli.html | 「long ago(昔)」を「over a hundred years ago(百年以上前)」に |
| フランクフルト FRA | "Kindergarten" is a German word. It means "a garden for children". | Merriam-Webster「kindergarten」(German, Kinder＋Garten) https://merriam-webster.com/dictionary/kindergarten | なし |
| ロンドン LON | In London, people say "lift" and "flat". In New York, they say "elevator" and "apartment". | Merriam-Webster「lift」(chiefly British: elevator)・「flat」(chiefly British: an apartment on one floor) https://www.merriam-webster.com/dictionary/lift https://www.merriam-webster.com/dictionary/flat | なし |
| リスボン LIS | "Marmalade" comes from the Portuguese "marmelada", a sweet made from quince. | Merriam-Webster「marmalade」(Portuguese marmelada quince jelly, marmelo quince) https://merriam-webster.com/dictionary/marmalade | なし |
| ニューヨーク JFK | In American English, the "t" in "water" often sounds like a soft "d": "wah-der". | Wikipedia「Flapping」(北アメリカ英語で母音のあいだの t が弾音になり d に近く聞こえる) https://en.wikipedia.org/wiki/Flapping | なし |
| ホノルル HNL | The Hawaiian alphabet has only thirteen letters. "Aloha" uses four of them. | Wikipedia「Hawaiian alphabet」(13文字: 母音5・子音8、ʻokina を含む) https://en.wikipedia.org/wiki/Hawaiian_alphabet | なし(aloha は a・l・o・h の4文字) |
| シドニー SYD | Australians love short words. "Afternoon" becomes "arvo", and "breakfast" becomes "brekkie". | ANU Australian National Dictionary Centre「arvo」 https://history.cass.anu.edu.au/centres/andc/australian-words-a ・Wikipedia「Diminutive in Australian English」(brekkie) https://en.wikipedia.org/wiki/Diminutive_in_Australian_English | なし |
| シンガポール SIN | In Singapore, people often add "lah" at the end: "Okay lah!" It can make the words sound softer. | Languages 7(3):203(2022)「Colloquial Singapore English lah」(lah can also serve to soften…・強める使い方もある) https://mdpi.com/2226-471X/7/3/203 | いつもやわらかくなるわけではないので「It makes the words softer」を「It can make the words sound softer(やわらかく聞こえることがある)」に |
| バンコク BKK | Thai has five tones that change the meaning of a word. English uses tone to show feelings instead. | EBSCO Research Starters「Thai language」(five tones, pitch affects meaning) https://www.ebsco.com/research-starters/language-and-linguistics/thai-language ・Northern Illinois Univ. SEAsite https://seasite.niu.edu/thai/tones/default.htm | なし |

日本語の字幕は `conv_data.py` にそのまま。直した5件(ドーハ・アテネ・チューリッヒ・シンガポール、ドーハの字幕)以外は報告の候補の文のまま。事実が確かめられず空にした国はない。

## 3 羽田→ナイロビの DAY 1→2
- 現行の例外(同じ日でも旅の表どおり DAY 1→2・機内泊の扱い)のまま。コードは触っていない(`tour-src/trip.js`)。oneworld 券の DAY の進み方は触っていない。
- 恒常テスト: `test_day1221.py` の A2 が守る。新しい `test_decide1223.py` からも A2 を回して確かめる。

## 4 水晶の場面の文言3つ
- 現行のまま確定: ルル「水晶に、キングの声をあずけるんだって。日本語で1回読むよ。」・見出し「水晶にあずける声(日本語)」・ボタン「これで決まり ▶」(`tour-src/crystal.js`)。恒常テストで3つとも見張る。

## 5 鉄道区間の見せ方
- 線路が伸びるだけの現行で確定(ローマ→チューリッヒ→フランクフルト→ロンドン・`tour-src/pocketmap.js` の RAIL)。電車の絵は描いていない。
- 差しかえ口の確認: いまは鉄道の区間で絵を受ける口が無い(`if(how==='plane'&&opt.icon)` で飛行機だけ)。絵が来たら直す所2か所を `art-fix-list-v1.md` の fix1221-a に書いた(依頼リストに残してある)。

## 恒常テスト
- `tour-src/tests/test_decide1223.py`(ブラウザ不要・40項目): 1 確定の文と合いの手・生成ページ・CRYS.JP が4行・作り直し3こ／2 14の国・形・ナイロビ・ドーハ・シンガポールのページを node で動かし、ふつうの夢の最初に出る・1国1回・最初の夢と水晶の夜は出ない／3 test_day1221 の A2／4 文言3つ／5 鉄道3区間と飛行機の絵の出し分け／画面の文に「復習」「テスト」「測定」なし。道具は `decide1223_harness.js`(boot は crystal1221_harness.js から読む)。
- `tour-src/tests/test_decide1223_shots.py`(実ブラウザ): 水晶の録音の場面に4行と合いの手が出る・ドーハの夢の最初に豆知識が出る・チューリッヒ→フランクフルト／フランクフルト→ロンドンの途中で飛行機の絵が出ない。390px幅の画面を `ci-results/decide1223-shots/` に写す(CI の成果物 ci-results-<分割>)。
- 今までのテストを確定の文に合わせた: test_crystal1221(表が空・差しかえ口が None の確認を、確定の中身の確認に)・test_crystal(紙の行数)・test_crystal_decl_ui・test_crystal_decl_fit・test_crystal_remake1222(5文→確定の行数・ルルの文)。

## 人物登録・必須進行・言葉
- 人物の登録・絵は足していない・消していない。必須進行は延ばしていない(豆知識は国ごとに1回の夢の中で賢者1文＋あいづち1つ。水晶の録音は5文→4行で短くなった)。
- 画面に「復習」「テスト」「測定」の言葉は足していない(恒常テストで見張る)。
- 触ったファイル: window_data.py・conv_data.py・crystal.js(作り直しの説明の言いかえ1か所)・テスト・この報告・art-fix-list・DECISIONS.md・生成ページ。各都市の *_data.py・cafe242_data.py・再訪・出来事・手紙のデータは触っていない。

## CI
- 作業の枝 ad65259(main dba1faf を取り込んだ版)で全16分割＋点検＋まとめが緑(GitHub Actions の実行 51257631473。新しい失敗0)。新しい画面のテスト test_decide1223_shots も通った。
- そのあと main に入った歩き登場・ドーハの相づちの直し(34b809f)を取り込み、ページを作り直した(作り直したページは取り込んだ版と同じ)。手元で test_decide1223(40項目)・test_crystal・test_crystal1221・test_crystal_decl_ui・test_day1221・test_task229・test_declaration_jp・test_ci_workflow が通った。main に入れたあとの CI は main の実行で確かめる。
- スクリーンショット(390px幅)は CI の成果物 ci-results-<分割> の decide1223-shots/(1-crystal-record.png・2-tip-dream-doha.png・3-rail-zurich-frankfurt-mid.png)。この作業環境からは成果物を取り出せず、ブラウザも入れられないため、クロードは画像そのものは見ていない(テストの判定だけ)。
