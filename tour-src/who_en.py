# -*- coding: utf-8 -*-
# 話者の札(画面の上の「だれが話しているか」の名札)を英語にそろえる対応表(タスク186・177報告 UI #10)。
# 台本データ(*_data.py)の who は日本語のまま残し、build.py が出力するときに英語へ置きかえる(日本語の台本を探す手がかりを残すため)。
# 画面に出す日本語を増やさない決まりに合わせ、ここにない日本語の札は build.py が警告を出す(→ 常設テスト test_who186.py)。
WHO_EN = {
    'キング': 'King',
    'ルル': 'Lulu',
    'バルコニーバル': 'Balcony bar',
    'バーテンダー': 'Bartender',
    'ホテルのプール': 'Hotel pool',
    'ホテルの部屋': 'Hotel room',
    'ラウンジの歌手': 'Lounge singer',

    'Dubai Duty Free の店員': 'Duty Free clerk',
    'Emirates のチェックイン係': 'Check-in staff',
    'Lulu 先生': 'Lulu',
    'SIMカードの売り場の店員': 'SIM shop clerk',
    'お土産通りの店員': 'Shop clerk',
    'アクアリウムの受付': 'Aquarium staff',
    'インフォメーションのスタッフ': 'Information desk',
    'キャンプのスタッフ': 'Camp staff',
    'ゲートのスタッフ': 'Gate staff',
    'ゴールドスークの店員': 'Gold Souk clerk',
    'サファリのドライバー': 'Safari driver',
    'ターミナル3の旅行者': 'Traveler',
    'ダウ船のスタッフ': 'Dhow staff',
    'バー Vault のウェイター': 'Waiter',
    'ビーチにいた人': 'Beach visitor',
    'ファウンテンのスタッフ': 'Fountain staff',
    'フォトスタッフ': 'Photo staff',
    'フロントスタッフ': 'Front desk',
    'フードコートの店員': 'Food court clerk',
    'ボートのスタッフ': 'Boat staff',
    'メトロ駅の係員': 'Metro staff',
    'モスクのガイド': 'Mosque guide',
    'モスクの受付スタッフ': 'Mosque staff',
    'リンクのスタッフ': 'Rink staff',
    'ルル（ささやき）': 'Lulu (whisper)',
    'ルームサービス': 'Room service',
    '乗り場のスタッフ': 'Boarding staff',
    '予約カウンターのスタッフ': 'Booking staff',
    '受付スタッフ': 'Reception staff',
    '客室乗務員': 'Cabin crew',
    '忘れ物カウンターのスタッフ': 'Lost and found',
    '手荷物カウンターのスタッフ': 'Baggage staff',
    '旅行者': 'Traveler',
    '空港スタッフ': 'Airport staff',
    '黒い服の一団': 'Group in black',

 '世界一周の窓口係': 'Desk agent', 'スターアライアンスの窓口係': 'Star Alliance desk', 'ワンワールドの窓口係': 'oneworld desk',
 '達人賢者': 'Sage',
 '入国審査の係官': 'Immigration officer', '入国審査官': 'Immigration officer', '出国審査の係官': 'Immigration officer', '出国審査の係員': 'Immigration officer',
 '出国審査官': 'Immigration officer', '入国の係員': 'Immigration officer', '出国の係': 'Immigration officer', '入国審査官(CBP)': 'CBP officer',
 '検疫の係員': 'Quarantine officer', '農業検査の係員': 'Agriculture inspector', 'SmartGateの係員': 'SmartGate staff', '税関職員': 'Customs officer',
 '案内係': 'Information staff', '案内の係': 'Information staff', '案内所の係員': 'Information desk', '案内所の係': 'Information desk', '案内カウンターの係員': 'Information desk',
 '荷物の案内係': 'Baggage staff', '手荷物受け取りのスタッフ': 'Baggage staff', '手荷物の係員': 'Baggage staff', '荷物預かりの係員': 'Baggage staff',
 '手荷物の窓口の係員': 'Baggage desk', '荷物の窓口の係員': 'Baggage desk', '手荷物の窓口の係': 'Baggage desk',
 'ホテルのフロント': 'Front desk', 'ホテルのフロント係': 'Front desk', 'フロントの係': 'Front desk', 'フロント係': 'Front desk', 'ホテルのフロントの人': 'Front desk',
 'おみやげ屋の店員': 'Shop clerk', 'おみやげ屋の店主': 'Shop owner', 'ギフトショップの店員': 'Gift shop clerk', '免税店の店員': 'Duty-free clerk', 'みやげ物の店の人': 'Shopkeeper',
 'チェックインの係員': 'Check-in staff', 'チェックインの係': 'Check-in staff', '航空会社のチェックイン係': 'Check-in staff', 'Qatar Airwaysのチェックイン係': 'Qatar Airways check-in',
 'Turkish Airlinesのチェックイン係': 'Turkish Airlines check-in', 'となりのカウンターの係員': 'Airline staff', '航空会社の係員': 'Airline staff',
 '保安検査の係員': 'Security officer', '保安検査の係': 'Security officer', '保安検査の係官': 'Security officer', '保安検査の係員(TSA)': 'TSA officer',
 '出発ゲートの係員': 'Gate staff', '搭乗ゲートの係員': 'Gate staff', 'ゲートの係員': 'Gate staff', '搭乗口の係員': 'Gate staff',
 'Qatar Airwaysの客室乗務員': 'Qatar Airways crew', 'Turkish Airlinesの客室乗務員': 'Turkish Airlines crew',
 '駅の案内係': 'Station staff', '駅の係員': 'Station staff', '駅員': 'Station staff', '乗り場の係員': 'Platform staff', '乗り場の係': 'Platform staff', '乗り場の案内係': 'Platform staff',
 '駅の窓口の係': 'Ticket staff', '空港駅の窓口の係員': 'Ticket staff', '窓口の駅員': 'Ticket staff', '切符の窓口の係員': 'Ticket staff', '窓口の係員': 'Ticket staff',
 'トラム乗り場の係員': 'Tram staff', '地下鉄の係員': 'Metro staff', '無人電車の係員': 'Train staff', '船着き場の係員': 'Pier staff', '車掌': 'Conductor',
 'カフェの店員': 'Cafe staff', 'Artcaffeの店員': 'Artcaffe staff', 'Java Houseの店員': 'Java House staff', 'バリスタ': 'Barista', 'パン屋の店員': 'Baker',
 '時計の店の店員': 'Watch shop staff', 'チョコレートの店の店員': 'Chocolate shop staff', 'フォンデュの店の店員': 'Fondue restaurant staff', '券売機の前の地元の人': 'Local at the ticket machine', 'トラムの乗客': 'Tram passenger', '丘の上の広場の人': 'Person on the hill', '教会の案内係': 'Church guide', '教会の受付': 'Church desk', '旧市街の路地の店主': 'Shopkeeper in the old town', '湖畔のカフェの店員': 'Lakeside cafe staff', 'チョコレートの博物館の係員': 'Chocolate museum staff', 'チョコレートのお店の店員': 'Chocolate shop staff', '市場のチーズ屋': 'Cheese seller', 'となりの部屋の宿泊客': 'Guest next door',   # 2026-12-16 チューリッヒ増量
 'ホームの係員': 'Platform staff', 'フィッシュ＆チップスの店員': 'Fish and chips shop staff', 'パブの店員': 'Pub staff', 'ケバブ屋の店員': 'Kebab shop staff', '博物館の入口の係員': 'Museum entrance staff', '展示室の係員': 'Gallery staff', 'ティールームの店員': 'Tea room staff', '屋根つき市場の地元の人': 'Local in the covered market', 'ロンドン塔の衛兵': 'Yeoman Warder', '川ぞいの地元の人': 'Local by the river', '公園の係の人': 'Park staff', '朝食の係': 'Breakfast staff', 'チェックアウトの係': 'Checkout staff',   # 2026-12-17 ロンドン増量
 '改札の係員': 'Station gate staff', '菓子店の店員': 'Pastry shop staff', '魚料理の店の店員': 'Fish restaurant staff', '市場の食堂の店員': 'Market food hall staff', '缶詰の店の店員': 'Tinned fish shop staff', '路面電車の運転手': 'Tram driver', '路面電車の乗客': 'Tram passenger', '展望台の地元の人': 'Local at the viewpoint', '城の係員': 'Castle staff', 'ファド博物館の受付': 'Fado museum desk', 'ファドの店の案内係': 'Fado house host', 'ベレンの菓子店の店員': 'Belem pastry shop staff', 'ベレンの塔の案内係': 'Belem Tower guide', '渡し船の係員': 'Ferry staff', '坂道の地元の人': 'Local on the hill', '空港の観光案内所の係員': 'Airport tourist information staff', '免税の案内係': 'Tax refund staff',   # 2026-12-17 リスボン増量
 '教会の入口の係': 'Church usher', 'ベーグル屋の店員': 'Bagel shop staff', 'ピザ屋の店員': 'Pizza shop staff', 'ホテルのベルスタッフ': 'Bell staff', 'ホテルの朝食の係': 'Breakfast server', '劇場の案内係': 'Theater usher', 'チケット売り場の係員': 'Box office staff', '図書館の案内係': 'Library guide', 'フェリーの乗客': 'Ferry passenger', '公園のレンジャー': 'Park ranger', '川べりの地元の人': 'Local by the river', '公園のボランティア': 'Park volunteer', '駅の地元の人': 'Local in the station',   # 2026-12-18 ニューヨーク増量
 '朝のパン屋の店員': 'Morning baker', '市場の果物屋': 'Fruit seller', '市場のソーセージ屋': 'Sausage seller', '酒場の店員': 'Tavern staff', '酒場の料理の係': 'Tavern server', '相席の地元の人': 'Local at the long table', '酒場の会計の店員': 'Tavern staff', '広場のガイド': 'Guide on the square', 'ソーセージの屋台の店員': 'Sausage stand staff', '橋の上の地元の人': 'Local on the bridge', 'ゲーテハウスの受付': 'Goethe House desk', '展望台の切符売り場の係員': 'Viewing platform ticket staff', '展望台の旅行者': 'Traveler on the platform', 'ホテルの夜のスタッフ': 'Night staff',   # 2026-12-17 フランクフルト増量
 'レストランの店員': 'Restaurant staff', 'トラットリアの店員': 'Trattoria staff', 'バールの店員': 'Bar staff', 'ガイドの客引き': 'Tour tout', 'メトロの駅員': 'Metro staff', '夕日を見る旅行者': 'Traveler at sunset', '夕方に散歩する人': 'Local on an evening walk', 'コインを投げる旅行者': 'Traveler with a coin', '泉のそばのおばあさん': 'Woman by the fountain', '真実の口の前の見物客': 'Visitor in line', '地下の案内係': 'Underground guide', '鍵穴の列の人': 'Person in line', '市場の店主': 'Market seller', '屋上テラスの宿泊客': 'Hotel guest', 'ホテルの朝食のスタッフ': 'Breakfast staff', '券売機で困っている旅行者': 'Traveler at the ticket machine', '入口の係員': 'Entrance staff', '遺跡の係員': 'Site staff', '見晴らし台の見学者': 'Visitor at the viewpoint', '博物館の受付': 'Museum desk', '道をたずねる旅行者': 'Lost traveler', 'アナフィオティカの住人': 'Local resident', '夕景の旅行者': 'Traveler at sunset', 'オリーブ屋の店主': 'Olive seller', '魚屋': 'Fishmonger', '蚤の市の店主': 'Flea market seller', 'ホテルの屋上の宿泊客': 'Hotel guest', 'タベルナの店員': 'Taverna staff', 'デリの店員': 'Deli staff', 'ジェラテリアの店員': 'Gelateria staff',
 'レイスタンドの店員': 'Lei stand staff', 'シェイブアイスの店員': 'Shave ice staff', '屋台の店員': 'Stall vendor', 'お茶の屋台の人': 'Tea seller',
 '香辛料の店の人': 'Spice seller', '布の店の人': 'Cloth seller', 'マーケットの店の人': 'Market vendor',
 'Safaricomの店員': 'Safaricom staff', 'Ooredooの店員': 'Ooredoo staff',
 'タクシー乗り場の係員': 'Taxi staff', 'Karwaタクシーの係員': 'Taxi staff', 'ライドシェアの運転手': 'Rideshare driver', 'タクシーの運転手': 'Taxi driver', 'バスの運転手': 'Bus driver',
 'Pride Loungeの受付': 'Lounge staff', '受付の係': 'Receptionist', '列の案内係': 'Queue staff', '空港の職員': 'Airport staff',
 'となりの乗客': 'Passenger', '改札の前のとなりの乗客': 'Passenger', '乗りあわせた人': 'Passenger',
 '同じ便の旅行者': 'Traveler', 'となりの旅行者': 'Traveler', 'カウンターの列のとなりの人': 'Traveler', '写真をたのむ旅行者': 'Traveler', 'ベンチの旅行者': 'Traveler',
 'ラウンジの前の旅行者': 'Traveler', '到着ロビーの旅行者': 'Traveler', 'バス乗り場の旅行者': 'Traveler', '手紙を書いている旅行者': 'Traveler', '親子連れの旅行者': 'Traveler',
 '夜のロビーの旅行者': 'Traveler', 'となりの席の旅行者': 'Traveler',
 'となりのお客さん': 'Guest', 'となりの席のお客さん': 'Guest', 'ラウンジの隣の席のお客さん': 'Lounge guest', '同じホテルのお客さん': 'Hotel guest', '朝食のとなりのお客さん': 'Hotel guest',
 'となりの席の家族': 'Family',
 '地元の男性': 'Local man', '地元の若者': 'Young local', '散歩中の人': 'Passerby', '通りすがりの人': 'Passerby', '客引きの男': 'Man on the street',
 '舟の人': 'Boatman', '英語を練習している学生': 'Student', '英会話カフェの先生': 'Teacher', '落とし物の持ち主': 'Owner',
 'サファリのガイド': 'Safari guide', 'サンタクロース': 'Santa Claus', '村の案内の人': 'Village guide', '村で働く人': 'Villager', '郵便局の係員': 'Post office clerk',
 'トナカイの世話をする人': 'Reindeer keeper',
}
import re
_JP = re.compile(r'[ぁ-んァ-ヶ一-龥]')
MISSING = []
def en(label):
    """日本語の札を英語へ。対応表にない日本語はそのまま返し、MISSING に積む(build.py が警告→常設テストが検出)。"""
    if not label or not _JP.search(label): return label
    if label in WHO_EN: return WHO_EN[label]
    if label not in MISSING: MISSING.append(label)
    return label


