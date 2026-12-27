# 声の割り当て表（2026-11-27、PM作成）

キングの委任（2026-11-27）：「あとはその国の人を適当に当てはめてくれればいい」に基づき、ルルと先生以外の登場人物の声をPMが割り当てた。

## 確定済み（キング決定）
- **ルル**：en-US-AnaNeural ＋ SSMLピッチ −6%（アメリカ英語）
- **英会話カフェの先生**：en-GB-ThomasNeural（加工なし、イギリス英語）。先生は全都市のカフェに同じ声で登場する。
- **達人賢者**：en-GB-AlfieNeural（加工なし、イギリス英語。2026-12-02 PM指定の第一候補・タスク134）。先生（Thomas）とは別の声。※Alfie はロヴァニエミのサンタ事務所の係員・アテネのタクシー運転手の行でも使っている（専用にはしていない）。場面に合わなければ代替を検討する。
  - タスク222（2026-12-14）：賢者は最初から最後まで Alfie の1つの声。夢の賢者（話者ID `dream`）と水晶の一言も Alfie。Azure が使えない・間に合わない行は**端末の読み上げに切り替えず字幕だけ**で進む（以前はここで別の機械の声が混ざっていた）。賢者が話しはじめるときは鳴っている別の声を止め、賢者の声の最中に別の行が始まれば賢者を止める（重ならない）。恒常テスト `tour-src/tests/test_task222.py`。

- **タイトルの説明(オープニングの字幕)の声**：ja-JP-AoiNeural・速さ1.15・ピッチ+5%（2026-12-21 キング決定。前は Nanami。2026-12-14 タスク220「女性のAzureの自然な声。機械音にはしない」）。声名・速さ・ピッチは `tour-src/narr220.js` の NV_VOICE・NV_RATE・NV_PITCH 1か所。Azure が使えないときは声なしの字幕だけ（ブラウザの読み上げには落とさない）。
- **羽田とチケット窓口のスタッフ（日本語で話す）**：女性 ja-JP-NanamiNeural・男性 ja-JP-KeitaNeural（加工なし。2026-12-14 タスク223。キング指摘「羽田は日本なので、スタッフの台詞は日本語」「日本語の文字＋日本語の声」）。性別は絵の性別（`speaker_gender.py`）。声名は `tour-src/ja223.py` の JA_VOICE 1か所。基準の速さは 1.15（2026-12-21 キング決定。`ja223.JA_RATE`。Keita も同じ）。Azure が使えない・失敗した行は字幕だけ（ブラウザの読み上げには落とさない）。機内（外国の航空会社の乗務員）と英語スクールは英語のまま。ルルの合いの手（文字だけ）には声を付けない。

## 割り当てルールv2（2026-12-03・タスク135。キングの実機プレイテストの3指摘を受けて）
指摘：①CAなのに現地民のようなゆっくりした声 ②女性の絵に男の声 ③別キャラなのに同じ声が続く。原因は、(a) 話者に性別の登録が無く髪型・声の高さからの推測だった（役の行が1つの役は表の性別が優先され、同じ絵が話者ごとに別の性別で扱われていた）、(b) プロ役にも地元のロケール・ゆっくりの声が当たっていた、(c) 国の声のプールが小さく、重なりを避ける仕組みが「同じ場面の中」だけだった、の3つ。下の表（国別のプール）は変えず、引き方を次のルールにした。

1. **性別は絵が正本**：話者の性別は `tour-src/speaker_gender.py` の登録（絵ごとの性別＋話者→絵の対応）。声の性別は必ず一致。表の「性別」は声の性別で、絵の性別ではない。役の行が1つしか無くても表の性別は優先せず、同じ国の同じ性別の声のプールから選ぶ。登録の根拠（ファイル名／絵を見て判断／曖昧＝推測）は自動生成の報告に一覧する。
2. **プロ役は標準の声・通常の速さ**：CA・機内/空港の放送・入国審査・検疫・保安検査・空港係員・ホテル・案内・駅員は、標準ロケール（en-US / en-GB / en-AU / en-CA）の声＋rate 1.0。「現地風・ゆっくり」（その国のロケールの声・NPC標準の rate .95）は、地元の人の役（旅行者・地元の人・店主・店員・運転手・ガイド）だけ。CREW を AIRPORT/INFO の行に寄せる場合も同じ。国の表に標準ロケールの声が無い国（ナイロビ・ドーハ・シンガポールなど）や足りない国のプロ役は、標準ロケールの声から選ぶ。
3. **声の重なり禁止**：同じ場面の中と、前後の場面（`tour-src/play_order.py` の登場順＝旅の順に 到着→街/滞在→出発、割りこみ・友達の場面を差す）で、異なる話者に同じ声を続けない。重なるときは同じ国・同じ性別の別の声へずらす（プロ役は標準の声の中で。国のプールに空きが無いときだけ、近いロケールの同じ性別の声へ）。
4. **友達は1人1声で固定**：友達13人（fr_<国コード>）は、出身国の行（代替ロケールを含む）の中から、絵の性別に合う声を友達どうしで重ならないように1つ固定。登場する全場面とスマホチャット（🔊）で同じ声（国をまたいでも変えない）。困りごとの相手（fr_n_<国コード>）も同じ原則（性別一致・プロ役は原則2）。
- 推測で性別を決めた話者（登録の根拠 g / p）は、報告の一覧のとおり。絵が違っていたら `speaker_gender.py` の1行（絵ごとの表）を直せば、声はビルドで追従する。
- 自動生成の割り当て一覧：`docs/pm/deliverables/127-voice-speakers.md`。変更前→変更後：`docs/pm/deliverables/135-voice-changes.md`。

