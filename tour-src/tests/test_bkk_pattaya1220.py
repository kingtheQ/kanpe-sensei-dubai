# -*- coding: utf-8 -*-
"""バンコクの遠出の寄り道「パタヤ」(2026-12-20。7件。キングの実体験 2024年2月)の恒常テスト。使い方: python3 -I tour-src/tests/test_bkk_pattaya1220.py
ブラウザなしで、台本・場所・必須判定・地図・登録・声・時間帯を静的に確かめる(test_bkk_volume1219 と同じやり方)。
  1. パタヤの7場面(両替・トラ・象・川べりのカフェ・ラン島・木の寺院・夕日)がある。バンコクの場面は 36 → 43件
  2. 全部が寄り道: 地図の寄り道1か所(kpattaya。ホテルから枝分かれ)に入り、GROUPS・REQ210・DEP210・BKK_IDS・必須の組に入らない(必須の進行を延ばさない)
  3. 台本: 5往復・選択は1回(cards=1・2択・3番目)・単語5語(本文に出てくる)・英文に日本語なし・ルルは英語だけ・お酒なし
  4. 数字・値段・レートの数字・時刻・営業時間・会社名・アプリ名を台詞に入れない。確かめた形だけ(本人確認・レート表・顔と足にさわらない・桟橋の窓口・全部木・ヘルメット)
  5. キングの実体験: トラと写真(「写真撮りますか」「さわって大丈夫」)・川の中を象で・緑のビーズクッションとスイカジュース・パラソルとエメラルドの海で泳ぐ・木の寺院でヘルメット・ヤシの木の浜ぞいの道の夕日・レート表を見て両替。バンコクからバスでパタヤへつなぐ
  6. 時間帯: トラ・象・ラン島・木の寺院は朝昼、カフェは朝昼夕、夕日は夕方だけ。両替はいつでも(どの時間にも出せる場面がある)。「おやすみ」「今夜」なし
  7. 地図: 丸の範囲は前と同じ・川の上に置かない・ほかの丸から75px以上・新しい道が丸の下を通らない・必須の丸は動かさない
  8. 絵・声: 7人すべて art.js の npcS(その場面の背景)・speaker_gender(後ろ姿の絵を借りる・絵と声の性別が合う)。声は英語で、いちばん最後の組で決める
  9. 登録数: バンコクは 話者30→38(パタヤ7人・空港のバスの係1人)・絵16→16・声の性別20→28。ほかの都市は減らさない
 10. 追加修正(キング 2026-12-20): ホテルはパタヤだけ(キッチン付きの部屋)。到着後は空港からバスでパタヤへ(タクシーと空港電車はキング「外して」で地図から外した)。
     バンコク市内は配車アプリ(Grab)で小回り(地図の船着き場→屋台→ホテルは車)。ピンクのガネーシャだけ時間がかかる遠出。必須の進行は延ばさない(組の数は同じ)
"""
import os, re, sys, math, json, shutil, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

import data, onemap_data, bkk_vol_data, bkk_pty_data as PT
D = dict((x['id'], x) for x in data.D)
NEW = ['bkk_x_pty_exchange', 'bkk_x_pty_tiger', 'bkk_x_pty_elephant', 'bkk_x_pty_cafe', 'bkk_x_pty_larn', 'bkk_x_pty_truth', 'bkk_x_pty_sunset']

# ---- 1 ----
chk('1 パタヤの7場面の台本がある(両替→トラ→象→カフェ→ラン島→木の寺院→夕日)', PT.IDS == NEW and all(i in D for i in NEW))
SKIP = r'^bkk_(sch_|ft$|rv|lvis|cafe242|x_apt_)'
bkk = [x['id'] for x in data.D if x['id'].startswith('bkk_') and not re.search(SKIP, x['id'])]
chk('1 バンコクの場面は 36 → 44件(パタヤ7・空港のパタヤ行きバス1。空港イベント4件は別)', len(bkk) == 44, len(bkk))

# ---- 2 ----
trip = rd('tour-src/trip.js'); b = rd('tour-src/build.py')
g = lambda k: re.search(r'\b%s:(\[\[.*?\]\]),' % k, trip).group(1)
chk('2 必須の組の数は前と同じ(到着3・街3・出発3)。到着の3つめだけ、タクシーか空港電車 → パタヤ行きのバス(キング 2026-12-20)', g('bkk_arr') == "[['bkk_immig1'],['bkk_immig2'],['bkk_arr_bus']]"
    and g('bkk_city') == "[['bkk_street1','bkk_pier_arun'],['bkk_cafe1','bkk_cafe_tomyum','bkk_cafe_curry'],['bkk_hotel1','bkk_hotel_boat','bkk_hotel_pool','bkk_hotel_checkout']]"
    and g('bkk_dep') == "[['bkk_dep_tax1'],['bkk_dep_checkin1'],['bkk_dep_gate1']]")
