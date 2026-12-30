# ぎゅっと つぶす（試作・ゲーム本体には入っていない）
弱くつながって潰れる塊（can we / do you / it is a / we will / want to / was going to）だけを先に口に慣らし、強い語のすき間に入れる声の遊び。2026-12-30 キングの依頼の試作。

- `index.html` … 1枚にまとめたページ。もとは `src/`。まとめ直し: `python3 lab/weak-chunk/src/tools/build.py . lab/weak-chunk/index.html`（Pillow が要る）
- 声: `src/tools/make_voice.py`（Kokoro v1.0、Apache-2.0。kokoro-onnx の model-files-v1.0 を使う）→ `src/tools/lim.js`（短いと見る長さを、お手本の声から決める）
- 綴りは変えず、発音記号だけを変えて声を作る。画面の文字の大小は、強弱の基準（枝 stress1230 の `stress.py`、2026-12-30 採用）と同じ
- **見ているのは声の長さだけ。** 「早口」と「音が潰れた」は分けられないので、正しい・まちがいは出さない
- マイクの声はスマホの中で数字にして捨てる。文を言った声だけ、すぐ1回聞きかえすためにメモリに置き、聞きかえしたら消す。通信・保存・録音の道具・音声認識は使わない
- 確認: `python3 tour-src/tests/test_weakchunk1230.py`。`testvoice/` はお手本と別の人の合成音声（テスト用）
