# -*- coding: utf-8 -*-
"""タスク242: 出発までのルルの案内・英会話カフェ(全都市共通の流れ)・その国のカフェ。

キングの指摘(2026-12-15、カンペ先生の12項目のうち 9〜11):
 9. 出発までの時間はルルが案内する。「時間があるからどこに行く?」▶英会話カフェ ▶その国のカフェ ▶今日は寝る(寝る絵)。
10. 英会話カフェは全ての国で同じ仕組み。単語と先生だけ国ごとに変える。挨拶のあと「この後どうしますか」▶フリートーク ▶レッスン ▶帰る。
    レッスンはその国の場面で実際に出てきた単語を、先生が右上に絵のカードを出して日本語なしで教える。紫色の聞き返しは残す。
11. その国のカフェではその国の飲み物を並べる。何回か行くと顔なじみになる。各国1人の友達(fr_data.py)とは別物。

画面に出すのは英語だけ(日本語・「復習」「テスト」「測定」は出さない)。飲み物は公式の観光サイト・新聞などで、その国でふつうに飲まれていると確かめたものだけ。
アルコールは入れない。値段・数字は出さない。確認元は docs/pm/deliverables/242-report-v1.md に書いた。
"""
from window_data import star, OT, O

# 都市コード → (ページ, 英語の都市名, 場面の頭)
CITY = [
    ('hnd', 'tour', 'Tokyo', 'hnd_'),
    ('nbo', 'tour', 'Nairobi', 'nbo_'),
    ('doh', 'doha', 'Doha', 'doh_'),
    ('rvn', 'rovaniemi', 'Rovaniemi', 'rvn_'),
    ('ath', 'athens', 'Athens', 'ath_'),
    ('rom', 'rome', 'Rome', 'rom_'),
    ('zur', 'zurich', 'Zurich', 'zur_'),
    ('fra', 'frankfurt', 'Frankfurt', 'fra_'),
    ('lon', 'london', 'London', 'lon_'),
    ('lis', 'lisbon', 'Lisbon', 'lis_'),
    ('nyc', 'newyork', 'New York', 'nyc_'),
    ('hnl', 'honolulu', 'Honolulu', 'hnl_'),
    ('syd', 'sydney', 'Sydney', 'syd_'),
    ('sin', 'singapore', 'Singapore', 'sin_'),
    ('bkk', 'bangkok', 'Bangkok', 'bkk_'),
]
CODES = [c[0] for c in CITY]