## 作り方の原則
- 声名はすべて Azure TTS 公式の声一覧（eastus、2026-11-27取得・全1,034声）で実在を確認したものだけを使う。F0無料枠で使える標準Neural声のみ（NeuralHD／MAI-Voice系は使わない）。
- その国の英語ロケールが実在する国はそれを使う：**en-KE（ケニア）、en-SG（シンガポール）、en-AU、en-GB、en-US は実在**。
- 専用ロケールが無い国は、その国の人が話す英語に近い国際的な声で代替し、理由を添えた。
- 使わない声：en-US-AnaNeural（ルル専用）、en-GB-ThomasNeural（先生専用）、en-GB-MaisieNeural と en-US-AvaNeural（キングがルル候補として却下した声なのでNPCにも使わない）。
- 「年齢感」は声の印象の目安（若め／中堅／落ち着いた）。※印は遠く離れた別の国と兼用の声。

## 国別割り当て

### ケニア（ナイロビ）— en-KE 実在（2声のみのため、同じ東アフリカの en-TZ で補充）
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官 | en-KE-ChilembaNeural | 男・中堅 |
| 空港係員／ホテル受付 | en-KE-AsiliaNeural | 女・中堅 |
| カフェ店員 | en-TZ-ImaniNeural | 女・中堅（東アフリカ隣接ロケール） |
| サファリガイド／タクシー | en-TZ-ElimuNeural | 男・中堅（同上） |

### カタール（ドーハ）— 専用ロケールなし → 代替：en-IN＋en-GB
理由：カタールの接客現場は南アジア系スタッフが多く、公的な英語は英国式寄り。その実態に合わせた。
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官 | en-IN-PrabhatNeural | 男・中堅 |
| 入国審査官／空港係員 | en-IN-AnanyaNeural | 女・中堅 |
| ホテル受付 | en-IN-NeerjaNeural | 女・中堅 |
| カフェ店員 | en-GB-AbbiNeural | 女・若め |
| タクシー運転手 | en-IN-KunalNeural | 男・若め |
| スークの店員 | en-IN-ArjunNeural | 男・中堅 |

### フィンランド（ロヴァニエミ）— 専用ロケールなし → 代替：en-IE＋en-GB
理由：フィンランド人の英語は落ち着いた欧州系。近い欧州ロケールの声で代替。
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官 | en-IE-EmilyNeural | 女・若め |
| 入国審査官 | en-IE-ConnorNeural | 男・中堅 |
| ホテル受付（サンタクロース村） | en-GB-HollieNeural | 女・若め |
| サンタ事務所の係員 | en-GB-AlfieNeural | 男・若め |
| バス／タクシー | en-GB-NoahNeural | 男・中堅 |

### ギリシャ（アテネ）— 専用ロケールなし → 代替：en-GB
理由：欧州の国際英語として最も標準的な英国ロケールで代替。
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官 | en-GB-ElliotNeural | 男・中堅 |
| 入国審査官／空港係員 | en-GB-MiaNeural | 女・若め |
| ホテル受付 | en-GB-OliviaNeural | 女・中堅 |
| タベルナの店員 | en-GB-EthanNeural | 男・若め |
| タクシー運転手 | en-GB-AlfieNeural | 男・若め ※ロヴァニエミと兼用 |

