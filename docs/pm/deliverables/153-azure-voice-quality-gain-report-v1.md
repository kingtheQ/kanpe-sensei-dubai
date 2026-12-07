# タスク153 報告：Azure場面の声の音質（hi）と再生ゲイン

作成: 2026-12-07 / 対象: kingtheQ/kanpe-sensei-dubai（着手時 main = b40a8de＝タスク152。プッシュ直前に再取得した最新 main も b40a8de のまま）

## 結論
- Azureライブ合成の既定フォーマットを cur（24kHz/48kbps）→ **hi（Audio48Khz192KBitRateMonoMp3）** に変更した。`?azfmt=mid`／`?azfmt=cur` の上書きは比較用にそのまま残している（新設テストで3通りとも確認）。
- Azure再生にだけ **WebAudio の GainNode（定数 `AZ_GAIN = 1.25`＝+25%）** を足した。`audio.volume`（上限1.0）×VOLX は従来のまま。SSMLには何も焼き込んでいない（キャッシュキー `A.keyStr` は不変）。
- お手本（端末TTS）・カンペ・端末TTS側は変更なし（テストで、キングの読み上げが Azure にも GainNode にも通らないことを確認）。
- 新設テスト test_azgain153 は12項目すべてOK。既存の Azure 関連テストも全部OK（下記）。**実際の音の聞こえ（こもりの改善・音量感・歪み）は実機でしか確認できない＝未確認。**

## 変更したもの
| ファイル | 内容 |
|---|---|
| tour-src/azvoice.js | `A.fmt()` の既定を 'hi' に（正規表現の上書きは同じ）／`AZ_GAIN`（定数1か所）・`gainCtx()`・`wireGain()` を追加／`A.play` の先頭で `wireGain(a)`、`unlock` で `gainCtx()`（最初のタップの中で AudioContext を作って resume） |
| tour-src/tests/test_azgain153.py | 新設（下記） |
| tour/*/index.html | build.py の再生成（azvoice.js の取り込みのみの差分） |

## ゲインの仕組みと、無音事故を避ける工夫
- `<audio>` を一度 `createMediaElementSource` につなぐと、元に戻せず、AudioContext が止まっていると無音になる（特に iOS）。そのため **AudioContext が running と確認できたときだけ**つなぐ。止まったまま・AudioContext が無い・つなぐのに失敗した場合は、従来どおり素のまま鳴らす（次の再生でもう一度試す）。つなぐのは1回だけ。
- 調整は `AZ_GAIN` の1か所。目安 1.2〜1.3。1.0 以下にすると配線自体をしない（従来どおり）。
- 1.25 は指示の目安（+20〜30%）の中央。歪みの有無は実機で聞いて決める必要がある（上限は上げていない）。

## テスト
| テスト | 結果 |
|---|---|
| test_azgain153（新設） | 全部OK（12項目）。(1)既定=hi・?azfmt=hi/mid/cur がそれぞれ 3/3/2/1 の形式を選ぶ (2)GainNode 1個・値1.25・つなぐのは1回・audio.volume は1.0以下 (3)止まったまま／AudioContext なしで、つながず鳴る・エラーなし (4)キングの読み上げは端末TTSのまま |
| test_azure127（Azure化の基本） | 全部OK |
| test_singapore103 / test_silent148 / test_task141 / test_task143 / test_voice135 | 全部OK（azvoice・再生モックを使うもの） |
| test_voicecmp136（声の聞き比べ） | 10分以上かかって終わらなかったため中断。azvoice.js の既定フォーマット・再生経路を使うページだが、今回の変更との関係は未確認。単独で動かせる環境で再確認が要る |

## 気づいた点
- 事前生成の声ファイル（assets/voice の mp3）は今回の対象外（フォーマット指定の対象はライブ合成だけ）。事前ファイルも同じ `A.play` を通るので、**ゲインは事前ファイルにもかかる**（+25%）。ライブと事前で聞こえ方をそろえる意味ではよいが、事前ファイルだけ大きすぎる場合は報告してほしい。
- hi は転送量が増える（48kbps→192kbps、約4倍）。ライブ合成の都度の通信量・待ち時間への影響は未測定。

## 未確認（実機）
- hi でこもりが取れたか／+25% でお手本と同程度の音量感か／歪みが出ないか（iPhone・Android それぞれ）。
- iOS で AudioContext が最初のタップのあとに running になり、ゲインが実際にかかるか（かからなければ従来の音量のまま鳴る）。

## PMへの質問
- `AZ_GAIN` の値（1.25 で出した）を実機の聞こえで調整してよいか。

## プッシュ
mainへプッシュした（b40a8de → 117362d。プッシュ直前に最新mainを再取得し、mainが動いていないことを確認してから、tour/ を作り直したものを載せた）。
