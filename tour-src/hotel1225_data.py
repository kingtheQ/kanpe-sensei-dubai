# -*- coding: utf-8 -*-
"""2026-12-25(キング実機指摘「ホテルの中の場所が、地図で離れて見える」): 同じホテルの中の場所を、地図では1つの「ホテル」にまとめる。

地図の丸をなくすだけで、場面・場所の定義・開く順番・鍵(trip.js)・セーブ(save.seen は場面ごと)は変えない。
ホテルの丸を押すと「ホテルの中を選ぶ」▶の画面(hotel1225.js)が開き、中の場所の場面もそこから選ぶ。

HOTELS: ページ → { ホテルの場所: [ (場面, その場面の場所, 行の名前), … ] }。並びは物語の時間の順。
  場所がホテルとちがう行 = 前は地図で別の丸だった、ホテルの中の場所(食堂・屋上・廊下・部屋)。
  行の名前は英語だけ(選択画面の決まり)。
"""
HOTELS = {
    'doha': {'chotel': [('doh_city_h1', 'chotel', 'Check-in'), ('doh_city_h2', 'chotel', 'Hotel lobby'),
                        ('doh_city_h3', 'cbreak', 'Breakfast'), ('doh_city_h4', 'cbreak', 'Check-out')]},
    'athens': {'ahotel': [('ath_hotel1', 'ahotel', 'Check-in'), ('ath_x_hotel_roof', 'aroof', 'Rooftop'),
                          ('ath_hotel2', 'ahotel', 'Breakfast'), ('ath_hotel3', 'ahotel', 'Check-out')]},
    'rome': {'mhotel': [('rom_hotel1', 'mhotel', 'Check-in'), ('rom_x_hotel_terrace', 'mterrace', 'Roof terrace'),
                        ('rom_hotel_breakfast', 'mhotel', 'Breakfast'), ('rom_hotel_checkout', 'mhotel', 'Check-out')]},
    'zurich': {'zhotel': [('zur_hotel1', 'zhotel', 'Check-in'), ('zur_x_hotel_night_quiet', 'znight', 'The hallway'),
                          ('zur_hotel_breakfast', 'zhotel', 'Breakfast'), ('zur_hotel_checkout', 'zhotel', 'Check-out')]},
    'frankfurt': {'fhotel': [('fra_hotel1', 'fhotel', 'Check-in'), ('fra_x_hotel_night_skyline', 'fnight', 'Our room'),
                             ('fra_hotel_breakfast', 'fhotel', 'Breakfast'), ('fra_hotel_checkout', 'fhotel', 'Check-out')]},
    'london': {'uhotel': [('lon_hotel1', 'uhotel', 'Check-in'), ('lon_x_hotel_night_tea', 'unight', 'Our room'),
                          ('lon_hotel_breakfast', 'uhotel', 'Breakfast'), ('lon_hotel_checkout', 'uhotel', 'Check-out')]},
}

# 2026-01-02(キング「部屋は部屋の場面で」): 客室の絵で、ふたりが短く話すだけの「Our room」。相手・マイク・採点・日本語・声はなし。何も保存しない。
# ホテルの場所 → 客室の ART と台詞(w = lulu / king)。Check-in の行の次に出て、Check-in のあとに開く。
ROOMS = {
    'ahotel': {'art': 'athhotel', 'lines': [('lulu', 'King, look! There is a temple on the hill.'), ('king', 'Wow. What a great view.'),
                                            ('lulu', 'Shall we open the window?'), ('king', 'Yes, please.')]},
    'mhotel': {'art': 'romhotel', 'lines': [('lulu', 'Look at all those roofs!'), ('king', 'I can see a big dome.'),
                                            ('lulu', 'Shall we rest a little?'), ('king', 'Yes. My feet are tired.')]},
    'zhotel': {'art': 'zurhotel', 'lines': [('lulu', 'King, look! A river and an old church.'), ('king', 'It is so quiet here.'),
                                            ('lulu', 'Let us put our bags here.'), ('king', 'Good idea.')]},
}
ROOM_LABEL = 'Our room'
# 2027-01-02(キング「同じように直す」= 客室に入る順番もそろえる): 前からある「Our room」の場面も、Check-in のあとに開く。{場面: 先にすませる場面}
# もう遊んだ人の行は閉じない。Check-in はいつでも開いているので、止まる所はできない。チェックモードは今までどおり全部開く
NEED = {'fra_x_hotel_night_skyline': 'fra_hotel1', 'lon_x_hotel_night_tea': 'lon_hotel1'}

# 画面に出す英文。{a}=行の名前 / {b}=先にすませる行の名前(小文字)
TEXT = {
    'first': 'Welcome. Where would you like to go?',
    'back': 'Welcome back. Where would you like to go next?',       # タスク241 のナイロビのロビーと同じ文
    'line': {'day': '{a} opens tomorrow morning.', 'tod': '{a} opens in the morning.', 'after': '{a} comes after {b}.', 'lock': '{a} is not open yet.'},
    'tag': {'day': 'tomorrow morning', 'tod': 'in the morning', 'after': 'after {b}', 'lock': 'not yet'},
}


def inside(city=None):
    """地図で丸をなくす場所 → ホテルの場所"""
    out = {}
    for c, hs in HOTELS.items():
        if city and c != city: continue
        for h, rows in hs.items():
            for v, p, lab in rows:
                if p != h: out[p] = h
    return out


def check(city, places):
    """places: {場所の id: 場面のリスト}。行と場所の定義がずれていたら組み立てを止める(場面の抜け・重なり・順番)"""
    for h, rows in HOTELS.get(city, {}).items():
        for pid in dict.fromkeys(p for v, p, lab in rows):
            got = [v for v, p, lab in rows if p == pid]
            if pid not in places: raise SystemExit('hotel1225: %s に場所 %s がない' % (city, pid))
            if got != list(places[pid]): raise SystemExit('hotel1225: %s の %s の場面が行とちがう %s / %s' % (city, pid, got, places[pid]))