### イタリア（ローマ）— 専用ロケールなし → 代替：en-GB
（到着はシェンゲン圏内で入国審査なし）
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 空港インフォメーション | en-GB-BellaNeural | 女・若め |
| ホテル受付 | en-GB-HollieNeural | 女・若め ※ロヴァニエミと兼用 |
| ジェラテリアの店員 | en-GB-NoahNeural | 男・中堅 ※ロヴァニエミと兼用 |
| タクシー運転手 | en-GB-RyanNeural | 男・落ち着いた |
| 駅員（テルミニ） | en-GB-OliverNeural | 男・中堅 |

### スイス（チューリッヒ）— 専用ロケールなし → 代替：en-GB＋en-IE
（舞台は中央駅。国際色の強い接客現場として欧州ロケールで統一）
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 駅インフォメーション | en-GB-SoniaNeural | 女・落ち着いた ※ロンドンと兼用 |
| ホテル受付 | en-GB-ElliotNeural | 男・中堅 ※アテネと兼用 |
| カフェ店員 | en-GB-LibbyNeural | 女・中堅 ※ロンドンと兼用 |
| 駅員 | en-IE-ConnorNeural | 男・中堅 ※ロヴァニエミと兼用 |

### ドイツ（フランクフルト）— 専用ロケールなし → 代替：en-ZA＋en-IE
理由：ドイツ専用ロケールは無いため、中立で聞き取りやすい国際英語の声（南アフリカ英語・欧州系）を採用。
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 駅員 | en-ZA-LukeNeural | 男・中堅 |
| ホテル受付 | en-ZA-LeahNeural | 女・中堅 |
| パン屋／カフェ店員 | en-IE-EmilyNeural | 女・若め ※ロヴァニエミと兼用 |
| 駅インフォメーション | en-IE-ConnorNeural | 男・中堅 ※兼用 |

### イギリス（ロンドン）— en-GB 実在
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官（ブルッセル対面審査） | en-GB-RyanNeural | 男・落ち着いた |
| 入国審査官／係員 | en-GB-SoniaNeural | 女・落ち着いた |
| ホテル受付 | en-GB-LibbyNeural | 女・中堅 |
| カフェ店員 | en-GB-NoahNeural | 男・中堅 ※兼用あり |
| 地下鉄・駅員 | en-GB-OliverNeural | 男・中堅 ※ローマと兼用 |
| 店員 | en-GB-OliviaNeural | 女・中堅 ※アテネと兼用 |

### ポルトガル（リスボン）— 専用ロケールなし → 代替：en-GB＋en-NZ
理由：欧州の国際英語（en-GB）を軸に、ホテル・カフェは中立的な国際英語（en-NZ）で変化をつけた。
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官 | en-GB-RyanNeural | 男・落ち着いた ※兼用 |
| 入国審査官／係員 | en-GB-SoniaNeural | 女・落ち着いた ※兼用 |
| ホテル受付 | en-NZ-MollyNeural | 女・中堅 |
| カフェ店員 | en-NZ-MitchellNeural | 男・中堅 |
| タクシー運転手 | en-GB-ElliotNeural | 男・中堅 ※兼用 |

### アメリカ（ニューヨーク）— en-US 実在
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| CBP入国審査官 | en-US-ChristopherNeural | 男・低めで落ち着いた（加工なし） |
| 入国審査官／係員 | en-US-MichelleNeural | 女・中堅 |
| ホテル受付 | en-US-CoraNeural | 女・中堅 |
| デリの店員 | en-US-TonyNeural | 男・中堅 |
| タクシー運転手 | en-US-EricNeural | 男・中堅 |
| TSA係員 | en-US-SaraNeural | 女・中堅 |

### アメリカ（ホノルル）— en-US 実在（ニューヨークと別の声で振り分け）
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 空港係員（レイ迎え等） | en-US-AriaNeural | 女・明るい |
| 農業申告・係員 | en-US-DavisNeural | 男・中堅 |
| ホテル受付 | en-US-NancyNeural | 女・落ち着いた |
| カフェ店員 | en-US-BrandonNeural | 男・若め |
| トロリー運転手 | en-US-RogerNeural | 男・落ち着いた |

### オーストラリア（シドニー）— en-AU 実在
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官／SmartGate係員 | en-AU-WilliamNeural | 男・中堅 |
| 検疫官（バイオセキュリティ） | en-AU-FreyaNeural | 女・中堅 |
| ホテル受付 | en-AU-JoanneNeural | 女・中堅 |
| カフェ店員 | en-AU-CarlyNeural | 女・若め |
| 駅・空港係員 | en-AU-DarrenNeural | 男・中堅 |
| 店員 | en-AU-ElsieNeural | 女・若め |