# ---------- レッスンの単語(10): その都市の場面の台詞に実際に出てくる語(test_task242.py が台本の中にあるか確かめる) ----------
# 各都市15語 = 最初の5語(もとからの語。残す) + 足した10語(その都市の台詞に2回以上出る名詞。tests/test_words15.py が数える)。
# 足した語は、ほかの都市の語・もとの語とダブらない(同じ語は、並び CITY の先の都市だけが持つ)。
# (語, 絵カードの仮の絵(絵文字。本物の絵は PM 側。art-fix-list), 形) 形: a / an / pl(複数) / mass(数えない)
WORDS = {
    'hnd': [('passport', '🛂', 'a'), ('suitcase', '🧳', 'a'), ('boarding pass', '🎫', 'a'), ('airplane', '✈️', 'an'), ('ticket', '🎟️', 'a'),
           ('seat', '💺', 'a'), ('gate', '🛫', 'a'), ('window', '🪟', 'a'), ('card', '💳', 'a'), ('water', '💧', 'mass'), ('bag', '👜', 'a'), ('bottle', '🧴', 'a'), ('bin', '🗑️', 'a'), ('bench', '🪑', 'a'), ('captain', '🧑\u200d✈️', 'a')],
    'nbo': [('giraffe', '🦒', 'a'), ('zebra', '🦓', 'a'), ('lion', '🦁', 'a'), ('rhino', '🦏', 'a'), ('mask', '🎭', 'a'),
           ('cash', '💵', 'mass'), ('cloth', '🧵', 'mass'), ('juice', '🧃', 'mass'), ('car', '🚗', 'a'), ('cake', '🍰', 'a'), ('bread', '🍞', 'mass'), ('paper', '📄', 'mass'), ('museum', '🏛️', 'a'), ('vegetable', '🥦', 'a'), ('milk', '🥛', 'mass')],
    'doh': [('scarf', '🧣', 'a'), ('boat', '⛵', 'a'), ('cardamom', '🌿', 'mass'), ('dates', '🌴', 'pl'), ('ribbon', '🎀', 'a'),
           ('sea', '🌊', 'a'), ('market', '🧺', 'a'), ('shop', '🏪', 'a'), ('fish', '🐟', 'a'), ('train', '🚆', 'a'), ('hotel', '🏨', 'a'), ('door', '🚪', 'a'), ('breakfast', '🍳', 'mass'), ('mint', '🍃', 'mass'), ('lamb', '🍖', 'mass')],
    'rvn': [('reindeer', '🦌', 'a'), ('sleigh', '🛷', 'a'), ('postcard', '📮', 'a'), ('gloves', '🧤', 'pl'), ('blanket', '🛏️', 'a'),
           ('sky', '🌌', 'a'), ('lights', '💡', 'pl'), ('village', '🏘️', 'a'), ('snow', '❄️', 'mass'), ('soup', '🍲', 'mass'), ('gift', '🎁', 'a'), ('office', '🏢', 'an'), ('clothes', '👕', 'pl'), ('boots', '🥾', 'pl'), ('jacket', '🧥', 'a')],
    'ath': [('sandals', '🩴', 'pl'), ('sunglasses', '🕶️', 'pl'), ('camera', '📷', 'a'), ('taxi', '🚕', 'a'), ('restaurant', '🍽️', 'a'),
           ('coffee', '☕', 'mass'), ('hill', '⛰️', 'a'), ('honey', '🍯', 'mass'), ('flower', '🌼', 'a'), ('lemonade', '🥤', 'mass'), ('stones', '🪨', 'pl'), ('orange', '🍊', 'an'), ('eyes', '👀', 'pl'), ('yogurt', '🥣', 'mass'), ('olives', '🫒', 'pl')],
    'rom': [('cone', '🍦', 'a'), ('dome', '⛪', 'a'), ('taxi', '🚕', 'a'), ('carriage', '🚃', 'a'), ('ticket', '🎫', 'a'),
           ('pasta', '🍝', 'mass'), ('cheese', '🧀', 'mass'), ('platform', '🛤️', 'a'), ('street', '🛣️', 'a'), ('hand', '✋', 'a'), ('plate', '🍽️', 'a'), ('pepper', '🫑', 'mass'), ('tomato', '🍅', 'a'), ('piano', '🎹', 'a'), ('pistachio', '🥜', 'mass')],
    'zur': [('tram', '🚋', 'a'), ('chocolate', '🍫', 'mass'), ('watch', '⌚', 'a'), ('fountain', '⛲', 'a'), ('map', '🗺️', 'a'),
           ('lake', '🏞️', 'a'), ('locker', '🔐', 'a'), ('fondue', '🫕', 'mass'), ('receipt', '🧾', 'a'), ('pot', '🥘', 'a'), ('mountains', '🏔️', 'pl'), ('box', '📦', 'a'), ('sign', '🪧', 'a'), ('towers', '🗼', 'pl'), ('sun', '☀️', 'a')],
    'fra': [('pretzel', '🥨', 'a'), ('tram', '🚋', 'a'), ('statue', '🗿', 'a'), ('sword', '🗡️', 'a'), ('jug', '🏺', 'a'),
           ('apple', '🍎', 'an'), ('station', '🚉', 'a'), ('mug', '🍵', 'a'), ('ice', '🧊', 'mass'), ('sauce', '🥫', 'mass'), ('onions', '🧅', 'pl'), ('football', '⚽', 'a'), ('lift', '🛗', 'a'), ('bakery', '🥖', 'a'), ('cathedral', '⛪', 'a')],
    'lon': [('clock', '🕰️', 'a'), ('hat', '🎩', 'a'), ('tea', '☕', 'mass'), ('coins', '🪙', 'pl'), ('suitcase', '🧳', 'a'),
           ('underground', '🚇', 'an'), ('dog', '🐕', 'a'), ('lounge', '🛋️', 'a'), ('liquids', '🧪', 'pl'), ('pounds', '💷', 'pl'), ('pudding', '🍮', 'mass'), ('key', '🔑', 'a'), ('escalator', '⏫', 'an'), ('officer', '👮', 'an'), ('terminal', '🏬', 'a')],
    'lis': [('tram', '🚋', 'a'), ('tile', '🟦', 'a'), ('cork', '🍾', 'mass'), ('bus', '🚌', 'a'), ('airplane', '✈️', 'an'),
           ('screen', '🖥️', 'a'), ('coriander', '🌱', 'mass'), ('wallet', '👛', 'a'), ('money', '💰', 'mass'), ('clams', '🦪', 'pl'), ('pastry', '🥐', 'a'), ('fingers', '☝️', 'pl'), ('aisle', '🚶', 'an'), ('festival', '🎉', 'a'), ('driver', '🧑', 'a')],
    'nyc': [('taxi', '🚕', 'a'), ('magnet', '🧲', 'a'), ('statue', '🗽', 'a'), ('shoes', '👟', 'pl'), ('laptop', '💻', 'a'),
           ('music', '🎵', 'mass'), ('bagel', '🥯', 'a'), ('umbrella', '☂️', 'an'), ('pastrami', '🥩', 'mass'), ('dollars', '💲', 'pl'), ('stickers', '🏷️', 'pl'), ('park', '🌳', 'a'), ('gallery', '🖼️', 'a'), ('steps', '🪜', 'pl'), ('list', '📋', 'a')],
    'hnl': [('lei', '🌺', 'a'), ('ukulele', '🎸', 'a'), ('orchid', '🌸', 'an'), ('shave ice', '🍧', 'mass'), ('trolley', '🚎', 'a'),
           ('fruit', '🍇', 'mass'), ('book', '📖', 'a'), ('salad', '🥗', 'a'), ('nuts', '🥜', 'pl'), ('plants', '🪴', 'pl'), ('cart', '🛒', 'a'), ('shuttle', '🚐', 'a'), ('rainbow', '🌈', 'a'), ('sunscreen', '🧴', 'mass'), ('diamond', '🔷', 'a')],
    'syd': [('koala', '🐨', 'a'), ('kangaroo', '🦘', 'a'), ('ferry', '⛴️', 'a'), ('bridge', '🌉', 'a'), ('toy', '🧸', 'a'),
           ('beach', '🏖️', 'a'), ('house', '🏠', 'a'), ('harbour', '⚓', 'a'), ('flags', '🚩', 'pl'), ('biscuits', '🍪', 'pl'), ('shopkeeper', '🧑\u200d💼', 'a'), ('pocket', '👝', 'a'), ('lifeguard', '🏊', 'a'), ('baby', '👶', 'a'), ('souvenir', '🛍️', 'a')],
    'sin': [('chicken rice', '🍛', 'mass'), ('microphone', '🎤', 'a'), ('phone', '📱', 'a'), ('camera', '📷', 'a'), ('chili', '🌶️', 'mass'),
           ('stall', '🍢', 'a'), ('gum', '🍬', 'mass'), ('merlion', '🧜', 'a'), ('tissue', '🧻', 'mass'), ('tray', '🥡', 'a'), ('noodles', '🍜', 'pl'), ('drinks', '🍹', 'pl'), ('room', '🛌', 'a'), ('table', '🍴', 'a'), ('food', '🍱', 'mass')],
    'bkk': [('boat', '🚤', 'a'), ('shrimp', '🦐', 'mass'), ('lime', '🍋', 'a'), ('river', '🏞️', 'a'), ('coins', '🪙', 'pl'),
           ('stamp', '🔖', 'a'), ('building', '🏬', 'a'), ('website', '🌐', 'a'), ('temple', '🛕', 'a'), ('skytrain', '🚈', 'a'), ('shorts', '🩳', 'pl'), ('pants', '👖', 'pl'), ('peanuts', '🥜', 'pl'), ('button', '🔘', 'a'), ('gem', '💎', 'a')],
}


