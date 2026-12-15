# ptts — 声を作る部品（未来の声の水晶の試作で使う）

- 中身：npm パッケージ `pocket-tts-js` 0.1.0 の `src/`（index.js・worker.js・tokenizer.js・binary.js・player.js）をそのまま置いたもの。書きかえていない。
- ライセンス：MIT（同じフォルダの LICENSE）。
- 動き：ブラウザの Web Worker の中で、Pocket TTS（Kyutai）の ONNX 版を動かす。初めて使うときだけ、声のしくみのファイル（約150MB）を読みこみ、端末の Cache Storage（`pocket-tts-js-v1`）に置く。
  - 読みこむ先：ONNX Runtime Web 1.20.0（cdn.jsdelivr.net）、モデル（huggingface.co の `vlapky/pocket-tts-onnx`）。
  - 声（日本語の宣言・できた英語の声）は Worker に渡すだけで、外へは送らない。
- モデルの権利：Pocket TTS の重みは CC BY 4.0（表示が必要。ゲームの部屋の画面にクレジットを出している）。声をまねる機能の重みは公式ではゲート付き。この再配布先から読んでよいかは確認できていない（試作の範囲だけで使う）。
- ゲームから使う場所：`tour-src/crystal.js`（ナイロビ `tour/` だけ）。