### シンガポール — en-SG 実在（2声のみのため、同じ東南アジアの接客英語 en-PH で補充）
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官 | en-SG-WayneNeural | 男・中堅 |
| 空港係員 | en-SG-LunaNeural | 女・中堅 |
| ホテル受付 | en-PH-RosaNeural | 女・中堅（東南アジア隣接ロケール） |
| カフェ店員 | en-PH-JamesNeural | 男・中堅（同上） |

### タイ（バンコク）— 専用ロケールなし → 代替：en-SG＋en-PH＋en-HK
理由：タイ人の英語に最も近いのは同じ東南アジア圏の英語。SG/PHを軸に、東アジア系の en-HK で男女を補った。
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 入国審査官 | en-SG-WayneNeural | 男・中堅 ※シンガポールと兼用 |
| 入国審査官／係員 | en-HK-YanNeural | 女・中堅 |
| ホテル受付 | en-PH-RosaNeural | 女・中堅 ※シンガポールと兼用 |
| 屋台・店員 | en-SG-LunaNeural | 女・中堅 ※兼用 |
| トゥクトゥク／タクシー | en-HK-SamNeural | 男・中堅 |

### 日本（羽田）— 専用ロケールなし → 代替：en-US＋en-CA
理由：日本人スタッフの英語として、明瞭で落ち着いた北米系の声（主人公側で使っていない声）を採用。
| 役柄 | 声 | 性別・年齢感 |
|---|---|---|
| 空港係員 | en-CA-ClaraNeural | 女・柔らかい |
| 空港係員 | en-US-JasonNeural | 男・中堅 |
| 入国審査官 | en-US-GuyNeural | 男・中堅 |
| 案内・ホテル系 | en-US-JaneNeural | 女・中堅 |
| CA（機内アナウンス等） | en-US-AmberNeural | 女・明るい |

## 実装メモ
- 実装は来週のClaude再開パック（say() の Azure 音声化タスク）に、この表をそのまま仕様として同梱する。
- 声の割り当ては場面データの話者属性（国・役柄・絵の性別・登場順）から引く形にし、場面ごとに声名を直書きしない（v2・タスク135）。
- 兼用（※）の声は離れた国同士でのみ重ねている。実際に聞いて違和感があれば、その国だけ差し替える。
- カールおじさん（話者ID `carl`・タスク206）: en-US-ChristopherNeural・ピッチ −8%・速さ .85。場面の話者ではないので上の表には入れず、`tour-src/voice_data.py` の `CARL` の1か所で決める（先生 Thomas・賢者 Alfie とは別の声）。以前は表に行が無く、端末の読み上げに落ちていた。

## 英語スクールの先生30人（タスク208）
声・速さは指示書BRIEF-208のとおり（速さは話す速さの%。-12%→.88・+8%→1.08・-4%→.96・-8%→.92・ほかは1）。話者ID `tch_<f01〜f15|m01〜m15>`、決めている場所は `tour-src/teacher_data.py` の1か所（`voice_data.py` の `azv_payload` が AZV_MAP の `sp`/`rate`/`tch` に載せる）。都市への割り当てはクロードの提案（先生はその国の人でなくてよい。ナイロビには既存カフェの先生の声 Thomas を、ニューヨークには入国審査官と同じ声 Christopher を置かない）。
| 都市 | 女性の先生 | 男性の先生 |
|---|---|---|
| 東京 | Michelle（en-US-MichelleNeural・Calm・速さ1.0） | Brian（en-US-BrianNeural・Calm・速さ1.0） |
| ナイロビ | Clara（en-CA-ClaraNeural・Kind・速さ1.0） | Liam（en-CA-LiamNeural・Kind・速さ1.0） |
| ドーハ | Sonia（en-GB-SoniaNeural・Elegant・速さ1.0） | Thomas（en-GB-ThomasNeural・Elegant・速さ1.0） |
| ロヴァニエミ | Emily（en-IE-EmilyNeural・Musical・速さ1.0） | Connor（en-IE-ConnorNeural・Cheerful・速さ1.0） |
| アテネ | Nia（en-GB-HollieNeural・Gentle・速さ1.0・出身ウェールズ） | Aled（en-GB-ElliotNeural・Gentle・速さ1.0・出身ウェールズ） |
| ローマ | Monica（en-US-MonicaNeural・Social・速さ1.0） | Jason（en-US-JasonNeural・Social・速さ1.0） |
| チューリッヒ | Elizabeth（en-US-ElizabethNeural・Steady・速さ1.0） | Eric（en-US-EricNeural・Steady・速さ1.0） |
| フランクフルト | Ashley（en-US-AshleyNeural・Friendly・速さ1.0） | Jacob（en-US-JacobNeural・Friendly・速さ1.0） |
| ロンドン | Libby（en-GB-LibbyNeural・Stylish・速さ1.0） | Ryan（en-GB-RyanNeural・Stylish・速さ1.0） |
| リスボン | Mia（en-GB-MiaNeural・Soft・速さ1.0） | Ken（en-AU-KenNeural・Bright・速さ1.0） |
| ニューヨーク | Aria（en-US-AriaNeural・Cool・速さ1.08） | Guy（en-US-GuyNeural・Cool・速さ1.08） |
| ホノルル | Jenny（en-US-JennyNeural・Sunny・速さ0.96） | Christopher（en-US-ChristopherNeural・Sunny・速さ0.96） |
| シドニー | Natasha（en-AU-NatashaNeural・Open・速さ1.0） | William（en-AU-WilliamNeural・Open・速さ1.0） |
| シンガポール | Amber（en-US-AmberNeural・Lively・速さ0.92） | Davis（en-US-DavisNeural・Reliable・速さ0.92） |
| バンコク | Sara（en-US-SaraNeural・Warm・速さ0.88） | Roger（en-US-RogerNeural・Warm・速さ0.88） |
- 先生チェンジで選ばれた先生の声は、カールの練習のお手本・重ね聞きの左耳（`window.TEACHER_NOW()`・タスク209）と、旅の始め・終わりの宣言の相手になる。未選択は先生ルル。
- Nia・Aled はウェールズ出身の先生だが、声は英国英語の en-GB-HollieNeural・en-GB-ElliotNeural（タスク253 キング指摘 2026-12-16: cy-GB はウェールズ語の声で、英語の文を読ませると英語に聞こえなかった）。英語の台詞を読む声は全員 en-* だけ（恒常テスト tour-src/tests/test_voice253.py）。