chk('2 REQ210・DEP210 のバンコクは前と同じ', re.search(r"BKK:\[\s*'bkk_arr'\s*,\s*'bkk_city'\s*\]", trip) is not None and re.search(r"BKK:'bkk_dep'", trip) is not None)
chk('2 7場面は GROUPS のどこにも入らない', not any(i in trip.split('XTRA214')[0] for i in NEW))
chk('2 パタヤの場所は到着が終わるまで開かない(XTRA214。ほかの寄り道と同じ)', re.search(r"\bkpattaya:'BKK'", trip) is not None)
chk('2 BKK_IDS は必須の場所だけから作る(BKXOPT を足さない)', re.search(r"BKK_IDS = \[i for p in BKARR \+ BKCITY \+ BKDEP for i in p\['v'\]\]", b) is not None)
sx = b[b.index('BKXOPT = ['):]; sx = sx[:sx.index('BKK_IDS')]
line = [l for l in sx.split('\n') if "place('kpattaya'" in l]
chk('2 寄り道「パタヤ」に7場面が入っている(2026-12-21 キング「1場面で終わるなら直す」: 行くたびに次の場面(seq)ではなく、▶で行き先を選ぶ場所。選択肢=ホテルと7つ・英語の場所の名前だけ)', len(line) == 1 and "[%s]," % ', '.join("'%s'" % i for i in NEW) in line[0] and 'seq=1' not in line[0]
    and "hub=True, hubMap=1, hubBg='kpattaya'" in b and "menu=[['Hotel', '@khotel'], ['Money exchange', 'bkk_x_pty_exchange'], ['Tiger park', 'bkk_x_pty_tiger'], ['Elephant ride', 'bkk_x_pty_elephant'], ['Riverside cafe', 'bkk_x_pty_cafe']," in b, line)
nb = b[:b.index('BKXOPT = [')]
chk('2 7場面は必須の場所(BKARR・BKCITY・BKDEP)に入らない', not any("'%s'" % i in nb for i in NEW))
chk('2 寄り道の地図のモード opt にのる', "onemap_patch(o, 'bangkok', dict(ORDER_GROUPS[OM_CODE['bangkok']], opt=BKXOPT))" in b)

# ---- 3 ----
def texts(x):
    out = []
    for p in x['pairs']:
        out.append(p['n']); out.append(p['y'].replace('*', ''))
        for o in p.get('opts') or []: out += [o['y'].replace('*', ''), o['rep'][0]]
    return out
def king(x):
    out = []
    for p in x['pairs']:
        if (p.get('cx') or {}).get('sp') == 'lulu': continue
        out.append(p['y'].replace('*', ''))
        for o in p.get('opts') or []: out.append(o['y'].replace('*', ''))
    return out
ok3 = True; info = []
for i in NEW:
    x = D[i]; pr = x['pairs']; ch = [k for k, p in enumerate(pr) if p.get('opts')]
    full_ = ' '.join(texts(x)).lower()
    if len(pr) != 5 or len(ch) != 1 or ch[0] != 2 or len(pr[2]['opts']) != 2 or not pr[2].get('cards') or len(x['words']) != 5 or not (x.get('conv') and x.get('flow2')): ok3 = False; info.append((i, 'shape'))
    for w, jp in x['words']:
        if w.lower() not in full_: ok3 = False; info.append((i, w))
    for t in texts(x):
        if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t): ok3 = False; info.append((i, t[:20]))
chk('3 台本の形(5往復・選択1回2択・3番目・cards=1・単語5語が本文にある・英文に日本語なし)', ok3, info[:6])
chk('3 最後の1往復はルルとキング', all((D[i]['pairs'][4].get('cx') or {}).get('sp') == 'lulu' for i in NEW))
lulu = [p['n'] for i in NEW for p in D[i]['pairs'] if (p.get('cx') or {}).get('sp') == 'lulu']
chk('3 ルルの台詞は英語だけ', len(lulu) == 7 and not any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t) for t in lulu))
ALC = r'\b(beer|ale|lager|pint|wine|cider|gin|cocktail|whisky|whiskey|vodka|rum|champagne|martini|chang|singha|leo|alcohol)\b'
kl = ' '.join(' '.join(king(D[i])) + ' ' + ' '.join(lulu) for i in NEW).lower()
chk('3 キングとルルはお酒を頼まない', not re.search(ALC, kl), re.findall(ALC, kl)[:3])
allw = [w for i in NEW for w, j in D[i]['words']]
old19 = [w for x in data.D if x['id'].startswith('bkk_') and x['id'] not in NEW for w, j in x.get('words', [])]
chk('3 7場面の「今日の語」は場面どうしで重ならない', len(set(allw)) == len(allw), [w for w in allw if allw.count(w) > 1])
low_all = ' '.join(' '.join(texts(D[i])) + ' ' + D[i]['intro'] for i in NEW).lower()
chk('3 「復習」「テスト」の言葉を入れない', not re.search(r'復習|テスト|\breview\b|\btest\b|\bquiz\b', low_all))