def deep(o):
    """入れ子のデータの中の 'who' の値を英語にする(曲・部屋・プール・バーの場面用)。コピーを返す"""
    if isinstance(o, dict):
        return dict((k, en(v) if k == 'who' and isinstance(v, str) else deep(v)) for k, v in o.items())
    if isinstance(o, list):
        return [deep(x) for x in o]
    return o

# 2026-12-18 ホノルル増量の話し相手
WHO_EN.update({'マラサダの店員': 'Malasada stand staff', 'ポケの店員': 'Poke shop staff', 'スーパーの店員': 'Supermarket staff', 'スーパーのレジの人': 'Cashier', 'ホテルの駐車係': 'Valet', 'レンタカーの係員': 'Rental car staff', 'ライフガード': 'Lifeguard', 'シュノーケルの人': 'Snorkeler', 'シャワーのおじさん': 'Man at the shower', 'さんぽの人': 'Walker', 'サーフボード貸しの人': 'Surfboard rental staff', 'となりの席の人': 'Next table', 'フラの踊り手': 'Hula dancer', '州立公園のレンジャー': 'Park ranger', '自然保護区の係員': 'Preserve staff', '記念館の係員': 'Memorial staff', 'となりのレンタカー屋の人': 'Rental car staff'})

# 2026-12-18 シドニー増量の話し相手
WHO_EN.update({"コーヒーの店員": "Coffee window staff", "パイの店員": "Pie shop staff", "帽子の店員": "Hat shop staff", "郵便局の係": "Post office staff", "ルームサービスの係": "Room service", "チェックアウトの係": "Front desk", "ラウンジの係": "Lounge staff", "桟橋の係員": "Wharf staff", "ツアーのガイド": "Tour guide", "写真をとる人": "Photographer", "となりの乗客": "Passenger", "さんぽの人": "Walker", "橋を歩く人": "Walker", "市場の店の人": "Market stallholder", "星を見る人": "Stargazer", "ライフガード": "Lifeguard", "海ぞいを歩く人": "Coastal walker", "フィッシュ・アンド・チップスの店員": "Fish and chips shop staff", "税の払い戻しの係": "Tax refund officer"})

