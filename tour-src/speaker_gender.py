# -*- coding: utf-8 -*-
# タスク135 声の割り当てルールv2: 話者の性別の登録表。声の性別は、ここに登録された「絵の性別」と必ず一致させる(原則1)。
#
# 絵が正本。性別は髪型や声の高さ(pitch)からの推測では決めない。ただし、この作品の話者には性別の項目が元々無かったため、
# 実際の絵(tour/assets/art/npc/*.png と、コード描画のドット)を見て、ここに一度だけ登録した。違っていたら、この表の1行を直せば声も追従する。
#
# 判定の根拠(basis):
#   n = ファイル名・場面の表示名(Man with a car など)が性別を示す                 … 確定
#   v = 絵を見て判断(服・髪・ひげ・スカートなどで、はっきり分かる)                … ほぼ確定
#   g = 絵を見て判断したが曖昧(制服・帽子・2人組の絵など)                         … 推測(報告に一覧)
#   h = コード描画の絵。髪型の描き分け(long=長い髪→女 / cap=帽子→男)を絵の見た目として採用 … 見た目
#   w = 場面の表示名が性別を示す(客引きの男 など)                                   … 確定
#   p = コード描画で、絵に性別の手がかりが無い。話者の声の高さ(pitch≧1.05→女)から推測 … 推測(報告に一覧)
# 同じ絵は、どの話者・どの国でも同じ性別として扱う(絵と声の食い違いの根本原因は「同じ絵に、話者ごとに別の性別を想定していた」ことだった)。
#
# SPEAKER_ART / SPEAKER_CODE は、実行時の絵の対応(tour/*.html の ART・npcS)から作った。絵の対応が変わると tests/test_voice135.py が失敗するので、
# そのときは test の出力どおりにこの表を直す。

