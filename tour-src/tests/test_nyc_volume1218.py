# -*- coding: utf-8 -*-
"""ニューヨークのボリューム増量(2026-12-18。17件→36件。+19。空港イベント4件を入れると40件で他の都市と同じ)の恒常テスト。使い方: python3 -I tour-src/tests/test_nyc_volume1218.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声・時間帯を静的に確かめる(ロンドン・リスボンの test_*_volume1217 と同じやり方)。
  1. ニューヨークの場面は36件(chk165 の数え方から空港イベントの nyc_x_apt_* 4件を除く)
  2. 差替6件は必須スポットの中に入り、任意13件は GROUPS・REQ210・DEP210・NYC_IDS に入らない
  3. 必須スポットのクリア条件と出発解放条件は増量前と同じ(各組の先頭は今までの場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 数字・値段・時刻・営業時間・店名を台詞に入れない。確認済みの形だけ
  6. キングの体験(アラジンの抽選・ゴスペル・図書館のライオン・ホテル・エジソン・自由の女神は選べる・対岸の夜景)。お酒を頼まない。ルルは英語だけ
  7. 時間帯: 挨拶が時刻で入れかわる場面に「おやすみ」「今夜」が出ない。朝食は朝だけ、夜景は夕方と夜だけ、橋を歩くのは朝・昼・夕だけ選ばれる
  8. 地図: 寄り道9か所(13場面)は branch で親が先。必須の丸の位置は増量前のまま。川・海(地図の青)の上に置かない。ほかの丸から離す。自由の女神は▶で選ぶ
  9. 絵・声: 話者ごとに art.js の npcS・speaker_gender に登録。新しい話者は声をいちばん最後に決める(VOL_LAST)。背景の割り当て(_NID)
"""
import os, re, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data, nyc_vol_data, tod_data
D = dict((x['id'], x) for x in data.D)
SKIP = r'^nyc_(sch_|ft$|rv|lvis|cafe242)'
nyc = [x for x in data.D if x['id'].startswith('nyc_') and not re.search(SKIP + '|^nyc_x_apt_', x['id'])]
ids = [x['id'] for x in nyc]
DIFF = ['nyc_taxi_ride', 'nyc_bagel', 'nyc_pizza', 'nyc_hotel_edison', 'nyc_hotel_breakfast', 'nyc_hotel_checkout']
OPT = ['nyc_x_' + s for s in ['aladdin_lottery', 'aladdin_win', 'gospel', 'library_lions', 'library_pooh', 'liberty_ferry', 'liberty_island',
                              'brooklyn_bridge', 'night_skyline', 'central_park', 'whisper', 'arr_welcome', 'dep_group']]
NEW = DIFF + OPT
OLD = ['nyc_immig1', 'nyc_bag1', 'nyc_customs1', 'nyc_taxi1', 'nyc_cafe1', 'nyc_shop1', 'nyc_hotel1', 'nyc_dep_board1', 'nyc_dep_ticket1', 'nyc_dep_gate1']

