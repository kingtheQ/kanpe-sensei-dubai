# -*- coding: utf-8 -*-
"""フランクフルトのボリューム増量(2026-12-17。16件→36件。+20)の恒常テスト。使い方: python3 -I tour-src/tests/test_fra_volume1217.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声を静的に確かめる(重なり・サイズは test_onemap198 / test_size237・252・253 が見る)。
  1. フランクフルトの場面は36件(数え方は chk165 と同じ: school/freetalk/cafe242/rv/lvis を除く)。ロヴァニエミ・アテネ・ローマ・チューリッヒ(36)と同じ
  2. 差替12件は必須スポットの中に入り(場所の v と GROUPS の同じ組)、任意8件は GROUPS・REQ210・DEP210・FRA_IDS に入らない
  3. 必須スポット(到着・街・出発)のクリア条件と出発解放条件は増量前と同じ(REQ210['FRA']=[fra_arr,fra_city]、DEP210['FRA']=fra_dep、各組の先頭の場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(台本の本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 未確認の事実(マイン・タワーの冬時間の切り替え日と屋外デッキの閉鎖・ゲーテハウスの営業時間・クリスマス市の日程・見本市の日程)・値段の金額・時刻・
     店名・空港の場面を台詞に入れない。数字は台詞に1つもない。確認済みの形だけ(最後のエレベーターは閉まる45分前・緑のソースは7種類のハーブ・2日続けて使える券)
  6. 依頼の中身: 市場は量り売り・値段を聞く、酒場は相席でキングとルルはお酒を頼まない(りんごジュース)、橋の鍵、高層ビルの夜景、ルルがソーセージをほしがる
  7. 地図: 寄り道6か所(8場面)は branch で、親が先にあり、PAGES に opt がある。必須の丸の位置は増量前のまま。川の上に丸を置かない
  8. 絵・声: 話者ごとに art.js の npcS・speaker_gender の絵と声の性別が登録されている。新しい話者は声をいちばん最後に決める(VOL_LAST)
"""
import os, re, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data
D = dict((x['id'], x) for x in data.D)
fra = [x for x in data.D if x['id'].startswith('fra_') and not re.search(r'^fra_(sch_|ft$|rv|lvis|cafe242)', x['id'])]   # chk165 の数え方
ids = [x['id'] for x in fra]
DIFF = ['fra_bakery_2', 'fra_tram_ticket', 'fra_tram_lost', 'fra_kleinmarkt_1', 'fra_kleinmarkt_wurst', 'fra_kleinmarkt_cheese',
        'fra_sachs_apple', 'fra_sachs_gruene', 'fra_sachs_neighbor', 'fra_sachs_bill', 'fra_hotel_breakfast', 'fra_hotel_checkout']
OPT = ['fra_x_' + s for s in ['roemer_square', 'eisernersteg', 'goethe_house', 'museum_embankment', 'main_tower_ticket', 'main_tower_deck', 'hotel_night_skyline', 'ev_lulu_wurst']]
OLD10 = ['fra_arr1', 'fra_bakery1', 'fra_tram1', 'fra_info1', 'fra_cafe1', 'fra_shop1', 'fra_hotel1', 'fra_dep_board1', 'fra_dep_ticket1', 'fra_dep_train1']
NEXT5 = ['xmas', 'dom_tower', 'airport', 'trade_fair']

# ---- 1 ----
rest = [i for i in ids if not re.match(r'^fra_(chat|les242|ev_merchant|ltfront)', i) and i not in OLD10 + DIFF + OPT]
chk('1 フランクフルトの場面は36件(旧16+差替12+任意8)', len(ids) == 36 and not rest, (len(ids), rest))
chk('1 差替12件・任意8件の台本がある', all(i in D for i in DIFF + OPT) and len(DIFF) == 12 and len(OPT) == 8)
chk('1 次回に回した5件(クリスマス市・大聖堂の塔・空港2つ・見本市)は入っていない', not [i for i in D if i.startswith('fra_') and any(n in i for n in NEXT5)])

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('fra_arr'), g('fra_city'), g('fra_dep')
chk('3 到着の組は増量前と同じ4つ(駅・ベーカリー・市内切符・案内所)。先頭は今までの場面',
    arr_g.startswith("[['fra_arr1'],['fra_bakery1',") and "],['fra_tram1'," in arr_g and arr_g.endswith("['fra_info1']]") and arr_g.count('],[') == 3, arr_g)