# ---- 絵(PNG)ごとの性別。キー=ファイル名(拡張子なし) 値=(性別, 根拠, 絵のメモ) ----
SPRITE_GENDER = {
    'n254h116-a_waiter2': ('m', 'v', 'タスク254・キング制作の絵(2026-12-17): 料理の皿を持つ男の店員'),
    'n254h123-a_family': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): ベンチに座る母親と子ども(話すのは母親)'),
    'n254h123-a_acro': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): ポニーテールの女性の係員'),
    'n254h123-a_guard': ('m', 'v', 'タスク254・キング制作の絵(2026-12-17): 帽子の年配寄りの男性の係員'),
    'n254h118-a_mdesk': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): 白いシャツの女性の受付(窓口の向こう)'),
    'n254h118-a_mcafe': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): コーヒーを持つエプロンの女性(窓口の向こう)'),
    'n254h123-a_plaka': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): 地図を持つ長い髪の女性の旅行者'),
    'n254h116-a_cat': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): 杖をつく白髪の女性(おばあさん)'),
    'n254h131-a_lyca': ('m', 'v', 'タスク254・キング制作の絵(2026-12-17): カメラを持つ男の旅行者'),
    'n254h118-a_olive': ('m', 'v', 'タスク254・キング制作の絵(2026-12-17): オリーブの皿を持つ男の店主(窓口の向こう)'),
    'n254h118-a_fish': ('m', 'v', 'タスク254・キング制作の絵(2026-12-17): 魚を持つ男の魚屋(窓口の向こう)'),
    'n254h154-a_flea': ('m', 'v', 'タスク254・キング制作の絵(2026-12-17): ランタンを持つ白ひげの男の店主'),
    'n254h154-a_freddo': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): アイスコーヒーを持つ長い髪の女性'),
    'n254h154-a_hotel': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): 紺のスーツのポニーテールの女性のホテルスタッフ'),
    'n254h118-a_hotelc': ('f', 'v', 'タスク254・キング制作の絵(2026-12-17): 紺のスーツのポニーテールの女性のホテルスタッフ(窓口の向こう)'),
    # 2026-12-17 フランクフルトの人物20人(キング作成の完成素材 frankfurt-chars-pack。絵が正本=絵を見て決めた。声の性別は今までと同じ)
    'n1217h119-f_baker2': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 白い頭巾・プレッツェルを抱える茶髪の女性'),
    'n1217h116-f_machine': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): ブロンドの長い髪・赤緑のマフラー・ベージュのコートの女性(券売機は除いた)'),
    'n1217h185-f_lost': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 茶色の帽子・茶色のコート・かばんを持つ男性'),
    'n1217h118-f_fruit': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 緑のエプロン・りんごを持つ短髪の男性'),
    'n1217h118-f_wurst': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 白い頭巾・ソーセージを持つ赤いエプロンの女性'),
    'n1217h118-f_cheese': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 白い頭巾・チーズを抱える緑のエプロンの女性'),
    'n1217h185-f_tavern': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 口ひげ・ビールジョッキを持つ茶色のエプロンの男性'),
    'n1217h185-f_gruene': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 白い頭巾・皿を持つ茶色のエプロンの女性'),
    'n1217h185-f_bench': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): ベンチに座る短い金髪の女性・赤い上着・ビール(髪が短めで性別はやや曖昧。いまの声の性別=女声を変えない)'),
    'n1217h185-f_tbill': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 茶色の帽子・伝票を持つ緑のエプロンの男性'),
    'n1217h193-f_bfast': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): お団子・えんじのベスト・コーヒーとクロワッサンのトレイを持つ女性'),
    'n1217h118-f_checkout': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 茶色の髪・紺のベスト・赤いネクタイのフロントの男性'),
    'n1217h123-f_square': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 緑の帽子・ドイツ国旗を持つ緑のコートの男性'),
    'n1217h118-f_stand': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 白い帽子・ソーセージのフォークを持つ赤いエプロンの男性'),
    'n1217h185-f_bridge': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 白い毛糸の帽子・金髪のみつあみ・カメラの女性'),
    'n1217h154-f_goethe': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 茶髪・緑のジャケットの受付の女性'),
    'n1217h118-f_museum': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 茶髪・紺のスーツ・赤いネクタイ・チケットを持つ男性'),
    'n1217h118-f_tower': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 紺の帽子と制服・切符を持つ女性'),
    'n1217h131-f_deck': ('m', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 茶色のキャップ・緑のジャケット・双眼鏡と地図の男性(望遠鏡・手すりは除いた)'),
    'n1217h185-f_night': ('f', 'v', '2026-12-17 フランクフルトの人物20人(キング作成の素材): 茶髪・紺のベストと白いシャツの女性'),
    # 2026-12-17 ローマの人物15人(おちゃの素材 rome-chars-pack。絵が正本=絵を見て決めた。m_gelato2 だけ曖昧(g))
    'n1217h116-m_trat': ('m', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): 白シャツ・黒エプロンの男性'),
    'n1217h116-m_neighbor': ('f', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): ベンチに座る茶髪の女性・リュック'),
    'n1217h116-m_barista': ('f', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): カップを持つ茶髪の女性'),
    'n1217h116-m_gelato2': ('m', 'g', '2026-12-17 ローマの人物15人(おちゃの素材): 緑の帽子・短髪(髪が短く男性に見える。帽子で曖昧)'),
    'n1217h116-m_guide': ('m', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): 麦わら帽子・地図を持つ男性'),
    'n1217h154-m_bfast': ('f', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): ポットとトレイを持つ茶髪の女性'),
    'n1217h154-m_metro': ('m', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): 制帽・紺の制服の男性'),
    'n1217h154-m_forum': ('f', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): 長い茶髪・カメラを持つ女性'),
    'n1217h116-m_coin': ('m', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): コインを持つ短髪の男性'),
    'n1217h116-m_coin2': ('f', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): 赤い頭巾・白髪の年配の女性'),
    'n1217h170-m_mouth': ('m', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): ベストを着て手を広げる男性'),
    'n1217h116-m_under': ('f', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): ヘルメット・ポニーテールの女性'),
    'n1217h201-m_keyhole': ('m', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): カメラをさげた短髪の男性'),
    'n1217h170-m_market': ('m', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): 緑のエプロン・トマトのかごの男性'),
    'n1217h123-m_terrace': ('f', 'v', '2026-12-17 ローマの人物15人(おちゃの素材): トレイを持つ茶髪の女性'),
    # 2026-12-17 チューリッヒの話し相手19人(おちゃの素材 zurich-chars-pack。絵が正本=絵を見て決めた。z_quiet・z_lost は髪型・服で見て決めた(g))
    'n1217h107-z_watch': ('m', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 紺のスーツ・腕時計をのせた台を持つ男性'),
    'n1217h107-z_choc': ('f', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 白い帽子・えんじのエプロンでチョコの箱を持つ女性'),
    'n1217h193-z_fondue': ('m', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 黒いベスト・フォンデュ鍋とフォークを持つ男性'),
    'n1217h193-z_fneigh': ('f', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): ポニーテール・黄色いパーカー・カメラとフォークの座る女性'),
    'n1217h193-z_fbill': ('f', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 民族衣装(ディアンドル)・おさげの女性'),
    'n1217h131-z_zone': ('f', 'g', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): ニット帽とマフラー・おさげの人(券売機の前の地元の人)'),
    'n1217h131-z_lost': ('m', 'g', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 緑の帽子・青いジャケット・つり革を持つ男性'),
    'n1217h193-z_bfast': ('f', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 白い帽子・トレイを持つ茶髪の女性'),
    'n1217h107-z_checkout': ('m', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 黒いスーツのホテルのフロントの男性'),
    'n1217h123-z_linden': ('m', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 赤いマフラー・カメラを持つ短髪の男性'),
    'n1217h131-z_gross': ('f', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 紺の制服・パンフレットを持つ金髪の女性'),
    'n1217h123-z_frau': ('f', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): スカーフ・紺の上着・案内状を持つ茶髪の女性'),
    'n1217h116-z_alley': ('m', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 茶色のエプロンの男性の店主'),
    'n1217h123-z_boat': ('m', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 制帽・紺の制服の男性の係員'),
    'n1217h116-z_lake': ('f', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): エプロン・トレイを持つ茶髪の女性'),
    'n1217h118-z_lindt': ('m', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 茶色のベスト・チョコの皿を持つ帽子の男性'),
    'n1217h118-z_choc2': ('f', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): 三つ編み・チョコの箱を持つ茶色いエプロンの女性'),
    'n1217h152-z_cheese': ('m', 'v', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): ベレー帽・口ひげ・青いエプロンでチーズを持つ男性'),
    'n1217h170-z_quiet': ('f', 'g', '2026-12-17 チューリッヒの話し相手19人(おちゃの素材): パジャマ姿のボブの人(となりの部屋の宿泊客)'),
    # タスク150: キング制作の絵バッチ7(ホノルル10人。性別は指示書150の表)。n150- と n150h<頭px>- は同じ元絵の大きさ違い。h_bagst は絵が女性(声は女声。PM決定で絵に追従)
    'n150-h_agri': ('m', 'n', '指示書150の表'),
    'n150h56-h_agri': ('m', 'n', '指示書150の表'),
    'n150-h_bagst': ('f', 'n', '指示書150の表'),
    'n150h56-h_bagst': ('f', 'n', '指示書150の表'),
    'n150-h_lei': ('f', 'n', '指示書150の表'),
    'n150h56-h_lei': ('f', 'n', '指示書150の表'),
    'n150-h_bus': ('m', 'n', '指示書150の表'),
    'n150h56-h_bus': ('m', 'n', '指示書150の表'),
    'n150-h_ice': ('m', 'n', '指示書150の表'),
    'n150h56-h_ice': ('m', 'n', '指示書150の表'),
    'n150-h_shop': ('f', 'n', '指示書150の表'),
    'n150h56-h_shop': ('f', 'n', '指示書150の表'),
    'n150-h_front': ('f', 'n', '指示書150の表'),
    'n150h114-h_front': ('f', 'n', '指示書150の表'),
    'n150-h_board': ('f', 'n', '指示書150の表'),
    'n150h56-h_board': ('f', 'n', '指示書150の表'),
    'n150-h_ticket': ('m', 'n', '指示書150の表'),
    'n150h56-h_ticket': ('m', 'n', '指示書150の表'),
    'n150-h_tsa': ('f', 'n', '指示書150の表'),
    'n150h56-h_tsa': ('f', 'n', '指示書150の表'),
    'ca-front-274': ('f', 'v', '客室乗務員（お団子髪・スカート）'),
    'hexit-officer': ('f', 'g', '青い制帽・笑顔。青い制服の女性の絵と同じ顔つき'),
    'n131-doh-cloth': ('m', 'v', 'ひげ・トーブ'),
    'n131-doh-dhow-captain': ('m', 'v', 'ひげ・白い服'),
    'n131-doh-guest-map': ('m', 'v', 'トーブとグトラ'),
    'n131-doh-karak': ('m', 'v', 'トーブとグトラ'),
    'n131-doh-spice': ('m', 'v', 'ひげ・トーブ'),
    'n131-doh-student-book': ('m', 'v', 'トーブとグトラ'),
    'n131-doh-traveler-suitcase': ('m', 'v', 'トーブとグトラ'),
    'n131-doh-waiter': ('m', 'v', 'トーブとグトラ'),
    'n131-rvn-staff': ('m', 'v', '口ひげの年配男性'),
    # タスク145: キング制作の絵バッチ3(チューリッヒ・フランクフルト)。n145- と n145h<頭px>- は同じ元絵の大きさ違い
    'n145-z_info': ('f', 'n', '指示書145の表'),
    'n145h56-z_info': ('f', 'n', '指示書145の表'),
    'n145-z_locker': ('m', 'n', '指示書145の表'),
    'n145h56-z_locker': ('m', 'n', '指示書145の表'),
    'n145-z_tram': ('f', 'n', '指示書145の表'),
    'n145h56-z_tram': ('f', 'n', '指示書145の表'),
    'n145-z_info2': ('f', 'n', '指示書145の表'),
    'n145h114-z_info2': ('f', 'n', '指示書145の表'),
    'n145-z_waiter': ('m', 'n', '指示書145の表'),
    'n145h56-z_waiter': ('m', 'n', '指示書145の表'),
    'n145-z_shop': ('f', 'n', '指示書145の表'),
    'n145h114-z_shop': ('f', 'n', '指示書145の表'),
    'n145-z_front': ('m', 'n', '指示書145の表'),
    'n145h56-z_front': ('m', 'n', '指示書145の表'),
    'n145-z_board': ('f', 'n', '指示書145の表'),
    'n145h114-z_board': ('f', 'n', '指示書145の表'),
    'n145-z_window': ('f', 'n', '指示書145の表'),
    'n145h114-z_window': ('f', 'n', '指示書145の表'),
    'n145-z_pass': ('m', 'n', '指示書145の表'),
    'n145h56-z_pass': ('m', 'n', '指示書145の表'),
    'n145-z_conductor': ('m', 'n', '指示書145の表'),
    'n145h56-z_conductor': ('m', 'n', '指示書145の表'),
    'n145-f_guide': ('f', 'n', '指示書145の表'),
    'n145h56-f_guide': ('f', 'n', '指示書145の表'),
    'n145-f_baker': ('f', 'n', '指示書145の表'),
    'n145h56-f_baker': ('f', 'n', '指示書145の表'),
    'n145-f_tram': ('m', 'n', '指示書145の表'),
    'n145h56-f_tram': ('m', 'n', '指示書145の表'),
    'n145-f_info': ('m', 'n', '指示書145の表'),
    'n145h56-f_info': ('m', 'n', '指示書145の表'),
    'n145-f_waiter': ('m', 'n', '指示書145の表'),
    'n145h56-f_waiter': ('m', 'n', '指示書145の表'),
    'n145-f_shop': ('f', 'n', '指示書145の表'),
    'n145h56-f_shop': ('f', 'n', '指示書145の表'),
    'n145-f_front': ('m', 'n', '指示書145の表'),
    'n145h56-f_front': ('m', 'n', '指示書145の表'),
    'n145-f_board': ('f', 'n', '指示書145の表'),
    'n145h56-f_board': ('f', 'n', '指示書145の表'),
    'n145-f_ticket': ('m', 'n', '指示書145の表'),
    'n145h56-f_ticket': ('m', 'n', '指示書145の表'),
    'n145-f_pax': ('m', 'n', '指示書145の表'),
    'n145h56-f_pax': ('m', 'n', '指示書145の表'),
    'n145-f_conductor': ('m', 'n', '指示書145の表'),
    'n145h56-f_conductor': ('m', 'n', '指示書145の表'),
    # タスク139: キング制作の絵(性別は指示書の表)。n139- と n139h<頭px>- は同じ元絵の大きさ違い
    'n139-desk_star': ('f', 'n', '指示書139の表'),
    'n139h114-desk_star': ('f', 'n', '指示書139の表'),
    'n139-desk_ow': ('m', 'n', '指示書139の表'),
    'n139h114-desk_ow': ('m', 'n', '指示書139の表'),
    'n139-officer': ('m', 'n', '指示書139の表'),
    'n139h56-officer': ('m', 'n', '指示書139の表'),
    'n139-officer2': ('f', 'n', '指示書139の表'),
    'n139h56-officer2': ('f', 'n', '指示書139の表'),
    'n139-sec_n1': ('m', 'n', '指示書139の表'),
    'n139h114-sec_n1': ('m', 'n', '指示書139の表'),
    'n139-sec_n2': ('f', 'n', '指示書139の表'),
    'n139h114-sec_n2': ('f', 'n', '指示書139の表'),
    'n139-qr_checkin': ('f', 'n', '指示書139の表'),
    'n139h114-qr_checkin': ('f', 'n', '指示書139の表'),
    'n139-qr_checkin2': ('m', 'n', '指示書139の表'),
    'n139h114-qr_checkin2': ('m', 'n', '指示書139の表'),
    'n139-qr_crew': ('f', 'n', '指示書139の表'),
    'n139h114-qr_crew': ('f', 'n', '指示書139の表'),
    'n139-qr_crew2': ('f', 'n', '指示書139の表'),
    'n139h114-qr_crew2': ('f', 'n', '指示書139の表'),
    'n139-bag_staff2': ('f', 'n', '指示書139の表'),
    'n139h56-bag_staff2': ('f', 'n', '指示書139の表'),
    'n139-sim_staff': ('m', 'n', '指示書139の表'),
    'n139h56-sim_staff': ('m', 'n', '指示書139の表'),
    'n139-sim_staff2': ('m', 'n', '指示書139の表'),
    'n139h56-sim_staff2': ('m', 'n', '指示書139の表'),
    'n139-cafe_staff': ('f', 'n', '指示書139の表'),
    'n139h120-cafe_staff': ('f', 'n', '指示書139の表'),
    'n139-cafe_staff3': ('f', 'n', '指示書139の表'),
    'n139h120-cafe_staff3': ('f', 'n', '指示書139の表'),
    'n139-cafe_staff4': ('f', 'n', '指示書139の表'),
    'n139h120-cafe_staff4': ('f', 'n', '指示書139の表'),
    'n139-duty_staff': ('m', 'n', '指示書139の表'),
    'n139h114-duty_staff': ('m', 'n', '指示書139の表'),
    'n139-duty_staff2': ('f', 'n', '指示書139の表'),
    'n139h114-duty_staff2': ('f', 'n', '指示書139の表'),
    'n139-gate_agent': ('f', 'n', '指示書139の表'),
    'n139h114-gate_agent': ('f', 'n', '指示書139の表'),
    'n139-gate_agent2': ('m', 'n', '指示書139の表'),
    'n139h114-gate_agent2': ('m', 'n', '指示書139の表'),
    'n139-lounge_staff': ('f', 'n', '指示書139の表'),
    'n139h114-lounge_staff': ('f', 'n', '指示書139の表'),
    'n139-taxi_staff': ('m', 'n', '指示書139の表'),
    'n139h56-taxi_staff': ('m', 'n', '指示書139の表'),
    'n139-driver': ('m', 'n', '指示書139の表'),
    'n139h56-driver': ('m', 'n', '指示書139の表'),
    'n146-lon_guide': ('f', 'n', '指示書146の表'),
    'n146h56-lon_guide': ('f', 'n', '指示書146の表'),
    'n146-lon_tube': ('m', 'g', '指示書146の表(推測)'),
    'n146h56-lon_tube': ('m', 'g', '指示書146の表(推測)'),
    'n146-lon_info': ('f', 'v', '長い髪の女性（指示書146の表は性別なし＝推測で男にしていた。絵に合わせて女。2026-12-15のキング指摘）'),
    'n146h56-lon_info': ('f', 'v', '長い髪の女性（指示書146の表は性別なし＝推測で男にしていた。絵に合わせて女。2026-12-15のキング指摘）'),
    'n146-lon_lug': ('m', 'n', '指示書146の表'),
    'n146h56-lon_lug': ('m', 'n', '指示書146の表'),
    'n146-lon_cafe': ('f', 'v', '長い髪の女性（指示書146の表は性別なし＝推測で男にしていた。絵に合わせて女。2026-12-15のキング指摘）'),
    'n146h56-lon_cafe': ('f', 'v', '長い髪の女性（指示書146の表は性別なし＝推測で男にしていた。絵に合わせて女。2026-12-15のキング指摘）'),
    'n146-lon_shop': ('m', 'n', '指示書146の表'),
    'n146h56-lon_shop': ('m', 'n', '指示書146の表'),
    'n146-lon_front': ('f', 'v', '長い髪の女性（指示書146の表は性別なし＝推測で男にしていた。絵に合わせて女。2026-12-15のキング指摘）'),
    'n146h56-lon_front': ('f', 'v', '長い髪の女性（指示書146の表は性別なし＝推測で男にしていた。絵に合わせて女。2026-12-15のキング指摘）'),
    'n146-lon_board': ('m', 'n', '指示書146の表'),
    'n146h56-lon_board': ('m', 'n', '指示書146の表'),
    'n146-lon_ck': ('f', 'v', '長い髪の女性（指示書146の表は性別なし＝推測で男にしていた。絵に合わせて女。2026-12-15のキング指摘）'),
    'n146h56-lon_ck': ('f', 'v', '長い髪の女性（指示書146の表は性別なし＝推測で男にしていた。絵に合わせて女。2026-12-15のキング指摘）'),
    'n146-lon_sec': ('f', 'n', '指示書146の表'),
    'n146h56-lon_sec': ('f', 'n', '指示書146の表'),
    'n146-lis_guide': ('f', 'n', '指示書146の表'),
    'n146h56-lis_guide': ('f', 'n', '指示書146の表'),
    'n146-lis_officer': ('f', 'n', '指示書146の表'),
    'n146h56-lis_officer': ('f', 'n', '指示書146の表'),
    'n146-lis_bag': ('m', 'n', '指示書146の表'),
    'n146h56-lis_bag': ('m', 'n', '指示書146の表'),
    'n146-lis_metro': ('m', 'n', '指示書146の表'),
    'n146h56-lis_metro': ('m', 'n', '指示書146の表'),
    'n146-lis_waiter': ('m', 'n', '指示書146の表'),
    'n146h56-lis_waiter': ('m', 'n', '指示書146の表'),
    'n146-lis_shop': ('f', 'n', '指示書146の表'),
    'n146h56-lis_shop': ('f', 'n', '指示書146の表'),
    'n146-lis_front': ('m', 'n', '指示書146の表'),
    'n146h56-lis_front': ('m', 'n', '指示書146の表'),
    'n146-lis_ck': ('f', 'n', '指示書146の表'),
    'n146h56-lis_ck': ('f', 'n', '指示書146の表'),
    'n146-lis_exit': ('f', 'n', '指示書146の表'),
    'n146h56-lis_exit': ('f', 'n', '指示書146の表'),
    'n146-lis_gate': ('m', 'n', '指示書146の表'),
    'n146h56-lis_gate': ('m', 'n', '指示書146の表'),
    'n139-d_officer': ('m', 'n', '指示書139の表'),
    'n139h52-d_officer': ('m', 'n', '指示書139の表'),
    'n139-d_officer2': ('f', 'n', '指示書139の表'),
    'n139h52-d_officer2': ('f', 'n', '指示書139の表'),
    'n139h142-d_officer2': ('f', 'n', '指示書139の表'),
    'n139-d_bag': ('m', 'n', '指示書139の表'),
    'n139h142-d_bag': ('m', 'n', '指示書139の表'),
    'n139-d_sim': ('f', 'n', '指示書139の表'),
    'n139h74-d_sim': ('f', 'n', '指示書139の表'),
    'n139-d_taxi': ('m', 'n', '指示書139の表'),
    'n139h74-d_taxi': ('m', 'n', '指示書139の表'),
    # タスク144: キング制作の絵バッチ2(性別は指示書144の表)。n144- と n144h<頭px>- は同じ元絵の大きさ違い
    'n144-r_officer': ('m', 'n', '指示書144の表'),
    'n144-r_officer2': ('f', 'n', '指示書144の表'),
    'n144-r_bag': ('m', 'n', '指示書144の表'),
    'n144-r_skier': ('m', 'n', '指示書144の表'),
    'n144-r_info': ('f', 'n', '指示書144の表'),
    'n144-r_wifi': ('f', 'v', '長い巻き髪の女性（指示書144の表は男。絵に合わせて女。2026-12-15のキング指摘）'),
    'n144-r_stop': ('m', 'v', '短い黒髪の男性（指示書144の表は女。絵に合わせて男。2026-12-15のキング指摘）'),
    'n144-r_driver': ('m', 'n', '指示書144の表'),
    'n144-r_santa': ('m', 'n', '指示書144の表'),
    'n250h145-r_santa': ('m', 'n', '2026-12-15: サンタクロース(男)。n144-r_santa の大きい版(頭145px)'),
    'n131s-rvn-blanket': ('m', 'p', '2026-12-15: 毛布の旅行者(夜のホテルの部屋)。絵に性別の手がかりが少ない(推測)。従来の表 rvn:r_nguest = 男 と同じ'),
    'n144-r_herder': ('m', 'n', '指示書144の表'),
    'n144-r_hfront': ('m', 'v', '赤い制服・制帽の男性（指示書144の表は女。絵に合わせて男。2026-12-15のキング指摘）'),
    'n144-r_ck1': ('m', 'v', '制帽・制服の男性（指示書144の表は女。ck1とck2の取り違え。絵に合わせて男。2026-12-15のキング指摘）'),
    'n144-r_ck2': ('f', 'v', '長い金髪の女性（指示書144の表は男。ck1とck2の取り違え。絵に合わせて女。2026-12-15のキング指摘）'),
    'n144-r_sec1': ('m', 'n', '指示書144の表'),
    'n144-r_sec2': ('f', 'n', '指示書144の表'),
    'n144-r_shop1': ('f', 'n', '指示書144の表'),
    'n144-r_shop2': ('m', 'n', '指示書144の表'),
    'n144-r_waiter1': ('m', 'n', '指示書144の表'),
    'n144-r_diner': ('m', 'n', '指示書144の表'),
    'n144-r_gate1': ('f', 'n', '指示書144の表'),
    'n144-r_gate2': ('m', 'n', '指示書144の表'),
    'n144-a_tout': ('m', 'n', '指示書144の表'),
    'n144h56-a_tout': ('m', 'n', '指示書144の表'),
    'n144-a_driver': ('m', 'n', '指示書144の表'),
    'n144h56-a_driver': ('m', 'n', '指示書144の表'),
    'n144-m_tout': ('m', 'n', '指示書144の表'),
    'n144h56-m_tout': ('m', 'n', '指示書144の表'),
    'n144-m_info': ('f', 'n', '指示書144の表'),
    'n144h56-m_info': ('f', 'n', '指示書144の表'),
    'n144-m_rank': ('m', 'n', '指示書144の表'),
    'n144h56-m_rank': ('m', 'n', '指示書144の表'),
    'n144-m_driver': ('m', 'n', '指示書144の表'),
    'n144h56-m_driver': ('m', 'n', '指示書144の表'),
    'n144-m_pax': ('m', 'n', '指示書144の表'),
    'n144h52-m_pax': ('m', 'n', '指示書144の表'),
    'n144-m_cond': ('m', 'n', '指示書144の表'),
    'n144h54-m_cond': ('m', 'n', '指示書144の表'),
    # タスク147: キング制作の絵 バッチ6(ニューヨーク10人。性別は指示書の表)。n147- と n147h<頭px>- は同じ元絵の大きさ違い
    'n147-cbp': ('f', 'n', '指示書147の表'),
    'n147h56-cbp': ('f', 'n', '指示書147の表'),
    'n147-bagst': ('m', 'n', '指示書147の表'),
    'n147h56-bagst': ('m', 'n', '指示書147の表'),
    'n147-cust': ('f', 'n', '指示書147の表'),
    'n147h114-cust': ('f', 'n', '指示書147の表'),
    'n147-taxi': ('m', 'n', '指示書147の表'),
    'n147h56-taxi': ('m', 'n', '指示書147の表'),
    'n147-deli': ('m', 'n', '指示書147の表'),
    'n147h56-deli': ('m', 'n', '指示書147の表'),
    'n147-shop': ('f', 'n', '指示書147の表'),
    'n147h56-shop': ('f', 'n', '指示書147の表'),
    'n147-front': ('m', 'n', '指示書147の表'),
    'n147h56-front': ('m', 'n', '指示書147の表'),
    'n147-board': ('f', 'n', '指示書147の表'),
    'n147h114-board': ('f', 'n', '指示書147の表'),
    'n147-ticket': ('f', 'n', '指示書147の表'),
    'n147h114-ticket': ('f', 'n', '指示書147の表'),
    'n147-tsa': ('f', 'n', '指示書147の表'),
    'n147h56-tsa': ('f', 'n', '指示書147の表'),
    # タスク152: キング制作の絵 バッチ10(バンコク11人。性別は指示書の表)。n152- と n152h<頭px>- は同じ元絵の大きさ違い。b_guide は絵=女・声は男(根拠 g の推測)だったが、タスク156(PM判断)で絵に合わせて女性の声へ付け替えた(タスク150の h_bagst と同じ。voice_data.VOICE_PASS1)
    'n152-immig': ('f', 'n', '指示書152の表'),
    'n152h56-immig': ('f', 'n', '指示書152の表'),
    'n152-guide': ('f', 'n', '指示書152の表'),
    'n152h56-guide': ('f', 'n', '指示書152の表'),
    'n152-tguide': ('m', 'n', '指示書152の表'),
    'n152h56-tguide': ('m', 'n', '指示書152の表'),
    'n152-driver': ('m', 'n', '指示書152の表'),
    'n152h56-driver': ('m', 'n', '指示書152の表'),
    'n152-rail': ('f', 'n', '指示書152の表'),
    'n152h114-rail': ('f', 'n', '指示書152の表'),
    'n152-pier': ('f', 'n', '指示書152の表'),
    'n152h114-pier': ('f', 'n', '指示書152の表'),
    'n152-cafe': ('m', 'n', '指示書152の表'),
    'n152h56-cafe': ('m', 'n', '指示書152の表'),
    'n152-front': ('m', 'n', '指示書152の表'),
    'n152h56-front': ('m', 'n', '指示書152の表'),
    'n152-ck': ('m', 'n', '指示書152の表'),
    'n152h56-ck': ('m', 'n', '指示書152の表'),
    'n152-tax': ('f', 'n', '指示書152の表'),
    'n152h114-tax': ('f', 'n', '指示書152の表'),
    'n152-sat': ('m', 'n', '指示書152の表'),
    'n152h56-sat': ('m', 'n', '指示書152の表'),
    # タスク153: キング制作の絵 バッチ9(シンガポール11人。性別は指示書の表)。n153- と n153h<頭px>- は同じ元絵の大きさ違い
    'n153-guide': ('m', 'n', '指示書153の表'),
    'n153h114-guide': ('m', 'n', '指示書153の表'),
    'n153-lane': ('f', 'n', '指示書153の表'),
    'n153h56-lane': ('f', 'n', '指示書153の表'),
    'n153-cust': ('m', 'n', '指示書153の表'),
    'n153h56-cust': ('m', 'n', '指示書153の表'),
    'n153-mrt': ('m', 'n', '指示書153の表'),
    'n153h56-mrt': ('m', 'n', '指示書153の表'),
    'n153-hawk': ('f', 'n', '指示書153の表'),
    'n153h56-hawk': ('f', 'n', '指示書153の表'),
    'n153-pass': ('m', 'n', '指示書153の表'),
    'n153h56-pass': ('m', 'n', '指示書153の表'),
    'n153-front': ('f', 'n', '指示書153の表'),
    'n153h114-front': ('f', 'n', '指示書153の表'),
    'n153-ktv': ('f', 'n', '指示書153の表'),
    'n153h56-ktv': ('f', 'n', '指示書153の表'),
    'n153-check': ('f', 'n', '指示書153の表'),
    'n153h114-check': ('f', 'n', '指示書153の表'),
    'n153-board': ('f', 'n', '指示書153の表'),
    'n153h56-board': ('f', 'n', '指示書153の表'),
    'n153-gate': ('m', 'n', '指示書153の表'),
    'n153h56-gate': ('m', 'n', '指示書153の表'),
    # タスク151: キング制作の絵 バッチ8(シドニー11人。性別は指示書の表)。n151- と n151h<頭px>- は同じ元絵の大きさ違い
    'n151-smart': ('m', 'n', '指示書151の表'),
    'n151h56-smart': ('m', 'n', '指示書151の表'),
    'n151-abf': ('f', 'n', '指示書151の表'),
    'n151h56-abf': ('f', 'n', '指示書151の表'),
    'n151-quar': ('f', 'n', '指示書151の表'),
    'n151h114-quar': ('f', 'n', '指示書151の表'),
    'n151-train': ('m', 'n', '指示書151の表'),
    'n151h56-train': ('m', 'n', '指示書151の表'),
    'n151-barista': ('m', 'n', '指示書151の表'),
    'n151h56-barista': ('m', 'n', '指示書151の表'),
    'n151-shop': ('f', 'n', '指示書151の表'),
    'n151h56-shop': ('f', 'n', '指示書151の表'),
    'n151-front': ('m', 'n', '指示書151の表'),
    'n151h56-front': ('m', 'n', '指示書151の表'),
    'n151-check': ('f', 'n', '指示書151の表'),
    'n151h114-check': ('f', 'n', '指示書151の表'),
    'n151-sec': ('m', 'n', '指示書151の表'),
    'n151h56-sec': ('m', 'n', '指示書151の表'),
    'n151-pcheck': ('f', 'n', '指示書151の表'),
    'n151h56-pcheck': ('f', 'n', '指示書151の表'),
    'n151-board': ('f', 'n', '指示書151の表'),
    'n151h114-board': ('f', 'n', '指示書151の表'),
    'nbo-zakka-keeper': ('f', 'v', '頭布とワンピース'),
    'o-front-officer-blue': ('f', 'v', '青い制帽・スカート'),
    'o2-front-officer-blue': ('f', 'v', '青い制帽・スカート'),
    'o-front-officer-green-1': ('m', 'g', '緑の制服・ズボン・制帽（曖昧）'),
    'o-front-officer-green-2': ('m', 'g', '緑の制服・ズボン・制帽（曖昧）'),
    'o2-front-officer-green-1': ('m', 'g', '緑の制服・ズボン・制帽（曖昧）'),
    'o-front-woman-blonde-suit': ('f', 'n', 'ファイル名が woman'),
    'o-front-woman-blonde-coat': ('f', 'n', 'ファイル名が woman(冬のコート版。声は suit 版と同じ人)'),
    'rvn-souvenir-keeper': ('f', 'g', '毛糸の帽子とエプロンの年配者（曖昧）'),
    't-backpacker-front': ('m', 'v', '金髪・ひげ'),
    't-cafe-art': ('f', 'v', '三つ編みとエプロン'),
    't-cafe-java': ('f', 'v', '巻き髪とエプロン'),
    't-maasai-front': ('m', 'g', '剃髪・ビーズ・赤い布（曖昧）'),
    't-man-dashiki-front': ('m', 'n', 'ファイル名が man'),
    't-merchant-front': ('m', 'v', 'ひげ'),
    't-safari-front': ('m', 'g', 'サファリ帽（曖昧。困りごとの相手の表示は Man with a car / Tuk-tuk driver）'),
    't-woman-hijab-front': ('f', 'n', 'ファイル名が woman'),
    't2-woman-hijab-front': ('f', 'n', 'ファイル名が woman'),
    't2-backpacker-front': ('m', 'v', '金髪・ひげ(t-backpacker-front の背の高い版)'),   # タスク243
    't2-man-thobe-front': ('m', 'n', 'ファイル名が man'),   # タスク243
    't2-man-dashiki-front': ('m', 'n', 'ファイル名が man'),   # タスク243
    'n243h74-d_metro': ('f', 'n', '指示書139の表(n139h74-d_sim の色ちがい)'),   # タスク243
    'tk-clerk': ('m', 'v', 'スーツ・ネクタイ'),
    'tk-clerk-star': ('f', 'g', '赤い制帽と制服（曖昧）'),
    'w-front-man-dashiki': ('m', 'n', 'ファイル名が man'),
    'w-front-man-suit-1': ('m', 'n', 'ファイル名が man'),
    'w-front-pilot-fa': ('m', 'g', 'パイロット(手前)と客室乗務員(奥)の2人組。手前のパイロットを採用（曖昧）'),
    'w-front-safari': ('m', 'g', 'サファリ帽とリュック（曖昧）'),
    'fr-doh': ('m', 'v', 'トーブとグトラ'),
    'fr19h96-doh': ('m', 'v', 'トーブとグトラ'),   # タスク159: fr-doh を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-rvn': ('f', 'v', '三つ編み・マフラー'),
    'fr19h84-rvn': ('f', 'v', '三つ編み・マフラー'),   # タスク159: fr-rvn を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-ath': ('f', 'v', '頭巾とエプロンドレス'),
    'fr19h92-ath': ('f', 'v', '頭巾とエプロンドレス'),   # タスク159: fr-ath を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-rom': ('f', 'g', 'お団子髪とヘアバンド（曖昧）'),
    'fr19h91-rom': ('f', 'g', 'お団子髪とヘアバンド（曖昧）'),   # タスク159: fr-rom を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-zur': ('f', 'g', '帽子から金髪の三つ編み（曖昧）'),
    'fr19h92-zur': ('f', 'g', '帽子から金髪の三つ編み（曖昧）'),   # タスク159: fr-zur を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-fra': ('f', 'v', 'ポニーテール'),
    'fr19h92-fra': ('f', 'v', 'ポニーテール'),   # タスク159: fr-fra を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-lon': ('m', 'v', 'ハンチング帽・ギター'),
    'fr19h95-lon': ('m', 'v', 'ハンチング帽・ギター'),   # タスク159: fr-lon を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-lis': ('m', 'g', 'キャップとエプロン（曖昧）'),
    'fr19h92-lis': ('m', 'g', 'キャップとエプロン（曖昧）'),   # タスク159: fr-lis を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-nyc': ('m', 'v', '帽子・ジャケット・サックス'),
    'fr19h95-nyc': ('m', 'v', '帽子・ジャケット・サックス'),   # タスク159: fr-nyc を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-hon': ('f', 'v', '長い髪・花飾り'),
    'fr19h90-hon': ('f', 'v', '長い髪・花飾り'),   # タスク159: fr-hon を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-syd': ('m', 'g', 'キャップとエプロン（曖昧）'),
    'fr19h92-syd': ('m', 'g', 'キャップとエプロン（曖昧）'),   # タスク159: fr-syd を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-sin': ('f', 'g', 'ボブヘアとエプロン（曖昧）'),
    'fr19h94-sin': ('f', 'g', 'ボブヘアとエプロン（曖昧）'),   # タスク159: fr-sin を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-bkk': ('f', 'v', '花飾りと三つ編み'),
    'fr19h95-bkk': ('f', 'v', '花飾りと三つ編み'),   # タスク159: fr-bkk を3ゾーン法で約1.9頭身にした絵(同じ人物)
    'fr-nbo': ('f', 'v', '金髪・ピンクの服・マイク(歌手の絵の仮)'),   # タスク242: ナイロビの歌手(友達)。友達の絵が届くまで s-stand-front から台を除いた仮の絵
    'fr19h108-nbo': ('f', 'v', '金髪・ピンクの服・マイク(歌手の絵の仮)'),   # タスク242: 同じ人物(場面用)
    'hgate-staff-ow-f': ('f', 'n', 'タスク225: n139h114-desk_star の制服をえんじにした絵(同じ人物)'),
    'hgate-staff-st-m': ('m', 'n', 'タスク225: n139h114-desk_ow の制服を赤にした絵(同じ人物)'),
    'tk-desk-rtw-f': ('f', 'n', 'タスク225: n139h114-desk_star の制服を青にした絵(同じ人物)'),
}

# ---- 絵(PNG)で出る話者。キー=「国:話者ID」(国なしの話者は話者IDだけ) 値=PNGファイル名。fr_<国コード>=友達 / fr_n_<国コード>=その国の困りごとの相手 ----
SPEAKER_ART = {
    'nbo:sim_staff': 'n139h56-sim_staff',
    'nbo:sim_staff2': 'n139h56-sim_staff2',
    'nbo:taxi_staff': 'n139h56-taxi_staff',
    'nbo:driver': 'n139h56-driver',
    'nbo:cafe_staff': 'n139h120-cafe_staff',
    'nbo:cafe_staff2': 't-cafe-java',
    'nbo:cafe_staff3': 'n139h120-cafe_staff3',
    'nbo:cafe_staff4': 'n139h120-cafe_staff4',
    'nbo:lounge_staff': 'n139h114-lounge_staff',
    'nbo:duty_staff': 'n139h114-duty_staff',
    'nbo:duty_staff2': 'n139h114-duty_staff2',
    'nbo:gate_agent': 'n139h114-gate_agent',
    'nbo:gate_agent2': 'n139h114-gate_agent2',
    'nbo:qr_checkin': 'n139h114-qr_checkin',
    'nbo:qr_checkin2': 'n139h114-qr_checkin2',
    'nbo:sec_n1': 'n139h114-sec_n1',
    'nbo:sec_n2': 'n139h114-sec_n2',
    'nbo:qr_crew': 'n139h114-qr_crew',
    'nbo:qr_crew2': 'n139h114-qr_crew2',
    'nbo:ev_trav3': 't2-woman-hijab-front',
    'doh:d_sim2': 't2-woman-hijab-front',   # タスク142: コード人形から正式な絵へ。声(f)は変えない
    'doh:c_man': 'n131-doh-student-book',
    'doh:c_tea': 'n131-doh-karak',
    'doh:c_front': 'o-front-woman-blonde-suit',
    'doh:c_guest': 'n131-doh-guest-map',
    'doh:c_spice': 'n131-doh-spice',
    'doh:c_cloth': 'n131-doh-cloth',
    'doh:c_waiter': 'n131-doh-waiter',
    'doh:c_waiter2': 'n131-doh-waiter',
    'doh:c_front2': 'o-front-woman-blonde-suit',
    'doh:c_boat': 'n131-doh-dhow-captain',
    'doh:c_student': 'n131-doh-student-book',
    'doh:d_bench': 'n131-doh-traveler-suitcase',
    # タスク243: 昔の点の人形(コード描画)から正式な絵へ。声の性別は SPEAKER_CODE と同じ(変えない)
    'doh:d_metro': 'n243h74-d_metro',
    'doh:d_metrop': 't2-backpacker-front',
    'doh:d_traveler': 't2-backpacker-front',
    'doh:c_young': 't2-man-thobe-front',
    'doh:c_souv': 't2-man-thobe-front',
    'doh:c_family': 't2-woman-hijab-front',
    'doh:c_break': 't2-woman-hijab-front',
    'doh:d_ck': 'n139h114-qr_checkin',
    'doh:d_trainp': 't2-man-thobe-front',
    'doh:lounge_guest': 't2-man-dashiki-front',
    'doh:d_gate': 'n139h114-qr_checkin',
    'hnd:qr_checkin': 'n139h114-desk_ow',   # タスク225: 羽田のチェックインは日本人スタッフ(チケット売り場と同じ人)
    'hnd:tk_checkin': 'n139h114-desk_star',
    # 'hnd:sec_n1' はタスク225で絵を外した(ドーハ・アテネと同じ係官の絵だったため)。声の性別は SPEAKER_CODE に引き継ぐ
    'hnd:qr_crew': 'ca-front-274',
    'hnd:tk_crew': 'ca-front-274',
    'nbo:safari_guide': 't-safari-front',
    'nbo:market_vendor': 't-maasai-front',
    'rvn:r_greeter': 't-backpacker-front',
    'rvn:r_local': 'n131-rvn-staff',
    'rvn:r_vguide': 'o-front-woman-blonde-coat',
    'rvn:r_vwoman': 't-backpacker-front',
    'rvn:r_postclerk': 'o-front-woman-blonde-suit',
    'rvn:r_poststand': 'w-front-man-suit-1',
    'nbo:nbo_keeper': 'nbo-zakka-keeper',
    'rvn:rvn_keeper': 'rvn-souvenir-keeper',
    'ath:a_officer': 'hexit-officer',
    'ath:a_officer2': 'o-front-officer-blue',
    'ath:a_metro': 'o-front-officer-blue',
    'ath:a_waiter': 'w-front-man-dashiki',
    'ath:a_shop': 't-woman-hijab-front',
    'ath:a_front': 'w-front-man-suit-1',
    'ath:a_ck': 'hexit-officer',
    'ath:a_dep': 'o-front-officer-blue',
    'ath:a_gate': 'w-front-pilot-fa',
    'ath:a_waiter2': 'n254h116-a_waiter2',   # 2026-12-16 アテネ増量
    'ath:a_family': 'n254h123-a_family',   # 2026-12-16 アテネ増量
    'ath:a_bill': 'w-front-man-dashiki',   # 2026-12-16 アテネ増量
    'ath:a_acro': 'n254h123-a_acro',   # 2026-12-16 アテネ増量
    'ath:a_guard': 'n254h123-a_guard',   # 2026-12-16 アテネ増量
    'ath:a_view': 't-backpacker-front',   # 2026-12-16 アテネ増量
    'ath:a_mdesk': 'n254h118-a_mdesk',   # 2026-12-16 アテネ増量
    'ath:a_mcafe': 'n254h118-a_mcafe',   # 2026-12-16 アテネ増量
    'ath:a_plaka': 'n254h123-a_plaka',   # 2026-12-16 アテネ増量
    'ath:a_cat': 'n254h116-a_cat',   # 2026-12-16 アテネ増量
    'ath:a_lyca': 'n254h131-a_lyca',   # 2026-12-16 アテネ増量
    'ath:a_freddo': 'n254h154-a_freddo',   # 2026-12-16 アテネ増量
    'ath:a_olive': 'n254h118-a_olive',   # 2026-12-16 アテネ増量
    'ath:a_fish': 'n254h118-a_fish',   # 2026-12-16 アテネ増量
    'ath:a_flea': 'n254h154-a_flea',   # 2026-12-16 アテネ増量
    'ath:a_bfast': 'n254h154-a_hotel',   # 2026-12-16 アテネ増量
    'ath:a_checkout': 'n254h118-a_hotelc',   # 2026-12-16 アテネ増量
    'ath:a_roof': 'o-front-woman-blonde-coat',   # 2026-12-16 アテネ増量
    'ath:a_metro2': 't-backpacker-front',   # 2026-12-16 アテネ増量
    'fra:f_guide': 'n145h56-f_guide',
    'fra:f_baker': 'n145h56-f_baker',
    'fra:f_tram': 'n145h56-f_tram',
    'fra:f_info': 'n145h56-f_info',
    'fra:f_waiter': 'n145h56-f_waiter',
    'fra:f_shop': 'n145h56-f_shop',
    'fra:f_front': 'n145h56-f_front',
    'fra:f_board': 'n145h56-f_board',
    'fra:f_ticket': 'n145h56-f_ticket',
    'fra:f_pax': 'n145h56-f_pax',
    'fra:f_conductor': 'n145h56-f_conductor',
    'fra:f_baker2': 'n1217h119-f_baker2',   # 2026-12-17 フランクフルト増量
    'fra:f_machine': 'n1217h116-f_machine',   # 2026-12-17 フランクフルト増量
    'fra:f_lost': 'n1217h185-f_lost',   # 2026-12-17 フランクフルト増量
    'fra:f_fruit': 'n1217h118-f_fruit',   # 2026-12-17 フランクフルト増量
    'fra:f_wurst': 'n1217h118-f_wurst',   # 2026-12-17 フランクフルト増量
    'fra:f_cheese': 'n1217h118-f_cheese',   # 2026-12-17 フランクフルト増量
    'fra:f_tavern': 'n1217h185-f_tavern',   # 2026-12-17 フランクフルト増量
    'fra:f_gruene': 'n1217h185-f_gruene',   # 2026-12-17 フランクフルト増量
    'fra:f_bench': 'n1217h185-f_bench',   # 2026-12-17 フランクフルト増量
    'fra:f_tbill': 'n1217h185-f_tbill',   # 2026-12-17 フランクフルト増量
    'fra:f_bfast': 'n1217h193-f_bfast',   # 2026-12-17 フランクフルト増量
    'fra:f_checkout': 'n1217h118-f_checkout',   # 2026-12-17 フランクフルト増量
    'fra:f_square': 'n1217h123-f_square',   # 2026-12-17 フランクフルト増量
    'fra:f_stand': 'n1217h118-f_stand',   # 2026-12-17 フランクフルト増量
    'fra:f_bridge': 'n1217h185-f_bridge',   # 2026-12-17 フランクフルト増量
    'fra:f_goethe': 'n1217h154-f_goethe',   # 2026-12-17 フランクフルト増量
    'fra:f_museum': 'n1217h118-f_museum',   # 2026-12-17 フランクフルト増量
    'fra:f_tower': 'n1217h118-f_tower',   # 2026-12-17 フランクフルト増量
    'fra:f_deck': 'n1217h131-f_deck',   # 2026-12-17 フランクフルト増量
    'fra:f_night': 'n1217h185-f_night',   # 2026-12-17 フランクフルト増量
    'lon:l_platform': 'o-front-officer-blue',   # 2026-12-17 ロンドン増量
    'lon:l_rain': 'w-front-man-suit-1',   # 2026-12-17 ロンドン増量
    'lon:l_chippy': 'w-front-man-dashiki',   # 2026-12-17 ロンドン増量
    'lon:l_pub': 'o-front-woman-blonde-coat',   # 2026-12-17 ロンドン増量
    'lon:l_kebab': 't-safari-front',   # 2026-12-17 ロンドン増量
    'lon:l_mdesk': 'o-front-woman-blonde-suit',   # 2026-12-17 ロンドン増量
    'lon:l_mlost': 'w-front-man-suit-1',   # 2026-12-17 ロンドン増量
    'lon:l_tea': 't-woman-hijab-front',   # 2026-12-17 ロンドン増量
    'lon:l_bus': 'o-front-officer-blue',   # 2026-12-17 ロンドン増量
    'lon:l_cheese': 't-woman-hijab-front',   # 2026-12-17 ロンドン増量
    'lon:l_lead': 't-backpacker-front',   # 2026-12-17 ロンドン増量
    'lon:l_yeoman': 'w-front-man-suit-1',   # 2026-12-17 ロンドン増量
    'lon:l_tbridge': 'o-front-woman-blonde-coat',   # 2026-12-17 ロンドン増量
    'lon:l_bigben': 't-safari-front',   # 2026-12-17 ロンドン増量
    'lon:l_park': 'o-front-officer-blue',   # 2026-12-17 ロンドン増量
    'lon:l_cab': 'w-front-man-dashiki',   # 2026-12-17 ロンドン増量
    'lon:l_bfast': 't-woman-hijab-front',   # 2026-12-17 ロンドン増量
    'lon:l_out': 'w-front-man-suit-1',   # 2026-12-17 ロンドン増量
    'lon:l_night': 'o-front-woman-blonde-suit',   # 2026-12-17 ロンドン増量
    'lis:l_card': 'o-front-officer-blue',   # 2026-12-17 リスボン増量
    'lis:l_nata': 'o-front-woman-blonde-coat',   # 2026-12-17 リスボン増量
    'lis:l_sardine': 'w-front-man-dashiki',   # 2026-12-17 リスボン増量
    'lis:l_market': 't-safari-front',   # 2026-12-17 リスボン増量
    'lis:l_tins': 't-woman-hijab-front',   # 2026-12-17 リスボン増量
    'lis:l_brk': 'o-front-woman-blonde-suit',   # 2026-12-17 リスボン増量
    'lis:l_cko': 'w-front-man-suit-1',   # 2026-12-17 リスボン増量
    'lis:l_tram': 'w-front-man-suit-1',   # 2026-12-17 リスボン増量
    'lis:l_rider': 't-woman-hijab-front',   # 2026-12-17 リスボン増量
    'lis:l_luzia': 't-backpacker-front',   # 2026-12-17 リスボン増量
    'lis:l_castle': 'o-front-officer-blue',   # 2026-12-17 リスボン増量
    'lis:l_fmuseum': 'o-front-woman-blonde-suit',   # 2026-12-17 リスボン増量
    'lis:l_fado': 'w-front-man-suit-1',   # 2026-12-17 リスボン増量
    'lis:l_belem': 'o-front-woman-blonde-suit',   # 2026-12-17 リスボン増量
    'lis:l_tower': 'w-front-man-dashiki',   # 2026-12-17 リスボン増量
    'lis:l_bridge': 'o-front-woman-blonde-coat',   # 2026-12-17 リスボン増量
    'lis:l_ferry': 't-safari-front',   # 2026-12-17 リスボン増量
    'lis:l_hill': 't-woman-hijab-front',   # 2026-12-17 リスボン増量
    'lis:l_askme': 'o-front-officer-blue',   # 2026-12-17 リスボン増量
    'lis:l_taxfree': 'w-front-man-suit-1',   # 2026-12-17 リスボン増量
    'hnl:h_agri': 'n150h56-h_agri',
    'hnl:h_bagst': 'n150h56-h_bagst',
    'hnl:h_lei': 'n150h56-h_lei',
    'hnl:h_bus': 'n150h56-h_bus',
    'hnl:h_ice': 'n150h56-h_ice',
    'hnl:h_shop': 'n150h56-h_shop',
    'hnl:h_front': 'n150h114-h_front',
    'hnl:h_board': 'n150h56-h_board',
    'hnl:h_ticket': 'n150h56-h_ticket',
    'hnl:h_tsa': 'n150h56-h_tsa',
    'syd:s_smart': 'n151h56-smart',
    'syd:s_abf': 'n151h56-abf',
    'syd:s_quar': 'n151h114-quar',
    'syd:s_train': 'n151h56-train',
    'syd:s_barista': 'n151h56-barista',
    'syd:s_shop': 'n151h56-shop',
    'syd:s_front': 'n151h56-front',
    'syd:s_check': 'n151h114-check',
    'syd:s_sec': 'n151h56-sec',
    'syd:s_pcheck': 'n151h56-pcheck',
    'syd:s_board': 'n151h114-board',
    'sin:sg_guide': 'n153h114-guide',
    'sin:sg_lane': 'n153h56-lane',
    'sin:sg_cust': 'n153h56-cust',
    'sin:sg_mrt': 'n153h56-mrt',
    'sin:sg_hawk': 'n153h56-hawk',
    'sin:sg_pass': 'n153h56-pass',
    'sin:sg_front': 'n153h114-front',
    'sin:sg_ktv': 'n153h56-ktv',
    'sin:sg_check': 'n153h114-check',
    'sin:sg_board': 'n153h56-board',
    'sin:sg_gate': 'n153h56-gate',
    # タスク147: ニューヨーク10人の専用絵(汎用PNGから差し替え)
    'nyc:n_cbp': 'n147h56-cbp',
    'nyc:n_cab': 'w-front-man-dashiki',   # 2026-12-18 ニューヨーク増量
    'nyc:n_bagel': 'o-front-woman-blonde-coat',   # 2026-12-18 ニューヨーク増量
    'nyc:n_pizza': 'w-front-man-dashiki',   # 2026-12-18 ニューヨーク増量
    'nyc:n_bell': 'w-front-man-suit-1',   # 2026-12-18 ニューヨーク増量
    'nyc:n_brk': 'o-front-woman-blonde-suit',   # 2026-12-18 ニューヨーク増量
    'nyc:n_out': 't-woman-hijab-front',   # 2026-12-18 ニューヨーク増量
    'nyc:n_usher': 'w-front-man-suit-1',   # 2026-12-18 ニューヨーク増量
    'nyc:n_box': 'o-front-woman-blonde-suit',   # 2026-12-18 ニューヨーク増量
    'nyc:n_church': 'w-front-man-suit-1',   # 2026-12-18 ニューヨーク増量
    'nyc:n_lib': 'o-front-woman-blonde-suit',   # 2026-12-18 ニューヨーク増量
    'nyc:n_pooh': 'o-front-officer-blue',   # 2026-12-18 ニューヨーク増量
    'nyc:n_ferry': 'w-front-man-suit-1',   # 2026-12-18 ニューヨーク増量
    'nyc:n_ranger': 't-safari-front',   # 2026-12-18 ニューヨーク増量
    'nyc:n_bridge': 't-backpacker-front',   # 2026-12-18 ニューヨーク増量
    'nyc:n_night': 'o-front-woman-blonde-coat',   # 2026-12-18 ニューヨーク増量
    'nyc:n_park': 't-safari-front',   # 2026-12-18 ニューヨーク増量
    'nyc:n_gct': 't-woman-hijab-front',   # 2026-12-18 ニューヨーク増量
    'nyc:n_welcome': 'o-front-officer-blue',   # 2026-12-18 ニューヨーク増量
    'nyc:n_gateag': 'o-front-officer-blue',   # 2026-12-18 ニューヨーク増量
    'nyc:n_bagst': 'n147h56-bagst',
    'nyc:n_cust': 'n147h114-cust',
    'nyc:n_taxi': 'n147h56-taxi',
    'nyc:n_deli': 'n147h56-deli',
    'nyc:n_shop': 'n147h56-shop',
    'nyc:n_front': 'n147h56-front',
    'nyc:n_board': 'n147h114-board',
    'nyc:n_ticket': 'n147h114-ticket',
    'nyc:n_tsa': 'n147h56-tsa',
    'rom:m_bag': 'hexit-officer',
    'rom:m_rail': 'o-front-officer-green-1',
    'rom:m_gelato': 'w-front-man-dashiki',
    'rom:m_shop': 't-woman-hijab-front',
    'rom:m_front': 'w-front-man-suit-1',
    'rom:m_tk': 'hexit-officer',
    'rom:m_board': 'o-front-officer-blue',
    'rom:m_trat': 'n1217h116-m_trat',   # 2026-12-16 ローマ増量
    'rom:m_neighbor': 'n1217h116-m_neighbor',   # 2026-12-16 ローマ増量
    'rom:m_bill': 'w-front-man-dashiki',   # 2026-12-16 ローマ増量
    'rom:m_barista': 'n1217h116-m_barista',   # 2026-12-16 ローマ増量
    'rom:m_bar2': 'o-front-woman-blonde-coat',   # 2026-12-16 ローマ増量
    'rom:m_gelato2': 'n1217h116-m_gelato2',   # 2026-12-16 ローマ増量
    'rom:m_guide': 'n1217h116-m_guide',   # 2026-12-16 ローマ増量
    'rom:m_bfast': 'n1217h154-m_bfast',   # 2026-12-16 ローマ増量
    'rom:m_checkout': 'w-front-man-suit-1',   # 2026-12-16 ローマ増量
    'rom:m_metro': 'n1217h154-m_metro',   # 2026-12-16 ローマ増量
    'rom:m_forum': 'n1217h154-m_forum',   # 2026-12-16 ローマ増量
    'rom:m_walk': 'o-front-woman-blonde-coat',   # 2026-12-16 ローマ増量
    'rom:m_coin': 'n1217h116-m_coin',   # 2026-12-16 ローマ増量
    'rom:m_coin2': 'n1217h116-m_coin2',   # 2026-12-16 ローマ増量
    'rom:m_mouth': 'n1217h170-m_mouth',   # 2026-12-16 ローマ増量
    'rom:m_under': 'n1217h116-m_under',   # 2026-12-16 ローマ増量
    'rom:m_keyhole': 'n1217h201-m_keyhole',   # 2026-12-16 ローマ増量
    'rom:m_market': 'n1217h170-m_market',   # 2026-12-16 ローマ増量
    'rom:m_terrace': 'n1217h123-m_terrace',   # 2026-12-16 ローマ増量
    'zur:z_info': 'n145h56-z_info',
    'zur:z_locker': 'n145h56-z_locker',
    'zur:z_tram': 'n145h56-z_tram',
    'zur:z_info2': 'n145h114-z_info2',
    'zur:z_waiter': 'n145h56-z_waiter',
    'zur:z_shop': 'n145h114-z_shop',
    'zur:z_front': 'n145h56-z_front',
    'zur:z_board': 'n145h114-z_board',
    'zur:z_window': 'n145h114-z_window',
    'zur:z_pass': 'n145h56-z_pass',
    'zur:z_conductor': 'n145h56-z_conductor',
    'zur:z_watch': 'n1217h107-z_watch',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_choc': 'n1217h107-z_choc',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_fondue': 'n1217h193-z_fondue',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_fneigh': 'n1217h193-z_fneigh',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_fbill': 'n1217h193-z_fbill',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_zone': 'n1217h131-z_zone',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_lost': 'n1217h131-z_lost',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_bfast': 'n1217h193-z_bfast',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_checkout': 'n1217h107-z_checkout',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_linden': 'n1217h123-z_linden',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_gross': 'n1217h131-z_gross',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_frau': 'n1217h123-z_frau',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_alley': 'n1217h116-z_alley',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_boat': 'n1217h123-z_boat',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_lake': 'n1217h116-z_lake',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_lindt': 'n1217h118-z_lindt',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_choc2': 'n1217h118-z_choc2',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_cheese': 'n1217h152-z_cheese',   # 2026-12-17 チューリッヒの話し相手19人
    'zur:z_quiet': 'n1217h170-z_quiet',   # 2026-12-17 チューリッヒの話し相手19人
    'lon:l_guide': 'n146h56-lon_guide',
    'lon:l_tube': 'n146h56-lon_tube',
    'lon:l_info': 'n146h56-lon_info',
    'lon:l_lug': 'n146h56-lon_lug',
    'lon:l_cafe': 'n146h56-lon_cafe',
    'lon:l_shop': 'n146h56-lon_shop',
    'lon:l_front': 'n146h56-lon_front',
    'lon:l_board': 'n146h56-lon_board',
    'lon:l_ck': 'n146h56-lon_ck',
    'lon:l_sec': 'n146h56-lon_sec',
    'bkk:b_immig': 'n152h56-immig',
    'bkk:b_guide': 'n152h56-guide',
    'bkk:b_tguide': 'n152h56-tguide',
    'bkk:b_driver': 'n152h56-driver',
    'bkk:b_rail': 'n152h114-rail',
    'bkk:b_pier': 'n152h114-pier',
    'bkk:b_cafe': 'n152h56-cafe',
    'bkk:b_front': 'n152h56-front',
    'bkk:b_ck': 'n152h56-ck',
    'bkk:b_tax': 'n152h114-tax',
    'bkk:b_sat': 'n152h56-sat',
    'lis:l_guide': 'n146h56-lis_guide',
    'lis:l_officer': 'n146h56-lis_officer',
    'lis:l_bag': 'n146h56-lis_bag',
    'lis:l_metro': 'n146h56-lis_metro',
    'lis:l_waiter': 'n146h56-lis_waiter',
    'lis:l_shop': 'n146h56-lis_shop',
    'lis:l_front': 'n146h56-lis_front',
    'lis:l_ck': 'n146h56-lis_ck',
    'lis:l_exit': 'n146h56-lis_exit',
    'lis:l_gate': 'n146h56-lis_gate',
    'fr_doh': 'fr19h96-doh',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-doh と同じ人物)
    'fr_rvn': 'fr19h84-rvn',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-rvn と同じ人物)
    'fr_ath': 'fr19h92-ath',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-ath と同じ人物)
    'fr_rom': 'fr19h91-rom',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-rom と同じ人物)
    'fr_zur': 'fr19h92-zur',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-zur と同じ人物)
    'fr_fra': 'fr19h92-fra',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-fra と同じ人物)
    'fr_lon': 'fr19h95-lon',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-lon と同じ人物)
    'fr_lis': 'fr19h92-lis',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-lis と同じ人物)
    'fr_nyc': 'fr19h95-nyc',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-nyc と同じ人物)
    'fr_hon': 'fr19h90-hon',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-hon と同じ人物)
    'fr_syd': 'fr19h92-syd',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-syd と同じ人物)
    'fr_sin': 'fr19h94-sin',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-sin と同じ人物)
    'fr_bkk': 'fr19h95-bkk',   # タスク159: 場面の絵は3ゾーンで整えた fr19(元の fr-bkk と同じ人物)
    'fr_nbo': 'fr19h108-nbo',   # タスク242: ナイロビの歌手(仮の絵)
    'fr_n_ath': 'w-front-man-suit-1',
    'fr_n_rom': 't-man-dashiki-front',
    'fr_n_zur': 'o-front-officer-green-1',
    'fr_n_fra': 't-woman-hijab-front',
    'fr_n_lon': 'w-front-man-suit-1',
    'fr_n_lis': 't-man-dashiki-front',
    'fr_n_nyc': 't-safari-front',
    'fr_n_hon': 't-woman-hijab-front',
    'fr_n_syd': 't-man-dashiki-front',
    'fr_n_sin': 'w-front-man-suit-1',
    'fr_n_bkk': 't-safari-front',
    'fr_n_rvn': 'o-front-woman-blonde-coat',
    # タスク139: 窓口・手荷物など npcS 以外の置き方で正式な絵が出る話者と、新しく絵が付いた話者(絵が読めないときの描画の登録は SPEAKER_CODE に残す)
    'hnd:desk_star': 'n139h114-desk_star',
    'hnd:desk_ow': 'n139h114-desk_ow',
    'nbo:officer': 'n139h56-officer',
    'nbo:officer2': 'n139h56-officer2',
    'nbo:bag_staff2': 'n139h56-bag_staff2',
    'doh:d_officer': 'n139h52-d_officer',
    'doh:d_officer2': 'n139h142-d_officer2',
    'doh:d_bag': 'n139h142-d_bag',
    'doh:d_sim': 'n139h74-d_sim',
    'doh:d_taxi': 'n139h74-d_taxi',
    # タスク144: スタッフ絵バッチ2。アテネ・ローマの8人は実写背景の絵(n144h…)が画面に出る。ロヴァニエミ21人はコード描画の背景に小さい絵(n144-)。登録は SPEAKER_CODE にも残す
    'rvn:r_officer': 'n144-r_officer',
    'rvn:r_officer2': 'n144-r_officer2',
    'rvn:r_bag': 'n144-r_bag',
    'rvn:r_skier': 'n144-r_skier',
    'rvn:r_info': 'n144-r_info',
    'rvn:r_wifi': 'n144-r_wifi',
    'rvn:r_stop': 'n144-r_stop',
    'rvn:r_driver': 'n144-r_driver',
    'rvn:r_santa': 'n250h145-r_santa',   # 2026-12-15: ビット感の背景に合わせた大きいサンタ(頭145px)。旧 n144-r_santa(31×45の点絵)は絵の場面では使わない
    'rvn:r_herder': 'n144-r_herder',
    'rvn:r_hfront': 'n153h114-guide',   # 2026-12-15: ホテルの部屋の絵の場面(ART.rhotel)の相手(男。最新mainの性別表に合わせた)
    'rvn:r_ck1': 'n139h114-desk_ow',   # 2026-12-15: チェックインカウンター(ART.rchk)の係員(男)
    'rvn:r_nguest': 'n131s-rvn-blanket',   # 2026-12-15: ホテルの部屋(ART.rhotel)の夜の旅行者(毛布の人)
    'rvn:r_ck2': 'n139h114-desk_star',   # 2026-12-15: となりのカウンターの係員(女)
    'rvn:r_sec1': 'n139h114-sec_n1',   # タスク250(2026-12-16): ロヴァニエミ背景4枚の室内サイズの係員(声の性別は絵と一致)
    'rvn:r_sec2': 'n139h114-sec_n2',   # タスク250(2026-12-16): ロヴァニエミ背景4枚の室内サイズの係員(声の性別は絵と一致)
    'rvn:r_shop1': 'n145h114-z_shop',   # タスク250(2026-12-16): ロヴァニエミ背景4枚の室内サイズの係員(声の性別は絵と一致)
    'rvn:r_shop2': 'n139h114-qr_checkin2',   # タスク250(2026-12-16): ロヴァニエミ背景4枚の室内サイズの係員(声の性別は絵と一致)
    'rvn:r_waiter1': 'n139h114-duty_staff',   # タスク250(2026-12-16): ロヴァニエミ背景4枚の室内サイズの係員(声の性別は絵と一致)
    'rvn:r_diner': 'n153h114-guide',   # タスク250(2026-12-16): ロヴァニエミ背景4枚の室内サイズの係員(声の性別は絵と一致)
    'rvn:r_gate1': 'n139h114-gate_agent',   # タスク250(2026-12-16): ロヴァニエミ背景4枚の室内サイズの係員(声の性別は絵と一致)
    'rvn:r_gate2': 'n139h114-gate_agent2',   # タスク250(2026-12-16): ロヴァニエミ背景4枚の室内サイズの係員(声の性別は絵と一致)
    'ath:a_tout': 'n144h56-a_tout',
    'ath:a_driver': 'n144h56-a_driver',
    'rom:m_tout': 'n144h56-m_tout',
    'rom:m_info': 'n144h56-m_info',
    'rom:m_rank': 'n144h56-m_rank',
    'rom:m_driver': 'n144h56-m_driver',
    'rom:m_pax': 'n144h52-m_pax',
    'rom:m_cond': 'n144h54-m_cond',
}

