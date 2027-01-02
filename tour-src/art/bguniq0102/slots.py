# -*- coding: utf-8 -*-
"""場所ごとの背景の置き場(スロット)と、人物の立ち位置・おちゃへの説明。PIL を使わない(build.py から読む)。
U(キー, 絵の名前, '場面id..', キングのx, {話者: 絵 か (絵, x[, 足もと, 幅])}, clerk=(x, 頭の上, 天板の線, {話者: 倍率}), strips=重ねる板)
V(キー, 絵の名前, '場面id..', 今のARTのキー) = 立ち位置は今の絵のまま
絵の名前に -bit.png をつけたファイルを tour/assets/art/ に置くと入る。DOC = キー: (優先, 場所, 要る絵, 下絵写真のキー)"""


def honolulu(U, V):
    P = lambda n, x, by=845, sw=70: ('n150h56-' + n, x, by, sw)
    U('uhnlboard', 'honolulu-dep-board', 'hnl_dep_board1', 848, {'h_board': P('h_board', 1130)})
    U('uhnlcheck', 'honolulu-checkin', 'hnl_dep_ticket1', 848, {'h_ticket': 'n150h56-h_ticket', 'h_return': 'w-front-man-dashiki'}, clerk=(1140, 418, 598, {'h_ticket': 2.5, 'h_return': 2.5}))
    U('uhnltsa', 'honolulu-tsa', 'hnl_dep_gate1', 960, {'h_tsa': P('h_tsa', 1200)})
    U('uhnlagri', 'honolulu-agri', 'hnl_form1', 1000, {'h_agri': 'n150h56-h_agri'}, clerk=(700, 468, 648, {'h_agri': 2.5}))
    U('uhnlbag', 'honolulu-baggage', 'hnl_bag1', 848, {'h_bagst': P('h_bagst', 1130)})
    U('uhnllei', 'honolulu-lei-stand', 'hnl_lei1', 560, {'h_lei': 'n150h56-h_lei'}, clerk=(1000, 420, 600, {'h_lei': 2.5}))
    U('uhnlbus', 'honolulu-bus-stop', 'hnl_trolley1', 250, {'h_bus': P('h_bus', 430, 760, 79), 'h_rent': ('o-front-officer-blue', 430, 760)}, by=775, gap=None)      # 絵の下のほうは車道なので、バスの左の歩道に立つ
    U('uhnlsky', 'honolulu-skyline', 'hnl_x_apt_skyline', 700, {'h_bus': P('h_bus', 960, 850, 79)}, by=850)      # 車道ではなく歩道の帯に立つ


def singapore(U, V):
    P = lambda n, x, by=845, sw=70: ('n153h56-' + n, x, by, sw)
    U('usinegate', 'singapore-egates', 'sin_immig2', 848, {'sg_lane': P('lane', 1130)})
    U('usincust', 'singapore-customs', 'sin_customs1', 560, {'sg_cust': 'n153h56-cust'}, clerk=(920, 366, 546, {'sg_cust': 2.5}))
    U('usinmrt', 'singapore-airport-mrt', 'sin_mrt1', 920, {'sg_mrt': 'n153h56-mrt'}, clerk=(1330, 384, 564, {'sg_mrt': 2.5}))
    U('usinpass', 'singapore-mrt-passage', 'sin_x_apt_mrt', 600, {'sg_mrt': P('mrt', 880)})
    U('usincheck', 'singapore-checkin', 'sin_dep_checkin1', 400, {'sg_check': 'n153h114-check'}, clerk=(575, 390, 570, {'sg_check': 1.25}))
    U('usinboard', 'singapore-dep-board', 'sin_dep_board1', 848, {'sg_board': P('board', 1130)})
    U('usingate', 'singapore-gate-security', 'sin_dep_gate1', 1000, {'sg_gate': P('gate', 1270)})
    U('usinfood', 'singapore-food-street', 'sin_x_apt_foodstreet sin_x_apt_foodstreet2', 480, {'sg_hawk': 'n153h56-hawk'}, clerk=(768, 382, 562, {'sg_hawk': 2.5}))
    U('usinjchk', 'singapore-jewel-checkin', 'sin_x_apt_checkin sin_x_apt_checkin2', 640, {'sg_check': 'n153h114-check'}, clerk=(1020, 370, 550, {'sg_check': 1.25}))
    U('usinvort', 'singapore-jewel-day', 'sin_x_apt_vortex', 860, {'sg_cust': ('n1224h149-sin-jewel-traveler-front', 1160, 845, 140, None, None, 1)})
    U('usincable', 'singapore-cable-car', 'sin_x_cable_ticket sin_rv_cable_again', 640, {'sg_cable': ('n1220h154-sg_cable', 980, 845, 113)})      # 78枚目(ロープウェイ駅)。一覧に場面の対応が無いので、駅の場面2つに入れた