# ---- 4 ----
low = ' '.join(' '.join(texts(D[i])) for i in NEW).lower()
for name, pat in [('時刻', r'\b\d{1,2}[:.]\d\d\b|\b\d+\s*(am|pm|a\.m\.|p\.m\.)\b|o\'clock'),
                  ('お金の単位・金額(baht・dollar・yen の数)', r'\bbaht\b|\bdollars?\b|\bcents?\b|£|\$|€|฿|¥'),
                  ('営業時間', r'opening hours|open from|opens at|closes at|closed on|open until|open till'),
                  ('会社名・アプリ名(トラの公園・象・両替・バス・船の会社)', r'\b(grab|bolt|uber|superrich|roong reuang|ttour|tiger park pattaya|nong nooch|bali hai|avani)\b'),
                  ('メール・URL・電話', r'@|https?:|www\.|\.com|\d{3}-\d{3,4}')]:
    chk('4 台詞に入れない: ' + name, not re.search(pat, low), re.findall(pat, low)[:3])
chk('4 台詞に数字を1つも入れない', not re.findall(r'\d', low), re.findall(r'\d', low)[:5])
T = lambda i: ' '.join(texts(D[i])).lower()
chk('4 両替: 渡す前にレート表を見る(店ごとにちがう)・本人確認のパスポート・その場で数える(Western Union・The Nation)',
    all(w in T('bkk_x_pty_exchange') for w in ['rate board', 'different at every shop', 'passport', 'count it here']))
chk('4 トラ: 係がずっとそば・うしろに立つ・背中にそっと・顔と足にはさわらない(Chiang Rai Times)',
    all(w in T('bkk_x_pty_tiger') for w in ['stay with you', 'behind the tiger', 'touch its back, gently', 'do not touch its face or its paws']))
chk('4 ラン島: 帰りの船の切符は桟橋の窓口で(Pattaya Mail)・浜の近くで泳ぐ・船に気をつける', all(w in T('bkk_x_pty_larn') for w in ['booth on the pier', 'swim near the beach', 'watch out for the boats']))
chk('4 木の寺院: 全部が木・今も作業が続く・ヘルメット(TAT News)', all(w in T('bkk_x_pty_truth') for w in ['made of wood', 'still working on it', 'helmet', 'sanctuary of truth']))
chk('4 夕日: 日が海にしずむ(タイ湾)', 'sun goes down into the sea' in T('bkk_x_pty_sunset'))
who = rd('tour-src/who_en.py')
chk('4 話者名(who)は who_en に登録済み', all('"%s":' % D[i]['who'] in who for i in NEW), [D[i]['who'] for i in NEW if '"%s":' % D[i]['who'] not in who])

