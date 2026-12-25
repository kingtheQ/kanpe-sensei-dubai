# -*- coding: utf-8 -*-
"""チューリッヒのボリューム増量(2026-12-16。17件→36件。+19)の恒常テスト。使い方: python3 -I tour-src/tests/test_zur_volume1216.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声を静的に確かめる(重なり・サイズは test_onemap198 / test_size252 が見る)。
  1. チューリッヒの場面は36件(数え方は chk165 と同じ: school/freetalk/cafe242/rv/lvis を除く)。ロヴァニエミ・アテネ・ローマ(36)と同じ
  2. 差替9件は必須スポットの中に入り(場所の v と GROUPS の同じ組)、任意10件は GROUPS・REQ210・DEP210・ZUR_IDS に入らない
  3. 必須スポット(到着・街・出発)のクリア条件と出発解放条件は増量前と同じ(REQ210['ZRH']=[zur_arr,zur_city]、DEP210['ZRH']=zur_dep、各組の先頭の場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(台本の本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 未確認の事実(遊覧船1日券の料金と有効期限・ユトリベルク遠足券・リンツ施設の営業時間・ビルヒャーミューズリ)・値段・時刻・飲酒・店名・
     空港・泳ぐ場面を台詞に入れない。数字は台詞に1つもない。ゾーンの話は確認済みの形(市内は2ゾーンと数える・24時間券)だけ
  6. 依頼の中身: フォンデュは人数・チーズ・量をたずねる、トラムはゾーンの券売機で困る・乗り間違いに気づいてたずねる、
     湖は湖畔のカフェ(泳がない)、夜は物音に気をつける宿泊客、ルルがチョコに夢中、フラウミュンスターはシャガールの窓
  7. 地図: 寄り道8か所(10場面)は branch で、親が先にあり、PAGES に opt がある。必須の丸の位置は増量前のまま
  8. 絵・声: 話者ごとに art.js の npcS・speaker_gender の絵と声の性別が登録されている。新しい話者は声を最後に決める(VOL_LATE)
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
zur = [x for x in data.D if x['id'].startswith('zur_') and not re.search(r'^zur_(sch_|ft$|rv|lvis|cafe242)', x['id'])]   # chk165 の数え方
ids = [x['id'] for x in zur]
DIFF = ['zur_bahnhofstrasse', 'zur_bahnhofstrasse_choc', 'zur_fondue_1', 'zur_fondue_neighbor', 'zur_fondue_bill', 'zur_tram_ticket', 'zur_tram_lost', 'zur_hotel_breakfast', 'zur_hotel_checkout']
OPT = ['zur_x_' + s for s in ['lindenhof', 'grossmunster', 'fraumunster', 'altstadt_alley', 'lake_boat', 'lake_swim', 'lindt_museum', 'market_cheese', 'hotel_night_quiet', 'ev_lulu_choc']]
OLD10 = ['zur_arr1', 'zur_locker1', 'zur_tram1', 'zur_info1', 'zur_cafe1', 'zur_shop1', 'zur_hotel1', 'zur_dep_board1', 'zur_dep_ticket1', 'zur_dep_train1']
NEXT5 = ['uetli', 'airport', 'cowbell']

# ---- 1 ----
rest = [i for i in ids if not re.match(r'^zur_(chat|les242|ev_merchant|ltfront|x_apt_)', i) and i not in OLD10 + DIFF + OPT]
chk('1 チューリッヒの場面は40件(旧17+差替9+任意10+空港イベント4)', len(ids) == 40 and not rest, (len(ids), rest))
chk('1 差替9件・任意10件の台本がある', all(i in D for i in DIFF + OPT) and len(DIFF) == 9 and len(OPT) == 10)
chk('1 次回に回した5件(ユトリベルク・空港3つ・カウベル)は入っていない', not [i for i in D if i.startswith('zur_') and any(n in i for n in NEXT5)])

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('zur_arr'), g('zur_city'), g('zur_dep')
chk('3 到着の組は増量前と同じ4つ(駅・ロッカー・トラム・案内所)。先頭は今までの場面', arr_g.startswith("[['zur_arr1'],['zur_locker1'],['zur_tram1',") and arr_g.endswith("['zur_info1']]") and arr_g.count('],[') == 3, arr_g)
chk('3 街の組は3つ(カフェ・おみやげ屋・ホテル)で、先頭は今までの場面', city_g.count('],[') == 2 and city_g.startswith("[['zur_cafe1',") and "['zur_shop1'," in city_g and "['zur_hotel1'," in city_g, city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['zur_dep_board1'],['zur_dep_ticket1'],['zur_dep_train1']]", dep_g)
chk('3 REQ210 の ZRH は zur_arr と zur_city のまま', re.search(r"ZRH:\[\s*'zur_arr'\s*,\s*'zur_city'\s*\]", trip) is not None)
chk('3 DEP210 の ZRH は zur_dep のまま', re.search(r"ZRH:'zur_dep'", trip) is not None)
chk('2 差替9件は必須の組に入っている', all("'%s'" % i in (arr_g + city_g) for i in DIFF), [i for i in DIFF if "'%s'" % i not in arr_g + city_g])
chk('2 任意10件は GROUPS(必須・出発)のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'zur_x_' not in arr_g + city_g + dep_g)
chk('2 任意10件は寄り道の扱い(afterScene の素通し)', re.search(r'x_\\w\+\)\$/', trip) is not None)
NEWP = 'zlinden zgross zfrau zalley zlake zlindt zmarket znight'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r'\b%s:\'ZRH\'' % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 ZUR_IDS(全部の数え)は必須の場所だけから作る(ZOPT を足さない)', "ZUR_IDS = [i for p in ZARR + ZCITY + ZDEP for i in p['v']]" in b)
for p, first in [('ztram', 'zur_tram1'), ('zcafe', 'zur_cafe1'), ('zshop', 'zur_shop1'), ('zhotel', 'zur_hotel1')]:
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
                  ('値段の金額(franc・CHF・Fr.)', r'franc|\bchf\b|\bfr\.|\brappen\b|\$|€'),
                  ('営業時間・開館時間', r'opening hours|open from|opens at|closes at|closed on|open until|open till'),
                  ('未確認の名前(リンツ・ユトリベルク・ビルヒャーミューズリ)・空港', r'lindt|uetli|üetli|muesli|müesli|birchermüesli|bircher|airport|lounge|cowbell'),
                  ('遊覧船の1日券・有効期限', r'day pass|day ticket|valid until|valid for the whole'),
                  ('泳ぐ場面', r'\bswim|swimming|bathing|\bdive\b'),
                  ('飲酒', r'\b(beer|wine|kirsch|prosecco|spritz|schnapps|cocktail|whisky|whiskey|vodka|alcohol|white wine)\b'),
                  ('店名・ホテル名', r'\b(sprüngli|spruengli|teuscher|läderach|laderach|starbucks|mcdonald|hilton|marriott|hyatt|baur au lac|zeughauskeller|swiss chalet)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない(料金・時刻・ゾーン番号を書かない)', not nums, nums[:5])
tt = ' '.join(texts(D['zur_tram_ticket'])).lower()
chk('5 ゾーンの話は確認済みの形だけ(市内は2ゾーンと数える・24時間券)', 'counts as two zones' in tt and 'twenty-four hours' in tt)
fr = ' '.join(texts(D['zur_x_fraumunster'])).lower()
chk('5 フラウミュンスターの窓はシャガール作(確認済み)', 'chagall' in fr and 'windows' in fr)
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は日本語のラベルで who_en に登録済み', all("'%s'" % D[i]['who'] in who for i in DIFF + OPT), [D[i]['who'] for i in DIFF + OPT if "'%s'" % D[i]['who'] not in who])

# ---- 6 依頼の中身 ----
fon = ' '.join(' '.join(texts(D[i])) for i in ['zur_fondue_1', 'zur_fondue_neighbor', 'zur_fondue_bill']).lower()
chk('6 フォンデュは3場面すべてに fondue、人数・チーズ・量をたずねる', all('fondue' in ' '.join(texts(D[i])).lower() for i in ['zur_fondue_1', 'zur_fondue_neighbor', 'zur_fondue_bill'])
    and all(w in fon for w in ['how many', 'cheese', 'enough']), fon[:80])
chk('6 トラムの券売機はゾーン(zone)で困る場面', 'zone' in tt and '券売機' in D['zur_tram_ticket']['intro'])
tl = ' '.join(texts(D['zur_tram_lost'])).lower()
chk('6 乗り間違いに気づいてたずねる場面', 'wrong' in tl and 'direction' in tl)
ls = ' '.join(texts(D['zur_x_lake_swim'])).lower() + ' ' + D['zur_x_lake_swim']['intro']
chk('6 lake_swim は湖畔のカフェ(泳がない)', 'cafe' in ls or 'カフェ' in ls)
nq = ' '.join(texts(D['zur_x_hotel_night_quiet'])).lower()
chk('6 静かな夜: 物音に気をつける宿泊客との小さなやり取り', 'quiet' in nq and 'sleeping' in nq)
lc = D['zur_x_ev_lulu_choc']
chk('6 ルルがチョコに夢中(ルルの番が2回以上・chocolate)', sum(1 for p in lc['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu') >= 2 and 'chocolate' in ' '.join(texts(lc)).lower())

# ---- 7 地図 ----
sp = onemap_data.SPOTS['zurich']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
# 2026-12-25(キング): ホテルの中の場所は丸にしない(hotel1225_data.py)。場面・鍵・寄り道の扱いは今までどおりで、ホテルの丸から選ぶ
ROOM = 'znight'; NEWS = [k for k in (NEWP) if k != ROOM]
chk('7 ホテルの中の場所 %s は丸にせず、ホテルの丸にまとめる(前の場所の記録は残る)' % ROOM, ROOM not in byid and onemap_data.INHOTEL.get(ROOM) == 'zhotel' and [s['id'] for s in onemap_data.WAS_SPOT['zurich']] == [ROOM])
chk('7 丸のある寄り道は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWS))
chk('7 寄り道の親は必須の場所(寄り道の寄り道にしない)', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWS))
chk('7 PAGES に opt がある', 'opt' in onemap_data.PAGES['zurich'][0][1])
old = {'zarr': (50, 53.5), 'zlock': (58, 51.5), 'ztram': (61, 57), 'zinfo': (43, 56.5), 'zcafe': (46, 63.5), 'zshop': (63, 63), 'zhotel': (39, 62),
       'zboard': (45, 49), 'zticket': (40, 51), 'ztrain': (36, 45), 'zurschool': (46.0, 70.5)}
chk('7 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()), [(k, byid[k]['x'], byid[k]['y']) for k in old])
chk('7 寄り道の座標は地図の中(5〜92 × 15〜90)で、すべて「推定」か「なし」と注記', all(5 <= byid[k]['x'] <= 92 and 15 <= byid[k]['y'] <= 90 and byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWS))
near = [(a, c) for a in NEWS for c in order if a != c and math.hypot(byid[a]['x'] - byid[c]['x'], byid[a]['y'] - byid[c]['y']) < 9]
chk('7 寄り道の丸はほかの丸から離す(地図の%で9以上)', not near, near)
for k in NEWP:
    chk('7 場所 %s の場面は寄り道の台本(zur_x_*)' % k, any(("place('%s'" % k) in line and 'zur_x_' in line for line in b.split('\n')))
chk('7 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'zurich', dict(ORDER_GROUPS[OM_CODE['zurich']], opt=ZOPT))" in b and 'opt:{p:PLACES_ZOPT' in b)

# ---- 8 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in DIFF + OPT))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'zur:%s':" % s in sg)]
chk('8 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
pit = re.findall(r'SP\.(z_\w+)=\{pitch:([\d.]+)', b)
chk('8 チューリッヒの話者のピッチはすべて別の値(%d人)' % len(pit), len(pit) == 30 and len(set(float(v) for k, v in pit)) == len(pit), pit)
import voice_data
chk('8 新しい話者は声を最後に決める(前からいる話者の声を玉突きで動かさない)', set('zur:' + s for s in spk) <= set(voice_data.VOL_LATE))
card = rd('tour-src/cardlabel_data.py')
chk('8 cards=1 の番はすべて cardlabel_data にある', all(re.search(r'^%s:\d+ ' % i, card, re.M) for i in DIFF + OPT))
zid = re.search(r"_ZID = \{.*?\}", b, re.S).group(0)
chk('8 場面の絵: 19場面すべてに背景の割り当て(_ZID)がある', all("'%s'" % i in zid for i in DIFF + OPT), [i for i in DIFF + OPT if "'%s'" % i not in zid])
html = rd('tour/zurich/index.html')
chk('8 チューリッヒのページに19場面と寄り道の地図が入っている', all('"%s"' % i in html for i in DIFF + OPT) and 'PLACES_ZOPT' in html)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