def bangkok(U, V):
    P = lambda n, x, by=845, sw=70: ('n152h56-' + n, x, by, sw)
    U('ubkkqueue', 'bangkok-immigration-queue', 'bkk_immig2', 848, {'b_guide': P('guide', 1140)})
    U('ubkkbus', 'bangkok-bus-ticket', 'bkk_arr_bus', 848, {'b_pbus': ('ca-back', 1120)})
    U('ubkkfood', 'bangkok-food-stalls', 'bkk_x_apt_food', 480, {'b_guide': 'n152h56-guide'}, clerk=(900, 422, 602, {'b_guide': 2.5}))
    U('ubkklug', 'bangkok-left-luggage', 'bkk_x_apt_luggage', 480, {'b_rail': 'n152h114-rail'}, clerk=(640, 372, 552, {'b_rail': 1.25}))
    U('ubkkshut', 'bangkok-shuttle-desk', 'bkk_x_apt_shuttle', 660, {'b_tguide': 'n152h56-tguide'}, clerk=(420, 454, 634, {'b_tguide': 2.5}))
    U('ubkkpier', 'bangkok-river-pier', 'bkk_street1', 720, {'b_pier': ('n152h114-pier', 1060)})
    U('ubkktax', 'bangkok-vat-customs', 'bkk_dep_tax1', 560, {'b_tax': 'n152h114-tax'}, clerk=(960, 386, 566, {'b_tax': 1.25}))
    U('ubkkchk', 'bangkok-checkin-night', 'bkk_dep_checkin1', 620, {'b_ck': 'n152h56-ck'}, clerk=(850, 360, 540, {'b_ck': 2.5}))
    U('ubkksat', 'bangkok-sat1-train', 'bkk_dep_gate1', 560, {'b_sat': P('sat', 1000)})


def newyork(U, V):
    U('unyctaxi', 'newyork-taxi-stand', 'nyc_taxi1', 440, {'n_taxi': ('n147h56-taxi', 720, 845, 79)})
    U('unycdeli', 'newyork-deli', 'nyc_cafe1', 640, {'n_deli': 'n147h56-deli'}, clerk=(620, 278, 458, {'n_deli': 2.5}))
    U('unycgift', 'newyork-gift-shop', 'nyc_shop1', 700, {'n_shop': 'n147h56-shop'}, clerk=(1170, 382, 562, {'n_shop': 2.5}))
    U('unycboard', 'newyork-dep-board', 'nyc_dep_board1', 760, {'n_board': ('n147h114-board', 1040, 845, 70)})
    U('unyccheck', 'newyork-checkin', 'nyc_dep_ticket1', 760, {'n_ticket': 'n147h114-ticket'}, clerk=(1060, 454, 634, {'n_ticket': 1.25}))
    U('unyctsa', 'newyork-tsa', 'nyc_dep_gate1', 920, {'n_tsa': ('n147h56-tsa', 1170, 845, 70)})
    U('unycsubway', 'newyork-subway-way', 'nyc_x_apt_subway', 640, {'n_cust': ('n147h114-cust', 920, 845, 70)})


