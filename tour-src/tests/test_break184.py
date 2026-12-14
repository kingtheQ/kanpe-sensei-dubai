# -*- coding: utf-8 -*-
"""タスク184(後半10都市の型破り)の恒常テスト。使い方: python3 tour-src/tests/test_break184.py
 A. 条件の表(break184_data.py): 場面がある・種類と印が合う・カンペなしはカードの番に付けない・同じ型の2回目以降は必ず条件が1つある
 B. 台本: 5往復・カード1回のまま／街でしかできないことの場面／自分の台詞の長さの坂(街3＋出発3の平均音節が旅の順に下がらない)／
    都市ごとの話し方(決まり文句)が残っている／くり返しの文を自分が言う場面
 C. 生成物: 各都市ページの台本(TOURDLG)に 早口(fast)・カンペなし(nk)の印が表どおり入る・グアム/ドバイ編は変わらない
 D. ブラウザ(ヘッドレス・390x780・チェックモード): カンペなしの番の見え方と流れ(お手本→言う／1回つまずくとカンペが出る)・
    「こえを ださない モード」と音声認識のないブラウザでは使わない・早口の番の読み上げの速さ・吹き出しを押すとふつうの速さ
マイク・実機の聞こえ方(早口の速さが適切か)は確認できない(このテストの音声認識と声は偽物)。"""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright
import cmudict
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
import data, break184_data as B
SC = {x['id']: x for x in data.D}
PAGE = {'rom': 'rome', 'zur': 'zurich', 'fra': 'frankfurt', 'lon': 'london', 'lis': 'lisbon', 'nyc': 'newyork', 'hnl': 'honolulu', 'syd': 'sydney', 'sin': 'singapore', 'bkk': 'bangkok'}
# 街の3場面＋出発の3場面(都市ごと)。坂と「同じ型」の対象
CITY = {'rom': ['rom_cafe1', 'rom_shop1', 'rom_hotel1'], 'zur': ['zur_cafe1', 'zur_shop1', 'zur_hotel1'], 'fra': ['fra_cafe1', 'fra_shop1', 'fra_hotel1'],
        'lon': ['lon_cafe1', 'lon_shop1', 'lon_hotel1'], 'lis': ['lis_cafe1', 'lis_shop1', 'lis_hotel1'], 'nyc': ['nyc_cafe1', 'nyc_shop1', 'nyc_hotel1'],
        'hnl': ['hnl_cafe1', 'hnl_shop1', 'hnl_hotel1'], 'syd': ['syd_cafe1', 'syd_shop1', 'syd_hotel1'], 'sin': ['sin_hawker1', 'sin_street1', 'sin_hotel1'],
        'bkk': ['bkk_street1', 'bkk_cafe1', 'bkk_hotel1']}
DEP = {'rom': ['rom_dep_ticket1', 'rom_dep_platform1', 'rom_dep_train1'], 'zur': ['zur_dep_board1', 'zur_dep_ticket1', 'zur_dep_train1'],
       'fra': ['fra_dep_board1', 'fra_dep_ticket1', 'fra_dep_train1'], 'lon': ['lon_dep_board1', 'lon_dep_ticket1', 'lon_dep_gate1'],
       'lis': ['lis_dep_checkin1', 'lis_dep_exit1', 'lis_dep_gate1'], 'nyc': ['nyc_dep_board1', 'nyc_dep_ticket1', 'nyc_dep_gate1'],
       'hnl': ['hnl_dep_board1', 'hnl_dep_ticket1', 'hnl_dep_gate1'], 'syd': ['syd_dep_checkin1', 'syd_dep_exit1', 'syd_dep_gate1'],
       'sin': ['sin_dep_checkin1', 'sin_dep_board1', 'sin_dep_gate1'], 'bkk': ['bkk_dep_tax1', 'bkk_dep_checkin1', 'bkk_dep_gate1']}
ALL60 = [v for c in B.ORDER for v in CITY[c] + DEP[c]]
def lines(x):   # 相手の台詞(分かれ目のあとの一言も)と自分の台詞
    n, y = [], []
    for p in x['pairs']:
        n.append(p['n'])
        if p.get('opts'):
            y += [o['y'] for o in p['opts']]; n += [o['rep'][0] for o in p['opts'] if o.get('rep')]
        else: y.append(p['y'])
    return [s.replace('*', '') for s in n], [s.replace('*', '') for s in y]
