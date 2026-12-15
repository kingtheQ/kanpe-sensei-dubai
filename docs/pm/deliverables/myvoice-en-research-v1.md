# 自分の声で英語：調査と最小試作（v1）

- 依頼（キング 2026-12-15）：「日本語で話す → 日本語音声認識 → 英語に翻訳 → 自分の声（事前に録った日本語の声）でネイティブ英語として読み上げる」をスマホ内だけ（外部通信なし）で動かす軽量システム。できる／できない／条件つきを先に。試作は本編（tour/、tour-src/）を変えず別フォルダに、日本語テキスト入力→英語→自分の声。音声認識は後回し。恒常テストも。
- 確認日：この報告の数字・ライセンスは、下の「参考にしたもの」のページを **2026-12-15** に確認したもの（ページ側の更新日が分かるものは併記）。
- 実測について：この作業場所にはブラウザ（Chromium）がなく、モデルのファイル置き場（huggingface.co・cdn.jsdelivr.net）にもつながらない。**翻訳・声・音声認識のどれも、この作業では動かして測っていない。** スマホでの速さ・メモリはすべて未確認。数字は各ページの公表値と、ファイルの大きさから足し算したもの。

## 結論（先に）

| 部品 | 判定 | ひとこと |
|---|---|---|
| 日本語の音声認識（Haas-ja） | **条件つき** | ネイティブの Android アプリならできる（公式の LiteRT 版に Galaxy S26 の CPU で実時間の46倍の公表値）。**Android の Chrome（Web）では未確認**：ブラウザで動かした公表例が見つからない。 |
| 　〃 三値版 166.5MiB | **Chrome ではできない（このままでは）** | 見つかった（StudioYebisu-ship-it/Haas-ja-v1.0-Ternary、Apache-2.0）。ただし PyTorch 専用の独自形式で、読みこむと展開されてメモリは 1.16GiB（BF16）〜2.3GiB（FP32）。小さいのは「ダウンロードの大きさ」だけ。スマホのブラウザで動かす道具がない。 |
| 日→英の翻訳（端末内） | **できる見込み（条件つき）** | 第一候補 Opus-MT ja→en（Apache-2.0、約109MB、Transformers.js で動く）。Mozilla（Firefox の翻訳）ja→en は約55MB・MPL-2.0 で小さいが、ブラウザ用の動かし方が古く未確認。Chrome 内蔵の翻訳は公式に「Android は Chrome 161 から対応端末で」。速さ・訳の良さはスマホで未確認。 |
| 自分の声の英語（Pocket TTS） | **できる（水晶で試作済み）、ただし速さに限界** | 約146MB。速さを指定する設定がなく、話す速さは手本の録音の話しぶりに引っぱられる（早口の原因、「有力」）。対策は「ゆっくり録る」と「速すぎるときだけ再生を遅くする」。 |
| 全部まとめて Android Chrome で | **条件つき（音声認識が最大の不明点）** | 文字→英語→声だけなら約160〜300MB。音声認識まで入れると約540〜760MB。メモリと速さは実機で測るまで分からない。 |
| 無料・広告なし・将来の売却 | **問題なし（候補を選べば）** | 使う部品は Apache-2.0・MIT・CC BY 4.0・MPL-2.0。クレジット表示が必要。**NLLB（商用不可）と LFM2（売上1,000万ドル超の会社は不可）は使わない。** 声の「本人の同意」の決まりは守る必要がある。 |

- 遅延（話してから英語の声が出るまで）：**実測なし。** 公表値をそのまま足すとパソコンでは1〜2秒台の計算になるが、スマホのブラウザ（1スレッド）では何倍にもなりうる。試作の画面に段ごとの時間を出すようにしたので、実機で1回押せば数字が出る。
- 試作：`lab/myvoice-en/`（本編は変更なし）。恒常テスト `test_myvoice.mjs` **26/26 OK**。ブラウザでのテストは環境がなく未実行。

## 1. 部品ごとの候補（容量・速さ・ライセンス）

### 1-1 日本語の音声認識（Haas-ja-v1.0 とその変換版）

元のモデル：third-intelligence/Haas-ja-v1.0（Apache-2.0、6.158億パラメータ、Parakeet-TDT 系）。公式の動かし方は Linux + NVIDIA GPU。

