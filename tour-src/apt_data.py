# -*- coding: utf-8 -*-
# 空港イベント(2026-12-17。調査の正本は docs/pm/deliverables/airport-research-v1/)。ナイロビ以外の13都市の空港に、寄り道を足す。
# 必須の進行は延ばさない: 場面の id は <都市3文字>_x_apt_*(trip.js の afterScene が寄り道として素通し=日付・お金・券・クリアに何も足さない)。
# 都市ごとに地図の寄り道を2か所: apt1(到着の側: 店・空港サービス・街への行き方。順に開く)・apt2(出発の側: 出発前のハプニング。出発の群れに属して、出発の日も開く)。
# 絵と話す人は、その都市にいる既存のものを借りる(新しい絵・声は作らない): art=既存の ART のキー、sp=その絵の話す人。
# 台本の書き方は他の都市のボリューム増量(zur_vol_data.py)と同じ: 5往復・分かれ目は3番目(文字だけ→選んだ文を発音)・どれを選んでも進む・単語5語。
# 決まり(キングのルール): 未確認の事実は台詞に入れない / 数字は台詞に使わない(綴る場合も公式確認済みだけ) / お酒は出さない / 店名・施設名は確認済み(A)のものだけ実名 / 個人名なし。
import importlib

CODES = ['doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']
PAGE = {'doh': 'doha', 'rvn': 'rovaniemi', 'ath': 'athens', 'rom': 'rome', 'zur': 'zurich', 'fra': 'frankfurt', 'lon': 'london', 'lis': 'lisbon',
        'nyc': 'newyork', 'hnl': 'honolulu', 'syd': 'sydney', 'sin': 'singapore', 'bkk': 'bangkok'}
CITY_JA = {'doh': 'ドーハ', 'rvn': 'ロヴァニエミ', 'ath': 'アテネ', 'rom': 'ローマ', 'zur': 'チューリッヒ', 'fra': 'フランクフルト', 'lon': 'ロンドン', 'lis': 'リスボン',
           'nyc': 'ニューヨーク', 'hnl': 'ホノルル', 'syd': 'シドニー', 'sin': 'シンガポール', 'bkk': 'バンコク'}
TRIP_CODE = {'doh': 'DOH', 'rvn': 'RVN', 'ath': 'ATH', 'rom': 'FCO', 'zur': 'ZRH', 'fra': 'FRA', 'lon': 'LON', 'lis': 'LIS', 'nyc': 'JFK', 'hnl': 'HNL', 'syd': 'SYD', 'sin': 'SIN', 'bkk': 'BKK'}
SND = {'doh': 'doha', 'rvn': 'rvn', 'ath': 'ath', 'rom': 'rom', 'zur': 'zur', 'fra': 'fra', 'lon': 'lon', 'lis': 'lis', 'nyc': 'nyc', 'hnl': 'hon', 'syd': 'syd', 'sin': 'sin', 'bkk': 'bkk'}

# 2026-12-20 キング「地図の項目は全部『行ける場所』だけにする。アテネの『ゲートの変更』は場所ではないので、搭乗口など場所の場面に統合する」:
# 出発の側の寄り道(ゲートの変更・ホームの変更・出発前の遅れ・最終案内・早口の係員・ターミナルの変更・保安検査の列)は地図の丸にせず、
# その出来事が起きる場所(into)の▶選択に入れる(自由の女神・ドーハのゲートと同じハブの形。選択肢は英文だけ)。
#   main = その場所のいつもの場面の行(英語)・ev = 出来事の行(英語)・en = 場所に入ったときの一言(英語)。
#   シンガポールの sinapt2(ジュエルの早めのチェックイン)は場所なので、丸のまま名前だけ「ジュエルのチェックイン」に直す(apt_sin.py)。
MERGE = {
    'dohapt2': dict(into='dgate', ev='Gate change'),   # ドーハのゲートはもとから▶(Gate desk / Board the plane)。そこに足す
    'rvnapt2': dict(into='rgate', main='Go to the gate', ev='Ask about the delay', en='This is the gate. What will you do?'),
    'athapt2': dict(into='agate', main='Go to the gate', ev='Ask about the gate change', en='This is the gate. What will you do?'),
    'romapt2': dict(into='mdplat', main='Find the platform', ev='Ask about the change', en='This is the departure board. What will you do?'),
    'zurapt2': dict(into='ztrain', main='Get on the train', ev='Ask the staff', en='This is the platform. What will you do?'),
    'fraapt2': dict(into='ftrain', main='Get on the train', ev='Ask about the platform change', en='This is the platform. What will you do?'),
    'lonapt2': dict(into='udgate', main='Go through security', ev='Hear the final call', en='This is security and the gate. What will you do?'),
    'lisapt2': dict(into='lgate', main='Go to the gate', ev='Ask about the gate change', en='This is the gate. What will you do?'),
    'nycapt2': dict(into='nyticket', main='Check in', ev='Ask the agent again', en='This is the check-in counter. What will you do?'),
    'hnlapt2': dict(into='hnboard', main='Read the board', ev='Ask about the delay', en='This is the departure board. What will you do?'),
    'sydapt2': dict(into='sexit', main='Go through security', ev='Ask about the wait', en='This is the security line. What will you do?'),
    'bkkapt2': dict(into='kdgate', main='Go to the gate', ev='Ask about the gate change', en='This is the gate. What will you do?'),
}
_CACHE = {}