TXT = {v: ' '.join(sum(lines(SC[v]), [])) for v in ALL60}
NPC = {v: ' '.join(lines(SC[v])[0]) for v in ALL60}
OWN = {v: ' '.join(lines(SC[v])[1]) for v in ALL60}

# ---------- A. 条件の表 ----------
chk('A: 表の場面はすべて台本にある・同じ場面が2回ない', all(c['id'] in SC for c in B.COND) and len(B.BY_ID) == len(B.COND), len(B.COND))
chk('A: 種類は6つのどれか', all(c['kind'] in B.KINDJP for c in B.COND), sorted(set(c['kind'] for c in B.COND)))
chk('A: 早口(fast)の場面だけに速さがあり、ふつう(.95)より速く 1.3 以下', all((c['kind'] == 'fast') == bool(c['fast']) and (not c['fast'] or .95 < c['fast'] <= 1.3) for c in B.COND))
chk('A: カンペなし(nokanpe)の場面だけに番の指定があり、カードの番には付けていない',
    all((c['kind'] == 'nokanpe') == bool(c['nk']) and all(not SC[c['id']]['pairs'][i].get('opts') for i in c['nk']) for c in B.COND))
chk('A: 表の印が台本に入っている(fast は全部の番・nk は指定の番だけ)',
    all(all(p.get('fast') == c['fast'] for p in SC[c['id']]['pairs']) if c['fast'] else not any(p.get('fast') for p in SC[c['id']]['pairs']) for c in B.COND)
    and all([i for i, p in enumerate(SC[c['id']]['pairs']) if p.get('nk')] == sorted(c['nk']) for c in B.COND))
other = [x['id'] for x in data.D if x['id'] not in B.BY_ID and any(p.get('fast') or p.get('nk') for p in x.get('pairs', []) if isinstance(p, dict))]
chk('A: 表にない場面には印が付いていない(アテネまでの都市・到着の場面は今までどおり)', not other, other[:5])
# 同じ型: ホテル・みやげ屋・出発(切符/チェックイン・案内板・3つめ)。1回目(原型)と、その街だけの手続きは除く
BASE = ['rom_shop1', 'rom_dep_ticket1', 'rom_dep_platform1', 'rom_dep_train1']   # 原型(ローマ=鉄道の出発の1回目・みやげ屋の2回目)
ONLY = ['lis_dep_exit1', 'lis_dep_gate1', 'bkk_dep_tax1', 'sin_hawker1', 'sin_street1', 'bkk_street1', 'bkk_cafe1']   # その街だけの手続き・元から街でしかできないこと・屋台
same = [v for v in ALL60 if v not in BASE + ONLY]
miss = [v for v in same if v not in B.BY_ID]
chk('A: 同じ型の場面(ホテル・みやげ屋・出発)と差し替えた街の場面 %d 本すべてに、条件が1つある' % len(same), not miss and len(same) == len(B.COND), miss)
kinds = {}
for c in B.COND: kinds.setdefault(c['kind'], []).append(c['id'])
print('  種類ごとの数:', {B.KINDJP[k]: len(v) for k, v in kinds.items()})
chk('A: 6種類すべてを使っている・どの都市も2種類以上(旅の最後のバンコクだけは、カンペなしで通す)', len(kinds) == 6 and all(len(set(B.BY_ID[v]['kind'] for v in CITY[c] + DEP[c] if v in B.BY_ID)) >= 2 for c in B.ORDER if c != 'bkk')
    and set(B.BY_ID[v]['kind'] for v in CITY['bkk'] + DEP['bkk'] if v in B.BY_ID) == {'nokanpe'})
chk('A: 早口は、早口の土地柄の都市だけ(ロンドン・ニューヨーク・シンガポール)', sorted(set(v[:3] for v in kinds['fast'])) == ['lon', 'nyc', 'sin'])

