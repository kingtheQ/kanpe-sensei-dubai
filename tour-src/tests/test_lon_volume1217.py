# -*- coding: utf-8 -*-
"""ロンドンのボリューム増量(2026-12-17。17件→36件。+19。空港4件を入れると40件で他の都市と同じ)の恒常テスト。使い方: python3 -I tour-src/tests/test_lon_volume1217.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声・時間帯を静的に確かめる(重なり・サイズは test_onemap198 / test_size237・252・253 が見る)。
  1. ロンドンの場面は36件(chk165 の数え方から空港の lon_x_apt_* 4件を除く)
  2. 差替9件は必須スポットの中に入り、任意10件は GROUPS・REQ210・DEP210・LON_IDS に入らない
  3. 必須スポットのクリア条件と出発解放条件は増量前と同じ(各組の先頭は今までの場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 数字・値段・時刻・営業時間・店名・ホテル名を台詞に入れない。確認済みの形だけ(博物館は無料で予約は無料・大きな荷物は持ちこめない・ビッグ・ベンは鐘・カラスは6羽の言い伝え など)
  6. キングの実体験(博物館で迷う・タクシー・公園のリス・ケバブ・アフタヌーンティー・フィッシュ＆チップス)が入っている。キングとルルはお酒を頼まない。ルルは英語だけ
  7. 時間帯: 挨拶が時刻で入れかわる場面に「おやすみ」「今夜」が出ない。新しい場面はいつ遊んでも合う言い方。朝食はロンドンの朝だけ選ばれる
  8. 地図: 寄り道7か所(10場面)は branch で親が先。必須の丸の位置は増量前のまま。川の上に置かない。ほかの丸から離す
  9. 絵・声: 話者ごとに art.js の npcS・speaker_gender に登録。新しい話者は声をいちばん最後に決める(VOL_LAST)。背景の割り当て(_LID)
"""
import os, re, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data, lon_vol_data
D = dict((x['id'], x) for x in data.D)
lon = [x for x in data.D if x['id'].startswith('lon_') and not re.search(r'^lon_(sch_|ft$|rv|lvis|cafe242|x_apt_)', x['id'])]
ids = [x['id'] for x in lon]
DIFF = ['lon_tube_lost', 'lon_info_rain', 'lon_fish_chips', 'lon_pub_order', 'lon_kebab', 'lon_borough_cheese', 'lon_leadenhall', 'lon_hotel_breakfast', 'lon_hotel_checkout']
OPT = ['lon_x_' + s for s in ['museum_ticket', 'museum_lost', 'big_ben', 'park_squirrel', 'tower_ravens', 'tower_bridge', 'taxi', 'afternoon_tea', 'ev_lulu_bus', 'hotel_night_tea']]
OLD10 = ['lon_arr1', 'lon_tube1', 'lon_info1', 'lon_luggage1', 'lon_cafe1', 'lon_shop1', 'lon_hotel1', 'lon_dep_board1', 'lon_dep_ticket1', 'lon_dep_gate1']
NEW = DIFF + OPT

