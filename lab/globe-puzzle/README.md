# 地球儀のパズル(試作・2026-12-25)

ゲーム本体には入れていない、切り離した1ページ。mainに入れるかは、キングが触って判定したあとに決める。

- 遊び方: 賢者の地球儀をたたく → 地球儀を指で回す → 下のピースをつまんで、同じ形の穴へ運ぶ(穴をたたくだけでもはまる)。
- `index.html` … できあがり。1つのファイルに全部入っていて、通信・保存・マイクはない。
- `src/globe.js` … 地球儀・ピース・光。**手つきの数字は先頭の `T` の1か所**。`src/sound.js` … 音(計算で鳴らす)。`src/page.html` … ページの枠。
- `tools/make_map.py`(地図) → `tools/make_voice.py`(声) → `tools/build.py`(1つにまとめる)。`tools/test_globe.js`(画面なしの確かめ)・`tools/test_touch.py`(本物のブラウザ・指)。

## 出どころと使ってよい条件(確認日 2026-12-25)
| もの | 出どころ | 条件 |
|---|---|---|
| 国の形・湖・都市の場所 | Natural Earth 1:50m(5.2.0-pre) https://github.com/nvkelso/natural-earth-vector | パブリックドメイン(同じ場所の LICENSE.md) |
| 国の名前の声(仮) | Kokoro v1.0 の af_heart https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models | Apache-2.0 |
| 賢者・広間・夜空の絵 | このゲームの今ある絵 `tour/assets/art/` | 自作 |
| 効果音・字・地球の絵 | このフォルダのコードで計算 | 自作 |

国境の線は、ピースにする9か国のほかは描いていない。争いのある国境を、このページが決めたように見せないため。ピースの中では、ケニアの北のはし(イレミの三角地帯)に南スーダンの主張がある。データの描き方(ケニア側)のまま。
