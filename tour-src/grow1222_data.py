# -*- coding: utf-8 -*-
# 2026-12-22(キング「キングとルルのキャラクター設定・成長パック」・設計案 v1 をキングが「この形で進める」): キングの成長と選択肢、ルルの応援。
#
# 決まり(設計案 v1。docs/pm/deliverables/grow1222-report-v1.md)
#   - 旅を3段階に分ける(スター券のルート順に5都市ずつ)。前半=羽田〜アテネ / 中盤=ローマ〜リスボン / 後半=ニューヨーク〜バンコク(＋帰りの羽田)。
#   - 気持ち・行動の選択(feel=1)は、日本語の文字だけのカード(読み上げない・タスク240)。選んだ文だけキングが英語で言う。どれを選んでも進む。
#     カードの種類 g: base=いつも(全段階) / step=一歩出る(中盤から) / wow=思ってもいなかった(後半) / koko=ここぞ(全段階・困った場面だけ・光る)
#   - 段階は都市で決める。一歩出るカード(step・wow・koko)を GROW_EARLY 回選んだ人は、次の段階のカードが1都市早く出る。数字・印は画面に出さない。
#   - 必須の往復は増やさない。変えるのはカードと相手の反応1行(rep)。ルルの一言(rl)は反応のあとに1行だけ(タップで飛ばせる)。
#     新しい往復はルルの打ち明け(バンコクの象)だけ。
#   - ルルは海外で日本語を話さない(英語の文字＋英語の声)。応援は英語・直近10個と同じ言葉は出さない・点数は言わない。
#   - キングの心の声(kj)は日本語の文字だけ・声なし(提案A)。
#   - 画面に「復習」「テスト」「測定」は出さない。人物の登録は減らさない(この表は人物を足しも消しもしない)。
import re
from window_data import star

STAGE_CITIES = ['hnd', 'nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']   # スター券のルート順
CITY_ALIAS = {'hon': 'hnl'}   # 友だちの場面(fr_hon_*)はホノルル
STAGE_SIZE = 5     # 5都市ずつ
GROW_EARLY = 6     # 一歩出るカードをこの回数選ぶと、1都市早く次の段階へ
GRADES = ('base', 'step', 'wow', 'koko')

# ---- ルルの応援(英語・声つき)。場面を言い終えたとき(Clear のところ)に1つ。直近10個と同じものは出さない。L=後半だけ ----
PRAISE = [
    "There you go, King!", "Look at you!", "That was lovely!", "You nailed it!", "Wow, so clear!",
    "Yes! That's it!", "Beautiful, King!", "I heard every word!", "You sound like a real traveler!", "Way to go!",
    "That's my King!", "Smooth as silk!", "Bravo!", "Big voice! I love it!",
    ("I think I got goosebumps. Can robots get goosebumps?", 'L'),
    "You're on fire today!", "Look who's talking now!", "Super clear. Super cool.", "Fantastic!", "You made that look easy!",
    "High five, King!", "They understood you right away!", "Your English is growing so fast!", "That's the spirit!", "Love that confidence!",
    "Even I couldn't say it better!", "Incredible!", "Keep it coming!", "Now we're talking!", "You were born for this trip!",
    "Did you hear yourself? Amazing!", "Gorgeous!", "You're a natural!", "That was so you, King!", "Woo-hoo!",
    "Look at you go!", "So proud of you, King!", "You totally owned that!", "Wow, I'm taking notes!", "Encore! Encore!",
    # 2026-12-24(task-5): 40 → 80。前半はやさしく短く、L=後半だけ(誇らしく・ロボットのあこがれ)
    "Nice and clear!", "Ooh, that sounded great!", "Yes, King, yes!", "Perfect timing!", "You did it!",
    "That was music to my ears!", "Clear as a bell!", "Smooth! So smooth!", "I'm clapping in my heart!", "Nailed it again!",
    "Super! You didn't even stop!", "Wow, you're getting good at this!", "Look how easy that was!", "That's how it's done!", "Lovely voice, King!",
    "Cheers for King!", "That answer was a little gem!", "You make it look fun!", "Oh, I like that one!", "So natural!",
    "Brilliant, King!", "Hooray!", "Just like a local!", "My circuits are dancing!", "They loved that!",
    ("Now you're talking like a traveler who knows the world!", 'L'), ("You speak first now. I love it!", 'L'),
    ("King, you're the brave one now!", 'L'), ("I want to talk like you someday!", 'L'), ("Who taught you that? Not me!", 'L'),
    "Big smile, big voice. Perfect!", "Sounded like you meant it!", "That's my partner!", "Wow, wow, wow!", "That was spot on!",
    "Fantastic job, King!", "I'm so happy right now!", "Your voice is getting stronger!", "You sparkle, King!", "Ta-da! Great job!",
]
# ---- お尻を叩く(細かく言う)。1場面でルルに2回以上言わせたとき、中盤から「いつも」のカードが4回続いたとき ----
NAG = [
    "King, chin up. Say it to their face, not to the floor.",
    "I said that one for you. The next one is yours, okay?",
    "Mouth open! Bigger! Like you're ordering pizza.",
    "Slow down, breathe, then say it. You know this.",
    "Where's the King from Nairobi? Wake up!",
    "Not just \"okay\" again. Tell them what you want!",
    # 2026-12-24(task-5): 6 → 18。ルルに言わせることが続いたとき(お尻を叩く)。直近5つと同じものは出さない
    "Hey, hey! Eyes up, King. You can do this.",
    "Your turn, King! I'm not saying it again!",
    "Come on, King. Just one word, then the next.",
    "Breathe in, King. Then say it with me in your head.",
    "No hiding behind me! Step up, King!",
    "I believe in you. Now let me hear you!",
    "Louder, King! The whole airport can wait.",
    "You said harder things in Doha. Try again!",
    "King, wake up! Your mouth is still sleeping.",
    "Don't give it all to me. I want to hear King!",
    "Little steps, King. Say the first word. Go!",
    "Hmm. Are you saving your voice for later?",
]
NAG_QUIET = "You've been quiet lately. I miss your voice!"   # 中盤から「いつも」のカードが続いたとき
AWAY = "Long time no see! Did you practice in your dreams?"   # 3日以上あいて、最初に場面を言い終えたとき
AWAY_DAYS = 3
NAG_LAST = 5      # お尻叩きは直近5つと同じものを出さない
NAG_SUB = 2        # 1場面でルルが代わりに言った回数がこれ以上なら、応援のかわりに細かく言う
NAG_BASE = 4       # 中盤から「いつも」のカードがこれだけ続いたら、ルルの一言を NAG_QUIET に

