# -*- coding: utf-8 -*-
"""くっつき方 3パターン(キング 2026-12-29・試作2)の固定データ。AI生成は使わない。言い方の出典は報告の表に付ける。
A 引きあげる: 磁石は for。go for a … の物が海の底から上がってくる
B 打ちあげる: 1つの文。塊が1つくっつくたびに、キングの足もとで火を吹いて高く上がる
C ころがす:   磁石は in。in … と言えた物が、何でも玉にくっつく(お手本に無い言葉でもよい)"""
# A: キー → (聞こえ方のゆれ, ふつうの大きさcm, あとに付けられる塊)
A = {
 'swim':  ('swim swims swimming swam', 90, 'in the sea'),
 'ride':  ('ride rides riding right write', 170, 'in the park'),
 'walk':  ('walk walks walking work woke', 26, 'with my dog'),
 'drink': ('drink drinks drinking', 15, 'with my friends'),
 'run':   ('run runs running ran', 65, 'in the morning'),
 'drive': ('drive drives driving', 420, 'with my family'),
 'hike':  ('hike hikes hiking hiked', 28, 'on Sundays'),
}
FIRST = ['swim', 'ride', 'drink', 'walk', 'drive', 'run', 'hike']
# B: 文 = [(塊, 目印の語)]。上から順に足もとへくっつく。first=はじめに出る塊の数(飛ぶたびに1つふえる)
B = [
 dict(k='go', first=2, c=[('I go', 'go goes gonna'), ('for a walk', 'walk walks work'), ('with my dog', 'dog dogs duck'), ('in the park', 'park parks'), ('in the morning', 'morning mornings'), ('on Sundays', 'sundays sunday')]),
 dict(k='rome', first=3, c=[("I'm going", 'going gonna'), ('to Rome', 'rome room roam'), ('with my friends', 'friends friend'), ('by train', 'train trains'), ('in the spring', 'spring springs')]),
 dict(k='work', first=3, c=[('I work', 'work works walk'), ('from home', 'home'), ('on my laptop', 'laptop laptops'), ('with my team', 'team teams'), ('in the afternoon', 'afternoon afternoons'), ('on Mondays', 'mondays monday')]),
 dict(k='wait', first=3, c=[("I've been waiting", 'waiting weighting'), ('for my friend', 'friend friends'), ('in the rain', 'rain reign'), ('at the station', 'station stations'), ('since noon', 'noon new')]),
 dict(k='stay', first=3, c=[("I'm staying", 'staying saying'), ('at a hotel', 'hotel hotels'), ('near the beach', 'beach beaches'), ('with my family', 'family families'), ('for three days', 'days day')]),
]
# 高さの目じるし: (log10(m), 名前, 絵)
MARK = [(2.5, 'とり', 'bird'), (3.3, 'くも', 'sky'), (4.0, 'ひこうき', 'plane'), (5.0, 'ながれぼし', 'comet'), (5.6, '人工衛星', 'sat'), (7.1, 'まるい地球', 'world'), (8.58, '月', 'moon'), (12.15, '土星', 'space'), (18.0, '銀河', 'galaxy')]
# C: 場面の大きさごとに、先に落ちている物。(塊, 辞書のキー)
C = [
 dict(bg='pty-hotel-room.png', need=4, it=[('in my pocket', 'pocket'), ('in the box', 'box'), ('in my bag', 'bag'), ('in the mirror', 'mirror')]),
 dict(bg='nyc-central-park.png', need=4, it=[('in bed', 'bed'), ('in the bath', 'bath'), ('in the kitchen', 'kitchen'), ('in my room', 'room')]),
 dict(bg='fra-iron-bridge.png', need=4, it=[('in the car', 'car'), ('in the garden', 'garden'), ('in the house', 'house'), ('in the park', 'park')]),
 dict(bg='', need=6, it=[('in Tokyo', 'tokyo'), ('in the sea', 'sea'), ('in Japan', 'japan'), ('in the sky', 'sky'), ('in space', 'space'), ('in the world', 'world')]),
]
SIZE = [0.03, 0.4, 5, 900, 1.3e7]   # 玉の大きさ(m)。場面の始まりと終わり
# in のあとに来た語 → 絵。ここに無い語は、言葉の札でくっつく
DIC = {
 'pocket': 'pocket pockets jeans pants', 'box': 'box boxes', 'bag': 'bag bags backpack suitcase', 'mirror': 'mirror mirrors', 'bed': 'bed beds bedroom', 'bath': 'bath bathtub bathroom', 'kitchen': 'kitchen', 'room': 'room rooms',
 'car': 'car cars', 'garden': 'garden gardens yard', 'house': 'house houses', 'park': 'park parks', 'tokyo': 'tokyo', 'sea': 'sea ocean pool', 'japan': 'japan', 'sky': 'sky air clouds cloud', 'space': 'space', 'world': 'world',
 'coffee': 'coffee cafe', 'snow': 'snow', 'rain': 'rain', 'water': 'water', 'school': 'school class classroom', 'office': 'office', 'hospital': 'hospital', 'train': 'train trains', 'bus': 'bus', 'taxi': 'taxi cab', 'ship': 'ship boat', 'hotel': 'hotel hotels',
 'bank': 'bank', 'forest': 'forest woods', 'river': 'river lake', 'mountain': 'mountains mountain', 'city': 'city town', 'morning': 'morning', 'evening': 'evening afternoon', 'spring': 'spring april', 'summer': 'summer july august', 'winter': 'winter december january', 'fall': 'fall autumn october',
 'love': 'love heart', 'book': 'book books', 'movie': 'movie movies', 'dream': 'dream dreams', 'hat': 'hat', 'cup': 'cup glass', 'soup': 'soup', 'zoo': 'zoo', 'castle': 'castle', 'dark': 'dark darkness night', 'sun': 'sun', 'shop': 'shop store', 'restaurant': 'restaurant',
 'airport': 'airport', 'station': 'station', 'museum': 'museum', 'music': 'music', 'phone': 'phone', 'star': 'stars', 'fire': 'fire', 'web': 'computer internet', 'tea': 'tea', 'days': 'days minutes hours weeks months years minute hour week',
}
NEAR = {'sea': 'see c', 'car': 'cart card', 'bath': 'bass bat', 'bed': 'bad', 'pocket': 'pockets', 'world': 'word', 'house': 'how\'s', 'room': 'roof', 'box': 'books fox', 'bag': 'back bug', 'sky': 'skies'}   # いま前に浮いている物にだけ使う、聞きまちがい
BOUNCE = 'sunday sundays monday mondays tuesday tuesdays wednesday wednesdays thursday thursdays friday fridays saturday saturdays home noon midnight'   # in とは同じ極: ぽよんとはねる(減らない)
STOP = 'in is am are was were be the a an my your his her our their this that it i you we they he she and or but so to of for with at on by from about up down out not do did does go goes going went have has had can will would what when where who how why there here very really just like get got want please okay ok yes no oh um uh hey let lets if as than then because also front order case fact general addition'
TEXT = {
 'a0': '声で 引っぱりあげろ！', 'a0f': 'なぞって 引っぱりあげろ！', 'b0': '声で 打ちあげろ！', 'b0f': 'なぞって 打ちあげろ！', 'c0': '声で くっつけろ！', 'c0f': 'なぞって くっつけろ！',
}
BAN = ('復習', 'テスト', '測定', 'レッスン', '正解', '不正解', '点数', 'まちがい', '×')
def phrases():
    o = ['go for a ' + k for k in A] + sorted({v[2] for v in A.values()})
    for s in B: o += [c[0] for c in s['c']]
    for s in C: o += [i[0] for i in s['it']]
    return list(dict.fromkeys(o))
def check():
    import stick2_1229_art as T
    for k in list(A) + [m[2] for m in MARK] + list(DIC): assert k in T.EM, k
    for s in C:
        assert s['need'] == len(s['it'])
        for t, k in s['it']: assert k in DIC and t.startswith('in ') and t.split()[-1].lower() in DIC[k].split(), (t, k)
    for s in B: assert 2 <= s['first'] <= len(s['c'])
    assert sorted(FIRST) == sorted(A)
    for t in TEXT.values(): assert not any(b in t for b in BAN), t
def js():
    check(); import stick2_1229_art as T
    return dict(pics=T.KEYS, A={k: dict(h=v[0].split(), cm=v[1], tail=v[2]) for k, v in A.items()}, first=FIRST, B=[dict(k=s['k'], first=s['first'], c=[dict(t=t, h=h.split()) for t, h in s['c']]) for s in B],
                mark=MARK, C=C, size=SIZE, dic={k: v.split() for k, v in DIC.items()}, near={k: v.split() for k, v in NEAR.items()}, no=BOUNCE.split(), stop=STOP.split(), t=TEXT)
if __name__ == '__main__': check(); print(len(phrases()), phrases())
