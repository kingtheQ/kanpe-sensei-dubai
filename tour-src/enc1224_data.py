# -*- coding: utf-8 -*-
"""2026-12-24(キング「直して」): 知らない人の話題を、出会った場所に合うものだけにする。
  きっかけ: シドニー空港の SmartGate(屋内)で「Oh, it's starting to rain! Here, come under my umbrella!」が出た。
  場所 = 知らない人の場面が借りる背景の絵(enc1220.js の baseOf が選ぶ場面の ART の bg)。3つに分ける:
    out = 屋外(通り・公園・浜・広場・屋外の市場・テラス・乗り場の歩道・船の甲板)
    in  = 建物の中(店・カフェ・ホテル・博物館・屋内の市場)
    tr  = 空港・駅・乗り物の中(到着・出発・ゲート・保安・地下鉄・電車・トラム・タクシー・バスの中)
  夜の絵(NIGHT)では、明るい日ざしが前提の話題を出さない。
  絵を1枚ずつ見て分けた(PLACE)。表に無い新しい絵は、ファイル名の決まり(PLACE_RE)で分ける。どれにも当たらなければ in(屋外の話題を出さない側)。
  話題の条件(TOPIC_AT): 書いていない話題はどこでも出る。
  2026-12-27(キング): この大きな3つの分け方の中を、場所の種類と「絵に見える物」でさらに細かくしぼる(enc1227_data.py)。"""

PLACE_OUT = [
    # 2027-01-02 場所ごとの背景(おちゃの絵78枚)
    'doha-souq-tea-bit.png', 'rome-trattoria-night-bit.png', 'zurich-tram-cafe-bit.png', 'bangkok-river-pier-bit.png',
    'honolulu-bus-stop-bit.png', 'honolulu-skyline-bit.png', 'newyork-taxi-stand-bit.png', 'athens-plaka-walk-bit.png',
    'doha-souq-bench-bit.png', 'rome-gelateria-front-bit.png',
    'athens-freddo-cafe.png', 'frankfurt-romer-cafe-bit.png', 'lon-museum-entrance.png', 'nyc-theatre.png',   # 2026-12-27 に見直して移した・足した絵
    'athens-acropolis-entrance.png', 'athens-acropolis-hill-bit.png', 'athens-acropolis-view.png', 'athens-airport-taxi-bit.png',
    'athens-anafiotika.png', 'athens-hotel-roof.png', 'athens-lycabettus-sunset.png', 'athens-street-v2.png', 'bangkok-street-v1.png',
    'bkk-bus-change.png', 'bkk-car-traffic.png', 'bkk-chom-arun.png', 'bkk-ganesha.png', 'bkk-marble-temple.png', 'bkk-palace-gate.png',
    'bkk-river-night.png', 'bkk-wat-arun-base.png', 'doha-corniche-v1.png', 'doha-souq-alley-v1.png', 'doha-souq-square-v1.png',
    'doha-taxi-v1.png', 'fra-goethe-full.png', 'fra-iron-bridge.png', 'fra-observation-deck.png', 'fra-romer.png', 'fra-tram-stop.png',
    'frankfurt-street-v1.png', 'honolulu-banyan-bit.png', 'honolulu-beach-breakfast-bit.png', 'honolulu-beach-relax-bit.png',
    'honolulu-beach-shower-bit.png', 'honolulu-beach-snorkel-bit.png', 'honolulu-diamondhead-bit.png', 'honolulu-duke-bit.png',
    'honolulu-hanauma-bit.png', 'honolulu-hotel-parking-bit.png', 'honolulu-pearl-bit.png',
    'honolulu-rental-bit.png', 'honolulu-rental-pickup-bit.png', 'honolulu-sunset-terrace-bit.png', 'lis-belem-tower.png', 'lis-castle.png', 'lis-ferry.png', 'lis-hill.png',
    'lis-river-bridge.png', 'lis-tram-stop.png', 'lis-view.png', 'lisbon-street-v1.png', 'lon-big-ben.png', 'lon-park.png', 'lon-tower-bridge.png',
    'lon-tower.png', 'london-street-v1.png', 'london-tube-entrance-bit.png', 'nairobi-market-v1.png', 'nairobi-safari-v1.png', 'nairobi-taxi-v1.png',
    'newyork-street-v1.png', 'nyc-boxoffice.png', 'nyc-brooklyn-bridge.png', 'nyc-central-park.png', 'nyc-ferry.png', 'nyc-liberty-island.png',
    'nyc-library-lions.png', 'nyc-night-skyline.png', 'pty-beach-sunset.png', 'pty-hotel-pool.png', 'pty-kolan-beach.png', 'pty-riverside-cafe.png',
    'pty-sanctuary.png', 'pty-tiger-park.png', 'rome-bar-outdoor-bit.png', 'rome-forum-sunset.png', 'rome-keyhole.png', 'rome-market.png',
    'rome-mouth.png', 'rome-street.png', 'rome-taxi-stand-bit.png', 'rome-terrace.png', 'rome-trevi.png', 'rovaniemi-airport-bus-bit.png',
    'rovaniemi-bus-stop-snow-bit.png', 'rovaniemi-reindeer-path-bit.png', 'rovaniemi-village-square-v1.png', 'sin-katong.png', 'sin-merlion-day.png',
    'sin-sentosa-beach.png', 'sin-supertree-day.png', 'sin-supertree-night.png', 'singapore-street-v1.png', 'syd-bondi-evening.png',
    'syd-bondi-flags.png', 'syd-circular-quay-wharf.png', 'syd-coastwalk-cliff.png', 'syd-harbour-bridge-walkway.png', 'syd-manly-ferry-deck.png',
    'syd-mrs-macquarie-chair.png', 'syd-observatory-hill-night.png', 'syd-opera-night.png', 'syd-opera-steps.png', 'syd-rocks-market.png',
    'sydney-street-v1.png', 'zur-alley.png', 'zur-grossmunster.png', 'zur-lake-cafe.png', 'zur-lindenhof.png',
    'zur-market.png', 'zur-pier-tiny.png', 'zurich-street-v1.png',]