def sydney(U, V):
    U('usydsmart', 'sydney-smartgate', 'syd_immig1', 620, {'s_smart': ('n151h56-smart', 890, 845, 70)})
    U('usyddesk', 'sydney-immig-desk', 'syd_immig2', 600, {'s_abf': 'n151h56-abf'}, clerk=(940, 396, 576, {'s_abf': 2.5}))
    U('usydbio', 'sydney-biosecurity', 'syd_quarantine1', 640, {'s_quar': 'n151h114-quar'}, clerk=(950, 390, 570, {'s_quar': 1.25}), strips=[dict(img='sydney-dog-strip.png', x=960, y=768, n=8, fw=178, fh=140, step=0.6)])
    U('usydlink', 'sydney-airport-link', 'syd_x_apt_link', 560, {'s_train': ('n151h56-train', 840, 845, 79)})
    U('usydshop', 'sydney-souvenir', 'syd_shop1', 620, {'s_shop': 'n151h56-shop'}, clerk=(1030, 396, 576, {'s_shop': 2.5}))


def doha(U, V):
    U('udohpass', 'doha-passport', 'doh_dep_passport', 470, {'d_exit': 'o-front-officer-blue'}, clerk=(655, 412, 592, {'d_exit': 2.5}))
    U('udohkarak', 'doha-karak-stall', 'doh_x_apt_karak doh_x_apt_karak2 doh_x_apt_karak3', 760, {'d_bag': 'n139h142-d_bag'}, clerk=(520, 366, 546, {'d_bag': 1}))
    U('udohsim', 'doha-sim-booth', 'doh_x_apt_sim doh_x_apt_sim2', 700, {'d_officer2': 'n139h142-d_officer2'}, clerk=(1000, 392, 572, {'d_officer2': 1}))
    U('udohmetro', 'doha-metro-entrance', 'doh_x_apt_metro doh_x_apt_metro2', 540, {'d_metro': ('n243h74-d_metro', 1060)})
    U('udohtea', 'doha-souq-tea', 'doh_city_t1', 560, {'c_tea': ('n131-doh-karak', 850)})
    U('udohbench', 'doha-souq-bench', 'doh_city_t2', 640, {'c_man': ('n131-doh-student-book', 1030, 840, 90, 1.8)})
    U('udohcloth', 'doha-cloth-shop', 'doh_city_s2', 620, {'c_cloth': ('n131-doh-cloth', 930)})
    U('udohhotel', 'doha-hotel-morning', 'doh_city_h4', 620, {'c_front2': 'o-front-woman-blonde-suit'}, clerk=(850, 412, 592, {'c_front2': 1.25}))


def rome(U, V):
    U('urompexp', 'rome-leonardo-platform', 'rom_x_apt_express', 760, {'m_rail': ('o-front-officer-green-1', 1040, 845, 70)})
    U('uromgel', 'rome-gelateria-front', 'rom_cafe1 rom_trevi_gelato', 740, {'m_gelato': ('w-front-man-dashiki', 430), 'm_gelato2': ('n1217h116-m_gelato2', 430, 845, 104)})      # ケースの上の線が y=338 と高く、うしろに立たせると頭が高すぎるので、ケースの左の床に立つ
    U('uromtrat', 'rome-trattoria-night', 'rom_trat_1 rom_trat_neighbor rom_trat_bill', 700, {'m_trat': ('n1217h116-m_trat', 1130, 845, 104), 'm_neighbor': ('n1217h116-m_neighbor', 1130, 845, 152), 'm_bill': ('w-front-man-dashiki', 1130, 845, 90)})
    U('uromsouv', 'rome-souvenir-shop', 'rom_shop1', 560, {'m_shop': 't-woman-hijab-front'}, clerk=(760, 396, 576, {'m_shop': 2.5}))
    U('uromtick', 'rome-termini-tickets', 'rom_dep_ticket1', 700, {'m_tk': 'o-front-officer-blue'}, clerk=(935, 410, 590, {'m_tk': 2.5}))
    U('urompart', 'rome-termini-board', 'rom_dep_platform1', 700, {'m_board': ('o-front-officer-blue', 980, 845, 70)},
      strips=[dict(img='rome-departure-board-strip.png', x=902, y=168, fw=420, fh=240, n=2, step=1)])      # 右の板(Partenze)の行は、前からある重ね絵。ミラノの行が光る
    U('uromlobby', 'rome-hotel-lobby', 'rom_hotel1 rom_hotel_checkout', 560, {'m_front': 'w-front-man-suit-1', 'm_checkout': 'w-front-man-suit-1'}, clerk=(830, 360, 540, {'m_front': 2.5, 'm_checkout': 2.5}))      # おちゃの絵(2027-01-02夜)。同じホテルのフロントなので Check-in と Check-out に使う