# ---------- B. 台本 ----------
for v in ALL60:
    x = SC[v]; f = [p for p in x['pairs'] if p.get('opts')]
    if not (len(x['pairs']) == 5 and x.get('flow2') == 1 and x.get('conv') == 1 and len(x['words']) == 5 and len(f) == 1 and f[0].get('cards') == 1 and len(f[0]['opts']) == 2):
        chk('B %s: 5往復・語5つ・選択は1回(カード式・2択)' % v, False)
chk('B: 60場面すべて 5往復・語5つ・選択は1回(カード式・2択)のまま', not [b for b in bad if b.startswith('B ')])
chk('B: 台詞に数字(0-9)・通貨記号・%がない(バンコクの SAT-1 を除く)', not re.search(r'[0-9€$£%]', ' '.join(TXT.values()).replace('SAT-1', '')))
# 街でしかできないこと(差し替えた8場面＋元からある2場面)
UNIQ = {'rom_cafe1': ['ticket for the colosseum', 'there is a time on it', 'your name is on the ticket', 'passport'],
        'zur_cafe1': ['fountains', 'you can drink it', 'free', 'zurich is an expensive city'],
        'fra_cafe1': ['lady justice', 'scale', 'sword', 'her eyes are open', 'built again'],
        'lon_cafe1': ['street performers', 'free to watch', 'coins in the hat'],
        'lis_cafe1': ['tram twenty-eight', 'pay the driver in cash', 'card from the metro', 'bag in front of you'],
        'nyc_cafe1': ['broadway show', 'under the red steps', 'same-day', 'look at the board'],
        'hnl_cafe1': ['diamond head', 'visitors need a reservation', 'water, a hat, and good shoes'],
        'syd_cafe1': ['ferry', 'opera house', 'tap your card'],
        'sin_street1': ['merlion', 'take our photo'], 'bkk_street1': ['wat arun', 'ferry']}
for v, ws in UNIQ.items():
    chk('B %s: その街でしかできないことの場面' % v, all(w in TXT[v].lower() for w in ws), [w for w in ws if w not in TXT[v].lower()])
chk('B: どの都市にも、街でしかできないことの場面が1つ以上ある', all(any(v in UNIQ for v in CITY[c]) for c in B.ORDER))
chk('B: 差し替えた場面に、実在の店名・売り場の名前・値段の数字を入れていない', not re.search(r'\b(tkts|carris|opal|navegante|euros?|dollars?|pounds?)\b', ' '.join(TXT[v] for v in UNIQ).lower()))
# 自分の台詞の長さの坂
CM = cmudict.dict()
def syl_word(w):
    w = re.sub(r"[^a-z']", '', w.lower().replace('’', "'"))
    if not w: return 0
    for k in (w, w.replace("'", '')):
        if k in CM: return min(sum(1 for ph in pr if ph[-1].isdigit()) for pr in CM[k])
    g = re.findall(r'[aeiouy]+', w); n = len(g)
    if w.endswith('e') and not w.endswith('le') and n > 1: n -= 1
    return max(1, n)
def syl(s): return sum(syl_word(t) for t in re.split(r'[\s\-]+', s))
def own_mean(vs):   # 番ごとの音節数(カードの番は選択肢の平均)の平均
    a = []
    for v in vs:
        for p in SC[v]['pairs']:
            ys = [o['y'] for o in p['opts']] if p.get('opts') else [p['y']]
            a.append(sum(syl(y.replace('*', '')) for y in ys) / len(ys))
    return sum(a) / len(a)