# ---- 代表6場面(設計案 v1 の5章)。台本(*_data.py・pa_data.py)は変えず、ここで data.D に重ねる ----
def O(k, g, fj, y=None, jp=None, rep=None, rl=None):
    o = dict(k=k, g=g, fj=fj)
    if y is not None: o['y'] = star(y)
    if jp is not None: o['jp'] = jp
    if rep is not None: o['rep'] = rep
    if rl is not None: o['rl'] = list(rl) if isinstance(rl, tuple) else [rl, 'Lulu']
    return o

SCENES = {}   # 場面ID: (番の番号, 選択肢の差しかえ, 場面への追加, 番への追加)

# ① 羽田・機内放送を頼まれる(前半・ここぞ)。キーは今のまま(yes/me/again)。どれを選んでもマイク画面へ(pa.js はキーを見ない)
for _k in ('ow', 'star'):
    SCENES['hnd_ev_ca_' + _k] = (0, [
        O('me', 'base', 'えっ、ぼくが……？', "Me? Um... okay. I will try.", "ぼくが？えっと……はい、やってみます。",
          rl="You can do it, King. I'm right here."),
        O('again', 'base', 'すみません、もう一度言ってもらえますか。'),
        O('yes', 'koko', '（深呼吸して）まかせてください', "Leave it to me.", "まかせてください。",
          rep=("Wow, thank you so much! Here is the microphone. Please read this card.",
               "わあ、ありがとうございます！マイクをどうぞ。このカードを読んでください。"),
          rl="Whoa... King?!"),
    ], {}, {})

# ② ナイロビ・重いスーツケース(前半・心の声)
SCENES['nbo_bag1'] = (3, [
    O('no', 'base', 'だ、大丈夫です（ほんとは重い）', "No, thank you. I... got it.", "いいえ、大丈夫です。と、取れました。",
      rep=("Are you sure, my dear? Okay, strong man!", "ほんとに？わかった、力持ちさん！"),
      rl="King, your face is red!"),
    O('yes', 'base', 'お願いします'),
], {}, dict(kj='重い……でも、言えない'))

