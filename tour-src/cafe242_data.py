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

# ---------- 単語カード(英会話カフェのレッスン。先生が絵のカードを出して、日本語なしで教える) ----------
# 2026-12-23(キング「単語カードの枚数を増やす。欲張って60枚ぐらい/都市。何回もこのゲームができるように、やればやるほど味が出る形に。ただし出し方で縛らない」):
#  ・語の決まり: 日本語でカタカナになっている語は、意味がずれた和製英語も含めて例外なしで除く(katakana_words.py。tests/test_words1223.py が毎回確かめる)。
#    絵で意味が渡せる具体的な物だけ。都市間でダブりなし(単複・派生形も同じ語。並び CITY の先の都市が持つ)。その都市と関係のない語は数合わせで入れない。
#  ・この決まりで選ぶと、どの都市も60語に届かなかった(15〜37語・合わせて360語)。足りない数と理由は docs/pm/deliverables/words1223-report-v1.md。
#    これまでの225語のうち78語(pets・postbox・neck・cardamom など)もカタカナ語だったので外した(外した語と理由も同じ報告書)。
#  ・出し方の組(GROUP): A=その都市の初めの場面の台詞に出る語 / B=再訪・寄り道の場面の台詞に出る語 / C=英会話カフェで回る、その都市の旅の語 / D=何回も遊ぶと出てくる、その都市の少し深い語。
#    組は「どれから出すか」の順だけで、回数では縛らない(cafe242.js lesPick): まだ見ていないカードをいつも先に出す。A・C から出し、B は再訪したら(または A・C を見終えたら)、
#    D は前の旅を終えていたら(または A・B・C を見終えたら)まじる。レッスンを続ければ1周のうちに全部集められる。
#  ・カードの絵: 1語1枚のドット絵 tour/assets/art/words/<語>.png(32x32。tour-src/wordart/make.py が作る。弾かれた絵はレシピを直して1枚だけ作り直せる)。
#    (語, 絵が読めないときの仮の絵文字, 形) 形: a / an / pl(複数) / mass(数えない)
#  ・THEME: 台詞に出ない語(その都市に合う語として足したもの)。GROUP: 語 → 組。
WORDS = {
    'hnd': [('aisle', '🚶', 'an'), ('son', '👦', 'a'), ('chopsticks', '🥢', 'pl'), ('shrine', '⛩️', 'a'), ('blossoms', '🌸', 'pl'), ('envelope', '✉️', 'an'), ('goldfish', '🐟', 'a'), ('frog', '🐸', 'a'), ('fox', '🦊', 'a'), ('pond', '🪷', 'a'), ('crow', '🐦\u200d⬛', 'a'), ('fireworks', '🎆', 'pl'), ('deer', '🦌', 'a'), ('tangerine', '🍊', 'a'), ('chrysanthemum', '🏵️', 'a'), ('cicada', '❔', 'a'), ('heron', '❔', 'a'), ('earplugs', '❔', 'pl'), ('abacus', '🧮', 'an'), ('pheasant', '❔', 'a'), ('tadpole', '❔', 'a'), ('scarecrow', '❔', 'a'), ('blowfish', '🐡', 'a'), ('quail', '❔', 'a'), ('flounder', '❔', 'a'), ('scallion', '❔', 'a'), ('chick', '🐤', 'a')],
    'nbo': [('giraffe', '🦒', 'a'), ('rhino', '🦏', 'a'), ('daughter', '👧', 'a'), ('fingerprint', '\U0001fac6', 'a'), ('maize', '🌽', 'mass'), ('passengers', '🧳', 'pl'), ('hippo', '🦛', 'a'), ('warthog', '🐗', 'a'), ('vulture', '🦅', 'a'), ('antelope', '🦌', 'an'), ('nest', '🪺', 'a'), ('baboon', '🐒', 'a'), ('anthill', '❔', 'an'), ('porcupine', '❔', 'a'), ('termite', '❔', 'a'), ('aardvark', '❔', 'an'), ('eland', '❔', 'an'), ('locust', '🦗', 'a'), ('gourd', '❔', 'a'), ('wheelbarrow', '❔', 'a'), ('cattle', '🐄', 'pl'), ('downpour', '🌧️', 'a'), ('thorn', '❔', 'a')],
    'doh': [('clothes', '👚', 'pl'), ('tooth', '🦷', 'a'), ('maze', '❔', 'a'), ('dunes', '🏜️', 'pl'), ('lizard', '🦎', 'a'), ('scorpion', '🦂', 'a'), ('pomegranate', '🍎', 'a'), ('beard', '🧔', 'a'), ('mustache', '❔', 'a'), ('grouper', '🐟', 'a'), ('thermometer', '🌡️', 'a'), ('hourglass', '⏳', 'an'), ('dromedary', '🐪', 'a'), ('fort', '🏰', 'a'), ('birdcage', '❔', 'a')],
    'rvn': [('reindeer', '🦌', 'a'), ('sleigh', '🛷', 'a'), ('antlers', '🫎', 'pl'), ('toes', '🦶', 'pl'), ('postmark', '📮', 'a'), ('skylight', '🪟', 'a'), ('nose', '👃', 'a'), ('grandson', '🧒', 'a'), ('sled', '🛷', 'a'), ('owl', '🦉', 'an'), ('icicle', '🧊', 'an'), ('chimney', '🏠', 'a'), ('snowflake', '❄️', 'a'), ('fireplace', '🔥', 'a'), ('firewood', '🪵', 'mass'), ('footprints', '👣', 'pl'), ('parcel', '📦', 'a'), ('birch', '🌳', 'a'), ('flashlight', '🔦', 'a'), ('porridge', '🥣', 'mass'), ('mailbag', '✉️', 'a'), ('snow globe', '🔮', 'a'), ('woodpecker', '🐦', 'a'), ('walrus', '🦭', 'a'), ('elk', '🫎', 'an'), ('yarn', '🧶', 'mass'), ('tripod', '📷', 'a'), ('hooves', '🦌', 'pl'), ('lumberjack', '🪓', 'a'), ('bonfire', '🔥', 'a'), ('herring', '🐟', 'a'), ('snowplow', '🚜', 'a'), ('spruce', '🌲', 'a'), ('twig', '🌿', 'a'), ('grouse', '🐦', 'a'), ('embers', '🔥', 'pl'), ('weasel', '🐾', 'a')],
    'ath': [('grandmother', '👵', 'a'), ('grandfather', '👴', 'a'), ('bream', '🐟', 'a'), ('octopus', '🐙', 'an'), ('ruins', '🏛️', 'pl'), ('figs', '🟣', 'pl'), ('bees', '🐝', 'pl'), ('cucumber', '🥒', 'a'), ('beehive', '🐝', 'a'), ('vase', '🏺', 'a'), ('windmill', '🌬️', 'a'), ('spinach', '🥬', 'mass'), ('sundial', '🕰️', 'a'), ('swordfish', '🐟', 'a'), ('snail', '🐌', 'a'), ('lyre', '🎵', 'a'), ('beekeeper', '🐝', 'a'), ('sculptor', '🗿', 'a'), ('barley', '🌾', 'mass'), ('quince', '🍐', 'a'), ('amphitheater', '🏟️', 'an'), ('fishmonger', '🐟', 'a'), ('urn', '⚱️', 'an'), ('thunderbolt', '⚡', 'a'), ('hen', '🐔', 'a')],
    'rom': [('pillar', '🏛️', 'a'), ('carriage', '🚃', 'a'), ('stairs', '🪜', 'pl'), ('keyhole', '🗝️', 'a'), ('student', '🧑\u200d🎓', 'a'), ('cobblestones', '🪨', 'pl'), ('puddle', '💧', 'a'), ('sparrow', '🐦', 'a'), ('chestnuts', '🌰', 'pl'), ('dough', '🫓', 'mass'), ('vines', '🍇', 'pl'), ('toothpick', '🦷', 'a'), ('yolk', '🥚', 'a'), ('grater', '🧀', 'a'), ('aqueduct', '🌉', 'an'), ('tomb', '🪦', 'a'), ('starling', '🐦', 'a'), ('banister', '🪜', 'a'), ('pickpocket', '👜', 'a'), ('rolling pin', '🫓', 'a'), ('oleander', '🌸', 'an'), ('bell tower', '🔔', 'a'), ('crate', '📦', 'a')],
    'zur': [('railway', '🚆', 'a'), ('church', '⛪', 'a'), ('colleagues', '🧑\u200d💼', 'pl'), ('stroller', '👶', 'a'), ('veal', '🥩', 'mass'), ('cow', '🐄', 'a'), ('glacier', '🏔️', 'a'), ('meadow', '🌼', 'a'), ('streetcar', '🚋', 'a'), ('steamboat', '🛳️', 'a'), ('jetty', '🌊', 'a'), ('signpost', '🪧', 'a'), ('dandelion', '🌼', 'a'), ('steeple', '⛪', 'a'), ('haystack', '🌾', 'a'), ('hedgehog', '🦔', 'a'), ('acorns', '🌰', 'pl'), ('pitchfork', '🔱', 'a'), ('turnip', '🥬', 'a'), ('grasshopper', '🦗', 'a'), ('ladybug', '🐞', 'a'), ('swallow', '🐦', 'a'), ('viaduct', '🌉', 'a'), ('toboggan', '🛷', 'a'), ('cog', '⚙️', 'a'), ('pendulum', '🕰️', 'a')],
    'fra': [('statue', '🗽', 'a'), ('arrow', '➡️', 'an'), ('embankment', '🏞️', 'an'), ('barge', '🚢', 'a'), ('dumplings', '🥟', 'pl'), ('stork', '🐦', 'a'), ('padlock', '🔒', 'a'), ('loaf', '🍞', 'a'), ('wheat', '🌾', 'mass'), ('pig', '🐖', 'a'), ('nutcracker', '🪖', 'a'), ('quill', '🪶', 'a'), ('rooster', '🐓', 'a'), ('broom', '🧹', 'a'), ('crumbs', '🍞', 'pl'), ('fossil', '🐚', 'a'), ('blindfold', '🙈', 'a'), ('willow', '🌳', 'a'), ('horseshoe', '🧲', 'a'), ('airship', '🎈', 'an')],
    'lon': [('unicycle', '🎪', 'a'), ('raven', '🐦\u200d⬛', 'a'), ('drizzle', '🌦️', 'mass'), ('busker', '🎻', 'a'), ('moat', '🏰', 'a'), ('drawbridge', '🌉', 'a'), ('raindrop', '💧', 'a'), ('wellies', '🥾', 'pl'), ('stilts', '🎪', 'pl'), ('robin', '🐦', 'a'), ('badger', '🦡', 'a'), ('dustbin', '🗑️', 'a'), ('throne', '👑', 'a'), ('daffodil', '🌼', 'a'), ('parakeet', '🦜', 'a'), ('brolly', '☂️', 'a'), ('jester', '🃏', 'a'), ('bandstand', '🎶', 'a'), ('thistle', '🌸', 'a')],
    'lis': [('bark', '🪵', 'mass'), ('tin', '🥫', 'a'), ('well', '❔', 'a'), ('peacock', '🦚', 'a'), ('monastery', '🏛️', 'a'), ('funicular', '🚡', 'a'), ('cod', '🐟', 'a'), ('shore', '🏖️', 'a'), ('seagull', '🕊️', 'a'), ('alley', '🏘️', 'an'), ('hilltop', '⛰️', 'a'), ('handrail', '❔', 'a'), ('washing line', '👕', 'a'), ('flowerpot', '🪴', 'a'), ('squid', '🦑', 'a'), ('lighthouse', '🗼', 'a'), ('cliff', '🪨', 'a'), ('caravel', '⛵', 'a'), ('belfry', '🔔', 'a'), ('cave', '❔', 'a')],
    'nyc': [('sidewalk', '🛣️', 'a'), ('squirrel', '🐿️', 'a'), ('breed', '🐕', 'a'), ('rowboat', '🚣', 'a'), ('paw', '🐾', 'a'), ('pedestal', '❔', 'a'), ('skyscraper', '🏙️', 'a'), ('hydrant', '🚒', 'a'), ('crosswalk', '🚸', 'a'), ('newsstand', '📰', 'a'), ('lamppost', '💡', 'a'), ('fire escape', '❔', 'a'), ('stoplight', '🚦', 'a'), ('turnstile', '❔', 'a'), ('water tower', '❔', 'a'), ('pigeon', '🐦', 'a'), ('dinosaur', '🦕', 'a'), ('newspaper', '🗞️', 'a'), ('confetti', '🎊', 'mass'), ('mural', '🖼️', 'a'), ('pothole', '🕳️', 'a'), ('chipmunk', '🐿️', 'a'), ('brownstone', '❔', 'a'), ('scaffolding', '🏗️', 'mass'), ('jackhammer', '❔', 'a'), ('sea lion', '🦭', 'a'), ('dogwood', '❔', 'a'), ('cornbread', '🌽', 'mass'), ('snowstorm', '🌨️', 'a')],
    'hnl': [('insect', '🪲', 'an'), ('aunt', '👩', 'an'), ('volcano', '🌋', 'a'), ('seaweed', '🌿', 'mass'), ('shark', '🦈', 'a'), ('sandcastle', '🏰', 'a'), ('starfish', '⭐', 'a'), ('seashell', '🐚', 'a'), ('lava', '🌋', 'mass'), ('sea urchin', '❔', 'a'), ('humpback', '🐋', 'a'), ('sugarcane', '🎋', 'mass'), ('gecko', '🦎', 'a'), ('conch', '🐚', 'a'), ('driftwood', '🪵', 'mass'), ('flying fish', '❔', 'a'), ('myna', '🐦', 'a'), ('breadfruit', '❔', 'a'), ('banyan', '🌳', 'a'), ('canteen', '❔', 'a')],
    'syd': [('persimmons', '🟠', 'pl'), ('shopkeeper', '🧑\u200d💼', 'a'), ('wharf', '⚓', 'a'), ('brim', '👒', 'a'), ('bluebottles', '🪼', 'pl'), ('jellyfish', '🪼', 'a'), ('binoculars', '🔭', 'pl'), ('telescope', '🔭', 'a'), ('observatory', '🔭', 'an'), ('cockatoo', '🦜', 'a'), ('magpie', '🐦', 'a'), ('ibis', '🐦', 'an'), ('flies', '🪰', 'pl'), ('pebbles', '🪨', 'pl'), ('platypus', '🦫', 'a'), ('echidna', '🦔', 'an'), ('freckles', '❔', 'pl'), ('cormorant', '🐦', 'a'), ('crayfish', '🦞', 'a'), ('sunflower', '🌻', 'a'), ('joey', '🦘', 'a'), ('hailstones', '🧊', 'pl'), ('sandstone', '🪨', 'mass'), ('abalone', '🐚', 'an'), ('wren', '🐦', 'a'), ('cassowary', '🐦', 'a'), ('cuttlefish', '🦑', 'a'), ('barnacle', '❔', 'a')],
    'sin': [('fridge', '🧊', 'a'), ('waterfall', '🏞️', 'a'), ('nephew', '🧑', 'a'), ('ant', '🐜', 'an'), ('walkway', '🌉', 'a'), ('parrot', '🦜', 'a'), ('otter', '🦦', 'an'), ('skewers', '🍢', 'pl'), ('kingfisher', '🐦', 'a'), ('hornbill', '🐦', 'a'), ('ferns', '🌿', 'pl'), ('lotus', '🪷', 'a'), ('bicycle', '🚲', 'a'), ('ladle', '🥄', 'a'), ('cockles', '🐚', 'pl'), ('rainforest', '🌳', 'a'), ('kumquat', '🍊', 'a'), ('firecrackers', '🧨', 'pl'), ('mantis', '🦗', 'a'), ('centipede', '🐛', 'a'), ('cobweb', '🕸️', 'a'), ('sunbird', '🐦', 'a'), ('treetop', '🌳', 'a')],
    'bkk': [('watermelon', '🍉', 'a'), ('porcelain', '🫖', 'mass'), ('prawns', '🦐', 'pl'), ('corridor', '🏢', 'a'), ('eel', '🐍', 'an'), ('wok', '🍳', 'a'), ('spire', '🗼', 'a'), ('pottery', '🏺', 'mass'), ('dragonfly', '🪰', 'a'), ('tortoise', '🐢', 'a'), ('doorway', '🚪', 'a'), ('fireflies', '✨', 'pl'), ('orchard', '🌳', 'an'), ('longboat', '🛶', 'a'), ('riverbank', '🌊', 'a'), ('monk', '🧘', 'a'), ('catfish', '🐟', 'a'), ('longan', '❔', 'a'), ('egret', '🐦', 'an'), ('eggplant', '🍆', 'an'), ('silkworm', '🐛', 'a'), ('paddy', '🌾', 'a'), ('serpent', '🐍', 'a'), ('chisel', '🪚', 'a')],
}