PLACE_IN = [
    # 2027-01-02 場所ごとの背景(おちゃの絵78枚)
    'athens-souvenir-bit.png', 'doha-cloth-shop-bit.png', 'lisbon-souvenir-bit.png', 'london-gift-shop-bit.png',
    'newyork-gift-shop-bit.png', 'rome-souvenir-shop-bit.png', 'sydney-souvenir-bit.png', 'zurich-kiosk-souvenir-bit.png',
    'newyork-deli-bit.png', 'doha-hotel-morning-bit.png', 'rome-hotel-lobby-bit.png', 'london-hotel-night-bit.png',
    'bkk-wat-pho.png', 'honolulu-hotel-front-bit.png', 'zur-fraumunster.png',   # 2026-12-27 に見直して移した・足した絵
    'athens-flea-market.png', 'athens-hotel-breakfast.png', 'athens-hotel-lobby.png', 'athens-hotel-v4.png',
    'athens-market.png', 'athens-museum-cafe.png', 'athens-museum-desk.png', 'bkk-massage-night.png', 'bkk-massage-school.png', 'bkk-stall.png',
    'doha-hotel-breakfast-v1.png', 'doha-hotel-lobby-v1.png', 'doha-restaurant-v1.png', 'fra-breakfast.png', 'fra-lobby.png', 'fra-market.png',
    'fra-museum.png', 'fra-night-window.png', 'fra-observation-ticket.png', 'fra-tavern.png', 'frankfurt-hotel-v2.png',
    'honolulu-hotel-v3.png', 'honolulu-malasada-bit.png', 'honolulu-poke-bit.png', 'honolulu-shaveice-bit.png',
    'honolulu-souvenir-bit.png', 'honolulu-supermarket-bit.png', 'hotel-front.png', 'lis-belem-nata.png', 'lis-fado-house.png',
    'lis-fado-museum.png', 'lis-hotel-breakfast.png', 'lis-hotel-lobby.png', 'lis-market.png', 'lis-nata.png', 'lis-sardines.png',
    'lis-tinned-fish.png', 'lisbon-hotel-v2.png', 'lon-afternoon-tea.png', 'lon-borough-cheese.png', 'lon-fish-chips.png', 'lon-hotel-breakfast.png',
    'lon-hotel-lobby.png', 'lon-kebab.png', 'lon-leadenhall.png', 'lon-museum-gallery.png', 'lon-pub.png',
    'london-hotel-v1.png', 'nairobi-cafe-art-v1.png', 'nairobi-cafe-java-v1.png', 'newyork-hotel-v1.png', 'nyc-bagel.png', 'nyc-gospel.png',
    'nyc-hotel-breakfast.png', 'nyc-hotel-front.png', 'nyc-hotel-lobby.png', 'nyc-library-pooh.png', 'pty-exchange.png',
    'pty-hotel-lobby.png', 'pty-hotel-room.png', 'rome-bar.png', 'rome-breakfast.png', 'rome-hotel-front-bit.png', 'rome-hotel-v2.png',
    'rome-underground.png', 'rovaniemi-ahkio-v2.png', 'rovaniemi-giftshop-v2.png', 'rovaniemi-hotel-lobby-bit.png', 'rovaniemi-postoffice-v1.png',
    'rovaniemi-santa-office-v4.png', 'sin-hawker-kopi.png', 'sin-hawker-laksa.png', 'sin-hawker-tables.png', 'sin-mist-dome.png',
    'sin-scarlet-atrium.png', 'singapore-ktv-v1.png', 'syd-coffee-shop.png', 'syd-hat-shop.png', 'syd-hotel-breakfast.png', 'syd-hotel-lobby.png',
    'syd-pie-shop.png', 'syd-post-office.png', 'sydney-hotel-v2.png', 'zur-breakfast.png', 'zur-chocolate.png', 'zur-corridor.png', 'zur-fondue.png',
    'zur-lobby.png', 'zur-shop.png', 'zurich-chocolate-shop-bit.png', 'zurich-hotel-v2.png',]