def lesson_pair(w, form):
    """先生: 「This is a giraffe. What is this?」 → 自分: 「It is a giraffe.」(日本語なし)"""
    if form == 'pl':
        return ("Look at the card. These are %s. What are these?" % w, "", star("They are %s." % w), "")
    if form == 'mass':
        return ("Look at the card. This is %s. What is this?" % w, "", star("It is %s." % w), "")
    art = 'an' if form == 'an' else 'a'
    return ("Look at the card. This is %s %s. What is this?" % (art, w), "", star("It is %s %s." % (art, w)), "")


def lesson_vid(code):
    return '%s_les242' % code


# ---------- その国のカフェの飲み物(確認済みのものだけ。2〜3品) ----------
# (表示と注文の言い方, 店員が出すときの呼び名, 仮の絵)
DRINKS = {
    'nbo': [('a chai', 'chai', '🍵'), ('a Kenyan coffee', 'Kenyan coffee', '☕'), ('cash', '💵', 'mass'), ('cloth', '🧵', 'mass'), ('juice', '🧃', 'mass'), ('car', '🚗', 'a'), ('cake', '🍰', 'a'), ('bread', '🍞', 'mass'), ('paper', '📄', 'mass'), ('museum', '🏛️', 'a'), ('vegetable', '🥦', 'a'), ('milk', '🥛', 'mass')],
    'doh': [('a karak tea', 'karak tea', '🍵'), ('an Arabic coffee', 'Arabic coffee', '☕'), ('sea', '🌊', 'a'), ('market', '🧺', 'a'), ('shop', '🏪', 'a'), ('fish', '🐟', 'a'), ('train', '🚆', 'a'), ('hotel', '🏨', 'a'), ('door', '🚪', 'a'), ('breakfast', '🍳', 'mass'), ('mint', '🍃', 'mass'), ('lamb', '🍖', 'mass')],
    'rvn': [('a filter coffee', 'filter coffee', '☕'), ('a blueberry juice', 'blueberry juice', '🫐'), ('a non-alcoholic glogi', 'glogi', '🍷'), ('sky', '🌌', 'a'), ('lights', '💡', 'pl'), ('village', '🏘️', 'a'), ('snow', '❄️', 'mass'), ('soup', '🍲', 'mass'), ('gift', '🎁', 'a'), ('office', '🏢', 'an'), ('clothes', '👕', 'pl'), ('boots', '🥾', 'pl'), ('jacket', '🧥', 'a')],
    'ath': [('a Greek coffee', 'Greek coffee', '☕'), ('a frappe', 'frappe', '🧋'), ('a freddo espresso', 'freddo espresso', '🧊'), ('coffee', '☕', 'mass'), ('hill', '⛰️', 'a'), ('honey', '🍯', 'mass'), ('flower', '🌼', 'a'), ('lemonade', '🥤', 'mass'), ('stones', '🪨', 'pl'), ('orange', '🍊', 'an'), ('eyes', '👀', 'pl'), ('yogurt', '🥣', 'mass'), ('olives', '🫒', 'pl')],
    'rom': [('an espresso', 'espresso', '☕'), ('a cappuccino', 'cappuccino', '☕'), ('a caffe macchiato', 'caffe macchiato', '☕'), ('pasta', '🍝', 'mass'), ('cheese', '🧀', 'mass'), ('platform', '🛤️', 'a'), ('street', '🛣️', 'a'), ('hand', '✋', 'a'), ('plate', '🍽️', 'a'), ('pepper', '🫑', 'mass'), ('tomato', '🍅', 'a'), ('piano', '🎹', 'a'), ('pistachio', '🥜', 'mass')],
    'zur': [('a hot chocolate', 'hot chocolate', '🍫'), ('an Ovomaltine', 'Ovomaltine', '🥛'), ('a Rivella', 'Rivella', '🥤'), ('lake', '🏞️', 'a'), ('locker', '🔐', 'a'), ('fondue', '🫕', 'mass'), ('receipt', '🧾', 'a'), ('pot', '🥘', 'a'), ('mountains', '🏔️', 'pl'), ('box', '📦', 'a'), ('sign', '🪧', 'a'), ('towers', '🗼', 'pl'), ('sun', '☀️', 'a')],
    'fra': [('an apple spritzer', 'apple spritzer', '🍏'), ('a coffee', 'coffee', '☕'), ('a Spezi', 'Spezi', '🥤'), ('apple', '🍎', 'an'), ('station', '🚉', 'a'), ('mug', '🍵', 'a'), ('ice', '🧊', 'mass'), ('sauce', '🥫', 'mass'), ('onions', '🧅', 'pl'), ('football', '⚽', 'a'), ('lift', '🛗', 'a'), ('bakery', '🥖', 'a'), ('cathedral', '⛪', 'a')],
    'lon': [('a tea with milk', 'tea', '🫖'), ('a flat white', 'flat white', '☕'), ('a hot chocolate', 'hot chocolate', '🍫'), ('underground', '🚇', 'an'), ('dog', '🐕', 'a'), ('lounge', '🛋️', 'a'), ('liquids', '🧪', 'pl'), ('pounds', '💷', 'pl'), ('pudding', '🍮', 'mass'), ('key', '🔑', 'a'), ('escalator', '⏫', 'an'), ('officer', '👮', 'an'), ('terminal', '🏬', 'a')],
    'lis': [('a bica', 'bica', '☕'), ('a galao', 'galao', '🥛'), ('a meia de leite', 'meia de leite', '☕'), ('screen', '🖥️', 'a'), ('coriander', '🌱', 'mass'), ('wallet', '👛', 'a'), ('money', '💰', 'mass'), ('clams', '🦪', 'pl'), ('pastry', '🥐', 'a'), ('fingers', '☝️', 'pl'), ('aisle', '🚶', 'an'), ('festival', '🎉', 'a'), ('driver', '🧑', 'a')],
    'nyc': [('a coffee', 'coffee', '☕'), ('an egg cream', 'egg cream', '🥤'), ('an iced coffee', 'iced coffee', '🧊'), ('music', '🎵', 'mass'), ('bagel', '🥯', 'a'), ('umbrella', '☂️', 'an'), ('pastrami', '🥩', 'mass'), ('dollars', '💲', 'pl'), ('stickers', '🏷️', 'pl'), ('park', '🌳', 'a'), ('gallery', '🖼️', 'a'), ('steps', '🪜', 'pl'), ('list', '📋', 'a')],
    'hnl': [('a Kona coffee', 'Kona coffee', '☕'), ('a POG juice', 'POG juice', '🧃'), ('a pineapple juice', 'pineapple juice', '🍍'), ('fruit', '🍇', 'mass'), ('book', '📖', 'a'), ('salad', '🥗', 'a'), ('nuts', '🥜', 'pl'), ('plants', '🪴', 'pl'), ('cart', '🛒', 'a'), ('shuttle', '🚐', 'a'), ('rainbow', '🌈', 'a'), ('sunscreen', '🧴', 'mass'), ('diamond', '🔷', 'a')],
    'syd': [('a flat white', 'flat white', '☕'), ('a long black', 'long black', '☕'), ('an iced coffee', 'iced coffee', '🧊'), ('beach', '🏖️', 'a'), ('house', '🏠', 'a'), ('harbour', '⚓', 'a'), ('flags', '🚩', 'pl'), ('biscuits', '🍪', 'pl'), ('shopkeeper', '🧑‍💼', 'a'), ('pocket', '👝', 'a'), ('lifeguard', '🏊', 'a'), ('baby', '👶', 'a'), ('souvenir', '🛍️', 'a')],
    'sin': [('a kopi', 'kopi', '☕'), ('a teh tarik', 'teh tarik', '🍵'), ('a bandung', 'bandung', '🥤'), ('stall', '🍢', 'a'), ('gum', '🍬', 'mass'), ('merlion', '🧜', 'a'), ('tissue', '🧻', 'mass'), ('tray', '🥡', 'a'), ('noodles', '🍜', 'pl'), ('drinks', '🍹', 'pl'), ('room', '🛌', 'a'), ('table', '🍴', 'a'), ('food', '🍱', 'mass')],
    'bkk': [('a Thai iced tea', 'Thai iced tea', '🧋'), ('a Thai iced coffee', 'Thai iced coffee', '🧊'), ('a coconut water', 'coconut water', '🥥'), ('stamp', '🔖', 'a'), ('building', '🏬', 'a'), ('website', '🌐', 'a'), ('temple', '🛕', 'a'), ('skytrain', '🚈', 'a'), ('shorts', '🩳', 'pl'), ('pants', '👖', 'pl'), ('peanuts', '🥜', 'pl'), ('button', '🔘', 'a'), ('gem', '💎', 'a')],
}
ALCOHOL = ('beer', 'wine', 'whisky', 'whiskey', 'ouzo', 'raki', 'sake', 'gin', 'rum', 'vodka', 'cocktail', 'mulled wine', 'liqueur', 'grappa', 'schnapps')

