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
    return [dict(id=p['id'], x=p['x'], y=p['y'], anchor=p.get('anchor', '空港'), branch=p['parent'], via=p.get('via')) for p in m.PLACES]   # via: 道の通り道(地図の%)。2026-12-18 CI


def art_map(code):
    """場面 id → 既存の ART のキー"""
    try:
        m = city(code)
    except ImportError:
        return {}
    return dict((s['id'], (('apt_' + s['id']) if isinstance(s['art'], tuple) else s['art'])) for s in m.scenes() if s['art'])


def art_mix(code):
    """場面の絵を「空港の広間の絵 + 別の絵の話し手」で組む(新しい絵は足さない): [[新キー, 土台のキー, 話者ID, 話者を借りるキー]]"""
    try:
        m = city(code)
    except ImportError:
        return []
    return [['apt_' + s['id'], s['art'][0], s['art'][1], s['art'][2]] for s in m.scenes() if isinstance(s['art'], tuple)]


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
