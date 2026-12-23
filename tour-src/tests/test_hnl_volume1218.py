# -*- coding: utf-8 -*-
"""ホノルルのボリューム増量(2026-12-18。18件→36件。+18。空港イベント4件を入れると40件で他の都市と同じ)の恒常テスト。使い方: python3 -I tour-src/tests/test_hnl_volume1218.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声・時間帯を静的に確かめる(ニューヨークの test_nyc_volume1218 と同じやり方)。
  1. ホノルルの場面は36件(chk165 の数え方から空港イベントの hnl_x_apt_* 4件を除く)
  2. 差替6件は必須スポットの中に入り、任意12件は GROUPS・REQ210・DEP210・HON_IDS に入らない
  3. 必須スポットのクリア条件と出発解放条件は増量前と同じ(各組の先頭は今までの場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 数字・値段・時刻・店名・ホテル名を台詞に入れない。確認済みの形だけ(日焼け止めの州法・州の魚・ウミガメとの距離・レンタカーの建物)
  6. キングの体験(レンタカーで海・スーパーで足ひれとマスク・魚・外のシャワーのおじさん・浜辺の朝ごはん・夕日・返却場所が分からず間に合う)。お酒なし。ルルは英語だけ
  7. 時間帯: 新しい場面と hnl_hotel1 に「おやすみ」「今夜」がない。朝ごはんは朝だけ、夕日とフラは夕方だけ選ばれる
  8. 地図: 寄り道7か所(12場面)は branch で親が先。必須の丸の位置は増量前のまま。海(地図の青)の上に置かない。ほかの丸から離す
  9. 絵・声: 話者ごとに art.js の npcS・speaker_gender に登録(絵が届くまで共通の絵を借りる)。声はいちばん最後に決める(VOL_LAST)。背景の割り当て(_HID)
"""
import os, re, sys, math, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data, hnl_vol_data
D = dict((x['id'], x) for x in data.D)
SKIP = r'^hnl_(sch_|ft$|rv|lvis|cafe242)'
hnl = [x for x in data.D if x['id'].startswith('hnl_') and not re.search(SKIP + '|^hnl_x_apt_', x['id'])]
ids = [x['id'] for x in hnl]
DIFF = ['hnl_malasada', 'hnl_poke', 'hnl_super_snorkel', 'hnl_super_breakfast', 'hnl_hotel_parking', 'hnl_hotel_checkout']
OPT = ['hnl_x_' + s for s in ['arr_rental', 'beach_relax', 'snorkel', 'shower', 'beach_breakfast', 'duke', 'sunset', 'hula',
                              'diamond', 'hanauma', 'pearl', 'dep_rental_return']]
NEW = DIFF + OPT
OLD = ['hnl_form1', 'hnl_bag1', 'hnl_lei1', 'hnl_trolley1', 'hnl_cafe1', 'hnl_shop1', 'hnl_hotel1', 'hnl_dep_board1', 'hnl_dep_ticket1', 'hnl_dep_gate1']

