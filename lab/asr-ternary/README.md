# ASR 試作（lab・本編 tour/ tour-src/ には触れない）
- `align.js` … 期待文と聞こえた文を単語単位で突き合わせる（通った/聞こえない/別語＝紫候補）。`node test_align.js` で 6 件のテスト。
- `index.html` … parakeet.js（onnxruntime-web, WASM）でモデルを読み込み、読み込み時間・判定時間・メモリを表示する計測ページ。**モデルは同梱しない**（公開リポジトリ・単一ファイル100MB制限）。
- この環境からは Hugging Face に接続できず、`index.html` は**一度も実機・実モデルで動かしていない（未確認）**。`result.words` の形も未確認のため、突き合わせは文字列（`utterance_text`）だけを使う。
