# -*- coding: utf-8 -*-
"""2026-12-22夜(キング実機・ドーハ本番): 会話の最後の、相手の「締めの一言」。

前: キングが最後の台詞を言い終えると、相手はどの人でも共通の相槌(Okay. / Got it. / Understood. / Very well. / Noted. …)から
    無作為に1つ言っていた。砕けた会話のあとに「Got it.」「Understood.」で終わり、硬く事務的で浮いていた
    (例: タクシー乗り場で「Thank you. Good night!」→「Got it.」/ SIMの列のとなりの人に「Thank you for your help.」→「Understood.」)。
後: 最後の番だけ、その人物と、キングの最後の台詞に合う締めを言う(場面ごとに1つ決まる = dl[場面]['fin'])。
    ・ドーハは人物メモ(docs/pm/deliverables/char1222-doha-haneda-report-v1.md)から1場面ずつ決めた(EXPLICIT)。
    ・ほかの都市は、人物の種類(審査官・係員・店の人・運転手・旅の人・先生)× キングの最後の台詞の種類(お礼・別れ・おやすみ・相手への願い)の表(RULES)。
      表に当てはまらない最後の台詞(33場面)は1場面ずつ決めた(EXPLICIT)。
    ・最後の相手がルルの場面は、相手の締めを言わない(すぐあとにルルの一言が来るので、ルルが2回続かない)。
    ・長さは増やさない: 締めは3語まで(前の相槌は1〜2語)。途中の番の相槌・相手の台詞・キングの台詞は変えていない。
対象外(今までどおり): 最後の番が選択肢(▶)・相手の一言(rep)で終わる場面 / チケット窓口と羽田(日本語の相槌 ja223) / 放送・機長(絵に出ない声)。
恒常テスト tests/test_fin1222.py。"""
import re, zlib

STIFF = ('got it', 'understood', 'very well', 'noted', 'certainly')   # 締めに使わない(硬い一言)
MAXWORDS = 3

THX = r"\b(thank|thanks|grazie|mahalo|obrigad[oa]|kiitos|shukran|asante|efharisto|danke|merci|khop khun|khob khun|cheers)\b"
BYE = r"(\b(bye|goodbye|see you|ciao|arrivederci|aloha|yassas|uf widerluege|a hui hou|sawasdee)\b|ma'al salaama)"
WISH = r"(have a |have an |enjoy your|enjoy the|good luck|buona giornata|buon viaggio|safe trip|safe flight|take care)"

def cue_type(c):
    c = c.lower().replace('\u2019', "'").replace('*', '')
    if c.strip().endswith('?'): return 'q'
    if re.search(r'good ?night', c): return 'night'
    if re.search(WISH, c): return 'wish'
    if re.search(BYE, c): return 'bye'
    if re.search(THX, c): return 'thanks'
    return 'other'

# 人物の種類(札 who の英語から)。上から順に当てる
ROLES = [
    ('ghost', r'announcement|captain|^pa\b|radio|tv|news|nhk|bbc|jazeera'),
    ('teacher', r'^teacher$'),
    ('officer', r'officer|immigration|customs|security|smartgate|quarantine|ticket checker|police'),
    ('driver', r'driver|taxi|boatman|mahout|tuk'),
    ('shop', r'clerk|shop|seller|vendor|stall|baker|cafe|coffee|barista|restaurant|taverna|trattoria|waiter|cashier|money changer|gelateria|bar staff|pub|kiosk|market|店員|屋台|duty.?free|deli|bagel|poke|shave ice|lei stand|tea room|pastry'),
    ('staff', r'staff|front desk|desk|crew|agent|guide|ranger|porter|valet|room service|concierge|lifeguard|volunteer|usher|keeper|係員|スタッフ|受付|attendant|check-in|information|lost and found|santa|elf|monk|instructor'),
]
def role_of(who, d=None):
    w = (who or '').lower()
    if d is not None and (d.get('school') or d.get('les242')): return 'teacher'
    for r, pat in ROLES:
        if re.search(pat, w): return r
    return 'peer'   # 旅の人・となりの人・地元の人・友達