PLACE_TR = [
    # 2027-01-02 場所ごとの背景(おちゃの絵78枚)
    'athens-airport-exit-bit.png', 'bangkok-checkin-night-bit.png', 'bangkok-vat-customs-bit.png', 'bangkok-left-luggage-bit.png',
    'bangkok-shuttle-desk-bit.png', 'haneda-boarding-doha-bit.png', 'haneda-boarding-istanbul-bit.png', 'haneda-gate-lounge-bit.png',
    'honolulu-agri-bit.png', 'honolulu-baggage-bit.png', 'honolulu-checkin-bit.png', 'honolulu-dep-board-bit.png',
    'newyork-checkin-bit.png', 'newyork-dep-board-bit.png', 'rovaniemi-airport-atm-bit.png', 'rovaniemi-airport-door-bit.png',
    'rovaniemi-airport-signs-bit.png', 'singapore-checkin-bit.png', 'singapore-customs-bit.png', 'singapore-dep-board-bit.png',
    'singapore-jewel-checkin-bit.png', 'sydney-biosecurity-bit.png', 'bangkok-immigration-queue-bit.png', 'doha-passport-bit.png',
    'honolulu-tsa-bit.png', 'newyork-tsa-bit.png', 'singapore-egates-bit.png', 'singapore-gate-security-bit.png',
    'sydney-immig-desk-bit.png', 'sydney-smartgate-bit.png', 'doha-sim-booth-bit.png', 'honolulu-lei-stand-bit.png',
    'bangkok-food-stalls-bit.png', 'doha-karak-stall-bit.png', 'singapore-food-street-bit.png', 'bangkok-bus-ticket-bit.png',
    'bangkok-sat1-train-bit.png', 'doha-metro-entrance-bit.png', 'frankfurt-hbf-board-bit.png', 'frankfurt-hbf-info-bit.png',
    'lisbon-metro-entrance-bit.png', 'lisbon-metro-gates-bit.png', 'newyork-subway-way-bit.png', 'rome-leonardo-platform-bit.png',
    'rome-termini-board-bit.png', 'rome-termini-tickets-bit.png', 'singapore-airport-mrt-bit.png', 'singapore-cable-car-bit.png',
    'singapore-mrt-passage-bit.png', 'sydney-airport-link-bit.png', 'zurich-hb-board-bit.png', 'zurich-hb-info-bit.png',
    'cabin-above-clouds-bit.png', 'cabin-aisle-boarding-bit.png', 'frankfurt-hbf-bakery-bit.png', 'singapore-jewel-day-bit.png',
    'athens-airport-rail-stairs-bit.png', 'athens-arrival-v2.png', 'athens-departure-v2.png', 'athens-gate-bit.png', 'athens-mastiha-shop-bit.png',
    'athens-metro-ticket-bit.png', 'athens-security-queue-bit.png', 'bangkok-arrival-v1.png', 'bangkok-departure-v1.png', 'bkk-airport-ocean.png',
    'bkk-airport-yaksha.png', 'bkk-bus-counter.png', 'doha-baggage-v1.png', 'doha-cabin-v1.png', 'doha-checkin-v1.png', 'doha-gate-v1.png',
    'doha-immigration-v1.png', 'doha-lampbear-v1.png', 'doha-lounge-v1.png', 'doha-metro-v1.png', 'doha-orchard-v1.png', 'doha-sim-v1.png',
    'doha-train-v1.png', 'fra-tram.png', 'frankfurt-airport-info-hall-bit.png', 'frankfurt-arrival-v1.png', 'frankfurt-departure-v1.png',
    'frankfurt-reisezentrum-bit.png', 'haneda-cabin-qatar-pax-v1.png', 'haneda-cabin-turkish-pax-v1.png', 'haneda-checkin-qatar-v1.png',
    'haneda-exit-immigration-v2.png', 'haneda-security-v2.png', 'haneda-turkish-checkin-v1.png', 'honolulu-apt-market-bit.png',
    'honolulu-apt-plate-bit.png', 'honolulu-arrival-v1.png', 'honolulu-departure-v1.png', 'lis-airport-info.png', 'lis-airport-taxfree.png',
    'lis-metro.png', 'lis-tram-inside.png', 'lisbon-arrival-v1.png', 'lisbon-baggage-bit.png', 'lisbon-craft-shop-bit.png',
    'lisbon-departure-v1.png', 'lisbon-exit-immigration-bit.png', 'lisbon-gate-bit.png', 'lisbon-pastry-shop-bit.png', 'lon-bus.png', 'lon-taxi.png',
    'lon-tube.png', 'london-airport-info-bit.png', 'london-arrival-v1.png', 'london-checkin-bit.png', 'london-departure-v1.png',
    'london-left-luggage-bit.png', 'london-security-bit.png', 'london-station-info-bit.png', 'nairobi-checkin-v1.png', 'nairobi-dutyfree-v1.png',
    'nairobi-gate-v1.png', 'nairobi-immigration.png', 'nairobi-lounge-v2.png', 'nairobi-security-v1.png', 'nairobi-sim-v1.png',
    'newyork-airtrain-bit.png', 'newyork-arrival-v1.png', 'newyork-baggage-bit.png', 'newyork-customs-bit.png', 'newyork-departure-v1.png',
    'nyc-airport-gate.png', 'nyc-airport-info.png', 'nyc-taxi.png', 'nyc-whisper.png', 'rome-airport-bakery-bit.png', 'rome-airport-coffee-bit.png',
    'rome-airport-station-bit.png', 'rome-arrival-exit-bit.png', 'rome-arrival-v2.png', 'rome-departure-v2.png', 'rome-metro.png',
    'rome-train-interior-bit.png', 'rovaniemi-airport-counter-bit.png', 'rovaniemi-arrival-info-bit.png', 'rovaniemi-arrivals-v1.png',
    'rovaniemi-baggage-bit.png', 'rovaniemi-gate-v2.png', 'rovaniemi-immigration-bit.png', 'rovaniemi-security-v2.png', 'sin-airport-counter.png',
    'sin-butterfly-garden.png', 'sin-gondola-interior.png', 'sin-jewel-bg-dark.png', 'sin-mrt-interior.png', 'sin-ropeway-station.png',
    'singapore-arrival-v1.png', 'singapore-departure-v1.png', 'syd-arrival-lounge.png', 'syd-trs-counter.png', 'sydney-airport-station-bit.png',
    'sydney-arrival-v1.png', 'sydney-coffee-stand-bit.png', 'sydney-departure-v1.png', 'sydney-dutyfree-bit.png', 'sydney-gate-bit.png',
    'sydney-security-bit.png', 'zurich-airport-corridor-bit.png', 'zurich-arrival-v1.png', 'zurich-departure-v1.png', 'zurich-locker-info-bit.png',
    'zurich-train-interior-bit.png', 'zurich-tram-interior-bit.png',]