| 版 | 大きさ | 動かし方 | 公表の速さ | 公表の精度 | Android Chrome |
|---|---|---|---|---|---|
| Ternary（StudioYebisu-ship-it） | 166.54MiB（174,627,045 バイト） | PyTorch＋同梱スクリプト（独自形式） | Ryzen 9 7950X3D 8スレッドで 11.10秒の音声を 304.7ms（実時間の36.4倍） | FLEURS CER 5.69%（CPU BF16） | **不可**（ブラウザ用の道具なし、展開後メモリ 1.16〜2.3GiB） |
| LiteRT（litert-community） | CPU 経路で合計約1.94GB | LiteRT（Android ネイティブ） | Galaxy S26 CPU 8スレッドで実時間の46倍、NPU 184倍 | CER 3.70（厳しめの基準） | ブラウザ版なし。**ネイティブアプリなら可** |
| ONNX quantized（oboroge0） | encoder 432MB + decoder 15MB + joiner 12MB ≒ 459MB | sherpa-onnx | M1 Pro 4スレッドで RTF 約0.04、ピークメモリ約0.80GB（12秒の音声） | ― | 未確認 |
| OneCompression ONNX int4（kizuna-intelligence） | 380.31MB | ONNX Runtime（MatMulNBits） | i7-12700F で RTFx 30.15 | CER 3.85% | 未確認（ブラウザ版の ONNX Runtime がこの計算に対応するか未確認） |
| sherpa-onnx int8（csukuangfj） | ページに大きさの記載なし | sherpa-onnx | 記載なし | FLEURS CER 4.78 | 未確認（sherpa-onnx のブラウザ版でこのモデルを動かした記載なし） |
| GGUF Q4_K（sakasegawa） | 351,901,216 バイト | speech.cpp 0.9.4 以上 | M5 でメモリ 0.46GiB | CER 6.16% | ブラウザ版の記載なし |

- 判定：**Android Chrome でスマホ内の日本語音声認識は「未確認」**。ブラウザで動かした公表例は見つからなかった。いちばん近いのは sherpa-onnx の ONNX 版（ブラウザ版の sherpa-onnx で動くかを実機で試す価値あり）。
- Chrome の「端末内の音声認識」（Web Speech API の processLocally）は、公式の出荷予告で「最初は Windows・Mac・Linux、ChromeOS はあとで」。Android は書かれていない＝未確認。ふつうの Web Speech API は音声を Google のサーバーに送るので、今回の「外部通信なし」には合わない。
- 166.5MiB の三値版について：ダウンロードは小さいが、**読みこむと元の大きさに展開される**とカードに書かれている（「compression applies to the on-disk size; weights are unpacked at load time」）。スマホで使うなら、三値のまま計算できる形（ONNX や LiteRT の専用の計算）に作り直す必要があり、その公表例は見つからない。英語の三値化調査（lab/asr-ternary/REPORT.md）と同じく「保存は小さい・動かすときは大きい」問題。

### 1-2 日→英の翻訳（スマホ内）

| 候補 | 大きさ | 動かし方 | ライセンス | 精度の公表値 | 判定 |
|---|---|---|---|---|---|
| **Opus-MT ja→en（Helsinki-NLP）→ Xenova の ONNX q8** | encoder 50,705,822 + decoder 58,001,744 = **108,707,566 バイト（約109MB）**＋文字の辞書数MB | Transformers.js 4.3.2（Apache-2.0）、ブラウザの WASM | Apache-2.0（ONNX 変換版のカードは CC BY 4.0 表示） | Tatoeba ja→en BLEU 41.7 / chr-F 0.589 | **試作に採用**。ブラウザで動く仕組みが公式にある。スマホの速さ未確認 |
| Mozilla Firefox Translations ja→en（base-memory） | model 43,977,787 + lex 9,348,172 + vocab 1,443,222 = **54,769,181 バイト（約55MB）**＋部品 wasm 5,174,294 バイト | Bergamot（@browsermt/bergamot-translator 0.4.9、2022年） | MPL-2.0 | 公表ページを読めず未確認 | **条件つき**。最小だが、2022年の部品が2025年以降の日本語モデルを読めるか未確認（この作業では動かす確認が安全チェックで止まった） |
| Chrome 内蔵の翻訳（Translator API） | Chrome が言語パックを入れる（大きさの公表なし） | `Translator.create()` | Google Chrome の機能 | 未公表 | **条件つき**。公式ページ（2026-12-02 更新）は「Android は Chrome 161 から対応端末で」、WebView は不可。別の公式ガイドは「デスクトップのみ」と書いていて食い違う。キングの Chrome で使えるかは試作の画面に出る |
| NLLB-200 distilled 600M | ― | ― | **CC BY-NC 4.0（商用不可）**、「研究用、本番向けではない」 | ― | **使わない** |
| LiquidAI LFM2-350M-ENJP-MT | ONNX q4f16 312MB ほか | Transformers.js | **LFM Open License 1.0：年間売上1,000万ドル未満の事業者だけ商用可** | ― | **使わない**（売却先が大きいと使えなくなる） |

