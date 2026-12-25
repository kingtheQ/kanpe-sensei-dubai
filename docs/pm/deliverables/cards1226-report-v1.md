# ルルのポケットの「集めたカード」 報告書 v1(試作・キングの判定待ち)

2026-12-26。依頼: キング 2026-12-26 1:24「集めた単語カードを、ルルのポケットからあとで見られるようにしてください」。

## いまの状態
- main入り: **まだ**(キングの判定のあと)。枝 `pocketcards1226`。
- CI 全16分割: **まだ回していない**(判定のあと、最新のmainを取り込んで回す)。このカードだけの確認(本物のブラウザ・390x844・指の操作)は通った。
- 実機(Android): **未確認**(めくり心地・マイク・声の聞こえ方)。

## 作ったもの
| 依頼 | 作り |
|---|---|
| 集めたカードだけ | 英会話カフェのレッスンの記録 `kanpe-les1223-v1` を読むだけ。1回でも出た語だけ並ぶ。記録には何も書かない |
| 大きく | 390px で カード 334x574・絵 288px・英単語 46px・発音記号 30px・ポイント 17px |
| マル秘ポイント | カードの下。1語に1つ。ポイントが指す文字を、つづりと発音記号の両方で黄色くする |
| タップで発音 | 選んでいる先生の声(まだ選んでいない人はルル)。見えているカードと両どなりの声を先に作る |
| スワイプ | 指についてくる横スクロール。1回で1枚。次のカードの端が右に少し見える |
| 言えたら光る | 金色に光り、開いているあいだ金の枠が残る(閉じると消える。保存しない)。違って聞こえたら、聞こえた文字を青で見せて、先生がもう一度言う。ブザー・点数なし |
| 数 | 「3 / 17まい」。2都市以上なら「ぜんぶ・ナイロビ・ドーハ」の札に集めた数 |
| ポケット3か所 | 地図のポケット・きっかけ帳のポケット・水晶のポケットの全部に「集めたカード」 |

## ドーハを選んだ理由
15語でいちばん少なく、全部読んで判定できる。そのうえで、口の形・舌の位置・強く言う所・弱く言う所・読まない文字・余計な母音、の種類が全部入る。

## マル秘ポイント 15語と、根拠
| 語 | 発音記号 | ポイント | 根拠 |
|---|---|---|---|
| clothes | kloʊðz | th はがんばらない。舌先をかすめるだけで、すぐ z の音へ。 | 1(th を落として close と同じに言う方がアメリカ英語らしい) |
| tooth | tuːθ | 最後は、舌先を上下の歯で軽くはさんで、息だけを出す。声は出さない。 | 2 |
| maze | meɪz | 最後の z は、のどをふるわせて にごらせる。その前の a は、ゆったり長めに。 | 3(にごる音の前の母音は長い) |
| dunes | duːnz | 唇を小さく丸めて、前に出す。丸めたまま、長くのばす。 | 4 |
| lizard | ˈlɪzɚd | 舌先を、上の前歯のすぐ後ろの歯ぐきに つけてから声を出す。ラ行のように はじかない。 | 5 |
| scorpion | ˈskɔːrpiən | 強く言うのは、最初の scor だけ。後ろは力をぬいて、短くつなげる。 | 6・7 |
| pomegranate | ˈpɑːməˌɡrænət | 最後の ate は「エイト」と読まない。口をほとんど動かさず、弱く短く。 | 7・8 |
| beard | bɪrd | 「ア」を入れない。短い「イ」から、そのまま舌を奥へ引いて r にする。 | 9 |
| mustache | ˈmʌstæʃ | この a は、口を大きくあけて、「ア」と「エ」のあいだの音。 | 10 |
| grouper | ˈɡruːpɚ | g と r のあいだに「ウ」を入れない。g のときから、もう唇を丸めておく。 | 11・12 |
| thermometer | θɚˈmɑːmətɚ | 強く言うのは、まん中の mo だけ。口をたてに大きくあける。ほかは弱く。 | 7(強勢は cmudict) |
| hourglass | ˈaʊɚˌɡlæs | h は読まない。our(わたしたちの)と同じ音ではじめる。 | 13 |
| dromedary | ˈdrɑːməˌdɛriː | dr は2つで1つの音。唇を丸めて、「ヂュ」に近い音ではじめる。 | 14・15 |
| fort | fɔːrt | 上の前歯を下唇に軽くあてて、すきまから息を出す。唇は かまない。 | 16 |
| birdcage | ˈbɚdˌkeɪdʒ | 口はあまりあけない。舌を奥へ引いて、舌先は どこにもつけない。 | 9・17 |

全部の語で、強勢と音の並びを CMU 発音辞書(cmudict)とも照らした。