# ---- 5 キングの実体験 ----
chk('5 実体験: トラと写真(係が「写真撮りますか」「さわって大丈夫」)', all(w in T('bkk_x_pty_tiger') for w in ['take a photo with the tiger', 'you can touch its back']))
chk('5 実体験: 川の中を象に乗って進む・象使いとの会話', D['bkk_x_pty_elephant']['who'] == '象使い' and all(w in T('bkk_x_pty_elephant') for w in ['into the river', 'walks slowly in the river', 'elephant']))
chk('5 実体験: 川べりのカフェ(緑のビーズクッション・スイカジュース・川を眺める)', all(w in T('bkk_x_pty_cafe') for w in ['green cushions', 'watermelon juice', 'the river is the best show']) and 'ビーズクッション' in D['bkk_x_pty_cafe']['intro'])
chk('5 実体験: ラン島(パラソルの下・エメラルドの海で泳ぐ)', all(w in T('bkk_x_pty_larn') for w in ['umbrella', 'emerald', 'swim']) and 'ラン島' in D['bkk_x_pty_larn']['intro'])
chk('5 実体験: サンクチュアリー・オブ・トゥルース(木造の巨大寺院・ヘルメットをかぶって見学)', all(w in T('bkk_x_pty_truth') for w in ['please wear this helmet', 'whole building is made of wood']))
chk('5 実体験: パタヤの夕日(ヤシの木の並ぶ浜ぞいの道)', all(w in T('bkk_x_pty_sunset') for w in ['sunset', 'palm trees', 'beach road']))
chk('5 実体験: 両替所でレート表を見て両替(ホテルがパタヤになったのでパタヤの通り。キング「バンコク市内でも可」)', 'change money' in T('bkk_x_pty_exchange') and 'パタヤの通りの両替所' in D['bkk_x_pty_exchange']['intro'])
chk('5 バンコクからバスでパタヤへつなぐ(空港のパタヤ行きバス→パタヤのホテルでチェックイン→トラはホテルから車で→夕日のあとはホテルへ帰ってキッチンで料理)',
    'to pattaya' in T('bkk_arr_bus') and '空港からバスでパタヤへ' in D['bkk_hotel1']['intro'] and 'ホテルから車で' in D['bkk_x_pty_tiger']['intro'] and 'back to our hotel' in T('bkk_x_pty_sunset')
    and 'bus to pattaya' not in T('bkk_x_pty_exchange'))
chk('5 パクチー抜きのくせ(ジュースでも言ってしまう)', 'no coriander, please' in ' '.join(king(D['bkk_x_pty_cafe'])).lower() and 'no coriander in juice' in T('bkk_x_pty_cafe'))
chk('5 1周目の最後の国で、お寺だけでなく自然と動物も(夕日の場面のしめ)', 'not only temples' in T('bkk_x_pty_sunset') and 'nature' in T('bkk_x_pty_sunset'))

# ---- 6 時間帯 ----
def full(x):
    t = []
    for p in x['pairs']:
        t += [p['n'], p['y'].replace('*', ''), p.get('njp', ''), p.get('yjp', '') or '']
        for o in p.get('opts') or []: t += [o['y'].replace('*', ''), o['rep'][0], o['rep'][1]]
    return ' '.join(t) + ' ' + x['intro']
TIMEW = r'good night|tonight|sleep well|sweet dreams|おやすみ|今夜|今晩'
chk('6 「おやすみ」「今夜」がない・時刻で入れかわる挨拶を使わない', not [i for i in NEW if re.search(TIMEW + r'|\*?good\*? \*?(morning|afternoon|evening)', full(D[i]).lower())])
TO = bkk_vol_data.TODONLY
chk('6 トラ・象・ラン島・木の寺院は朝と昼・カフェは朝昼夕・夕日は夕方だけ・両替はいつでも(TODONLY)',
    all(TO.get(i) == 'md' for i in ['bkk_x_pty_tiger', 'bkk_x_pty_elephant', 'bkk_x_pty_larn', 'bkk_x_pty_truth']) and TO.get('bkk_x_pty_cafe') == 'mde'
    and TO.get('bkk_x_pty_sunset') == 'e' and 'bkk_x_pty_exchange' not in TO)
badt = [i for i in NEW if i not in TO and re.search(TIMEW + r'|\bthis morning\b|this evening|at night|after dark|sunset|夜。|朝。|夜の|朝の|夕方|夕日|夜景|暗くなった', full(D[i]).lower())]
chk('6 時間の決まった場面以外に「朝・夜・夕日」と決めつける言葉がない', not badt, badt)
chk('6 パタヤの場所には、朝・昼・夕方・夜のどれでも出せる場面がある', all(any(s in TO.get(v, 'mden') for v in NEW) for s in 'mden'))
html = rd('tour/bangkok/index.html')
chk('6 バンコクのページの TODONLY にパタヤの6場面が入っている', all('"%s": "%s"' % (i, TO[i]) in html or '"%s":"%s"' % (i, TO[i]) in html for i in PT.TODONLY))
if shutil.which('node'):
    a7 = html.index('window.TODONLY='); end = 'return pool[Math.floor(Math.random()*pool.length)]}'; b7 = html.index(end, a7) + len(end)
    js = ("var window={};var save={seen:{}},lastId=null,slot='n';var TOD={now:function(){return slot}};" + html[a7:b7].replace('TODONLY[i]', 'window.TODONLY[i]') +
          "var P={v:%s,seq:1};" % json.dumps(NEW) +
          "function at(s,seen){slot=s;save.seen=seen;return pickV(P)}"
          "var E={bkk_x_pty_exchange:1};"
          "console.log(JSON.stringify({m0:at('m',{}),n0:at('n',{}),m1:at('m',E),d2:at('d',{bkk_x_pty_exchange:1,bkk_x_pty_tiger:1}),e1:at('e',E),"
          "e2:at('e',{bkk_x_pty_exchange:1,bkk_x_pty_cafe:1}),n1:at('n',E),d6:at('d',{bkk_x_pty_exchange:1,bkk_x_pty_tiger:1,bkk_x_pty_elephant:1,bkk_x_pty_cafe:1,bkk_x_pty_larn:1,bkk_x_pty_truth:1})}))")
    r = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    chk('6 (node で実行) 1回目はいつでも両替。朝の2回目=トラ・昼の3回目=象・夕方の2回目=カフェ・夕方の3回目=夕日・夜は両替のまま・昼に6つ見たあとは両替にもどる(夕日は夕方だけ)',
        r == {'m0': 'bkk_x_pty_exchange', 'n0': 'bkk_x_pty_exchange', 'm1': 'bkk_x_pty_tiger', 'd2': 'bkk_x_pty_elephant', 'e1': 'bkk_x_pty_cafe',
              'e2': 'bkk_x_pty_sunset', 'n1': 'bkk_x_pty_exchange', 'd6': 'bkk_x_pty_exchange'}, r)