# ③ ロヴァニエミ・サンタへのねがいごと(前半の終わり・ルルの夢の伏線)
SCENES['rvn_santa1'] = (3, [
    O('health', 'base', '健康をねがう'),
    O('safe', 'base', '安全な旅をねがう'),
    O('lulu', 'base', 'ルルのねがいを聞いてみる', "What about you, Lulu? What's your wish?", "ルルは？ルルのねがいは？",
      rep=("Me? It's... a secret!", "わたし？それは……ひみつ！", 'Lulu'),
      rl=("Ho ho. Some wishes take time.", 'Santa')),
], {}, {})

# ④ ロンドン・二階建てバス(中盤)。提案C: ルルは「2さい」
SCENES['lon_x_ev_lulu_bus'] = (2, [
    O('down', 'base', '一階のドアの近くにすわる'),
    O('front', 'step', '二階のいちばん前（ルルのために）', "Upstairs, at the front. My friend really wants it!",
      "二階のいちばん前に。友だちがすごく行きたがっているので！",
      rl="King... you remembered! Thank you!"),
    O('run', 'step', '先にかけ上がって席をとる', "Wait here, Lulu! I'll get the seat!", "ルル、ここで待ってて！席をとってくる！",
      rep=("Hold the rail, please! Careful on the stairs!", "手すりにつかまって！階段に気をつけて！"),
      rl="King, you're faster than me today!"),
], {}, {})
LON_BUS_AGE = (4, "A hundred years? Then the bus is older than both of us. Well, I'm only two! I love it!",
               "百年？それならバスは、わたしたちふたりより年上だね。まあ、わたしはまだ2さいだけど！大好き！")

# ⑤ バンコク・象と川(後半・ルルの打ち明け)
SCENES['bkk_x_pty_elephant'] = (2, [
    O('dry', 'base', 'ぬれたくない'),
    O('splash', 'base', '少しなら水をかけてもらう'),
    O('back', 'wow', '象に水をかけ返す（冗談）', "Can I splash her back?", "象に水をかけ返してもいい？",
      rep=("Ha ha! She likes you! Here comes the water!", "ははは！気に入られたね！水が来るよ！"),
      rl="King! Since when are you so funny?"),
    O('guard', 'wow', 'ルルをかばう', "Wait! My friend can't get wet!", "待って！友だちはぬれちゃだめなんです！",
      rep=("Okay, okay. No water for your friend.", "わかった、わかった。お友だちには水をかけないよ。"),
      rl="King... you noticed?"),
], {}, {})
# 打ち明け(新しい往復はここだけ): 「これって夢？」の往復のあとに1往復
BKK_CONFESS = dict(
    n="King, can I tell you a secret? I make little mistakes on purpose. I read that humans make little mistakes, and it makes them warm. I want to be human someday.",
    njp="キング、ひみつを話してもいい？わたし、わざと小さなまちがいをしてるの。人間は小さなまちがいをして、それがあたたかいって読んだの。わたし、いつか人間になりたい。",
    y="Lulu, you are already warm to me.", yjp="ルル、ぼくにとって、ルルはもうあたたかいよ。",
    rep=("Really? Thank you, King.", "ほんとう？ありがとう、キング。", 'Lulu'))

# ⑥ 帰りの羽田・木の飛行機を返す(旅の最後。羽田でも後半あつかい)
SCENES['hnd_return'] = (3, [
    O('home', 'base', 'お礼はいらない'),
    O('son', 'base', '息子さんにわたしてもらう'),
    O('tell', 'wow', '息子さんに伝言をたのむ', "Please tell your son: this plane flew around the world!",
      "息子さんに伝えてください。この飛行機は世界をひとまわりしたって！",
      rep=("He will tell everyone at school!", "学校のみんなに話しますよ！"),
      rl="A month ago, you said, \"Me? Um...\" Look at you now, King."),
], dict(gst=2), {})

BANNED = ('復習', 'テスト', '測定')
_JA = re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')


def _merge(old, new):
    """台本の選択肢(old)に、差しかえ(new)を重ねる。y・jp・rep が無ければ台本のまま"""
    o = dict(old) if old else {}
    for k, v in new.items():
        o[k] = v
    for k in ('card', 'en', 'ico'):
        o.pop(k, None)
    return o