# ---- 1 ----
rest = [i for i in ids if i not in OLD + NEW]
chk('1 ニューヨークの場面は36件(増量前17+差替6+任意13。空港イベント4件は別)', len(ids) == 36 and len(rest) == 7 and len(OLD) == 10, (len(ids), rest))
chk('1 差替6件・任意13件の台本がある', all(i in D for i in NEW) and len(DIFF) == 6 and len(OPT) == 13)
n40 = len([1 for x in data.D if x['id'].startswith('nyc_') and not re.search(SKIP, x['id'])])
chk('1 chk165 の数え(空港イベント込み)は40件で、アテネ・ローマ・チューリッヒ・フランクフルト・ロンドン・リスボンと同じ', n40 == 40, n40)

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('nyc_arr'), g('nyc_city'), g('nyc_dep')
chk('3 到着の組は増量前と同じ4つで、先頭は今までの場面', arr_g == "[['nyc_immig1'],['nyc_bag1'],['nyc_customs1'],['nyc_taxi1','nyc_taxi_ride']]", arr_g)
chk('3 街の組は3つで、先頭は今までの場面', city_g == "[['nyc_cafe1','nyc_bagel','nyc_pizza'],['nyc_shop1'],['nyc_hotel1','nyc_hotel_edison','nyc_hotel_breakfast','nyc_hotel_checkout']]", city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['nyc_dep_board1'],['nyc_dep_ticket1'],['nyc_dep_gate1']]", dep_g)
chk('3 REQ210 の JFK は nyc_arr と nyc_city のまま', re.search(r"JFK:\[\s*'nyc_arr'\s*,\s*'nyc_city'\s*\]", trip) is not None)
chk('3 DEP210 の JFK は nyc_dep のまま', re.search(r"JFK:'nyc_dep'", trip) is not None)
chk('2 差替6件は必須の組に入っている', all("'%s'" % i in (arr_g + city_g) for i in DIFF))
chk('2 任意13件は GROUPS のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'nyc_x_' not in arr_g + city_g + dep_g)
NEWP = 'nybway nygospel nylib nyliberty nybridge nypark nygct nyarrinfo nydepgrp'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r"\b%s:'JFK'" % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 NYC_IDS は必須の場所だけから作る(NYXOPT を足さない)', re.search(r"NYC_IDS = \[i for p in NYARR \+ NYCITY \+ NYDEP for i in p\['v'\]\]", b) is not None)
for p, first, lst in [('nytaxi', 'nyc_taxi1', ['nyc_taxi_ride']), ('nycafe', 'nyc_cafe1', ['nyc_bagel', 'nyc_pizza']),
                      ('nyhotel', 'nyc_hotel1', ['nyc_hotel_edison', 'nyc_hotel_breakfast', 'nyc_hotel_checkout'])]:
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

# ---- 5 ----
ALL = ' '.join(' '.join(texts(D[i])) for i in NEW)
low = ALL.lower()
for name, pat in [('時刻(h:mm・am/pm・o\'clock)', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'),
                  ('値段の金額(dollar・cent・$)', r'\bdollars?\b|\bbucks?\b|\bcents?\b|£|\$|€'),
                  ('営業時間・開館時間', r'opening hours|open from|opens at|closes at|closed on|open until|open till'),
                  ('店名・ほかのホテル名', r'\b(starbucks|mcdonald|katz|zabar|joe\'s pizza|oyster bar|hilton|marriott|hyatt|four seasons|ritz|plaza hotel|tkts)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない', not nums, nums[:5])
T = lambda i: ' '.join(texts(D[i])).lower()
chk('5 タクシー: 定額・通行料とチップは別・レシート(金額なし)', all(w in T('nyc_taxi_ride') for w in ['flat fare', 'tolls and tip are extra', 'receipt']))
chk('5 アラジンの抽選: オンライン・前の日・メール・2枚まで(値段を言わない)', all(w in T('nyc_x_aladdin_lottery') for w in ['online', 'the day before', 'email', 'two tickets']) and 'aladdin' in T('nyc_x_aladdin_lottery'))
chk('5 当選の受け取り: 写真つきの身分証の本物(写真・コピーは不可)・席は窓口が決める', all(w in T('nyc_x_aladdin_win') for w in ['photo id', 'no photos and no copies', 'we choose the seats']))
chk('5 ホテル・エジソン: 千九百三十一年・エジソンが明かりをつけた・アールデコ・劇場街', all(w in T('nyc_hotel_edison') for w in ['hotel edison', 'nineteen thirty-one', 'turned on the lights', 'art deco', 'theater district']))
chk('5 図書館のライオン: Patience と Fortitude・市長が名づけた・百年以上', all(w in T('nyc_x_library_lions') for w in ['patience', 'fortitude', 'mayor', 'more than one hundred years']))
chk('5 プーさん: 本物・仲間4人・四十年近く・閲覧室は静かに勉強する部屋', all(w in T('nyc_x_library_pooh') for w in ['winnie-the-pooh', 'eeyore', 'piglet', 'kanga', 'tigger', 'almost forty years', 'quiet study']))
chk('5 フェリー: 無料・女神の島には止まらない', all(w in T('nyc_x_liberty_ferry') for w in ['free', 'does not stop at the statue', 'sails past']))
chk('5 上陸: 保安検査・台座と冠は特別な券を早めに予約・券で島と博物館', all(w in T('nyc_x_liberty_island') for w in ['security check', 'pedestal', 'crown', 'reserve', 'the island and the museum']))
chk('5 ゴスペル: 礼拝でありショーではない・写真と動画なし', all(w in T('nyc_x_gospel') for w in ['church service, not a show', 'no photos and no videos']))
chk('5 ささやきの回廊: 角でささやくと反対の角で聞こえる', all(w in T('nyc_x_whisper') for w in ['whispering gallery', 'opposite corner']))
chk('5 空港の案内所: ターミナルの中の声かけは相手にしない・公式のタクシー乗り場', all(w in T('nyc_x_arr_welcome') for w in ['welcome center', 'ignore', 'official taxi stand']))
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は who_en に登録済み', all("'%s':" % D[i]['who'] in who for i in NEW), [D[i]['who'] for i in NEW if "'%s':" % D[i]['who'] not in who])

# ---- 6 ----
chk('6 キングの体験: アラジンの抽選(2場面)', 'lottery' in T('nyc_x_aladdin_lottery') and 'won the lottery' in T('nyc_x_aladdin_win'))
chk('6 キングの体験: ゴスペル', 'gospel choir' in T('nyc_x_gospel'))
chk('6 キングの体験: 図書館のライオン像', 'lions' in T('nyc_x_library_lions'))
chk('6 キングの体験: ホテル・エジソン', 'hotel edison' in T('nyc_hotel_edison') and 'ホテル・エジソン' in D['nyc_hotel_edison']['intro'])
chk('6 キングの体験: 対岸からの夜景', 'night view from this side' in T('nyc_x_night_skyline') and 'across the river' in T('nyc_x_night_skyline'))
lib = [l for l in b.split('\n') if l.lstrip().startswith("place('nyliberty'")]
blk = b[b.index("place('nyliberty'"):b.index("place('nybridge'")]
chk('6 キングの体験: 自由の女神は▶で選べる(船で近くを通る／島に上陸)', 'hub=True' in blk and 'hubMap=1' in blk and "['Sail past the statue', 'nyc_x_liberty_ferry']" in blk and "['Land on the island', 'nyc_x_liberty_island']" in blk
    and set(tod_data.HUB_TABLES['nyliberty']) == {'nyc_x_liberty_ferry', 'nyc_x_liberty_island'})
chk('6 空港の寄り道(到着の案内所・出発の搭乗口)', D['nyc_x_arr_welcome']['bg'] == 'nyarr' and D['nyc_x_dep_group']['bg'] == 'nygate' and 'board by groups' in T('nyc_x_dep_group'))
chk('6 定番と穴場(セントラルパーク・ブルックリン橋・ベーグル・ピザ・ささやきの回廊)', all(i in D for i in ['nyc_x_central_park', 'nyc_x_brooklyn_bridge', 'nyc_bagel', 'nyc_pizza', 'nyc_x_whisper']))
ALC = r'\b(beer|ale|lager|pint|wine|port|cider|gin|cocktail|whisky|whiskey|vodka|bourbon|champagne|martini)\b'
kl = ' '.join(' '.join(king(D[i])) for i in NEW).lower()
chk('6 キングはお酒を頼まない', not re.search(ALC, kl), re.findall(ALC, kl)[:3])
lulu = [p['n'] for i in NEW for p in D[i]['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu']
chk('6 ルルの台詞にもお酒がない', not re.search(ALC + r'|alcohol', ' '.join(lulu).lower()))
chk('6 ルルの台詞は英語だけ(日本語を話さない)', lulu and not any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t) for t in lulu), len(lulu))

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
bad = [x['id'] for x in data.D if x['id'].startswith('nyc_') and re.search(SWAP, ' '.join(flat(x['pairs'])).lower()) and re.search(TIMEW, full(x).lower())]
chk('7 ニューヨークの、挨拶が時刻で入れかわる場面に「おやすみ」「今夜」が出ない', not bad, bad)
chk('7 チェックイン(nyc_hotel1)は「夕方」「tonight」「Good night」なし', not re.search(r'tonight|good night|おやすみ|夕方|今夜', full(D['nyc_hotel1']).lower()))
chk('7 新しい場面は、時刻で入れかわる挨拶を使わない', not [i for i in NEW if re.search(SWAP, ' '.join(texts(D[i])).lower())])
TIMED = ['nyc_hotel_breakfast', 'nyc_x_night_skyline']
badt = [i for i in NEW if i not in TIMED and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|nice day|夜。|朝。|午後。|夜の|朝の', full(D[i]).lower())]
chk('7 朝食・夜景以外の新しい場面に「朝・夜」と決めつける言葉がない', not badt, badt)
chk('7 朝食は朝だけ、夜景は夕方と夜だけ、橋を歩くのは朝・昼・夕だけ選ばれる(TODONLY)', nyc_vol_data.TODONLY == {'nyc_hotel_breakfast': 'm', 'nyc_x_night_skyline': 'en', 'nyc_x_brooklyn_bridge': 'mde'})
html7 = rd('tour/newyork/index.html')
chk('7 ニューヨークのページの pickV が TODONLY で時間帯をしぼる', 'window.TODONLY=' in html7 and 'TODONLY[i];return !t||t.indexOf(s0)>=0' in html7)
chk('7 ニューヨークのページの pickV は seq=1 の場所で場面を上から順に出す', ' if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}' in html7.split('window.TODONLY=')[1][:700])
import json
_bk = re.search(r'window\.TODONLY=(\{.*?\});', rd('tour/bangkok/index.html'))
chk('7 バンコクのページの TODONLY はバンコクの場面だけ(ニューヨークの場面を入れない。バンコクは 2026-12-19 の増量で TODONLY が入った。それまでは TODONLY なし)', _bk is not None and all(k.startswith('bkk_') for k in json.loads(_bk.group(1))), _bk and _bk.group(1)[:80])
import shutil, subprocess, json
if shutil.which('node'):
    a7 = html7.index('window.TODONLY='); end = 'return pool[Math.floor(Math.random()*pool.length)]}'; b7 = html7.index(end, a7) + len(end)
    js = ("var window={};var save={seen:{}},lastId=null,slot='n';var TOD={now:function(){return slot}};" + html7[a7:b7].replace('TODONLY[i]', 'window.TODONLY[i]') +
          "var H={v:['nyc_hotel1','nyc_hotel_edison','nyc_hotel_breakfast','nyc_hotel_checkout'],seq:1},F={v:['nyc_x_brooklyn_bridge','nyc_x_night_skyline'],seq:1};"
          "function at(s,seen,pl){slot=s;save.seen=seen;return pickV(pl)}"
          "console.log(JSON.stringify({n0:at('n',{},H),d1:at('d',{nyc_hotel1:1},H),m2:at('m',{nyc_hotel1:1,nyc_hotel_edison:1},H),d2:at('d',{nyc_hotel1:1,nyc_hotel_edison:1},H),"
          "f_m:at('m',{},F),f_d1:at('d',{nyc_x_brooklyn_bridge:1},F),f_e1:at('e',{nyc_x_brooklyn_bridge:1},F),f_n0:at('n',{},F),f_e0:at('e',{},F)}))")
    r = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    chk('7 (node で実行) ホテルは チェックイン→ロビー→朝食(朝だけ)→チェックアウト。夜は橋を歩く場面を出さず夜景、朝・昼は夜景を出さない',
        r == {'n0': 'nyc_hotel1', 'd1': 'nyc_hotel_edison', 'm2': 'nyc_hotel_breakfast', 'd2': 'nyc_hotel_checkout',
              'f_m': 'nyc_x_brooklyn_bridge', 'f_d1': 'nyc_x_brooklyn_bridge', 'f_e1': 'nyc_x_night_skyline', 'f_n0': 'nyc_x_night_skyline', 'f_e0': 'nyc_x_brooklyn_bridge'}, r)

# ---- 8 地図 ----
sp = onemap_data.SPOTS['newyork']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
chk('8 寄り道9か所(13場面)は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWP))
chk('8 寄り道の親は必須の場所', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWP))
chk('8 PAGES に opt がある', 'opt' in onemap_data.PAGES['newyork'][0][1])
old = {'nyimmig': (66, 43), 'nybag': (75, 48), 'nycust': (66, 53), 'nytaxi': (75, 58), 'nycafe': (18.5, 38.5), 'nyshop': (14.5, 47), 'nyhotel': (29, 32),
       'nyboard': (67, 64.8), 'nyticket': (75, 72), 'nygate': (66.2, 75.5)}
chk('8 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()))
chk('8 寄り道の座標は地図の中で、すべて「推定」か「なし」と注記', all(5 <= byid[k]['x'] <= 92 and 10 <= byid[k]['y'] <= 90 and byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWP))
near = [(a, c) for a in NEWP for c in order if a != c and math.hypot(byid[a]['x'] - byid[c]['x'], byid[a]['y'] - byid[c]['y']) < 9]
chk('8 寄り道の丸はほかの丸から離す(地図の%で9以上。英語スクール・空港イベントの丸も含む)', not near, near)
from PIL import Image
im = Image.open(os.path.join(ROOT, 'tour/assets/art/newyork-map-bg-v1.png')).convert('RGB'); W, H = im.size
def wet(k):   # 丸の中心と周り(横±2%・縦±1.5%)の9点に、地図の川・海の青が1つでもあれば水の上
    x, y = byid[k]['x'], byid[k]['y']
    return any(b_ > r_ + 15 and b_ > g_ for r_, g_, b_ in [im.getpixel((min(W - 1, int((x + dx) * W / 100)), min(H - 1, int((y + dy) * H / 100)))) for dx in (-2, 0, 2) for dy in (-1.5, 0, 1.5)])
chk('8 寄り道の丸を川や海の上に置かない(地図の絵の色で確かめる)', not [k for k in NEWP if wet(k)], [k for k in NEWP if wet(k)])
for k in NEWP:
    chk('8 場所 %s の場面は寄り道の台本(nyc_x_*)' % k, any(("place('%s'" % k) in line and 'nyc_x_' in line for line in b.split('\n')))
chk('8 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'newyork', dict(ORDER_GROUPS[OM_CODE['newyork']], opt=NYXOPT, skate=NYSKATE))" in b and 'opt:{p:PLACES_NXOPT' in b)

# ---- 9 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in NEW))
chk('9 新しい話者は19人(1場面に1人)', len(spk) == 19, len(spk))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'nyc:%s':" % s in sg)]
chk('9 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
import speaker_gender as SG
gm = [s for s in spk if SG.SPRITE_GENDER[SG.SPEAKER_ART['nyc:' + s]][0] != SG.SPEAKER_CODE['nyc:' + s][0]]
chk('9 借りている絵の性別と、声の性別が合っている', not gm, gm)
spn = b[b.index('SPN = r"""') + 11:]; spn = spn[:spn.index('"""')]
pit = re.findall(r'SP\.(n_\w+)=\{pitch:([\d.]+)', spn)
pv = dict((k, float(v)) for k, v in pit); newv = [pv.get(s) for s in spk]; oldv = [v for k, v in pv.items() if k not in spk]
chk('9 新しい話者19人のピッチは、たがいにも今までの話者とも別の値(スケート場の n_skate=1.19 も別の値)', None not in newv and len(set(newv)) == len(newv) and not set(newv) & set(oldv) and pv.get('n_skate') not in newv, [(s, pv.get(s)) for s in spk])
import voice_data
chk('9 新しい話者は声をいちばん最後に決める(VOL_LAST)', set('nyc:' + s for s in spk) <= set(voice_data.VOL_LAST) and set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE))
card = rd('tour-src/cardlabel_data.py')
chk('9 cards=1 の番はすべて cardlabel_data にある(番の番号も一致)', all(re.search(r'^%s:%d ' % (i, [k for k, p in enumerate(D[i]['pairs']) if p.get('opts')][0]), card, re.M) for i in NEW))
nid = b[b.index("_NID = {"):]; nid = nid[:nid.index('}')]
amap = dict(re.findall(r"'(\w+)': '(\w+)'", nid))
chk('9 19場面すべてに背景の割り当て(_NID)がある', all(i in amap for i in NEW), [i for i in NEW if i not in amap])
bad = []
for i in NEW:
    aid = amap.get(i, '')
    line = [l for l in art.split('\n') if l.startswith('ART.%s=' % aid)]
    if not line or not re.search(r"\b%s:(\{n:|')" % D[i]['sp'], line[0]): bad.append((i, aid, D[i]['sp']))
chk('9 話し相手の絵は、その場面の背景の npcS に登録されている', not bad, bad)
chk('9 キングとルルは後ろ姿(hall-*-back)。話し相手はこちら向きの絵(-front)', all(re.search(r"lulu:\{n:'hall-lulu-back'.*king:\{n:'hall-king-back'", [l for l in art.split('\n') if l.startswith('ART.%s=' % amap[i])][0]) for i in NEW)
    and all(SG.SPEAKER_ART['nyc:' + s].startswith('n1218h') or SG.SPEAKER_ART['nyc:' + s].endswith(('-front', 'front-officer-blue', 'front-woman-blonde-coat', 'front-woman-blonde-suit', 'front-man-dashiki', 'front-man-suit-1')) for s in spk))   # 2026-12-18 完成素材 n1218h(こちら向き)に差し替えた
html = rd('tour/newyork/index.html')
chk('9 ニューヨークのページに19場面と寄り道の地図が入っている', all('"%s"' % i in html for i in NEW) and 'PLACES_NXOPT' in html)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