# ---- 7 地図 ----
sp = onemap_data.SPOTS['bangkok']; byid = dict((s['id'], s) for s in sp); order = [s['id'] for s in sp]
k = byid.get('kpattaya')
chk('7 地図にパタヤの丸がある(ホテルから枝分かれ・ホテルより後ろ・いちばん最後に足す)', k is not None and k.get('branch') == 'khotel' and order.index('khotel') < order.index('kpattaya') and order[-1] == 'kpattaya')
chk('7 座標は「推定」と注記', k['anchor'][:2] == '推定')
old = {'kimm1': (84, 43.5), 'kimm2': (84, 49.5), 'ktaxi': (84, 55.5), 'kpier': (40, 22), 'kcafe': (31, 31.5), 'khotel': (64, 72), 'kdtax': (84, 19.5), 'kdcheck': (84, 25.5), 'kdgate': (84, 31.5),
       'bkkschool': (30.0, 44.5), 'bkkapt1': (70, 61.5), 'kwat': (30, 18), 'kmassage': (40, 40.5), 'kganesha': (80, 85.5), 'kgrab': (50, 31.5), 'kdep': (84, 37.5)}   # 2026-12-21 キング「上半分に札が密集して道と重なり、下半分が空いている」「ホテルはパタヤ側へ」で置き直した位置(ここから動かさない)
chk('7 丸の位置は 2026-12-21 に置き直した位置のまま', all((byid[i]['x'], byid[i]['y']) == v for i, v in old.items()), [(i, byid[i]['x'], byid[i]['y']) for i in old if (byid[i]['x'], byid[i]['y']) != old[i]])
xs = [s['x'] for s in sp] + [q[0] for q in onemap_data.EXT.get('bangkok', [])]; ys = [s['y'] for s in sp] + [q[1] for q in onemap_data.EXT.get('bangkok', [])]   # 2026-12-20: 丸をなくした出発前の出来事も、地図の枠(EXT)に入る
chk('7 丸の範囲は x 30〜84・y 18〜88(2026-12-21 の置き直し。縦持ちの画面では地図の絵が縦いっぱいに見えるので、この幅 54%+余白は見える幅 約83%に収まり、地図は縮まない)', (min(xs), max(xs), min(ys), max(ys)) == (30, 84, 18, 88), (min(xs), max(xs), min(ys), max(ys)))
near = [(c, round(math.hypot((k['x'] - byid[c]['x']) * 9.2, (k['y'] - byid[c]['y']) * 16.1))) for c in order if c != 'kpattaya' and math.hypot((k['x'] - byid[c]['x']) * 9.2, (k['y'] - byid[c]['y']) * 16.1) < 75]
chk('7 パタヤの丸はほかの丸から離す(地図の絵の上で75px以上)', not near, near)
from PIL import Image
im = Image.open(os.path.join(ROOT, 'tour/assets/art/bangkok-map-bg-v1.png')).convert('RGB'); W, H = im.size
wet = any(b_ > r_ + 15 and b_ > g_ for r_, g_, b_ in [im.getpixel((min(W - 1, int((k['x'] + dx) * W / 100)), min(H - 1, int((k['y'] + dy) * H / 100)))) for dx in (-2, 0, 2) for dy in (-1.5, 0, 1.5)])
chk('7 パタヤの丸を川の上に置かない(地図の絵の色で確かめる)', not wet)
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
        r_ = 15 * ns['view_k'](list(pos.values()) + [(q[0] * 920 / 100, q[1] * 1610 / 100) for q in onemap_data.EXT.get('bangkok', [])], w, h, 'bangkok')   # 2026-12-20: 地図の枠は丸をなくした所(EXT)も入れて決まる(onemap.js の view)
        for ia, ib, P in segs:
            for q, sid in enumerate(order):
                if q in (ia, ib): continue
                if min(math.hypot(x - pos[sid][0], y - pos[sid][1]) for x, y in P) < r_: out.add('%s-%s/%s %dx%d' % (order[ia], order[ib], sid, w, h))
    return out