# その国のカフェの場面を置く元の場面(背景・店員の声は元の場面のものを使う)。羽田(日本)は出発までの待ち時間がないので無し
CAFE_BASE = {
    'nbo': 'nbo_java1', 'doh': 'doh_city_t1', 'rvn': 'rvn_village1', 'ath': 'ath_cafe1', 'rom': 'rom_cafe1', 'zur': 'zur_cafe1',
    'fra': 'fra_cafe1', 'lon': 'lon_cafe1', 'lis': 'lis_cafe1', 'nyc': 'nyc_cafe1', 'hnl': 'hnl_cafe1', 'syd': 'syd_cafe1',
    'sin': 'sin_hawker1', 'bkk': 'bkk_cafe1'}
REGULAR_AT = 3   # 3回目から顔なじみ(店員が覚えている)

GREET_FIRST = "Hello! Welcome. What would you like?"
GREET_AGAIN = "Hello again! Nice to see you. What would you like today?"
GREET_REGULAR = "Welcome back! You are a regular here now. What would you like today?"


def cafe_vid(code, k):
    return '%s_cafe242%s' % (code, k)   # k: '' 1回目 / 'b' 2回目 / 'r' 3回目から


def _cafe_scene(code, k, base):
    greet = {'': GREET_FIRST, 'b': GREET_AGAIN, 'r': GREET_REGULAR}[k]
    opts = [O('d%d' % i, "%s%s, please." % (d[0][0].upper(), d[0][1:]), "", rep=("Here you are. Enjoy your %s." % d[1], ""))
            for i, d in enumerate(DRINKS[code])]
    return dict(id=cafe_vid(code, k), who=base['who'], bg=base['bg'], sp=base['sp'], intro='',
                pairs=[OT(greet, "", opts),
                       ("How is it?", "", star("It is very good. Thank you!"), ""),
                       ("I am glad you like it. Come again!", "", star("See you again!"), "")],
                words=[], conv=1, flow2=1, cafe242=1)


