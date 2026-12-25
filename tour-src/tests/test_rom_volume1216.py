# -*- coding: utf-8 -*-
"""ローマのボリューム増量(2026-12-16。17件→36件。+19)の恒常テスト。使い方: python3 -I tour-src/tests/test_rom_volume1216.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声を静的に確かめる(重なり・サイズは test_onemap198 / test_size252 が見る)。
  1. ローマの場面は36件(数え方は chk165 と同じ: school/freetalk/cafe242/rv/lvis を除く)。ロヴァニエミ・アテネ(36)と同じ
  2. 差替10件は必須スポットの中に入り(場所の v と GROUPS の同じ組)、任意9件は GROUPS・REQ210・DEP210・ROM_IDS に入らない
  3. 必須スポット(到着・街・出発)のクリア条件と出発解放条件は増量前と同じ(REQ210['FCO']=[rom_arr,rom_city]、DEP210['FCO']=rom_dep、各組の先頭の場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(台本の本文に出てくる)・英文に日本語なし
  5. 未確認の事実(トレヴィの泉・パンテオンの入場料、コロッセオの冬季時間、穴場の出典・地名)・飲酒・店名・メールやURLを台詞に入れない。数字は確認済みの「100分」(ATAC)だけ
  6. キングの実体験: パスタが主役(トラットリア3場面に pasta)、コロッセオは感動の山場にしない(客引きを断るだけ)、夕日・遺跡の影・歩ける街の場面がある、真実の口と地下の場面がある(地下は固有名詞なし)
  7. 地図: 寄り道7か所(9場面)は branch で、親が先にあり、PAGES に opt がある。必須の丸の位置は増量前のまま
  8. 絵・声: 話者ごとに art.js の npcS・speaker_gender の絵と声の性別が登録されている。新しい話者は声を最後に決める(VOL_LATE)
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
rom = [x for x in data.D if x['id'].startswith('rom_') and not re.search(r'^rom_(sch_|ft$|rv|lvis|cafe242)', x['id'])]   # chk165 の数え方
ids = [x['id'] for x in rom]
DIFF = ['rom_colo_guide', 'rom_trevi_gelato', 'rom_bar_standing', 'rom_bar_coperto', 'rom_trat_1', 'rom_trat_neighbor', 'rom_trat_bill', 'rom_hotel_breakfast', 'rom_hotel_checkout', 'rom_metro_validate']
OPT = ['rom_x_' + s for s in ['forum_view', 'evening_walk', 'trevi_coin', 'ev_lulu_coin', 'mouth_truth', 'underground', 'keyhole', 'market_testaccio', 'hotel_terrace']]
OLD10 = ['rom_bag1', 'rom_info1', 'rom_taxi1', 'rom_train1', 'rom_cafe1', 'rom_shop1', 'rom_hotel1', 'rom_dep_ticket1', 'rom_dep_platform1', 'rom_dep_train1']
NEXT8 = ['colo_queue', 'palatine_garden', 'pantheon_door', 'spanish_steps', 'vatican_line', 'airport_lounge', 'airport_gate', 'ev_pickpocket_warning']

# ---- 1 ----
rest = [i for i in ids if not re.match(r'^rom_(chat|les242|ev_merchant|ltfront|x_apt_)', i) and i not in OLD10 + DIFF + OPT]
chk('1 ローマの場面は40件(旧17+差替10+任意9+空港イベント4)', len(ids) == 40 and not rest, (len(ids), rest))
chk('1 差替10件・任意9件の台本がある', all(i in D for i in DIFF + OPT) and len(DIFF) == 10 and len(OPT) == 9)
chk('1 次回に回した8件は入っていない', not [i for i in ids if any(n in i for n in NEXT8)])

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('rom_arr'), g('rom_city'), g('rom_dep')
chk('3 到着の組は増量前と同じ3つ(荷物・案内・タクシー/空港電車)。先頭は今までの場面', arr_g.startswith("[['rom_bag1'],['rom_info1'],['rom_taxi1','rom_train1'") and arr_g.count('],[') == 2, arr_g)
chk('3 街の組は3つ(ジェラテリア・おみやげ屋・ホテル)で、先頭は今までの場面', city_g.count('],[') == 2 and city_g.startswith("[['rom_cafe1',") and "['rom_shop1'," in city_g and "['rom_hotel1'," in city_g, city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['rom_dep_ticket1'],['rom_dep_platform1'],['rom_dep_train1']]", dep_g)
chk('3 REQ210 の FCO は rom_arr と rom_city のまま', re.search(r"FCO:\[\s*'rom_arr'\s*,\s*'rom_city'\s*\]", trip) is not None)
chk('3 DEP210 の FCO は rom_dep のまま', re.search(r"FCO:'rom_dep'", trip) is not None)
chk('2 差替10件は必須の組に入っている', all("'%s'" % i in (arr_g + city_g) for i in DIFF), [i for i in DIFF if "'%s'" % i not in arr_g + city_g])
chk('2 任意9件は GROUPS(必須・出発)のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'rom_x_' not in arr_g + city_g + dep_g)
chk('2 任意9件は寄り道の扱い(afterScene の素通し)', re.search(r'x_\\w\+\)\$/', trip) is not None)
NEWP = 'mforum mmouth munder mtrevi mkey mmarket mterrace'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r'\b%s:\'FCO\'' % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 ROM_IDS(n/全部の数え)は必須の場所だけから作る(MOPT を足さない)', "ROM_IDS = [i for p in MARR + MCITY + MDEP for i in p['v']]" in b)
chk('2 空港電車の2回目は時間帯表の配列(1回目は rom_train1 のまま)', "'rom_train1': _all(['rom_train1', 'rom_metro_validate'])" in rd('tour-src/tod_data.py'))
for p, first in [('mcafe', 'rom_cafe1'), ('mshop', 'rom_shop1'), ('mhotel', 'rom_hotel1')]:
    line = [l for l in b.split('\n') if l.startswith(" place('%s'" % p)][0]
    chk('2 %s は seq=1 で1回目は今までの場面(%s)' % (p, first), 'seq=1' in line and re.search(r"\['%s'," % first, line) is not None)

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
low_all = ' '.join(' '.join(texts(D[i])) + ' ' + D[i]['intro'] for i in DIFF + OPT).lower()
chk('4 「復習」「テスト」の言葉を入れない', not re.search(r'復習|テスト|\breview\b|\btest\b|\bquiz\b', low_all))

# ---- 5 ----
ALL = ' '.join(' '.join(texts(D[i])) for i in DIFF + OPT)
low = ALL.lower()
for name, pat in [('時刻(h:mm・am/pm・o\'clock)', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'),
                  ('入場料・値段の金額(euro・€)', r'euro|€|\bcents?\b'),
                  ('冬季・営業時間・開館時間', r'winter|opening hours|open from|opens at|closes at|closed on'),
                  ('未確認の地名・固有名(パンテオン・カタコンベ・テスタッチョ・アヴェンティーノ・マルタ騎士団・ボッカ)', r'pantheon|catacomb|testaccio|aventin|knights|bocca|vatican|st\.? peter'),
                  ('飲酒', r'\b(beer|wine|prosecco|spritz|aperol|limoncello|grappa|cocktail|whisky|whiskey|vodka|alcohol|negroni)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\b\d+(?:\.\d+)?\b', low)
chk('5 数字は確認済みの「100分」だけ(ATAC 公式: 最初の刻印から100分)', nums == ['100'] and '100 minutes' in low, nums)
chk('5 トレヴィの言い伝えは「〜と言われている」(they say / the story)の形', 'do you know the story' in low and 'they say it always works' in low)
chk('5 真実の口の言い伝えは「〜と言われている」の形', 'they say: if you tell a lie' in low)
chk('5 鍵穴から何が見えるかは言わない(出典未確認)', not re.search(r'dome|garden|basilica|you can see the', ' '.join(texts(D['rom_x_keyhole'])).lower()))
chk('5 席料(coperto)は金額を言わない', 'coperto' in low and not re.search(r'coperto[^.]*\d', low))
shops = r'\b(zara|starbucks|mcdonald|hilton|marriott|hyatt|kfc|ikea|vodafone|giolitti|roscioli)\b'
chk('5 店名・ホテル名を台詞に入れない', not re.search(shops, low))
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は日本語のラベルで who_en に登録済み', all("'%s'" % D[i]['who'] in who for i in DIFF + OPT), [D[i]['who'] for i in DIFF + OPT if "'%s'" % D[i]['who'] not in who])

# ---- 6 キングの実体験 ----
trat = ' '.join(' '.join(texts(D[i])) for i in ['rom_trat_1', 'rom_trat_neighbor', 'rom_trat_bill']).lower()
chk('6 パスタが主役: トラットリア3場面すべてに pasta、種類・量・分ける・おいしい', all('pasta' in ' '.join(texts(D[i])).lower() for i in ['rom_trat_1', 'rom_trat_neighbor', 'rom_trat_bill'])
    and all(w in trat for w in ['carbonara', 'cacio e pepe', 'portion', 'share', 'delicious']))
colo = ' '.join(' '.join(texts(D[i])) for i in DIFF + OPT if 'colosseum' in ' '.join(texts(D[i])).lower()).lower()
chk('6 コロッセオは感動の山場にしない(amazing/wonderful/breathtaking と組まない)', not re.search(r'colosseum[^.!?]*(amazing|wonderful|breathtaking|beautiful|magic)', colo))
fv = ' '.join(texts(D['rom_x_forum_view'])).lower()
chk('6 遺跡の影に夕日が当たる場面(forum_view)', all(w in fv for w in ['sun', 'shadows', 'columns', 'gold']))
ev = ' '.join(texts(D['rom_x_evening_walk'])).lower()
chk('6 歩いて回れる街と夕方の遺跡の影(evening_walk)', 'easy to walk' in ev and 'shadows' in ev and 'ruins' in ev)
mt = D['rom_x_mouth_truth']
chk('6 真実の口はルルとの短いやり取り(ルルの番がある)', any((p.get('cx') or {}).get('sp') == 'lulu' for p in mt['pairs']) and 'lie' in ' '.join(texts(mt)).lower())
ug = ' '.join(texts(D['rom_x_underground'])).lower() + ' ' + D['rom_x_underground']['intro']
chk('6 地下の場面は固有名詞を断定しない', not re.search(r'catacomb|callisto|sebastian|domitilla|priscilla|san clemente|カタコンベ|聖', ug))
lc = D['rom_x_ev_lulu_coin']
chk('6 ルルのコインのイベントはルルが話す', sum(1 for p in lc['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu') >= 2)

# ---- 7 地図 ----
sp = onemap_data.SPOTS['rome']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
# 2026-12-25(キング): ホテルの中の場所は丸にしない(hotel1225_data.py)。場面・鍵・寄り道の扱いは今までどおりで、ホテルの丸から選ぶ
ROOM = 'mterrace'; NEWS = [k for k in (NEWP) if k != ROOM]
chk('7 ホテルの中の場所 %s は丸にせず、ホテルの丸にまとめる(前の場所の記録は残る)' % ROOM, ROOM not in byid and onemap_data.INHOTEL.get(ROOM) == 'mhotel' and [s['id'] for s in onemap_data.WAS_SPOT['rome']] == [ROOM])
chk('7 丸のある寄り道は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWS))
chk('7 寄り道の親は必須の場所(寄り道の寄り道にしない)', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWS))
chk('7 PAGES に opt がある', 'opt' in onemap_data.PAGES['rome'][0][1])
old = {'mbag': (13, 56), 'minfo': (22, 61), 'mtaxi': (22, 71), 'mcafe': (59, 57.5), 'mshop': (48, 46), 'mhotel': (62, 50), 'mdtick': (54, 41.5), 'mdplat': (62, 37), 'mdtrain': (68, 30.5), 'romschool': (59.0, 64.5)}
chk('7 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()), [(k, byid[k]['x'], byid[k]['y']) for k in old])
chk('7 寄り道の座標は地図の中(5〜92 × 15〜90)で、すべて「推定」か「なし」と注記', all(5 <= byid[k]['x'] <= 92 and 15 <= byid[k]['y'] <= 90 and byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWS))
import math
near = [(a, c) for a in NEWS for c in order if a != c and math.hypot(byid[a]['x'] - byid[c]['x'], byid[a]['y'] - byid[c]['y']) < 9]
chk('7 寄り道の丸はほかの丸から離す(地図の%で9以上)', not near, near)
for k in NEWP:
    chk('7 場所 %s の場面は寄り道の台本(rom_x_*)' % k, any(("place('%s'" % k) in line and 'rom_x_' in line for line in b.split('\n')))
chk('7 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'rome', dict(ORDER_GROUPS[OM_CODE['rome']], opt=MOPT))" in b and 'opt:{p:PLACES_MOPT' in b)

# ---- 8 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in DIFF + OPT))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'rom:%s':" % s in sg)]
chk('8 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
pit = re.findall(r'SP\.(m_\w+)=\{pitch:([\d.]+)', b)
chk('8 ローマの話者のピッチはすべて別の値(%d人)' % len(pit), len(pit) == 32 and len(set(v for k, v in pit)) == len(pit), pit)
import voice_data
chk('8 新しい話者は声を最後に決める(前からいる話者の声を玉突きで動かさない)', set('rom:' + s for s in spk) <= set(voice_data.VOL_LATE))
card = rd('tour-src/cardlabel_data.py')
chk('8 cards=1 の番はすべて cardlabel_data にある', all(re.search(r'^%s:\d+ ' % i, card, re.M) for i in DIFF + OPT))
rid = re.search(r"_RID = \{.*?\}", b, re.S).group(0)
chk('8 場面の絵: 19場面すべてに背景の割り当て(_RID)がある', all("'%s'" % i in rid for i in DIFF + OPT), [i for i in DIFF + OPT if "'%s'" % i not in rid])
html = rd('tour/rome/index.html')
chk('8 ローマのページに19場面と寄り道の地図が入っている', all('"%s"' % i in html for i in DIFF + OPT) and 'PLACES_MOPT' in html)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