newu = unders(sp) - unders([s for s in sp if s['id'] != 'kpattaya'])
chk('7 パタヤを足しても、道が丸の下を通る所は増えない(6つの画面サイズ)', not newu, sorted(newu)[:4])
amb = rd('tour-src/amb236_data.py')
chk('7 パタヤの場所に環境音がある', "'kpattaya':" in amb)

# ---- 8 絵・声 ----
art = rd('tour-src/art.js')
import speaker_gender as SG
spk = [D[i]['sp'] for i in NEW]
chk('8 話し相手は7人(1場面に1人・ほかの場面と重ならない)', len(set(spk)) == 7 and not [x for x in data.D if x['id'].startswith('bkk_') and x['id'] not in NEW and x.get('sp') in spk])
chk('8 7人すべて speaker_gender に絵と声の性別がある', all('bkk:' + s in SG.SPEAKER_ART and 'bkk:' + s in SG.SPEAKER_CODE for s in spk))
chk('8 借りている絵の性別と、声の性別が合っている', all(SG.SPRITE_GENDER[SG.SPEAKER_ART['bkk:' + s]][0] == SG.SPEAKER_CODE['bkk:' + s][0] for s in spk))
chk('8 2026-12-21 専用の絵が届いた6人は素材パックの正面の絵(n1221h…。キング「店員・話し相手は正面のまま」)・まだ絵の無い1人(浜ぞいの道の人)だけ後ろ姿の絵を借りる', sorted(x for x in spk if SG.SPEAKER_ART['bkk:' + x].endswith('-back')) == ['b_psunset'] and all(SG.SPEAKER_ART['bkk:' + x].startswith('n1221h') for x in spk if x != 'b_psunset'), [(x, SG.SPEAKER_ART['bkk:' + x]) for x in spk])
chk('8 借りる絵のファイルがある', all(os.path.exists(os.path.join(ROOT, 'tour/assets/art/npc', SG.SPEAKER_ART['bkk:' + s] + '.png')) for s in spk))
sid = b[b.index("_BID = {"):]; sid = sid[:sid.index('}')]
amap = dict(re.findall(r"'(\w+)': '(\w+)'", sid))
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art')); import gen_bkkpty_art1221 as _BP
amap.update({e[2]: e[0] for e in _BP.E if e[0] != 'ptygrab'})   # 2026-12-21 バンコク・パタヤの完成背景26枚: 場面→絵は gen_bkkpty_art1221.py の表から(build.py も同じ表を読む)
bad = []
for i in NEW:
    ln = [l for l in art.split('\n') if l.startswith('ART.%s=' % amap.get(i, '?'))]
    if not ln or not re.search(r"\b%s:(?:\{n:)?'%s'" % (D[i]['sp'], SG.SPEAKER_ART['bkk:' + D[i]['sp']]), ln[0]) or not re.search(r"lulu:\{n:'(?:hall|tk)-lulu-back'.*king:\{n:'(?:hall|tk)-king-back'", ln[0]): bad.append(i)
chk('8 7場面すべてに背景の割り当て(_BID)があり、話し相手の絵がその背景の npcS にある・キングとルルは後ろ姿', not bad, bad)
pv = dict((kk, float(v)) for kk, v in re.findall(r'SP\.(b_\w+)=\{pitch:([\d.]+)', b[b.index('SPBK = r"""'):b.index('BGBK = r"""')]))
newv = [pv.get(s) for s in spk]; oldv = [v for kk, v in pv.items() if kk not in spk]
chk('8 7人のピッチは、たがいにも今までのバンコクの話者とも別の値', None not in newv and len(set(newv)) == 7 and not set(newv) & set(oldv), newv)
import voice_data
chk('8 7人の声は最後から2つめの組・空港のバスの係はいちばん最後の組で決める(前の話者の声を玉突きで動かさない)', set('bkk:' + s for s in spk) == set(voice_data.VOL_BATCHES[-2]) and set(voice_data.VOL_BATCHES[-1]) == {'bkk:b_pbus'}
    and set('bkk:' + s for s in spk + ['b_pbus']) <= set(voice_data.VOL_LAST) <= set(voice_data.VOL_LATE))
