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
from word_ipa_data import WORD_IPA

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
# 単語カードは、日本語のカタカナ語として日常で使われ意味が分かる語(passport・taxi・coffee など)と、カタカナ語だが意味がずれる語(stamp・pants・sign など)を使わない。
# 除いた語の一覧は katakana_words.py(tests/test_words15.py が、戻っていないか毎回確かめる)。
# 各都市は最大15語。台詞に出る、絵で伝わる名詞のうち、カタカナ語でないものだけが入る(足りない都市は15語に届かない)。語はどの都市ともダブらない(単複・派生形も同じ語。並び CITY の先の都市が持つ)。
# (語, 絵カードの仮の絵(絵文字。本物の絵は PM 側。art-fix-list), 形) 形: a / an / pl(複数) / mass(数えない)
WORDS = {
    'hnd': [('aisle', '🚶', 'an'), ('son', '👦', 'a'), ('leaves', '🍃', 'pl'), ('chopsticks', '🥢', 'pl'), ('shrine', '⛩️', 'a'), ('kite', '🪁', 'a'), ('blossoms', '🌸', 'pl'), ('bamboo', '🎋', 'mass'), ('goldfish', '🐟', 'a'), ('frog', '🐸', 'a'), ('fox', '🦊', 'a'), ('pond', '🪷', 'a'), ('crow', '🐦\u200d⬛', 'a'), ('envelope', '✉️', 'an'), ('carp', '🎏', 'a')],
    'nbo': [('giraffe', '🦒', 'a'), ('rhino', '🦏', 'a'), ('daughter', '👧', 'a'), ('maize', '🌽', 'mass'), ('passengers', '🧳', 'pl'), ('wall', '🧱', 'a'), ('trees', '🌳', 'pl'), ('hippo', '🦛', 'a'), ('leopard', '🐆', 'a'), ('warthog', '🐗', 'a'), ('hut', '🛖', 'a'), ('vulture', '🦅', 'a'), ('nest', '🪺', 'a'), ('ostrich', '🐦', 'an'), ('antelope', '🦌', 'an')],
    'doh': [('cardamom', '🌿', 'mass'), ('dates', '🌴', 'pl'), ('dhow', '🛶', 'a'), ('clothes', '👚', 'pl'), ('tooth', '🦷', 'a'), ('shelf', '🗄️', 'a'), ('shoulders', '💪', 'pl'), ('dunes', '🏜️', 'pl'), ('incense', '🪔', 'mass'), ('lizard', '🦎', 'a'), ('scorpion', '🦂', 'a'), ('pomegranate', '🍎', 'a'), ('goat', '🐐', 'a'), ('sheep', '🐑', 'a'), ('beard', '🧔', 'a')],
    'rvn': [('reindeer', '🦌', 'a'), ('sleigh', '🛷', 'a'), ('dill', '🌿', 'mass'), ('antlers', '🫎', 'pl'), ('grandson', '🧒', 'a'), ('liquorice', '🍬', 'mass'), ('toes', '🦶', 'pl'), ('luggage', '🧳', 'mass'), ('farm', '🚜', 'a'), ('meal', '🍽️', 'a'), ('nose', '👃', 'a'), ('owl', '🦉', 'an'), ('icicle', '🧊', 'an'), ('woodpecker', '🐦', 'a'), ('chimney', '🏠', 'a')],
    'ath': [('mastic', '🌳', 'mass'), ('bream', '🐠', 'a'), ('grandfather', '👴', 'a'), ('grandmother', '👵', 'a'), ('octopus', '🐙', 'an'), ('parents', '👪', 'pl'), ('souvlaki', '🍢', 'mass'), ('moussaka', '🍆', 'mass'), ('pita', '🫓', 'a'), ('gyros', '🥙', 'pl'), ('sardine', '🐟', 'a'), ('ruins', '🏛️', 'pl'), ('donkey', '🫏', 'a'), ('figs', '🟣', 'pl'), ('bees', '🐝', 'pl')],
    'rom': [('carriage', '🚃', 'a'), ('stairs', '🪜', 'pl'), ('keyhole', '🗝️', 'a'), ('mouth', '👄', 'a'), ('student', '🧑\u200d🎓', 'a'), ('neck', '🧣', 'a'), ('oxtail', '🍲', 'mass'), ('chestnuts', '🌰', 'pl'), ('dough', '🫓', 'mass'), ('cobblestones', '🪨', 'pl'), ('sparrow', '🐦', 'a'), ('puddle', '💧', 'a'), ('awning', '⛱️', 'an'), ('bricks', '🧱', 'pl'), ('vines', '🍇', 'pl')],
    'zur': [('fountain', '⛲', 'a'), ('colleagues', '🧑\u200d💼', 'pl'), ('railway', '🚂', 'a'), ('stroller', '👶', 'a'), ('veal', '🥩', 'mass'), ('painter', '🎨', 'a'), ('swans', '🦢', 'pl'), ('feet', '🦶', 'pl'), ('cow', '🐄', 'a'), ('glacier', '🏔️', 'a'), ('marmot', '🐿️', 'a'), ('ducks', '🦆', 'pl'), ('meadow', '🌼', 'a'), ('hedgehog', '🦔', 'a'), ('acorns', '🌰', 'pl')],
    'fra': [('statue', '🗿', 'a'), ('jug', '🏺', 'a'), ('embankment', '🏗️', 'an'), ('horseradish', '🥬', 'mass'), ('furniture', '🛋️', 'mass'), ('voucher', '🎟️', 'a'), ('children', '🧒', 'pl'), ('barge', '🚢', 'a'), ('stork', '🐦', 'a'), ('broom', '🧹', 'a'), ('dumplings', '🥟', 'pl'), ('pears', '🍐', 'pl'), ('crumbs', '🍞', 'pl'), ('rooster', '🐓', 'a'), ('goose', '🪿', 'a')],
    'lon': [('unicycle', '🚲', 'a'), ('pets', '🐾', 'pl'), ('fog', '🌫️', 'mass'), ('drizzle', '🌦️', 'mass'), ('raven', '🐦\u200d⬛', 'a'), ('robin', '🐦', 'a'), ('badger', '🦡', 'a'), ('postbox', '📮', 'a'), ('moat', '🏰', 'a'), ('drawbridge', '🌉', 'a'), ('crumpet', '🥞', 'a'), ('busker', '🎻', 'a'), ('moss', '🌿', 'mass'), ('horse', '🐎', 'a'), ('dustbin', '🗑️', 'a')],
    'lis': [('bark', '🪵', 'mass'), ('cod', '🎣', 'a'), ('funicular', '🚡', 'a'), ('shore', '🏖️', 'a'), ('paddle', '🛶', 'a'), ('seagull', '🕊️', 'a'), ('lighthouse', '🗼', 'a'), ('cliff', '🪨', 'a'), ('rooftops', '🏠', 'pl'), ('alley', '🏘️', 'an'), ('fisherman', '🎣', 'a'), ('crab', '🦀', 'a'), ('squid', '🦑', 'a'), ('peacock', '🦚', 'a'), ('hilltop', '⛰️', 'a')],
    'nyc': [('breed', '🐕', 'a'), ('skyscraper', '🏙️', 'a'), ('raccoon', '🦝', 'a'), ('hydrant', '🚒', 'a'), ('crosswalk', '🚸', 'a'), ('sidewalk', '🛣️', 'a'), ('doorman', '🧑\u200d💼', 'a'), ('carousel', '🎠', 'a'), ('newsstand', '📰', 'a'), ('mural', '🖼️', 'a'), ('pothole', '🕳️', 'a'), ('ladder', '🪜', 'a'), ('lamppost', '💡', 'a'), ('chipmunk', '🐿️', 'a'), ('squirrel', '🐿️', 'a')],
    'hnl': [('aunt', '👩', 'an'), ('insect', '🪲', 'an'), ('plumeria', '🌺', 'a'), ('lanai', '🏡', 'a'), ('poi', '🥣', 'mass'), ('poke', '🥗', 'mass'), ('taro', '🍠', 'mass'), ('turtle', '🐢', 'a'), ('whale', '🐋', 'a'), ('volcano', '🌋', 'a'), ('seaweed', '🌿', 'mass'), ('coral', '🪸', 'mass'), ('shark', '🦈', 'a'), ('sandcastle', '🏰', 'a'), ('gecko', '🦎', 'a')],
    'syd': [('bluebottles', '🪼', 'pl'), ('shopkeeper', '🧑\u200d💼', 'a'), ('wharf', '⚓', 'a'), ('brim', '🧢', 'a'), ('jellyfish', '🪼', 'a'), ('persimmons', '🟠', 'pl'), ('oat', '🌾', 'mass'), ('possum', '🐭', 'a'), ('cockatoo', '🦜', 'a'), ('magpie', '🐦', 'a'), ('ibis', '🐦', 'an'), ('pebbles', '🪨', 'pl'), ('crayfish', '🦞', 'a'), ('flies', '🪰', 'pl'), ('sunflower', '🌻', 'a')],
    'sin': [('nephew', '🧑', 'a'), ('hawker', '🧑\u200d🍳', 'a'), ('seller', '🧑\u200d🌾', 'a'), ('parrot', '🦜', 'a'), ('otter', '🦦', 'an'), ('skewers', '🍢', 'pl'), ('lightning', '⚡', 'mass'), ('kingfisher', '🐦', 'a'), ('hornbill', '🐦', 'a'), ('waterfall', '🏞️', 'a'), ('ferns', '🌿', 'pl'), ('lotus', '🪷', 'a'), ('bicycle', '🚲', 'a'), ('butterflies', '🦋', 'pl'), ('mosquito', '🦟', 'a')],
    'bkk': [('corridor', '🏢', 'a'), ('eel', '🐍', 'an'), ('canal', '🏞️', 'a'), ('wok', '🍳', 'a'), ('spire', '🗼', 'a'), ('pottery', '🏺', 'mass'), ('raft', '🛶', 'a'), ('dragonfly', '🦋', 'a'), ('prawns', '🦐', 'pl'), ('riverbank', '🌊', 'a'), ('tortoise', '🐢', 'a'), ('doorway', '🚪', 'a'), ('fireflies', '✨', 'pl'), ('orchard', '🌳', 'an'), ('longboat', '🛶', 'a')],
}