chk('3 街の組は3つ(カフェ・おみやげ屋・ホテル)で、先頭は今までの場面', city_g.count('],[') == 2 and city_g.startswith("[['fra_cafe1',") and "['fra_shop1'," in city_g and "['fra_hotel1'," in city_g, city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['fra_dep_board1'],['fra_dep_ticket1'],['fra_dep_train1']]", dep_g)
chk('3 REQ210 の FRA は fra_arr と fra_city のまま', re.search(r"FRA:\[\s*'fra_arr'\s*,\s*'fra_city'\s*\]", trip) is not None)
chk('3 DEP210 の FRA は fra_dep のまま', re.search(r"FRA:'fra_dep'", trip) is not None)
chk('2 差替12件は必須の組に入っている', all("'%s'" % i in (arr_g + city_g) for i in DIFF), [i for i in DIFF if "'%s'" % i not in arr_g + city_g])
chk('2 任意8件は GROUPS(必須・出発)のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'fra_x_' not in arr_g + city_g + dep_g)
chk('2 任意8件は寄り道の扱い(afterScene の素通し)', re.search(r'x_\\w\+\)\$/', trip) is not None)
NEWP = 'froemer fsteg fgoethe fmuseum ftower fnight'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r'\b%s:\'FRA\'' % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 FRA_IDS(全部の数え)は必須の場所だけから作る(FOPT を足さない)', "FRA_IDS = [i for p in FARR + FCITY + FDEP for i in p['v']]" in b)
for p, first in [('fbakery', 'fra_bakery1'), ('ftram', 'fra_tram1'), ('fcafe', 'fra_cafe1'), ('fshop', 'fra_shop1'), ('fhotel', 'fra_hotel1')]:
    line = [l for l in b.split('\n') if l.startswith(" place('%s'" % p)][0]
    chk('2 %s は seq=1 で1回目は今までの場面(%s)' % (p, first), 'seq=1' in line and re.search(r"\['%s'," % first, line) is not None)
for p, lst in [('fbakery', ['fra_bakery_2']), ('ftram', ['fra_tram_ticket', 'fra_tram_lost']), ('fcafe', ['fra_sachs_apple', 'fra_sachs_gruene', 'fra_sachs_neighbor', 'fra_sachs_bill']),
               ('fshop', ['fra_kleinmarkt_1', 'fra_kleinmarkt_wurst', 'fra_kleinmarkt_cheese']), ('fhotel', ['fra_hotel_breakfast', 'fra_hotel_checkout'])]:
    line = [l for l in b.split('\n') if l.startswith(" place('%s'" % p)][0]
    chk('2 %s の差替は場所の v と GROUPS の同じ組にある' % p, all("'%s'" % i in line for i in lst) and any(all("'%s'" % i in grp for i in lst) for grp in re.findall(r"\[[^\[\]]*\]", arr_g + city_g)))

# ---- 4 ----
def texts(x):
    out = []
    for p in x['pairs']:
        out.append(p['n']); out.append(p['y'].replace('*', ''))
        for o in p.get('opts') or []: out += [o['y'].replace('*', ''), o['rep'][0]]
    return out
def king(x):   # キングが声に出す文(選択肢を含む)。ルルの番(cx が lulu)は相手=ルルで、y はキング
    out = []
    for p in x['pairs']:
        out.append(p['y'].replace('*', ''))
        for o in p.get('opts') or []: out.append(o['y'].replace('*', ''))
    return out
ok4 = True; info = []
for i in DIFF + OPT:
    x = D[i]; pr = x['pairs']; ch = [k for k, p in enumerate(pr) if p.get('opts')]
    full = ' '.join(texts(x)).lower()
    if len(pr) != 5 or len(ch) != 1 or len(pr[ch[0]]['opts']) != 2 or not pr[ch[0]].get('cards') or len(x['words']) != 5 or not (x.get('conv') and x.get('flow2')): ok4 = False; info.append((i, 'shape'))
    for w, jp in x['words']:
        if w.lower() not in full: ok4 = False; info.append((i, w))
    for t in texts(x):
        if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t): ok4 = False; info.append((i, t[:20]))