# 締めの表: RULES[人物の種類][最後の台詞の種類] = 候補(場面の名前から決まる1つを使う。相手の直前の台詞と同じ言葉になる候補は飛ばす)
RULES = {
    'officer': {'thanks': ["You're welcome.", "Go ahead."], 'bye': ["Goodbye.", "Safe travels."], 'night': ["Good night."], 'wish': ["You too.", "Thank you."]},
    'staff':   {'thanks': ["My pleasure.", "You're welcome.", "Anytime."], 'bye': ["Take care.", "Goodbye!", "See you."], 'night': ["Good night.", "Sleep well."], 'wish': ["You too.", "And you."]},
    'shop':    {'thanks': ["Enjoy!", "My pleasure!", "Come again!"], 'bye': ["See you!", "Come again!", "Bye-bye!"], 'night': ["Good night!"], 'wish': ["You too!", "Thanks, you too!"]},
    'driver':  {'thanks': ["No problem!", "Anytime!"], 'bye': ["Take care!", "Bye!"], 'night': ["Good night!"], 'wish': ["You too!", "Thanks, you too!"]},
    'peer':    {'thanks': ["Anytime!", "No problem!", "Of course!"], 'bye': ["See you!", "Bye!", "Take care!"], 'night': ["Good night!", "Sleep well!"], 'wish': ["You too!", "Thanks, you too!"]},
    'teacher': {'thanks': ["Anytime!", "My pleasure!"], 'bye': ["See you!", "Bye for now!"], 'night': ["Good night!"], 'wish': ["You too!"], 'other': ["That's right!", "Well done!", "Good job!"]},
}
# その土地の言い方(台本にすでに出ている言葉だけ): 都市の頭3文字 → {(種類の組, 最後の台詞の種類): 候補}
LOCAL = {
    'syd': {'thanks': ["No worries!"]},          # オーストラリア
    'lon': {'thanks': ["No worries!", "Cheers!"]},
    'hnl': {'bye': ["Aloha!"]}, 'hon': {'bye': ["Aloha!"]},
    'rom': {'bye': ["Ciao!"]},
}
LOCAL_ROLES = ('shop', 'driver', 'peer')