PLACE = dict([(b, 'out') for b in PLACE_OUT] + [(b, 'in') for b in PLACE_IN] + [(b, 'tr') for b in PLACE_TR])

NIGHT = [
    # 2027-01-02 場所ごとの背景(おちゃの絵78枚)
    'doha-souq-tea-bit.png', 'doha-souq-bench-bit.png', 'rome-trattoria-night-bit.png', 'bangkok-checkin-night-bit.png',
    'haneda-boarding-doha-bit.png', 'haneda-boarding-istanbul-bit.png', 'cabin-above-clouds-bit.png', 'london-hotel-night-bit.png',
    'rome-hotel-lobby-bit.png',
    'doha-souq-alley-v1.png', 'rovaniemi-bus-stop-snow-bit.png', 'rovaniemi-village-square-v1.png', 'singapore-street-v1.png', 'rome-bar.png', 'rovaniemi-hotel-lobby-bit.png', 'rovaniemi-postoffice-v1.png', 'rovaniemi-santa-office-v4.png',   # 2026-12-27 に見直して移した・足した絵
    'athens-hotel-roof.png', 'bkk-massage-night.png', 'bkk-river-night.png', 'fra-night-window.png', 'nyc-night-skyline.png', 'rome-terrace.png',
    'rovaniemi-airport-bus-bit.png', 'sin-jewel-bg-dark.png', 'sin-supertree-night.png', 'syd-bondi-evening.png', 'syd-observatory-hill-night.png',
    'syd-opera-night.png',]