- 精度について：Opus-MT の BLEU 41.7 は短い例文集（Tatoeba）での値で、旅行の会話の訳の良さは未確認。試作では訳を画面で直せるようにした。
- 容量の比べ：Mozilla 約55MB ＜ Opus-MT 約109MB ＜ LFM2 312MB以上。

### 1-3 自分の声で英語（Pocket TTS）

- 中身：Kyutai の Pocket TTS（1億パラメータ、CC BY 4.0）。公式：「MacBook Air M4 の CPU で実時間の約6倍」「最初の音まで約200ms」「CPU 2コアだけ使う」。ブラウザについては「WebAssembly で動く大きさだが、公式の対応はまだ」。
- リポジトリの `ptts/`（pocket-tts-js 0.1.0、MIT）で ONNX 版をブラウザで動かしている（水晶で試作済み）。読みこむ INT8 のファイルは合計 **146,243,630 バイト（約146MB）**＋ONNX Runtime Web 1.20.0 の wasm 11,241,642 バイト。
- 限界：
  - 公式の対応言語は英・仏・独・葡・伊・西・蘭。**日本語は読めない**（だから日本語の声を手本に、英語を読ませる形になる）。
  - 手本は最初の10秒だけ使う（pocket-tts-js が10秒で切る）。
  - **速さの設定がない。** 公式のページに速さ・間の設定は書かれていない（文に無音を入れて間を作ることもできない、と明記）。
- **早口の原因（有力）**：声の速さが、手本の録音の話しぶりに引っぱられる。同じ「Mimi」という音の部品（12.5Hz）を使う別の研究（VoXtream2、2026年）で「作った声の速さは手本の速さに影響され続ける」「手本と同じ話し方を続けようとする」と書かれている。Pocket TTS そのものでの測定ではないので「有力」。日本語は1秒あたりの音の数が多いので、日本語のふつうの速さが英語では早口に聞こえる、という点は「仮説」。
- 対策（試作に入れたもの）：①画面で「ゆっくり落ち着いて録る」ように案内 ②できた声が毎分165語（変えられる）より速いときだけ、音の高さを変えずに再生を遅くする（下限0.6倍、水晶と同じ）。
- 対策（まだ試していないもの、仮説）：③手本を英語の決まった文をゆっくり読んだ録音にする ④長い文を句読点で区切って短く作る。

## 2. 合計の容量と、Android Chrome で動くか

| 組み合わせ | 合計（ダウンロード） | 内訳 |
|---|---|---|
| 文字→英語→声（Chrome 内蔵の翻訳） | **約157MB**＋Chrome の言語パック | 声 146.2 + ORT 11.2 |
| 文字→英語→声（Mozilla） | **約217MB** | 声 146.2 + ORT 11.2 + 翻訳 54.8 + 部品 5.2 |
| 文字→英語→声（Opus-MT、試作の形） | **約280〜300MB** | 声 146.2 + ORT 11.2 + 翻訳 108.7 + 辞書数MB + Transformers.js が使う別の ONNX Runtime（大きさ未確認、10〜25MB と見積もり） |
| ＋音声認識（int4 380MB〜ONNX 459MB） | **約540〜760MB** | 上の行に足し算 |
| ＋音声認識（三値版が動く形になったら 174.6MB） | 約330〜475MB | 今は動く形がない |

