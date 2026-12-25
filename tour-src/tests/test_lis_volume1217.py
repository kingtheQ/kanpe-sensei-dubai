# -*- coding: utf-8 -*-
"""リスボンのボリューム増量(2026-12-17。16件→36件。+20。空港4件を入れると40件で他の都市と同じ)の恒常テスト。使い方: python3 -I tour-src/tests/test_lis_volume1217.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声・時間帯を静的に確かめる(ロンドン test_lon_volume1217 と同じやり方)。
  1. リスボンの場面は36件(chk165 の数え方から空港の lis_x_apt_* 4件を除く)
  2. 差替7件は必須スポットの中に入り、任意13件は GROUPS・REQ210・DEP210・LIS_IDS に入らない
  3. 必須スポットのクリア条件と出発解放条件は増量前と同じ(各組の先頭は今までの場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 数字・値段・時刻・営業時間・店名・ホテル名を台詞に入れない。確認済みの形だけ(28番の路面電車・車内でも切符・エッグタルトに砂糖とシナモン・ファドはユネスコ・歌の間は静かに・城のクジャク・ベレンは世界遺産・橋は金門橋に似る・渡し船 など)
  6. リスボンならではの体験(坂と路面電車・エッグタルト・ファド・川と橋・展望台・空港の寄り道)。キングとルルはお酒を頼まない。ルルは英語だけ。休止中のサンタ・ジュスタのエレベーターは出さない
  7. 時間帯: 挨拶が時刻で入れかわる場面に「おやすみ」「今夜」が出ない。朝食は朝だけ、ファドの店は夕方と夜だけ選ばれる
  8. 地図: 寄り道8か所(13場面)は branch で親が先。必須の丸の位置は増量前のまま。川(地図の青)の上に置かない。ほかの丸から離す
  9. 絵・声: 話者ごとに art.js の npcS・speaker_gender に登録。新しい話者は声をいちばん最後に決める(VOL_LAST)。背景の割り当て(artIdFor)
"""
import os, re, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data, lis_vol_data
D = dict((x['id'], x) for x in data.D)
lis = [x for x in data.D if x['id'].startswith('lis_') and not re.search(r'^lis_(sch_|ft$|rv|lvis|cafe242|x_apt_)', x['id'])]
ids = [x['id'] for x in lis]
DIFF = ['lis_metro_card', 'lis_nata', 'lis_sardines', 'lis_market', 'lis_tinned_fish', 'lis_hotel_breakfast', 'lis_hotel_checkout']
OPT = ['lis_x_' + s for s in ['tram_ticket', 'tram_ride', 'view_luzia', 'castle_peacock', 'fado_museum', 'fado_house', 'belem_nata', 'belem_tower',
                              'river_bridge', 'river_ferry', 'ev_lulu_hill', 'arr_info', 'dep_taxfree']]
NEW = DIFF + OPT
OLD = ['lis_immig1', 'lis_immig2', 'lis_bag1', 'lis_metro1', 'lis_cafe1', 'lis_shop1', 'lis_hotel1', 'lis_dep_checkin1', 'lis_dep_exit1', 'lis_dep_gate1']

