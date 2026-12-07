# タスク156 バンコクの列の案内係 b_guide の声を女声へ（＋ホノルル h_bagst の確認）完了報告(v1)

## 結論
- **b_guide（バンコクの列の案内係）**：絵（女性）に合わせて **en-US-JasonNeural（男声）→ en-US-NancyNeural（女声・rate 1.00）** に替えた。声が変わった話者は **b_guide の1人だけ**（声のある254人中。ほか253人は不変）。
- **h_bagst（ホノルルの荷物係）**：依頼の1件目は、最新 main にすでに入っていた（コミット ae77875・タスク150の質問1・PM決定。en-US-BrandonNeural → **en-US-AmberNeural**・rate 1.00）。`VOICE_HOLD` から外す作業も済んでいたため、今回は**触っていない**（二重に直していない）。
- これで `VOICE_HOLD` は空になり、**絵の性別と声の性別の食い違いは0人**になった。

## 変えたもの
- `tour-src/voice_data.py`：`VOICE_HOLD` から `'bkk:b_guide'` を外して空に。`VOICE_PASS1` に `'bkk:b_guide': 'm'` を足した（h_bagst と同じ仕組み。1周目は従来の性別で全員の声を決め＝ほかの話者は変更前と同じ、2周目でこの話者だけ女声に選び直す。行を外すだけだとほかの話者の声が玉突きで動くため）。2周目の「決め方」の文言を、h_bagst・b_guide の両方に合う形にした。
- `tour-src/tests/test_voice135.py`：A2（食い違いの除外 `k not in V.VOICE_HOLD`）を外し、全員を例外なしで見る形に。A2b は「`VOICE_HOLD` が空・付け替えた2人は絵＝女・声＝女・声名は h_bagst=Amber・b_guide=Nancy」に。
- `tour-src/tests/test_npc152.py`：D項目。b_guide の期待値を Jason→Nancy に更新。「食い違いは b_guide の1人」を「食い違い0人・`VOICE_HOLD` は空」に。ほかの10人は差し替え前と同じ声のまま確認。
- `tour-src/speaker_gender.py`：コメントのみ。
- `docs/pm/DECISIONS.md`：決定と実装の状況を2行追記。
- 自動生成：`docs/pm/deliverables/127-voice-speakers.md`（b_guide の行と h_bagst の行の説明文）、`tour/` 15ファイル（声の対応表の `bkk:b_guide` の1か所ずつ）。15ファイルすべて、「変更前の `"bkk:b_guide":"en-US-JasonNeural"` を Nancy に置き換えただけ」と同一であることを機械的に確認した（違う箇所 0）。

## 声の割り当て一覧（127）の b_guide の行
| 話者ID | 場面での役 | 声 | 速さ | 絵の性別（根拠） |
|---|---|---|---|---|
| b_guide（変更前） | 列の案内係 | en-US-JasonNeural | 1.00 | 女(n)／声は男で据え置き |
| b_guide（変更後） | 列の案内係 | en-US-NancyNeural | 1.00 | 女(n)／声も女 |

バンコクのほか10人の声は変更前と同じ（b_immig Jane・b_tguide Guy・b_driver Wayne・b_rail Amber・b_pier Cora・b_cafe Wayne・b_front Roger・b_ck Jason・b_tax Sara・b_sat Guy）。Nancy はバンコクの中では b_guide だけ。隣の場面で声が重なる組：0（`voice_data.check` の結果が空）。

## 数字
- 声が変わった話者：1人（b_guide）／変わらなかった話者：253人（声のある254人中）。最新 main の割り当てとの比較で確認。
- 声の性別と絵の性別の食い違い：0件（変更前は1件＝b_guide）。
- `tour/` の差分：15ファイル×各1か所。127 の差分：2行。

## テスト（最新 main を取り込んだ状態で、1本ずつ単独実行）
| テスト | 結果 |
|---|---|
| test_voice135 | OK 35・NG 0 |
| test_npc150 | OK 47・NG 0 |
| test_npc152 | OK 63・NG 0 |
| test_bangkok104 | OK 131・NG 0 |
| test_npc153 | OK 60・NG 0 |
| test_azure127 | OK 32・NG 0 |
| test_azgain153 | OK 12・NG 0 |
| test_voicecmp136 | OK 68・NG 0 |

- 全102本の総当たりは**していない**（今回は声の割り当てとバンコク・ホノルル周辺の関連8本のみ）。
- 途中経過のメモ：最初に取った変更前の確認で、古い main（6d09fbd）上の test_npc152 に「NG 1」が出ていた。実行を途中で止めたため項目は特定できていない。最新 main では同じテストが NG 0 で合格している。

## 判断したこと
- 最初に自分で別の方式（`VOICE_REPICK`）を作りかけたが、取り込み時に h_bagst がすでに `VOICE_PASS1` で実装済みと分かったため捨て、同じ仕組みに揃えた（仕組みを2つ並べない）。
- 番号：依頼に番号が無かった。最新 main の最大が155（合宿リズムタップ）だったため、156 とした。PMの番号と違えば付け直してほしい。

## 最後の点検
お金・健康情報・診断と誤解される表現・個人情報・鍵：追加なし。権利：Azure の既存の声名（Nancy）の割り当て替えのみで、新しい素材なし。外部との通信・入力の追加なし。

## 未確認
- Nancy の声が実際の端末で、絵の女性に合って聞こえるか（Azure の実際の声はここでは再生できない）。
- 実機・マイク。
- 総当たり（全102本）。

## PMへの確認事項
1. Nancy はホノルルの h_shop・h_board でも使われている（国が違い、隣の場面でもないので重なりは0）。国をまたいだ同じ声が気になる場合は別の女声へ替える。
2. h_bagst と h_front が同じ en-US-AmberNeural（150の報告の質問2のまま。今回は触っていない）。

## 実行の環境メモ
- `pip install cmudict` を入れてから `python3 tour-src/build.py` を回すこと（入れないと全ページの発音記号が変わり、無関係な差分が出る）。
