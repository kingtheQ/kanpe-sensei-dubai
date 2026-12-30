# こえで よぶ（試作。ゲーム本体には入っていない）
cap / cup のように、1つの音で変わる2つの物を、声でよぶ遊び。`index.html` 1つで動く。外への通信・録音・保存はしない（字体の読みこみだけ）。

- 作り方: `src/tools/make_img.py <リポジトリ>` → `make_voice.py <Kokoroのフォルダ> src/ear.js src/net.json` → `build.py <リポジトリ> src/net.json index.html`
- テスト: `python3 tour-src/tests/test_soundfind1230.py`（本物のブラウザ。声 → マイクの入口 → 母音の見分け → 物が飛ぶ、まで）
- 声: Kokoro v1.0（Apache-2.0）の合成音声。`testvoice/` も同じ。だれかの声の録音・コピーではない
- 物の絵: Noto Color Emoji（Apache-2.0）をドット絵に直した仮の絵
- `src/net.json`: 母音の見分けの数字。学習に使ったのは Speech Commands v0.02（CC BY 4.0、Pete Warden / Google）、Hillenbrand ほか 1995 の母音の録音（公開データ）、Kokoro の合成音声。録音そのものは入れていない