chk('4 台本の形(5往復・選択1回2択・cards=1・単語5語が本文にある・英文に日本語なし)', ok4, info[:6])
low_all = ' '.join(' '.join(texts(D[i])) + ' ' + D[i]['intro'] for i in DIFF + OPT).lower()
chk('4 「復習」「テスト」の言葉を入れない', not re.search(r'復習|テスト|\breview\b|\btest\b|\bquiz\b', low_all))
dup = [w for w in set(sum([[w for w, j in D[i]['words']] for i in DIFF + OPT], [])) if sum(1 for i in DIFF + OPT if w in [a for a, j in D[i]['words']]) > 2]
chk('4 同じ単語を3場面以上の「今日の語」にしない(水増ししない)', not dup, dup)

# ---- 5 ----
ALL = ' '.join(' '.join(texts(D[i])) for i in DIFF + OPT)
low = ALL.lower()
for name, pat in [('時刻(h:mm・am/pm・o\'clock)', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'),
                  ('値段の金額(euro・cent・€)', r'\beuros?\b|\bcents?\b|\beur\b|\$|€'),
                  ('営業時間・開館時間(未確認のもの)', r'opening hours|open from|opens at|closes at|closed on|open until|open till'),
                  ('マイン・タワーの冬時間・屋外デッキ・高さ(未確認)', r'winter|summer|outdoor|outside deck|open air|open-air|rooftop|meters|metres|two hundred met|closed today|weather'),
                  ('クリスマス市・見本市(未確認の日程)', r'christmas|xmas|trade fair|\bfair\b|messe|advent'),
                  ('空港の場面・大聖堂の塔(次回)', r'airport|lounge|boarding|gate\b|cathedral tower|climb the tower'),
                  ('店名・ホテル名', r'\b(schreiber|wagner|gemalte|fichtekr|atschel|starbucks|mcdonald|hilton|marriott|hyatt|steigenberger|jumeirah)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\.de\b|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない(料金・時刻・番号を書かない)', not nums, nums[:5])
tw = ' '.join(texts(D['fra_x_main_tower_ticket'])).lower()
chk('5 展望台は確認済みの形だけ(最後のエレベーターは閉まる45分前・金土は遅くまで・家族券)', 'forty-five minutes before closing' in tw and 'fridays and saturdays' in tw and 'family ticket' in tw)
gs = ' '.join(texts(D['fra_sachs_gruene'])).lower()
chk('5 緑のソースは7種類のハーブ(確認済み)', 'seven herbs' in gs and 'green sauce' in gs)
mu = ' '.join(texts(D['fra_x_museum_embankment'])).lower()
chk('5 博物館の岸の券は2日続けて(確認済み。値段・館の数は言わない)', 'two days in a row' in mu)
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は日本語のラベルで who_en に登録済み', all("'%s'" % D[i]['who'] in who for i in DIFF + OPT), [D[i]['who'] for i in DIFF + OPT if "'%s'" % D[i]['who'] not in who])

# ---- 6 依頼の中身 ----
km = [' '.join(texts(D[i])).lower() for i in ['fra_kleinmarkt_1', 'fra_kleinmarkt_wurst', 'fra_kleinmarkt_cheese']]
chk('6 市場の3場面: 量り売り(weigh)が2場面以上・3場面とも値段を聞くか値段の見方を教わる', sum(1 for t in km if 'weigh' in t) >= 2 and all('how much' in t and 'price' in t for t in km), [t[:60] for t in km])
chk('6 市場は実名(Kleinmarkthalle)', 'kleinmarkthalle' in km[0])
SACHS = ['fra_sachs_apple', 'fra_sachs_gruene', 'fra_sachs_neighbor', 'fra_sachs_bill']
ALC = r'\b(beer|wine|cider|schnapps|cocktail|whisky|whiskey|vodka|prosecco|spritz|stöffche|stoeffche)\b'
kl = ' '.join(' '.join(king(D[i])) for i in DIFF + OPT).lower()
chk('6 キングとルルはお酒を頼まない(キングが声に出す文にお酒の名前がない)', not re.search(ALC, kl), re.findall(ALC, kl)[:3])
sa = ' '.join(king(D['fra_sachs_apple'])).lower()
chk('6 酒場で頼むのはりんごジュース(ノンアルコール)。お酒は飲まないと言う', 'apple juice' in sa and 'do not drink alcohol' in sa)
chk('6 酒場は相席(長いテーブルをいっしょに使う)', 'share tables' in ' '.join(texts(D['fra_sachs_apple'])).lower() and 'is this seat free' in ' '.join(texts(D['fra_sachs_neighbor'])).lower())
chk('6 ノンアルコールの現地の呼び名は使わない(一次情報で確認できなかった)', not re.search(r'schorle|saft\b|süßer|suesser', low))
lulu_alc = ' '.join(p['n'] for i in DIFF + OPT for p in D[i]['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu').lower()
chk('6 ルルの台詞にもお酒がない', not re.search(ALC + r'|alcohol', lulu_alc))
st = ' '.join(texts(D['fra_x_eisernersteg'])).lower()
chk('6 橋の鍵(locks・bridge)。鍵をかけるようにはすすめない(写真を撮る)', 'locks' in st and 'bridge' in st and 'photo' in st and not re.search(r'buy a lock|put (a|our) lock|hang (a|our) lock', ' '.join(king(D['fra_x_eisernersteg'])).lower()))
nt = ' '.join(texts(D['fra_x_hotel_night_skyline'])).lower()
chk('6 夜景: 高層ビルの明かり(skyline・night・lights)', 'skyline' in nt and 'night' in nt and 'lights' in nt)
lw = D['fra_x_ev_lulu_wurst']
chk('6 ルルがソーセージをほしがる(ルルの番が2回以上・sausage)', sum(1 for p in lw['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu') >= 2 and 'sausage' in ' '.join(texts(lw)).lower())
chk('6 ルルの台詞は英語だけ(日本語を話さない)', not any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', p['n']) for i in DIFF + OPT for p in D[i]['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu'))
tt = ' '.join(texts(D['fra_tram_ticket'])).lower()
chk('6 券売機は切符の種類で困る場面(1回券・1日券)', 'single ticket' in tt and 'day ticket' in tt and '券売機' in D['fra_tram_ticket']['intro'])
tl = ' '.join(texts(D['fra_tram_lost'])).lower()
chk('6 反対方向に乗ったと気づいてたずねる場面', 'wrong direction' in tl)

# ---- 7 地図 ----
sp = onemap_data.SPOTS['frankfurt']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
# 2026-12-25(キング): ホテルの中の場所は丸にしない(hotel1225_data.py)。場面・鍵・寄り道の扱いは今までどおりで、ホテルの丸から選ぶ
ROOM = 'fnight'; NEWS = [k for k in (NEWP) if k != ROOM]
chk('7 ホテルの中の場所 %s は丸にせず、ホテルの丸にまとめる(前の場所の記録は残る)' % ROOM, ROOM not in byid and onemap_data.INHOTEL.get(ROOM) == 'fhotel' and [s['id'] for s in onemap_data.WAS_SPOT['frankfurt']] == [ROOM])
chk('7 丸のある寄り道は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWS))
chk('7 寄り道の親は必須の場所(寄り道の寄り道にしない)', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWS))
chk('7 PAGES に opt がある', 'opt' in onemap_data.PAGES['frankfurt'][0][1])
old = {'farr': (34, 50), 'fbakery': (24, 51), 'ftram': (18, 57.5), 'finfo': (27, 62.5), 'fcafe': (42, 51.5), 'fshop': (52, 55.5), 'fhotel': (50, 46),
       'fboard': (40, 42.5), 'fticket': (30, 41), 'ftrain': (21, 36)}
chk('7 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()), [(k, byid[k]['x'], byid[k]['y']) for k in old])
chk('7 寄り道の座標は地図の中(5〜92 × 15〜90)で、すべて「推定」か「なし」と注記', all(5 <= byid[k]['x'] <= 92 and 15 <= byid[k]['y'] <= 90 and byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWS))
near = [(a, c) for a in NEWS for c in order if a != c and math.hypot(byid[a]['x'] - byid[c]['x'], byid[a]['y'] - byid[c]['y']) < 9]
chk('7 寄り道の丸はほかの丸から離す(地図の%で9以上)', not near, near)
def river_y(x):   # 地図の絵(frankfurt-map-bg-v1.png)の川の中心線(%)。画素で測った折れ線
    pts = [(0, 60.6), (33, 56.3), (48, 56.5), (80, 52.3), (100, 51.2)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1: return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
chk('7 寄り道の丸を川の上に置かない(川の中心線から3以上)', all(abs(byid[k]['y'] - river_y(byid[k]['x'])) >= 3 for k in NEWS), [(k, byid[k]['y'], river_y(byid[k]['x'])) for k in NEWS])
for k in NEWP:
    chk('7 場所 %s の場面は寄り道の台本(fra_x_*)' % k, any(("place('%s'" % k) in line and 'fra_x_' in line for line in b.split('\n')))
chk('7 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'frankfurt', dict(ORDER_GROUPS[OM_CODE['frankfurt']], opt=FOPT))" in b and 'opt:{p:PLACES_FOPT' in b)

# ---- 8 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in DIFF + OPT))
chk('8 新しい話者は20人(1場面に1人)', len(spk) == 20, len(spk))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'fra:%s':" % s in sg)]
chk('8 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
pit = re.findall(r'SP\.(f_\w+)=\{pitch:([\d.]+)', b)
chk('8 フランクフルトの話者のピッチはすべて別の値(%d人)' % len(pit), len(pit) == 31 and len(set(float(v) for k, v in pit)) == len(pit), pit)
import voice_data
chk('8 新しい話者は声をいちばん最後に決める(前からいる話者・雑談の人の声を玉突きで動かさない)', set('fra:' + s for s in spk) <= set(voice_data.VOL_LAST) and all(k.startswith(('fra:', 'lon:', 'lis:', 'nyc:', 'hnl:', 'syd:', 'sin:', 'bkk:')) for k in voice_data.VOL_LAST) and set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE))   # 2026-12-17: ロンドン増量の話者も VOL_LAST に入ったので、等しい→含まれる に / 2026-12-18: ホノルル増量(hnl:)・シドニー増量(syd:)も増量都市として許す / 2026-12-19: シンガポール増量(sin:)も
card = rd('tour-src/cardlabel_data.py')
chk('8 cards=1 の番はすべて cardlabel_data にある', all(re.search(r'^%s:\d+ ' % i, card, re.M) for i in DIFF + OPT))
fid = re.search(r"_FID = \{.*?\}", b, re.S).group(0)
chk('8 場面の絵: 20場面すべてに背景の割り当て(_FID)がある', all("'%s'" % i in fid for i in DIFF + OPT), [i for i in DIFF + OPT if "'%s'" % i not in fid])
# 話者の絵が、その場面の背景(art の id)の npcS に入っている(入っていないと相手が描かれない)
bad = []
for i in DIFF + OPT:
    aid = re.search(r"'%s': '(\w+)'" % i, fid).group(1)
    line = [l for l in art.split('\n') if l.startswith('ART.%s=' % aid)][0]
    if not re.search(r"\b%s:(\{n:|')" % D[i]['sp'], line): bad.append((i, aid, D[i]['sp']))
chk('8 話し相手の絵は、その場面の背景の npcS に登録されている', not bad, bad)
html = rd('tour/frankfurt/index.html')
chk('8 フランクフルトのページに20場面と寄り道の地図が入っている', all('"%s"' % i in html for i in DIFF + OPT) and 'PLACES_FOPT' in html)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