THEME = {
    'hnd': ['chopsticks', 'shrine', 'blossoms', 'envelope', 'goldfish', 'frog', 'fox', 'pond', 'crow', 'fireworks', 'deer', 'tangerine', 'chrysanthemum', 'cicada', 'heron', 'earplugs', 'abacus', 'pheasant', 'tadpole', 'scarecrow', 'blowfish', 'quail', 'flounder', 'scallion', 'chick'],
    'nbo': ['fingerprint', 'hippo', 'warthog', 'vulture', 'antelope', 'nest', 'baboon', 'anthill', 'porcupine', 'termite', 'aardvark', 'eland', 'locust', 'gourd', 'wheelbarrow', 'cattle', 'downpour', 'thorn'],
    'doh': ['dunes', 'lizard', 'scorpion', 'pomegranate', 'beard', 'mustache', 'grouper', 'thermometer', 'hourglass', 'dromedary', 'fort', 'birdcage'],
    'rvn': ['owl', 'icicle', 'chimney', 'snowflake', 'fireplace', 'firewood', 'footprints', 'parcel', 'birch', 'flashlight', 'porridge', 'mailbag', 'woodpecker', 'walrus', 'elk', 'yarn', 'tripod', 'hooves', 'lumberjack', 'bonfire', 'herring', 'snowplow', 'spruce', 'twig', 'grouse', 'embers', 'weasel'],
    'ath': ['ruins', 'figs', 'bees', 'cucumber', 'beehive', 'vase', 'windmill', 'spinach', 'sundial', 'swordfish', 'snail', 'lyre', 'beekeeper', 'sculptor', 'barley', 'quince', 'amphitheater', 'fishmonger', 'urn', 'thunderbolt', 'hen'],
    'rom': ['cobblestones', 'puddle', 'sparrow', 'chestnuts', 'dough', 'vines', 'toothpick', 'yolk', 'grater', 'aqueduct', 'tomb', 'starling', 'banister', 'pickpocket', 'rolling pin', 'oleander', 'bell tower', 'crate'],
    'zur': ['cow', 'glacier', 'meadow', 'streetcar', 'steamboat', 'jetty', 'signpost', 'dandelion', 'steeple', 'haystack', 'hedgehog', 'acorns', 'pitchfork', 'turnip', 'grasshopper', 'ladybug', 'swallow', 'viaduct', 'toboggan', 'cog', 'pendulum'],
    'fra': ['barge', 'dumplings', 'stork', 'padlock', 'loaf', 'wheat', 'pig', 'nutcracker', 'quill', 'rooster', 'broom', 'crumbs', 'fossil', 'blindfold', 'willow', 'horseshoe', 'airship'],
    'lon': ['raven', 'drizzle', 'busker', 'moat', 'drawbridge', 'raindrop', 'wellies', 'stilts', 'robin', 'badger', 'dustbin', 'throne', 'daffodil', 'parakeet', 'brolly', 'jester', 'bandstand', 'thistle'],
    'lis': ['seagull', 'alley', 'hilltop', 'handrail', 'washing line', 'flowerpot', 'squid', 'lighthouse', 'cliff', 'caravel', 'belfry', 'cave'],
    'nyc': ['sidewalk', 'rowboat', 'skyscraper', 'hydrant', 'crosswalk', 'newsstand', 'lamppost', 'fire escape', 'stoplight', 'turnstile', 'water tower', 'pigeon', 'dinosaur', 'newspaper', 'confetti', 'mural', 'pothole', 'chipmunk', 'brownstone', 'scaffolding', 'jackhammer', 'sea lion', 'dogwood', 'cornbread', 'snowstorm'],
    'hnl': ['volcano', 'seaweed', 'shark', 'sandcastle', 'starfish', 'seashell', 'lava', 'sea urchin', 'humpback', 'sugarcane', 'gecko', 'conch', 'driftwood', 'flying fish', 'myna', 'breadfruit', 'banyan', 'canteen'],
    'syd': ['telescope', 'cockatoo', 'magpie', 'ibis', 'flies', 'pebbles', 'platypus', 'echidna', 'freckles', 'cormorant', 'crayfish', 'sunflower', 'joey', 'hailstones', 'sandstone', 'abalone', 'wren', 'cassowary', 'cuttlefish', 'barnacle'],
    'sin': ['parrot', 'otter', 'skewers', 'kingfisher', 'hornbill', 'ferns', 'lotus', 'bicycle', 'ladle', 'cockles', 'rainforest', 'kumquat', 'firecrackers', 'mantis', 'centipede', 'cobweb', 'sunbird', 'treetop'],
    'bkk': ['eel', 'wok', 'spire', 'pottery', 'dragonfly', 'tortoise', 'doorway', 'fireflies', 'orchard', 'longboat', 'riverbank', 'monk', 'catfish', 'longan', 'egret', 'eggplant', 'silkworm', 'paddy', 'serpent', 'chisel'],
}