def add(D):
    """data.D に足す: レッスン(15都市×15語)・その国のカフェ(14都市×3=初回・2回目・顔なじみ)"""
    by = dict((x['id'], x) for x in D)
    for code in CODES:
        D.append(dict(id=lesson_vid(code), who='Teacher', bg='schoolK', sp='eikai_teacher', intro='',
                      pairs=[lesson_pair(w, f) for (w, _e, f) in WORDS[code]], words=[], conv=1, flow2=1, les242=1))
    for code, bvid in CAFE_BASE.items():
        base = by[bvid]
        for k in ('', 'b', 'r'):
            D.append(_cafe_scene(code, k, base))


# ---------- ルルの案内(出発まで時間があるとき) ----------
GUIDE_Q = "We have some time. Where shall we go?"
GUIDE = [('eng', "Let's go to the English cafe."), ('local', "Let's go to a local cafe."), ('sleep', "Let's go to bed early today.")]
SLEEP_LINE = "Good night, King."

# ---------- 英会話カフェ(先生の場面)の、あいさつのあとのメニュー ----------
MENU_Q = "What would you like to do next?"
MENU = [('free', "Let's have a free talk."), ('lesson', "Can I have a lesson?"), ('home', "I have to go home now.")]
FREE_DONE = ["That was a nice talk!", "I enjoyed our talk.", "Thank you for the nice talk."]