# ---- 1 ----
rest = [i for i in ids if not re.match(r'^lon_(chat|les242|ev_merchant|ltfront)', i) and i not in OLD10 + NEW]
chk('1 ロンドンの場面は36件(旧17+差替9+任意10。空港4件は別)', len(ids) == 36 and not rest, (len(ids), rest))
chk('1 差替9件・任意10件の台本がある', all(i in D for i in NEW) and len(DIFF) == 9 and len(OPT) == 10)
chk('1 chk165 の数え(空港込み)は40件で、アテネ・ローマ・チューリッヒ・フランクフルトと同じ', len([1 for x in data.D if x['id'].startswith('lon_') and not re.search(r'^lon_(sch_|ft$|rv|lvis|cafe242)', x['id'])]) == 40)

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('lon_arr'), g('lon_city'), g('lon_dep')
chk('3 到着の組は増量前と同じ4つで、先頭は今までの場面', arr_g == "[['lon_arr1'],['lon_tube1','lon_tube_lost'],['lon_info1','lon_info_rain'],['lon_luggage1']]", arr_g)
chk('3 街の組は3つで、先頭は今までの場面', city_g.count('],[') == 2 and city_g.startswith("[['lon_cafe1',") and "['lon_shop1'," in city_g and "['lon_hotel1'," in city_g, city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['lon_dep_board1'],['lon_dep_ticket1'],['lon_dep_gate1']]", dep_g)
chk('3 REQ210 の LON は lon_arr と lon_city のまま', re.search(r"LON:\[\s*'lon_arr'\s*,\s*'lon_city'\s*\]", trip) is not None)
chk('3 DEP210 の LON は lon_dep のまま', re.search(r"LON:'lon_dep'", trip) is not None)
chk('2 差替9件は必須の組に入っている', all("'%s'" % i in (arr_g + city_g) for i in DIFF))
chk('2 任意10件は GROUPS のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'lon_x_' not in arr_g + city_g + dep_g)
NEWP = 'umuseum uwalk utower utaxi utea ubus unight'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r"\b%s:'LON'" % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 LON_IDS は必須の場所だけから作る(LNOPT を足さない)', "LON_IDS = [i for p in LNARR + LNCITY + LNDEP for i in p['v']]" in b)
for p, first, lst in [('utube', 'lon_tube1', ['lon_tube_lost']), ('uinfo', 'lon_info1', ['lon_info_rain']),
                      ('ucafe', 'lon_cafe1', ['lon_fish_chips', 'lon_pub_order', 'lon_kebab']), ('ushop', 'lon_shop1', ['lon_borough_cheese', 'lon_leadenhall']),
                      ('uhotel', 'lon_hotel1', ['lon_hotel_breakfast', 'lon_hotel_checkout'])]:
    line = [l for l in b.split('\n') if l.startswith(" place('%s'" % p)][0]
    chk('2 %s は seq=1 で1回目は今までの場面(%s)・差替は場所の v と同じ組' % (p, first),
        'seq=1' in line and re.search(r"\['%s'," % first, line) is not None and all("'%s'" % i in line for i in lst)
        and any(all("'%s'" % i in grp for i in lst) for grp in re.findall(r"\[[^\[\]]*\]", arr_g + city_g)))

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
for i in NEW:
    x = D[i]; pr = x['pairs']; ch = [k for k, p in enumerate(pr) if p.get('opts')]
    full = ' '.join(texts(x)).lower()
    if len(pr) != 5 or len(ch) != 1 or len(pr[ch[0]]['opts']) != 2 or not pr[ch[0]].get('cards') or len(x['words']) != 5 or not (x.get('conv') and x.get('flow2')): ok4 = False; info.append((i, 'shape'))
    for w, jp in x['words']:
        if w.lower() not in full: ok4 = False; info.append((i, w))
    for t in texts(x):
        if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t): ok4 = False; info.append((i, t[:20]))
chk('4 台本の形(5往復・選択1回2択・cards=1・単語5語が本文にある・英文に日本語なし)', ok4, info[:6])
low_all = ' '.join(' '.join(texts(D[i])) + ' ' + D[i]['intro'] for i in NEW).lower()
chk('4 「復習」「テスト」の言葉を入れない', not re.search(r'復習|テスト|\breview\b|\btest\b|\bquiz\b', low_all))
dup = [w for w in set(sum([[w for w, j in D[i]['words']] for i in NEW], [])) if sum(1 for i in NEW if w in [a for a, j in D[i]['words']]) > 2]
chk('4 同じ単語を3場面以上の「今日の語」にしない(水増ししない)', not dup, dup)