slope = [round(own_mean(CITY[c] + DEP[c]), 2) for c in B.ORDER]
print('  自分の台詞の平均音節(街3＋出発3・旅の順):', dict(zip(B.ORDER, slope)))
chk('B: 自分の台詞の長さは、旅の順に下がらない(街3＋出発3の平均音節)', all(b >= a for a, b in zip(slope, slope[1:])), slope)
chk('B: 坂はゆるやか(となりの都市との差は 1 音節以内)・ローマからバンコクまでで 2 音節以上のびる', all(b - a <= 1.0 for a, b in zip(slope, slope[1:])) and slope[-1] - slope[0] >= 2.0, round(slope[-1] - slope[0], 2))
ath = round(own_mean(['ath_cafe1', 'ath_shop1', 'ath_hotel1', 'ath_checkin1', 'ath_depimmig1', 'ath_gate1']), 2)
chk('B: 原型のアテネ(%.2f)より、ローマ以降はどの都市も長い' % ath, all(s > ath for s in slope))
longest = max((len(y.split()), v) for v in ALL60 for y in lines(SC[v])[1])
chk('B: 自分の台詞は1つ 19語まで(カンペの枠に入る長さ)', longest[0] <= 19, longest)
# 都市ごとの話し方(177レビューが一番の強みと評した点)が残っている
TEN = dict((c, [x for x in data.D if re.match(r'%s_(?!ev_|ltfront)' % c, x['id']) and x.get('pairs')]) for c in B.ORDER)   # 都市の本編の場面(到着・街・出発。割りこみ・手紙のフロントは除く)
ALLTXT = {c: ' '.join(' '.join(lines(x)[0]) for x in TEN[c]).lower() for c in B.ORDER}
# 数は、タスク184 の前(main 26b35c8)の台本で数えた回数。これより減っていないことを確かめる(薄めない)
VOICE = {'rom': [('gelato is happiness', 1), ('my friend', 18), ('ciao', 11), ('bellissimo', 2)],
         'zur': [('trains here leave on time', 3), ('zurich is an expensive city', 1), ('it is a swiss watch, so it is not cheap', 1), ('grüezi', 3)],
         'fra': [('first,', 6), ('second,', 5), ('third,', 3), ('there is no train to london from here', 1)],
         'lon': [('next, please', 8), ('make it quick', 1), ('mind ', 3), ('keep it quick', 1)],
         'lis': [('no hurry', 5), ('but it moves', 3), ('take your time', 2)],
         'nyc': [('you got it', 2), ('hey', 7), ('sure thing', 1), ('saying it is better than hiding it', 1)],
         'hnl': [('aloha', 11), ('mahalo', 1), ('no rush', 2), ('take your time', 4)],
         'syd': [("g'day", 5), ('no worries', 8), ('mate', 1), ('but you told me, so no problem at all', 1)],
         'sin': [('can!', 2), ('please', 17)], 'bkk': [('stamp first, bags second', 1), ('hello, hello', 2), ('any questions', 9)]}
for c, ws in VOICE.items():
    got = [(w, ALLTXT[c].count(w)) for w, n in ws]
    chk('B %s: 土地の話し方の決まり文句が残っている' % B.CITYJP[c], all(ALLTXT[c].count(w) >= n for w, n in ws), got)
# 先回り・入れかえ・先に言う: 台本にその形がある
AHEAD = {'rom_hotel1': 'now you ask me about breakfast', 'zur_shop1': 'you will ask the price now', 'zur_dep_ticket1': 'i know your question already', 'fra_hotel1': 'every guest asks, so i say it now',
         'fra_dep_board1': 'you are looking for london on the board', 'lon_dep_ticket1': 'before you ask', 'lis_shop1': 'let me guess', 'hnl_shop1': 'you want to know the price',
         'sin_dep_board1': 'it is not on the board yet. am i right'}
chk('B: 相手が先回りする場面(9本)に、先回りの台詞がある', all(w in NPC[v].lower() for v, w in AHEAD.items()) and sorted(AHEAD) == sorted(kinds['ahead']), [v for v, w in AHEAD.items() if w not in NPC[v].lower()])
chk('B: 立場の入れかえ: シドニーのみやげ屋で、くり返し聞いた「値段は小さなタグに」を自分が言う', 'the price is on the little tag' in OWN['syd_shop1'].lower() and 'you are the shopkeeper' in NPC['syd_shop1'].lower())
chk('B: 立場の入れかえ: ホノルルの案内板で、案内係の決まり文句(同じ行・もう一度見る)を自分が言う',
    'the gate is on the same line' in OWN['hnl_dep_board1'].lower() and 'because the gate can change' in OWN['hnl_dep_board1'].lower() and 'then you tell me' in NPC['hnl_dep_board1'].lower())