# タスク208: 英語スクールの先生30人の札(名前だけ)
import teacher_data
WHO_EN.update(teacher_data.who_en())
# 2026-12-19 シンガポール増量の話し相手
WHO_EN.update({"ラクサの屋台の店員": "Laksa stall staff", "コピの店の店員": "Coffee stall staff", "相席の人": "Diner", "写真をとる旅行者": "Tourist", "夜景を見る人": "Local", "部屋を案内する係": "Hotel staff", "荷物を運ぶ係": "Porter", "旅行カウンターの係": "Travel counter staff", "庭園の案内係": "Garden guide", "ドームの係": "Dome staff", "となりで見る人": "Visitor", "ロープウェイの係": "Cable car staff", "同じゴンドラの旅行者": "Traveler", "浜辺のシャトルの係": "Beach shuttle staff", "近所の人": "Neighbour", "蝶の庭の係": "Garden staff", "滝のそばの係": "Jewel staff"})
# 2026-12-19 バンコク増量の話し相手
WHO_EN.update({"お寺の係": "Temple staff", "トムヤムの屋台の店員": "Tom yum stall staff", "カレーの屋台の店員": "Curry stall staff", "シャトルボートの係": "Shuttle boat staff", "プールの係": "Pool staff", "お寺の案内係": "Temple guide", "王宮の入口の係": "Palace gate staff", "寺の受付の人": "Temple staff", "川べりの人": "Local", "マッサージの生徒": "Massage student", "マッサージ店の人": "Massage staff", "切符売り場の係": "Ticket counter staff", "乗りかえの案内の人": "Local", "お寺の売店の人": "Temple shop staff", "アプリの車の運転手": "Driver", "空港の案内係": "Airport guide"})
# 2026-12-20 パタヤの寄り道の話し相手
WHO_EN.update({"両替所の係": "Money changer", "トラの係": "Tiger keeper", "象使い": "Mahout", "川べりのカフェの店員": "Cafe staff", "パラソルの係": "Beach staff", "木の寺院の係": "Sanctuary staff", "浜ぞいの道の人": "Local"})
# 2026-12-20 追加修正(パタヤのホテル・空港のバス)
WHO_EN.update({"バスの切符売り場の係": "Bus ticket staff", "ホテルの係": "Hotel staff"})
# 2026-12-26 会話厚み監査の3位: 空港の寄り道(<都市>_x_apt_*)で日本語のまま出ていた札 16種(31場面)
WHO_EN.update({"カラクの店員": "Karak stall staff", "SIMのブースの係員": "SIM booth staff", "案内の係員": "Information staff", "空港の係員": "Airport staff", "マスティハの店員": "Mastiha shop staff", "地下鉄の案内係": "Metro staff", "ロッカーの係員": "Locker staff", "工芸品の店員": "Craft shop staff", "お菓子の店員": "Pastry shop staff", "メトロの案内係": "Metro staff", "カウンターの係員": "Counter staff", "おみやげの店員": "Gift shop staff", "プレートランチの店員": "Plate lunch staff", "出発案内の係員": "Departures staff", "電車の案内係": "Train staff", "通りがかりの旅行者": "Passing traveler"})
