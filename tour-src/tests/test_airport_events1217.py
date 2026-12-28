# -*- coding: utf-8 -*-
"""空港イベント(2026-12-17。キング依頼「ナイロビ以外の空港が薄いので、各都市の空港にイベントを足す。必須進行は延ばさない。寄り道・差替で」)の恒常テスト。
使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/test_airport_events1217.py
確認すること:
 (1) 台本: 13都市(ナイロビ以外)×4場面=52(2026-12-23 ドーハ・ロヴァニエミに4ずつ足して60、シンガポールに2足して62)。場面 id は <都市>_x_apt_*(trip.js が「寄り道」として通す形)。5往復・3番目が2択(英語だけ・ラベル1〜3語)・単語5語。
 (2) 言葉: 英語・日本語の台詞に数字(0-9)を入れない。お酒の言葉(wine / beer / cocktail / bar など)を入れない。値段・時刻・個人名を入れない。メールアドレスなどを入れない(公開リポジトリ)。
 (3) 場所: 都市ごとに2か所(到着側1・出発側1)。ID が重ならない・親(branch)が地図に実在・PAGES の mode に 'apt'・出発側は PLACEGRP で <都市>_dep に入る(出発の日も開く)。
 (4) 絵: 既存の ART のキーだけ(新しい絵は足さない)。土台と話し手を借りる組み合わせも既存のキーだけ。
 (5) 環境音: 空港アナウンス(現地語＋英語)は、別タスクが環境音のMP3に入れた(pa_ann_data.py)。ここでは重ねて鳴らさない(場面ごとのアナウンスの部品は持たない)。
     場面の bg は amb236_data の PLACE で環境音に結ばれる。空港の中の場面は terminal / station の音(放送入り)に当たる。例外は乗りもの・屋台の場面だけ(metro / hawker / snow)。
 (6) ビルド結果: 各都市のページに、その都市の4場面の id がある。ナイロビ(tour/index.html)には入らない。
実機(スマホ)での見え方・聞こえ方は確認できない(未確認)。"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)

import apt_data, onemap_data, speaker_gender
CITIES = ['doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']
chk('(1) 都市は13(ナイロビ・羽田を含まない)', apt_data.CODES == CITIES and 'nbo' not in apt_data.CODES, apt_data.CODES)
ALC = re.compile(r'\b(wine|beer|beers|cocktail|cocktails|whisky|whiskey|vodka|sake|champagne|liquor|alcohol|brewery|pub|bar|drunk)\b|ワイン|ビール|カクテル|ウイスキー|日本酒|お酒|酒|バー|飲み屋', re.I)
PRICE = re.compile(r'[$€£¥]|円|ドル|ユーロ|\b(dollars?|euros?|yen|pounds?|baht|francs?)\b', re.I)
CLOCK = re.compile(r'\b(a\.m\.|p\.m\.|o\'clock)\b|[0-9]時|午前|午後', re.I)
MAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+|https?://', re.I)
JA = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]')
ART = open(os.path.join(SRC, 'art.js'), encoding='utf-8').read()
art_keys = set(re.findall(r'ART\.(\w+)=', ART))
spots = {}
for pg, lst in onemap_data.SPOTS.items():
    spots[pg] = dict((s['id'], s) for s in lst)
PAGE = apt_data.PAGE
total = 0; seen_places = set(); cards_all = []
# 2026-12-23 キング「空港の寄り道が薄い都市(ドーハ4・ロヴァニエミ4)は12以上まで足す」: 寄り道の丸(apt1)に、同じ人ともう一度話す場面を4つずつ足した(rv1223_<都市>.py の KIT)。
# 残りは出発側の空港の場所の再訪(<都市>_x_dep_*。stalk_trouble の再訪の形)なので、ここの台本には入らない
NSC = {'doh': 8, 'rvn': 8, 'sin': 6}
for c in CITIES:
    m = apt_data.city(c); sc = m.scenes(); pl = m.PLACES
    tag = '[%s] ' % c
    ids = [s['id'] for s in sc]; total += len(sc)
    chk(tag + '(1) %d場面・id は %s_x_apt_*・重ならない' % (NSC.get(c, 4), c), len(sc) == NSC.get(c, 4) and all(re.match(r'^%s_x_apt_[a-z0-9]+$' % c, i) for i in ids) and len(set(ids)) == len(sc), ids)
    def strs(o):
        if isinstance(o, str): return [o]
        if isinstance(o, dict): return [x for v in o.values() for x in strs(v)]
        if isinstance(o, (list, tuple)): return [x for v in o for x in strs(v)]
        return []
    ok5 = ok2 = okw = True; txt = []
    for s in sc:
        pr = s['pairs']
        if len(pr) != 5: ok5 = False
        ch = pr[2] if len(pr) > 2 else None
        if not (isinstance(ch, dict) and len(ch.get('opts', ch.get('o', []))) == 2) and not (hasattr(ch, '__len__')): ok2 = False
        if len(s['words']) != 5: okw = False
        txt.append(s['intro']); txt += strs(pr); txt += strs(s['words'])
    chk(tag + '(1) 5往復・単語5語', ok5 and okw)
    blob = '\n'.join(txt)
    chk(tag + '(2) 数字なし', not re.search(r'[0-9]', blob), re.findall(r'.{0,12}[0-9].{0,12}', blob)[:3])
    chk(tag + '(2) お酒の言葉なし', not ALC.search(blob), ALC.findall(blob)[:3])
    chk(tag + '(2) 値段・時刻なし', not PRICE.search(blob) and not CLOCK.search(blob), (PRICE.findall(blob) + CLOCK.findall(blob))[:3])
    chk(tag + '(2) メール・URL なし', not MAIL.search(blob))
    # 場所
    chk(tag + '(3) 場所は2か所(到着1・出発1)', len(pl) == 2 and sorted(p['side'] for p in pl) == ['arr', 'dep'], [(p['id'], p['side']) for p in pl])
    vs = [v for p in pl for v in p['v']]
    chk(tag + '(3) 場所の場面 = 台本の4場面', sorted(vs) == sorted(ids), vs)
    pg = PAGE[c]
    for p in pl:
        if p['id'] in apt_data.MERGE:   # 2026-12-20 キング「地図の項目は全部行ける場所だけ」: 出発前の出来事は丸にせず、起きる場所の▶へ
            into = apt_data.MERGE[p['id']]['into']
            chk(tag + '(3) %s: 地図に丸がなく、出来事は場所 %s(地図にある)の▶に入る' % (p['id'], into), p['id'] not in seen_places and p['id'] not in spots[pg] and into in spots[pg], (p['id'], into))
        else:
            chk(tag + '(3) %s: id が重ならない・親が地図にある・地図に点がある' % p['id'], p['id'] not in seen_places and p['parent'] in spots[pg] and p['id'] in spots[pg] and spots[pg][p['id']].get('branch') == p['parent'], (p['id'], p['parent']))
        seen_places.add(p['id'])
    # 絵(既存のキーだけ)
    ok_art = True; why = []
    for s in sc:
        a = s['art']
        if a is None: continue
        ks = list(a)[:3] if isinstance(a, tuple) else [a]
        if isinstance(a, tuple) and len(a) > 3 and speaker_gender.SCENE_ART.get(s['id'], ('', ''))[1] != a[3]['n']: ok_art = False; why.append(a[3])   # 2026-12-24 4つ目=この場面だけの話し手の絵(SCENE_ART に登録があるものだけ)
        for k in ks:
            if k not in art_keys and not re.match(r'^[a-z]+_', k): ok_art = False; why.append(k)
        if isinstance(a, tuple) and a[0] not in art_keys: ok_art = False; why.append(a[0])
    chk(tag + '(4) 絵は既存の ART のキーだけ', ok_art, why)
    # カード
    for r in m.CARDS:
        mm = re.match(r'^(\w+):(\d+) (\w+) \| (.+)$', r)
        ok = bool(mm) and mm.group(1) in ids and mm.group(2) == '2'
        if ok:
            for part in mm.group(4).split(' | '):
                k, lab = part.split('=', 1)
                if not (1 <= len(lab.split()) <= 3) or JA.search(lab): ok = False
        if not ok: chk(tag + '(3) カードの行 %s' % r[:40], False)
    cards_all += m.CARDS
    # 環境音(別タスクの放送入りの音に当たる)
    import amb236_data
    TRANSIT = {'rvn_x_apt_express', 'rvn_x_apt_busback', 'lon_x_apt_express', 'lis_x_apt_metro', 'syd_x_apt_link', 'sin_x_apt_foodstreet', 'sin_x_apt_foodstreet2', 'sin_x_apt_mrt'}
    okamb = True; why = []
    for s in sc:
        v = amb236_data.PLACE.get(s['bg'])
        if v is None: okamb = False; why.append((s['id'], s['bg'], v)); continue
        if s['id'] not in TRANSIT and not v.endswith(('terminal', 'station')): okamb = False; why.append((s['id'], s['bg'], v))
    chk(tag + '(5) 場面の環境音は空港・駅の音(放送入り)・例外は乗りもの/屋台だけ', okamb, why)
chk('(1) 全部で62場面(13都市×4・ドーハとロヴァニエミに4ずつ・シンガポールに2足した)', total == 62, total)
chk('(3) カードの行がある(62)', len(cards_all) == 62, len(cards_all))
# ---- (3) PAGES の mode と PLACEGRP / (5) APTPA / (6) ビルド結果 ----
bt = open(os.path.join(SRC, 'build.py'), encoding='utf-8').read()
pages = {}
for c in CITIES:
    pg = PAGE[c]
    f = os.path.join(ROOT, 'tour', pg, 'index.html')
    h = open(f, encoding='utf-8').read(); pages[pg] = h
    chk('[%s] (6) ビルド結果に台本の場面の id がある' % c, all(('"%s"' % s['id']) in h or ("'%s'" % s['id']) in h for s in apt_data.city(c).scenes()))
    dep = [p['id'] for p in apt_data.city(c).PLACES if p['side'] == 'dep']
    chk('[%s] (3) 出発側は PLACEGRP で %s_dep に入る' % (c, c), all(("%s:'%s_dep'" % (d, c)) in h for d in dep), dep)
    chk('[%s] (3) PAGES の mode に apt' % c, ('MODES.apt=' in h))
nb = open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
chk('(6) ナイロビ(tour/index.html)に空港イベントは入らない', '_x_apt_' not in re.sub(r'var ALT1228=\{.*?\};', '', nb, flags=re.S))   # 2026-12-28: 済みの数え方の表(trip.js の ALT1228。全ページ共通)だけは除く
print('\n%s: %d 件の NG' % ('NG' if bad else 'ALL OK', len(bad)))
sys.exit(1 if bad else 0)
