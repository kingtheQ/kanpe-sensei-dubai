# 場所ごとの背景の置き場(2027-01-02)
1. 絵(1536×960・PNG)を `slots.py` の名前＋`-bit.png` で `tour/assets/art/` に置く
2. `python3 tour-src/art/gen_bguniq0102.py check` で大きさ・粒・平らさを見る。発車標などの重ねがある絵は `strips <名前>` で素材も入れる
3. `python3 tour-src/build.py` → `python3 tour-src/tests/test_bguniq0102.py`
4. 人物がカウンターや看板とずれたら、`slots.py` のその行の数字だけを直す(台詞・進行・記録・人物の登録は変えない)

- `draft/` … クロの下描き65枚と重ねる板の素材。見比べるときは `put <都市>`、戻すときは `unput`
- `SOURCES.md` … 下絵に使う実写真の出典とライセンス
- 数え方: 地図の別の丸で同じ絵を使っていたら使い回し。同じ場所の2回目の場面は、同じ絵でよい
