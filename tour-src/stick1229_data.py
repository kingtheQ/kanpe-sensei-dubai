# -*- coding: utf-8 -*-
"""くっつき方(キング 2026-12-29・試作)の表。前置詞(接着剤)と物が磁石のようにくっついて塊になり、文がうしろへ1両ずつ伸びる。
文と塊は全部ここの固定データ(AI生成は使わない)。出典と、よく使う言い方かどうかの数字は docs ではなく、報告の「塊の一覧」に付ける。
1つの場(step)には 物(T)と 前置詞(glue)が浮く。組み合わせは3つに分かれる:
  ok   = くっつく(ふつうに言う。1つの物に2つ以上くっつくこともある: live near Tokyo / live in Tokyo)
  soft = すべる(意味は通る・別の意味になる・人によって使う。はじかない)
  残り = はじく(ふつう言わない。学ぶ人がよく言う形を入れてある: in Sundays / by ten minutes / go to home)
own=1 の物は、前置詞なしでそのままくっつく(go home / go shopping)。"""

# 物: キー → (画面の文字, 聞き取りの目印の語(どれか), 絵, くっついた時に変わる上の場面(本編の ART の名前) , 効果)
#   目印の語は、聞き取りが似た語を返すことがあるもの(walk/work など)も入れる
THING = {
 # --- 何をする・どこ ---
 'walk':   ('a walk', 'walk walks work woke', 'walk', '', ''),
 'beach':  ('the beach', 'beach beaches', 'beach', 'hbrelax', ''),
 'shop':   ('shopping', 'shopping', 'shop', 'lsmkt', ''),
 'milk':   ('milk', 'milk', 'milk', '', ''),
 'sugar':  ('sugar', 'sugar', 'sugar', '', ''),
 'here':   ('here', 'here hear', 'here', 'cbfracafe', ''),
 'togo':   ('go', 'go', 'togo', 'fraroem', ''),
 'tokyo':  ('Tokyo', 'tokyo', 'tokyo', 'bkgrab0', ''),
 'station':('the station', 'station stations', 'station', 'cbathrail', ''),
 'sea':    ('the sea', 'sea see c', 'sea', 'ptlarn', ''),
 'house':  ('a small house', 'house', 'house', 'ptroom', ''),
 'floor3': ('the third floor', 'floor flour', 'floor3', 'honhotel', ''),
 'web':    ('web design', 'design designs', 'web', '', ''),
 'cafe':   ('a café', 'café cafe cafes', 'cafe', 'athmcafe', ''),
 'home':   ('home', 'home', 'home', 'ptroom', ''),
 'laptop': ('my laptop', 'laptop', 'laptop', '', ''),
 'team':   ('my team', 'team', 'team', '', ''),
 'nine5':  ('nine to five', 'nine 9 925', 'nine5', '', ''),
 'people': ('people', 'people', 'people', 'fraroem', ''),
 'dog':    ('my dog', 'dog dogs duck', 'dog', '', ''),
 'phone':  ('the phone', 'phone', 'phone', '', ''),
 'myphone':('my phone', 'phone', 'phone', '', ''),
 'music':  ('music', 'music', 'music', 'sinbox', ''),
 'food':   ('food', 'food foods', 'food', 'rommarket', ''),
 'travel': ('travel', 'travel traveling', 'travel', 'nvferry', ''),
 'train':  ('the train', 'train', 'train', 'fratrm', ''),
 'lunch':  ('lunch', 'lunch', 'lunch', 'zurlakec', ''),
 'radio':  ('the radio', 'radio', 'radio', '', ''),
 'rain':   ('the rain', 'rain reign', 'rain', '', 'rain'),
 'free':   ('my free time', 'time', 'free', 'ptcafe', ''),
 'bed':    ('bed', 'bed bad', 'bed', 'rhotel', ''),
 'headph': ('headphones', 'headphones headphone', 'headph', '', ''),
 'tea':    ('a cup of tea', 'tea t', 'tea', '', ''),
 'coffee': ('coffee', 'coffee', 'cafe', 'rombar', ''),
 'drink':  ('a drink', 'drink drinks', 'drink', 'hbsun', ''),
 'hotel':  ('the hotel', 'hotel', 'hotel', 'hbpark', ''),
 'corner': ('the corner', 'corner', 'corner', 'fraroem', ''),
 'trip':   ('a trip', 'trip', 'trip', 'nvpier', ''),
 'rome':   ('Rome', 'rome room roam', 'rome', 'romforum', ''),
 'plane':  ('plane', 'plane plain planes', 'plane', 'cblongate', ''),
 'trainb': ('train', 'train', 'train', 'cbromtrn', ''),
 'ship':   ('a big ship', 'ship sheep', 'ship', 'svmanly', ''),
 'ahotel': ('a hotel', 'hotel', 'hotel', 'gvroom3', ''),
 'friend': ('a friend', 'friend friends', 'friends', 'ptroom', ''),
 'river':  ('the river', 'river', 'river', 'frabridge', ''),
 'park':   ('the park', 'park', 'park', 'nvpark', ''),
 'market': ('the market', 'market', 'market', 'lsmkt', ''),
 'busw':   ('the bus', 'bus boss', 'bus', '', ''),
 'myfr':   ('my friend', 'friend friends', 'friends', '', ''),
 'line':   ('line', 'line', 'line', 'nvbox', ''),
 'bus':    ('bus', 'bus boss', 'bus', 'lnbus', ''),
 'foot':   ('foot', 'foot', 'foot', 'fraroem', ''),
 'airport':('the airport', 'airport', 'airport', 'cblongate', ''),
 'myhouse':('my house', 'house', 'house', '', ''),
 'cook':   ('cooking', 'cooking', 'cook', 'frabf', ''),
 'animal': ('animals', 'animals animal', 'animal', 'nsafari', ''),
 'names':  ('names', 'names name', 'names', '', ''),
 'stars':  ('the stars', 'stars star', 'stars', 'svobs', ''),
 'key':    ('my key', 'key keys', 'key', '', ''),
 'dinner': ('dinner', 'dinner', 'dinner', 'rombfast', ''),
 'room':   ('my room', 'room', 'room', 'honhotel', ''),
 'roof':   ('the roof', 'roof', 'roof', 'athroof', ''),
 # --- だれと ---
 'friends':('my friends', 'friends friend', 'friends', '', ''),
 'family': ('my family', 'family', 'family', '', ''),
 'myself': ('myself', 'myself self', 'myself', '', ''),
 # --- いつ・どのくらい ---
 'morning':('the morning', 'morning', 'morning', '', 'morning'),
 'after':  ('the afternoon', 'afternoon', 'after', '', 'morning'),
 'evening':('the evening', 'evening', 'evening', '', 'evening'),
 'night':  ('night', 'night knight', 'night', '', 'night'),
 'sundays':('Sundays', 'sundays sunday', 'sun', '', ''),
 'mondays':('Mondays', 'mondays monday', 'mon', '', ''),
 'monday': ('Monday', 'monday mondays', 'mon', '', ''),
 'friday': ('Friday', 'friday fridays', 'fri', '', ''),
 'spring': ('the spring', 'spring', 'spring', '', 'petal'),
 'noon':   ('noon', 'noon new', 'noon', '', ''),
 'days3':  ('three days', 'days day', 'days3', '', ''),
 'week':   ('the weekend', 'weekend weekends', 'week', '', ''),
 'min10':  ('ten minutes', 'minutes minute', 'min10', '', ''),
}
NAMES = ('tokyo', 'rome')   # 地名は、言い方が違っても通す(2026-12-28 キングの決まり)

