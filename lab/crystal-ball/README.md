# 水晶玉の試作（lab/crystal-ball）

キングの依頼（2026-12-25）。**ゲーム本体には入れていない。main にも入れていない**（キングの判定のあとで決める）。枝は `crystalproto1225`。
判定するのは「キラキラの綺麗さ」と「撫でる気持ちよさ」。390px幅のスマホが基準。

| ファイル | 中身 |
|---|---|
| `index.html` | できあがりの1ページ（絵・音も中に入り、外から何も読みこまない）。`tools/build.py` で作る |
| `src.html` | 画面の枠・流れ・音・指の操作 |
| `orb.js` | 玉の中の光を1ドットずつ計算する部品（DOM を使わない。node でも同じ絵が出る） |
| `audio/` | 仮の声。`tools/make_voice.py` で作る |
| `tools/shots.js` | 玉の写真・1コマの計算時間・点滅の点検（node） |
| `tools/test_page.py` | 実ブラウザで指の操作を通すテスト |

## 仮のところ
- 録音: 見た目と流れだけ。マイクは開かない。何も保存しない。
- 賢者の声と「自分の声の英語」: どちらも合成の声（Kokoro v1.0、Apache-2.0。https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models の kokoro-multi-lang-v1_0）。ゲームの賢者の声（Azure）でも、だれかの本当の声でもない。
- 「じゆうに話す」は、何を話しても じこしょうかいの英語が流れる。

## 権利
- 背景 `sage-dream-bg-portrait-v1.webp` と賢者 `npc/hall-sage.png` は、このゲームの絵。玉・台座・光・効果音は、すべて計算で作った（外の素材なし）。
