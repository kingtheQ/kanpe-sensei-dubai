# 声の割り当て表（2026-11-27、PM作成）

キングの委任（2026-11-27）：「あとはその国の人を適当に当てはめてくれればいい」に基づき、ルルと先生以外の登場人物の声をPMが割り当てた。

## 確定済み（キング決定）
- **ルル**：en-US-AnaNeural ＋ SSMLピッチ −6%（アメリカ英語）
- **英会話カフェの先生**：en-GB-ThomasNeural（加工なし、イギリス英語）。先生は全都市のカフェに同じ声で登場する。
- **達人賢者**：en-GB-AlfieNeural（加工なし、イギリス英語。2026-12-02 PM指定の第一候補・タスク134）。先生（Thomas）とは別の声。※Alfie はロヴァニエミのサンタ事務所の係員・アテネのタクシー運転手の行でも使っている（専用にはしていない）。場面に合わなければ代替を検討する。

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
- 声の割り当ては場面データの話者属性（国・役柄・性別）から引く形にし、場面ごとに声名を直書きしない。
- 兼用（※）の声は離れた国同士でのみ重ねている。実際に聞いて違和感があれば、その国だけ差し替える。