def S(ask, glue, things, **k):
    """1つの場。things = [(物, 'くっつく前置詞/…', 'すべる前置詞/…', 出す条件)]。条件は、前にくっつけた物のどれか('!'は、それがない時)"""
    d = dict(ask=ask, glue=glue.split('/'), T=[]); d.update(k)
    for t in things:
        t = tuple(t) + ('',) * (4 - len(t)); d['T'].append(dict(k=t[0], ok=[x for x in t[1].split('/') if x], soft=[x for x in t[2].split('/') if x], cond=t[3]))
    return d

WHO = lambda ask='Who with?', g='with/by/at/in': S(ask, g, [('dog', 'with', 'by'), ('friends', 'with', 'by/at'), ('myself', 'by', '')])

# 文: head=はじめの車両 / q=ルルの問い / w0=はじめの場面 / first=1周目に付ける車両の数(2周目からは全部)
TRAINS = [
 dict(k='go', q="It's Sunday! What do you do?", head='I go', w0='fraroem', first=2, S=[
   S('', 'for/to/in', [('walk', 'for', ''), ('beach', 'to', 'for'), ('shop', '', '', '')], own='shop'),
   WHO(),
   S('Where?', 'in/at/along/on', [('park', 'in/at', 'along', 'walk'), ('river', 'along/at', 'in/on', 'walk'), ('market', 'at/in', 'on/along', 'shop'), ('station', 'at/in', 'on/along', 'shop')]),
   S('When?', 'in/at/on', [('morning', 'in', ''), ('night', 'at', ''), ('sundays', 'on', '')])]),
 dict(k='coffee', q='What would you like?', head='A coffee', w0='rombar', first=2, S=[
   S('', 'with/without/to/by', [('milk', 'with/without', ''), ('sugar', 'with/without', '')]),
   S('Are you staying?', 'for/to/with/by', [('here', 'for', ''), ('togo', 'to', '')])]),
 dict(k='live', q='Where do you live?', head='I live', w0='fraroem', first=3, S=[
   S('', 'in/near/by/on', [('tokyo', 'in/near', 'by'), ('station', 'near/by', 'in/on'), ('sea', 'near/by', 'in/on')]),
   S('Alone?', 'with/by/at/on', [('dog', 'with', 'by'), ('family', 'with', 'by/at'), ('myself', 'by', 'with')]),
   S('What kind of place?', 'in/on/with/to', [('house', 'in', 'with'), ('floor3', 'on', 'with')])]),
 dict(k='work', q='What do you do?', head='I work', w0='bkgrab0', first=2, S=[
   S('', 'in/at/from/to', [('web', 'in', 'at'), ('cafe', 'at/in/from', ''), ('home', 'from/at', 'in')]),
   S('How?', 'with/on/by/in', [('laptop', 'on/with', 'by'), ('team', 'with', 'on/in/by')]),
   S('When?', 'from/on/in/at', [('nine5', 'from', ''), ('mondays', 'on', ''), ('after', 'in', 'from')])]),
 dict(k='good', q='What can you do?', head="I'm good", w0='lnpark', first=1, S=[
   S('', 'at/with/in/on', [('cook', 'at', 'with'), ('animal', 'with', ''), ('names', 'with/at', 'on')])]),
 dict(k='talk', q='What do you like?', head='I like talking', w0='lnpark', first=3, S=[
   S('', 'with/to/on/in', [('people', 'with/to', ''), ('dog', 'to/with', ''), ('phone', 'on', 'with/to')]),
   S('What about?', 'about/for/at/by', [('music', 'about', ''), ('food', 'about', 'for'), ('travel', 'about', '')]),
   S('Where?', 'in/at/on/over', [('cafe', 'in/at', '', '!phone'), ('train', 'on/in', 'at'), ('lunch', 'over/at', 'on')])]),
 dict(k='listen', q='How do you relax?', head='I listen', w0='ptroom', first=3, S=[
   S('', 'to/at/by/of', [('music', 'to', ''), ('radio', 'to', 'by'), ('rain', 'to', 'at')]),
   S('When?', 'in/before/at/on', [('free', 'in', 'before/on'), ('bed', 'in/before', ''), ('evening', 'in', 'before')]),
   S('How?', 'on/with/by/in', [('myphone', 'on', 'by/with/in', '!rain'), ('headph', 'with/on', 'in', '!rain'), ('tea', 'with', '')])]),
 dict(k='meet', q='When are you free?', head="Let's meet", w0='nvpark', first=3, S=[
   S('', 'for/over/to/in', [('coffee', 'for/over', ''), ('lunch', 'for/over', ''), ('drink', 'for/over', '')]),
   S('Where?', 'at/in/in front of/on', [('station', 'at/in/in front of', 'on'), ('hotel', 'at/in/in front of', ''), ('corner', 'on/at', 'in')]),
   S('What time?', 'at/on/in/to', [('noon', 'at', ''), ('friday', 'on', ''), ('evening', 'in', '')])]),
 dict(k='stay', q='Where are you staying?', head="I'm staying", w0='hbpark', first=3, S=[
   S('', 'at/in/with/to', [('ahotel', 'at/in', 'to'), ('friend', 'with', 'at'), ('rome', 'in', 'at')]),
   S("What's nearby?", 'near/by/on/for', [('beach', 'near/by/on', 'for', '!rome'), ('river', 'near/by/on', 'for'), ('station', 'near/by', 'on/for')]),
   S('How long?', 'for/until/by/at', [('days3', 'for', ''), ('friday', 'until', 'for/by'), ('week', 'for/until', 'by/at')])]),
 dict(k='wait', q='Why are you here?', head="I've been waiting", w0='fratst', first=3, S=[
   S('', 'for/in/to/with', [('busw', 'for', 'in/with'), ('myfr', 'for/with', ''), ('line', 'in', '')]),
   S('Oh no! Where?', 'in/at/of/to', [('rain', 'in', ''), ('station', 'at/in', 'to')]),
   S('How long?', 'for/since/by/on', [('min10', 'for', ''), ('noon', 'since', 'by')])]),
 dict(k='trip', q='Where are you going?', head="I'm going", w0='bkgrab0', first=3, S=[
   S('', 'on/to/in', [('trip', 'on', ''), ('rome', 'to', 'in'), ('home', '', 'on')], own='home'),
   WHO(),
   S('How?', 'by/on/in/with', [('plane', 'by', ''), ('trainb', 'by', ''), ('ship', 'on', 'by/in')]),
   S('When?', 'on/in/at/for', [('monday', 'on', 'for'), ('spring', 'in', 'for/at'), ('days3', 'in/for', '')])]),
 dict(k='get', q='How do you get there?', head='I get there', w0='bkgrab0', first=3, S=[
   S('', 'by/on/in/with', [('bus', 'by', ''), ('foot', 'on/by', ''), ('trainb', 'by', '')]),
   S('Where from?', 'from/since/of/by', [('airport', 'from', 'by'), ('myhouse', 'from', 'by')]),
   S('Is it far?', 'in/by/on/with', [('min10', 'in', ''), ('noon', 'by', '')])]),
 dict(k='look', q='What are you doing?', head="I'm looking", w0='lnpark', first=2, S=[
   S('', 'at/for/forward to/of', [('stars', 'at/for', 'forward to'), ('key', 'for/at', 'forward to'), ('dinner', 'forward to', 'at/for')]),
   S('Where are you?', 'from/in/on/with', [('room', 'from/in', '', '!dinner'), ('roof', 'from/on', 'in', 'stars')]),
   WHO('Alone?')]),
]
# 文が走り出すときの、ルルの一言(はじめにくっつけた物で決まる)
END = {
 'go:walk': 'Wait! My shoes are still upstairs!', 'go:beach': "I'll bring the big towel!", 'go:shop': 'Okay, but I carry only snacks.',
 'coffee:milk': 'One coffee, coming up!', 'coffee:sugar': 'One coffee, coming up!',
 'live:tokyo': 'So you know all the trains!', 'live:station': 'Then you are never late!', 'live:sea': 'Can you hear the waves at night?',
 'work:web': 'You made my favorite page!', 'work:cafe': "Ah, that's why you smell like coffee!", 'work:home': 'In your pajamas, right?',
 'good:cook': "I knew it! What's for dinner?", 'good:animal': 'Even the cat likes you!', 'good:names': "I can't even remember mine!",
 'talk:people': 'I noticed!', 'talk:dog': 'And he listens so well!', 'talk:phone': "That's why it's always busy!",
 'listen:music': 'Me too. Turn it up!', 'listen:radio': 'I like the weather lady.', 'listen:rain': 'Let me hear it too.',
 'meet:coffee': "Good! I'll save you a seat.", 'meet:lunch': "Good! I'm already hungry.", 'meet:drink': 'Orange juice for me!',
 'stay:ahotel': 'Is breakfast free?', 'stay:friend': "That's a good friend!", 'stay:rome': 'Send me a postcard!',
 'wait:busw': 'Look! Here it comes!', 'wait:myfr': 'Look! Somebody is running!', 'wait:line': "Look! It's moving!",
 'trip:trip': 'Take me in your bag!', 'trip:rome': 'I want pizza from Rome!', 'trip:home': 'Say hi to your bed.',
 'get:bus': 'The back seat is mine!', 'get:foot': 'My legs are short, you know.', 'get:trainb': 'The window seat is mine!',
 'look:stars': 'I see one that winks!', 'look:key': 'Did you check your pocket?', 'look:dinner': 'I can smell it already!',
}
OPEN = 'Watch this!'            # いちばん始めの1回だけ: ルルが声でくっつけて見せる
YOU = 'Now you!'
GLUES = ['for', 'to', 'with', 'without', 'by', 'in', 'at', 'on', 'along', 'near', 'from', 'about', 'over', 'before', 'until', 'since', 'in front of', 'forward to', 'of']
# 前置詞の聞こえ方のゆれ(聞き取りが返す別のつづり)
HEAR = {'for': 'for four fore 4', 'to': 'to two too 2', 'by': 'by buy bye', 'in': 'in inn', 'at': 'at', 'on': 'on', 'with': 'with', 'near': 'near nearer', 'from': 'from form', 'about': 'about', 'over': 'over', 'before': 'before', 'until': 'until till til', 'since': 'since sense', 'along': 'along', 'without': 'without', 'of': 'of'}