# ---- コード描画(PNGなし)の話者。値=(性別, 根拠 h/w/p) ----
SPEAKER_CODE = {
    'hnd:desk_star': ('f', 'h'),
    'hnd:desk_ow': ('m', 'h'),
    'nbo:officer': ('m', 'h'),
    'nbo:officer2': ('f', 'h'),
    'nbo:traveler': ('m', 'p'),
    'nbo:bag_staff2': ('f', 'h'),
    'nbo:lounge_guest': ('m', 'p'),
    'doh:d_officer': ('m', 'h'),
    'doh:d_officer2': ('f', 'h'),
    'doh:d_bag': ('m', 'p'),
    'doh:d_traveler': ('m', 'p'),
    'doh:d_sim': ('f', 'h'),
    'doh:d_sim2': ('f', 'h'),
    'doh:d_taxi': ('m', 'h'),
    'doh:d_metrop': ('m', 'p'),
    'hnd:desk_rtw': ('f', 'h'),
    'nbo:ev_runner': ('f', 'p'),
    'nbo:ev_wet': ('m', 'p'),
    'nbo:ev_phone': ('f', 'h'),
    'doh:d_metro': ('f', 'h'),
    'nbo:ev_ribbon': ('m', 'p'),
    'doh:c_young': ('m', 'h'),
    'doh:c_souv': ('m', 'h'),
    'doh:c_family': ('f', 'h'),
    'doh:c_break': ('f', 'h'),
    'doh:c_walker': ('f', 'p'),
    'doh:d_ck': ('f', 'h'),
    'doh:d_exit': ('m', 'h'),
    'doh:d_photo': ('f', 'p'),
    'doh:d_trainp': ('m', 'p'),
    'doh:lounge_guest': ('m', 'p'),
    'doh:d_gate': ('f', 'h'),
    'doh:d_seat': ('m', 'p'),
    'doh:ev_tourist': ('f', 'h'),
    'hnd:officer': ('m', 'h'),
    'hnd:sec_n1': ('f', 'x'),   # タスク225: 羽田の保安検査の係員。絵を外して声だけ(日本の空港スタッフの絵が届くまで)。性別は外す前の絵(o2-front-officer-blue=女性)のまま
    'hnd:gate_agent': ('f', 'h'),
    'hnd:gate_agent2': ('m', 'h'),
    'rvn:r_officer': ('m', 'h'),
    'rvn:r_officer2': ('f', 'h'),
    'rvn:r_bag': ('m', 'p'),
    'rvn:r_skier': ('m', 'h'),
    'rvn:r_info': ('f', 'h'),
    'rvn:r_wifi': ('f', 'p'),
    'rvn:r_stop': ('m', 'p'),
    'rvn:r_driver': ('m', 'h'),
    'rvn:r_santa': ('m', 'h'),
    'rvn:r_herder': ('m', 'h'),
    'rvn:r_family': ('f', 'h'),
    'rvn:r_hfront': ('m', 'h'),
    'rvn:r_nguest': ('m', 'p'),
    'rvn:r_ck1': ('m', 'h'),
    'rvn:r_ck2': ('f', 'h'),
    'rvn:r_sec1': ('m', 'h'),
    'rvn:r_sec2': ('f', 'h'),
    'rvn:r_shop1': ('f', 'p'),
    'rvn:r_shop2': ('m', 'p'),
    'rvn:r_waiter1': ('m', 'h'),
    'rvn:r_diner': ('m', 'p'),
    'rvn:r_gate1': ('f', 'h'),
    'rvn:r_gate2': ('m', 'h'),
    'ath:a_tout': ('m', 'w'),
    'ath:a_driver': ('m', 'h'),
    'ath:a_waiter2': ('m', 'v'),
    'ath:a_family': ('f', 'v'),
    'ath:a_bill': ('m', 'v'),
    'ath:a_acro': ('f', 'v'),
    'ath:a_guard': ('m', 'v'),
    'ath:a_view': ('m', 'v'),
    'ath:a_mdesk': ('f', 'v'),
    'ath:a_mcafe': ('f', 'v'),
    'ath:a_plaka': ('f', 'v'),
    'ath:a_cat': ('f', 'v'),
    'ath:a_lyca': ('m', 'v'),
    'ath:a_freddo': ('f', 'v'),
    'ath:a_olive': ('m', 'v'),
    'ath:a_fish': ('m', 'v'),
    'ath:a_flea': ('m', 'v'),
    'ath:a_bfast': ('f', 'v'),
    'ath:a_checkout': ('f', 'v'),
    'ath:a_roof': ('f', 'v'),
    'ath:a_metro2': ('m', 'v'),
    'rom:m_tout': ('m', 'w'),
    'rom:m_info': ('f', 'h'),
    'rom:m_rank': ('m', 'h'),
    'rom:m_driver': ('m', 'p'),
    'rom:m_pax': ('m', 'p'),
    'rom:m_cond': ('m', 'h'),
    'rom:m_trat': ('m', 'v'),
    'rom:m_neighbor': ('f', 'v'),
    'rom:m_bill': ('m', 'v'),
    'rom:m_barista': ('f', 'v'),
    'rom:m_bar2': ('f', 'v'),
    'rom:m_gelato2': ('m', 'g'),
    'rom:m_guide': ('m', 'v'),
    'rom:m_bfast': ('f', 'v'),
    'rom:m_checkout': ('m', 'v'),
    'rom:m_metro': ('m', 'v'),
    'rom:m_forum': ('f', 'v'),
    'rom:m_walk': ('f', 'v'),
    'rom:m_coin': ('m', 'v'),
    'rom:m_coin2': ('f', 'v'),
    'rom:m_mouth': ('m', 'v'),
    'rom:m_under': ('f', 'v'),
    'rom:m_keyhole': ('m', 'v'),
    'rom:m_market': ('m', 'v'),
    'rom:m_terrace': ('f', 'v'),
    'zur:z_watch': ('m', 'v'),
    'zur:z_choc': ('f', 'v'),
    'zur:z_fondue': ('m', 'v'),
    'zur:z_fneigh': ('f', 'v'),
    'zur:z_fbill': ('f', 'v'),
    'zur:z_zone': ('f', 'g'),
    'zur:z_lost': ('m', 'g'),
    'zur:z_bfast': ('f', 'v'),
    'zur:z_checkout': ('m', 'v'),
    'zur:z_linden': ('m', 'v'),
    'zur:z_gross': ('f', 'v'),
    'zur:z_frau': ('f', 'v'),
    'zur:z_alley': ('m', 'v'),
    'zur:z_boat': ('m', 'v'),
    'zur:z_lake': ('f', 'v'),
    'zur:z_lindt': ('m', 'v'),
    'zur:z_choc2': ('f', 'v'),
    'zur:z_cheese': ('m', 'v'),
    'zur:z_quiet': ('f', 'g'),
    'fra:f_baker2': ('f', 'v'),
    'fra:f_machine': ('f', 'v'),
    'fra:f_lost': ('m', 'v'),
    'fra:f_fruit': ('m', 'v'),
    'fra:f_wurst': ('f', 'v'),
    'fra:f_cheese': ('f', 'v'),
    'fra:f_tavern': ('m', 'v'),
    'fra:f_gruene': ('f', 'v'),
    'fra:f_bench': ('f', 'v'),
    'fra:f_tbill': ('m', 'v'),
    'fra:f_bfast': ('f', 'v'),
    'fra:f_checkout': ('m', 'v'),
    'fra:f_square': ('m', 'v'),
    'fra:f_stand': ('m', 'v'),
    'fra:f_bridge': ('f', 'v'),
    'fra:f_goethe': ('f', 'v'),
    'fra:f_museum': ('m', 'v'),
    'fra:f_tower': ('f', 'v'),
    'fra:f_deck': ('m', 'v'),
    'fra:f_night': ('f', 'v'),
    'lon:l_platform': ('f', 'v'),
    'lon:l_rain': ('m', 'v'),
    'lon:l_chippy': ('m', 'v'),
    'lon:l_pub': ('f', 'v'),
    'lon:l_kebab': ('m', 'v'),
    'lon:l_mdesk': ('f', 'v'),
    'lon:l_mlost': ('m', 'v'),
    'lon:l_tea': ('f', 'v'),
    'lon:l_bus': ('f', 'v'),
    'lon:l_cheese': ('f', 'v'),
    'lon:l_lead': ('m', 'v'),
    'lon:l_yeoman': ('m', 'v'),
    'lon:l_tbridge': ('f', 'v'),
    'lon:l_bigben': ('m', 'v'),
    'lon:l_park': ('f', 'v'),
    'lon:l_cab': ('m', 'v'),
    'lon:l_bfast': ('f', 'v'),
    'lon:l_out': ('m', 'v'),
    'lon:l_night': ('f', 'v'),
    'lis:l_card': ('f', 'v'),
    'lis:l_nata': ('f', 'v'),
    'lis:l_sardine': ('m', 'v'),
    'lis:l_market': ('m', 'v'),
    'lis:l_tins': ('f', 'v'),
    'lis:l_brk': ('f', 'v'),
    'lis:l_cko': ('m', 'v'),
    'lis:l_tram': ('m', 'v'),
    'lis:l_rider': ('f', 'v'),
    'lis:l_luzia': ('m', 'v'),
    'lis:l_castle': ('f', 'v'),
    'lis:l_fmuseum': ('f', 'v'),
    'lis:l_fado': ('m', 'v'),
    'lis:l_belem': ('f', 'v'),
    'lis:l_tower': ('m', 'v'),
    'lis:l_bridge': ('f', 'v'),
    'lis:l_ferry': ('m', 'v'),
    'lis:l_hill': ('f', 'v'),
    'lis:l_askme': ('f', 'v'),
    'lis:l_taxfree': ('m', 'v'),
    'nyc:n_cab': ('m', 'v'),
    'nyc:n_bagel': ('f', 'v'),
    'nyc:n_pizza': ('m', 'v'),
    'nyc:n_bell': ('m', 'v'),
    'nyc:n_brk': ('f', 'v'),
    'nyc:n_out': ('f', 'v'),
    'nyc:n_usher': ('m', 'v'),
    'nyc:n_box': ('f', 'v'),
    'nyc:n_church': ('m', 'v'),
    'nyc:n_lib': ('f', 'v'),
    'nyc:n_pooh': ('f', 'v'),
    'nyc:n_ferry': ('m', 'v'),
    'nyc:n_ranger': ('m', 'v'),
    'nyc:n_bridge': ('m', 'v'),
    'nyc:n_night': ('f', 'v'),
    'nyc:n_park': ('m', 'v'),
    'nyc:n_gct': ('f', 'v'),
    'nyc:n_welcome': ('f', 'v'),
    'nyc:n_gateag': ('f', 'v'),
    # 雑談・フリートーク(知らない人)。絵がまだ無いので声だけ先に決めた(国ごとに男女を交互に)
    'nbo:st_nbo': ('m', 's'),
    'doh:st_doh': ('m', 's'),
    'rvn:st_rvn': ('f', 's'),
    'ath:st_ath': ('f', 's'),
    'rom:st_rom': ('m', 's'),
    'zur:st_zur': ('f', 's'),
    'fra:st_fra': ('m', 's'),
    'lon:st_lon': ('f', 's'),
    'lis:st_lis': ('f', 's'),
    'nyc:st_nyc': ('m', 's'),
    'hnl:st_hnl': ('f', 's'),
    'syd:st_syd': ('m', 's'),
    'sin:st_sin': ('f', 's'),
    'bkk:st_bkk': ('f', 's'),
}

