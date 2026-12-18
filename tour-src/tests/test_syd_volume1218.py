# -*- coding: utf-8 -*-
"""シドニーのボリューム増量(2026-12-18。17件→36件。+19。空港イベント4件を入れると40件で他の都市と同じ)の恒常テスト。使い方: python3 -I tour-src/tests/test_syd_volume1218.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声・時間帯を静的に確かめる(ホノルルの test_hnl_volume1218 と同じやり方)。
  1. シドニーの場面は36件(chk165 の数え方から空港イベントの syd_x_apt_* 4件を除く)
  2. 差替6件は必須スポットの中に入り、寄り道13件は GROUPS・REQ210・DEP210・SYD_IDS に入らない
  3. 必須スポットのクリア条件と出発解放条件は増量前と同じ(各組の先頭は今までの場面)
  4. 台本: 5往復・選択は1回(cards=1・2択)・単語5語(本文に出てくる)・英文に日本語なし・「復習」「テスト」の語なし
  5. 数字・値段・時刻・店名・ホテル名を台詞に入れない。確認済みの形だけ(タップオフ・旗のあいだ・南十字星・払い戻しのアプリ)
  6. 定番・穴場・空港: オペラハウス・ハーバーブリッジ・ボンダイ・マンリーのフェリー・到着のラウンジ・出発の払い戻し。お酒なし。ルルは英語だけ
  7. 時間帯: 新しい場面と syd_hotel1 に「おやすみ」「今夜」がない。朝食は朝だけ、夜のオペラハウスと星は夜だけ選ばれる
  8. 地図: 寄り道5か所(13場面)は branch で親が先。必須の丸の位置は増量前のまま。海の上に置かない。ほかの丸から離す。地図を広げない
  9. 絵・声: 話者ごとに art.js の npcS・speaker_gender に登録(絵が届くまで共通の絵を借りる)。声はいちばん最後に決める(VOL_LAST・VOL_BATCHES)
 10. ほかの都市の話者の登録数は増量前と同じ
"""
import os, re, sys, math, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data, syd_vol_data
D = dict((x['id'], x) for x in data.D)
SKIP = r'^syd_(sch_|ft$|rv|lvis|cafe242)'
syd = [x for x in data.D if x['id'].startswith('syd_') and not re.search(SKIP + '|^syd_x_apt_', x['id'])]
ids = [x['id'] for x in syd]
DIFF = ['syd_cafe_coffee', 'syd_cafe_pie', 'syd_shop_hat', 'syd_shop_post', 'syd_hotel_breakfast', 'syd_hotel_checkout']
OPT = ['syd_x_' + s for s in ['arr_lounge', 'wharf_tap', 'opera_tour', 'chair', 'manly', 'opera_night', 'bridgewalk', 'market', 'observatory',
                              'flags', 'coastwalk', 'chips', 'dep_trs']]
NEW = DIFF + OPT
OLD = ['syd_ev_dateline', 'syd_immig1', 'syd_immig2', 'syd_quarantine1', 'syd_train1', 'syd_cafe1', 'syd_shop1', 'syd_hotel1',
       'syd_dep_checkin1', 'syd_dep_exit1', 'syd_dep_gate1']

# ---- 1 ----
rest = [i for i in ids if i not in OLD + NEW]
chk('1 シドニーの場面は36件(増量前17+差替6+寄り道13。空港イベント4件は別)', len(ids) == 36 and len(rest) == 6, (len(ids), rest))
chk('1 差替6件・寄り道13件の台本がある', all(i in D for i in NEW) and len(DIFF) == 6 and len(OPT) == 13)
n40 = len([1 for x in data.D if x['id'].startswith('syd_') and not re.search(SKIP, x['id'])])
chk('1 chk165 の数え(空港イベント込み)は40件で、ほかの増量した都市と同じ', n40 == 40, n40)

