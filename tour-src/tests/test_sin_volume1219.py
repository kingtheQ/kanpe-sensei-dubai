# -*- coding: utf-8 -*-
"""シンガポールのボリューム増量(2026-12-19。17件→36件。+19。空港イベント4件を入れると40件で他の都市と同じ)の恒常テスト。使い方: python3 -I tour-src/tests/test_sin_volume1219.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声・時間帯を静的に確かめる(シドニーの test_syd_volume1218 と同じやり方)。
  1. シンガポールの場面は36件(chk165 の数え方から空港イベントの sin_x_apt_* 4件を除く)
  2. 差替9件は必須スポットの中に入り、寄り道10件は GROUPS・REQ210・DEP210・SIN_IDS に入らない
  3. 必須スポットのクリア条件と出発解放条件は増量前と同じ(各組の先頭は今までの場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 数字・値段・時刻・店名を台詞に入れない。確認済みの形だけ(ラクサ・コピ・トレーの返却・スーパーツリー・ロープウェイ・蝶の庭・滝の雨水)
  6. キングの実体験(部屋を3つ見て選ぶ・無料の冷蔵庫・ラクサ・決めポーズと夜景・巨大な木・ロープウェイ・綺麗で安全な電車・バスの国境はルルの豆知識)。
     空港の寄り道(到着・出発。滝は出発の側)。お酒なし。ルルは英語だけ
  7. 時間帯: 前からの場面と新しい場面に「おやすみ」「今夜」がない。コピは朝だけ、夜景と光のショーは夕方と夜だけ選ばれる
  8. 地図: 寄り道4か所(10場面)は branch で親が先。必須の丸の位置は増量前のまま。海の上に置かない。ほかの丸から離す。地図を広げない。道が丸の下を通らない
  9. 絵・声: 話者ごとに art.js の npcS・speaker_gender に登録(絵が届くまで共通の後ろ姿の絵を借りる)。声は英語で、いちばん最後に決める(VOL_LAST・VOL_BATCHES)
 10. ほかの都市の話者・絵・声の性別の登録数は増量前と同じ
"""
import os, re, sys, math, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data, sin_vol_data
D = dict((x['id'], x) for x in data.D)
SKIP = r'^sin_(sch_|ft$|rv|lvis|cafe242)'
sin = [x for x in data.D if x['id'].startswith('sin_') and not re.search(SKIP + '|^sin_x_apt_|^sin_box1$', x['id'])]   # sin_box1 はカラオケの部屋(会話の台本なし。chk165 も数えない)
ids = [x['id'] for x in sin]
DIFF = ['sin_arr_tickets', 'sin_hawker_laksa', 'sin_hawker_kopi', 'sin_hawker_tray', 'sin_bay_pose', 'sin_bay_night', 'sin_hotel_rooms', 'sin_hotel_fridge', 'sin_hotel_checkout']
OPT = ['sin_x_' + s for s in ['supertree', 'cloud', 'rhapsody', 'cable_ticket', 'cable_ride', 'sentosa_beach', 'mrt_ride', 'katong', 'dep_butterfly', 'dep_jewel']]
NEW = DIFF + OPT
OLD = ['sin_immig1', 'sin_immig2', 'sin_customs1', 'sin_mrt1', 'sin_hawker1', 'sin_street1', 'sin_hotel1', 'sin_ktv1', 'sin_dep_checkin1', 'sin_dep_board1', 'sin_dep_gate1']