# 表に無い絵の決まり(上から順に。JS でも同じ順で使う)
PLACE_RE = [
    (r'arrival|departure|gate|security|immig|baggage|checkin|check-in|customs|lounge|airport|-apt-|apt-|left-luggage|locker|station|metro|tube|train|tram-in|mrt|airtrain|cabin|dutyfree|taxfree|ropeway|gondola', 'tr'),
    (r'street|safari|corniche|souq|village|beach|park|bridge|hill|view|sunset|square|plaza|pier|harbour|quay|garden|terrace|roof|tram-stop|bus-stop|lake|river|coast|cliff|outdoor|walk|trail|path', 'out'),
]

# 話題 → (出てよい場所, 昼の絵だけか)
OUT_ONLY = ['umbrella', 'cloud', 'pigeon', 'duck', 'sandwich', 'grass', 'spot', 'shades', 'selfie', 'pancake', 'weather',
            'cups', 'flower', 'shortcut', 'closed', 'fake_check', 'alone']
OUT_TR = ['bus_late']
OUT_IN = ['balloon', 'photo', 'menu', 'eat', 'fruit', 'tour_flag', 'bracelet', 'ticket']
IN_TR = ['pics_ok', 'wifi']
DAY_ONLY = ['selfie', 'shades', 'cloud', 'umbrella', 'sunset']
WHY = {
    'umbrella': 'これから雨が降りそうだと教える(屋外だけ)', 'cloud': '空の雲を見上げる(屋外・昼)', 'pigeon': '朝から鳥がついてきた話(屋外)', 'duck': '今日アヒルに笑われた話(屋外)',
    'sandwich': '昼に鳥にサンドイッチを取られた話(屋外)', 'grass': '公園の芝生にすわる(屋外)', 'spot': '景色のいい場所(屋外)', 'weather': '天気の話(屋外)',
    'shades': '日ざしが強いからサングラスを(屋外・昼)', 'selfie': '日ざしで画面が見えない(屋外・昼)', 'pancake': 'まわりに店が見えないのに匂う(屋外)', 'bus_late': '乗り物を待つ(乗り場・駅)',
    'cups': '通りのカップ当て(屋外)', 'flower': '通りで花を押しつける(屋外)', 'shortcut': '細い通りの近道(屋外)', 'closed': '「あそこは閉まってる」(屋外)',
    'fake_check': '観光地のにせの取り締まり(屋外)', 'alone': '特別な店へ連れて行く(屋外)',
    'balloon': '風船(空港・乗り物の中では出さない)', 'photo': 'これの前で写真を(空港・乗り物の中では出さない)', 'menu': 'メニュー(食べる所がある場所)', 'eat': '何を食べているか(食べる所がある場所)',
    'fruit': '市場の果物(空港・乗り物の中では出さない)', 'tour_flag': 'ツアーの旗(空港・乗り物の中では出さない)', 'bracelet': '腕輪を押しつける(空港・乗り物の中では出さない)', 'ticket': 'ダフ屋(空港・乗り物の中では出さない)',
    'pics_ok': '「この中で」写真をとっていいか(屋内だけ)', 'wifi': 'この場所の Wi-Fi(屋内だけ)', 'sunset': '今夜の夕日(夜の絵では出さない)'}


def topic_at(k):
    """話題 k の (出てよい場所のリスト, 昼の絵だけか)"""
    at = ['out'] if k in OUT_ONLY else ['out', 'in'] if k in OUT_IN else ['in', 'tr'] if k in IN_TR else ['out', 'tr'] if k in OUT_TR else ['out', 'in', 'tr']
    return at, k in DAY_ONLY


def payload():
    return dict(pl=PLACE, nt=NIGHT, re=[[a, b] for a, b in PLACE_RE])