LEAD = {'hnl_hotel1': 'here are my passport and my card', 'hnl_dep_gate1': 'i can keep my shoes on, right', 'syd_dep_checkin1': 'here are our passports and our ticket', 'sin_dep_gate1': 'my laptop goes in a separate tray, right'}
chk('B: 自分が先に言う場面(4本)は、最初の番で、聞かれる前に自分から言う', all(w in SC[v]['pairs'][0]['y'].replace('*', '').lower() for v, w in LEAD.items()) and sorted(LEAD) == sorted(kinds['lead']))
REP = ['what time is breakfast tomorrow', 'can we fly with this ticket', 'do you have a smaller one', 'is this our seat', 'which platform is the train to']
nkown = ' '.join(SC[c['id']]['pairs'][i]['y'].replace('*', '') for c in B.COND for i in c['nk']).lower()
chk('B: カンペなしの番には、前の都市で言った文(朝食・この券で乗れますか・小さいの・席・何番ホーム)が入っている', all(w in nkown for w in REP), [w for w in REP if w not in nkown])

# ---------- C. 生成物 ----------
def dlg(page):
    src = open(os.path.join(ROOT, 'tour', page, 'index.html'), encoding='utf-8').read()
    i = src.index('var TOURDLG='); j = src.index(';\nfor(var _k in TOURDLG)', i)
    return src, json.loads(src[i + len('var TOURDLG='):j])
okc = []
for c in B.ORDER:
    src, d = dlg(PAGE[c])
    for cd in [x for x in B.COND if x['id'].startswith(c + '_')]:
        L = d[cd['id']]['lines']; ns = L[0::2]; ys = L[1::2]
        okc.append(([n.get('fast') for n in ns] == [cd['fast']] * 5 if cd['fast'] else not any('fast' in n for n in ns)) and [i for i, y in enumerate(ys) if y.get('nk')] == sorted(cd['nk']))
    okc.append('function nkOn(T)' in src and 'fast:n.fast,nk:Y.nk' in src and 'T.fast||.95' in src)
chk('C: 10都市のページの台本(TOURDLG)に、早口・カンペなしの印が表どおり入り、仕組み(nkOn・T.fast)がある', all(okc), okc.count(False))
for pg in ['athens', 'rovaniemi', 'doha']:
    src, d = dlg(pg)
    chk('C: %s のページの台本には印がない(今までどおり)' % pg, not re.search(r'"(fast|nk)":', json.dumps(d)))
chk('C: グアム編・ドバイ編には仕組みを入れていない', all('nkOn' not in open(os.path.join(ROOT, f), encoding='utf-8').read() for f in ['guam/index.html', 'dubai/index.html']))

# ---------- D. ブラウザ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,startVid:startVid,save:save,PREF:PREF};" + HOOK, 1))
def init(sr=True):
    s = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});window.__sp=[];window.__bad=0;"
         "try{speechSynthesis.speak=function(u){try{var c=document.querySelector('#panel .cue');window.__sp.push({t:u.text,r:Math.round(u.rate*100)/100,ph:(window.__T&&__T.G.phase)||null,"
         "blind:!!(c&&c.classList.contains('blind'))})}catch(e){}setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}")
    if not sr: return s + "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
    # 偽の音声認識: カンペの語を読む。語が出ていないカードでは、直前のお手本(速さ .8)を言えたものとして返す。__bad>0 のあいだは、わざと違う言葉を返す
    return s + ("(function(){function FS(){}FS.prototype.start=function(){var me=this;setTimeout(function(){var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');"
                "if(!t.replace(/\\s/g,'')){for(var i=window.__sp.length-1;i>=0;i--){if(window.__sp[i].r===.8){t=window.__sp[i].t;break}}}"
                "if(window.__bad>0){window.__bad--;t='banana banana banana'}"
                "var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},60)};"
                "FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();")
REC = ("window.__cue=[];setInterval(function(){try{var T=window.__T;if(!T||!T.G.scene)return;var G=T.G,c=document.querySelector('#panel .cue');if(!c||(G.phase!=='cue'&&G.phase!=='retry'))return;"
       "var k=G.ti+':'+G.tries+':'+c.className;if(window.__cuek===k)return;window.__cuek=k;"
       "window.__cue.push({ti:G.ti,tries:G.tries,ph:G.phase,blind:c.classList.contains('blind'),nk:c.classList.contains('nk'),text:[].map.call(c.querySelectorAll('.w'),function(x){return x.textContent}).join(' ').trim(),"
       "chips:!!document.querySelector('#panel .wchips'),demoBtn:!!document.querySelector('#panel .cuerow .btn.sub')})}catch(e){}},15)")
