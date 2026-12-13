# ホノルルの友達（Leilani）のヨガ背景 組み込み確認 v1（2026-12-13）

結論：ヨガ専用の背景の絵は、リポジトリのどこにも無い。いまのヨガ（`fr_hon_event`）はシドニーの街の絵（`sydney-street-v1.png`、港の広場）を借りて正しく動いているが、台詞は「公園でヨガ」と言っていて絵と合わない。コードの変更はしていない。

## 確認したこと（main 4ab4c6e）
- 場面：`fr_hon_event`（ホノルルで友達になった Leilani が、次の国シドニーで開くヨガ）。シドニーのページ `tour/sydney/index.html` に入っている。起きる場所は scafe・sshop・shotel、背景キーは `sshop`。
- 絵：`chat.js` の `frArt` が `syd_shop1` の絵（ART `sydshop` ＝ `sydney-street-v1.png`、1536×960）を写し、話し相手だけ Leilani（`npc/fr19h90-hon.png`、頭90px・幅127px）に替える。ファイルは両方ある。
- 大きさ・位置：Leilani はキングの頭×1.04（倍率0.624）、x=380・足元 by=790 で広場の上に立つ。ルル（x=520）とは約55px離れていて重ならない（計算で確認。画面は 159-shots/fr_hon_event.png）。
- ヨガ専用の絵：main の全559コミット・全ブランチのファイル名、`tour/assets/art`、claude.ai プロジェクトのファイルを探して、無し。123の報告でも「公園の絵が無いため、シドニーの街角」とされ、決めてほしいことに残っていた。

## 合わない点
- チャットの台詞は「Today we do outdoor yoga in the park.」「See you in the park!」（`fr_data.py` の 'hon'）。絵は港の広場（カフェ・ヤシ・ハーバーブリッジ・オペラハウス）で、公園ではない。

## 判断材料（実在の場所）
- ダウズ・ポイント公園（ハーバーブリッジの真下の公園）で、無料のヨガ教室が毎週日曜 8:30 と 9:30 にある（Destination NSW のメディアページ。公開日は表示なし、「2か月前」とだけある。確認日 2026-12-13）。https://media.destinationnsw.com.au/reconnect-nature-sydney-sunrise-yoga-forest-bathing-and-foraging-adventures
  - おみやげ屋（`sshop`）の地図上の位置もザ・ロックス（ハーバーブリッジの南のたもと）なので、地図とも合う。
- ロイヤル・ボタニック・ガーデンは、サーキュラー・キーの船着き場から歩いて約10分（公式ページ。公開日の表示なし、確認日 2026-12-13）。https://www.botanicgardens.org.au/royal-botanic-garden-sydney/plan-your-visit/getting-here
- 実写真は見ていない（ページの文だけ確認）。

## 案（キングが決める）
1. このまま（港の広場でヨガ）。
2. 台詞を絵に合わせる：「in the park」を「by the harbour」などに替える（`fr_data.py` の3か所）。絵は不要、すぐ直せる。
3. 新しい絵を1枚作る：ハーバーブリッジの下の公園（芝生・木・橋の足元）。今の街の絵と同じ 1536×960・同じ立ち位置（キング x=656・ルル x=520・足元 by=884、Leilani x=380・by=790）で描けば、新しい ART の登録（`build.py`）と `fr_hon_event` の絵の指定（`fr_data.py`）でコード数行、テスト数行で組み込める。

## 未確認
- ブラウザでの表示（この環境にブラウザが無い）。位置は数値で確認した。
- 実機での見え方。