# ---- 5 ----
ALL = ' '.join(' '.join(texts(D[i])) for i in NEW)
low = ALL.lower()
for name, pat in [('時刻(h:mm・am/pm・o\'clock)', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'),
                  ('値段の金額(pound・pence・£)', r'\bpounds?\b|\bpence\b|\bquid\b|£|\$|€'),
                  ('営業時間・開館時間', r'opening hours|open from|opens at|closes at|closed on|open until|open till'),
                  ('店名・ホテル名', r'\b(starbucks|mcdonald|pret|costa|hilton|marriott|hyatt|savoy|ritz|fortnum|harrods|wetherspoon|poppies)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\.uk\b|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない', not nums, nums[:5])
T = lambda i: ' '.join(texts(D[i])).lower()
chk('5 博物館: 無料・無料の券を予約・荷物を調べる・大きな荷物は持ちこめない・クロークがある(公式で確認)',
    all(w in T('lon_x_museum_ticket') for w in ['free', 'ticket', 'search', 'luggage', 'cloakroom']))
chk('5 ビッグ・ベンは鐘の名前・時計は手で巻く(確認済み)', 'big ben is the name of the great bell' in T('lon_x_big_ben') and 'by hand' in T('lon_x_big_ben'))
chk('5 カラスは6羽の言い伝え・えさをあげない(確認済み)', 'six ravens' in T('lon_x_tower_ravens') and 'legend' in T('lon_x_tower_ravens'))
chk('5 公園のリスにえさをあげない(公式の呼びかけ)', re.search(r"can we feed the squirrels.*please do not", T('lon_x_park_squirrel')) is not None)
chk('5 パブはカウンターで頼みチップはふつういらない(確認済み)', 'bar' in T('lon_pub_order') and 'tip' in T('lon_pub_order'))
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は who_en に登録済み', all("'%s':" % D[i]['who'] in who for i in NEW), [D[i]['who'] for i in NEW if "'%s':" % D[i]['who'] not in who])

# ---- 6 キングの体験・お酒・ルル ----
chk('6 博物館で迷う', 'lost' in T('lon_x_museum_lost'))
chk('6 タクシー(黒いタクシー・メーター)', 'meter' in T('lon_x_taxi'))
chk('6 公園のリス', 'squirrel' in T('lon_x_park_squirrel'))
chk('6 ケバブ', 'kebab' in T('lon_kebab') or 'ケバブ' in D['lon_kebab']['who'])
chk('6 アフタヌーンティー(スコーン・ジャム・クリーム)', all(w in T('lon_x_afternoon_tea') for w in ['scones', 'jam', 'cream']))
chk('6 フィッシュ＆チップス', 'fish' in T('lon_fish_chips') and 'chips' in T('lon_fish_chips'))
ALC = r'\b(beer|ale|lager|pint|wine|cider|gin|cocktail|whisky|whiskey|vodka|prosecco|champagne)\b'   # キングの「お酒は飲まない(do not drink alcohol)」は頼んでいないので数えない
kl = ' '.join(' '.join(king(D[i])) for i in NEW).lower()
chk('6 キングはお酒を頼まない(キングが声に出す文にお酒の名前がない。「お酒は飲まない」と言う)', not re.search(ALC, kl) and 'do not drink alcohol' in kl, re.findall(ALC, kl)[:3])
lulu = [p['n'] for i in NEW for p in D[i]['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu']
chk('6 ルルの台詞にもお酒がない', not re.search(ALC + r'|alcohol', ' '.join(lulu).lower()))
chk('6 ルルの台詞は英語だけ(日本語を話さない)', lulu and not any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t) for t in lulu))
chk('6 パブではレモネードかジュース(ノンアルコール)', 'lemonade' in ' '.join(king(D['lon_pub_order'])).lower())

# ---- 7 時間帯(キングの決まり「会話と場面を合わせる。朝なのに「おやすみ」のようなズレはなし」) ----
# 挨拶(Good morning/afternoon/evening)は tod_data が「いまの現地の時刻」で入れかえる。入れかわる挨拶のある場面に、時刻の決まった言葉があるとズレる
def flat(v):
    if isinstance(v, str): return [v]
    if isinstance(v, dict): return sum([flat(w) for w in v.values()], [])
    if isinstance(v, (list, tuple)): return sum([flat(w) for w in v], [])
    return []
def full(x):
    if any(not isinstance(p, dict) for p in x['pairs']): return ' '.join(flat(x['pairs'])).replace('*', '') + ' ' + x.get('intro', '')
    t = []
    for p in x['pairs']:
        t += [p['n'], p['y'].replace('*', ''), p.get('njp', ''), p.get('yjp', '') or '']
        for o in p.get('opts') or []: t += [o['y'].replace('*', ''), o['rep'][0], o['rep'][1]]
    return ' '.join(t) + ' ' + x['intro']
SWAP = r'\*?good\*? \*?(morning|afternoon|evening)'
TIMEW = r'good night|tonight|sleep well|sweet dreams|おやすみ|今夜|今晩'
lonall = [x for x in data.D if x['id'].startswith('lon_')]
bad = [x['id'] for x in lonall if re.search(SWAP, ' '.join(flat(x['pairs'])).lower()) and re.search(TIMEW, full(x).lower())]
chk('7 ロンドンの、挨拶が時刻で入れかわる場面に「おやすみ」「今夜」が出ない(夜のチェックインの「Good night!」は外した)', not bad, bad)
chk('7 夜のチェックイン(lon_hotel1)の最後は「Good night!」なし', 'good night' not in full(D['lon_hotel1']).lower() and 'おやすみ' not in full(D['lon_hotel1']))
chk('7 新しい場面は、時刻で入れかわる挨拶を使わない', not [i for i in NEW if re.search(SWAP, ' '.join(texts(D[i])).lower())], [i for i in NEW if re.search(SWAP, ' '.join(texts(D[i])).lower())])
MORN = ['lon_hotel_breakfast']
chk('7 朝の場面(朝食)以外の新しい場面に「朝・夜・午後」と決めつける言葉がない(いつ遊んでも合う)',
    not [i for i in NEW if i not in MORN and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|夜。|朝。|午後。|夜の|朝の', full(D[i]).lower())],
    [i for i in NEW if i not in MORN and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|夜。|朝。|午後。|夜の|朝の', full(D[i]).lower())])
chk('7 朝食は朝だけ選ばれる(TODONLY は m)', lon_vol_data.TODONLY == {'lon_hotel_breakfast': 'm'})
html7 = rd('tour/london/index.html')
chk('7 ロンドンのページの pickV が TODONLY で時間帯をしぼる', 'window.TODONLY={"lon_hotel_breakfast": "m"};\nfunction pickV(pl){' in html7 and 'TODONLY[i];return !t||t.indexOf(s0)>=0' in html7)
chk('7 ほかの都市のページは変えない(TODONLY なし)', all('window.TODONLY=' not in rd('tour/%s/index.html' % c) for c in ['frankfurt', 'athens', 'rome', 'zurich']))   # 2026-12-23 再訪(stalk.js)が「時間帯の決まった場面があれば守る」ために TODONLY を読むようになったので、決めている(window.TODONLY=)かで見る   # 2026-12-17 リスボンも増量で TODONLY を持つ(test_lis_volume1217)
import shutil, subprocess, json
chk('7 ロンドンのページの pickV は seq=1 の場所で場面を上から順に出す(ドーハと同じ)', ' if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}' in html7.split('window.TODONLY=')[1][:600])
if shutil.which('node'):
    a7 = html7.index('window.TODONLY='); end = 'return pool[Math.floor(Math.random()*pool.length)]}'; b7 = html7.index(end, a7) + len(end)
    js = ("var window={};var save={seen:{}},lastId=null,slot='n';var TOD={now:function(){return slot}};" + html7[a7:b7].replace('TODONLY[i]', 'window.TODONLY[i]') +
          "var H={v:['lon_hotel1','lon_hotel_breakfast','lon_hotel_checkout'],seq:1},C={v:['lon_cafe1','lon_fish_chips','lon_pub_order','lon_kebab'],seq:1};"
          "function at(s,seen,pl){slot=s;save.seen=seen;return pickV(pl)}"
          "console.log(JSON.stringify({n0:at('n',{},H),m0:at('m',{},H),n1:at('n',{lon_hotel1:1},H),m1:at('m',{lon_hotel1:1},H),"
          "n2:at('n',{lon_hotel1:1,lon_hotel_breakfast:1},H),d3:at('d',{lon_hotel1:1,lon_hotel_checkout:1},H),c0:at('e',{},C),c1:at('e',{lon_cafe1:1},C)}))")
    r = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    chk('7 (node で実行) ホテルは1回目チェックイン。朝食は朝だけで、夜はチェックアウトへ。カフェは1回目が今までの場面',
        r == {'n0': 'lon_hotel1', 'm0': 'lon_hotel1', 'n1': 'lon_hotel_checkout', 'm1': 'lon_hotel_breakfast', 'n2': 'lon_hotel_checkout',
              'd3': 'lon_hotel1', 'c0': 'lon_cafe1', 'c1': 'lon_fish_chips'}, r)

# ---- 8 地図 ----
sp = onemap_data.SPOTS['london']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
# 2026-12-25(キング): ホテルの中の場所は丸にしない(hotel1225_data.py)。場面・鍵・寄り道の扱いは今までどおりで、ホテルの丸から選ぶ
ROOM = 'unight'; NEWS = [k for k in (NEWP) if k != ROOM]
chk('8 ホテルの中の場所 %s は丸にせず、ホテルの丸にまとめる(前の場所の記録は残る)' % ROOM, ROOM not in byid and onemap_data.INHOTEL.get(ROOM) == 'uhotel' and [s['id'] for s in onemap_data.WAS_SPOT['london']] == [ROOM])
chk('8 丸のある寄り道は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWS))
chk('8 寄り道の親は必須の場所', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWS))
chk('8 PAGES に opt がある', 'opt' in onemap_data.PAGES['london'][0][1])
old = {'uarr': (63, 35), 'utube': (72, 40), 'uinfo': (63, 45), 'ubag': (73, 51), 'ucafe': (56, 57), 'ushop': (65, 62.5), 'uhotel': (77, 58),
       'udboard': (12, 60), 'udtick': (22, 66.5), 'udgate': (11, 73)}
chk('8 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()))
chk('8 寄り道の座標は地図の中で、すべて「推定」か「なし」と注記', all(5 <= byid[k]['x'] <= 92 and 15 <= byid[k]['y'] <= 90 and byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWS))
near = [(a, c) for a in NEWS for c in order if a != c and math.hypot(byid[a]['x'] - byid[c]['x'], byid[a]['y'] - byid[c]['y']) < 9]
chk('8 寄り道の丸はほかの丸から離す(地図の%で9以上)', not near, near)
def river_y(x):   # 地図の絵(london-map-bg-v1.png)のテムズ川の中心線(%)。画素で測った折れ線
    pts = [(0, 71.8), (28, 67.7), (37, 67.1), (43.5, 64), (50, 62.5), (54, 63.6), (58.7, 62.7), (61, 64), (67.4, 60.9), (72.8, 59.3), (78, 59.6), (82.6, 61.5), (89, 63.1), (95.7, 61.5), (100, 60.9)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1: return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
chk('8 寄り道の丸を川の上に置かない(川の中心線から3以上)', all(abs(byid[k]['y'] - river_y(byid[k]['x'])) >= 3 for k in NEWS), [(k, byid[k]['y'], round(river_y(byid[k]['x']), 1)) for k in NEWS])
for k in NEWP:
    chk('8 場所 %s の場面は寄り道の台本(lon_x_*)' % k, any(("place('%s'" % k) in line and 'lon_x_' in line for line in b.split('\n')))
chk('8 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'london', dict(ORDER_GROUPS[OM_CODE['london']], opt=LNOPT))" in b and 'opt:{p:PLACES_LOPT' in b)
mainlis = b[b.index('MAIN_LIS'):] if 'MAIN_LIS' in b else ''
chk('8 リスボンのページは寄り道を持たない(ロンドンの文を写さない)', 'PLACES_LOPT' not in rd('tour/lisbon/index.html'))

# ---- 9 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in NEW))
chk('9 新しい話者は19人(1場面に1人)', len(spk) == 19, len(spk))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'lon:%s':" % s in sg)]
chk('9 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
spln = b[b.index('SPLN = r"""') + 12:]; spln = spln[:spln.index('"""')]   # ロンドンの話者だけ(リスボンの話者も l_ を使う)
pit = re.findall(r'SP\.(l_\w+)=\{pitch:([\d.]+)', spln)
chk('9 ロンドンの話者のピッチはすべて別の値(%d人)' % len(pit), len(set(float(v) for k, v in pit)) == len(pit) and all('SP.%s=' % s in b for s in spk), pit)
import voice_data
chk('9 新しい話者は声をいちばん最後に決める(VOL_LAST)', set('lon:' + s for s in spk) <= set(voice_data.VOL_LAST) and set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE))
card = rd('tour-src/cardlabel_data.py')
chk('9 cards=1 の番はすべて cardlabel_data にある', all(re.search(r'^%s:\d+ ' % i, card, re.M) for i in NEW))
lid = re.search(r"_LID = \{.*?\}", b, re.S).group(0)
chk('9 19場面すべてに背景の割り当て(_LID)がある', all("'%s'" % i in lid for i in NEW), [i for i in NEW if "'%s'" % i not in lid])
bad = []
for i in NEW:
    aid = re.search(r"'%s': '(\w+)'" % i, lid).group(1)
    line = [l for l in art.split('\n') if l.startswith('ART.%s=' % aid)][0]
    if not re.search(r"\b%s:(\{n:|')" % D[i]['sp'], line): bad.append((i, aid, D[i]['sp']))
chk('9 話し相手の絵は、その場面の背景の npcS に登録されている', not bad, bad)
html = rd('tour/london/index.html')
chk('9 ロンドンのページに19場面と寄り道の地図が入っている', all('"%s"' % i in html for i in NEW) and 'PLACES_LOPT' in html)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