# ---- 1 ----
rest = [i for i in ids if i not in OLD + NEW]
chk('1 シンガポールの場面は36件(増量前17+差替9+寄り道10。空港イベント4件は別)', len(ids) == 36 and len(rest) == 6, (len(ids), rest))
chk('1 差替9件・寄り道10件の台本がある', all(i in D for i in NEW) and len(DIFF) == 9 and len(OPT) == 10)
import subprocess, shutil
html_s = rd('tour/singapore/index.html')
apt = [x['id'] for x in data.D if x['id'].startswith('sin_x_apt_')]
chk('1 空港イベント6件を入れると42件(4件+2026-12-23 再訪と寄り道で丸の会話を2件足した)', len(ids) + len(apt) == 42, (len(ids), len(apt)))

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('sin_arr'), g('sin_city'), g('sin_dep')
chk('3 到着の組は4つのままで、先頭は今までの場面(空港の駅の2回目に旅行カウンター)', arr_g == "[['sin_immig1'],['sin_immig2'],['sin_customs1'],['sin_mrt1','sin_arr_tickets']]", arr_g)
chk('3 街の組は4つで、先頭は今までの場面', city_g == "[['sin_hawker1','sin_hawker_laksa','sin_hawker_kopi','sin_hawker_tray'],['sin_street1','sin_bay_pose','sin_bay_night'],['sin_hotel1','sin_hotel_rooms','sin_hotel_fridge','sin_hotel_checkout'],['sin_ktv1']]", city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['sin_dep_checkin1'],['sin_dep_board1'],['sin_dep_gate1']]", dep_g)
chk('3 REQ210 の SIN は sin_arr と sin_city のまま', re.search(r"SIN:\[\s*'sin_arr'\s*,\s*'sin_city'\s*\]", trip) is not None)
chk('3 DEP210 の SIN は sin_dep のまま', re.search(r"SIN:'sin_dep'", trip) is not None)
chk('2 差替9件は必須の組に入っている', all("'%s'" % i in arr_g + city_g for i in DIFF))
chk('2 寄り道10件は GROUPS のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'sin_x_' not in arr_g + city_g + dep_g)
NEWP = 'sggarden sgsentosa sgkatong sgjewel'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r"\b%s:'SIN'" % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 SIN_IDS は必須の場所だけから作る(SGXOPT を足さない)', re.search(r"SIN_IDS = \[i for p in SGARR \+ SGCITY \+ SGDEP for i in p\['v'\]\]", b) is not None)
for p, first, lst in [('sgmrt', 'sin_mrt1', ['sin_arr_tickets']), ('sghawk', 'sin_hawker1', ['sin_hawker_laksa', 'sin_hawker_kopi', 'sin_hawker_tray']), ('sgstreet', 'sin_street1', ['sin_bay_pose', 'sin_bay_night']),
                      ('sghotel', 'sin_hotel1', ['sin_hotel_rooms', 'sin_hotel_fridge', 'sin_hotel_checkout'])]:
    line = [l for l in b.split('\n') if l.lstrip().startswith("place('%s'" % p)][0]
    chk('2 %s は seq=1 で1回目は今までの場面(%s)' % (p, first), 'seq=1' in line and re.search(r"\['%s'," % first, line) is not None and all("'%s'" % i in line for i in lst))
sx = b[b.index('SGXOPT = ['):]; sx = sx[:sx.index('SIN_IDS')]
chk('2 寄り道10件は SGXOPT の4か所にそろって入っている', all("'%s'" % i in sx for i in OPT) and all("place('%s'" % p in sx for p in NEWP))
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
chk('4 同じ単語を3場面以上の「今日の語」にしない', not dup, dup)

# ---- 5 ----
low = ' '.join(' '.join(texts(D[i])) for i in NEW).lower()
for name, pat in [('時刻(h:mm・am/pm・o\'clock)', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'),
                  ('値段の金額(dollar・cent・$)', r'\bdollars?\b|\bbucks?\b|\bcents?\b|£|\$|€'),
                  ('営業時間', r'opening hours|open from|opens at|closes at|closed on|open until|open till'),
                  ('店名・ホテル名(ホテル名は sin_hotel1 の最初の一言だけ)', r'\b(scarlet|mandarin|shangri|hilton|marriott|hyatt|sheraton|westin|raffles hotel|changi recommends|ocbc|hsbc|shiseido|singapore airlines|scoot)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない', not nums, nums[:5])
T = lambda i: ' '.join(texts(D[i])).lower()
chk('5 ラクサ: ココナッツの辛いスープ・えび・スプーンだけで食べる店がある(visitsingapore)', all(w in T('sin_hawker_laksa') for w in ['coconut', 'prawns', 'only a spoon', 'cheap']))
chk('5 コピ: コピ=甘いミルク・コピ・オー=砂糖入りのブラック・カヤトースト(visitsingapore・sg101)', all(w in T('sin_hawker_kopi') for w in ['kopi o is black, with sugar', 'kaya toast', 'soy sauce']))
chk('5 トレー: 食べ終わったら返すのが決まり(NEA)', all(w in T('sin_hawker_tray') for w in ['return your tray', 'rule']))
chk('5 マーライオン: 頭がライオン・体が魚(visitsingapore)', 'the head of a lion and the body of a fish' in T('sin_bay_pose'))
chk('5 夜景: 湾の向こうの光と水のショーは無料(marinabaysands.com)。時刻を言わない', all(w in T('sin_bay_night') for w in ['light and water show', 'free']))
chk('5 スーパーツリー: 縦の庭・十六階建てくらい・太陽で発電(公式)', all(w in T('sin_x_supertree') for w in ['vertical gardens', 'sixteen floors', 'catch the sun']))
chk('5 ロープウェイ: 港の上を通って島に着く・片道か往復(Mount Faber Leisure)', all(w in T('sin_x_cable_ticket') for w in ['over the harbour', 'round trip', 'one way']))
chk('5 浜: シロソ・パラワン・タンジョンの3つをシャトルが結ぶ(sentosa.com.sg)', all(w in T('sin_x_sentosa_beach') for w in ['siloso', 'palawan', 'tanjong', 'shuttle']))
chk('5 MRT: 車内は飲食禁止・マリン・パレードで降りる(LTA)', all(w in T('sin_x_mrt_ride') for w in ['no eating or drinking', 'marine parade']))
chk('5 蝶の庭: 世界で最初・明るいときに飛ぶ(changiairport.com)', all(w in T('sin_x_dep_butterfly') for w in ['first one in the world', 'when it is bright']))
chk('5 ジュエルの滝: 雨水をくり返し使う(Changi の公式メディア)', all(w in T('sin_x_dep_jewel') for w in ['rain', 'again and again']))
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は who_en に登録済み', all(('"%s":' % D[i]['who'] in who) or ("'%s':" % D[i]['who'] in who) for i in NEW), [D[i]['who'] for i in NEW if not (('"%s":' % D[i]['who'] in who) or ("'%s':" % D[i]['who'] in who))])

# ---- 6 キングの実体験・定番・穴場・空港 ----
chk('6 実体験: ホテルで部屋を3つ見て選ぶ(比べる・好みを言う)', all(w in T('sin_hotel_rooms') for w in ['three rooms', 'first', 'second room', 'third room', 'quieter than', 'the quietest', 'i prefer', 'better for us']))
chk('6 実体験: チェックインで「三つ見て選べる」と案内され、ホテル名は The Scarlet Singapore', 'show you three rooms' in T('sin_hotel1') and 'the scarlet singapore' in T('sin_hotel1'))
chk('6 実体験: 小さな冷蔵庫の中身は無料', all(w in T('sin_hotel_fridge') for w in ['everything in the small fridge is free', 'every day']))
chk('6 実体験: ラクサが大好き・屋台は安い', 'i love laksa' in T('sin_hawker_laksa') and 'cheap and good' in T('sin_hawker_laksa'))
chk('6 実体験: マーライオンで決めポーズ・夜景', 'my best pose' in T('sin_bay_pose') and 'night view' in T('sin_bay_night'))
chk('6 実体験: 巨大な木・セントーサ島へロープウェイ', 'supertree' in T('sin_x_supertree') and 'cross by cable car' in T('sin_x_cable_ticket'))
chk('6 実体験: 電車は綺麗・混みすぎない・安全', all(w in T('sin_x_mrt_ride') for w in ['so clean', 'not too crowded', 'safe']))
lulu_bus = [p['n'] for p in D['sin_x_mrt_ride']['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu']
chk('6 実体験: バスで国境を越えた話は到着の場面にせず、ルルの豆知識(MRTの場面)', lulu_bus and 'by bus' in lulu_bus[0].lower() and 'malaysia' in lulu_bus[0].lower()
    and not any('by bus' in T(i) for i in ['sin_immig1', 'sin_immig2', 'sin_customs1', 'sin_mrt1', 'sin_arr_tickets']))
chk('6 穴場: カトンの色とりどりの家(人が住んでいるので道から)', 'katong' in T('sin_x_katong') and 'stay on the street' in T('sin_x_katong'))
chk('6 空港(到着の再訪=旅行カウンター・出発の寄り道=蝶の庭と滝)。背景は空港の絵', D['sin_arr_tickets']['bg'] == 'sgmrt' and D['sin_x_dep_butterfly']['bg'] == 'sgboard' and D['sin_x_dep_jewel']['bg'] == 'sgcheck')
import apt_data
ap = dict((p['id'], p) for p in apt_data.city('sin').PLACES)
chk('6 チャンギの滝は出発の側(空港イベントの滝の場面も sinapt2=出発へ。荷物を預けてから滝)', ap['sinapt2']['side'] == 'dep' and ap['sinapt2']['v'][:2] == ['sin_x_apt_checkin', 'sin_x_apt_vortex'] and ap['sinapt2']['v'][2:] == ['sin_x_apt_checkin2'] and 'sin_x_apt_vortex' not in ap['sinapt1']['v'])
ALC = r'\b(beer|ale|lager|pint|wine|cider|gin|cocktail|whisky|whiskey|vodka|rum|champagne|martini|sling)\b'
kl = ' '.join(' '.join(king(D[i])) for i in NEW).lower()
chk('6 キングはお酒を頼まない', not re.search(ALC, kl), re.findall(ALC, kl)[:3])
chk('6 冷蔵庫の中身にお酒を言わない', not re.search(ALC + r'|alcohol', T('sin_hotel_fridge')))
lulu = [p['n'] for i in NEW for p in D[i]['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu']
chk('6 ルルの台詞にもお酒がない', not re.search(ALC + r'|alcohol', ' '.join(lulu).lower()))
chk('6 ルルの台詞は英語だけ', lulu and not any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t) for t in lulu), len(lulu))

# ---- 7 ----
def full(x):
    t = []
    for p in x['pairs']:
        t += [p['n'], p['y'].replace('*', ''), p.get('njp', ''), p.get('yjp', '') or '']
        for o in p.get('opts') or []: t += [o['y'].replace('*', ''), o['rep'][0], o['rep'][1]]
    return ' '.join(t) + ' ' + x['intro']
SWAP = r'\*?good\*? \*?(morning|afternoon|evening)'
TIMEW = r'good night|tonight|sleep well|sweet dreams|おやすみ|今夜|今晩'
EVE = r'nice evening|すてきな夜を|いい夕方'
chk('7 マリーナベイの1回目(sin_street1)に「tonight」「nice evening」「今夜」がない(朝や昼にも出るため)', not re.search(TIMEW + '|' + EVE, full(D['sin_street1']).lower()), re.findall(TIMEW + '|' + EVE, full(D['sin_street1']).lower()))
chk('7 前からの場面(11件)に「tonight」「Good night」「おやすみ」「今夜」がない', not [i for i in OLD if re.search(TIMEW, full(D[i]).lower())], [i for i in OLD if re.search(TIMEW, full(D[i]).lower())])
chk('7 新しい場面は、時刻で入れかわる挨拶を使わない', not [i for i in NEW if re.search(SWAP, ' '.join(texts(D[i])).lower())])
chk('7 新しい場面に「おやすみ」「今夜」がない', not [i for i in NEW if re.search(TIMEW, full(D[i]).lower())])
TIMED = list(sin_vol_data.TODONLY)
badt = [i for i in NEW if i not in TIMED and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|after dark|夜。|朝。|夜の|朝の|夕方|夜景', full(D[i]).lower())]
chk('7 時間の決まった場面以外に「朝・夜」と決めつける言葉がない', not badt, badt)
TO = sin_vol_data.TODONLY
chk('7 コピは朝だけ・決めポーズと巨大な木と霧のドームと浜とカトンは朝昼夕・夜景と光のショーは夕方と夜・チェックアウトは朝と昼(TODONLY)',
    TO['sin_hawker_kopi'] == 'm' and TO['sin_bay_pose'] == 'mde' and TO['sin_bay_night'] == 'en' and TO['sin_x_rhapsody'] == 'en' and TO['sin_hotel_checkout'] == 'md'
    and TO['sin_x_supertree'] == 'mde' and TO['sin_x_cloud'] == 'mde' and TO['sin_x_sentosa_beach'] == 'mde' and TO['sin_x_katong'] == 'mde')
chk('7 TODONLY の場面はすべて実在して、時間帯は m・d・e・n だけ', all(i in D and v and set(v) <= set('mden') for i, v in TO.items()))
places = {}
for ln in b.split('\n'):
    m = re.match(r"\s*place\('(sg\w+)'.*?\[('sin_[^\]]*)\]", ln)
    if m: places[m.group(1)] = re.findall(r"'(sin_\w+)'", m.group(2))
hole = [(p, s) for p, vs in places.items() for s in 'mden' if not any(s in TO.get(v, 'mden') for v in vs)]
chk('7 どの場所も、朝・昼・夕方・夜のどれでも出せる場面がある', len(places) >= 15 and not hole, (len(places), hole))
html7 = rd('tour/singapore/index.html')
chk('7 シンガポールのページの pickV が TODONLY で時間帯をしぼり、seq=1 で上から順に出す', 'window.TODONLY=' in html7 and 'TODONLY[i];return !t||t.indexOf(s0)>=0' in html7
    and ' if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}' in html7.split('window.TODONLY=')[1][:900])
if shutil.which('node'):
    a7 = html7.index('window.TODONLY='); end = 'return pool[Math.floor(Math.random()*pool.length)]}'; b7 = html7.index(end, a7) + len(end)
    js = ("var window={};var save={seen:{}},lastId=null,slot='n';var TOD={now:function(){return slot}};" + html7[a7:b7].replace('TODONLY[i]', 'window.TODONLY[i]') +
          "var K={v:['sin_hawker1','sin_hawker_laksa','sin_hawker_kopi','sin_hawker_tray'],seq:1},H={v:['sin_hotel1','sin_hotel_rooms','sin_hotel_fridge','sin_hotel_checkout'],seq:1},"
          "B={v:['sin_street1','sin_bay_pose','sin_bay_night'],seq:1},G={v:['sin_x_supertree','sin_x_cloud','sin_x_rhapsody'],seq:1};"
          "function at(s,seen,pl){slot=s;save.seen=seen;return pickV(pl)}"
          "console.log(JSON.stringify({k_n0:at('n',{},K),k_m2:at('m',{sin_hawker1:1,sin_hawker_laksa:1},K),k_d2:at('d',{sin_hawker1:1,sin_hawker_laksa:1},K),"
          "h_0:at('m',{},H),h_1:at('n',{sin_hotel1:1},H),h_2:at('m',{sin_hotel1:1,sin_hotel_rooms:1},H),h_n3:at('n',{sin_hotel1:1,sin_hotel_rooms:1,sin_hotel_fridge:1},H),h_m3:at('m',{sin_hotel1:1,sin_hotel_rooms:1,sin_hotel_fridge:1},H),"
          "b_m1:at('m',{sin_street1:1},B),b_n1:at('n',{sin_street1:1},B),g_n:at('n',{},G),g_d:at('d',{},G)}))")
    r = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    chk('7 (node で実行) ホーカーは1回目→ラクサ→朝はコピ・昼は席取り。ホテルはチェックイン→部屋えらび→冷蔵庫→(朝)チェックアウト・(夜)チェックアウトは出ない。マリーナベイは朝=決めポーズ・夜=夜景。庭は夜=光のショー・昼=巨大な木',
        r == {'k_n0': 'sin_hawker1', 'k_m2': 'sin_hawker_kopi', 'k_d2': 'sin_hawker_tray', 'h_0': 'sin_hotel1', 'h_1': 'sin_hotel_rooms', 'h_2': 'sin_hotel_fridge',
              'h_n3': 'sin_hotel1', 'h_m3': 'sin_hotel_checkout', 'b_m1': 'sin_bay_pose', 'b_n1': 'sin_bay_night', 'g_n': 'sin_x_rhapsody', 'g_d': 'sin_x_supertree'}, r)

# ---- 8 地図 ----
sp = onemap_data.SPOTS['singapore']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
chk('8 寄り道4か所(10場面)は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWP))
chk('8 寄り道の親は必須の場所', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWP))
chk('8 出発の寄り道の親は出発の場所', byid['sgjewel']['branch'] in ('sgcheck', 'sgboard', 'sggate'))
chk('8 PAGES に opt がある', 'opt' in onemap_data.PAGES['singapore'][0][1])
old = {'sgimm1': (81, 45), 'sgimm2': (73.5, 48), 'sgcust': (79.5, 51.5), 'sgmrt': (72, 54.5), 'sghawk': (53, 61.5), 'sgstreet': (64, 53), 'sghotel': (55, 52), 'sgktv': (44, 60),
       'sgcheck': (73, 31.3), 'sgboard': (83, 38), 'sggate': (74, 42), 'sinschool': (50.0, 55.6), 'sinapt1': (67.5, 50), 'sinapt2': (44, 22)}
chk('8 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()), [(k, byid[k]['x'], byid[k]['y']) for k in old if (byid[k]['x'], byid[k]['y']) != old[k]])
xs = [s['x'] for s in sp]; ys = [s['y'] for s in sp]
chk('8 地図を広げない(丸の範囲は増量前と同じ x 44〜83・y 22〜61.5。広げると縦持ちの地図が縮む)', (min(xs), max(xs), min(ys), max(ys)) == (44, 83, 22, 61.5), (min(xs), max(xs), min(ys), max(ys)))
chk('8 寄り道の座標はすべて「推定」と注記', all(byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWP))
near = [(a, c) for a in NEWP for c in order if a != c and math.hypot((byid[a]['x'] - byid[c]['x']) * 9.2, (byid[a]['y'] - byid[c]['y']) * 16.1) < 75]
chk('8 寄り道の丸はほかの丸から離す(地図の絵の上で75px以上)', not near, near)
from PIL import Image
im = Image.open(os.path.join(ROOT, 'tour/assets/art/singapore-map-bg-v1.png')).convert('RGB'); W, H = im.size
def wet(k):
    x, y = byid[k]['x'], byid[k]['y']
    return any(b_ > r_ + 15 and b_ > g_ for r_, g_, b_ in [im.getpixel((min(W - 1, int((x + dx) * W / 100)), min(H - 1, int((y + dy) * H / 100)))) for dx in (-2, 0, 2) for dy in (-1.5, 0, 1.5)])
chk('8 寄り道の丸を海の上に置かない(地図の絵の色で確かめる)', not [k for k in NEWP if wet(k)], [k for k in NEWP if wet(k)])
chk('8 寄り道の丸は空港の寄り道(sinapt1・sinapt2)のあとに足す(先に足すと、sgmrt→sinapt1 の道の曲がる向きが変わり、マリーナベイの丸の下を通る)', all(order.index(k) > order.index('sinapt2') for k in NEWP) and order.index('sinapt1') == order.index('sggate') + 2)
chk('8 滝は出発の締め(蝶の庭→滝の順。seq=1)', re.search(r"place\('sgjewel'.*\['sin_x_dep_butterfly', 'sin_x_dep_jewel'\], seq=1\)", b) is not None)
# 道が別の丸の下を通らない(test_morning1214 の (B) と同じ式・6つの画面サイズ)
msrc = rd('tour-src/tests/test_morning1214.py'); ns = {'math': math, 'O': onemap_data, 'IW': 920, 'IH': 1610, 'R': 15}
exec(msrc[msrc.index('def view_k'):msrc.index('for city, ids in MOVED.items()')], ns)
pos = {s['id']: (s['x'] * 920 / 100, s['y'] * 1610 / 100) for s in sp}; segs = []
for j in range(1, len(sp)):
    b_ = sp[j]; bp = -1
    for nm in b_.get('branch', '').split('|'):
        if nm and nm in order and order.index(nm) < j: bp = order.index(nm); break
    a_ = sp[bp] if bp >= 0 else sp[j - 1]; rd_ = '' if bp >= 0 else a_.get('ride', '')
    segs.append((order.index(a_['id']), j, ns['curve'](ns['seg_pts'](pos[a_['id']], pos[b_['id']], j - 1, rd_, b_.get('via') if bp >= 0 else a_.get('via')))))
under = []
for (w, h) in [(320, 538), (350, 742), (390, 700), (430, 800), (768, 900), (1280, 720)]:
    r_ = 15 * ns['view_k'](list(pos.values()), w, h, 'singapore')
    for ia, ib, P in segs:
        for q, sid in enumerate(order):
            if q in (ia, ib): continue
            if min(math.hypot(x - pos[sid][0], y - pos[sid][1]) for x, y in P) < r_: under.append('%s-%s/%s %dx%d' % (order[ia], order[ib], sid, w, h))
chk('8 道が別の丸の下を通らない(6つの画面サイズ)', not under, under[:4])
chk('8 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'singapore', dict(ORDER_GROUPS[OM_CODE['singapore']], opt=SGXOPT))" in b and 'opt:{p:PLACES_GXOPT' in b)
amb = rd('tour-src/amb236_data.py')
chk('8 寄り道の場所に環境音がある', all("'%s':" % p in amb for p in NEWP))

# ---- 9 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in NEW))
chk('9 新しい話者は19人(1場面に1人)', len(spk) == 19, len(spk))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'sin:%s':" % s in sg)]
chk('9 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
import speaker_gender as SG
gm = [s for s in spk if SG.SPRITE_GENDER[SG.SPEAKER_ART['sin:' + s]][0] != SG.SPEAKER_CODE['sin:' + s][0]]
chk('9 絵の性別と、声の性別が合っている', not gm, gm)
pv = dict((k, float(v)) for k, v in re.findall(r'SP\.(sg_\w+)=\{pitch:([\d.]+)', b))
newv = [pv.get(s) for s in spk]; oldv = [v for k, v in pv.items() if k not in spk]
chk('9 新しい話者19人のピッチは、たがいにも今までのシンガポールの話者とも別の値', None not in newv and len(set(newv)) == len(newv) and not set(newv) & set(oldv), [(s, pv.get(s)) for s in spk])
import voice_data
chk('9 新しい話者は声をいちばん最後に決める(VOL_LAST・VOL_BATCHES の2組め。前の増量の話者の声も動かさない)',
    set('sin:' + s for s in spk) <= set(voice_data.VOL_LAST) and set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE)
    and len(voice_data.VOL_BATCHES) >= 2 and set('sin:' + s for s in spk) == set(voice_data.VOL_BATCHES[1]) and all(k.startswith('syd:') for k in voice_data.VOL_BATCHES[0]))
az = json.loads(re.search(r'AZV_MAP=(\{.*?\});', html7).group(1))['sp']
nonen = [(k, v) for k, v in az.items() if k.startswith('sin:') and k.split(':')[-1] in spk and not str(v).startswith('en-')]
chk('9 新しい話者19人の声はすべて英語の声(en-)', len([k for k in az if k.startswith('sin:') and k.split(':')[-1] in spk]) == 19 and not nonen, nonen[:3])
card = rd('tour-src/cardlabel_data.py')
chk('9 cards=1 の番はすべて cardlabel_data にある(番の番号も一致)', all(re.search(r'^%s:%d ' % (i, [k for k, p in enumerate(D[i]['pairs']) if p.get('opts')][0]), card, re.M) for i in NEW))
sid = b[b.index("_GID = {"):]; sid = sid[:sid.index('}')]
amap = dict(re.findall(r"'(\w+)': '(\w+)'", sid))
chk('9 19場面すべてに背景の割り当て(_GID)がある', all(i in amap for i in NEW), [i for i in NEW if i not in amap])
bad = []
INTRO = {'sin_hotel_rooms': 'gvrooms0', 'sin_hotel_fridge': 'gvfridge0'}   # 2026-12-20 キング「客室にスタッフを置かない」: 係の人は GO の前の吹き抜け(フロント)の絵にだけいる(部屋の絵は声と字幕だけ)
for i in NEW:
    aid = INTRO.get(i) or amap.get(i, '')
    line = [l for l in art.split('\n') if l.startswith('ART.%s=' % aid)]
    if not line or not re.search(r"\b%s:(\{n:|')" % D[i]['sp'], line[0]): bad.append((i, aid, D[i]['sp']))
chk('9 話し相手の絵は、その場面の背景の npcS に登録されている', not bad, bad)
chk('9 キングとルルは後ろ姿(hall-*-back)', all(re.search(r"lulu:\{n:'hall-lulu-back'.*king:\{n:'hall-king-back'", [l for l in art.split('\n') if l.startswith('ART.%s=' % amap[i])][0]) for i in NEW))
# キング(2026-12-19)「話し相手はキングたちの斜め後ろ姿を基本に」: 専用の絵が届くまで、借りる絵は後ろ姿の汎用の絵
# 2026-12-20 シンガポール素材パックの専用の絵(n1220h<頭>-sg_*。こちら向き=素材パックのまま)に置き換わった(詳しい検査は test_sin_chars1220.py)
chk('9 新しい話し相手19人は専用の絵(n1220h)', all(SG.SPEAKER_ART['sin:' + s].startswith('n1220h') for s in spk), [s for s in spk if not SG.SPEAKER_ART['sin:' + s].startswith('n1220h')])
chk('9 借りる絵のファイルがある', all(os.path.exists(os.path.join(ROOT, 'tour/assets/art/npc', SG.SPEAKER_ART['sin:' + s] + '.png')) for s in spk), [s for s in spk if not os.path.exists(os.path.join(ROOT, 'tour/assets/art/npc', SG.SPEAKER_ART['sin:' + s] + '.png'))])
rs = art[art.index('var ART254GAP='):]; rs = rs[:rs.index('\nfunction artSide253')]
js = rs + "\nvar D={king:{x:656,by:884},lulu:{x:520,by:884}};var a=artRS254(D,{n:'t-man-dashiki-back',x:900,by:890}),b=artRS254(D,{n:'n153h56-hawk',x:900,by:890});console.log(JSON.stringify([a.x,a.by,b.x,b.by]))"
r = json.loads(subprocess.check_output(['node', '-e', js]).decode())
chk('9 後ろ姿の話し相手も、タスク254の決まりどおり ふたりの斜め奥(少し先)に立つ(前からの相手と同じ位置)', r[:2] == r[2:] and r[1] < 884, r)
chk('9 シンガポールのページに19場面と寄り道の地図が入っている', all('"%s"' % i in html7 for i in NEW) and 'PLACES_GXOPT' in html7)

# ---- 10 ほかの都市の登録数 ----
cnt = {}; arts = {}; codes = {}
for k, v in SG.SPEAKER_ART.items():
    c = k.split(':')[0]; cnt[c] = cnt.get(c, 0) + 1; arts.setdefault(c, set()).add(v)
for k in SG.SPEAKER_CODE:
    c = k.split(':')[0]; codes[c] = codes.get(c, 0) + 1
# 増量の直前(main 0f45917)の数: (話者, 絵の種類, 声の性別の登録)
# 2026-12-22: 羽田の保安検査・出国審査は専用の絵が届き(e4d6162d)、性別は絵の登録(SPRITE_GENDER)から決まるので SPEAKER_CODE は 7→5。下で2人の性別が残っていることを確かめる
BEFORE = {'ath': (30, 25, 22), 'bkk': (11, 11, 1), 'doh': (29, 20, 23), 'fra': (31, 31, 21), 'hnd': (6, 3, 5), 'hnl': (28, 19, 19), 'lis': (30, 30, 21), 'lon': (29, 29, 20),
          'nbo': (26, 26, 10), 'nyc': (30, 30, 21), 'rom': (32, 28, 26), 'rvn': (29, 27, 24), 'syd': (30, 30, 20), 'zur': (30, 30, 20)}
assert all(SG.SPRITE_GENDER.get(SG.SPEAKER_ART.get(k)) for k in ('hnd:sec_n1', 'hnd:officer')), '羽田の2人の性別が無い'
less = dict((c, (n, (cnt.get(c, 0), len(arts.get(c, ())), codes.get(c, 0)))) for c, n in BEFORE.items() if cnt.get(c, 0) < n[0] or len(arts.get(c, ())) < n[1] or codes.get(c, 0) < n[2])
chk('10 ほかの都市の話者・絵・声の性別の登録数は増量前と同じか多い(減らさない)', not less, less)
chk('10 シンガポールの登録は 話者11→30・絵11→30(2026-12-20 素材パックの専用の絵19枚。増量のときは16)・声の性別1→20', (cnt.get('sin'), len(arts.get('sin', ())), codes.get('sin')) == (30, 30, 20), (cnt.get('sin'), len(arts.get('sin', ())), codes.get('sin')))
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