az = json.loads(re.search(r'AZV_MAP=(\{.*?\});', html).group(1))['sp']
mine = dict((kk, v) for kk, v in az.items() if kk.startswith('bkk:') and kk.split(':')[-1] in spk)
chk('8 7人の声はすべて英語の声(en-)', len(mine) == 7 and all(str(v).startswith('en-') for v in mine.values()), mine)
card = rd('tour-src/cardlabel_data.py')
chk('8 選択カード(cardlabel_data)が7場面ともある(番の番号も一致)', all(re.search(r'^%s:2 ' % i, card, re.M) for i in NEW))
chk('8 バンコクのページに7場面が入っている', all('"%s"' % i in html for i in NEW))

# ---- 9 登録数 ----
cnt = {}; arts = {}; codes = {}
for kk, v in SG.SPEAKER_ART.items():
    c = kk.split(':')[0]; cnt[c] = cnt.get(c, 0) + 1; arts.setdefault(c, set()).add(v)
for kk in SG.SPEAKER_CODE:
    c = kk.split(':')[0]; codes[c] = codes.get(c, 0) + 1
# 追加の直前(main c039a78)の数: (話者, 絵の種類, 声の性別の登録)
# 2026-12-22: 羽田の保安検査・出国審査は専用の絵が届き(e4d6162d)、性別は絵の登録(SPRITE_GENDER)から決まるので SPEAKER_CODE は 7→5。下で2人の性別が残っていることを確かめる
BEFORE = {'ath': (30, 25, 22), 'doh': (29, 20, 23), 'fra': (31, 31, 21), 'hnd': (6, 3, 5), 'hnl': (28, 19, 19), 'lis': (30, 30, 21), 'lon': (29, 29, 20),
          'nbo': (26, 26, 10), 'nyc': (30, 30, 21), 'rom': (32, 28, 26), 'rvn': (29, 27, 24), 'sin': (30, 30, 20), 'syd': (30, 30, 20), 'zur': (30, 30, 20)}
assert all(SG.SPRITE_GENDER.get(SG.SPEAKER_ART.get(k)) for k in ('hnd:sec_n1', 'hnd:officer')), '羽田の2人の性別が無い'
less = dict((c, (n, (cnt.get(c, 0), len(arts.get(c, ())), codes.get(c, 0)))) for c, n in BEFORE.items() if cnt.get(c, 0) < n[0] or len(arts.get(c, ())) < n[1] or codes.get(c, 0) < n[2])
chk('9 ほかの都市の話者・絵・声の性別の登録数は前と同じか多い(減らさない)', not less, less)
chk('9 バンコクの登録は 話者30→38・絵16→37(2026-12-21 素材パックの専用の絵24人ぶん。減っていない)・声の性別20→28', (cnt.get('bkk'), len(arts.get('bkk', ())), codes.get('bkk')) == (38, 37, 28), (cnt.get('bkk'), len(arts.get('bkk', ())), codes.get('bkk')))
chk('9 友達の話者(fr_*)は 26人のまま', sum(1 for kk in SG.SPEAKER_ART if kk.startswith('fr_')) == 26)

# ---- 10 追加修正(キング 2026-12-20) ----
B = D['bkk_arr_bus']
chk('10 空港のパタヤ行きバスの場面(5往復・選択1回2択・3番目・単語5語・英語・数字なし)', len(B['pairs']) == 5 and [k for k, p in enumerate(B['pairs']) if p.get('opts')] == [2] and len(B['pairs'][2]['opts']) == 2
    and len(B['words']) == 5 and all(w.lower() in ' '.join(texts(B)).lower() for w, j in B['words']) and not re.findall(r'\d', ' '.join(texts(B))) and not any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t) for t in texts(B)))
chk('10 バスは本館1階・8番の出口から(AOT公式)。時刻・料金は言わない', all(w in T('bkk_arr_bus') for w in ['gate eight', 'on this floor', 'pattaya']) and not re.search(r'baht|\$|o\'clock', T('bkk_arr_bus')))
kt = [l for l in b.split('\n') if "place('ktaxi'" in l][0].split('#')[0]
chk('10 空港の乗り場はパタヤ行きのバスだけ(キング「タクシーと空港電車は外して」。▶の選択をやめた)', "['bkk_arr_bus'])" in kt and 'hub=' not in kt and 'bkk_taxi1' not in kt and 'bkk_rail1' not in kt
    and not [l for l in b[:b.index('BKK_IDS')].split('\n') if re.match(r"\s*place\('k", l) and ('bkk_taxi1' in l.split('#')[0] or 'bkk_rail1' in l.split('#')[0])])