- 試作の形では、声と翻訳がそれぞれ別の ONNX Runtime を使う（版が違う）。別アプリにするときは1つにそろえると十数MB減る。
- Android Chrome で動くか：
  - 声：水晶で試作済み（キングの Android で動かした指摘をもとに直してきた）。作る速さの実測値は記録がない＝未確認。
  - 翻訳：Transformers.js はブラウザで動く公式の仕組み。スマホでの速さとメモリは未確認。
  - 音声認識：未確認（上の 1-1）。
  - 共通の条件：GitHub Pages では「並列処理（スレッド）」に必要なヘッダーを付けられず、**WASM は1スレッドで動く**。公表値（パソコンの複数コア）よりかなり遅くなりうる。
  - メモリ：音声認識だけでパソコンで約0.8GB使う公表値がある。声・翻訳と同時に持つと、Chrome のタブが落ちる心配がある（未確認）。順番に読みこんで使い終わったら外す作りが必要。

## 3. 遅延（話してから英語の声が出るまで）

計算の形：**遅延 ≒ 音声認識（話した長さ×RTF）＋ 翻訳 ＋ 声の最初の音まで**（2回目以降。初回はモデルの読みこみと手本の準備が足される）

| 段 | 公表値（パソコン） | Android Chrome |
|---|---|---|
| 音声認識（3秒話す） | RTF 0.04 なら約0.12秒（M1 Pro 4スレッド） | 未確認 |
| 翻訳（1文） | 公表値なし | 未確認 |
| 声の最初の音 | 約0.2秒（M4、ネイティブの Python） | 未確認 |

- 試作は「声を全部作ってから、速さを合わせて鳴らす」作りなので、試作の待ち時間＝英語の声を全部作る時間。作る速さが実時間より速ければ、作りながら鳴らす形に変えて最初の音までに縮められる。
- 試作の画面に出す時間：英語にする／声のしくみの読みこみ／声の手本の準備／最初の音ができるまで／英語の声が全部できるまで／ボタンから全部できるまで／作る速さ（実時間の◯倍）／話す速さ（毎分◯語）。**キングの Android で1回押してもらえば、この表の右の列が埋まる。**

## 4. ゲームとは別アプリにする場合の構成案

**案A：Web アプリ（PWA）**（今の試作の延長。おすすめの第一歩）
- 置き場所：ゲームとは別のドメイン（例：Cloudflare Pages）。GitHub Pages の kingtheq.github.io は、キングの全リポジトリのページが同じ保存場所（オリジン）を共有するので、声のデータを分けるためにも別のドメインがよい。Cloudflare Pages ならヘッダーを付けられ、並列処理（スレッド）も使える。
- 中身：画面／音声認識の Worker／翻訳の Worker／声の Worker。モデルは Service Worker と Cache Storage に入れ、2回目からは完全にオフライン。
- モデルは自分のサイトに置き、ファイルの指紋（ハッシュ）で確かめる（外の置き場の止まり・差しかえに強くなる）。ただし 100MB を超えるファイルは GitHub に置けない（lab/asr-ternary/REPORT.md）。
- ゲームとの関係：別ドメインにすると水晶の声は読めない（アプリの中で録り直す）。同じドメインなら使い回せるが、保存場所が混ざる。

**案B：Android ネイティブアプリ**（音声認識が Chrome で遅すぎた場合）
- 音声認識：LiteRT の Haas-ja（公式の Android 版、NPU も使える）。
- 翻訳：ONNX Runtime Mobile で Opus-MT、または Bergamot のネイティブ版。
- 声：ONNX Runtime Mobile で Pocket TTS の ONNX 版。複数コアが使えるので Web より速い見込み（未確認）。
- 手間は大きい（Kotlin、Play ストアの手続き）。

順番の提案：①今の試作でキングの端末の数字を取る → ②sherpa-onnx のブラウザ版で Haas-ja が動くか試す → ③遅ければ案B。

## 5. ライセンス表示と、無料・広告なし・将来の売却

| 部品 | ライセンス | 無料・広告なし | 売却 | 必要なこと |
|---|---|---|---|---|
| Pocket TTS | CC BY 4.0 | ○ | ○ | クレジット表示。本人の同意のない声のまね・なりすましは禁止（公式の禁止事項） |
| pocket-tts-onnx（変換版） | 元の CC BY 4.0 にしたがう | ○ | ○ | 下の「注意1」 |
| pocket-tts-js | MIT | ○ | ○ | 著作権表示を残す（ptts/ に同梱済み） |
| ONNX Runtime Web | MIT | ○ | ○ | 同上 |
| Opus-MT ja→en | Apache-2.0（変換版の表示は CC BY 4.0） | ○ | ○ | クレジット表示 |
| Transformers.js | Apache-2.0 | ○ | ○ | 同上 |
| Mozilla の翻訳モデル | MPL-2.0 | ○ | ○ | 変えずに配るなら表示だけ。変えたらその部分の公開が必要 |
| Haas-ja と各変換版 | Apache-2.0（確認できた版） | ○ | ○ | 版ごとにカードを確認（未確認の版あり） |
| NLLB-200 | CC BY-NC 4.0 | × | × | 使わない |
| LFM2-ENJP-MT | 売上1,000万ドル未満だけ商用可 | ○（今は） | **×になりうる** | 使わない |

