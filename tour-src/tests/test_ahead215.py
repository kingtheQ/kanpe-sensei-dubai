# -*- coding: utf-8 -*-
"""恒常テスト(ブラウザ不要・2026-12-15 キング実機): まだやっていないことを「やった」と言う会話を出さない。
  キング指摘「ロヴァニエミで、まだサンタに会っていないのにホテルで『We met Santa Claus!』と言ってしまう」
  「ホテルの夜は、その日の必須スポットを終えてから開く」「ほかの都市でも、まだやっていないことをやったと言う会話がないか全部確認」。
  A 台本の点検(全都市): 街の自由順のスポット(到着と出発をのぞく必須の組)の全場面から「やった・見た・会った」型の台詞を拾い、
    1つ1つ 確認済みの表(REVIEWED)に載っているかを調べる。表にない台詞が増えたら失敗する(足した人が、順番の決まりを考えてから表に足す)。
    表の種類: gate=前に終える組が PRE215 にある／morn=次の朝から(MORN215)／seq=場面を上から順に出す場所(build.py の seq=1)／ok=順番に頼らない(理由つき)
  B 動き(node と作り物のページで trip.js を動かす):
    B1 ロヴァニエミのホテルの夜(rhotel): 村・郵便局・サンタ・トナカイの4か所が全部済むまで鍵。1か所でも欠ければ鍵(サンタだけ欠けても鍵)
    B2 ナイロビの空港のカフェ(java・art): マサイマーケットとサファリが済むまで鍵
    B3 ドーハのホテルの朝(cbreak): 着いた日は鍵・次の朝から開く
    B4 出発の日(c.f)は街へ戻れない(210)・チェックモードと oneworld・ほかの都市は何も変わらない
  C 文だけで直した所: ドーハのレストラン「A friend told us」・コルニーシュの学生「favorite food」が、順番に頼らない文になっている
  実行: python3 -I -B tour-src/tests/test_ahead215.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC)
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def node(js):
    r = subprocess.run(['node', '-'], input=js, capture_output=True, text=True, timeout=120)
    if r.returncode: raise SystemExit('node の実行に失敗: ' + r.stderr[:800])
    return r.stdout
TRIPJS = open(os.path.join(SRC, 'trip.js'), encoding='utf-8').read()
BUILD = open(os.path.join(SRC, 'build.py'), encoding='utf-8').read()
CODES = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
PAGE = {'NBO': 'tour', 'DOH': 'doha', 'RVN': 'rovaniemi', 'ATH': 'athens', 'FCO': 'rome', 'ZRH': 'zurich', 'FRA': 'frankfurt', 'LON': 'london',
        'LIS': 'lisbon', 'JFK': 'newyork', 'HNL': 'honolulu', 'SYD': 'sydney', 'SIN': 'singapore', 'BKK': 'bangkok'}
HARNESS = r'''
var LS={};var localStorage={getItem:function(k){return Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null},setItem:function(k,v){LS[k]=String(v)},removeItem:function(k){delete LS[k]}};
var window={};var document={createElement:function(){return {style:{},classList:{add:function(){}},appendChild:function(){},setAttribute:function(){}}},head:{appendChild:function(){}},body:{appendChild:function(){}},getElementById:function(){return null},addEventListener:function(){},removeEventListener:function(){}};
var setTimeout=function(){return 0},clearTimeout=function(){},setInterval=function(){return 0},clearInterval=function(){};
'''
T = json.loads(node(HARNESS + TRIPJS + '\nconsole.log(JSON.stringify({G:TRIP.GROUPS,REQ:TRIP.REQ210,DEP:TRIP.DEP210,A:TRIP.ARRGRP,PG:TRIP.PLACEGRP,PRE:TRIP.PRE215,MORN:TRIP.MORN215,OPT:TRIP.OPT1222||{}}))').strip().splitlines()[-1])

# ================= A 台本の点検 =================
import data   # 全場面(tour-src/data.py が各都市のデータをまとめる)
FREE = set()      # 街の自由順のスポットの場面(各都市の必須のうち、到着の組以外)
SCENE_GROUP = {}
for c in CODES:
    for g in T['REQ'][c] + T['OPT'].get(c, []):   # 2026-12-22夜: 必須ではない街の組(OPT1222=次の朝にしか開かないドーハのホテルの朝)も、街の場面として点検する
        if g == T['A'][c]: continue
        for row in T['G'][g]:
            for sid in row: FREE.add(sid); SCENE_GROUP[sid] = g
ok(len(FREE) >= 60, 'A0 街の自由順の場面を拾えている(14都市)', len(FREE))
def strs(o, out):
    if isinstance(o, str): out.append(o)
    elif isinstance(o, (list, tuple)):
        for x in o: strs(x, out)
    elif isinstance(o, dict):
        for v in o.values(): strs(v, out)
    elif hasattr(o, '__dict__'): strs(vars(o), out)
CLAIM = re.compile(r"\b(we|i)\s+(met|saw|visited|ate|walked|went|rode|tried|climbed|sent|mailed|fed|took|bought|had|waited|looked|found|drank|watched|came|stayed|slept|loved|enjoyed)\b"
                   r"|\bdid you (see|sleep|eat|visit|meet|try|have|like|enjoy|make)\b|\bhow (was|were)\b|\bback again\b|\bwelcome back\b|\bsleep well\b"
                   r"|\b(it|they) (was|were) (so |very )?(good|delicious|sweet|great|soft)\b|\bwe have (stayed|been)\b|\bfriend told us\b", re.I)
# 確認済みの表: 場面 → (種類, 理由)。gate は(組, 前に終える組)、morn は組、seq は場所の最初の場面、ok は理由の文
REVIEWED = {
    'nbo_market': ('ok', '「このキリンはあなたが作ったの？」は店の人への質問で、プレイヤーが前にしたことの話ではない'),   # 2027-01-01 borrow0101
    'rvn_hotel2': ('ok', '「きのうオーロラは見えた？」は先に待っていた旅行者への質問で、プレイヤーが見たという話ではない'),   # 2027-01-01 borrow0101
    'nbo_art2': ('gate', 'nbo_air', ['nbo_market', 'nbo_safari'], 'art1'),   # 「サファリで見た」と言う。2回目の場面なので art1 が先(seq)
    'doh_city_h3': ('morn', 'doh_hotel_am'),                                   # 「Did you sleep well?」夜をこえてから
    'rvn_hotel1': ('gate', 'rvn_night', ['rvn_stay'], None),                    # 「We met Santa Claus!」村・郵便局・サンタ・トナカイのあと
    'rvn_santa2': ('seq', 'rsanta', 'rvn_santa1'),                              # 「Back again?」サンタの1回目が先
    'doh_city_r3': ('seq', 'crest', 'doh_city_r1'),                             # 「How was everything?」注文(r1)のあとの会計
    'doh_city_r2': ('ok', '「ナイロビから来た」は前の都市の話(ルート順で必ず済んでいる)'),
    'rvn_reindeer2': ('ok', '「オーロラを見に来た」は目的の話で、見たという話ではない'),
    'ath_cafe1': ('ok', '「Come back again」は店員の呼びかけ'),
    'ath_cafe4': ('seq', 'acafe', 'ath_cafe1'),                               # 2026-12-16 アテネ増量: 「it was delicious」食べたあとの会計。タベルナは ath_cafe1(注文)→2→3→4(会計) の順(seq=1)
    'ath_hotel3': ('seq', 'ahotel', 'ath_hotel1'),                             # 2026-12-16 アテネ増量: 「Did you enjoy your stay?」チェックアウト。ホテルは ath_hotel1(チェックイン)→2(朝食)→3(チェックアウト) の順(seq=1)
    'rom_trat_bill': ('seq', 'mcafe', 'rom_cafe1'),                           # 2026-12-16 ローマ増量: 「It was very delicious」食べたあとの会計。mcafe は rom_cafe1→trat_1(注文)→neighbor→trat_bill(会計) の順(seq=1)
    'rom_hotel_checkout': ('seq', 'mhotel', 'rom_hotel1'),                     # 2026-12-16 ローマ増量: 「Did you enjoy your stay?」チェックアウト。ホテルは rom_hotel1(チェックイン)→朝食→チェックアウト の順(seq=1)
    'rom_trat_neighbor': ('ok', '「昨日同じのを食べた」はとなりの旅行者自身の話。「前に一度来た」はプレイヤーが選ぶ自己紹介(ローマが2回目か)で、ゲームの中の出来事ではない'),
    'fra_sachs_neighbor': ('ok', '「チューリッヒから電車で来た」は前の都市の話(ルート順で必ず済んでいる。フランクフルトの到着は鉄道だけ)'),   # 2026-12-17 フランクフルト増量
    'hnl_cafe1': ('ok', '「Did you make one?」は予約をしたかの質問(答えは「いいえ」「知らなかった」)'),
    'hnl_hotel1': ('ok', '「stayed in many hotels on this trip」は前の都市のホテル(ルート順で済んでいる)'),
    'syd_shop1': ('ok', '「been to many souvenir shops on this trip」は前の都市(ルート順で済んでいる)'),
    'lis_hotel1': ('ok', '「Sleep well」は「おやすみ」のあいさつ'),
    'doh_city_h1': ('ok', '「Sleep well」は「おやすみ」のあいさつ(2026-12-22 人物メモの書き直し・夜のフロント係)'),
    'lon_hotel_checkout': ('seq', 'uhotel', 'lon_hotel1'),                    # 2026-12-17 ロンドン増量: 「We slept well」チェックアウト。ホテルは lon_hotel1(チェックイン)→朝食→チェックアウトの順(seq=1。ロンドンのページの pickV も上から順)
    'nyc_hotel_checkout': ('seq', 'nyhotel', 'nyc_hotel1'),                    # 2026-12-18 ニューヨーク増量: 「We walked all over the city」チェックアウト。ホテルは nyc_hotel1→ロビー→朝食→チェックアウトの順(seq=1。ニューヨークのページの pickV も上から順)
    'lis_hotel_checkout': ('seq', 'lhotel', 'lis_hotel1'),                    # 2026-12-17 リスボン増量: 「We slept well」チェックアウト。ホテルは lis_hotel1→朝食→チェックアウトの順(seq=1。リスボンのページの pickV も上から順)
    'hnl_hotel_parking': ('seq', 'hnhotel', 'hnl_hotel1'),                   # 2026-12-18 ホノルル増量: 「welcome back! Is this your rental car?」レンタカーで戻る場面。ホテルは hnl_hotel1(チェックイン)→駐車→チェックアウトの順(seq=1)
    'hnl_hotel_checkout': ('seq', 'hnhotel', 'hnl_hotel1'),                  # 2026-12-18 ホノルル増量: 「How was your stay?」チェックアウト。同じく seq=1 でいちばん最後
    'sin_hotel_checkout': ('seq', 'sghotel', 'sin_hotel1'),                  # 2026-12-19 シンガポール増量: 「Did you like your room?」「We chose it ourselves」チェックアウト。ホテルは sin_hotel1(チェックイン)→部屋えらび→冷蔵庫→チェックアウトの順(seq=1。部屋えらびと冷蔵庫はどの時間でも出るので、必ず先に済む)
    'bkk_hotel_checkout': ('seq', 'khotel', 'bkk_hotel1'),                  # 2026-12-19 バンコク増量: 「How was your stay?」「We loved the river view」チェックアウト。ホテルは bkk_hotel1(チェックイン)→シャトル→プール→チェックアウトの順(seq=1。シャトルとプールは朝昼夕に出るので、朝と昼だけのチェックアウトより必ず先に済む)
    'syd_hotel_checkout': ('seq', 'shotel', 'syd_hotel1'),                   # 2026-12-18 シドニー増量: 「Did you enjoy your stay?」「We came in on it」チェックアウト。ホテルは syd_hotel1(チェックイン)→朝ごはん→チェックアウトの順(seq=1)。電車で来たのは到着の strain(必須)で済んでいる
}
hits = {}
for d in data.D:
    if d['id'] not in FREE: continue
    out = []; strs(d.get('pairs'), out)
    for s in out:
        t = s.replace('*', '')
        if re.search('[ぁ-ん]', t): continue
        if CLAIM.search(t): hits.setdefault(d['id'], []).append(t)
unrev = dict((k, v) for k, v in hits.items() if k not in REVIEWED)
ok(not unrev, 'A1 「やった・会った・見た」型の台詞は全部、確認済みの表(REVIEWED)にある(新しい台詞を足したら、順番の決まりを考えて表に足す)', unrev)
ok(len(hits) >= 8, 'A2 点検が働いている(拾った場面の数)', sorted(hits))
for sid, v in REVIEWED.items():
    kind = v[0]
    if kind == 'gate':
        _, g, need, first = v
        ok(SCENE_GROUP.get(sid) == g, 'A3 %s は組 %s にある' % (sid, g), SCENE_GROUP.get(sid))
        ok(all(n in (T['PRE'].get(g) or []) for n in need), 'A3 %s: 組 %s は %s を終えてから開く(PRE215)' % (sid, g, need), T['PRE'].get(g))
        ok(all(n in T['G'] for n in need), 'A3 %s: 前に終える組は実在する' % sid)
    elif kind == 'morn':
        ok(SCENE_GROUP.get(sid) == v[1] and v[1] in T['MORN'], 'A4 %s: 組 %s は次の朝から開く(MORN215)' % (sid, v[1]), T['MORN'])
    elif kind == 'seq':
        line = [l for l in BUILD.splitlines() if "place('%s'" % v[1] in l]
        ok(len(line) == 1 and 'seq=1' in line[0] and v[2] in line[0], 'A5 %s: 場所 %s は場面を上から順に出す(seq=1・最初は %s)' % (sid, v[1], v[2]), line)
    else:
        ok(len(v[1]) > 5, 'A6 %s: 順番に頼らない理由が書いてある' % sid)
# nbo_art2 は art1 が先(seq)
line = [l for l in BUILD.splitlines() if "place('art'" in l]
ok(len(line) == 1 and 'seq=1' in line[0] and line[0].index('nbo_art1') < line[0].index('nbo_art2'), 'A7 Artcaffe は art1 → art2 の順(seq=1)', line)
# 2026-12-22夜(キング実機・ドーハ「光る場所がなくなったのに鍵が開かない」): 前は「順番の決まりがかかる組は必須に入っている=詰まない」としていたが、
# 次の朝にしか開かない組(MORN215)が必須に入っていると、着いた日に街を終えたあと次の日まで行き先がなくなった。
# 決まり: 同じ日に開く順番(PRE215)の組は必須のまま。次の朝にしか開かない組(MORN215)は必須に入れず、街の組(OPT1222)に置く。恒常テスト test_stuck1222.py
ok(all(g in T['REQ'][c] for g in list(T['PRE']) for c in ['RVN' if g == 'rvn_night' else 'NBO']), 'A8 同じ日に開く順番(PRE215)の組は、その都市の必須に入っている')
ok(all(g not in T['REQ']['DOH'] and g in T['OPT'].get('DOH', []) for g in T['MORN']), 'A8b 次の朝にしか開かない組(MORN215)は必須に入れない(街の組 OPT1222 に置く)', (T['MORN'], T['OPT']))
ok(sorted(T['PRE']) == ['nbo_air', 'rvn_night'] and sorted(T['MORN']) == ['doh_hotel_am'], 'A9 順番の決まりは3か所だけ(増やすときはこのテストと報告も直す)', (T['PRE'], T['MORN']))

# ================= B 動き =================
SCEN = r'''
var R={},LEGS=TRIP.LEGS.star,PG=TRIP.PLACEGRP,G=TRIP.GROUPS,A=TRIP.ARRGRP,REQ=TRIP.REQ210,DEP=TRIP.DEP210;
var PAGE=%(page)s;
function ymd(code){var o={};new Intl.DateTimeFormat('en-CA',{timeZone:TRIP.TZ210[code],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value});return o.year+'-'+o.month+'-'+o.day}
function vids(gs){var a=[];gs.forEach(function(g){G[g].forEach(function(row){a.push(row[0])})});return a}
function placeVid(id){var a=[];for(var g in G)G[g].forEach(function(row){if(g===PG[id]&&0)a.push(row[0])});return a}
function setup(code,seen,opt){
 opt=opt||{};LS={};window.__CHK=opt.chk?1:0;
 var legs=LEGS.map(function(l,i){return {i:i,fr:l[0],to:l[1],d:null,f:0,l:0}}),i;
 for(i=0;i<legs.length;i++){legs[i].f=1;legs[i].l=1;if(legs[i].to===code)break}
 var td=TRIP.groupTd(A[code]);
 var s={v:1,trip:1,rev:999,tk:opt.tk||'star',day:td,td:td,ph:'day',legs:legs,days:[],cur:{led:[],pick:[]},bun:1,r210:1};
 if((opt.tk||'star')==='star'){s.c={code:code,t0:Date.now()-(opt.old?30:1)*3600e3,n:opt.n||0,ld:ymd(code),lp:Date.now()};if(opt.f){s.c.f=1;s.c.n=2}}
 LS['kanpe-trip-v1']=JSON.stringify(s);
 var sv={};(seen||[]).forEach(function(v){sv[v]=1});LS['kanpe-tour-save-v1']=JSON.stringify({ticket:opt.tk||'star',seen:sv});
 TRIP.load();TRIP.setPage(PAGE[code])}
function lk(id){return TRIP.lockedPlace(id)}
/* ロヴァニエミ: 到着 + 村・郵便局・サンタ・トナカイ(各場所の1つ目の場面) */
var arr=vids([A.RVN]),stay=vids(['rvn_stay']);   /* stay = [village1,post1,santa1,reindeer1] */
R.stay=stay;
setup('RVN',arr);R.r0={on:TRIP.stayOn(),hotel:lk('rhotel'),vil:lk('rvil'),santa:lk('rsanta'),dep:lk('rchk')};
var miss=[];stay.forEach(function(skip){setup('RVN',arr.concat(stay.filter(function(x){return x!==skip})));miss.push({skip:skip,hotel:lk('rhotel')})});R.rMiss=miss;
setup('RVN',arr.concat(stay));R.rAll={hotel:lk('rhotel'),vil:lk('rvil'),santa:lk('rsanta'),pend:TRIP.stayOn()};
setup('RVN',arr.concat(['rvn_santa2']).concat(stay.filter(function(x){return x!=='rvn_santa1'})));R.rSanta2={hotel:lk('rhotel')};   /* サンタは2番目の場面でも「会った」になる */
setup('RVN',arr.concat(stay),{f:1});R.rDay2={hotel:lk('rhotel'),vil:lk('rvil'),dep:lk('rchk')};
setup('RVN',arr,{chk:1});R.rChk={on:TRIP.stayOn()};
setup('RVN',arr,{tk:'ow'});R.rOw={on:TRIP.stayOn(),hotel:lk('rhotel'),vil:lk('rvil')};
/* ナイロビ */
var narr=vids([A.NBO]);
setup('NBO',narr);R.n0={java:lk('java'),art:lk('art'),market:lk('market'),safari:lk('safari')};
setup('NBO',narr.concat(['nbo_market']));R.n1={art:lk('art'),java:lk('java')};
setup('NBO',narr.concat(['nbo_safari']));R.n2={art:lk('art'),java:lk('java')};
setup('NBO',narr.concat(['nbo_market','nbo_safari']));R.n3={art:lk('art'),java:lk('java')};
setup('NBO',narr.concat(['nbo_market','nbo_safari']),{f:1});R.n4={art:lk('art'),java:lk('java')};
/* ドーハ */
var darr=vids([A.DOH]),dcity=vids(['doh_city']);
setup('DOH',darr.concat(dcity));R.d0={cbreak:lk('cbreak'),chotel:lk('chotel'),ccorn:lk('ccorn')};
setup('DOH',darr.concat(dcity),{n:1});R.d1={cbreak:lk('cbreak')};
setup('DOH',darr,{n:1});R.d2={cbreak:lk('cbreak')};
setup('DOH',darr.concat(dcity),{f:1});R.d3={cbreak:lk('cbreak')};
setup('DOH',darr.concat(dcity),{tk:'ow'});R.dOw={on:TRIP.stayOn(),cbreak:lk('cbreak'),ccorn:lk('ccorn')};
/* ほかの都市は同じ(鍵は 214 の決まりだけ): 到着を終えたら街は全部開く */
R.others={};['ATH','FCO','ZRH','FRA','LON','LIS','JFK','HNL','SYD','SIN','BKK'].forEach(function(c){
 setup(c,vids([A[c]]));var town=[],k;for(k in PG){var g=PG[k];if(g!==A[c]&&g!==DEP[c]&&REQ[c].indexOf(g)>0)town.push(k)}
 R.others[c]=town.length>0&&town.every(function(i){return !lk(i)})});
/* 必須を全部終えたら出発の鍵が外れる(順番の決まりで詰まない) */
R.depart={};['NBO','DOH','RVN'].forEach(function(c){setup(c,vids(REQ[c]),{old:1});R.depart[c]={req:TRIP.reqDone(),dep:lk(DEP[c]==='nbo_dep'?'qcheckin':DEP[c]==='doh_dep'?'dcounter':'rchk'),can:TRIP.canDepart()}});
console.log(JSON.stringify(R));
''' % dict(page=json.dumps(PAGE))
R = json.loads(node(HARNESS + TRIPJS + SCEN).strip().splitlines()[-1])
st = R['stay']
ok(len(st) == 4 and st[2] in ('rvn_santa1', 'rvn_santa2'), 'B0 ロヴァニエミの滞在は4か所(村・郵便局・サンタ・トナカイ)', st)
r0 = R['r0']
ok(r0['on'] and r0['hotel'] and not r0['vil'] and not r0['santa'] and r0['dep'], 'B1a 到着だけ終えたとき: 村・サンタは開き、ホテルの夜は鍵(出発も鍵)', r0)
ok(all(m['hotel'] for m in R['rMiss']), 'B1b 4か所のうち1か所でも欠ければホテルの夜は鍵(サンタだけ欠けても鍵=サンタに会う前に「会った」が出ない)', R['rMiss'])
ok(R['rAll']['hotel'] is False and not R['rAll']['vil'], 'B1c 4か所を全部終えたらホテルの夜が開く', R['rAll'])
ok(R['rSanta2']['hotel'] is False, 'B1d サンタの2番目の場面だけ遊んでも(1番目なしでも)「サンタに会った」ことになり開く', R['rSanta2'])
ok(R['rDay2']['hotel'] and R['rDay2']['vil'] and not R['rDay2']['dep'], 'B4a 出発の日(2日目)は街へ戻れない(ホテルも鍵)・出発は開く(210のまま)', R['rDay2'])
ok(R['rChk']['on'] is False and R['rOw'] == {'on': True, 'hotel': True, 'vil': False} and R['dOw'] == {'on': True, 'cbreak': True, 'ccorn': False}, 'B4b チェックモードは滞在の決まりの外。oneworld はスター券と同じ順番の決まり(2026-12-24 キング決定)', (R['rChk'], R['rOw'], R['dOw']))
n0 = R['n0']
ok(n0['java'] and n0['art'] and not n0['market'] and not n0['safari'], 'B2a ナイロビ: 到着だけのとき、市場・サファリは開き、空港のカフェ(Java・Artcaffe)は鍵', n0)
ok(R['n1']['art'] and R['n1']['java'] and R['n2']['art'] and R['n2']['java'], 'B2b 市場だけ・サファリだけでは、空港のカフェはまだ鍵(「サファリで見た」と言うので両方が先)', (R['n1'], R['n2']))
ok(R['n3'] == {'art': False, 'java': False}, 'B2c 市場とサファリを終えたら、空港のカフェが開く', R['n3'])
ok(R['n4'] == {'art': True, 'java': True}, 'B4c 出発の日は街へ戻れない(空港のカフェも鍵・210のまま)', R['n4'])
d0 = R['d0']
ok(d0['cbreak'] and not d0['chotel'] and not d0['ccorn'], 'B3a ドーハ: 着いた日はホテルの朝が鍵(ほかの街は開く)', d0)
ok(R['d1']['cbreak'] is False and R['d2']['cbreak'] is False, 'B3b 着いた次の朝(c.n=1)からホテルの朝が開く', (R['d1'], R['d2']))
ok(R['d3']['cbreak'] is True, 'B4d ドーハの出発の日はホテルの朝へ戻れない(210のまま)', R['d3'])
ok(all(R['others'].values()), 'B4e ほかの11都市は同じ: 到着を終えたら街が全部開く(順番の決まりは足さない)', R['others'])
ok(all(v['req'] and v['can'] and not v['dep'] for v in R['depart'].values()), 'B5 順番の決まりがあっても、必須を全部終えれば出発の鍵が外れる(詰まない)(ナイロビ・ドーハ・ロヴァニエミ)', R['depart'])

# ================= C 文だけで直した所 =================
dd = open(os.path.join(SRC, 'doha_data.py'), encoding='utf-8').read()
ok('A friend told us about it' not in dd and 'The grilled fish, please. It sounds delicious.' in dd, 'C1 ドーハのレストラン: 順番に頼らない文(「友だちに聞いた」をやめた)')
ok('What was your favorite food here?' not in dd and 'What is your favorite food here?' in dd and 'It was so good!' not in dd and 'I had two cups!' not in dd and 'They were so sweet!' not in dd,
   'C2 ドーハのコルニーシュの学生: 食べた話でなく好みの話(どの順番で来ても本当)')
for c in ['rovaniemi', 'tour', 'doha']:
    h = open(os.path.join(ROOT, 'tour', 'index.html' if c == 'tour' else c + '/index.html'), encoding='utf-8').read()
    ok('function pre215(' in h and 'PRE215' in h, 'C3 生成ページ %s に順番の決まりが入っている' % c)
ok('We met Santa Claus!' in open(os.path.join(SRC, 'rvn_stay_data.py'), encoding='utf-8').read(), 'C4 ホテルの台詞は残してある(順番の決まりで本当になる)')

print('\n%d 件失敗' % len(fails) if fails else '\n全部OK')
sys.exit(1 if fails else 0)