chk('10 タクシーと空港電車の台本と話者の登録は残す(地図からは行かない)', 'bkk_taxi1' in D and 'bkk_rail1' in D and all(('bkk:' + s) in SG.SPEAKER_ART for s in ['b_tguide', 'b_driver', 'b_rail']))
import stalk_trouble
chk('10 空港の乗り場の「2回目のトラブル」もバスの場面(空港電車のカードの話はやめた)', [x for x in stalk_trouble.SCENES['bkk'] if x['k'] == 't4'][0]['base'] == 'bkk_arr_bus')
import tod_data
chk('10 時間の表(ktaxi)はバスだけ', list(tod_data.HUB_TABLES['ktaxi']) == ['bkk_arr_bus'])
chk('10 地図: 乗り場からはバスでパタヤのホテルへ(rb のバス)・船着き場→屋台→ホテルは配車アプリの車', byid['ktaxi'].get('ride') == 'bus' and not byid['ktaxi'].get('rb') and byid['kpier'].get('ride') == 'taxi' and byid['kcafe'].get('ride') == 'taxi')
H = ' '.join(T(i) for i in ['bkk_hotel1', 'bkk_hotel_boat', 'bkk_hotel_pool', 'bkk_hotel_checkout'])
chk('10 ホテルはパタヤだけ(キッチン付きの部屋・ホテル名なし・川や屋上の話なし)', 'pattaya' in T('bkk_hotel1') and 'kitchen' in T('bkk_hotel1') and 'kitchen' in T('bkk_hotel_boat') and 'kitchen' in T('bkk_hotel_checkout')
    and not re.search(r'avani|chao phraya|river view|rooftop|skytrain|shuttle boat', H))
allbkk = ' '.join(json.dumps(x.get('pairs'), ensure_ascii=False) for x in data.D if x['id'].startswith('bkk_')).lower()
chk('10 バンコクの台詞のどこにも前のホテル名(Avani)がない', 'avani' not in allbkk)
chk('10 配車アプリ(Grab)は街の小回り(空港ではなく、街の移動・ちょっとの移動・渋滞の運転手。背景は1往復目=街の道 bkgrab0・2往復目から=2026-12-20 v4 のGrab車内 ptygrab)', amap.get('bkk_x_arr_grab') == 'bkgrab0' and "return (S&&S.go1217&&i>=1)?'ptygrab':'bkgrab0'" in b and 'short ride' in T('bkk_x_arr_grab') and 'every day, the same' in T('bkk_x_arr_grab')
    and 'Grab' in D['bkk_street1']['intro'] and 'Grab' in [l for l in b.split('\n') if "place('kgrab'" in l][0])
chk('10 ピンクのガネーシャだけ「時間がかかる遠出」・パタヤは遠出ではない(ホテルの町)', '時間がかかる' in [l for l in b.split('\n') if "place('kganesha'" in l][0] and "place('kpattaya', 'パタヤ'," in b and 'パタヤ(遠出)' not in b)
chk('10 空港のバスの係は後ろ姿の絵(到着の背景の npcS)・声は英語', SG.SPEAKER_ART.get('bkk:b_pbus', '').endswith('-back') and re.search(r"b_pbus:\{n:'ca-back'", [l for l in art.split('\n') if l.startswith('ART.bkktaxi=')][0]) is not None
    and str(az.get('bkk:b_pbus', '')).startswith('en-'))
# 外したタクシーと空港電車: 声は外す前のまま(声を決める並びにだけ残す)・点検モードの変更点チェックは「直接は開けない」
import voice_data as _VD
chk('10 声: 外したタクシーと空港電車は、声を決める並びでバスのすぐ後ろに残す(ほかの話者の声が玉突きで変わらない)', _VD.VOICE_KEEP_AFTER.get('bkk_arr_bus') == ['bkk_taxi1', 'bkk_rail1'])
_c149 = rd('tour-src/chk149_data.js')
chk('10 点検モードの変更点チェック: タクシーと空港電車の行は「直接は開けない」(k none と理由)', all(re.search(r'\{"v":"%s"[^}]*"k":"none","why":"[^"]*外して' % v, _c149) for v in ['bkk_taxi1', 'bkk_rail1']))
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