# ---- 1 ----
rest = [i for i in ids if i not in OLD + NEW]
chk('1 ホノルルの場面は36件(増量前18+差替6+任意12。空港イベント4件は別)', len(ids) == 36 and len(rest) == 8, (len(ids), rest))
chk('1 差替6件・任意12件の台本がある', all(i in D for i in NEW) and len(DIFF) == 6 and len(OPT) == 12)
n40 = len([1 for x in data.D if x['id'].startswith('hnl_') and not re.search(SKIP, x['id'])])
chk('1 chk165 の数え(空港イベント込み)は40件で、ほかの増量した都市と同じ', n40 == 40, n40)

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('hnl_arr'), g('hnl_city'), g('hnl_dep')
chk('3 到着の組は増量前と同じ', arr_g == "[['hnl_form1'],['hnl_bag1'],['hnl_lei1'],['hnl_trolley1']]", arr_g)
chk('3 街の組は3つで、先頭は今までの場面', city_g == "[['hnl_cafe1','hnl_malasada','hnl_poke'],['hnl_shop1','hnl_super_snorkel','hnl_super_breakfast'],['hnl_hotel1','hnl_hotel_parking','hnl_hotel_checkout']]", city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['hnl_dep_board1'],['hnl_dep_ticket1'],['hnl_dep_gate1']]", dep_g)
chk('3 REQ210 の HNL は hnl_arr と hnl_city のまま', re.search(r"HNL:\[\s*'hnl_arr'\s*,\s*'hnl_city'\s*\]", trip) is not None)
chk('3 DEP210 の HNL は hnl_dep のまま', re.search(r"HNL:'hnl_dep'", trip) is not None)
chk('2 差替6件は必須の組に入っている', all("'%s'" % i in city_g for i in DIFF))
chk('2 任意12件は GROUPS のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'hnl_x_' not in arr_g + city_g + dep_g)
NEWP = 'hnrental hnbeach hnwaikiki hndiamond hnpearl hnreturn'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r"\b%s:'HNL'" % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 HON_IDS は必須の場所だけから作る(HXOPT を足さない)', re.search(r"HON_IDS = \[i for p in HARR \+ HCITY \+ HDEP for i in p\['v'\]\]", b) is not None)
for p, first, lst in [('hncafe', 'hnl_cafe1', ['hnl_malasada', 'hnl_poke']), ('hnshop', 'hnl_shop1', ['hnl_super_snorkel', 'hnl_super_breakfast']),
                      ('hnhotel', 'hnl_hotel1', ['hnl_hotel_parking', 'hnl_hotel_checkout'])]:
    line = [l for l in b.split('\n') if l.lstrip().startswith("place('%s'" % p)][0]
    chk('2 %s は seq=1 で1回目は今までの場面(%s)' % (p, first), 'seq=1' in line and re.search(r"\['%s'," % first, line) is not None and all("'%s'" % i in line for i in lst))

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
                  ('店名・ホテル名・レンタカー会社名', r'\b(leonard|foodland|safeway|walmart|abc stores?|costco|hilton|marriott|hyatt|sheraton|moana|outrigger|hertz|avis|enterprise|alamo|budget|dollar|national|thrifty)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない', not nums, nums[:5])
T = lambda i: ' '.join(texts(D[i])).lower()
chk('5 日焼け止め: ハワイではサンゴ礁を傷める日焼け止めの一部が売られていない(州法 HRS §342D-21。成分名・値段は言わない)', 'some sunscreens are not sold' in T('hnl_super_snorkel') and 'coral reef' in T('hnl_super_snorkel'))
chk('5 州の魚 フムフムヌクヌクアプアア', "humuhumunukunukuapua" in T('hnl_x_snorkel') and 'state fish' in T('hnl_x_snorkel'))
chk('5 ウミガメからは十フィート離れる・さわらない', 'ten feet' in T('hnl_x_snorkel'))
chk('5 レンタカーの建物は第二ターミナルの向かい・ほかはシャトル', all(w in T('hnl_x_arr_rental') for w in ['across from', 'terminal two', 'shuttle']))
chk('5 返却は「Rental Car Return」の看板をたどる', 'rental car return' in T('hnl_x_dep_rental_return'))
chk('5 ハナウマ湾: 入る前に全員がビデオを見る・サンゴを踏まない・魚にえさをやらない', all(w in T('hnl_x_hanauma') for w in ['video', 'coral', 'feed']))
chk('5 真珠湾: カバンは持ちこめない・預ける', all(w in T('hnl_x_pearl') for w in ['bag', 'storage']))
chk('5 外のシャワーを「無料」と言い切らない', not re.search(r'\bfree\b', T('hnl_x_shower')))
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は who_en に登録済み', all("'%s':" % D[i]['who'] in who for i in NEW), [D[i]['who'] for i in NEW if "'%s':" % D[i]['who'] not in who])

# ---- 6 ----
chk('6 キングの体験: レンタカーで海へ行き、浜辺でのんびり', 'rental car' in T('hnl_x_arr_rental') + T('hnl_hotel_parking') and 'relax' in T('hnl_x_beach_relax'))
chk('6 キングの体験: スーパーでシュノーケルの足ひれとマスクを買う', all(w in T('hnl_super_snorkel') for w in ['fins', 'mask']))
chk('6 キングの体験: 魚を見て泳ぐ(魚は実物より綺麗に見せる＝絵の注文に書く)', 'fish' in T('hnl_x_snorkel') and 'colors' in T('hnl_x_snorkel'))
chk('6 キングの体験: 外のシャワーで知らないおじさんに話しかけられる', 'shower' in T('hnl_x_shower') and D['hnl_x_shower']['who'] == 'シャワーのおじさん' and D['hnl_x_shower']['pairs'][0].get('cx') is None)
chk('6 キングの体験: 朝ごはんをスーパーで買って浜辺で食べる', 'breakfast' in T('hnl_super_breakfast') and 'breakfast' in T('hnl_x_beach_breakfast'))
chk('6 キングの体験: 夕食時の夕日(ホテルのレストランの隣の席の人と)', 'sunset' in T('hnl_x_sunset') and D['hnl_x_sunset']['bg'] == 'hnhotel')
rr = D['hnl_x_dep_rental_return']
chk('6 キングの体験: 返却場所が分からず、近くのレンタカー屋の人に拙い英語で聞いて間に合う', "where? my flight, very soon" in T('hnl_x_dep_rental_return') and 'we made it' in T('hnl_x_dep_rental_return') and rr['bg'] == 'hnticket')
blk = b[b.index("place('hnreturn'"):]; blk = blk[:blk.index('\n')]
chk('6 返却のハプニングは出発の直前(出発のチケット窓口 hnticket から分かれる寄り道)', dict((s['id'], s) for s in onemap_data.SPOTS['honolulu'])['hnreturn'].get('branch') == 'hnticket' and 'hnl_x_dep_rental_return' in blk)
chk('6 空港の寄り道(到着のレンタカー・出発の返却)', D['hnl_x_arr_rental']['bg'] == 'hnarr')
ALC = r'\b(beer|ale|lager|pint|wine|port|cider|gin|cocktail|mai tai|whisky|whiskey|vodka|rum|champagne|martini)\b'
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
chk('7 チェックイン(hnl_hotel1)に「tonight」「Good night」「おやすみ」「今夜」がない', not re.search(TIMEW + r'|夕方', full(D['hnl_hotel1']).lower()), re.findall(TIMEW, full(D['hnl_hotel1']).lower()))
chk('7 新しい場面は、時刻で入れかわる挨拶を使わない', not [i for i in NEW if re.search(SWAP, ' '.join(texts(D[i])).lower())])
TIMED = list(hnl_vol_data.TODONLY)
badt = [i for i in NEW if i not in TIMED and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|夜。|朝。|夜の|朝の', full(D[i]).lower())]
chk('7 時間の決まった場面以外に「朝・夜」と決めつける言葉がない', not badt, badt)
chk('7 朝ごはんは朝だけ、夕日とフラは夕方だけ選ばれる(TODONLY)', hnl_vol_data.TODONLY == {'hnl_super_breakfast': 'm', 'hnl_x_beach_breakfast': 'm', 'hnl_x_sunset': 'e', 'hnl_x_hula': 'e'})
html7 = rd('tour/honolulu/index.html')
chk('7 ホノルルのページの pickV が TODONLY で時間帯をしぼり、seq=1 で上から順に出す', 'window.TODONLY=' in html7 and 'TODONLY[i];return !t||t.indexOf(s0)>=0' in html7
    and ' if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}' in html7.split('window.TODONLY=')[1][:700])
import shutil, subprocess
if shutil.which('node'):
    a7 = html7.index('window.TODONLY='); end = 'return pool[Math.floor(Math.random()*pool.length)]}'; b7 = html7.index(end, a7) + len(end)
    js = ("var window={};var save={seen:{}},lastId=null,slot='n';var TOD={now:function(){return slot}};" + html7[a7:b7].replace('TODONLY[i]', 'window.TODONLY[i]') +
          "var S={v:['hnl_shop1','hnl_super_snorkel','hnl_super_breakfast'],seq:1},W={v:['hnl_x_beach_breakfast','hnl_x_sunset','hnl_x_hula','hnl_x_duke'],seq:1};"
          "function at(s,seen,pl){slot=s;save.seen=seen;return pickV(pl)}"
          "console.log(JSON.stringify({s_n0:at('n',{},S),s_d1:at('d',{hnl_shop1:1},S),s_m2:at('m',{hnl_shop1:1,hnl_super_snorkel:1},S),s_d2:at('d',{hnl_shop1:1,hnl_super_snorkel:1},S),"
          "w_m:at('m',{},W),w_d:at('d',{},W),w_e:at('e',{},W),w_e1:at('e',{hnl_x_sunset:1},W),w_n:at('n',{},W)}))")
    r = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    chk('7 (node で実行) 店は 1回目→スーパー→朝ごはん(朝だけ)。浜辺は朝=朝ごはん・昼=デューク・夕方=夕日→フラ・夜=デューク',
        r == {'s_n0': 'hnl_shop1', 's_d1': 'hnl_super_snorkel', 's_m2': 'hnl_super_breakfast', 's_d2': 'hnl_shop1',
              'w_m': 'hnl_x_beach_breakfast', 'w_d': 'hnl_x_duke', 'w_e': 'hnl_x_sunset', 'w_e1': 'hnl_x_hula', 'w_n': 'hnl_x_duke'}, r)

# ---- 8 地図 ----
sp = onemap_data.SPOTS['honolulu']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
chk('8 寄り道6か所(12場面)は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWP))
chk('8 寄り道の親は必須の場所。東の浜辺と真珠湾だけはレンタカー(同じとき開く寄り道。レンタカーで行く)から', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWP if k not in ('hnbeach', 'hnpearl')) and byid['hnbeach']['branch'] == byid['hnpearl']['branch'] == 'hnrental')
chk('8 PAGES に opt がある', 'opt' in onemap_data.PAGES['honolulu'][0][1])
old = {'hnform': (20.3, 41), 'hnbag': (26, 37), 'hnlei': (36, 39), 'hntrolley': (30, 45.5), 'hncafe': (46, 48), 'hnshop': (55, 45.5), 'hnhotel': (58, 51),
       'hnboard': (11.5, 45.5), 'hnticket': (4.5, 41.5), 'hngate': (12, 37.5)}
chk('8 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()), [(k, byid[k]['x'], byid[k]['y']) for k in old if (byid[k]['x'], byid[k]['y']) != old[k]])
chk('8 東へ広げすぎない(x 64 まで。広げると縦持ちの地図が縮み、道が丸の下を通る)', all(byid[k]['x'] <= 64 for k in NEWP), [(k, byid[k]['x']) for k in NEWP])
chk('8 寄り道の座標は地図の中で、すべて「推定」と注記', all(3 <= byid[k]['x'] <= 95 and 10 <= byid[k]['y'] <= 90 and byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWP))
near = [(a, c) for a in NEWP for c in order if a != c and math.hypot((byid[a]['x'] - byid[c]['x']) * 9.2, (byid[a]['y'] - byid[c]['y']) * 16.1) < 75]
chk('8 寄り道の丸はほかの丸から離す(地図の絵の上で75px以上。今あるホノルルの丸どうしの最小は72px)', not near, near)
from PIL import Image
im = Image.open(os.path.join(ROOT, 'tour/assets/art/honolulu-map-bg-v1.png')).convert('RGB'); W, H = im.size
def wet(k):
    x, y = byid[k]['x'], byid[k]['y']
    return any(b_ > r_ + 15 and b_ > g_ for r_, g_, b_ in [im.getpixel((min(W - 1, int((x + dx) * W / 100)), min(H - 1, int((y + dy) * H / 100)))) for dx in (-2, 0, 2) for dy in (-1.5, 0, 1.5)])
chk('8 寄り道の丸を海の上に置かない(地図の絵の色で確かめる)', not [k for k in NEWP if wet(k)], [k for k in NEWP if wet(k)])
chk('8 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'honolulu', dict(ORDER_GROUPS[OM_CODE['honolulu']], cliff=HCLIFF, opt=HXOPT))" in b and 'opt:{p:PLACES_HXOPT' in b)

# ---- 9 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in NEW))
chk('9 新しい話者は18人(1場面に1人)', len(spk) == 18, len(spk))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'hnl:%s':" % s in sg)]
chk('9 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
import speaker_gender as SG
gm = [s for s in spk if SG.SPRITE_GENDER[SG.SPEAKER_ART['hnl:' + s]][0] != SG.SPEAKER_CODE['hnl:' + s][0]]
chk('9 借りている絵の性別と、声の性別が合っている', not gm, gm)
FEM = {'h_mala', 'h_mart', 'h_out', 'h_rent', 'h_snork', 'h_walker', 'h_dinner', 'h_hula', 'h_reef'}
chk('9 シャワーのおじさん・駐車係・レジ・返却を教える人は男性、フラの踊り手などは女性', all(SG.SPEAKER_CODE['hnl:' + s][0] == ('f' if s in FEM else 'm') for s in spk))
sph = b[b.index('SPH = r"""') + 11:]; sph = sph[:sph.index('"""')]
pv = dict((k, float(v)) for k, v in re.findall(r'SP\.(h_\w+)=\{pitch:([\d.]+)', sph))
newv = [pv.get(s) for s in spk]; oldv = [v for k, v in pv.items() if k not in spk]
chk('9 新しい話者18人のピッチは、たがいにも今までの話者とも別の値', None not in newv and len(set(newv)) == len(newv) and not set(newv) & set(oldv), [(s, pv.get(s)) for s in spk])
import voice_data
chk('9 新しい話者は声をいちばん最後に決める(VOL_LAST)', set('hnl:' + s for s in spk) <= set(voice_data.VOL_LAST) and set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE))
card = rd('tour-src/cardlabel_data.py')
chk('9 cards=1 の番はすべて cardlabel_data にある(番の番号も一致)', all(re.search(r'^%s:%d ' % (i, [k for k, p in enumerate(D[i]['pairs']) if p.get('opts')][0]), card, re.M) for i in NEW))
hid = b[b.index("_HID = {"):]; hid = hid[:hid.index('}')]
amap = dict(re.findall(r"'(\w+)': '(\w+)'", hid))
chk('9 18場面すべてに背景の割り当て(_HID)がある', all(i in amap for i in NEW), [i for i in NEW if i not in amap])
bad = []
for i in NEW:
    aid = amap.get(i, '')
    line = [l for l in art.split('\n') if l.startswith('ART.%s=' % aid)]
    if not line or not re.search(r"\b%s:(\{n:|')" % D[i]['sp'], line[0]): bad.append((i, aid, D[i]['sp']))
chk('9 話し相手の絵は、その場面の背景の npcS に登録されている', not bad, bad)
chk('9 キングとルルは後ろ姿(hall-*-back)。話し相手はこちら向きの絵(-front)', all(re.search(r"lulu:\{n:'hall-lulu-back'.*king:\{n:'hall-king-back'", [l for l in art.split('\n') if l.startswith('ART.%s=' % amap[i])][0]) for i in NEW if i != 'hnl_x_shower')   # シャワーだけは専用の後ろ姿の絵(両腕上げ。2026-12-23 キング確定)
    and "king:{n:'@honolulu-king-shower'" in art
    and all('front' in SG.SPEAKER_ART['hnl:' + s] for s in spk))
html = rd('tour/honolulu/index.html')
chk('9 ホノルルのページに18場面と寄り道の地図が入っている', all('"%s"' % i in html for i in NEW) and 'PLACES_HXOPT' in html)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