def text(g, k): return (g + ' ' if g else '') + THING[k][0]
def sticks():
    """くっつく塊の全部: [(文, 場の番号, 前置詞, 物)]"""
    o = []
    for t in TRAINS:
        for i, s in enumerate(t['S']):
            for x in s['T']:
                if s.get('own') == x['k']: o.append((t['k'], i, '', x['k']))
                o += [(t['k'], i, g, x['k']) for g in x['ok']]
    return o
def matrix():
    """場ごとの全部の組み合わせ: [(文, 場, 前置詞, 物, 'ok'|'soft'|'no')]"""
    return [(t['k'], i, g, x['k'], 'ok' if g in x['ok'] else 'soft' if g in x['soft'] else 'no') for t in TRAINS for i, s in enumerate(t['S']) for x in s['T'] for g in s['glue']]
def chunks(): return sorted({text(g, k) for _, _, g, k in sticks()})
def check():
    for t in TRAINS:
        assert 1 <= t['first'] <= len(t['S']), t['k']
        for s in t['S']:
            for x in s['T']:
                assert x['k'] in THING, x['k']; assert set(x['ok']) <= set(s['glue']) and set(x['soft']) <= set(s['glue']) and not set(x['ok']) & set(x['soft']), (t['k'], x)
                assert x['ok'] or s.get('own') == x['k'], (t['k'], x)
            assert set(s['glue']) <= set(GLUES)
        for x in t['S'][0]['T']: assert t['k'] + ':' + x['k'] in END, (t['k'], x['k'])
def js():
    check(); import stick1229_art as A
    return dict(pics=A.KEYS, T={k: dict(t=v[0], h=v[1].split(), p=v[2], w=v[3], fx=v[4], nm=1 if k in NAMES else 0) for k, v in THING.items()}, R=TRAINS, end=END, open=OPEN, you=YOU, hear={k: v.split() for k, v in HEAR.items()})
if __name__ == '__main__':
    check(); m = matrix(); print('文の種', len(TRAINS), '塊(くっつく組)', len(sticks()), '違う塊', len(chunks()), '組み合わせ', len(m), {s: sum(x[4] == s for x in m) for s in ('ok', 'soft', 'no')})
