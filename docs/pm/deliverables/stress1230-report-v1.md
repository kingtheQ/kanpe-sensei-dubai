# カンペの大小(強弱)をゲーム全体でそろえた報告 v1(2026-12-30)

キング(2026-12-30)「機能語を分類だけで全部小さくするのではなく、その文で実際に弱く読まれる語を全部小さくする」。

**採用(2026-12-30 21:27 キング)**: 「この基準で採用します。that / that's も今の決め方のままで大丈夫です。」「mainにはまだ入れないでください。キングがスマホで見てから、mainに入れる時期を決めます。」

決まりの本体は `tour-src/stress.py`(規則)と `tour-src/stress_words.py`(1文ずつ決めた文と理由)。ほかの場所に語のリストを置かない。恒常テストは `test_stress1230.py`(ブラウザ不要)と `test_stress1230_ui.py`(画面の字の大きさ)。

## 1. 分母と変わった数

- カンペの台詞 7,958・単語 48,899(1台詞 = 場面×番×選択肢・時間帯・分岐の1枠。1語 = 空白で区切ったかたまり)。
  - 最初の点検の 7,952・48,848 は、oneworld の券の時だけ出る4台詞と、水晶・声の封の2台詞を数え落としていた。
- 大小が変わった台詞 4,936(本編 4,365・知らない人と友だち 267・ドバイ編 148・グアム編 148・夢 4・窓口のメモ 4)。大きい→小さい 7,111回、小さい→大きい 799回。
- 小さい語の合計は 12,333回 → 18,645回。文の言葉・日本語・順番は1文字も変えていない。
- 対象外で変えていないもの: 宣言の文(21台詞・全部同じ大きさの決まり)、マッチョルルの合宿・口の形・リズム(全部大きい)、上の会話の箱、中央の大表示、選択肢。

## 2. 小さくする(その文で弱く読む時)

| 種類 | 語 | 大きくなる時(理由) |
|---|---|---|
| 冠詞 | the a an | なし |
| 短い前置詞 | to of for at from in on with by as into | 文の終わり・切れ目の前(What are you looking *at*? 残された前置詞は強い形)、動詞とくっついた副詞(check *in*, hold *on*, go *in* first) |
| 代名詞・持ち主 | you he she we they it me him her us them / my your his her our their its | 1語だけの返事(*You*?)、「…も」(*You* too! / Nice to meet *you*, too!)、be のあとの終わり(That is *me*.)、くらべる時(One for *me*, and one for *Lulu*.) |
| be・助動詞 | am is are was were be been / do does did / have has had / can could shall should will would must may | 文の終わり・切れ目の前(Here you *are*. / Yes, I *can*.)、動詞として使う do・have(I *have* a map. / What do we *do*?)、強める do(I still *do* the breathing!) |
| つなぐ語 | and but or if because until than / 文をつなぐ that・who | なし |
| この・その | 主語と、名詞の前の this that these those / 前の話を受ける that(I love that.) | 目の前を指す文の終わり(Like *this*?)、*this* one、方向や回を指す(*this* way / *this* time)、程度(*this* long) |
| ある | There is … の there | 場所の there(We will wait *there*.) |
| so | 「だから」の so、I think so の so | 「とても」の so(It is *so* good!) |
| one | 名詞の代わりの one(a blue one / this one) | 数の1(*one* ticket) |
| いくらか・ちょっと | 名詞の前の some / 文の途中の just | some だけで終わる時(try *some*)、文の頭の Just、just right |
| くっついた形 | I'm I'll I'd you're it's that's we're there's など | なし(くっついた形で書いてあること自体が、弱く読む印) |

## 3. いつも大きい