# 1場面ずつ決めた締め('' = 言わない)
EXPLICIT = {
    # ---- ドーハ(人物メモから) ----
    'doh_immig1': "Next.",                  # 表情を変えない係官。最後の一言だけ少し人間 → すぐ仕事に戻る
    'doh_immig2': "You too. Next!",         # きびきび
    'doh_bag1': "Anytime, sir!",            # 研修を終えたばかりで張りきっている。sir をつける
    'doh_bag2': "Good night!",     # 仕事帰りでつかれた住民
    'doh_sim1': "Enjoy Doha!",              # 自信家の店員。売れてご機嫌
    'doh_sim2': "Anytime!",                 # 世話好きな列のとなりの人(前は Understood.)
    'doh_taxi': "Good night, sir.",         # 夜勤の終わりの係員。短く誠実(前は Got it.)
    'doh_metro': "No problem!",             # 電車に乗りこみながら
    'doh_ev_f2_customs': "Good night.",     # 無表情
    'doh_city_t2': "Good, good.",           # のんびりしたおじいさん。くり返す
    'doh_city_t1': "Then come early!",      # 陽気で押しの強いお茶の屋台
    'doh_city_t3': "No worries!",           # 気楽な若者(口ぐせ)
    'doh_city_h1': "Good night.",           # 完ぺき主義の夜のフロント
    'doh_city_h2': "You'll love it!",       # 食通で話好き
    'doh_city_s1': "Shukran, my friend!",   # 商売を芝居として楽しむ3代目
    'doh_city_s2': "No hurry.",             # 静かで上品(口ぐせ)
    'doh_city_s3': "Goodbye, my friend!",   # 大げさな値切りの芝居
    'doh_city_r1': "Coming, coming!",       # 9番のテーブルに呼ばれて去る
    'doh_city_r2': "Take more, take!",      # もてなし好きの家族(Take, take)
    'doh_city_r3': "Good night, sir.",      # 誠実な年配の店員
    'doh_city_h3': "Have another one!",     # アドバイス好きの旅の先輩
    'doh_city_h4': "Don't lose it!",        # 冗談の多い朝のフロント(引換券の話)
    'doh_city_c1': "My pleasure!",          # 写真好き
    'doh_city_c2': "Sit down, please!",     # 陽気、でも安全にはまじめ
    'doh_city_c3': "Thank you! Bye-bye!",   # 緊張しつつ勇気を出した学生
    'doh_dep_checkin': "Safe travels!",     # テキパキ
    'doh_dep_passport': "Goodbye.",         # 無表情
    'doh_dep_bear': "You too! Bye!",        # 子ども連れのお父さん
    'doh_dep_train': "Bye-bye!",            # ほっとした乗りあわせた人
    'doh_dep_orchard': "Mm... thanks.",     # ねむい
    'doh_dep_lounge': "Anytime!",           # 世話好きな旅人
    'doh_dep_gate': "You're welcome.",      # 落ち着いている
    'doh_dep_plane': "Mm. Good.",           # 言葉が少ないフィンランドの人
    'doh_ev_k_ribbon': "See you!",
    'doh_x_apt_karak': "Enjoy it hot!",     # カラクはいつも熱いまま
    'doh_x_apt_sim': "You're welcome!",
    'doh_x_apt_metro': "Goodbye! Red Line!",  # 「忘れないで、レッドライン」
    'doh_x_apt_gate': "Goodbye!",
    'doh_cafe242': "See you, friend!", 'doh_cafe242b': "See you, friend!", 'doh_cafe242r': "See you, friend!",
    # ---- ほかの都市: 表に当てはまらない最後の台詞 ----
    'sage_2': "Good. Go well.",
    'nbo_sim2': "Enjoy Kenya!",
    'nbo_sec1': "Thank you, sir.",
    'nbo_ev_d_lulu': "",                    # 戻ってきたルルとのやりとりで終わる
    'nbo_ev_feed': "Exactly!",
    'nbo_eikaiwa1': "Wonderful!",
    'rvn_hotel2': "Deal!",
    'rom_x_mouth_truth': "Good luck, Lulu!",
    'zur_bahnhofstrasse': "With pleasure.",
    'zur_hotel_breakfast': "Coming right up!",
    'zur_x_lake_swim': "Me too.",
    'zur_x_lindt_museum': "Enjoy the visit!",
    'zur_x_market_cheese': "Exactly!",
    'fra_cafe1': "Coming right up!",
    'fra_x_roemer_square': "Very good!",
    'fra_x_goethe_house': "Thank you. Enjoy!",
    'fra_x_main_tower_deck': "Thanks a lot!",
    'lon_fish_chips': "Lovely! Cheers!",
    'lon_x_afternoon_tea': "Quite right!",
    'lis_shop1': "Of course!",
    'lis_nata': "Never enough!",
    'lis_x_tram_ride': "Hold on tight!",
    'nyc_taxi_ride': "That's New York!",
    'nyc_bagel': "Next!",
    'nyc_x_aladdin_win': "Have fun!",
    'nyc_x_liberty_ferry': "Beautiful, right?",
    'nyc_x_liberty_island': "Glad to hear!",
    'hnl_x_shower': "That's it! Aloha!",
    'syd_ev_dateline': "No worries, mate!",
    'bkk_dep_gate1': "Safe trip home!",
}













