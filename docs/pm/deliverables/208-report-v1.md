# タスク208「先生チェンジ」完了報告 v1

## 結論
実装しました。14都市に英語スクール（ナイロビは既存カフェ流用）を作り、女性・男性の先生30人（指示書の声）と短く話せます。自由時間の最後に1回だけ「Change teacher? ▶Yes ▶No」を聞き、Yesなら最後に話した先生の声が、以降のカール場面の重ね聞き左耳（`window.TEACHER_NOW()`・タスク209）と宣言の相手になります。未選択の間は先生ルル。賢者の冒頭に先生探しの一言を足しました。進行・日付・お金には触っていません（テストで旅の表・お金の記録が不変なことを確認）。**プッシュ結果は末尾**。

## 数字（見本と同じ指標＝各テストの OK/NG 件数）
- test_school208（新規・恒常）: 160 OK / 0 NG（15都市の地図・えらびの画面・場面・最後まで再生、先生ID・声・速さ、ask の1回だけ/No/Yes/2人から選ぶ、TEACHER_NOW、宣言の声、エンディングの声、旅の表・お金不変、チェックモード到達）
- test_eikai203 42 OK / test_check202 172 OK / test_carl209 35 OK / test_onemap198 543 OK（基準も543）/ test_eikaiwa068 26 OK / test_opening188 全OK / test_azure127 NG 0 / test_voice135 NG 1（A6 carl・基準にもある既存）/ test_cards192 NG 0（カード245か所に更新: 先生30か所を追加）
- 基準（main）にも元からある失敗: check165 (b) maptest dir、voice171 s2/r3、eikaiwa073 2a、ほか203報告の既知一覧。208で増やした失敗は0。

## 都市と先生（割り当ては私の提案です。PM確認してください）
| 都市 | 女性 | 男性 |
|---|---|---|
| 東京 | Michelle Calm | Brian Calm |
| ナイロビ（既存カフェ） | Clara Kind | Liam Kind |
| ドーハ | Sonia Elegant | Thomas Elegant |
| ロヴァニエミ | Emily Musical | Connor Cheerful |
| アテネ | Nia Gentle | Aled Gentle |
| ローマ | Monica Social | Jason Social |
| チューリッヒ | Elizabeth Steady | Eric Steady |
| フランクフルト | Ashley Friendly | Jacob Friendly |
| ロンドン | Libby Stylish | Ryan Stylish |
| リスボン | Mia Soft | Ken Bright |
| ニューヨーク | Aria Cool（速さ1.08） | Guy Cool（1.08） |
| ホノルル | Jenny Sunny（.96） | Christopher Sunny（.96） |
| シドニー | Natasha Open | William Open |
| シンガポール | Amber Lively（.92） | Davis Reliable（.92） |
| バンコク | Sara Warm（.88） | Roger Warm（.88） |
声名は `en-XX-○○Neural`。全表は docs/voice-assignment.md。

## 賢者の冒頭の一言（案）
「旅の中で、自分の声の先生を見つけなさい。」/ En: "On your journey, find the teacher of your own voice."（5行目。字幕のみ・音声ファイルなし。聞こえなくても進む）

## 作りの要点
- 地図に各都市の「英語スクール」（branch spot `<code>school`、モード `sch`）。行き先が2人なので▶で選ぶ（英語だけ・日本語なし・背景は同梱15枚・先生の絵は同梱30人を透過PNGに変換）。ナイロビは既存カフェの入口が3択（Clara / Liam / Cafe teacher）。
- 保存は端末内 `kanpe-teacher-v1` のみ（選択・最後に話した先生・訪問・質問済み）。外部送信なし。
- 「復習」「テスト」「測定」は画面に出していません（テストで禁止語を検査）。チェックモードは CHECK パネルの行から学校・質問に到達でき、chk165 の一覧にも載せました。
- 先生の声は sp/rate の表に混ぜず、AZV_MAP.tch に分離（voice135/azure127 の表検査を壊さないため）。

## PM確認してほしいこと／未確認
- 都市↔先生の割り当て（提案）。選んだ先生は新しいゲームでもリセットしません（要判断）。
- 「−12%」などは話す速さ（rate）と解釈。
- Nia / Aled は cy-GB（ウェールズ語の声）。英語を読ませた聞こえは本物のAzureで未確認（このセッションはAzureに届かない）。実機・マイク・本物の声も未確認。
- Thomas（カフェの先生）、Christopher（カール）、Amber（CA）は既存と声が重なる。
- 東京の学校背景の絵に日本語が含まれる（支給素材のまま）。
- 地図上の学校の位置は自動配置（重なりなしを onemap198 で確認）。人手での微調整は未。
- DECISIONS.md と食い違う範囲外の実装は見つけていません。

## 最後の点検
お金: 旅の表・費用に変化なし（テスト）。健康情報・診断と誤解される表現: なし。個人情報: メール・通知先・鍵なし（公開リポジトリ）。権利: 先生の名前は一般的な名前、絵・背景は支給素材。

## 参考にしたURL・ルール
- 指示書 BRIEF-208.md（同梱）、docs/rules.md、docs/pm/DECISIONS.md、docs/voice-assignment.md。外部URLは参照していません。
- 実行時にAzure（relay・CDN）へ届かない環境のため、その分の読み上げは未確認。
- キングのルール: 始める前に残量・基準・範囲確認／決めたことを聞き直さない／実物確認／「できました」に数字／公開物に個人情報を入れない／mainへプッシュまで完了。

## スクリーンショット
docs/pm/deliverables/208-shots/（地図・えらび・場面・Change teacher?・ナイロビ・東京/ロンドン/バンコク/チューリッヒ）。

## プッシュ結果
main へプッシュ済み（5741c7e → df38bd9）。プッシュ前に最新 main を取り込み済み（差分なし）。