# ---- 声が固定の話者(絵の性別)。ルル=Ana / 先生=Thomas / 賢者=Alfie ----
FIXED = {'lulu': ('f', 'n'), 'eikai_teacher': ('m', 'n'), 'sage': ('m', 'n')}
import teacher_data   # タスク208: 先生30人(話者ID tch_f01〜tch_m15。名前から性別がわかる)
FIXED.update(teacher_data.gender_fixed())
BASIS = {'n': 'ファイル名・表示名が性別を示す', 'v': '絵を見て判断(はっきり)', 'g': '絵を見て判断(曖昧=推測)', 'h': 'コード描画の髪型(long=女・cap=男)',
         'w': '場面の表示名が性別を示す', 'p': 'コード描画で手がかり無し(pitchから推測)',
         'x': '絵を外した話者(外す前の絵の性別のまま。新しい絵が届くまで声だけ)',
         's': '雑談・フリートークの知らない人(絵がまだ無い。声だけ先に決めた)'}
GUESS = ('g', 'p')   # 推測で決めたもの(報告に一覧する)


def gender_of(key):
    """話者キー('国:話者ID' か 話者ID) → (性別 'f'/'m', 根拠, 絵のメモ)。登録が無ければ None。"""
    if key in FIXED: return FIXED[key][0], FIXED[key][1], '声が固定の話者'
    png = SPEAKER_ART.get(key)
    if png:
        g, b, memo = SPRITE_GENDER[png]
        return g, b, '%s: %s' % (png, memo)
    if key in SPEAKER_CODE:
        g, b = SPEAKER_CODE[key]
        return g, b, 'コード描画'
    return None