- 試作の画面に、使っている部品とライセンスの一覧を出している（`core.js` の CREDITS、恒常テストで確認）。
- 注意1：Pocket TTS の「声のまね」ができる重みは、Kyutai の置き場では条件への同意が要る（ゲート付き）。今の ptts は第三者の変換版（vlapky）から取っていて、この形の再配布が条件どおりかは未確認（水晶の報告と同じ）。事業にするなら、Kyutai の置き場でキング自身が条件を読んで同意し、自分の置き場から配る形がよい。同意はキングの判断。
- 注意2：Chrome 内蔵の翻訳は Google の機能で、いつまで・どの端末で使えるかは Google 次第。これだけに頼らない作り（試作は自動で Opus-MT に切りかわる）。
- 注意3（なりすまし）：以前、カンペ先生では「作った声は決まった宣言文だけ」と決めた（なりすまし防止）。この新しい道具は**好きな文を自分の声で言わせられる**ので、その決めごとと違う。試作では、録音はアプリの中だけ（ファイルの持ちこみなし）、できた声の保存・書き出しなし、「この声はAIで作りました」の表示、本人の声だけの注意書き、を入れた。それでも、ほかの人に話してもらって録れば他人の声も作れてしまう。別アプリとして出すなら、年齢（16さい未満の扱い）と合わせて、決めておく必要がある。
- これは法律の助言ではありません。売却の前には専門家の確認をおすすめします。

## 6. 試作（lab/myvoice-en/）

- 画面：①声の手本（水晶の日本語の声を読むだけ、またはこの試作で10秒まで録る）②日本語（200字まで）→ 翻訳のしかた（おまかせ／Chrome 内蔵／Opus-MT／翻訳しない）→「英語にする」（英語は直せる）③「自分の声で話す」と速さの上限（毎分110〜220語）、段ごとの時間、端末の情報、クレジット一覧。
- おまかせの選び方：Chrome 内蔵の翻訳が追加ダウンロードなしで使えればそれ、なければ Opus-MT、それも無理なら Chrome 内蔵（ダウンロードあり）、だめなら英語を自分で書く。
- 保存：この試作の声は端末の IndexedDB（kanpe-myvoice-v1）だけ。水晶の保存場所（kanpe-crystal-v1）は読むだけで、無いときに作ることもしない。
- ファイル：`core.js`（計算だけ）／`engines.js`（翻訳のしかた）／`pipeline.js`（流れと時間の計測）／`index.html`（画面）／`README.md`／`test_myvoice.mjs`。
- 恒常テスト `node lab/myvoice-en/test_myvoice.mjs`：**26/26 OK**。文字の掃除・速さの計算・翻訳の選び方・手本の長さ・時間の表示・クレジット、作り物の翻訳器と声での流れ（訳す→読みこむ→手本→声、2回目の使い回し、手本が変わったら作り直し、まちがいの知らせ）、静的な点検（自分で通信しない・保存や書き出しの口がない・innerHTML や eval なし・読みこむ外の場所が決まったものだけ・声のファイルや鍵がない・ページのスクリプトの文法）。
- 既存の `lab/asr-ternary/test_align.js` も OK。本編（tour/、tour-src/）は変更なし。
- ブラウザでのテスト：環境がなく未実行。

## 7. OWASP Top 10（2021）での点検