def apply(D):
    """cardlabel_data.apply のあとに呼ぶ(カードをやめた番の ck・en を外すため)。data.D を書きかえる"""
    by = dict((x['id'], x) for x in D)
    for sid, (ti, opts, sadd, tadd) in SCENES.items():
        x = by.get(sid)
        if x is None: raise SystemExit('grow1222: 場面が無い ' + sid)
        p = x['pairs'][ti]
        if not (isinstance(p, dict) and p.get('opts')): raise SystemExit('grow1222: 選択の番ではない %s:%d' % (sid, ti))
        old = dict((o['k'], o) for o in p['opts'])
        new = []
        for o in opts:
            if o['k'] not in old and 'y' not in o: raise SystemExit('grow1222: 台本に無いキーには英文が要る %s %s' % (sid, o['k']))
            m = _merge(old.get(o['k']), o)
            if not m.get('y'): raise SystemExit('grow1222: 英文が無い %s %s' % (sid, o['k']))
            new.append(m)
        p['opts'] = new
        p['feel'] = 1
        for k in ('cards', 'ck'):
            p.pop(k, None)
        p.update(tadd)
        x.update(sadd)
    # ④ ルルの年(提案C)
    p = by['lon_x_ev_lulu_bus']['pairs'][LON_BUS_AGE[0]]
    assert isinstance(p, dict) and 'older than both of us' in p['n'], p
    p['n'], p['njp'] = LON_BUS_AGE[1], LON_BUS_AGE[2]
    # ⑤ ルルの打ち明け
    x = by['bkk_x_pty_elephant']
    last = x['pairs'][-1]
    assert isinstance(last, dict) and 'dream' in last['n'], last
    c = dict(n=BKK_CONFESS['n'], njp=BKK_CONFESS['njp'], y=star(BKK_CONFESS['y']), yjp=BKK_CONFESS['yjp'],
             rep=BKK_CONFESS['rep'], cx=dict(last.get('cx') or {'sp': 'lulu', 'who': 'ルル'}))
    x['pairs'].append(c)
    # 2026-12-24(task-5): 全都市へ広げた選択・ここぞ・ルルのおっちょこちょい(grow1224_*.py)
    import sys as _sys, grow1224_data
    grow1224_data.apply(D, _sys.modules[__name__])
    check(D)


def _lulu_lines():
    L = [p if isinstance(p, str) else p[0] for p in PRAISE] + NAG + [NAG_QUIET, AWAY, BKK_CONFESS['n'], BKK_CONFESS['rep'][0], LON_BUS_AGE[1]]
    for sid, (ti, opts, sadd, tadd) in SCENES.items():
        for o in opts:
            if o.get('rl') and o['rl'][1] == 'Lulu': L.append(o['rl'][0])
            if o.get('rep') and len(o['rep']) > 2 and o['rep'][2] == 'Lulu': L.append(o['rep'][0])
    return L


def check(D=None):
    """決まりの見張り(ビルドで止める)"""
    assert len(PRAISE) >= 80, len(PRAISE)
    assert len(NAG) >= 18 and len(set(NAG)) == len(NAG), len(NAG)
    keys = [p if isinstance(p, str) else p[0] for p in PRAISE]
    assert len(set(keys)) == len(keys), 'ルルの応援に同じ言葉がある'
    for s in _lulu_lines():
        assert not _JA.search(s), 'ルルの台詞に日本語: ' + s   # ルルは海外で日本語を話さない
        assert not re.search(r'\d', s), 'ルルの台詞に数字(点数は言わない): ' + s
    for sid, (ti, opts, sadd, tadd) in SCENES.items():
        gs = [o['g'] for o in opts]
        assert all(g in GRADES for g in gs), (sid, gs)
        assert 'base' in gs, 'どの段階でも1枚は出る(いつものカード): ' + sid
        for o in opts:
            assert o['fj'] and _JA.search(o['fj']), (sid, o['k'])
            for w in BANNED:
                assert w not in o['fj'] and w not in tadd.get('kj', ''), (sid, w)
    if D is not None:
        for x in D:
            for p in x['pairs']:
                if isinstance(p, dict) and p.get('feel'):
                    assert not p.get('cards'), x['id']
                    assert all(o.get('fj') and o.get('g') in GRADES and o.get('y') for o in p['opts']), x['id']


def js():
    """grow1222.js に渡す表"""
    return dict(cities=STAGE_CITIES, alias=CITY_ALIAS, size=STAGE_SIZE, early=GROW_EARLY,
                praise=[[p, ''] if isinstance(p, str) else [p[0], p[1]] for p in PRAISE],
                nag=NAG, nagLast=NAG_LAST, quiet=NAG_QUIET, away=AWAY, awayDays=AWAY_DAYS, nagSub=NAG_SUB, nagBase=NAG_BASE)