# ---- 1 ----
rest = [i for i in ids if not re.match(r'^lis_(chat|les242|ev_|ltfront)', i) and i not in OLD + NEW]
chk('1 リスボンの場面は36件(旧16+差替7+任意13。空港4件は別)', len(ids) == 36 and not rest, (len(ids), rest, ids))
chk('1 差替7件・任意13件の台本がある', all(i in D for i in NEW) and len(DIFF) == 7 and len(OPT) == 13)
chk('1 chk165 の数え(空港込み)は40件で、アテネ・ローマ・チューリッヒ・フランクフルト・ロンドンと同じ', len([1 for x in data.D if x['id'].startswith('lis_') and not re.search(r'^lis_(sch_|ft$|rv|lvis|cafe242)', x['id'])]) == 40)

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('lis_arr'), g('lis_city'), g('lis_dep')
chk('3 到着の組は増量前と同じ3つで、先頭は今までの場面', arr_g == "[['lis_immig1','lis_immig2'],['lis_bag1'],['lis_metro1','lis_metro_card']]", arr_g)
chk('3 街の組は3つで、先頭は今までの場面', city_g == "[['lis_cafe1','lis_nata','lis_sardines','lis_market'],['lis_shop1','lis_tinned_fish'],['lis_hotel1','lis_hotel_breakfast','lis_hotel_checkout']]", city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['lis_dep_checkin1'],['lis_dep_exit1'],['lis_dep_gate1']]", dep_g)
chk('3 REQ210 の LIS は lis_arr と lis_city のまま', re.search(r"LIS:\[\s*'lis_arr'\s*,\s*'lis_city'\s*\]", trip) is not None)
chk('3 DEP210 の LIS は lis_dep のまま', re.search(r"LIS:'lis_dep'", trip) is not None)
chk('2 差替7件は必須の組に入っている', all("'%s'" % i in (arr_g + city_g) for i in DIFF))
chk('2 任意13件は GROUPS のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'lis_x_' not in arr_g + city_g + dep_g)
NEWP = 'ltram lview lfado lhill lbelem lriver larrinfo ltaxfree'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r"\b%s:'LIS'" % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 LIS_IDS は必須の場所だけから作る(LXOPT を足さない)', re.search(r"LIS_IDS = \[i for p in LARR \+ LCITY \+ LDEP for i in p\['v'\]\]", b) is not None)
for p, first, lst in [('lmetro', 'lis_metro1', ['lis_metro_card']), ('lcafe', 'lis_cafe1', ['lis_nata', 'lis_sardines', 'lis_market']),
                      ('lshop', 'lis_shop1', ['lis_tinned_fish']), ('lhotel', 'lis_hotel1', ['lis_hotel_breakfast', 'lis_hotel_checkout'])]:
    line = [l for l in b.split('\n') if l.lstrip().startswith("place('%s'" % p)][0]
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
def king(x):
    out = []
    for p in x['pairs']:
        out.append(p['y'].replace('*', ''))
        for o in p.get('opts') or []: out.append(o['y'].replace('*', ''))
    return out
ok4 = True; info = []
for i in NEW:
    x = D[i]; pr = x['pairs']; ch = [k for k, p in enumerate(pr) if p.get('opts')]
    full_ = ' '.join(texts(x)).lower()
    if len(pr) != 5 or len(ch) != 1 or len(pr[ch[0]]['opts']) != 2 or not pr[ch[0]].get('cards') or len(x['words']) != 5 or not (x.get('conv') and x.get('flow2')): ok4 = False; info.append((i, 'shape'))
    for w, jp in x['words']:
        if w.lower() not in full_: ok4 = False; info.append((i, w))
    for t in texts(x):
        if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t): ok4 = False; info.append((i, t[:20]))
chk('4 台本の形(5往復・選択1回2択・cards=1・単語5語が本文にある・英文に日本語なし)', ok4, info[:6])
low_all = ' '.join(' '.join(texts(D[i])) + ' ' + D[i]['intro'] for i in NEW).lower()
chk('4 「復習」「テスト」の言葉を入れない', not re.search(r'復習|テスト|\breview\b|\btest\b|\bquiz\b', low_all))
dup = [w for w in set(sum([[w for w, j in D[i]['words']] for i in NEW], [])) if sum(1 for i in NEW if w in [a for a, j in D[i]['words']]) > 2]
chk('4 同じ単語を3場面以上の「今日の語」にしない(水増ししない)', not dup, dup)
cafe1 = ' '.join(texts(D['lis_cafe1'])).lower()
chk('4 今までのカフェ(路面電車の車内で切符・エッグタルト)と同じ会話をくり返さない(寄り道の路面電車は「後ろへ・しっかりつかまる・坂」)',
    'hold on tight' in ' '.join(texts(D['lis_x_tram_ticket'])).lower() and 'hold on tight' not in cafe1)