## 知らない人の声（ルル呼び出しの出来事・2026-12-20 キング決定）

話者ID `enc_<国>_<性別>`（`tour-src/enc1220_data.py` の NAT）。英語の声はこの表の声で性別も同じ（voice_data.py が確かめる）。
Azure にその国の英語の声がない韓国・日本・中国・台湾は、その国の多言語の声（Multilingual）に英語として読ませる（azvoice.js が SSML の `<lang xml:lang="en-US">` で包む。英語以外の言葉は話さない）。
トルコ・ベトナム・インドネシア・タイは、その国の英語の声も多言語の声もないため、近い英語の声で代用。

- 韓国（男）: ko-KR-HyunsuMultilingualNeural（多言語の声）
- インド（男）: en-IN-ArjunNeural
- インド（女）: en-IN-AnanyaNeural
- 中国（男）: zh-CN-YunyiMultilingualNeural（多言語の声）
- 中国（女）: zh-CN-XiaoxiaoMultilingualNeural（多言語の声）
- 日本（男）: ja-JP-MasaruMultilingualNeural（多言語の声）
- トルコ（男）: en-GB-EthanNeural
- トルコ（女）: en-GB-HollieNeural
- ベトナム（男）: en-SG-WayneNeural
- ベトナム（女）: en-SG-LunaNeural
- イギリス（男）: en-GB-NoahNeural
- イギリス（女）: en-GB-AbbiNeural
- 台湾（女）: zh-CN-XiaochenMultilingualNeural（多言語の声）
- フィリピン（男）: en-PH-JamesNeural
- フィリピン（女）: en-PH-RosaNeural
- インドネシア（男）: en-SG-WayneNeural
- インドネシア（女）: en-PH-RosaNeural
- タイ（男）: en-HK-SamNeural
- タイ（女）: en-HK-YanNeural
- オーストラリア（男）: en-AU-DarrenNeural
- オーストラリア（女）: en-AU-ElsieNeural

## 放送の声（2026-12-26 キング実機「アナウンスの声が見本と同じ声で違和感がある」）
`tour-src/voice_data.py` の `PA_VOICE`。上の表にある声から選んだ(新しい声・有料の生成は足していない)。お手本・ルル・先生・賢者・カールとは別で、放送が出る街の話し相手とも別。
- 館内放送（ナイロビの搭乗案内・ドーハの搭乗）: en-US-NancyNeural（速さ0.92・ホールの音）
- 機長（ナイロビへの機内）: en-AU-DarrenNeural（速さ0.92・機内の音）。まれに会うオーストラリアの旅行者(男)と同じ声
- ナイロビのゲートの1行目: その係員の声のまま、ホールの音だけ付ける
- 羽田の「ご案内いたします」: ja-JP-NanamiNeural のまま、ホールの音だけ付ける
