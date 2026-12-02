# 131 新規NPC組み込み（リストv1の12人）

## 目的
仮の人形（パラメータ生成の簡易キャラ）で描かれている相手役を、ジェミニ制作の正式な絵に差し替える。絵は同梱の new-npc フォルダ（透明背景PNG）。

## 対応表（絵 → 場面）
### ドーハ（座り）
- doh-student-book.png → doh_city_c3（ベンチの学生。地の文「ノートを閉じて話しかけてきた」）
- doh-traveler-suitcase.png → doh_dep_orchard（ベンチで休む旅行者）
- doh-guest-map.png → doh_city_h2（ホテルのソファで地図を見るお客さん）
- doh_city_t2（スークのベンチの地元の男性）→ doh-student-book.png と同じ座りトーブの絵を使う（本は小物として許容、PM確認済み）
### ドーハ（店・船）
- doh-karak.png → カラク屋台の相手役
- doh-spice.png → 香辛料の店の相手役
- doh-cloth.png → 布の店の相手役。あわせて同場面の背景の当て直し（地の文は店内。市場の広場の絵が当たっていたらスークの路地・店内の絵に直す）
- doh-dhow-captain.png → ダウ船の相手役
- doh-waiter.png → レストランの相手役
### ロヴァニエミ
- rvn-family.png → rvn_reindeer2（親子連れ）
- rvn-blanket.png → rvn_hotel2（毛布を肩にかけた旅行者）
- rvn-staff.png → rvn_lobby2（年配の空港職員）

## ルール
- 大きさは頭px基準： 大人の頭はキングの頭 ×1.0〜1.1。全身の高さで合わせない（座りは特に）。
- 座る人の足裏は、その椅子・ベンチの足の底のラインに合わせる（座位ルール 2026-11-25）。
- 絵の加工（色調・変形）はしない。縮小はNEARESTのみ。
- 台詞・進行は変更しない。

## 報告形式
場面ごとの完了チェック表（場面ID／使った絵／頭pxの実測）。プッシュしたらコミットIDと時刻。