# ---- 2026-12-15のキング指摘: 絵の年齢。声の年齢感(docs/voice-assignment.md の「年齢感」)を絵に合わせるための登録 ----
# 絵が正本。白髪・白ひげ・しわなど、絵ではっきり年配と分かる人だけを登録する(キーは絵のファイル名)。登録された人は「落ち着いた」年齢感の声にする(voice_data.py の ELDER 処理)。
# 登録に無い人は、成人の中堅として扱う(この作品の絵に子どもはいない。2026-12-15に全234人の絵を目で見て確認)。
SPRITE_ELDER = {
    'n254h116-a_cat': '白髪でしわのあるおばあさん(杖)',
    'n254h154-a_flea': '白いひげの年配男性(ランタン)',
    'n1217h116-m_coin2': '白髪・しわのある年配の女性(泉のそばのおばあさん)',
    'n144-r_santa': '白ひげのサンタクロース',
    'n131-rvn-staff': '灰色の口ひげの年配男性',
    'n144-r_shop2': '白髪の年配男性',
    'n131-doh-cloth': '白いひげの年配男性',
    'n131-doh-dhow-captain': '灰色のひげの年配男性',
    'rvn-souvenir-keeper': 'しわのある年配の女性',
}


def age_of(key):
    """話者キー → 'old'(絵がはっきり年配) か None(成人の中堅)"""
    png = SPEAKER_ART.get(key)
    return 'old' if png in SPRITE_ELDER else None