def frankfurt(U, V):
    U('ufrabake', 'frankfurt-hbf-bakery', 'fra_bakery1 fra_bakery_2', 700, {'f_baker': 'n145h56-f_baker', 'f_baker2': 'n1217h119-f_baker2'}, clerk=(460, 388, 568, {'f_baker': 2.5, 'f_baker2': 1.07}))
    U('ufrainfo', 'frankfurt-hbf-info', 'fra_info1', 560, {'f_info': 'n145h56-f_info'}, clerk=(920, 382, 562, {'f_info': 2.5}))
    U('ufraboard', 'frankfurt-hbf-board', 'fra_dep_board1', 700, {'f_board': ('n145h56-f_board', 980, 845, 70)})


def zurich(U, V):
    U('uzurboard', 'zurich-hb-board', 'zur_dep_board1', 700, {'z_board': ('n145h114-z_board', 980, 845, 70)})
    U('uzurinfo', 'zurich-hb-info', 'zur_info1', 560, {'z_info2': 'n145h114-z_info2'}, clerk=(850, 374, 554, {'z_info2': 1.25}))
    U('uzurcafe', 'zurich-tram-cafe', 'zur_cafe1', 640, {'z_waiter': ('n145h56-z_waiter', 960, 845, 70)}, by=846)      # 店の前の石だたみ(y740〜855)に3人とも立つ。トラムは手前の線路を通るので、人より手前に描く(lay の over)
    U('uzurkiosk', 'zurich-kiosk-souvenir', 'zur_shop1', 560, {'z_shop': 'n145h114-z_shop'}, clerk=(700, 414, 594, {'z_shop': 1.25}))


def lisbon(U, V):
    U('ulisgates', 'lisbon-metro-gates', 'lis_metro_card', 640, {'l_card': ('n1218h154-l_card', 920, 845, 125)})
    U('ulisentr', 'lisbon-metro-entrance', 'lis_x_apt_metro', 560, {'l_metro': ('n146h56-lis_metro', 840, 845, 76)})
    U('ulisshop', 'lisbon-souvenir', 'lis_shop1', 540, {'l_shop': 'n146h56-lis_shop'}, clerk=(740, 388, 568, {'l_shop': 2.5}))


def london(U, V):
    U('ulonshop', 'london-gift-shop', 'lon_shop1', 700, {'l_shop': 'n146h56-lon_shop'}, clerk=(1010, 352, 532, {'l_shop': 2.5}))
    U('ulonnight', 'london-hotel-night', 'lon_x_hotel_night_tea', 700, {'l_night': ('o-front-woman-blonde-suit', 1140, 845, 70)})


def athens(U, V):
    U('uathexit', 'athens-airport-exit', 'ath_x_apt_exitone', 640, {'a_officer': ('o-front-officer-blue', 920)})
    U('uathshop', 'athens-souvenir', 'ath_shop1', 900, {'a_shop': 't-woman-hijab-front'}, clerk=(1310, 394, 574, {'a_shop': 2.5}))
    U('uathplaka', 'athens-plaka-walk', 'ath_x_plaka_walk', 700, {'a_plaka': ('n254h123-a_plaka', 1000, 845, 64, None, .95)})


