# タスク136 ルルの声 聞き比べページ（点検モード限定） 報告 v1（2026-12-03）

## 結論
作った。どの空港ページでも `?check=1` →「CHECK」→「ルルの声 聞き比べ」で開く。ゲーム内のルルは Ana・ピッチ −6% のまま。

## 作ったもの
- `tour-src/check.js` に聞き比べの1画面を追加（build で世界一周編の14ページに入る）。通常プレイでは入口もページも作られない。
- 合成と再生はゲームと同じ `AZV.get` → `AZV.play`。失敗しても端末の読み上げに置きかえず、理由を画面に出す。
- 新設チェック `tour-src/tests/test_voicecmp136.py`。
- 変えていないもの: `voice_data.py`・`docs/voice-assignment.md`・台詞・場面ID・進行順・先生・賢者。

## 候補として並べた声
| ボタン | 声 | ピッチ | rate |
|---|---|---|---|
| Ana(現行) | en-US-AnaNeural | -6% | 1.00 |
| Emma | en-US-EmmaNeural | 既定 | 1.00 |
| Michelle | en-US-MichelleNeural | 既定 | 1.00 |
| Ashley | en-US-AshleyNeural | 既定 | 1.00 |
| Cora | en-US-CoraNeural | 既定 | 1.00 |
| Aria | en-US-AriaNeural | 既定 | 1.00 |
| Aria(速め) | en-US-AriaNeural | 既定 | 1.10 |

## 使った固定台詞
`King, one question before we start. That was beautiful, King.`（61字）
- 1文目: 窓口の同意の1枚（`window.js` consentScene）。2文目: 宣言の終わり（`window_data.py` win_decl の rep）。
- タイトルと賢者の場面（sage_1〜3）には、ルルの英語の台詞が無い（日本語のみ）。そのため賢者の直後の窓口の2文を、書きかえずに続けて使った。

## Michelle の実在確認
使える（置きかえなし）。Microsoft の声一覧に en-US-MichelleNeural（女性・Standard）がある: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support （確認日 2026-12-03）。ゲームでもタスク135の割り当てで4話者に使っている。このプロジェクトの Azure の声一覧 API は直接呼んでいない。

## 数字
- 新設チェック: NG 0（14ページ×7声、通常プレイは14ページ×2通りで入口なし、Aria速めは rate +10%・Aria は指定なし、幅320pxで横はみ出しなし・ボタン高さ52px）。
- 既存テスト 87本: 通過73・失敗14。14本は変更前の main（f3bb01b）でも失敗する。
  - check062, departure054, corniche070, hotelroom075, eikaiwa073, lisbon099, lobby077b, london098, people047, rollout057_1, rollout057_2, singapore_ktv132, time032, trip030
  - 4本（decl116・eikaiwa068・rollout057_3・rollout057_4）は並列実行では失敗または時間切れ、単独の再実行で通過。
  - rollout057_1 は変更前の側が900秒の時間切れで最後まで走っていない（時間切れまでに出た NG は同じ S0 の1件）。

## 未確認（実機・実通信）
- 7声の実際の音。テストの Azure と音声再生はにせもの。キングのスマホでの確認が必要。

## PMへ
1. ゲーム内でこの2文は rate 0.95 で読まれる。聞き比べは指示どおり 1.00（全候補同じ）なので、本番より約5%速い。0.95 でそろえた版が必要か。
2. 選んだ声をルル専用にする場合、いま他の話者が使っている声は割り当て直しが要る: Michelle 4話者、Cora 4話者、Aria 1話者（友達 fr_hon）。Emma・Ashley は使用0だが、割り当て表に無いので性別の登録を足す必要がある。