GROUP = {
    'hnd': {'aisle': 'A', 'son': 'A', 'chopsticks': 'C', 'shrine': 'C', 'blossoms': 'C', 'envelope': 'C', 'goldfish': 'C', 'frog': 'C', 'fox': 'C', 'pond': 'C', 'crow': 'C', 'fireworks': 'C', 'deer': 'C', 'tangerine': 'C', 'chrysanthemum': 'C', 'cicada': 'C', 'heron': 'C', 'earplugs': 'D', 'abacus': 'D', 'pheasant': 'D', 'tadpole': 'D', 'scarecrow': 'D', 'blowfish': 'D', 'quail': 'D', 'flounder': 'D', 'scallion': 'D', 'chick': 'D'},
    'nbo': {'giraffe': 'A', 'rhino': 'A', 'daughter': 'A', 'fingerprint': 'A', 'maize': 'B', 'passengers': 'B', 'hippo': 'C', 'warthog': 'C', 'vulture': 'C', 'antelope': 'C', 'nest': 'C', 'baboon': 'C', 'anthill': 'C', 'porcupine': 'C', 'termite': 'D', 'aardvark': 'D', 'eland': 'D', 'locust': 'D', 'gourd': 'D', 'wheelbarrow': 'D', 'cattle': 'D', 'downpour': 'D', 'thorn': 'D'},
    'doh': {'clothes': 'B', 'tooth': 'B', 'maze': 'B', 'dunes': 'C', 'lizard': 'C', 'scorpion': 'C', 'pomegranate': 'C', 'beard': 'C', 'mustache': 'C', 'grouper': 'C', 'thermometer': 'C', 'hourglass': 'C', 'dromedary': 'D', 'fort': 'D', 'birdcage': 'D'},
    'rvn': {'reindeer': 'A', 'sleigh': 'A', 'antlers': 'A', 'toes': 'A', 'postmark': 'A', 'skylight': 'A', 'nose': 'B', 'grandson': 'B', 'sled': 'B', 'owl': 'C', 'icicle': 'C', 'chimney': 'C', 'snowflake': 'C', 'fireplace': 'C', 'firewood': 'C', 'footprints': 'C', 'parcel': 'C', 'birch': 'C', 'flashlight': 'C', 'porridge': 'C', 'mailbag': 'C', 'snow globe': 'D', 'woodpecker': 'D', 'walrus': 'D', 'elk': 'D', 'yarn': 'D', 'tripod': 'D', 'hooves': 'D', 'lumberjack': 'D', 'bonfire': 'D', 'herring': 'D', 'snowplow': 'D', 'spruce': 'D', 'twig': 'D', 'grouse': 'D', 'embers': 'D', 'weasel': 'D'},
    'ath': {'grandmother': 'B', 'grandfather': 'B', 'bream': 'B', 'octopus': 'B', 'ruins': 'C', 'figs': 'C', 'bees': 'C', 'cucumber': 'C', 'beehive': 'C', 'vase': 'C', 'windmill': 'C', 'spinach': 'C', 'sundial': 'C', 'swordfish': 'C', 'snail': 'C', 'lyre': 'D', 'beekeeper': 'D', 'sculptor': 'D', 'barley': 'D', 'quince': 'D', 'amphitheater': 'D', 'fishmonger': 'D', 'urn': 'D', 'thunderbolt': 'D', 'hen': 'D'},
    'rom': {'pillar': 'A', 'carriage': 'A', 'stairs': 'A', 'keyhole': 'B', 'student': 'B', 'cobblestones': 'C', 'puddle': 'C', 'sparrow': 'C', 'chestnuts': 'C', 'dough': 'C', 'vines': 'C', 'toothpick': 'C', 'yolk': 'C', 'grater': 'C', 'aqueduct': 'C', 'tomb': 'D', 'starling': 'D', 'banister': 'D', 'pickpocket': 'D', 'rolling pin': 'D', 'oleander': 'D', 'bell tower': 'D', 'crate': 'D'},
    'zur': {'railway': 'A', 'church': 'A', 'colleagues': 'B', 'stroller': 'B', 'veal': 'B', 'cow': 'C', 'glacier': 'C', 'meadow': 'C', 'streetcar': 'C', 'steamboat': 'C', 'jetty': 'C', 'signpost': 'C', 'dandelion': 'C', 'steeple': 'C', 'haystack': 'C', 'hedgehog': 'D', 'acorns': 'D', 'pitchfork': 'D', 'turnip': 'D', 'grasshopper': 'D', 'ladybug': 'D', 'swallow': 'D', 'viaduct': 'D', 'toboggan': 'D', 'cog': 'D', 'pendulum': 'D'},
    'fra': {'statue': 'A', 'arrow': 'A', 'embankment': 'B', 'barge': 'C', 'dumplings': 'C', 'stork': 'C', 'padlock': 'C', 'loaf': 'C', 'wheat': 'C', 'pig': 'C', 'nutcracker': 'C', 'quill': 'C', 'rooster': 'D', 'broom': 'D', 'crumbs': 'D', 'fossil': 'D', 'blindfold': 'D', 'willow': 'D', 'horseshoe': 'D', 'airship': 'D'},
    'lon': {'unicycle': 'A', 'raven': 'B', 'drizzle': 'C', 'busker': 'C', 'moat': 'C', 'drawbridge': 'C', 'raindrop': 'C', 'wellies': 'C', 'stilts': 'C', 'robin': 'D', 'badger': 'D', 'dustbin': 'D', 'throne': 'D', 'daffodil': 'D', 'parakeet': 'D', 'brolly': 'D', 'jester': 'D', 'bandstand': 'D', 'thistle': 'D'},
    'lis': {'bark': 'A', 'tin': 'A', 'well': 'A', 'peacock': 'B', 'monastery': 'B', 'funicular': 'B', 'cod': 'B', 'shore': 'B', 'seagull': 'C', 'alley': 'C', 'hilltop': 'C', 'handrail': 'C', 'washing line': 'C', 'flowerpot': 'C', 'squid': 'C', 'lighthouse': 'C', 'cliff': 'D', 'caravel': 'D', 'belfry': 'D', 'cave': 'D'},
    'nyc': {'sidewalk': 'A', 'squirrel': 'B', 'breed': 'B', 'rowboat': 'B', 'paw': 'B', 'pedestal': 'B', 'skyscraper': 'C', 'hydrant': 'C', 'crosswalk': 'C', 'newsstand': 'C', 'lamppost': 'C', 'fire escape': 'C', 'stoplight': 'C', 'turnstile': 'C', 'water tower': 'C', 'pigeon': 'C', 'dinosaur': 'C', 'newspaper': 'C', 'confetti': 'C', 'mural': 'D', 'pothole': 'D', 'chipmunk': 'D', 'brownstone': 'D', 'scaffolding': 'D', 'jackhammer': 'D', 'sea lion': 'D', 'dogwood': 'D', 'cornbread': 'D', 'snowstorm': 'D'},
    'hnl': {'insect': 'A', 'aunt': 'B', 'volcano': 'C', 'seaweed': 'C', 'shark': 'C', 'sandcastle': 'C', 'starfish': 'C', 'seashell': 'C', 'lava': 'C', 'sea urchin': 'C', 'humpback': 'C', 'sugarcane': 'C', 'gecko': 'D', 'conch': 'D', 'driftwood': 'D', 'flying fish': 'D', 'myna': 'D', 'breadfruit': 'D', 'banyan': 'D', 'canteen': 'D'},
    'syd': {'persimmons': 'A', 'shopkeeper': 'A', 'wharf': 'A', 'brim': 'A', 'bluebottles': 'B', 'jellyfish': 'B', 'binoculars': 'B', 'telescope': 'B', 'observatory': 'B', 'cockatoo': 'C', 'magpie': 'C', 'ibis': 'C', 'flies': 'C', 'pebbles': 'C', 'platypus': 'C', 'echidna': 'C', 'freckles': 'C', 'cormorant': 'C', 'crayfish': 'D', 'sunflower': 'D', 'joey': 'D', 'hailstones': 'D', 'sandstone': 'D', 'abalone': 'D', 'wren': 'D', 'cassowary': 'D', 'cuttlefish': 'D', 'barnacle': 'D'},
    'sin': {'fridge': 'A', 'waterfall': 'B', 'nephew': 'B', 'ant': 'B', 'walkway': 'B', 'parrot': 'C', 'otter': 'C', 'skewers': 'C', 'kingfisher': 'C', 'hornbill': 'C', 'ferns': 'C', 'lotus': 'C', 'bicycle': 'C', 'ladle': 'C', 'cockles': 'C', 'rainforest': 'C', 'kumquat': 'C', 'firecrackers': 'C', 'mantis': 'D', 'centipede': 'D', 'cobweb': 'D', 'sunbird': 'D', 'treetop': 'D'},
    'bkk': {'watermelon': 'A', 'porcelain': 'A', 'prawns': 'A', 'corridor': 'B', 'eel': 'C', 'wok': 'C', 'spire': 'C', 'pottery': 'C', 'dragonfly': 'C', 'tortoise': 'C', 'doorway': 'C', 'fireflies': 'C', 'orchard': 'C', 'longboat': 'C', 'riverbank': 'C', 'monk': 'C', 'catfish': 'C', 'longan': 'C', 'egret': 'C', 'eggplant': 'C', 'silkworm': 'D', 'paddy': 'D', 'serpent': 'D', 'chisel': 'D'},
}


LESSON_N = 5   # 1回のレッスンで出す語の数(行くたびに入れかわる)


def card_file(w):
    """カードの絵のファイル(ページの ARTBASE からの場所)。1語1枚"""
    return 'words/%s.png' % w.replace(' ', '-')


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
    """data.D に足す: レッスン(15都市。WORDS の語の数だけ往復)・その国のカフェ(14都市×3=初回・2回目・顔なじみ)"""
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
        c[code] = dict(en=en, les=lesson_vid(code), w=[[w, e, '/%s/' % WORD_IPA[w], card_file(w), GROUP[code][w]] for (w, e, _f) in WORDS[code]],
                       cafe=dict((k, cafe_vid(code, k)) for k in ('', 'b', 'r')) if code in CAFE_BASE else None,
                       base=CAFE_BASE.get(code), top=city_topics(code))
    return dict(c=c, g=dict(q=GUIDE_Q, o=GUIDE, sleep=SLEEP_LINE), m=dict(q=MENU_Q, o=MENU, done=FREE_DONE),
                ack=ACK, top=TOPIC, reg=REGULAR_AT, ln=LESSON_N)