def nbo(U, V):      # 羽田と機内。立ち位置は今の絵のまま(ゲートの係員・座席の通路)
    V('uhndbow', 'haneda-boarding-doha', 'hnd_board_ow', 'hgate_ow', staff=dict(x=440, by=800))
    V('uhndbst', 'haneda-boarding-istanbul', 'hnd_board_star', 'hgate_st', staff=dict(x=380, by=800))
    V('uhndret', 'haneda-gate-lounge', 'hnd_return', 'hgate_ow')
    V('unbop1', 'cabin-aisle-boarding', 'nbo_plane1', 'cabinQ')
    V('unbop2', 'cabin-above-clouds', 'nbo_plane2', 'cabinQ')


def rovaniemi(U, V):
    U('urvnatm', 'rovaniemi-airport-atm', 'rvn_x_apt_atm rvn_x_apt_atmagain', 700, {'r_local': ('n131-rvn-staff', 980)})
    U('urvndoor', 'rovaniemi-airport-door', 'rvn_x_apt_warm rvn_x_apt_glove', 700, {'r_greeter': ('t-backpacker-front', 980, 845, 79)})
    U('urvndep', 'rovaniemi-airport-signs', 'rvn_x_apt_leave', 700, {'r_local': ('n131-rvn-staff', 980)})