# 2026-12-23(キング「会話の厚みを残りの都市へ横展開」): 都市ごとの人物メモ(docs/pm/deliverables/char-rollout-<都市>-v1.md)から、1場面ずつ決めた締め。
# EXPLICIT のあとに重ねる(同じ場面は、こちらが勝つ)。3語まで・硬い一言なし(test_fin1222)。
CHAR1223 = {
    # ---- ロヴァニエミ ----
    'rvn_immig1': 'Next, please.',
    'rvn_immig2': 'You too.',
    'rvn_bag1': 'Good night.',
    'rvn_bag2': 'Moi moi.',
    'rvn_lobby1': 'Good luck.',
    'rvn_lobby2': 'Slowly, slowly.',
    'rvn_wifi2': 'Good night!',
    'rvn_bus1': 'You too.',
    'rvn_bus2': 'Good night.',
    'rvn_village1': 'Go on, then.',
    'rvn_village2': 'Moi moi.',
    'rvn_post1': 'Merry Christmas.',
    'rvn_post2': "I'll need it.",
    'rvn_santa1': 'Ho ho ho.',
    'rvn_santa2': 'Goodbye, friends.',
    'rvn_reindeer1': 'They liked you.',
    'rvn_reindeer2': 'We will.',
    'rvn_hotel1': 'Look up.',
    'rvn_hotel2': 'Deal.',
    'rvn_checkin1': 'Safe travels.',
    'rvn_checkin2': 'I hope so.',
    'rvn_sec1': 'Goodbye.',
    'rvn_sec2': 'Pretty globe.',
    'rvn_shop1': 'Good. This way.',
    'rvn_shop2': "We'll be here.",
    'rvn_ahkio1': 'Tastes better, too.',
    'rvn_ahkio2': 'Thanks. I will.',
    'rvn_gate1': "Good. We'll wait.",
    'rvn_gate2': 'Take care.',
    'rvn_x_apt_atm': 'Take care.',
    'rvn_x_apt_warm': 'Hat on, okay?',
    'rvn_x_apt_express': 'Hold on tight.',
    'rvn_x_apt_delay': 'Sorry again.',
    # ---- アテネ ----
    'ath_immig1': 'Next!',
    'ath_immig2': 'Yassas.',
    'ath_taxi1': 'Anytime, my friend.',
    'ath_transit1': 'Bye now.',
    'ath_transit2': 'Bye! Thank you!',
    'ath_cafe1': 'See you tomorrow!',
    'ath_cafe2': 'Parakalo! Enjoy!',
    'ath_cafe3': 'Bye, bye!',
    'ath_cafe4': 'Yassas, my friends.',
    'ath_shop1': 'Come back!',
    'ath_hotel1': 'Sleep well!',
    'ath_hotel2': "Isn't it?",
    'ath_hotel3': 'Take care!',
    'ath_checkin1': 'Good luck!',
    'ath_depimmig1': 'Next, please!',
    'ath_gate1': 'My pleasure.',
    'ath_x_acro_ticket': 'Watch your step!',
    'ath_x_acro_guard': 'Slowly, slowly.',
    'ath_x_acro_view': 'Ha, I will!',
    'ath_x_museum_desk': "You're welcome.",
    'ath_x_museum_cafe': 'Rest, rest.',
    'ath_x_plaka_walk': 'Wish me luck!',
    'ath_x_anafi_cat': 'He likes you.',
    'ath_x_lyca_sunset': 'You too, friends!',
    'ath_x_market_olive': 'See you soon!',
    'ath_x_market_fish': 'Enjoy the fish!',
    'ath_x_mona_flea': 'Take your time!',
    'ath_x_coffee_freddo': 'It is. Enjoy!',
    'ath_x_hotel_roof': 'Sweet dreams.',
    'ath_x_apt_mastiha': 'Parakalo!',
    'ath_x_apt_exitone': 'Parakalo.',
    'ath_x_apt_rail': 'Yassas!',
    'ath_x_apt_gate': 'Goodbye now.',
    # ---- ローマ ----
    'rom_bag1': 'Go, go!',
    'rom_info1': 'Prego!',
    'rom_taxi1': 'Andiamo!',
    'rom_train1': 'Prego, prego.',
    'rom_cafe1': 'Coming right up!',
    'rom_shop1': 'Lucky friend!',
    'rom_hotel1': 'Buonanotte, buonanotte.',
    'rom_dep_ticket1': 'Prego. Next!',
    'rom_dep_platform1': 'Watch the board!',
    'rom_dep_train1': 'Buon viaggio.',
    'rom_trat_1': 'Not for long!',
    'rom_trat_neighbor': 'Thanks! Ciao!',
    'rom_trat_bill': 'Grazie a voi!',
    'rom_bar_standing': 'Prego. Ciao!',
    'rom_bar_coperto': "Isn't it?",
    'rom_trevi_gelato': 'Tastes better, too!',
    'rom_colo_guide': 'Ciao, ciao!',
    'rom_hotel_breakfast': 'Buona giornata!',
    'rom_hotel_checkout': 'Our pleasure.',
    'rom_metro_validate': 'Prego. Ciao.',
    'rom_x_forum_view': 'Enjoy the light.',
    'rom_x_evening_walk': 'Ciao, ciao!',
    'rom_x_trevi_coin': 'See you here!',
    'rom_x_mouth_truth': 'Good luck, Lulu!',
    'rom_x_underground': 'It always is.',
    'rom_x_keyhole': 'No problem.',
    'rom_x_market_testaccio': 'Buon appetito!',
    'rom_x_hotel_terrace': 'Sweet dreams.',
    'rom_x_apt_panella': 'Arrivederci!',
    'rom_x_apt_vergnano': 'Prego. Ciao!',
    'rom_x_apt_express': 'Prego, prego.',
    'rom_x_apt_gate': 'Safe travels.',
    # ---- チューリッヒ ----
    'zur_arr1': 'Bitte. Ade!',
    'zur_locker1': "Don't lose it.",
    'zur_tram1': 'Good plan.',
    'zur_info1': 'Remember: Gleis.',
    'zur_cafe1': 'Our little secret.',
    'zur_shop1': "I'll be here.",
    'zur_hotel1': 'Sleep well.',
    'zur_dep_board1': 'Good. Safe trip.',
    'zur_dep_ticket1': 'Bitte. Gute Reise.',
    'zur_dep_train1': 'Pleasant journey.',
    'zur_bahnhofstrasse': "He'll love it.",
    'zur_bahnhofstrasse_choc': 'Enjoy them slowly.',
    'zur_fondue_1': 'Enjoy your fondue.',
    'zur_fondue_neighbor': 'Right? Enjoy!',
    'zur_fondue_bill': 'Good night. Ade.',
    'zur_tram_ticket': 'Sure. Ade!',
    'zur_tram_lost': 'Good luck.',
    'zur_hotel_breakfast': 'Coming right up.',
    'zur_hotel_checkout': 'Uf Widerluege.',
    'zur_x_lindenhof': 'Mine too.',
    'zur_x_grossmunster': 'Go slowly.',
    'zur_x_fraumunster': 'Every time.',
    'zur_x_altstadt_alley': 'Ade, you two!',
    'zur_x_lake_boat': 'All aboard!',
    'zur_x_lake_swim': 'Me too.',
    'zur_x_lindt_museum': "Doesn't it?",
    'zur_x_market_cheese': 'Exactly.',
    'zur_x_hotel_night_quiet': 'You too.',
    'zur_x_apt_circle': 'Safe travels.',
    'zur_x_apt_wifi': 'Ade!',
    'zur_x_apt_train': 'Enjoy Zurich.',
    'zur_x_apt_gate': 'Bitte schön.',
    # ---- フランクフルト ----
    'fra_arr1': 'Enjoy Frankfurt.',
    'fra_bakery1': 'You too. Bye.',
    'fra_bakery_2': "Enjoy. It's warm.",
    'fra_cafe1': 'Two. Coming up.',
    'fra_dep_board1': "That's my job.",
    'fra_dep_ticket1': 'Good. Safe travels.',
    'fra_dep_train1': "You're welcome.",
    'fra_hotel1': 'Sleep well.',
    'fra_hotel_breakfast': 'It is. Enjoy.',
    'fra_hotel_checkout': 'Goodbye. Remember: Brussels.',
    'fra_info1': 'It should be.',
    'fra_kleinmarkt_1': 'Come back soon.',
    'fra_kleinmarkt_cheese': 'Good. Enjoy it.',
    'fra_kleinmarkt_wurst': 'Hot. Careful.',
    'fra_sachs_apple': 'Take your time.',
    'fra_sachs_bill': 'Good night. Tschüss.',
    'fra_sachs_gruene': 'Enjoy. Seven herbs.',
    'fra_sachs_neighbor': 'Cheers. Come back.',
    'fra_shop1': 'Enjoy the gift.',
    'fra_tram1': 'No problem.',
    'fra_tram_lost': "It's nothing.",
    'fra_tram_ticket': 'My turn now.',
    'fra_x_apt_esim': 'Bitte schön.',
    'fra_x_apt_platform': 'Go, go. Bye.',
    'fra_x_apt_skyline': 'Bitte. Goodbye.',
    'fra_x_apt_stations': "You're welcome.",
    'fra_x_eisernersteg': 'Enjoy the walk.',
    'fra_x_goethe_house': 'Thank you. Enjoy.',
    'fra_x_hotel_night_skyline': 'Sleep well.',
    'fra_x_main_tower_deck': 'Great. Thank you.',
    'fra_x_main_tower_ticket': 'You should be.',
    'fra_x_museum_embankment': 'Enjoy your visit.',
    'fra_x_roemer_square': 'Correct. Well done.',
    # ---- ロンドン ----
    'lon_arr1': 'Off you go.',
    'lon_tube1': 'Mind the gap.',
    'lon_info1': 'Safe travels.',
    'lon_luggage1': "Don't lose it.",
    'lon_cafe1': 'Enjoy the show.',
    'lon_shop1': 'There you go.',
    'lon_hotel1': 'Very good.',
    'lon_dep_board1': 'Safe flight.',
    'lon_dep_ticket1': 'Enjoy Lisbon.',
    'lon_dep_gate1': 'Next, please.',
    'lon_tube_lost': 'Anytime, love.',
    'lon_info_rain': 'Mind the puddles.',
    'lon_fish_chips': 'Told you. Cheers.',
    'lon_pub_order': 'Grab it, quick.',
    'lon_kebab': 'Enjoy, mate.',
    'lon_borough_cheese': 'Come back soon.',
    'lon_leadenhall': 'Not too many.',
    'lon_hotel_breakfast': "That's the idea.",
    'lon_hotel_checkout': 'Our pleasure.',
    'lon_x_museum_ticket': 'Have fun.',
    'lon_x_museum_lost': 'Happy exploring.',
    'lon_x_big_ben': 'Tell your friends.',
    'lon_x_tower_ravens': 'Wise choice.',
    'lon_x_tower_bridge': 'Bye now.',
    'lon_x_taxi': 'Cheers, then.',
    'lon_x_afternoon_tea': 'So do we.',
    'lon_x_hotel_night_tea': "It's no trouble.",
    'lon_x_apt_trains': 'Cheers, bye.',
    'lon_x_apt_express': 'Cheers.',
    'lon_x_apt_layover': 'Watch the clock.',
    'lon_x_apt_final': 'Go, go.',
    # ---- リスボン ----
    'lis_immig1': 'Good luck.',
    'lis_immig2': 'Enjoy Portugal.',
    'lis_bag1': 'Not at all.',
    'lis_metro1': 'Enjoy the city.',
    'lis_metro_card': 'Good. Enjoy Lisbon.',
    'lis_x_arr_info': 'Have fun.',
    'lis_x_apt_craft': 'Take care.',
    'lis_x_apt_pastry': 'Tastes even better.',
    'lis_x_apt_metro': 'See you around.',
    'lis_cafe1': 'Two, coming.',
    'lis_shop1': 'With pleasure.',
    'lis_hotel1': 'It is, yes.',
    'lis_nata': 'Never is.',
    'lis_sardines': 'Until June, then.',
    'lis_market': 'Try everything.',
    'lis_tinned_fish': 'Here you are.',
    'lis_hotel_breakfast': 'Bom dia.',
    'lis_hotel_checkout': 'Our pleasure.',
    'lis_x_tram_ticket': 'Here we go.',
    'lis_x_tram_ride': 'So do I.',
    'lis_x_view_luzia': 'Go slowly, friends.',
    'lis_x_castle_peacock': "He'll survive.",
    'lis_x_fado_museum': 'With your heart.',
    'lis_x_fado_house': 'Nobody does.',
    'lis_x_belem_nata': 'Our little secret.',
    'lis_x_belem_tower': 'Glad to hear.',
    'lis_x_river_bridge': "Isn't it?",
    'lis_x_river_ferry': 'I think so.',
    'lis_x_dep_taxfree': 'Good. Safe travels.',
    'lis_dep_checkin1': 'Good. Boa viagem.',
    'lis_dep_exit1': 'Goodbye. Next, please.',
    'lis_dep_gate1': 'Come back soon.',
    'lis_x_apt_gate': 'Bye now.',
    # ---- ニューヨーク ----
    'nyc_immig1': 'You too.',
    'nyc_bag1': 'Smart. Go ahead.',
    'nyc_customs1': 'Next, please.',
    'nyc_taxi1': 'Take care. Next!',
    'nyc_cafe1': 'Coming right up.',
    'nyc_shop1': "Who doesn't? Bye!",
    'nyc_hotel1': 'Enjoy your stay.',
    'nyc_dep_board1': 'Easy, right?',
    'nyc_dep_ticket1': 'Good. Next, please.',
    'nyc_dep_gate1': 'Anytime. Next!',
    'nyc_taxi_ride': "That's New York.",
    'nyc_bagel': 'Next!',
    'nyc_pizza': 'Best in town.',
    'nyc_hotel_edison': 'Everybody does.',
    'nyc_hotel_breakfast': 'Anytime, folks.',
    'nyc_hotel_checkout': 'Lucky you. Aloha!',
    'nyc_x_aladdin_win': 'Have a blast.',
    'nyc_x_gospel': "That's the spirit.",
    'nyc_x_library_pooh': 'It sure is.',
    'nyc_x_liberty_ferry': 'Every single time.',
    'nyc_x_liberty_island': 'Nobody does.',
    'nyc_x_brooklyn_bridge': 'Enjoy the walk.',
    'nyc_x_arr_welcome': "That's my job.",
    'nyc_x_dep_group': 'Aloha. Enjoy Hawaii.',
    'nyc_x_apt_airtrain': 'See ya.',
    'nyc_x_apt_subway': 'Bye now.',
    'nyc_x_apt_terminal': 'Take care.',
    'nyc_x_apt_fast': 'Bye! Next!',
    # ---- ホノルル ----
    'hnl_form1': 'You bet. Aloha.',
    'hnl_bag1': 'Take care, dear.',
    'hnl_lei1': 'Fresh, yeah? Aloha.',
    'hnl_trolley1': 'Anytime. Aloha.',
    'hnl_cafe1': 'One rainbow, coming!',
    'hnl_shop1': 'You too. Aloha.',
    'hnl_hotel1': 'Mahalo to you.',
    'hnl_dep_board1': 'Bye, teacher!',
    'hnl_dep_ticket1': 'Enjoy Sydney. Aloha.',
    'hnl_dep_gate1': 'Next, please.',
    'hnl_poke': 'Shoots. Enjoy, yeah?',
    'hnl_super_snorkel': 'Happy snorkeling!',
    'hnl_hotel_checkout': 'Come back soon.',
    'hnl_x_shower': "That's the spirit.",
    'hnl_x_apt_market': 'Aloha, aloha.',
    'hnl_x_apt_plate': 'They taste better.',
    'hnl_x_apt_skyline': 'Have fun!',
    'hnl_x_apt_delay': 'Safe travels.',
    # ---- シドニー ----
    'syd_ev_dateline': "That's the spirit.",
    'syd_immig1': 'See ya.',
    'syd_immig2': 'No dramas.',
    'syd_quarantine1': 'Take care.',
    'syd_train1': 'Cheers.',
    'syd_cafe1': 'Enjoy the ride.',
    'syd_shop1': 'Bye, you two.',
    'syd_hotel1': 'Catch you later.',
    'syd_hotel_checkout': 'Anytime. Bye!',
    'syd_dep_checkin1': 'My pleasure.',
    'syd_dep_exit1': 'Come back soon.',
    'syd_dep_gate1': 'Bye now!',
    'syd_x_flags': 'Swim safe.',
    'syd_x_apt_link': 'Safe travels.',
    'syd_x_apt_stitch': 'Enjoy your coffee.',
    'syd_x_apt_dutyfree': 'Take care!',
    'syd_x_apt_queue': 'See you.',
    # ---- シンガポール ----
    'sin_immig1': 'Off you go.',
    'sin_immig2': 'Enjoy Singapore.',
    'sin_customs1': 'Next, please.',
    'sin_mrt1': 'Bye-bye.',
    'sin_hawker1': 'See you!',
    'sin_street1': 'You too!',
    'sin_hotel1': 'Enjoy choosing.',
    'sin_dep_checkin1': 'Happy travels.',
    'sin_dep_board1': 'Early is best.',
    'sin_dep_gate1': 'Safe flight.',
    'sin_x_apt_checkin': 'Bye now!',
    'sin_x_apt_foodstreet': 'Enjoy, enjoy!',
    'sin_x_apt_mrt': 'Have fun.',
    'sin_x_apt_vortex': 'My pleasure!',
    'sin_x_katong': 'Eat well!',
    'sin_x_mrt_ride': 'Same here.',
    # ---- バンコク ----
    'bkk_immig1': 'Enjoy Thailand.',
    'bkk_immig2': 'Yes, like that!',
    'bkk_taxi1': 'Okay, okay. Meter.',
    'bkk_rail1': 'Enjoy the city.',
    'bkk_street1': 'Enjoy Wat Arun!',
    'bkk_cafe1': 'Enjoy, enjoy!',
    'bkk_hotel1': 'See you later.',
    'bkk_dep_checkin1': 'Last one? Congratulations!',
    'bkk_dep_tax1': 'Next, please.',
    'bkk_dep_gate1': 'Then, welcome home.',
    'bkk_x_apt_food': 'Khop khun ka!',
    'bkk_x_apt_gate': 'Sawasdee krap.',
    'bkk_x_apt_luggage': 'Have fun!',
    'bkk_x_apt_shuttle': 'Bye-bye!',
    # ---- ナイロビ ----
    'nbo_immig1': 'Next, please.',
    'nbo_immig2': 'Go ahead, enjoy.',
    'nbo_bag1': 'Asante, my dear!',
    'nbo_bag2': 'You too!',
    'nbo_sim1': 'Enjoy M-Pesa!',
    'nbo_sim2': 'Enjoy Kenya!',
    'nbo_taxi1': 'Enjoy Nairobi!',
    'nbo_taxi2': "Let's go!",
    'nbo_java1': 'Enjoy your latte!',
    'nbo_java2': 'Anytime, my friend!',
    'nbo_art1': 'Enjoy, enjoy!',
    'nbo_art2': 'Safe travels!',
    'nbo_lounge1': 'My pleasure.',
    'nbo_lounge2': 'Ha! Nice accent!',
    'nbo_duty1': 'Asante sana!',
    'nbo_duty2': 'You too!',
    'nbo_gate1': 'Bye for now!',
    'nbo_gate2': 'Come back again!',
    'nbo_checkin1': 'See you again!',
    'nbo_checkin2': 'Sorry for that!',
    'nbo_sec1': 'No rush.',
    'nbo_sec2': 'You too!',
    'nbo_plane1': 'Enjoy the flight.',
    'nbo_plane2': 'Enjoy your tea.',
    'nbo_safari': 'Shh. My pleasure.',
    'nbo_market': 'Come back soon!',
    'nbo_ev_f1_ribbon': 'Enjoy Doha!',
}
EXPLICIT.update(CHAR1223)

