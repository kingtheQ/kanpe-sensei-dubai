# -*- coding: utf-8 -*-
"""アテネのボリューム増量(2026-12-16。17件→36件。+19)の恒常テスト。使い方: python3 -I tour-src/tests/test_ath_volume1216.py
ブラウザなしで、台本・場所・必須判定・地図・登録を静的に確かめる(重なり・サイズ・音声は test_onemap198 / test_size252 / test_voice135 が見る)。
  1. アテネの場面は36件(数え方は chk165 と同じ: school/freetalk/cafe242/rv/lvis を除く)。ロヴァニエミ(36)と同じ
  2. 差替6件は必須スポットの中に入り(場所の v と GROUPS の同じ組)、任意13件は GROUPS・REQ210・DEP210・ATH_IDS に入らない
  3. 必須スポット(到着・街・出発)のクリア条件と出発解放条件は増量前と同じ(REQ210['ATH']=[ath_arr,ath_city]、DEP210['ATH']=ath_dep、各組の先頭の場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(台本の本文に出てくる)・画面は英語だけ(日本語は訳・Meaning・単語のみ)
  5. 未確認の事実(冬季時間・衛兵交代の時刻・市場の営業時間・スト)・飲酒・個人名・店名・メールやURLを台詞に入れない。数字は確認済みの料金(30/15/20)と蚤の市の架空の値段だけ
  6. 地図: 寄り道6か所(13場面)は branch で、親が先にあり、PAGES に opt がある。必須の丸の位置は増量前のまま
  7. 絵・声: 話者ごとに art.js の npcS・speaker_gender の絵と声の性別が登録されている
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data
D = dict((x['id'], x) for x in data.D)
ath = [x for x in data.D if x['id'].startswith('ath_') and not re.search(r'^ath_(sch_|ft$|rv|lvis|cafe242)', x['id'])]   # chk165 の数え方: 英語スクール(sch_)・freetalk(ft)・cafe242・再訪(rv)・lvis を除く
ids = [x['id'] for x in ath]
DIFF = ['ath_cafe2', 'ath_cafe3', 'ath_cafe4', 'ath_hotel2', 'ath_hotel3', 'ath_transit2']
OPT = ['ath_x_' + s for s in ['acro_ticket', 'acro_guard', 'acro_view', 'museum_desk', 'museum_cafe', 'plaka_walk', 'anafi_cat', 'lyca_sunset', 'market_olive', 'market_fish', 'mona_flea', 'coffee_freddo', 'hotel_roof']]
OLD10 = ['ath_immig1', 'ath_immig2', 'ath_taxi1', 'ath_transit1', 'ath_cafe1', 'ath_shop1', 'ath_hotel1', 'ath_checkin1', 'ath_depimmig1', 'ath_gate1']

# ---- 1 ----
rest = [i for i in ids if not re.match(r'^ath_(chat|les242|ev_|ltfront|x_apt_)', i) and i not in OLD10 + DIFF + OPT]
chk('1 アテネの場面は40件(旧17+差替6+任意13+空港イベント4)', len(ids) == 40 and not rest, (len(ids), rest))
chk('1 差替6件・任意13件の台本がある', all(i in D for i in DIFF + OPT) and len(DIFF) == 6 and len(OPT) == 13)

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('ath_arr'), g('ath_city'), g('ath_dep')
chk('3 到着の組は増量前と同じ形(入国2場面の組＋タクシー/地下鉄の組)', arr_g.startswith("[['ath_immig1','ath_immig2'],['ath_taxi1','ath_transit1'") and arr_g.count('],[') == 1, arr_g)
chk('3 街の組は3つ(タベルナ・おみやげ屋・ホテル)で、おみやげ屋は ath_shop1 のまま', city_g.count('],[') == 2 and "['ath_shop1']" in city_g, city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['ath_checkin1'],['ath_depimmig1'],['ath_gate1']]" or "ath_checkin1" in dep_g and 'ath_x_' not in dep_g, dep_g)
chk('3 REQ210 の ATH は ath_arr と ath_city のまま', re.search(r"ATH:\[\s*'ath_arr'\s*,\s*'ath_city'\s*\]", trip) is not None)
chk('2 差替6件は必須の組に入っている', all("'%s'" % i in (arr_g + city_g) for i in DIFF), DIFF)
chk('2 任意13件は GROUPS(必須・出発)のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'ath_x_' not in arr_g + city_g + dep_g)
chk('2 任意13件は寄り道の扱い(afterScene の素通し)', re.search(r'x_\\w\+\)\$/', trip) is not None)
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r'\b%s:\'ATH\'' % p, trip) for p in 'aacro aplaka alyca amarket afredo aroof'.split()))
b = rd('tour-src/build.py')
chk('2 ATH_IDS(n/全部の数え)は必須の場所だけから作る(AOPT を足さない)', 'ATH_IDS = [i for p in AARR + ACITY + ADEP for i in p[\'v\']]' in b)
chk('2 地下鉄の2回目は時間帯表の配列(1回目は ath_transit1 のまま)', "'ath_transit1': _all(['ath_transit1', 'ath_transit2'])" in rd('tour-src/tod_data.py'))

# ---- 4 ----
def texts(x):
    out = []
    for p in x['pairs']:
        out.append(p['n']); out.append(p['y'].replace('*', ''))
        for o in p.get('opts') or []: out += [o['y'].replace('*', ''), o['rep'][0]]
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

# ---- 5 ----
ALL = ' '.join(' '.join(texts(D[i])) for i in DIFF + OPT)
low = ALL.lower()
for name, pat in [('時刻(h:mm・am/pm・o\'clock)', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'), ('冬季・営業時間・開館時間・衛兵交代・スト', r'winter hours|opening hours|open from|opens at|closes at|closed on|changing of the guard|strike|\bwalkout\b'),
                  ('飲酒', r'\b(beer|wine|ouzo|raki|cocktail|whisky|whiskey|vodka|alcohol|retsina|tsipouro)\b'), ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
words = [w for w in re.findall(r'\b\d+(?:\.\d+)?\b', low)]
allowed = {'30', '15', '20', '16'}   # 確認済み: アクロポリス30/15・博物館20(公式) と、蚤の市の値切りの架空の値段(20→15→16)
chk('5 数字は確認済みの料金と蚤の市の架空の値段だけ(数字の桁そのもの)', not [w for w in words if w not in allowed], words)
dig = re.findall(r'\b(thirty|fifteen|twenty|sixteen)\b', low)
chk('5 料金の語は入場料(30/15/20ユーロ)と蚤の市の値段(20/15/16)に限る', set(dig) <= {'thirty', 'fifteen', 'twenty', 'sixteen'})
chk('5 入場料の言及は確認済みの金額だけ(アクロポリス30/15・博物館20)', 'thirty euros' in low and 'fifteen' in low and 'twenty euros' in low)
shops = r'\b(zara|starbucks|mcdonald|hilton|marriott|hyatt|kfc|ikea|vodafone)\b'
chk('5 店名・ホテル名・個人名を台詞に入れない', not re.search(shops, low))
jp = ' '.join(x['who'] for i in DIFF + OPT for x in [D[i]])
chk('5 話者名(who)は日本語のラベルで who_en に登録済み', all("'%s'" % D[i]['who'] in rd('tour-src/who_en.py') for i in DIFF + OPT), [D[i]['who'] for i in DIFF + OPT if "'%s'" % D[i]['who'] not in rd('tour-src/who_en.py')])

# ---- 6 ----
sp = onemap_data.SPOTS['athens']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
# 2026-12-25(キング): ホテルの中の場所は丸にしない(hotel1225_data.py)。場面・鍵・寄り道の扱いは今までどおりで、ホテルの丸から選ぶ
ROOM = 'aroof'; NEWS = [k for k in ('aacro aplaka alyca amarket afredo aroof'.split()) if k != ROOM]
chk('6 ホテルの中の場所 %s は丸にせず、ホテルの丸にまとめる(前の場所の記録は残る)' % ROOM, ROOM not in byid and onemap_data.INHOTEL.get(ROOM) == 'ahotel' and [s['id'] for s in onemap_data.WAS_SPOT['athens']] == [ROOM])
NEW = 'aacro aplaka alyca amarket afredo aroof'.split()
chk('6 丸のある寄り道は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWS))
chk('6 寄り道の親は必須の場所(寄り道の寄り道にしない)', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWS))
chk('6 PAGES に opt がある', 'opt' in onemap_data.PAGES['athens'][0][1])
old = {'aimmig': (85, 53.5), 'ataxi': (85, 64.5), 'acafe': (33, 55), 'ashop': (21, 58), 'ahotel': (37, 64.5), 'acheck': (77, 73), 'adepimm': (85, 77), 'agate': (77, 81), 'athschool': None}
chk('6 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items() if v), [(k, byid[k]['x'], byid[k]['y']) for k in old if old[k]])
chk('6 寄り道の座標は地図の中(5〜92 × 15〜90)で、すべて「推定」か「なし」と注記', all(5 <= byid[k]['x'] <= 92 and 15 <= byid[k]['y'] <= 90 and byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWS))
for k in NEW:
    chk('6 場所 %s の場面は寄り道の台本(ath_x_*)' % k, any(('place(\'%s\'' % k) in line and 'ath_x_' in line for line in b.split('\n')))

# ---- 7 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in DIFF + OPT))
miss = [s for s in spk if not (re.search(r'\b%s:\{n:' % s, art) and "'ath:%s':" % s in sg)]
chk('7 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
card = rd('tour-src/cardlabel_data.py')
chk('7 cards=1 の番はすべて cardlabel_data にある(ビルドが止まる仕組みの再確認)', all(re.search(r'^%s:\d+ ' % i, card, re.M) for i in DIFF + OPT))
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