CITIES = [honolulu, singapore, bangkok, newyork, sydney, doha, rome, frankfurt, zurich, lisbon, london, athens, nbo, rovaniemi]
DOC = {
    # 優先 1=手続きの場所がちがうのに同じ絵(台詞と食いちがう) 2=店・乗り物・宿 3=同じ種類の場所の、別の一角
    'uhnlcheck': (1, 'ホノルル空港 チェックイン', 'カウンター3つ。上の札は「U.S.」「International」「Australia」。係員は Australia のカウンター', 'general'),
    'uhnltsa': (1, 'ホノルル空港 保安検査', '黄色い「SECURITY」の札、荷物の検査機とベルト、金属探知の門、トレー', 'tsa'),
    'uhnlboard': (1, 'ホノルル空港 出発案内板', '大きな青い「DEPARTURES」の板(中の行はクロードが重ねる)、ロビーのいす', 'general'),
    'uhnlagri': (1, 'ホノルル空港 農業検査', '「Agriculture Inspection」の札、検査の台、果物と植物の禁止の絵、申告品の回収箱', 'agri'),
    'uhnlbag': (1, 'ホノルル空港 荷物受取', '「Baggage Claim」の札、回るベルト、窓の外にヤシ', 'baggage'),
    'uhnllei': (2, 'ホノルル空港 レイスタンド', '赤白のひさし、花のレイが並ぶ棚、低い台', 'general'),
    'uhnlbus': (2, 'ホノルル空港 バス乗り場', '屋根つきの停留所、「BUS」の標識、市内バス、道路(屋外・昼)', 'general'),
    'uhnlsky': (2, 'ホノルル空港 高架電車の駅の下', '道路の上の高架と白い電車、「Skyline」の看板、歩道(屋外・昼)', 'skyline'),
    'usincheck': (1, 'チャンギ空港 チェックイン', 'カウンター3つ。まん中の札は「Bangkok」。赤茶の太い柱', 'changi_checkin'),
    'usinboard': (1, 'チャンギ空港 出発案内板', '大きな「Departures」の板。Bangkok の行があり、ゲートは空欄(中の行はクロードが重ねる)', 'changi_board'),
    'usingate': (1, 'チャンギ空港 搭乗口の保安検査', '「Security Check」の札、検査機と門、ガラスの向こうに待合いす', 'changi_gate'),
    'usincust': (1, 'チャンギ空港 税関', '検査台、「Nothing to Declare(緑)」「Goods to Declare(赤)」、電子たばこの禁止の絵', 'changi_customs'),
    'usinegate': (1, 'チャンギ空港 自動ゲートの列', '自動ゲートが横に並ぶ、「All Passports」の札、緑の矢印', 'changi_egate'),
    'usinmrt': (2, 'チャンギ空港駅 窓口とホーム', '窓口、ホームドアと電車、路線図', 'changi_mrt'),
    'usinpass': (3, 'チャンギ空港駅へ向かう通路', '大きな路線図(Changi Airport と Tanah Merah)、券売機、改札', 'mrt_gates'),
    'usinfood': (2, 'チャンギ空港 屋台通り', '昔の店がまえの屋台3軒、湯気の鍋、丸いす', 'foodstreet'),
    'usinjchk': (2, 'ジュエル 早めのチェックイン', '「Early Check-In」の札、明るい木の台、奥に植物と滝が少し見える', 'jewel_checkin'),
    'usinvort': (3, 'ジュエル 滝の前(昼)', '室内の大きな滝、ガラスの天井、緑の段。水の動きはクロードが重ねる。蝶と夜の滝の絵とは別の角度', 'jewel_vortex'),
    'usincable': (2, 'シンガポール ロープウェイの駅', '乗り場のさくとゴンドラ、「BOARDING」の札(78枚目。ゴンドラは別の素材)', 'cable_car'),
    'ubkkchk': (1, 'バンコク空港 チェックイン(夜)', '「International Check-In」、行き先の札。係員は Tokyo の台。窓の外は夜', 'bkk_checkin'),
    'ubkktax': (1, 'バンコク空港 税関の検査所', '「Customs Inspection」「VAT Refund」の札、スタンプと書類の台', 'vat_refund'),
    'ubkksat': (1, 'バンコク空港 別棟への無人電車', '地下のホームと無人電車、「Train to SAT-1」、出発案内の板(中の行はクロードが重ねる)', 'bkk_gate'),
    'ubkkqueue': (1, 'バンコク空港 入国審査への長い通路と列', '長い通路と窓、青い「Passport Control」の標識、列のロープ、奥に審査の窓口', 'bkk_immigration'),
    'ubkkbus': (1, 'バンコク空港 パタヤ行きバスの切符売り場', '「Bus Ticket」の窓口、「GATE 8」の出口、外にバス', 'bus_counter'),
    'ubkkfood': (2, 'バンコク空港 屋台の食堂', '屋台3軒、鉄板、プラスチックのいす', 'magic_food'),
    'ubkklug': (2, 'バンコク空港 荷物預かり', '「Left Luggage」の札、かばんの棚、料金の表(数字は書かない)', 'luggage_storage'),
    'ubkkshut': (2, 'バンコク空港 案内カウンターと無料シャトル', '案内の台、ガラスの外に「DON MUEANG」行きのバス', 'shuttle_bus'),
    'ubkkpier': (2, 'チャオプラヤー川の船着き場', '木の桟橋、渡し船、「Ferry Crossing」の看板、川(屋外・昼)。寺の塔をそっくり描かない', 'pier'),
    'unyccheck': (1, 'JFK空港 チェックイン', '青い「Check-in」の札、カウンター3つ、自動の機械', 'jfk_checkin'),
    'unyctsa': (1, 'JFK空港 保安検査', '青い「Security Check」の札、検査機とトレー、全身の検査の門', 'jfk_tsa'),
    'unycboard': (1, 'JFK空港 出発案内板', '大きな「DEPARTURES」の板(Time・Gate・Status の列、Honolulu の行。中の行はクロードが重ねる)', 'jfk_board'),
    'unyctaxi': (2, 'JFK空港 タクシー乗り場', '黄色いタクシーの列、「TAXI」の看板、歩道のさく(屋外・昼)', 'taxi_stand'),
    'unycdeli': (2, 'タイムズスクエアのそばのデリ', 'サンドイッチのケース、品書きの板、つるした肉', 'deli'),
    'unycgift': (2, 'タイムズスクエアのおみやげ屋', '小さい像とマグネットの棚、Tシャツ、レジ', 'gift_shop'),
    'unycsubway': (3, 'JFK空港 地下鉄と鉄道の路線図の前', '路線図2枚(Subway・Railroad)、地下への階段、改札', 'subway_entrance subway_exit'),
    'usydsmart': (1, 'シドニー空港 SmartGate', 'キオスク3台と自動ゲート、「SmartGate」の札', 'smartgate'),
    'usyddesk': (1, 'シドニー空港 入国の窓口', '審査の窓口4つ、「Passport Control」の帯', 'immig_desk'),
    'usydbio': (1, 'シドニー空港 検疫', '「Biosecurity」「DECLARE」の札、検査機、申告の台(検疫の犬はクロードが重ねる)', 'quarantine'),
    'usydlink': (3, 'シドニー空港駅 乗り場', '2階建ての電車、「Airport Link」「International」「Domestic T2 T3」の札', 'airport_link'),
    'usydshop': (2, 'シドニーの港のおみやげ屋', 'コアラとカンガルーのぬいぐるみの棚、窓から港', 'souvenir'),
    'udohpass': (1, 'ドーハ空港 出国審査', '「Passport Control」の帯、窓口3つ、窓口にカメラ', 'hia_passport'),
    'udohkarak': (2, 'ドーハ空港 お茶の店', 'やかんの湯気、茶のグラス、平たいパンのケース、品書き(値段なし)', 'karak'),
    'udohsim': (2, 'ドーハ空港 SIMカードのブース', '低い台のブース、「SIM CARDS」、奥にもう1つ同じブース', 'sim_booth'),
    'udohmetro': (2, 'ドーハ空港 メトロの駅の入口', '大きなアーチとガラスの入口、電車の印、「Red Line」、「TAXI」の矢印', 'metro_entrance'),
    'udohtea': (3, 'スークのお茶の屋台(夜)', '赤と生成りの縦じまの天幕、金色のやかん、砂色の土壁', 'souq_tea'),
    'udohbench': (3, 'スークのベンチ(夜)', '砂色の土壁、木の扉、ベンチ、壁のランタン', 'souq_bench souq_bench2'),
    'udohcloth': (2, 'スークの布の店', '天井まで並ぶ布とスカーフ、布の台', 'cloth_shop'),
    'udohhotel': (2, 'ドーハのホテルのフロント(朝)', 'フロントの台、幾何学の木の模様の白い壁、荷物の棚', 'hotel_front'),
    'uromtick': (1, 'テルミニ駅 切符の窓口', '「Biglietti / Tickets」の帯、ガラスの窓口、券売機', 'termini_ticket'),
    'urompart': (1, 'テルミニ駅 発車標とホーム', '左 Arrivi・右 Partenze の大きな板(右はクロードが重ねる。ミラノの行が光る)、ホームの電車の先', 'termini_platform termini_board'),
    'uromlobby': (1, 'ローマのホテルのロビー', 'フロントの台。Check-in と Check-out で同じ絵', 'hotel_lobby'),
    'uromgel': (2, 'ローマのジェラテリア', '山盛りのジェラートのケース、品書き、通りの奥に古い円形の遺跡', 'gelateria'),
    'uromtrat': (2, 'ローマのトラットリア(夜・外の席)', '赤い格子の布の卓、日よけ、あたたかい窓の灯', 'trattoria trattoria_day'),
    'uromsouv': (2, 'ローマのおみやげ屋', '小さい遺跡の置物、マグネット、マグの棚、レジ', 'souvenir'),
    'urompexp': (3, 'ローマ空港駅 空港電車のホーム', '黄色い柱の枠、赤と白の電車、「Leonardo Express」の案内', 'fco_train'),
    'ufraboard': (1, 'フランクフルト中央駅 発車標', '青い大きな「Abfahrt」の板(中の行はクロードが重ねる)、アーチの奥に電車', 'hbf_board'),
    'ufrainfo': (1, 'フランクフルト中央駅 案内所', '「Reisezentrum」の札、台、ロンドンまでの路線の地図', 'reisezentrum'),
    'ufrabake': (2, 'フランクフルト中央駅 ベーカリー', 'プレッツェル・チーズのパン・りんごのパンのケース、1〜3番の品書き', 'bakery'),
    'uzurboard': (1, 'チューリッヒ中央駅 発車標(朝)', '青い大きな板。赤い見出しの長距離の側に Frankfurt と Gleis の列(中の行はクロードが重ねる)', 'hb_board'),
    'uzurinfo': (1, 'チューリッヒ中央駅 案内所', '「Information」の札、台、町の地図、ホームと出口の矢印', 'hb_info'),
    'uzurcafe': (2, 'トラム通りのカフェのテラス', '石の建物のカフェ、外の丸い卓、奥に青いトラム(屋外・昼)', 'cafe'),
    'uzurkiosk': (2, 'トラム通りのキオスクのおみやげ屋', 'チョコレートの箱、小さい時計、牛の鈴', 'souvenir'),
    'ulisgates': (2, 'リスボン空港駅 改札', '改札機、券売機、赤い線の帯', 'metro_gates'),
    'ulisentr': (3, 'リスボン空港駅 入口', '地下への階段、赤い線の路線図(Aeroporto)、バスの矢印', 'metro_entrance'),
    'ulisshop': (2, 'リスボンの坂道のおみやげ屋', 'コルクの小物、絵付けのタイル、いわしの缶', 'souvenir'),
    'ulonshop': (2, 'コヴェント・ガーデンのおみやげ屋', '小さい時計塔の模型、紅茶の缶、マグの棚', 'souvenir'),
    'ulonnight': (2, 'ロンドンのホテルの部屋(夜)', '電気ポットとカップの卓、ベッド、夜の窓', 'hotel_room'),
    'uathexit': (1, 'アテネ空港 到着の出口1', '「Exit 1」の札とガラスの扉、SIMの店と「Left Luggage」がとなり', 'airport_exit'),
    'uathshop': (2, 'アテネのおみやげ屋', '革のサンダル、マスティハの石けん、オリーブの棚、レジの台', 'souvenir'),
    'uathplaka': (2, 'プラカの細い路地', '白い壁と階段、花のつる、奥に古い石の壁(屋外・昼)', 'plaka_walk'),
    'uhndbow': (3, '羽田 ドーハ行きの搭乗口', '「Doha」の搭乗口、開いた搭乗橋の入口、係員の台(左)、夜の窓', 'haneda_gate boarding_door'),
    'uhndbst': (3, '羽田 イスタンブール行きの搭乗口', '「Istanbul」の搭乗口、開いた搭乗橋の入口、係員の台(左)、夜の窓。ドーハ行きとは別のゲートに見える', 'haneda_gate boarding_door'),
    'uhndret': (3, '羽田 出発ゲートの待合(別の向き)', '待合いすの列と窓。落とし物を探す人が歩ける床', 'haneda_gate2'),
    'unbop1': (3, 'ナイロビ行きの機内 乗ったところ', '通路と座席、頭の上の荷物入れが開いている。乗客・航空会社名なし', 'cabin_empty'),
    'unbop2': (3, 'ナイロビ行きの機内 雲の上', '同じ機内の別の向き。窓の外に夜の雲、食事のカートが入る通路。乗客・航空会社名なし', 'cabin_window'),
    'urvnatm': (2, 'ロヴァニエミ空港 ATM', '「ATM」の機械、到着ロビーの壁、ガラスの外は雪', 'atm'),
    'urvndoor': (3, 'ロヴァニエミ空港 出口の扉の前', 'ガラスの自動扉、外は雪とバス停、窓ぎわのいす', 'airport_door airport_door2'),
    'urvndep': (3, 'ロヴァニエミ空港 出発の案内', '「Departures」の矢印の札、荷物の人が通る広い床', 'airport_dep'),
}