| 項目 | 結果 |
|---|---|
| A01 アクセス制御 | サーバー・アカウントなし。注意：GitHub Pages は同じドメインの全ページが保存場所を共有するので、声のデータはキングの他のページからも読める形。別アプリは別ドメインに（4章） |
| A02 暗号 | 声も文も端末の外に出ない。端末内は暗号化なしで保存（端末の鍵に任せる） |
| A03 インジェクション | 画面への表示は textContent だけ。入力は制御文字を消し、長さを制限。innerHTML・eval なし（テストで確認） |
| A04 安全でない設計 | なりすましの心配（5章 注意3）。録音はアプリ内だけ、保存・書き出しなし、AI の声の表示。残る心配はキングの判断待ち |
| A05 設定のミス | 参照元を送らない設定（no-referrer）。CSP（読みこみ先の制限）は未設定：ブラウザで試せない環境で付けるとモデルの読みこみを壊すおそれがあるため。別アプリでは付ける |
| A06 古い部品 | Transformers.js 4.3.2 と ONNX Runtime Web 1.20.0 は版を固定。1.20.0 は古めなので別アプリでは新しい版にそろえる |
| A07 認証 | なし（該当なし） |
| A08 データの正しさ | 部品とモデルを外の置き場（jsDelivr・Hugging Face）から読み、指紋の確認はしていない（水晶と同じ）。別アプリでは自分の置き場とハッシュの確認に |
| A09 記録と監視 | 記録は外に送らない（作りとしてそうしている） |
| A10 SSRF | サーバーなし（該当なし） |

- 公開リポジトリに、声のファイル・録音・鍵・個人の情報は入れていない（テストで確認）。

## 未確認（実機で見てほしい所）

1. 試作の画面の「この端末で使うもの」と「Chrome 内蔵の翻訳の状態」（キングの Chrome の版で使えるか）。
2. 「英語にする」→「自分の声で話す」を2回押したときの段ごとの時間（1回目は読みこみ込み、2回目が本当の待ち時間）。
3. 話す速さ（毎分◯語）と、遅くした再生が聞きやすいか。ゆっくり録り直すと速さが変わるか（早口の原因の確かめ）。
4. Opus-MT の訳が旅の会話で使えるか（例：「コーヒーをひとつください」「この電車は空港に行きますか」）。
5. 読みこみ中・作っている途中でタブが落ちないか（メモリ）。

## キングに決めてほしいこと

1. 好きな文を自分の声で言わせる道具にしてよいか（以前の「決まった宣言文だけ」との違い）。
2. 音声認識の進め方：まず Chrome で sherpa-onnx 版を試すか、最初から Android アプリ（案B）にするか。
3. Pocket TTS の置き場：Kyutai の置き場の条件にキング自身が同意して、自分の置き場から配る形にするか。

## 参考にしたもの（確認日 2026-12-15）

- 依頼：キングのメッセージ（2026-12-15）。コード：ptts/（pocket-tts-js 0.1.0）、tour-src/crystal.js、lab/asr-ternary/REPORT.md、docs/pm/deliverables/dream-items-crystal-trial-v1.md。
- Haas-ja：https://huggingface.co/third-intelligence/Haas-ja-v1.0 ／ 三値版 https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.0-Ternary ／ https://huggingface.co/litert-community/Haas-ja-v1.0 ／ https://huggingface.co/oboroge0/Haas-ja-v1.0-onnx-quantized ／ https://huggingface.co/kizuna-intelligence/Haas-ja-v1.0-OneCompression-ONNX ／ https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.0-int8 ／ https://huggingface.co/sakasegawa/Haas-ja-v1.0-GGUF ／ 版の一覧 https://huggingface.co/api/models?search=Haas-ja&limit=60
- Chrome の端末内音声認識：https://groups.google.com/a/chromium.org/g/blink-dev/c/VNOok2dbmHM （2025-01-06 投稿）
- 翻訳：https://huggingface.co/Helsinki-NLP/opus-mt-ja-en ／ https://huggingface.co/Xenova/opus-mt-ja-en ／ https://www.npmjs.com/package/@huggingface/transformers ／ https://www.npmjs.com/package/@langle/mt-ja-en ／ https://github.com/mozilla/firefox-translations-models ／ https://www.npmjs.com/package/@browsermt/bergamot-translator ／ https://huggingface.co/facebook/nllb-200-distilled-600M ／ https://huggingface.co/LiquidAI/LFM2-350M-ENJP-MT
- Chrome 内蔵の翻訳：https://developer.chrome.com/docs/ai/translator-api （ページの更新日 2026-12-02）／ https://developer.chrome.com/docs/modern-web-guidance/guides/built-in-ai/translator
- 声：https://github.com/kyutai-labs/pocket-tts ／ https://huggingface.co/kyutai/pocket-tts ／ https://huggingface.co/vlapky/pocket-tts-onnx ／ 速さの研究 https://arxiv.org/abs/2603.13518