### 参考にしたURL(2026-12-26 に開いて読んだ)
1. https://pronuncian.com/podcasts/episode198
2. https://eikaiwa.weblio.jp/column/speaking-advice/th-pronunciation-tips
3. https://jalt-publications.org/archive/proceedings/2001/512.pdf
4. https://eikaiwa.weblio.jp/column/study/pronunciation/english-pronunciation-u
5. https://eikaiwa.weblio.jp/column/study/pronunciation/english-pronunciation-l
6. https://www.merriam-webster.com/dictionary/Scorpion
7. https://www.tohoku-gakuin.ac.jp/research/journal/bk2013/pdf/no02_07.pdf
8. https://www.merriam-webster.com/dictionary/pomegranate
9. https://opentextbooks.rug.nl/americanenglishphonetics2/chapter/6-5-r-colored-vowels/
10. https://rachelsenglish.com/the-aa-vowel/ ・ https://eikaiwa.weblio.jp/column/study/pronunciation/english-pronunciation-ae
11. https://www.jstage.jst.go.jp/article/ast/31/5/31_5_320/_article (日本語話者は子音と子音のあいだに母音を入れやすい)
12. https://rachelsenglish.com/r-consonant/ ・ https://eikaiwa.weblio.jp/column/speaking-advice/pronunciation-r-and-l
13. https://jakubmarian.com/list-of-words-with-a-silent-h-in-english/
14. https://rachelsenglish.com/tr-souding-like-chr-dr-like-jr-str-like-sdr/
15. https://opentextbooks.rug.nl/americanenglishphonetics2/chapter/11-4-3-post-alveolar-affricates-trdr/
16. https://eikaiwa.weblio.jp/column/study/pronunciation/english-pronunciation-f
17. https://rachelsenglish.com/english-pronounce-ur-vowel/

## 見つけて直したこと
- pomegranate の発音記号は、いちばん強い所が gran になっていた。Merriam-Webster は最初の pom がいちばん強い(ˈpä-mə-ˌgra-nət)。`word_ipa_data.py` を ˈpɑːməˌɡrænət に直した(レッスンのカードにも効く)。

## 数字(GitHub の本物のブラウザ。実機ではない)
| 測ったもの | 結果 |
|---|---|
| カードの大きさ 390x844 | 334x574(幅は画面の86%)、絵 288 |
| 360x640 / 412x915 | 304x432・絵 160 / 356x612・絵 320 |
| 15枚の中身のはみ出し・重なり(3つの画面) | 0 |
| スワイプ: 指を離してから止まるまで | 0.16秒 |
| スワイプ中の1コマ | 16.7ミリ秒(1秒60コマ。遅い方5%でも同じ) |
| 強く払ったとき | 進むのは1枚だけ |
| タップから声が鳴りはじめるまで(声の用意ずみ。用意は1語0.5秒かかる設定で測った) | 19ミリ秒 |

- 声の用意がまだのとき(開いてすぐのタップ)は、Azure で声を作る時間がそのまま待ちになる。この時間は実機で未確認。4.5秒で始まらなければ、今までどおり端末の読み上げに切りかわる。

## 声と送り先
- 聞き取りは、ふだんの発音と同じブラウザの音声認識(Chrome は Google)。同意の画面 v4 に書いてある送り先のまま。新しい送り先・録音・新しい保存はない。
- 先生の声は、カードの英単語の文字だけを、今までどおり Microsoft へ送って作る。
- 「こえを ださない モード」では「いってみる」ボタンを出さず、聞き取りを作らない(テスト E)。
- 判定は、ふだんの会話と同じ `analyze`。1語だけなので、同じ音の別のつづり(clothes と close、maze と maize)と、認識の5番目までの候補も「言えた」にする。

## 知っておくこと
- 発音記号とマル秘ポイントはアメリカ英語。イギリスなどの先生(Sonia など)を選ぶと、mustache・fort のように声の方が少し違う語がある。
- 非公開の試作ページの声は仮(Kokoro v1.0・Apache-2.0)。ゲームでは選んでいる先生の声。

## セキュリティ・公開物の点検
- 公開リポジトリに足したのは、画面の部品・ポイントの文・テストだけ。メールアドレス・通知先・鍵・個人名なし。
- OWASP Top 10 の見方で、この変更に関係するもの: 差しこみ(A03)=単語・聞こえた文字は全部 textContent で入れ、HTML として読まない(innerHTML は固定のスピーカーの絵だけ)。端末の記録がこわれていても、知らない都市・語は無視する。アクセス制御(A01)・認証(A07)・外への要求(A10)=新しい通信も権限もない。部品(A06)=新しい外の部品なし。
- お金・健康・診断と誤解される表現なし。絵は確認ずみの単語カードの絵をそのまま使った。

## 恒常テスト
`tour-src/tests/test_cards1226.py`(A データ・B 並びとスワイプ・C 声・D 光る・E 声なしモードと記録を変えない・F 画面の大きさ)
