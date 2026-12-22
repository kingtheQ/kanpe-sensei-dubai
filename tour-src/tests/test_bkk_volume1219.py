# -*- coding: utf-8 -*-
"""バンコクのボリューム増量(2026-12-19。17件→36件。+19。空港イベント4件を入れると40件で他の都市と同じ)の恒常テスト。使い方: python3 -I tour-src/tests/test_bkk_volume1219.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声・時間帯を静的に確かめる(シンガポールの test_sin_volume1219 と同じやり方)。
  1. バンコクの場面は36件(chk165 の数え方から空港イベントの bkk_x_apt_* 4件を除く)
  2. 差替6件は必須スポットの中に入り、寄り道13件は GROUPS・REQ210・DEP210・BKK_IDS に入らない
  3. 必須スポットのクリア条件と出発解放条件は増量前と同じ(各組の先頭は今までの場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 数字・値段・時刻・アプリ名・新しい場面のホテル名を台詞に入れない。確認済みの形だけ(陶器のかけら・金ぱくと貝の足の裏・服装・大理石・夕日のあとの明かり・ネズミの耳)
  6. キングの実体験(寝そべる仏像の足の裏・寺めぐり4つ・チョム・アルンの夕日が山場・時間帯で受けたマッサージ・パクチー抜き・配車アプリと渋滞でイライラの運転手・
     ピンクのガネーシャの一続き=日本語の窓口を避ける→乗り継ぎ→暑くて一時間ほどで帰る)。空港の寄り道(到着・出発。出発は1周目の締め)。お酒なし。ルルは英語だけ
  7. 時間帯: 前からの場面と新しい場面に「おやすみ」「今夜」がない。お寺は朝昼だけ、チョム・アルンは夕方だけ、川べりは夜だけ選ばれる
  8. 地図: 寄り道5か所(13場面)は branch で親が先。必須の丸の位置は増量前のまま。川の上に置かない。ほかの丸から離す。地図を広げない。新しい道が丸の下を通らない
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

import data, onemap_data, bkk_vol_data
D = dict((x['id'], x) for x in data.D)
SKIP = r'^bkk_(sch_|ft$|rv|lvis|cafe242)'
bkk = [x for x in data.D if x['id'].startswith('bkk_') and not re.search(SKIP + '|^bkk_x_apt_|^bkk_x_pty_|^bkk_arr_bus$', x['id'])]   # 2026-12-20: パタヤの遠出の寄り道7件(bkk_x_pty_*)は別の追加なので、この増量の数には入れない(test_bkk_pattaya1220 が見る)
ids = [x['id'] for x in bkk]
DIFF = ['bkk_pier_arun', 'bkk_cafe_tomyum', 'bkk_cafe_curry', 'bkk_hotel_boat', 'bkk_hotel_pool', 'bkk_hotel_checkout']
OPT = ['bkk_x_' + s for s in ['pho', 'palace', 'marble', 'chom_sunset', 'river_night', 'massage_day', 'massage_night', 'gan_counter', 'gan_change', 'gan_temple',
                               'arr_grab', 'dep_ocean', 'dep_farewell']]
NEW = DIFF + OPT
OLD = ['bkk_immig1', 'bkk_immig2', 'bkk_taxi1', 'bkk_rail1', 'bkk_street1', 'bkk_cafe1', 'bkk_hotel1', 'bkk_dep_checkin1', 'bkk_dep_tax1', 'bkk_dep_gate1']

# ---- 1 ----
rest = [i for i in ids if i not in OLD + NEW]
chk('1 バンコクの場面は36件(増量前17+差替6+寄り道13。空港イベント4件は別)', len(ids) == 36 and len(rest) == 7, (len(ids), rest))
chk('1 差替6件・寄り道13件の台本がある', all(i in D for i in NEW) and len(DIFF) == 6 and len(OPT) == 13)
import subprocess, shutil
apt = [x['id'] for x in data.D if x['id'].startswith('bkk_x_apt_')]
chk('1 空港イベント4件を入れると40件で、ほかの増量した都市と同じ', len(ids) + len(apt) == 40, (len(ids), len(apt)))

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('bkk_arr'), g('bkk_city'), g('bkk_dep')
chk('3 到着の組は増量前と同じ(2026-12-20 キング「到着後は空港からバスでパタヤへ」で3つめの組はパタヤ行きのバスに。test_bkk_pattaya1220 が見る)', arr_g == "[['bkk_immig1'],['bkk_immig2'],['bkk_arr_bus']]", arr_g)
chk('3 街の組は3つで、先頭は今までの場面', city_g == "[['bkk_street1','bkk_pier_arun'],['bkk_cafe1','bkk_cafe_tomyum','bkk_cafe_curry'],['bkk_hotel1','bkk_hotel_boat','bkk_hotel_pool','bkk_hotel_checkout']]", city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['bkk_dep_tax1'],['bkk_dep_checkin1'],['bkk_dep_gate1']]", dep_g)
chk('3 REQ210 の BKK は bkk_arr と bkk_city のまま', re.search(r"BKK:\[\s*'bkk_arr'\s*,\s*'bkk_city'\s*\]", trip) is not None)
chk('3 DEP210 の BKK は bkk_dep のまま', re.search(r"BKK:'bkk_dep'", trip) is not None)
chk('2 差替6件は必須の組に入っている', all("'%s'" % i in city_g for i in DIFF))
chk('2 寄り道13件は GROUPS のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'bkk_x_' not in arr_g + city_g + dep_g)
NEWP = 'kwat kmassage kganesha kgrab kdep'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r"\b%s:'BKK'" % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 BKK_IDS は必須の場所だけから作る(BKXOPT を足さない)', re.search(r"BKK_IDS = \[i for p in BKARR \+ BKCITY \+ BKDEP for i in p\['v'\]\]", b) is not None)
for p, first, lst in [('kpier', 'bkk_street1', ['bkk_pier_arun']), ('kcafe', 'bkk_cafe1', ['bkk_cafe_tomyum', 'bkk_cafe_curry']),
                      ('khotel', 'bkk_hotel1', ['bkk_hotel_boat', 'bkk_hotel_pool', 'bkk_hotel_checkout'])]:
    line = [l for l in b.split('\n') if l.lstrip().startswith("place('%s'" % p)][0]
    chk('2 %s は seq=1 で1回目は今までの場面(%s)' % (p, first), 'seq=1' in line and re.search(r"\['%s'," % first, line) is not None and all("'%s'" % i in line for i in lst))
sx = b[b.index('BKXOPT = ['):]; sx = sx[:sx.index('BKK_IDS')]
chk('2 寄り道13件は BKXOPT の5か所にそろって入っている', all("'%s'" % i in sx for i in OPT) and all("place('%s'" % p in sx for p in NEWP))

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
        if (p.get('cx') or {}).get('sp') == 'lulu': pass
        out.append(p['y'].replace('*', ''))
        for o in p.get('opts') or []: out.append(o['y'].replace('*', ''))
    return out
ok4 = True; info = []
for i in NEW:
    x = D[i]; pr = x['pairs']; ch = [k for k, p in enumerate(pr) if p.get('opts')]
    full_ = ' '.join(texts(x)).lower()
    if len(pr) != 5 or len(ch) != 1 or ch[0] != 2 or len(pr[ch[0]]['opts']) != 2 or not pr[ch[0]].get('cards') or len(x['words']) != 5 or not (x.get('conv') and x.get('flow2')): ok4 = False; info.append((i, 'shape'))
    for w, jp in x['words']:
        if w.lower() not in full_: ok4 = False; info.append((i, w))
    for t in texts(x):
        if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t): ok4 = False; info.append((i, t[:20]))
chk('4 台本の形(5往復・選択1回2択・3番目・cards=1・単語5語が本文にある・英文に日本語なし)', ok4, info[:6])
low_all = ' '.join(' '.join(texts(D[i])) + ' ' + D[i]['intro'] for i in NEW).lower()
chk('4 「復習」「テスト」の言葉を入れない', not re.search(r'復習|テスト|\breview\b|\btest\b|\bquiz\b', low_all))
dup = [w for w in set(sum([[w for w, j in D[i]['words']] for i in NEW], [])) if sum(1 for i in NEW if w in [a for a, j in D[i]['words']]) > 2]
chk('4 同じ単語を3場面以上の「今日の語」にしない', not dup, dup)

# ---- 5 ----
low = ' '.join(' '.join(texts(D[i])) for i in NEW).lower()
for name, pat in [('時刻(h:mm・am/pm・o\'clock)', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'),
                  ('値段の金額(baht・dollar・$)', r'\bbaht\b|\bdollars?\b|\bcents?\b|£|\$|€|฿'),
                  ('営業時間', r'opening hours|open from|opens at|closes at|closed on|open until|open till'),
                  ('アプリ名・ホテル名(ホテル名は bkk_hotel1 の最初の一言だけ)', r'\b(grab|bolt|uber|lineman|avani|anantara|iconsiam|asiatique|thai airways|\bana\b|\bjal\b)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない', not nums, nums[:5])
T = lambda i: ' '.join(texts(D[i])).lower()
chk('5 ワット・アルン: 陶器のかけら・急な階段・肩をかくす(Lonely Planet)', all(w in T('bkk_pier_arun') for w in ['pieces of old chinese porcelain', 'very steep', 'cover your shoulders']))
chk('5 ワット・ポー: 金ぱく・足の裏の貝の模様は百八のしるし・くつを脱ぐ・鉢に小銭(Lonely Planet)', all(w in T('bkk_x_pho') for w in ['gold leaf', 'shining shell', 'one hundred and eight', 'take off your shoes', 'drop a coin']))
chk('5 王宮: 開いている・短パンだめ・肩をかくす・エメラルド仏(royalgrandpalace.th)', all(w in T('bkk_x_palace') for w in ['it is open', 'no shorts', 'cover your shoulders', 'emerald buddha']))
chk('5 大理石寺院: イタリアの大理石・ならぶ仏像はどれもちがう・硬貨の裏(Wikipedia)', all(w in T('bkk_x_marble') for w in ['marble from italy', 'each one is different', 'back of a small thai coin']))
chk('5 チョム・アルン: 川の向かいにワット・アルン・夕日のあと明かりがつく(phuket101・trvlogue)', all(w in T('bkk_x_chom_sunset') for w in ['across the river', 'sun is going down', 'lights will come on']))
chk('5 トムヤム: 葉を上にのせる・グリーンカレーのペーストに種(National Geographic)', 'green leaves on top' in T('bkk_cafe_tomyum') and 'coriander seeds in the curry paste' in T('bkk_cafe_curry'))
chk('5 ホテル: 2026-12-20 キング「ホテルはパタヤだけ」で、シャトルボートはキッチン付きの部屋に・プールはパタヤのホテルのプールに(前の Avani の屋上・川の話はしない)', 'kitchen' in T('bkk_hotel_boat') and 'pool' in T('bkk_hotel_pool') and not any(w in T('bkk_hotel_boat') + T('bkk_hotel_pool') for w in ['skytrain', 'rooftop', 'river']))
chk('5 ガネーシャ: 窓口の上の板に値段・駅のうしろから小さなバス・満員で出る・帰りの最後は午後・ネズミの耳にささやく', 'board above me' in T('bkk_x_gan_counter') and 'back of the station' in T('bkk_x_gan_counter')
    and all(w in T('bkk_x_gan_change') for w in ['leaves when it is full', 'last truck back', 'afternoon']) and all(w in T('bkk_x_gan_temple') for w in ['whisper your wish', 'cover the other ear', 'color of your birthday']))
chk('5 出発ロビー: 鬼と神さまが大きな蛇を引く像・王宮と同じ鬼', all(w in T('bkk_x_dep_ocean') for w in ['giants pull', 'gods pull', 'snake']) and 'palace gate' in T('bkk_x_dep_farewell'))
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は who_en に登録済み', all(('"%s":' % D[i]['who'] in who) or ("'%s':" % D[i]['who'] in who) for i in NEW), [D[i]['who'] for i in NEW if not (('"%s":' % D[i]['who'] in who) or ("'%s':" % D[i]['who'] in who))])

# ---- 6 キングの実体験・定番・穴場・空港 ----
chk('6 実体験: ワット・ポーの寝そべる仏像と、足の裏の細かい模様に驚く', all(w in T('bkk_x_pho') for w in ['lying down', 'so long', 'tiny patterns', 'look at the feet']))
chk('6 実体験: 寺めぐり(ワット・アルン・ワット・プラケオ/王宮・大理石寺院)', 'wat arun' in T('bkk_pier_arun') and 'palace' in T('bkk_x_palace') and 'marble temple' in T('bkk_x_marble'))
chk('6 実体験: 締めはチョム・アルンで川越しのワット・アルンと夕日(山場=寺めぐりの最後で、夕方だけ)', 'chom arun' in T('bkk_x_chom_sunset') and 'wat arun is right across the river' in T('bkk_x_chom_sunset') and 'last dinner of the trip' in T('bkk_x_chom_sunset')
    and bkk_vol_data.TODONLY['bkk_x_chom_sunset'] == 'e')
nocori = [i for i in NEW if 'no coriander, please' in ' '.join(king(D[i])).lower()]
chk('6 実体験: パクチー抜き「No coriander, please.」は注文の場面で毎回キングが言う(3場面以上)', len(nocori) >= 3 and {'bkk_cafe_tomyum', 'bkk_cafe_curry', 'bkk_x_chom_sunset'} <= set(nocori), nocori)
chk('6 実体験: 着いた時間帯で受けたタイマッサージ(朝昼は足・夕方と夜はタイ式)', bkk_vol_data.TODONLY['bkk_x_massage_day'] == 'md' and bkk_vol_data.TODONLY['bkk_x_massage_night'] == 'en'
    and 'massage' in T('bkk_x_massage_day') and 'thai massage' in T('bkk_x_massage_night'))
chk('6 実体験: 配車アプリで呼ぶ・渋滞でイライラの運転手', all(w in T('bkk_x_arr_grab') for w in ['app', 'traffic', 'every day, the same', 'angry at the traffic']) and 'with an app' in T('bkk_hotel_checkout') and 'with an app' in T('bkk_x_marble'))
chk('6 実体験: ピンクのガネーシャは遠出の一続き(日本語の窓口は高い口コミ→別の窓口で値段を聞く→直行の車を断る→乗り継ぎ→暑くて一時間ほどで帰る)',
    'japanese sign is expensive' in T('bkk_x_gan_counter') and 'how much is a ticket' in T('bkk_x_gan_counter') and 'no, thank you. no private van' in T('bkk_x_gan_counter')
    and 'where do we change' in T('bkk_x_gan_change') and 'so hot' in T('bkk_x_gan_temple') and 'about an hour was enough' in T('bkk_x_gan_temple'))
chk('6 ピンクのガネーシャは市内の必須進行に入らない(寄り道だけ。パタヤは 2026-12-20 キングの追加修正でホテルの町になったので、ホテルの場面に出てよい)', not re.search(r'ganesha', ' '.join(T(i) for i in OLD + DIFF)))
chk('6 空港(到着の寄り道=配車アプリ・出発の寄り道=像と鬼。背景は空港の絵)', D['bkk_x_arr_grab']['bg'] == 'ktaxi' and D['bkk_x_dep_ocean']['bg'] == 'kdcheck' and D['bkk_x_dep_farewell']['bg'] == 'kdcheck')
chk('6 1周目の締め: 出発の寄り道の最後で「羽田へ帰ろう」', 'next stop, haneda' in T('bkk_x_dep_farewell') and "let's go home" in T('bkk_x_dep_farewell'))
ALC = r'\b(beer|ale|lager|pint|wine|cider|gin|cocktail|whisky|whiskey|vodka|rum|champagne|martini|sling|sangsom|chang|singha|leo)\b'
kl = ' '.join(' '.join(king(D[i])) for i in NEW).lower()
chk('6 キングはお酒を頼まない', not re.search(ALC, kl), re.findall(ALC, kl)[:3])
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
chk('7 前からの場面(10件)に「tonight」「Good night」「おやすみ」「今夜」がない(ホテルのチェックインも朝や昼に出る)', not [i for i in OLD if re.search(TIMEW, full(D[i]).lower())], [i for i in OLD if re.search(TIMEW, full(D[i]).lower())])
chk('7 出発のチェックインの場面の説明に「(夜)」がない', '(夜)' not in D['bkk_dep_checkin1']['intro'])
chk('7 新しい場面は、時刻で入れかわる挨拶を使わない', not [i for i in NEW if re.search(SWAP, ' '.join(texts(D[i])).lower())])
chk('7 新しい場面に「おやすみ」「今夜」がない', not [i for i in NEW if re.search(TIMEW, full(D[i]).lower())])
TIMED = list(bkk_vol_data.TODONLY)
badt = [i for i in NEW if i not in TIMED and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|after dark|sunset|夜。|朝。|夜の|朝の|夕方|夕日|夜景|暗くなった', full(D[i]).lower())]
chk('7 時間の決まった場面以外に「朝・夜・夕日」と決めつける言葉がない', not badt, badt)
TO = bkk_vol_data.TODONLY
chk('7 お寺(ワット・アルン・ワット・ポー・王宮・大理石寺院)は朝と昼・チョム・アルンは夕方・川べりは夜・プールとシャトルは朝昼夕・チェックアウトは朝と昼(TODONLY)',
    all(TO[i] == 'md' for i in ['bkk_pier_arun', 'bkk_x_pho', 'bkk_x_palace', 'bkk_x_marble', 'bkk_hotel_checkout', 'bkk_x_gan_change', 'bkk_x_gan_temple'])
    and TO['bkk_x_chom_sunset'] == 'e' and TO['bkk_x_river_night'] == 'n' and TO['bkk_hotel_pool'] == 'mde' and TO['bkk_hotel_boat'] == 'mde')
chk('7 TODONLY の場面はすべて実在して、時間帯は m・d・e・n だけ', all(i in D and v and set(v) <= set('mden') for i, v in TO.items()))
places = {}
for ln in b.split('\n'):
    m = re.match(r"\s*place\('(k\w+)'.*?\[('bkk_[^\]]*)\]", ln)
    if m: places[m.group(1)] = re.findall(r"'(bkk_\w+)'", m.group(2))
hole = [(p, s) for p, vs in places.items() for s in 'mden' if not any(s in TO.get(v, 'mden') for v in vs)]
chk('7 どの場所も、朝・昼・夕方・夜のどれでも出せる場面がある', len(places) >= 14 and not hole, (len(places), hole))
html7 = rd('tour/bangkok/index.html')
chk('7 バンコクのページの pickV が TODONLY で時間帯をしぼり、seq=1 で上から順に出す', 'window.TODONLY=' in html7 and 'TODONLY[i];return !t||t.indexOf(s0)>=0' in html7
    and ' if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}' in html7.split('window.TODONLY=')[1][:1400])
if shutil.which('node'):
    a7 = html7.index('window.TODONLY='); end = 'return pool[Math.floor(Math.random()*pool.length)]}'; b7 = html7.index(end, a7) + len(end)
    js = ("var window={};var save={seen:{}},lastId=null,slot='n';var TOD={now:function(){return slot}};" + html7[a7:b7].replace('TODONLY[i]', 'window.TODONLY[i]') +
          "var W={v:['bkk_x_pho','bkk_x_palace','bkk_x_marble','bkk_x_chom_sunset','bkk_x_river_night'],seq:1},H={v:['bkk_hotel1','bkk_hotel_boat','bkk_hotel_pool','bkk_hotel_checkout'],seq:1},"
          "P={v:['bkk_street1','bkk_pier_arun'],seq:1},M={v:['bkk_x_massage_day','bkk_x_massage_night'],seq:1},G={v:['bkk_x_gan_counter','bkk_x_gan_change','bkk_x_gan_temple'],seq:1};"
          "function at(s,seen,pl){slot=s;save.seen=seen;return pickV(pl)}"
          "console.log(JSON.stringify({w_m0:at('m',{},W),w_d2:at('d',{bkk_x_pho:1,bkk_x_palace:1},W),w_e0:at('e',{},W),w_n0:at('n',{},W),"
          "h_0:at('n',{},H),h_n1:at('n',{bkk_hotel1:1},H),h_m1:at('m',{bkk_hotel1:1},H),h_m3:at('m',{bkk_hotel1:1,bkk_hotel_boat:1,bkk_hotel_pool:1},H),h_n3:at('n',{bkk_hotel1:1,bkk_hotel_boat:1,bkk_hotel_pool:1},H),"
          "p_d1:at('d',{bkk_street1:1},P),p_n1:at('n',{bkk_street1:1},P),m_m:at('m',{},M),m_n:at('n',{},M),g_d1:at('d',{bkk_x_gan_counter:1},G),g_n1:at('n',{bkk_x_gan_counter:1},G)}))")
    r = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    chk('7 (node で実行) お寺めぐりは朝=ワット・ポー・昼の3回目=大理石寺院・夕方=チョム・アルン・夜=川べり。ホテルはチェックイン→夜の2回目はチェックインのまま(シャトルとプールは朝昼夕)・(朝)シャトル→チェックアウト。船着き場の2回目は昼=ワット・アルン・夜=今までの場面。マッサージは朝=足・夜=タイ式。ガネーシャは夜に乗り継ぎを出さない',
        r == {'w_m0': 'bkk_x_pho', 'w_d2': 'bkk_x_marble', 'w_e0': 'bkk_x_chom_sunset', 'w_n0': 'bkk_x_river_night', 'h_0': 'bkk_hotel1', 'h_n1': 'bkk_hotel1',
              'h_m1': 'bkk_hotel_boat', 'h_m3': 'bkk_hotel_checkout', 'h_n3': 'bkk_hotel1', 'p_d1': 'bkk_pier_arun', 'p_n1': 'bkk_street1', 'm_m': 'bkk_x_massage_day', 'm_n': 'bkk_x_massage_night',
              'g_d1': 'bkk_x_gan_change', 'g_n1': 'bkk_x_gan_counter'}, r)

# ---- 8 地図 ----
sp = onemap_data.SPOTS['bangkok']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
chk('8 寄り道5か所(13場面)は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWP))
chk('8 寄り道の親は必須の場所', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWP))
chk('8 寄り道の親: 出発ロビーの像=空港の出発の丸 / Grabの車=バンコクの街の丸(2026-12-20 キング「バンコク市内はGrabで小回り」。空港の乗り場ではない)', byid['kgrab']['branch'] in ('kpier', 'kcafe') and byid['kdep']['branch'] in ('kdtax', 'kdcheck', 'kdgate'))
chk('8 PAGES に opt がある', 'opt' in onemap_data.PAGES['bangkok'][0][1])
old = {'kimm1': (84, 43.5), 'kimm2': (84, 49.5), 'ktaxi': (84, 55.5), 'kpier': (40, 22), 'kcafe': (31, 31.5), 'khotel': (64, 72), 'kdtax': (84, 19.5), 'kdcheck': (84, 25.5), 'kdgate': (84, 31.5),
       'bkkschool': (30.0, 44.5), 'bkkapt1': (70, 61.5)}   # 2026-12-21 キングの依頼(札の密集・ホテルはパタヤ側)で置き直した位置
chk('8 必須の丸の位置は 2026-12-21 に置き直した位置のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()), [(k, byid[k]['x'], byid[k]['y']) for k in old if (byid[k]['x'], byid[k]['y']) != old[k]])
xs = [s['x'] for s in sp] + [q[0] for q in onemap_data.EXT.get('bangkok', [])]; ys = [s['y'] for s in sp] + [q[1] for q in onemap_data.EXT.get('bangkok', [])]   # 2026-12-20: 丸をなくした出発前の出来事も、地図の枠(EXT)に入る
chk('8 丸の範囲は x 30〜84・y 18〜88(2026-12-21 の置き直し。縦持ちの画面では地図は縮まない)', (min(xs), max(xs), min(ys), max(ys)) == (30, 84, 18, 88), (min(xs), max(xs), min(ys), max(ys)))
chk('8 寄り道の座標はすべて「推定」と注記', all(byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWP))
near = [(a, c) for a in NEWP for c in order if a != c and math.hypot((byid[a]['x'] - byid[c]['x']) * 9.2, (byid[a]['y'] - byid[c]['y']) * 16.1) < 75]
chk('8 寄り道の丸はほかの丸から離す(地図の絵の上で75px以上)', not near, near)
from PIL import Image
im = Image.open(os.path.join(ROOT, 'tour/assets/art/bangkok-map-bg-v1.png')).convert('RGB'); W, H = im.size
def wet(k):
    x, y = byid[k]['x'], byid[k]['y']
    return any(b_ > r_ + 15 and b_ > g_ for r_, g_, b_ in [im.getpixel((min(W - 1, int((x + dx) * W / 100)), min(H - 1, int((y + dy) * H / 100)))) for dx in (-2, 0, 2) for dy in (-1.5, 0, 1.5)])
chk('8 寄り道の丸を川の上に置かない(地図の絵の色で確かめる)', not [k for k in NEWP if wet(k)], [k for k in NEWP if wet(k)])
chk('8 寄り道の丸は空港の寄り道(bkkapt1。出発前の出来事 bkkapt2 は2026-12-20に搭乗口の▶へ統合して丸なし)のあとに足す', all(order.index(k) > order.index('bkkapt1') for k in NEWP) and 'bkkapt2' not in order)
chk('8 チョム・アルンは寺めぐりの締め(ワット・ポー→王宮→大理石寺院→チョム・アルン→夜の川べり。seq=1)', re.search(r"place\('kwat'.*\['bkk_x_pho', 'bkk_x_palace', 'bkk_x_marble', 'bkk_x_chom_sunset', 'bkk_x_river_night'\], seq=1\)", b) is not None)
chk('8 出発の寄り道の締めは鬼の像(像→鬼。seq=1)', re.search(r"place\('kdep'.*\['bkk_x_dep_ocean', 'bkk_x_dep_farewell'\], seq=1\)", b) is not None)
# 新しい道が別の丸の下を通らない・新しい丸が前からの道の下に来ない(test_morning1214 の (B) と同じ式・6つの画面サイズ。前からある重なりは増量前と同じ数のまま)
msrc = rd('tour-src/tests/test_morning1214.py'); ns = {'math': math, 'O': onemap_data, 'IW': 920, 'IH': 1610, 'R': 15}
exec(msrc[msrc.index('def view_k'):msrc.index('for city, ids in MOVED.items()')], ns)
def unders(sp):
    order = [s['id'] for s in sp]; pos = {s['id']: (s['x'] * 920 / 100, s['y'] * 1610 / 100) for s in sp}; segs = []
    for j in range(1, len(sp)):
        b_ = sp[j]; bp = -1
        for nm in b_.get('branch', '').split('|'):
            if nm and nm in order and order.index(nm) < j: bp = order.index(nm); break
        a_ = sp[bp] if bp >= 0 else sp[j - 1]; rd_ = '' if bp >= 0 else a_.get('ride', '')
        segs.append((order.index(a_['id']), j, ns['curve'](ns['seg_pts'](pos[a_['id']], pos[b_['id']], j - 1, rd_, b_.get('via') if bp >= 0 else a_.get('via')))))
    out = set()
    for (w, h) in [(320, 538), (350, 742), (390, 700), (430, 800), (768, 900), (1280, 720)]:
        r_ = 15 * ns['view_k'](list(pos.values()), w, h, 'bangkok')
        for ia, ib, P in segs:
            for q, sid in enumerate(order):
                if q in (ia, ib): continue
                if min(math.hypot(x - pos[sid][0], y - pos[sid][1]) for x, y in P) < r_: out.add('%s-%s/%s %dx%d' % (order[ia], order[ib], sid, w, h))
    return out
newu = unders(sp) - unders([s for s in sp if s['id'] not in NEWP])
chk('8 寄り道を足しても、道が丸の下を通る所は増えない(6つの画面サイズ)', not newu, sorted(newu)[:4])
chk('8 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'bangkok', dict(ORDER_GROUPS[OM_CODE['bangkok']], opt=BKXOPT))" in b and 'opt:{p:PLACES_KXOPT' in b)
amb = rd('tour-src/amb236_data.py')
chk('8 寄り道の場所に環境音がある', all("'%s':" % p in amb for p in NEWP))

# ---- 9 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in NEW))
chk('9 新しい話者は19人(1場面に1人)', len(spk) == 19, len(spk))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'bkk:%s':" % s in sg)]
chk('9 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
import speaker_gender as SG
gm = [s for s in spk if SG.SPRITE_GENDER[SG.SPEAKER_ART['bkk:' + s]][0] != SG.SPEAKER_CODE['bkk:' + s][0]]
chk('9 借りている絵の性別と、声の性別が合っている', not gm, gm)
pv = dict((k, float(v)) for k, v in re.findall(r'SP\.(b_\w+)=\{pitch:([\d.]+)', b[b.index('SPBK = r"""'):b.index('BGBK = r"""')]))
newv = [pv.get(s) for s in spk]; oldv = [v for k, v in pv.items() if k not in spk]
chk('9 新しい話者19人のピッチは、たがいにも今までのバンコクの話者とも別の値', None not in newv and len(set(newv)) == len(newv) and not set(newv) & set(oldv), [(s, pv.get(s)) for s in spk])
import voice_data
chk('9 新しい話者は声をいちばん最後に決める(VOL_LAST・VOL_BATCHES の3組め。前の増量の話者の声も動かさない)',
    set('bkk:' + s for s in spk) <= set(voice_data.VOL_LAST) and set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE)
    and len(voice_data.VOL_BATCHES) >= 3 and set('bkk:' + s for s in spk) == set(voice_data.VOL_BATCHES[2]) and all(k.startswith('sin:') for k in voice_data.VOL_BATCHES[1]))
az = json.loads(re.search(r'AZV_MAP=(\{.*?\});', html7).group(1))['sp']
nonen = [(k, v) for k, v in az.items() if k.startswith('bkk:') and k.split(':')[-1] in spk and not str(v).startswith('en-')]
chk('9 新しい話者19人の声はすべて英語の声(en-)', len([k for k in az if k.startswith('bkk:') and k.split(':')[-1] in spk]) == 19 and not nonen, nonen[:3])
card = rd('tour-src/cardlabel_data.py')
chk('9 cards=1 の番はすべて cardlabel_data にある(番の番号も一致)', all(re.search(r'^%s:%d ' % (i, [k for k, p in enumerate(D[i]['pairs']) if p.get('opts')][0]), card, re.M) for i in NEW))
sid = b[b.index("_BID = {"):]; sid = sid[:sid.index('}')]
amap = dict(re.findall(r"'(\w+)': '(\w+)'", sid))
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art')); import gen_bkkpty_art1221 as _BP
amap.update({e[2]: e[0] for e in _BP.E if e[0] != 'ptygrab'})   # 2026-12-21 バンコク・パタヤの完成背景26枚: 場面→絵は gen_bkkpty_art1221.py の表から(build.py も同じ表を読む)
chk('9 19場面すべてに背景の割り当て(_BID)がある', all(i in amap for i in NEW), [i for i in NEW if i not in amap])
bad = []
for i in NEW:
    aid = amap.get(i, '')
    line = [l for l in art.split('\n') if l.startswith('ART.%s=' % aid)]
    if aid == 'ptroom': continue   # 2026-12-21 キング「客室にスタッフを置かない」: キッチン付きの客室の絵には係の人を描かない(声と字幕だけ)
    if not line or not re.search(r"\b%s:(\{n:|')" % D[i]['sp'], line[0]): bad.append((i, aid, D[i]['sp']))
chk('9 話し相手の絵は、その場面の背景の npcS に登録されている', not bad, bad)
chk('9 キングとルルは後ろ姿(hall-*-back)', all(re.search(r"lulu:\{n:'(?:hall|tk)-lulu-back'.*king:\{n:'(?:hall|tk)-king-back'", [l for l in art.split('\n') if l.startswith('ART.%s=' % amap[i])][0]) for i in NEW))
# キング(2026-12-19)「話し相手はキングたちの斜め後ろ姿を基本に」: 専用の絵が届くまで、借りる絵は後ろ姿の汎用の絵
chk('9 2026-12-21 専用の絵が届いた17人は素材パックの正面の絵(n1221h…。キング「話し相手は正面のまま」)・まだ絵の無い2人(ホテルの係・プールの係)は後ろ姿の絵を借りる', sorted(s for s in spk if re.search(r'-back$', SG.SPEAKER_ART['bkk:' + s])) == ['b_boat', 'b_pool'] and all(SG.SPEAKER_ART['bkk:' + s].startswith('n1221h') for s in spk if s not in ('b_boat', 'b_pool')), [(s, SG.SPEAKER_ART['bkk:' + s]) for s in spk])
nh = re.search(r"var ARTNHEAD=\{(.*?)\};", art).group(1)
chk('9 借りる後ろ姿の絵は頭の大きさ(ARTNHEAD)を登録している(前向きの絵と同じ大きさで出る)', all("'%s':" % SG.SPEAKER_ART['bkk:' + s] in nh for s in spk if SG.SPEAKER_ART['bkk:' + s].endswith('-back')), [SG.SPEAKER_ART['bkk:' + s] for s in spk if SG.SPEAKER_ART['bkk:' + s].endswith('-back') and "'%s':" % SG.SPEAKER_ART['bkk:' + s] not in nh])
chk('9 借りる絵のファイルがある', all(os.path.exists(os.path.join(ROOT, 'tour/assets/art/npc', SG.SPEAKER_ART['bkk:' + s] + '.png')) for s in spk), [s for s in spk if not os.path.exists(os.path.join(ROOT, 'tour/assets/art/npc', SG.SPEAKER_ART['bkk:' + s] + '.png'))])
chk('9 バンコクのページに19場面と寄り道の地図が入っている', all('"%s"' % i in html7 for i in NEW) and 'PLACES_KXOPT' in html7)

# ---- 10 ほかの都市の登録数 ----
cnt = {}; arts = {}; codes = {}
for k, v in SG.SPEAKER_ART.items():
    c = k.split(':')[0]; cnt[c] = cnt.get(c, 0) + 1; arts.setdefault(c, set()).add(v)
for k in SG.SPEAKER_CODE:
    c = k.split(':')[0]; codes[c] = codes.get(c, 0) + 1
# 増量の直前(main df155d0)の数: (話者, 絵の種類, 声の性別の登録)
# 2026-12-22: 羽田の保安検査・出国審査は専用の絵が届き(e4d6162d)、性別は絵の登録(SPRITE_GENDER)から決まるので SPEAKER_CODE は 7→5。下で2人の性別が残っていることを確かめる
BEFORE = {'ath': (30, 25, 22), 'doh': (29, 20, 23), 'fra': (31, 31, 21), 'hnd': (6, 3, 5), 'hnl': (28, 19, 19), 'lis': (30, 30, 21), 'lon': (29, 29, 20),
          'nbo': (26, 26, 10), 'nyc': (30, 30, 21), 'rom': (32, 28, 26), 'rvn': (29, 27, 24), 'sin': (30, 16, 20), 'syd': (30, 30, 20), 'zur': (30, 30, 20)}
assert all(SG.SPRITE_GENDER.get(SG.SPEAKER_ART.get(k)) for k in ('hnd:sec_n1', 'hnd:officer')), '羽田の2人の性別が無い'
less = dict((c, (n, (cnt.get(c, 0), len(arts.get(c, ())), codes.get(c, 0)))) for c, n in BEFORE.items() if cnt.get(c, 0) < n[0] or len(arts.get(c, ())) < n[1] or codes.get(c, 0) < n[2])
chk('10 ほかの都市の話者・絵・声の性別の登録数は増量前と同じか多い(減らさない)', not less, less)
chk('10 バンコクの登録は 話者11→30・絵11→16・声の性別1→20(2026-12-20 パタヤの寄り道の7人と空港のバスの係1人を足して 38・16・28 → 2026-12-21 素材パックの専用の絵で 絵37)', (cnt.get('bkk'), len(arts.get('bkk', ())), codes.get('bkk')) == (38, 37, 28), (cnt.get('bkk'), len(arts.get('bkk', ())), codes.get('bkk')))
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
