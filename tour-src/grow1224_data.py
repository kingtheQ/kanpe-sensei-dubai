# -*- coding: utf-8 -*-
# 2026-12-24(キングの依頼書 task-5「キングとルルの成長・選択肢の点検と増量」): 成長の選択を全都市へ広げる。
#   台本(*_data.py)は変えず、grow1222_data.apply の最後に、ここで data.D に重ねる。中身は段階ごとのファイル:
#     grow1224_early.py(前半 羽田〜アテネ) / grow1224_mid.py(中盤 ローマ〜リスボン) / grow1224_late.py(後半 ニューヨーク〜バンコク)
#   各ファイルの表:
#     FEEL   = [dict(sid=場面ID, ti=番(pairs の位置・0始まり), opts=[...], kj=心の声(任意))]
#              選択の無い番を、気持ち・行動の選択(feel)にする。opts の最初は K(...) = 台本のキングの文そのまま(いつものカード)。
#              必須の往復は増やさない(番の数は同じ。足すのはカードと相手の反応1行・ルルの一言だけ)。
#     KOKO   = [dict(sid=, ti=, labels={台本のキー: 日本語の文字}, add=[...])]
#              困った場面(割りこみ ev・友だちのトラブル fr_*_trouble)の今ある選択を feel にして、ここぞ(koko)などを足す。
#     CLUMSY = [dict(sid=, ti=, rl=英語の一言)]
#              ルルのわざとのおっちょこちょい(人間になりたい夢)。寄り道の場面(_x_)の番のあとに、ルルの英語の一言を1つ。羽田0・前半1・中盤1・後半2(前半は 2026-12-26 から)。
#   カードの種類 g: base=いつも / step=一歩出る(中盤から) / wow=思ってもいなかった(後半) / koko=ここぞ(困った場面だけ)。
#   決まり(check で止める): 段階に合わないカードを置かない・ここぞは困った場面だけ・英語は英字だけ・ルルは英語・禁止の言葉なし・
#     心の声は1都市2つまで・20字まで・後半は0。1つの場面に選択は1回まで(今ある選択の場面には FEEL を足さない)。
import re
from window_data import star

_JA = re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uff01-\uff5e]')
BANNED = ('復習', 'テスト', '測定')
OK_KEYS = {'n', 'njp', 'y', 'yjp', 'cx', 'rep', 'fast', 'lu', 'nk', 'nh'}   # この番の形なら feel にしてよい(言い分け by・cueBy・宣言 diag などは不可)
KJ_MAX_CITY = 2
KJ_MAX_LEN = 20
EN_MAX_WORDS = 14


def K(fj):
    """台本のキングの文そのままのカード(いつも)"""
    return dict(k='keep', g='base', fj=fj, keep=1)


def O(k, g, fj, y, jp, rep=None, rl=None):
    o = dict(k=k, g=g, fj=fj, y=y, jp=jp)
    if rep is not None: o['rep'] = rep
    if rl is not None: o['rl'] = rl
    return o


def _mods():
    import grow1224_early, grow1224_mid, grow1224_late
    return [grow1224_early, grow1224_mid, grow1224_late]


def _city(sid, GR):
    m = re.match(r'^(?:fr_|enc_)?([a-z]{3})', sid)
    c = m.group(1) if m else ''
    return GR.CITY_ALIAS.get(c, c)