# 2026-12-20(キング「2回目に行っても同じ単語カードしか出てこない。行くたびに違う単語カードが出る形に(都市ごとに15語、カタカナ語なし、都市間でダブりなしのルールは維持)」):
# 全都市を15語にした。台詞に出る名詞だけでは15語に届かない都市があるため(words15-katakana-report-v1.md)、足りない分はその都市に合う、絵で伝わる名詞(カタカナ語でない・ダブりなし)を足した。
# 台詞に出ない語は THEME に名前がある(tests/test_words15.py が「台詞に出る か THEME にある」を確かめる)。レッスンは1回5語で、行くたびにまだ出ていない語から選ぶ(cafe242.js)。
THEME = {c: [w for (w, _e, _f) in ws] for c, ws in {
    'hnd': [('chopsticks', '🥢', 'pl'), ('shrine', '⛩️', 'a'), ('kite', '🪁', 'a'), ('blossoms', '🌸', 'pl'), ('bamboo', '🎋', 'mass'), ('goldfish', '🐟', 'a'), ('frog', '🐸', 'a'), ('fox', '🦊', 'a'), ('pond', '🪷', 'a'), ('crow', '🐦\u200d⬛', 'a'), ('envelope', '✉️', 'an'), ('carp', '🎏', 'a')],
    'nbo': [('hippo', '🦛', 'a'), ('leopard', '🐆', 'a'), ('warthog', '🐗', 'a'), ('hut', '🛖', 'a'), ('vulture', '🦅', 'a'), ('nest', '🪺', 'a'), ('ostrich', '🐦', 'an'), ('antelope', '🦌', 'an')],
    'doh': [('dunes', '🏜️', 'pl'), ('incense', '🪔', 'mass'), ('lizard', '🦎', 'a'), ('scorpion', '🦂', 'a'), ('pomegranate', '🍎', 'a'), ('goat', '🐐', 'a'), ('sheep', '🐑', 'a'), ('beard', '🧔', 'a')],
    'rvn': [('owl', '🦉', 'an'), ('icicle', '🧊', 'an'), ('woodpecker', '🐦', 'a'), ('chimney', '🏠', 'a')],
    'ath': [('ruins', '🏛️', 'pl'), ('donkey', '🫏', 'a'), ('figs', '🟣', 'pl'), ('bees', '🐝', 'pl')],
    'rom': [('chestnuts', '🌰', 'pl'), ('dough', '🫓', 'mass'), ('cobblestones', '🪨', 'pl'), ('sparrow', '🐦', 'a'), ('puddle', '💧', 'a'), ('awning', '⛱️', 'an'), ('bricks', '🧱', 'pl'), ('vines', '🍇', 'pl')],
    'zur': [('cow', '🐄', 'a'), ('glacier', '🏔️', 'a'), ('marmot', '🐿️', 'a'), ('ducks', '🦆', 'pl'), ('meadow', '🌼', 'a'), ('hedgehog', '🦔', 'a'), ('acorns', '🌰', 'pl')],
    'fra': [('barge', '🚢', 'a'), ('stork', '🐦', 'a'), ('broom', '🧹', 'a'), ('dumplings', '🥟', 'pl'), ('pears', '🍐', 'pl'), ('crumbs', '🍞', 'pl'), ('rooster', '🐓', 'a'), ('goose', '🪿', 'a')],
    'lon': [('fog', '🌫️', 'mass'), ('drizzle', '🌦️', 'mass'), ('raven', '🐦\u200d⬛', 'a'), ('robin', '🐦', 'a'), ('badger', '🦡', 'a'), ('postbox', '📮', 'a'), ('moat', '🏰', 'a'), ('drawbridge', '🌉', 'a'), ('crumpet', '🥞', 'a'), ('busker', '🎻', 'a'), ('moss', '🌿', 'mass'), ('horse', '🐎', 'a'), ('dustbin', '🗑️', 'a')],
    'lis': [('seagull', '🕊️', 'a'), ('lighthouse', '🗼', 'a'), ('cliff', '🪨', 'a'), ('rooftops', '🏠', 'pl'), ('alley', '🏘️', 'an'), ('fisherman', '🎣', 'a'), ('crab', '🦀', 'a'), ('squid', '🦑', 'a'), ('peacock', '🦚', 'a'), ('hilltop', '⛰️', 'a')],
    'nyc': [('skyscraper', '🏙️', 'a'), ('raccoon', '🦝', 'a'), ('hydrant', '🚒', 'a'), ('crosswalk', '🚸', 'a'), ('sidewalk', '🛣️', 'a'), ('doorman', '🧑\u200d💼', 'a'), ('carousel', '🎠', 'a'), ('newsstand', '📰', 'a'), ('mural', '🖼️', 'a'), ('pothole', '🕳️', 'a'), ('ladder', '🪜', 'a'), ('lamppost', '💡', 'a'), ('chipmunk', '🐿️', 'a'), ('squirrel', '🐿️', 'a')],
    'hnl': [('turtle', '🐢', 'a'), ('whale', '🐋', 'a'), ('volcano', '🌋', 'a'), ('seaweed', '🌿', 'mass'), ('coral', '🪸', 'mass'), ('shark', '🦈', 'a'), ('sandcastle', '🏰', 'a'), ('gecko', '🦎', 'a')],
    'syd': [('possum', '🐭', 'a'), ('cockatoo', '🦜', 'a'), ('magpie', '🐦', 'a'), ('ibis', '🐦', 'an'), ('pebbles', '🪨', 'pl'), ('crayfish', '🦞', 'a'), ('flies', '🪰', 'pl'), ('sunflower', '🌻', 'a')],
    'sin': [('parrot', '🦜', 'a'), ('otter', '🦦', 'an'), ('skewers', '🍢', 'pl'), ('lightning', '⚡', 'mass'), ('kingfisher', '🐦', 'a'), ('hornbill', '🐦', 'a'), ('waterfall', '🏞️', 'a'), ('ferns', '🌿', 'pl'), ('lotus', '🪷', 'a'), ('bicycle', '🚲', 'a'), ('butterflies', '🦋', 'pl'), ('mosquito', '🦟', 'a')],
    'bkk': [('eel', '🐍', 'an'), ('canal', '🏞️', 'a'), ('wok', '🍳', 'a'), ('spire', '🗼', 'a'), ('pottery', '🏺', 'mass'), ('raft', '🛶', 'a'), ('dragonfly', '🦋', 'a'), ('prawns', '🦐', 'pl'), ('riverbank', '🌊', 'a'), ('tortoise', '🐢', 'a'), ('doorway', '🚪', 'a'), ('fireflies', '✨', 'pl'), ('orchard', '🌳', 'an'), ('longboat', '🛶', 'a')],
}.items()}
LESSON_N = 5   # 1回のレッスンで出す語の数(行くたびに入れかわる)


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
    'nbo': [('a chai', 'chai', '🍵'), ('a Kenyan coffee', 'Kenyan coffee', '☕')],
    'doh': [('a karak tea', 'karak tea', '🍵'), ('an Arabic coffee', 'Arabic coffee', '☕')],
    'rvn': [('a filter coffee', 'filter coffee', '☕'), ('a blueberry juice', 'blueberry juice', '🫐'), ('a non-alcoholic glogi', 'glogi', '🍷')],
    'ath': [('a Greek coffee', 'Greek coffee', '☕'), ('a frappe', 'frappe', '🧋'), ('a freddo espresso', 'freddo espresso', '🧊')],
    'rom': [('an espresso', 'espresso', '☕'), ('a cappuccino', 'cappuccino', '☕'), ('a caffe macchiato', 'caffe macchiato', '☕')],
    'zur': [('a hot chocolate', 'hot chocolate', '🍫'), ('an Ovomaltine', 'Ovomaltine', '🥛'), ('a Rivella', 'Rivella', '🥤')],
    'fra': [('an apple spritzer', 'apple spritzer', '🍏'), ('a coffee', 'coffee', '☕'), ('a Spezi', 'Spezi', '🥤')],
    'lon': [('a tea with milk', 'tea', '🫖'), ('a flat white', 'flat white', '☕'), ('a hot chocolate', 'hot chocolate', '🍫')],
    'lis': [('a bica', 'bica', '☕'), ('a galao', 'galao', '🥛'), ('a meia de leite', 'meia de leite', '☕')],
    'nyc': [('a coffee', 'coffee', '☕'), ('an egg cream', 'egg cream', '🥤'), ('an iced coffee', 'iced coffee', '🧊')],
    'hnl': [('a Kona coffee', 'Kona coffee', '☕'), ('a POG juice', 'POG juice', '🧃'), ('a pineapple juice', 'pineapple juice', '🍍')],
    'syd': [('a flat white', 'flat white', '☕'), ('a long black', 'long black', '☕'), ('an iced coffee', 'iced coffee', '🧊')],
    'sin': [('a kopi', 'kopi', '☕'), ('a teh tarik', 'teh tarik', '🍵'), ('a bandung', 'bandung', '🥤')],
    'bkk': [('a Thai iced tea', 'Thai iced tea', '🧋'), ('a Thai iced coffee', 'Thai iced coffee', '🧊'), ('a coconut water', 'coconut water', '🥥')],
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
    # 単語が5語に足りない都市(カタカナ語を除いたため)は、単語に関係ない軽い質問で5つにそろえる
    for q in ("How was your day?", "What did you like here?", "Is this your first time here?", "What will you do next?", "Do you like this city?"):
        if len(out) >= 5: break
        out.append(q)
    return out


def payload(page):
    here = [c for c in CITY if c[1] == page]
    c = {}
    for (code, _p, en, _pre) in here:
        c[code] = dict(en=en, les=lesson_vid(code), w=[[w, e, '/%s/' % WORD_IPA[w]] for (w, e, _f) in WORDS[code]],
                       cafe=dict((k, cafe_vid(code, k)) for k in ('', 'b', 'r')) if code in CAFE_BASE else None,
                       base=CAFE_BASE.get(code), top=city_topics(code))
    return dict(c=c, g=dict(q=GUIDE_Q, o=GUIDE, sleep=SLEEP_LINE), m=dict(q=MENU_Q, o=MENU, done=FREE_DONE),
                ack=ACK, top=TOPIC, reg=REGULAR_AT, ln=LESSON_N)