def city(code):
    """都市の台本モジュール apt_<code>.py を読む(places=2か所・scenes=4場面・pa=空港アナウンス)"""
    if code not in _CACHE:
        _CACHE[code] = importlib.import_module('apt_' + code)
    return _CACHE[code]


def scenes_of(code):
    return city(code).scenes()


def add(D):
    for c in CODES:
        try:
            m = city(c)
        except ImportError:
            continue
        D.extend(dict((k, v) for k, v in s.items() if k != 'art') for s in m.scenes())


def places(code):
    """build.py の place() と同じ形(x,y は地図のモード表示用の仮の値。onemap の座標は spots())"""
    try:
        m = city(code)
    except ImportError:
        return []
    out = []
    for p in m.PLACES:
        if p['id'] in MERGE: continue   # 2026-12-20: 場所の▶へ統合(merges())
        out.append(dict(id=p['id'], name=p['name'], snd=SND[code], x=50, y=50, ico=p['ico'], tip=p['tip'], v=list(p['v']), seq=1, apt=1))
    return out


def spots(page):
    """onemap_data の SPOTS に足すスポット(S() と同じ形の dict)"""
    code = [c for c in CODES if PAGE[c] == page]
    if not code:
        return []
    try:
        m = city(code[0])
    except ImportError:
        return []
    return [dict(id=p['id'], x=p['x'], y=p['y'], anchor=p.get('anchor', '空港'), branch=p['parent'], via=p.get('via'), **({'side': p['lab']} if p.get('lab') else {})) for p in m.PLACES if p['id'] not in MERGE]   # lab: 札を置きたい向き(2026-12-25)。via: 道の通り道(地図の%)。2026-12-18 CI


def art_map(code):
    """場面 id → 既存の ART のキー"""
    try:
        m = city(code)
    except ImportError:
        return {}
    return dict((s['id'], (('apt_' + s['id']) if isinstance(s['art'], tuple) else s['art'])) for s in m.scenes() if s['art'])


def art_mix(code):
    """場面の絵を「空港の広間の絵 + 別の絵の話し手」で組む(新しい絵は足さない): [[新キー, 土台のキー, 話者ID, 話者を借りるキー, (あれば)この場面だけの話し手の絵 {n,sw,z1}]]"""
    try:
        m = city(code)
    except ImportError:
        return []
    return [['apt_' + s['id'], *s['art']] for s in m.scenes() if isinstance(s['art'], tuple)]


def dep_places(code):
    try:
        m = city(code)
    except ImportError:
        return []
    return [p['id'] for p in m.PLACES if p.get('side') == 'dep']


def card_rows():
    rows = []
    for c in CODES:
        try:
            m = city(c)
        except ImportError:
            continue
        rows.extend(m.CARDS)
    return rows


def arr_places(code):
    try:
        m = city(code)
    except ImportError:
        return []
    return [p['id'] for p in m.PLACES if p.get('side') == 'arr']


def gone_spots(page):
    """2026-12-20: 丸をなくした出来事の座標(地図の枠をそのままにするため)"""
    code = [c for c in CODES if PAGE[c] == page]
    if not code:
        return []
    try:
        m = city(code[0])
    except ImportError:
        return []
    return [dict(id=p['id'], x=p['x'], y=p['y']) for p in m.PLACES if p['id'] in MERGE]


def merges(code):
    """2026-12-20: 地図の丸にしない出来事 → [{id, into, v(出来事の場面), main, ev, en}](build.py の apt_patch が▶選択に入れる)"""
    try:
        m = city(code)
    except ImportError:
        return []
    out = []
    for p in m.PLACES:
        if p['id'] in MERGE:
            d = dict(MERGE[p['id']]); d['id'] = p['id']; d['v'] = list(p['v']); out.append(d)
    return out


def hall(code):
    """2026-12-25: 中に行き先がいくつかある寄り道(ドーハの到着ホール)の▶の行。行と場所の場面がずれていたら組み立てを止める。ない都市は None"""
    try:
        m = city(code)
    except ImportError:
        return None
    h = getattr(m, 'HALL', None)
    if not h: return None
    v = [p['v'] for p in m.PLACES if p['id'] == h['id']][0]
    got = [x for _, vs in h['rows'] for x in vs]
    if sorted(got) != sorted(v) or any([x for x in v if x in vs] != vs for _, vs in h['rows']) or h['art'] not in v or [vs[0] for _, vs in h['rows']] != v[:len(h['rows'])]:
        raise SystemExit('apt_data.hall: %s の行と場面がちがう %s / %s' % (h['id'], got, v))
    return h