ERR = []
def open_page(br, page, sr=True):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(init(sr))
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.route(re.compile(r'/tour/%s/(index\.html)?(\?.*)?$' % page), hooked); q.goto('%s/tour/%s/index.html?check=1' % (base, page)); q.wait_for_timeout(1500); q.evaluate(REC)
    return ctx, q
def start(q, vid):
    q.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});T.save.seen={};T.save.go={};T.startVid(pl,v,'ev')}", vid)
    q.wait_for_timeout(900)
    q.evaluate("()=>{window.__sp.length=0;window.__cue.length=0;window.__cuek=''}")   # 前の場面のカードの記録が混ざらないように、場面を開いてから記録を空にする
    q.click('.btn.go')
def run(q, vid, stop=None, limit=900):
    for i in range(limit):
        q.wait_for_timeout(50)
        if q.evaluate("()=>document.querySelectorAll('.jcard').length"): q.evaluate("()=>document.querySelectorAll('.jcard')[0].click()")
        if stop and stop(q): return True
        if q.evaluate("()=>__T.G.view") == 'map': return True
    return False
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # --- D1. カンペなしの番(リスボンのホテル: 0番と2番) ---
    ctx, q = open_page(br, 'lisbon'); vid = 'lis_hotel1'; cues = [p['y'].replace('*', '') for p in SC[vid]['pairs']]
    q.evaluate("()=>{window.__bad=0}"); start(q, vid)
    # 2番(朝食の質問)は、1回わざと間違える: 2番のカードが出たら __bad=1
    armed = {'x': False}
    def arm(q):
        if not armed['x'] and q.evaluate("()=>__T.G.ti===2&&__T.G.phase==='cue'&&__T.G.tries===0"): q.evaluate("()=>{window.__bad=1}"); armed['x'] = True
        return False
    done = run(q, vid, arm)
    s = q.evaluate("()=>({cue:window.__cue,sp:window.__sp,view:__T.G.view,seen:__T.save.seen})")
    c0 = [c for c in s['cue'] if c['ti'] == 0]; c1 = [c for c in s['cue'] if c['ti'] == 1]; c2 = [c for c in s['cue'] if c['ti'] == 2]
    chk('D1: カンペなしの番(0番)は、耳学と同じカード(blind＋nk)で、カンペの文字が出ない', bool(c0) and c0[0]['blind'] and c0[0]['nk'] and c0[0]['text'] == '' and not c0[0]['chips'], c0[:1])
    chk('D1: カンペなしの番は、言う前にお手本の声が流れる(速さ .8・カードに文字なし)', any(x['t'] == cues[0] and x['r'] == .8 and x['blind'] for x in s['sp']), [x for x in s['sp'] if x['t'] == cues[0]])
    chk('D1: 印のない番(1番)は、今までどおりカンペが出る', bool(c1) and not c1[0]['blind'] and not c1[0]['nk'] and c1[0]['text'] == cues[1], c1[:1])
    chk('D1: カンペなしの番(2番)で1回つまずくと、カンペが出て言い直せる(文字つき・blind でない)',
        armed['x'] and bool(c2) and c2[0]['blind'] and c2[0]['text'] == '' and any(c['tries'] >= 1 and not c['blind'] and c['text'] == cues[2] for c in c2), c2)
    chk('D1: 場面は最後まで進み、マップへ戻って完了(seen)が付く・エラーなし', done and s['view'] == 'map' and s['seen'].get(vid) == 1 and q.evaluate('window.__errs') == [] and not ERR, (s['view'], s['seen'], ERR[:2]))
    npc = [p['n'] for p in SC[vid]['pairs']]
    chk('D1: 相手の台詞はふつうの速さ(.95)で流れる(この場面は早口ではない。最初のあいさつは時間帯で言いかわるので2つめから見る)', all(any(x['t'] == n and x['r'] == .95 for x in s['sp']) for i, n in enumerate(npc) if i > 0 and not SC[vid]['pairs'][i].get('opts')), [(x['t'][:30], x['r']) for x in s['sp'] if x['t'] in npc])
    # --- D2. 「こえを ださない モード」では、カンペなしを使わない ---
    q.evaluate("()=>{__T.PREF.silent=1}"); start(q, vid)
    run(q, vid, lambda q: q.evaluate("()=>window.__cue.length>0"), 200)
    c = q.evaluate("()=>window.__cue[0]")
    chk('D2: 「こえを ださない モード」では、カンペなしの番でもカンペと単語チップが出る', bool(c) and c['ti'] == 0 and not c['blind'] and not c['nk'] and c['text'] == cues[0] and c['chips'], c)
    q.evaluate("()=>{__T.PREF.silent=0}")
    # --- D2b. 耳学モード(2)では、もともと全部の番が文字なし。場面が最後まで進む ---
    q.evaluate("()=>{__T.PREF.mode=2;window.__bad=0}"); start(q, vid); done = run(q, vid)
    s = q.evaluate("()=>({cue:window.__cue,view:__T.G.view,seen:__T.save.seen})")
    chk('D2b: 耳学モードでは全部の番が文字なし(今までどおり)・最後まで進む', done and s['seen'].get(vid) == 1 and all(c['blind'] and c['text'] == '' for c in s['cue'] if c['tries'] == 0), [(c['ti'], c['blind']) for c in s['cue']])
    q.evaluate("()=>{__T.PREF.mode=0}"); ctx.close()
    # --- D3. 音声認識のないブラウザ(単語タップになる)では、カンペなしを使わない ---
    ctx, q = open_page(br, 'lisbon', sr=False); start(q, vid)
    run(q, vid, lambda q: q.evaluate("()=>window.__cue.length>0"), 200)
    c = q.evaluate("()=>window.__cue[0]")
    chk('D3: 音声認識のないブラウザでは、カンペなしの番でもカンペと単語チップが出る', bool(c) and not c['blind'] and c['text'] == cues[0] and c['chips'], c)
    ctx.close()
    # --- D4. 早口の相手(ニューヨークのホテル) ---
    ctx, q = open_page(br, 'newyork'); vid = 'nyc_hotel1'; npc = [p['n'] for p in SC[vid]['pairs']]
    start(q, vid)
    tapped = {'x': False}
    def tap(q):   # 2番めの番のカンペが出たら、吹き出しを押して聞き直す
        if not tapped['x'] and q.evaluate("()=>__T.G.ti===1&&__T.G.phase==='cue'"):
            q.evaluate("()=>{window.__bad=1;window.__mark=window.__sp.length;document.getElementById('msg').click()}"); tapped['x'] = True
        return False
    done = run(q, vid, tap)
    s = q.evaluate("()=>({sp:window.__sp,mark:window.__mark,view:__T.G.view,seen:__T.save.seen})")
    rates = [[x['r'] for x in s['sp'] if x['t'] == n] for n in npc]
    chk('D4: 早口の場面は、相手の5つの台詞が速さ %.2f で流れる' % B.FAST_NYC, all(r and r[0] == B.FAST_NYC for r in rates), rates)
    again = [x for x in s['sp'][s['mark']:] if x['t'] == npc[1]]
    chk('D4: 吹き出しを押して聞き直すと、ふつうの速さ(.95)で流れる', tapped['x'] and bool(again) and again[0]['r'] == .95, again[:1])
    chk('D4: 自分の番のお手本・相槌は速くしない(早口は相手の台詞だけ)', all(x['r'] <= 1.0 for x in s['sp'] if x['t'] not in npc), sorted(set(x['r'] for x in s['sp'] if x['t'] not in npc)))
    chk('D4: 場面は最後まで進む・エラーなし', done and s['seen'].get(vid) == 1 and q.evaluate('window.__errs') == [] and not ERR, ERR[:2])
    start(q, 'nyc_cafe1'); run(q, 'nyc_cafe1', lambda q: q.evaluate("()=>window.__cue.length>0"), 200)
    first = SC['nyc_cafe1']['pairs'][0]['n']
    chk('D4: 条件が「早口」でない場面(デリ)は、ふつうの速さ(.95)', any(x['t'] == first and x['r'] == .95 for x in q.evaluate("()=>window.__sp")))
    ctx.close(); br.close()
print()
print('全部OK' if not bad else 'NG あり: %d 件\n  ' % len(bad) + '\n  '.join(bad))
sys.exit(1 if bad else 0)