# ---- 5 ----
ALL = ' '.join(' '.join(texts(D[i])) for i in NEW)
low = ALL.lower()
for name, pat in [('時刻(h:mm・am/pm・o\'clock)', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'),
                  ('値段の金額(euro・cent・€)', r'\beuros?\b|\bcents?\b|£|\$|€'),
                  ('営業時間・開館時間', r'opening hours|open from|opens at|closes at|closed on|open until|open till'),
                  ('店名・ホテル名', r'\b(starbucks|mcdonald|manteigaria|pasteis de belem|time out|hilton|marriott|hyatt|four seasons|ritz|tivoli|pestana|clube de fado|a severa)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\.pt\b|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない', not nums, nums[:5])
T = lambda i: ' '.join(texts(D[i])).lower()
chk('5 路面電車: 後ろへ・しっかりつかまる・坂が急(28番は坂と狭い道を走る)', all(w in T('lis_x_tram_ticket') for w in ['back', 'hold on', 'steep']))
chk('5 路面電車の道すじは公式に載る停留所だけ(グラサ・大聖堂・バイシャ・シアード・エストレラ)',
    all(w in T('lis_x_tram_ride') for w in ['graca', 'cathedral', 'baixa', 'chiado', 'estrela']))
chk('5 エッグタルト: シナモンと砂糖(公式観光局)', 'cinnamon' in T('lis_nata') and 'sugar' in T('lis_nata'))
chk('5 ベレンの菓子店は「ほぼ二百年」(1837年から。数字を言わない)', 'almost two hundred years' in T('lis_x_belem_nata') and 'secret' in T('lis_x_belem_nata'))
chk('5 ファド: 博物館で歌と歴史、店では歌の間は静かに', 'history' in T('lis_x_fado_museum') and ('silent' in T('lis_x_fado_house') or 'quiet' in T('lis_x_fado_house')))
chk('5 城にクジャクがいる(城の公式)', 'peacock' in T('lis_x_castle_peacock'))
chk('5 橋・渡し船・対岸の像', 'bridge' in T('lis_x_river_bridge') and 'ferry' in T('lis_x_river_ferry') and 'statue' in T('lis_x_river_bridge'))
chk('5 石だたみはすべりやすい', 'slippery' in T('lis_hotel_checkout'))
chk('5 免税は出発前に手続き(公式)', 'refund' in T('lis_x_dep_taxfree') and 'tax' in T('lis_x_dep_taxfree'))
chk('5 休止中のサンタ・ジュスタのエレベーターを出さない(2025年9月から休止)', 'santa justa' not in low and 'elevator' not in low and 'lift' not in low)
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は who_en に登録済み', all("'%s':" % D[i]['who'] in who for i in NEW), [D[i]['who'] for i in NEW if "'%s':" % D[i]['who'] not in who])

# ---- 6 ----
chk('6 坂と路面電車', 'tram' in T('lis_x_tram_ride') and 'hill' in T('lis_x_ev_lulu_hill'))
chk('6 エッグタルト(2か所)', 'tart' in T('lis_nata') and 'tart' in T('lis_x_belem_nata'))
chk('6 イワシ・缶詰・市場', 'sardines' in T('lis_sardines') and 'tin' in T('lis_tinned_fish') and 'market' in T('lis_market'))
chk('6 展望台', 'view' in T('lis_x_view_luzia'))
chk('6 空港の寄り道(到着の案内所・出発の免税)', 'information' in T('lis_x_arr_info') and 'refund' in T('lis_x_dep_taxfree'))
ALC = r'\b(beer|ale|lager|pint|wine|port|ginjinha|ginja|cider|gin|cocktail|whisky|whiskey|vodka|sangria|champagne)\b'
kl = ' '.join(' '.join(king(D[i])) for i in NEW).lower()
chk('6 キングはお酒を頼まない', not re.search(ALC, kl), re.findall(ALC, kl)[:3])
lulu = [p['n'] for i in NEW for p in D[i]['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu']
chk('6 ルルの台詞にもお酒がない', not re.search(ALC + r'|alcohol', ' '.join(lulu).lower()))
chk('6 ルルの台詞は英語だけ(日本語を話さない)', lulu and not any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t) for t in lulu))

# ---- 7 ----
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
bad = [x['id'] for x in data.D if x['id'].startswith('lis_') and re.search(SWAP, ' '.join(flat(x['pairs'])).lower()) and re.search(TIMEW, full(x).lower())]
chk('7 リスボンの、挨拶が時刻で入れかわる場面に「おやすみ」「今夜」が出ない', not bad, bad)
chk('7 チェックイン(lis_hotel1)は「Sleep well」「Good night」なし', not re.search(r'sleep well|good night|おやすみ', full(D['lis_hotel1']).lower()))
chk('7 新しい場面は、時刻で入れかわる挨拶を使わない', not [i for i in NEW if re.search(SWAP, ' '.join(texts(D[i])).lower())])
TIMED = ['lis_hotel_breakfast', 'lis_x_fado_house']
badt = [i for i in NEW if i not in TIMED and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|夜。|朝。|午後。|夜の|朝の', full(D[i]).lower())]
chk('7 朝食・ファドの店以外の新しい場面に「朝・夜」と決めつける言葉がない', not badt, badt)
chk('7 朝食は朝だけ、ファドの店は夕方と夜だけ選ばれる(TODONLY)', lis_vol_data.TODONLY == {'lis_hotel_breakfast': 'm', 'lis_x_fado_house': 'en'})
html7 = rd('tour/lisbon/index.html')
chk('7 リスボンのページの pickV が TODONLY で時間帯をしぼる', 'window.TODONLY=' in html7 and 'TODONLY[i];return !t||t.indexOf(s0)>=0' in html7)
chk('7 リスボンのページの pickV は seq=1 の場所で場面を上から順に出す', ' if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}' in html7.split('window.TODONLY=')[1][:600])
import shutil, subprocess, json
if shutil.which('node'):
    a7 = html7.index('window.TODONLY='); end = 'return pool[Math.floor(Math.random()*pool.length)]}'; b7 = html7.index(end, a7) + len(end)
    js = ("var window={};var save={seen:{}},lastId=null,slot='n';var TOD={now:function(){return slot}};" + html7[a7:b7].replace('TODONLY[i]', 'window.TODONLY[i]') +
          "var H={v:['lis_hotel1','lis_hotel_breakfast','lis_hotel_checkout'],seq:1},F={v:['lis_x_fado_museum','lis_x_fado_house'],seq:1};"
          "function at(s,seen,pl){slot=s;save.seen=seen;return pickV(pl)}"
          "console.log(JSON.stringify({n0:at('n',{},H),m1:at('m',{lis_hotel1:1},H),n1:at('n',{lis_hotel1:1},H),"
          "f_d:at('d',{lis_x_fado_museum:1},F),f_e:at('e',{lis_x_fado_museum:1},F),f_n:at('n',{lis_x_fado_museum:1},F)}))")
    r = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    chk('7 (node で実行) ホテルは1回目チェックイン・朝食は朝だけ。ファドの店は夕方と夜だけ(昼は博物館)',
        r == {'n0': 'lis_hotel1', 'm1': 'lis_hotel_breakfast', 'n1': 'lis_hotel_checkout', 'f_d': 'lis_x_fado_museum', 'f_e': 'lis_x_fado_house', 'f_n': 'lis_x_fado_house'}, r)

# ---- 8 地図 ----
sp = onemap_data.SPOTS['lisbon']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
chk('8 寄り道8か所(13場面)は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWP))
chk('8 寄り道の親は必須の場所', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWP))
chk('8 PAGES に opt がある', 'opt' in onemap_data.PAGES['lisbon'][0][1])
old = {'limmig': (51, 39.5), 'lbag': (43, 37.5), 'lmetro': (39, 43.5), 'lcafe': (53, 51.5), 'lshop': (44, 53), 'lhotel': (37, 50),
       'lcheck': (50, 45.5), 'ldepexit': (57, 42), 'lgate': (53, 34.5)}
chk('8 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()))
chk('8 寄り道の座標は地図の中で、すべて「推定」か「なし」と注記', all(5 <= byid[k]['x'] <= 92 and 15 <= byid[k]['y'] <= 90 and byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWP))
near = [(a, c) for a in NEWP for c in order if a != c and math.hypot(byid[a]['x'] - byid[c]['x'], byid[a]['y'] - byid[c]['y']) < 9]
near = [q for q in near if not ('lisapt1' in q and math.hypot((byid[q[0]]['x'] - byid[q[1]]['x']) * 9.2, (byid[q[0]]['y'] - byid[q[1]]['y']) * 16.1) >= 65)]   # 2026-12-25: 到着側へ寄せた空港の丸は、地図の絵の上の長さで見る(丸の直径は約50px)
chk('8 寄り道の丸はほかの丸から離す(地図の%で9以上)', not near, near)
from PIL import Image
im = Image.open(os.path.join(ROOT, 'tour/assets/art/lisbon-map-bg-v1.png')).convert('RGB'); W, H = im.size
def wet(k):   # 丸の中心と周り(横±2%・縦±1.5%)の9点に、地図の川・海の青が1つでもあれば川の上
    x, y = byid[k]['x'], byid[k]['y']
    return any(b > r + 15 and b > g for r, g, b in [im.getpixel((min(W - 1, int((x + dx) * W / 100)), min(H - 1, int((y + dy) * H / 100)))) for dx in (-2, 0, 2) for dy in (-1.5, 0, 1.5)])
chk('8 寄り道の丸を川(テージョ川)や海の上に置かない(地図の絵の色で確かめる)', not [k for k in NEWP if wet(k)], [k for k in NEWP if wet(k)])
for k in NEWP:
    chk('8 場所 %s の場面は寄り道の台本(lis_x_*)' % k, any(("place('%s'" % k) in line and 'lis_x_' in line for line in b.split('\n')))
chk('8 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'lisbon', dict(ORDER_GROUPS[OM_CODE['lisbon']], opt=LXOPT))" in b and 'opt:{p:PLACES_LXOPT' in b)

# ---- 9 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in NEW))
chk('9 新しい話者は20人(1場面に1人)', len(spk) == 20, len(spk))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'lis:%s':" % s in sg)]
chk('9 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
spl = b[b.index('SPL = r"""') + 11:]; spl = spl[:spl.index('"""')]
pit = re.findall(r'SP\.(l_\w+)=\{pitch:([\d.]+)', spl)
pv = dict((k, float(v)) for k, v in pit); newv = [pv.get(s) for s in spk]; oldv = [v for k, v in pv.items() if k not in spk]
chk('9 新しい話者20人のピッチは、たがいにも今までの話者とも別の値', None not in newv and len(set(newv)) == len(newv) and not set(newv) & set(oldv), [(s, pv.get(s)) for s in spk])
import voice_data
chk('9 新しい話者は声をいちばん最後に決める(VOL_LAST)', set('lis:' + s for s in spk) <= set(voice_data.VOL_LAST) and set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE))
card = rd('tour-src/cardlabel_data.py')
chk('9 cards=1 の番はすべて cardlabel_data にある(番の番号も一致)', all(re.search(r'^%s:%d ' % (i, [k for k, p in enumerate(D[i]['pairs']) if p.get('opts')][0]), card, re.M) for i in NEW))
m = re.search(r"var m=(\{lis_immig1:[^}]*\})", b).group(1)
amap = dict(re.findall(r"(\w+):'(\w+)'", m))
chk('9 20場面すべてに背景の割り当て(artIdFor)がある', all(i in amap for i in NEW), [i for i in NEW if i not in amap])
bad = []
for i in NEW:
    aid = amap.get(i, '')
    line = [l for l in art.split('\n') if l.startswith('ART.%s=' % aid)]
    if not line or not re.search(r"\b%s:(\{n:|')" % D[i]['sp'], line[0]): bad.append((i, aid, D[i]['sp']))
chk('9 話し相手の絵は、その場面の背景の npcS に登録されている', not bad, bad)
html = rd('tour/lisbon/index.html')
chk('9 リスボンのページに20場面と寄り道の地図が入っている', all('"%s"' % i in html for i in NEW) and 'PLACES_LXOPT' in html)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