def _stage(sid, x, GR):
    if x.get('gst') is not None: return x['gst']
    i = GR.STAGE_CITIES.index(_city(sid, GR)) if _city(sid, GR) in GR.STAGE_CITIES else 0
    return min(2, i // GR.STAGE_SIZE)


ALLOWED = {0: {'base'}, 1: {'base', 'step'}, 2: {'base', 'step', 'wow'}}


# 困った場面(ここぞを置いてよい場面): 友だちのトラブル・落とし物・水もれ・呼び出し・ルルがいない・ゲート変更・機長・カード・搭乗・道をきかれる・荷物・海・日付変更線・機内放送
TROUBLE = re.compile(r'^(fr_[a-z]{3}_trouble|[a-z]{3}_ev_(a_dropped|b_leak|c_phone|d_lulu|e_gate|f_captain|g_card|i_board|j_ask|bag|sea|dateline|f2_customs)|hnd_ev_ca_(ow|star))$')


def _trouble(sid, x):
    return bool(TROUBLE.match(sid))


def _rep(v):
    return tuple(v) if v else None


def _en_ok(s):
    s2 = s.replace('*', '')
    return (not _JA.search(s2)) and len(s2.split()) <= EN_MAX_WORDS and re.fullmatch(r"[A-Za-z0-9 ,.'!?\"():;\-—…&%$€£]+", s2) is not None


# 選択のカードを置かない決まりの場面(ほかの作業のテストが「選択なし」を見ている)
NOFEEL = {'hnl_rv_drive'}   # ホノルルのドライブ: キングの5文・選択のカードなし(test_hnlcar1224 D2・D6)


def apply(D, GR):
    by = dict((x['id'], x) for x in D)
    seen = set()
    kj_city = {}
    for M in _mods():
        for e in getattr(M, 'FEEL', []):
            sid, ti = e['sid'], e['ti']
            x = by.get(sid)
            assert x is not None, 'grow1224: 場面が無い ' + sid
            assert (sid, ti) not in seen, ('grow1224: 同じ番が2回', sid, ti)
            seen.add((sid, ti))
            assert not any(isinstance(p, dict) and p.get('opts') for p in x['pairs']), ('grow1224: もう選択がある場面(1場面に1回まで)', sid)
            assert not x.get('school') and not x.get('win') and not x.get('cafe242'), ('grow1224: 先生・窓口・カフェには足さない', sid)
            assert sid not in NOFEEL, ('grow1224: 選択のカードなしの決まりの場面', sid)
            p = x['pairs'][ti]
            if isinstance(p, dict):
                assert set(p) <= OK_KEYS, ('grow1224: この番は feel にできない形', sid, ti, sorted(set(p) - OK_KEYS))
                base = dict(p)
            else:
                n, njp, y, yjp = p
                base = dict(n=n, njp=njp, y=y, yjp=yjp)
            st = _stage(sid, x, GR)
            opts = []
            for o in e['opts']:
                if o.get('keep'):
                    m = dict(k='keep', g='base', fj=o['fj'], y=base['y'], jp=base.get('yjp', ''))
                    if base.get('rep'): m['rep'] = base['rep']
                else:
                    m = dict(k=o['k'], g=o['g'], fj=o['fj'], y=star(o['y']), jp=o['jp'])
                    if o.get('rep'): m['rep'] = _rep(o['rep'])
                if o.get('rl'): m['rl'] = [o['rl'], 'Lulu'] if isinstance(o['rl'], str) else list(o['rl'])
                assert m['g'] in ALLOWED[st] | ({'koko'} if _trouble(sid, x) else set()), ('grow1224: 段階に合わないカード', sid, m['k'], m['g'], st)
                opts.append(m)
            assert opts and opts[0].get('k') == 'keep', ('grow1224: 最初は台本の文(いつも)', sid)
            assert len(set(o['k'] for o in opts)) == len(opts), ('grow1224: キーが重なる', sid)
            t = dict((k, v) for k, v in base.items() if k not in ('y', 'yjp', 'rep'))
            t.update(y='', yjp='', opts=opts, feel=1)
            if e.get('kj'):
                t['kj'] = e['kj']
                c = _city(sid, GR)
                kj_city[c] = kj_city.get(c, 0) + 1
                assert st < 2, ('grow1224: 後半は心の声なし', sid)
                assert len(e['kj']) <= KJ_MAX_LEN, ('grow1224: 心の声が長い', sid, e['kj'])
                assert kj_city[c] + _kj_from_1222(c, GR) <= KJ_MAX_CITY, ('grow1224: 心の声は1都市2つまで', c)
            x['pairs'][ti] = t
        for e in getattr(M, 'KOKO', []):
            sid, ti = e['sid'], e['ti']
            x = by.get(sid)
            assert x is not None and _trouble(sid, x), ('grow1224: ここぞは困った場面だけ', sid)
            p = x['pairs'][ti]
            assert isinstance(p, dict) and p.get('opts') and not p.get('feel'), ('grow1224: 選択の番ではない', sid, ti)
            old = [o['k'] for o in p['opts']]
            assert sorted(old) == sorted(e['labels']), ('grow1224: 台本のキーと合わない', sid, old, sorted(e['labels']))
            st = _stage(sid, x, GR)
            new = []
            for o in p['opts']:
                m = dict(o); m['g'] = 'base'; m['fj'] = e['labels'][o['k']]
                for k in ('card', 'en', 'ico'): m.pop(k, None)
                new.append(m)
            for o in e['add']:
                m = dict(k=o['k'], g=o['g'], fj=o['fj'], y=star(o['y']), jp=o['jp'])
                if o.get('rep'): m['rep'] = _rep(o['rep'])
                if o.get('rl'): m['rl'] = [o['rl'], 'Lulu'] if isinstance(o['rl'], str) else list(o['rl'])
                assert m['g'] in ALLOWED[st] | {'koko'}, ('grow1224: 段階に合わないカード', sid, m['k'], m['g'])
                new.append(m)
            assert sum(1 for o in new if o['g'] == 'koko') == 1, ('grow1224: ここぞは1枚', sid)
            p['opts'] = new
            p['feel'] = 1
            for k in ('cards', 'ck'): p.pop(k, None)
        for e in getattr(M, 'CLUMSY', []):
            sid, ti = e['sid'], e['ti']
            x = by.get(sid)
            assert x is not None and '_x_' in sid, ('grow1224: おっちょこちょいは寄り道の場面だけ', sid)
            # 2026-12-26: 「中盤から」の決まりはやめた(監査の9位。前半4都市にも1つずつ。1都市に何度も置かない確認は tests/test_audit10_1226.py)
            p = x['pairs'][ti]
            if not isinstance(p, dict):
                n, njp, y, yjp = p
                p = x['pairs'][ti] = dict(n=n, njp=njp, y=y, yjp=yjp)
            assert not p.get('opts') and not p.get('rl'), ('grow1224: 選択の番・一言のある番には置かない', sid, ti)
            p['rl'] = [e['rl'], 'Lulu']
    check(D, GR)


def _kj_from_1222(c, GR):
    n = 0
    for sid, (ti, opts, sadd, tadd) in GR.SCENES.items():
        if tadd.get('kj') and _city(sid, GR) == c: n += 1
    return n


def lulu_lines():
    L = []
    for M in _mods():
        for e in getattr(M, 'FEEL', []) + getattr(M, 'KOKO', []):
            for o in e.get('opts', []) + e.get('add', []):
                r = o.get('rl')
                if r: L.append(r if isinstance(r, str) else r[0])
                if o.get('rep') and len(o['rep']) > 2 and o['rep'][2] == 'Lulu': L.append(o['rep'][0])
        for e in getattr(M, 'CLUMSY', []): L.append(e['rl'])
    return L


def check(D, GR):
    for s in lulu_lines():
        assert not _JA.search(s), 'grow1224: ルルの台詞に日本語: ' + s
    for M in _mods():
        for e in getattr(M, 'FEEL', []) + getattr(M, 'KOKO', []):
            for o in e.get('opts', []) + e.get('add', []):
                assert o.get('fj') and _JA.search(o['fj']), ('grow1224: カードは日本語の文字', e['sid'])
                assert len(o['fj']) <= 26, ('grow1224: カードの文字が長い', e['sid'], o['fj'])
                for w in BANNED:
                    assert w not in o['fj'] and w not in (e.get('kj') or ''), (e['sid'], w)
                if not o.get('keep'):
                    assert _en_ok(o['y']), ('grow1224: キングの英文(英字だけ・14語まで)', e['sid'], o['y'])
                    assert o.get('jp') and _JA.search(o['jp']), ('grow1224: キングの文の日本語', e['sid'], o['k'])
                    if o.get('rep'): assert not _JA.search(o['rep'][0]) and len(o['rep'][0].split()) <= 24 and _JA.search(o['rep'][1] or 'あ'), ('grow1224: 相手の反応(英語・24語まで・日本語訳つき)', e['sid'], o['rep'])
    # 1つの場面に選択は1回まで
    for x in D:
        n = sum(1 for p in x['pairs'] if isinstance(p, dict) and p.get('feel'))
        assert n <= 1, ('grow1224: 1場面に気持ちの選択が2回', x['id'])


def table(D, GR):
    """都市ごとの数(報告用): 場面・選択のある場面・気持ちの選択の場面・カードの種類"""
    import collections
    rows = collections.OrderedDict((c, collections.Counter()) for c in GR.STAGE_CITIES)
    for x in D:
        c = _city(x['id'], GR)
        if c not in rows: continue
        if any(k in x['id'] for k in ('cafe242', '_chat', '_sch_')) or x.get('school') or x.get('cafe242'): continue
        r = rows[c]; r['scenes'] += 1
        has = feel = False
        for p in x['pairs']:
            if isinstance(p, dict) and p.get('opts'):
                has = True
                if p.get('feel'):
                    feel = True
                    for o in p['opts']: r[o.get('g', 'base')] += 1
                    if p.get('kj'): r['kj'] += 1
            if isinstance(p, dict) and p.get('rl'): r['clumsy'] += 1
        r['choice'] += has; r['feel'] += feel
    return rows