# フリートークの予備(中継 /chat が使えないとき・失敗したとき、先生がこの中から話を続ける。会話が毎回同じ短さで終わらないように)
ACK = ["I see.", "Oh, really?", "That sounds nice.", "Thank you for telling me.", "Interesting!", "Good to hear.", "Ah, okay.", "I like that."]
TOPIC = ["What did you see today?", "What did you eat today?", "Do you like this city?", "What is your favorite food?", "Where do you want to go next?",
         "Do you like tea or coffee?", "What do you do on weekends?", "Do you like sunny days or rainy days?", "What is your favorite place here?",
         "Did you take any photos today?", "Do you like walking around the city?", "What do you want to buy here?"]


def city_topics(code):
    """都市ごとの話題: レッスンの単語を使った軽い質問(単語は場面に出てくるものだけ)"""
    out = []
    for (w, _e, f) in WORDS[code][:5]:
        out.append("Did you see %s here?" % (w if f in ('pl', 'mass') else ('an ' if f == 'an' else 'a ') + w))
    return out


def payload(page):
    here = [c for c in CITY if c[1] == page]
    c = {}
    for (code, _p, en, _pre) in here:
        c[code] = dict(en=en, les=lesson_vid(code), w=[[w, e] for (w, e, _f) in WORDS[code]],
                       cafe=dict((k, cafe_vid(code, k)) for k in ('', 'b', 'r')) if code in CAFE_BASE else None,
                       base=CAFE_BASE.get(code), top=city_topics(code))
    return dict(c=c, g=dict(q=GUIDE_Q, o=GUIDE, sleep=SLEEP_LINE), m=dict(q=MENU_Q, o=MENU, done=FREE_DONE),
                ack=ACK, top=TOPIC, reg=REGULAR_AT)
