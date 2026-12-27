# 賢者の窓(試作。ゲーム本体には入れない)
1日の終わりに、賢者が「聞き取りに届きにくかった言葉」を1〜3個だけ教える場面。設計と報告は docs ではなく作業の置き場にある。
- `index.html` … 1ファイルの試作ページ(作られたもの。直すのは src.html)
- `mouth.js` 口の形を計算で描く / `pick.js` その日の1〜3個を選ぶ / `lines.json` 賢者の言葉 / `day.json` 見本の1日(聞き取れた文は作った見本で、本当の声の記録ではない)
- 作り直し: `python3 -B tools/build.py` / 選び方の試験: `node tools/test_pick.js` / 画面の試験: `PART=flow|size|nomic python3 tools/test_page.py`(Playwright)
- 声は仮(Kokoro v1.0、Apache-2.0)。`tools/make_voice.py`