# ---- 2・3 ----
trip = rd('tour-src/trip.js')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
arr_g, city_g, dep_g = g('syd_arr'), g('syd_city'), g('syd_dep')
chk('3 到着の組は増量前と同じ', arr_g == "[['syd_immig1'],['syd_immig2'],['syd_quarantine1'],['syd_train1']]", arr_g)
chk('3 街の組は3つで、先頭は今までの場面', city_g == "[['syd_cafe1','syd_cafe_coffee','syd_cafe_pie'],['syd_shop1','syd_shop_hat','syd_shop_post'],['syd_hotel1','syd_hotel_breakfast','syd_hotel_checkout']]", city_g)
chk('3 出発の組は増量前と同じ', dep_g == "[['syd_dep_checkin1'],['syd_dep_exit1'],['syd_dep_gate1']]", dep_g)
chk('3 REQ210 の SYD は syd_arr と syd_city のまま', re.search(r"SYD:\[\s*'syd_arr'\s*,\s*'syd_city'\s*\]", trip) is not None)
chk('3 DEP210 の SYD は syd_dep のまま', re.search(r"SYD:'syd_dep'", trip) is not None)
chk('2 差替6件は必須の組に入っている', all("'%s'" % i in city_g for i in DIFF))
chk('2 寄り道13件は GROUPS のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in OPT) and 'syd_x_' not in arr_g + city_g + dep_g)
NEWP = 'slounge sharbour sbridge sbondi strs'.split()
chk('2 寄り道の場所は到着が終わるまで開かない(XTRA214)', all(re.search(r"\b%s:'SYD'" % p, trip) for p in NEWP))
b = rd('tour-src/build.py')
chk('2 SYD_IDS は必須の場所だけから作る(SXOPT を足さない)', re.search(r"SYD_IDS = \[i for p in SARR \+ SCITY \+ SDEP for i in p\['v'\]\]", b) is not None)
for p, first, lst in [('scafe', 'syd_cafe1', ['syd_cafe_coffee', 'syd_cafe_pie']), ('sshop', 'syd_shop1', ['syd_shop_hat', 'syd_shop_post']),
                      ('shotel', 'syd_hotel1', ['syd_hotel_breakfast', 'syd_hotel_checkout'])]:
    line = [l for l in b.split('\n') if l.lstrip().startswith("place('%s'" % p)][0]
    chk('2 %s は seq=1 で1回目は今までの場面(%s)' % (p, first), 'seq=1' in line and re.search(r"\['%s'," % first, line) is not None and all("'%s'" % i in line for i in lst))
sx = b[b.index('SXOPT = ['):]; sx = sx[:sx.index('SYD_IDS')]
chk('2 寄り道13件は SXOPT の5か所にそろって入っている', all("'%s'" % i in sx for i in OPT) and all("place('%s'" % p in sx for p in NEWP))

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
                  ('店名・ホテル名', r'\b(four seasons|shangri|hilton|marriott|hyatt|sheraton|westin|park hyatt|harry\'s|bourke street|woolworths|coles|qantas|virgin)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('5 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
nums = re.findall(r'\d', low)
chk('5 台詞に数字を1つも入れない', not nums, nums[:5])
T = lambda i: ' '.join(texts(D[i])).lower()
chk('5 桟橋: 乗るときタップオン・降りるときタップオフ・同じカードかスマホ(transportnsw)', all(w in T('syd_x_wharf_tap') for w in ['tap on', 'tap off', 'same card']))
chk('5 ボンダイ: 赤と黄色の旗のあいだで泳ぐ・ブルーボトルにさわらない(NSW政府・ライフガード)', all(w in T('syd_x_flags') for w in ['between the red and yellow flags', 'bluebottle']))
chk('5 帽子: スリップ・スロップ・スラップ(Cancer Council SunSmart)', 'slip, slop, slap' in T('syd_shop_hat'))
chk('5 払い戻し: 品物・元のレシート・アプリのコード・品物は手荷物に(Sydney Airport TRS)', all(w in T('syd_x_dep_trs') for w in ['goods', 'receipt', 'app', 'hand luggage']))
chk('5 オペラハウスのツアー: 約一時間・英語・階段が多い(公式)', all(w in T('syd_x_opera_tour') for w in ['about an hour', 'english', 'stairs']))
chk('5 マンリーのフェリー: 約三十分(数字で言わない)', 'about half an hour' in T('syd_x_manly'))
chk('5 天文台の丘: 南十字星・夜の望遠鏡ツアー', 'southern cross' in T('syd_x_observatory') and 'telescopes' in T('syd_x_observatory'))
chk('5 海ぞいの道: ボンダイからクージー・海のプール', 'coogee' in T('syd_x_coastwalk') and 'ocean pool' in T('syd_x_coastwalk'))
who = rd('tour-src/who_en.py')
chk('5 話者名(who)は who_en に登録済み', all(('"%s":' % D[i]['who'] in who) or ("'%s':" % D[i]['who'] in who) for i in NEW))

# ---- 6 ----
chk('6 定番: オペラハウス(ツアー・夜の帆)・ハーバーブリッジ・ボンダイ・マンリーのフェリー', all(i in D for i in ['syd_x_opera_tour', 'syd_x_opera_night', 'syd_x_bridgewalk', 'syd_x_flags', 'syd_x_manly']))
chk('6 穴場: ミセス・マコーリーズ・チェア・天文台の丘・ザ・ロックスの市場・海ぞいの道', 'macquarie' in T('syd_x_chair') and 'syd_x_observatory' in D and 'handmade' in T('syd_x_market') and 'coastal' in T('syd_x_coastwalk'))
chk('6 空港の寄り道(到着=ラウンジ・出発=払い戻し)。背景は空港の絵', D['syd_x_arr_lounge']['bg'] == 'strain' and D['syd_x_dep_trs']['bg'] == 'sexit')
ALC = r'\b(beer|ale|lager|pint|wine|port|cider|gin|cocktail|whisky|whiskey|vodka|rum|champagne|martini|schooner|middy)\b'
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
chk('7 チェックイン(syd_hotel1)に「tonight」「Good night」「おやすみ」「今夜」がない', not re.search(TIMEW, full(D['syd_hotel1']).lower()), re.findall(TIMEW, full(D['syd_hotel1']).lower()))
chk('7 出発の搭乗口(syd_dep_gate1)に「今夜」がない', not re.search(TIMEW, full(D['syd_dep_gate1']).lower()))
chk('7 新しい場面は、時刻で入れかわる挨拶を使わない', not [i for i in NEW if re.search(SWAP, ' '.join(texts(D[i])).lower())])
TIMED = list(syd_vol_data.TODONLY)
badt = [i for i in NEW if i not in TIMED and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|after dark|夜。|朝。|夜の|朝の|夕方', full(D[i]).lower())]
chk('7 時間の決まった場面以外に「朝・夜」と決めつける言葉がない', not badt, badt)
chk('7 朝食は朝だけ・夜のオペラハウスと星は夜だけ・コーヒーは朝・パイは昼(TODONLY)',
    syd_vol_data.TODONLY['syd_hotel_breakfast'] == 'm' and syd_vol_data.TODONLY['syd_x_opera_night'] == 'n' and syd_vol_data.TODONLY['syd_x_observatory'] == 'n'
    and syd_vol_data.TODONLY['syd_cafe_coffee'] == 'm' and syd_vol_data.TODONLY['syd_cafe_pie'] == 'd')
chk('7 TODONLY の場面はすべて実在して、時間帯は m・d・e・n だけ', all(i in D and v and set(v) <= set('mden') for i, v in syd_vol_data.TODONLY.items()))
# 各場所で、どの時間帯にも出せる場面が1つはある(なければ全部から選ばれて、朝に夜の場面が出る)
places = {}
for ln in b.split('\n'):
    m = re.match(r"\s*place\('(s\w+)'.*?\[('syd_[^\]]*)\]", ln)
    if m: places[m.group(1)] = re.findall(r"'(syd_\w+)'", m.group(2))
hole = [(p, s) for p, vs in places.items() for s in 'mden' if not any(s in syd_vol_data.TODONLY.get(v, 'mden') for v in vs)]
chk('7 どの場所も、朝・昼・夕方・夜のどれでも出せる場面がある', not hole, hole)
html7 = rd('tour/sydney/index.html')
chk('7 シドニーのページの pickV が TODONLY で時間帯をしぼり、seq=1 で上から順に出す', 'window.TODONLY=' in html7 and 'TODONLY[i];return !t||t.indexOf(s0)>=0' in html7
    and ' if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}' in html7.split('window.TODONLY=')[1][:700])
import shutil, subprocess
if shutil.which('node'):
    a7 = html7.index('window.TODONLY='); end = 'return pool[Math.floor(Math.random()*pool.length)]}'; b7 = html7.index(end, a7) + len(end)
    js = ("var window={};var save={seen:{}},lastId=null,slot='n';var TOD={now:function(){return slot}};" + html7[a7:b7].replace('TODONLY[i]', 'window.TODONLY[i]') +
          "var C={v:['syd_cafe1','syd_cafe_coffee','syd_cafe_pie'],seq:1},H={v:['syd_hotel1','syd_hotel_breakfast','syd_hotel_checkout'],seq:1},"
          "B={v:['syd_x_bridgewalk','syd_x_market','syd_x_observatory'],seq:1};"
          "function at(s,seen,pl){slot=s;save.seen=seen;return pickV(pl)}"
          "console.log(JSON.stringify({c_n0:at('n',{},C),c_m1:at('m',{syd_cafe1:1},C),c_d1:at('d',{syd_cafe1:1},C),c_n1:at('n',{syd_cafe1:1},C),"
          "h_m1:at('m',{syd_hotel1:1},H),h_n1:at('n',{syd_hotel1:1},H),b_n:at('n',{},B),b_d:at('d',{},B)}))")
    r = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    chk('7 (node で実行) カフェは1回目→朝はコーヒー・昼はパイ・夜は1回目。ホテルは朝=朝食・夜=チェックアウトは出ない。橋は夜=星・昼=橋を歩く',
        r == {'c_n0': 'syd_cafe1', 'c_m1': 'syd_cafe_coffee', 'c_d1': 'syd_cafe_pie', 'c_n1': 'syd_cafe1',
              'h_m1': 'syd_hotel_breakfast', 'h_n1': 'syd_hotel1', 'b_n': 'syd_x_observatory', 'b_d': 'syd_x_bridgewalk'}, r)

# ---- 8 地図 ----
sp = onemap_data.SPOTS['sydney']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
chk('8 寄り道5か所(13場面)は branch で、親が自分より前にある', all(byid[k].get('branch') and order.index(byid[k]['branch']) < order.index(k) for k in NEWP))
chk('8 寄り道の親は必須の場所', all(byid[byid[k]['branch']].get('branch', '') == '' for k in NEWP))
chk('8 PAGES に opt がある', 'opt' in onemap_data.PAGES['sydney'][0][1])
old = {'simmig1': (40, 71), 'simmig2': (32, 67.5), 'squar': (27, 72.5), 'strain': (35, 76.5), 'scafe': (57, 59.5), 'sshop': (47, 60.5), 'shotel': (53, 63),
       'scheck': (47, 70.5), 'sexit': (54, 74), 'sgate': (46.3, 76.3), 'sydschool': (57.0, 52.5), 'sydapt1': (32, 90), 'sydapt2': (70, 70)}
chk('8 必須の丸の位置は増量前のまま', all((byid[k]['x'], byid[k]['y']) == v for k, v in old.items()), [(k, byid[k]['x'], byid[k]['y']) for k in old if (byid[k]['x'], byid[k]['y']) != old[k]])
xs = [s['x'] for s in sp]; ys = [s['y'] for s in sp]
chk('8 地図を広げない(丸の範囲は増量前と同じ x 27〜70・y 52.5〜90。広げると縦持ちの地図が縮む)', (min(xs), max(xs), min(ys), max(ys)) == (27, 70, 52.5, 90), (min(xs), max(xs), min(ys), max(ys)))
chk('8 寄り道の座標はすべて「推定」と注記', all(byid[k]['anchor'][:2] in ('推定', 'なし') for k in NEWP))
near = [(a, c) for a in NEWP for c in order if a != c and math.hypot((byid[a]['x'] - byid[c]['x']) * 9.2, (byid[a]['y'] - byid[c]['y']) * 16.1) < 75]
chk('8 寄り道の丸はほかの丸から離す(地図の絵の上で75px以上)', not near, near)
from PIL import Image
im = Image.open(os.path.join(ROOT, 'tour/assets/art/sydney-map-bg-v1.png')).convert('RGB'); W, H = im.size
def wet(k):
    x, y = byid[k]['x'], byid[k]['y']
    return any(b_ > r_ + 15 and b_ > g_ for r_, g_, b_ in [im.getpixel((min(W - 1, int((x + dx) * W / 100)), min(H - 1, int((y + dy) * H / 100)))) for dx in (-2, 0, 2) for dy in (-1.5, 0, 1.5)])
chk('8 寄り道の丸を海の上に置かない(地図の絵の色で確かめる)', not [k for k in NEWP if wet(k)], [k for k in NEWP if wet(k)])
chk('8 寄り道のモード opt が地図に渡されている', "onemap_patch(o, 'sydney', dict(ORDER_GROUPS[OM_CODE['sydney']], opt=SXOPT))" in b and 'opt:{p:PLACES_SXOPT' in b)
amb = rd('tour-src/amb236_data.py')
chk('8 寄り道の場所に環境音がある', all("'%s':" % p in amb for p in NEWP))

# ---- 9 絵・声 ----
art = rd('tour-src/art.js'); sg = rd('tour-src/speaker_gender.py')
spk = sorted(set(D[i]['sp'] for i in NEW))
chk('9 新しい話者は19人(1場面に1人)', len(spk) == 19, len(spk))
miss = [s for s in spk if not (re.search(r"\b%s:(\{n:|')" % s, art) and "'syd:%s':" % s in sg)]
chk('9 新しい話者はすべて 絵(art.js npcS)と声の性別(speaker_gender)に登録済み', not miss, miss)
import speaker_gender as SG
gm = [s for s in spk if SG.SPRITE_GENDER[SG.SPEAKER_ART['syd:' + s]][0] != SG.SPEAKER_CODE['syd:' + s][0]]
chk('9 借りている絵の性別と、声の性別が合っている', not gm, gm)
sph = b[b.index('SPS = r"""') + 11:] if 'SPS = r"""' in b else b
pv = dict((k, float(v)) for k, v in re.findall(r'SP\.(s_\w+)=\{pitch:([\d.]+)', b))
newv = [pv.get(s) for s in spk]; oldv = [v for k, v in pv.items() if k not in spk]
chk('9 新しい話者19人のピッチは、たがいにも今までのシドニーの話者とも別の値', None not in newv and len(set(newv)) == len(newv) and not set(newv) & set(oldv), [(s, pv.get(s)) for s in spk])
import voice_data
chk('9 新しい話者は声をいちばん最後に決める(VOL_LAST・VOL_BATCHES。前の増量の話者の声も動かさない)',
    set('syd:' + s for s in spk) <= set(voice_data.VOL_LAST) and set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE)
    and voice_data.VOL_BATCHES and set('syd:' + s for s in spk) == set(voice_data.VOL_BATCHES[0]))
card = rd('tour-src/cardlabel_data.py')
chk('9 cards=1 の番はすべて cardlabel_data にある(番の番号も一致)', all(re.search(r'^%s:%d ' % (i, [k for k, p in enumerate(D[i]['pairs']) if p.get('opts')][0]), card, re.M) for i in NEW))
sid = b[b.index("_SID = {"):]; sid = sid[:sid.index('}')]
amap = dict(re.findall(r"'(\w+)': '(\w+)'", sid))
chk('9 19場面すべてに背景の割り当て(_SID)がある', all(i in amap for i in NEW), [i for i in NEW if i not in amap])
bad = []
for i in NEW:
    aid = amap.get(i, '')
    line = [l for l in art.split('\n') if l.startswith('ART.%s=' % aid)]
    if not line or not re.search(r"\b%s:(\{n:|')" % D[i]['sp'], line[0]): bad.append((i, aid, D[i]['sp']))
chk('9 話し相手の絵は、その場面の背景の npcS に登録されている', not bad, bad)
chk('9 キングとルルは後ろ姿(hall-*-back)', all(re.search(r"lulu:\{n:'hall-lulu-back'.*king:\{n:'hall-king-back'", [l for l in art.split('\n') if l.startswith('ART.%s=' % amap[i])][0]) for i in NEW))
# 2026-12-18 キング「相手も後ろ姿に」: 新しい19人の話し相手も後ろ姿の絵(専用の絵が届くまでは共通の後ろ姿の絵を借りる)
chk('9 新しい話し相手19人も後ろ姿の絵(-back)', all(re.search(r'(?:^|-)back(?:-|$)', SG.SPEAKER_ART['syd:' + s]) for s in spk), [s for s in spk if 'back' not in SG.SPEAKER_ART['syd:' + s]])
nh = art[art.index('var ARTNHEAD='):]; nh = nh[:nh.index('};')]
chk('9 借りた後ろ姿の絵は頭の大きさが登録されている(キングに合わせた大きさで出る)', all("'%s':" % SG.SPEAKER_ART['syd:' + s] in nh for s in spk))
rs = art[art.index('var ART254GAP='):]; rs = rs[:rs.index('\nfunction artSide253')]
js = rs + "\nvar D={king:{x:656,by:884},lulu:{x:520,by:884}};var a=artRS254(D,{n:'w-back-man-dashiki',x:300,by:884}),b=artRS254(D,{n:'w-front-man-dashiki',x:300,by:884});console.log(JSON.stringify([a.x,a.by,b.x,b.by]))"
r = json.loads(subprocess.check_output(['node', '-e', js]).decode())
chk('9 後ろ姿の話し相手も、タスク254の決まりどおり ふたりの斜め奥(少し先)に立つ(前向きの相手と同じ位置)', r[:2] == r[2:] and r[1] < 884, r)
html = rd('tour/sydney/index.html')
chk('9 シドニーのページに19場面と寄り道の地図が入っている', all('"%s"' % i in html for i in NEW) and 'PLACES_SXOPT' in html)

# ---- 10 ほかの都市の登録数 ----
cnt = {}
for k in SG.SPEAKER_ART:
    c = k.split(':')[0]; cnt[c] = cnt.get(c, 0) + 1
BEFORE = {'hnd': 6, 'nbo': 26, 'doh': 29, 'rvn': 29, 'ath': 30, 'rom': 32, 'zur': 30, 'fra': 31, 'lon': 29, 'lis': 30, 'nyc': 30, 'hnl': 28, 'sin': 11, 'bkk': 11}
chk('10 ほかの都市の話者の絵の登録数は増量前と同じか多い(減らさない)', all(cnt.get(c, 0) >= n for c, n in BEFORE.items()), dict((c, (n, cnt.get(c, 0))) for c, n in BEFORE.items() if cnt.get(c, 0) < n))
chk('10 シドニーの話者の絵の登録は 11→30', cnt.get('syd') == 30, cnt.get('syd'))
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