I / 否定(not, never, no, can't, don't, isn't …) / 疑問詞(what where when why how who which) / 固有名詞 / 数字 / 名詞・動詞・形容詞・副詞 / Let's・Here's・What's・How's(前の語が中身を運ぶ) / 2拍以上の前置詞(about, around, under …)。

1つの文の語が全部弱い種類の時(For *you*. / That is *us*!)は、終わりの語を大きくする。どの台詞にも大きい語が1つ以上ある。

## 4. 参考にした資料(確認日 2026-12-30)

- Swan "Practical English Usage" の弱い形・強い形の表(文の終わりと否定の短縮は強い形、本動詞の have は強い形): https://learnercraft.github.io/docugrammar/english-grammar/peu/peu_entries/grammar/speech-and-spoken-exchanges/pronunciation-weak-and-strong-forms
- グローニンゲン大学 American English Phonetics 7章(代名詞・助動詞・前置詞・残された前置詞): https://opentextbooks.rug.nl/americanenglishphonetics2/chapter/7-1-gradation-or-function-words/ ・ …/7-3-gradation-of-pronouns/ ・ …/7-7-the-use-of-strong-forms-of-auxiliaries/ ・ …/7-8-gradation-of-prepositions/ ・ …/7-9-miscellaneous-gradation-words/
- Wikipedia "Stress and vowel reduction in English"(just も弱い形の一覧にある): https://en.wikipedia.org/wiki/Stress_and_vowel_reduction_in_English
- 句動詞の副詞は強く読む(Pronuncian): https://pronuncian.com/podcasts/episode53

資料と少しちがう決め方をした所: 「この・あの」の that は、資料では母音は弱い形にならない。名詞の前で主役でない時は強勢が無いので小さくした(迷った文の一覧に入れた)。

## 5. 声との一致

**測ったもの**: 別の合成音声(Kokoro、英語の女声と男声)に、いまの台詞のちがう文 6,858 の全部を台詞まるごとで読ませ、語ごとの長さと強さを測った(使えたのは 8,574本・54,745語。男声は4分の1の台詞)。ゲームの声(Azure と、つながらない時のスマホの読み上げ)ではない。

- 同じ台詞の中で「小さい語」と「大きい語」を1組ずつ比べると、84.2% の組で小さい語の方が短く弱かった(72,333 / 85,914組)。1拍の長さのまん中の値は、大きい語 250ミリ秒、小さい語 125ミリ秒。
- 語が台詞の平均より強いか弱いかだけで分けた時に、表示の大小と合う語は、直す前の印で 66.3%、直した印で 73.2%。
- 小さいのに強く読まれがちな語(大きい語のまん中より強い): that's 63%・that 54%・it's 36%・there 35%・could 35%・them 30%・this 28%。小さい語の全体では 11.0%。
- 大きいのに弱く読まれがちな語(小さい語のまん中より弱い): isn't 79%(文の終わりの isn't it? など)・see 57%・little 40%・I 37%・where 37%・many 36%。大きい語の全体では 13.2%。I は、合成音声では3回に1回ほど弱い。
- 文ごとの一覧: `/mnt/project-files/kanpe-stress1230/声と表示の食い違い-合成音声での測定.csv`(6,458語)。

**見て分かったこと**: 表示の大小は、画面だけのもの。声・発音判定・字幕・手紙は `cueText()` で印を外した文を使うので、読み上げの文も判定も変わっていない。声の側には大小を伝えていないので、声がその語を弱く読むかは声まかせ。グアム編の「長押しで読む」だけは、大きい語でコッと音と振動が鳴る作りなので、鳴る所が新しい大小に合わせて変わった。

**確かめられなかったこと**: ゲームで実際に鳴る声(Azure・スマホの読み上げ)では測っていない。中継の実呼び出しは0回。耳で聞いた確認もしていない。本物の声で確かめるなら、ずれの多い語(that / that's / there / could / I / see)を中心に30文・30回の呼び出しで足りる見込み。

## 6. 広げる時の影響(今回は広げていない)

- 上の会話の箱(相手の台詞): 印のデータが無い。`stress.mark()` を相手の台詞にも通せば作れるが、決まりはキングの台詞で読んで確かめたものなので、相手の台詞は別に読み直しが要る。大きい字が入ると行が増え、下のカンペがさらに縮む(ロンドンのパブの例: 上が6行の時、カンペの大きい語は21px・小さい語は16pxまで縮み、差が見えにくい)。
- 中央の大表示(合宿・口の形・リズム・宣言): 1語や短いまとまりを大きく見せる場所で、全部大きいのが決まり。宣言は枠いっぱいに出す決まり(docs/rules.md)とぶつかる。
- 選択肢: 本編は文字だけを出していて、印は使っていない。技術的には出せる。小さい字のボタンになるので、押しやすさの見直しが要る。グアム編の声を出さないモードだけは前から太字で大小を見せていて、直す前の見た目を `cue0` に残した。

## 7. 「主役だけ速く言う」遊びに使えるか(今回は作っていない)

使える。画面の語には大きい語の印(`parseCue` の `s`、`.w.s`)が1語ずつ付いていて、主役の語だけを順番に取り出せる。全台詞に主役が1つ以上ある。その時に決めること: 全部が大きい短い文(*Thank* だけ、*Yes*, *please*. など)をどう出すか、I'll や it's のように小さい形の中の I をどう扱うか、発音判定は今は文の全部の語を見るので主役だけで合格にする別の採点が要ること。

## 8. テストと写真

- 新しいテスト: `test_stress1230.py`(14項目・全ページの印を決まりと1つずつ比べる)、`test_stress1230_ui.py`(24項目・390×780の画面で語ごとの字の大きさを測る。10都市とグアム編・ドバイ編)。
- 期待値の印を新しくしたテスト: `test_morning1214.py`。印を外して文だけを比べる形にしたテスト: `test_audit10_1226.py`・`test_char_rollout.py`(文が1文字も変わっていないかの見方は同じ。印は test_stress1230.py が見る)。
- 写真(390×780・直す前と後): `/mnt/project-files/kanpe-stress1230/写真/`。
- 前からある作り: 上の台詞が5行以上の場面は、カンペの箱が低くなり字が縮むので、大小の差が小さく見える(ロンドンのパブ、フランクフルトのホテルの受付)。今回は変えていない。
- 前の印で残っている「言えなかった文」の記録と、新しい印の同じ文が2つ並ばないよう、記録の比べ方を「印を外した文」に変えた(`noteWeak`)。
- 枝の CI(run 52740467605・58264f1): 16分割が全部緑。359本のうち 合格 245・新しい失敗 0・既知の失敗 114(うち時間切れ 5)。既知の失敗の一覧にある 118本のうち 4本は今回合格した(一覧は変えていない)。