def _last(d):
    L = d.get('lines') or []
    pr = [(L[i], L[i + 1]) for i in range(0, len(L) - 1, 2) if 'n' in L[i] and 'y' in L[i + 1]]
    return pr[-1] if pr else None

def _key(s): return re.sub(r'[^a-z ]', '', s.lower()).strip()

def pick(vid, d):
    """場面 d の締め。None = 決めない(今までどおり) / '' = 言わない / 文字列 = その一言"""
    lp = _last(d)
    if not lp: return None
    n, y = lp
    if y.get('opts') or y.get('rep') or y.get('diag') or d.get('win') or d.get('ja') or d.get('camp78') or d.get('box'): return None
    if (n.get('cx') or {}).get('sp') == 'lulu' or d.get('sp') == 'lulu' or (d.get('who') or '') == 'Lulu': return ''   # 最後の相手がルル
    if vid in EXPLICIT: return EXPLICIT[vid]
    role = role_of(d.get('who'), d)
    if role == 'ghost': return None
    t = cue_type(y.get('y') or '')
    if re.search(r'_ft$', vid): return "Thanks!"                 # 「ごいっしょしても？」→「どうぞ、すわって」→「ありがとう！」
    cands = list(RULES[role].get(t) or [])
    if role == 'staff' and t == 'bye' and re.search(r'_dep_|gate|checkin|board|plane|_x_apt_.*(gate|delay)', vid): cands = ["Safe travels."] + cands   # 出発の場面の係員
    loc = LOCAL.get(vid.split('_')[1][:3] if vid.startswith('fr_') else vid[:3], {})
    if role in LOCAL_ROLES and t in loc: cands = loc[t] + cands
    if not cands: return None
    said = _key(n.get('n') or '')
    ok = [c for c in cands if _key(c) and _key(c) not in said and _key(c.split('.')[0].split('!')[0]) not in said] or cands
    return ok[zlib.crc32(vid.encode()) % len(ok)]

def apply(dl):
    """dl の各場面に fin を足す。返り値 = {場面: 締め}(報告・テスト用)"""
    out = {}
    for vid, d in dl.items():
        f = pick(vid, d)
        if f is None: continue
        assert len(f.split()) <= MAXWORDS, (vid, f)
        assert not any(s in f.lower() for s in STIFF), (vid, f)
        d['fin'] = f; out[vid] = f
    return out
