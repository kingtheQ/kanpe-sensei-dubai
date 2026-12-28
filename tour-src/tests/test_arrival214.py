# -*- coding: utf-8 -*-
"""タスク214(恒常テスト・ブラウザ不要): 到着の手続きを終えるまで、その都市の街のスポットは開かない。
  キング指摘 2026-12-14「到着直後に街の全スポットが解放されているのはおかしい」。
  A 表: 14都市すべてに到着の組(ARRGRP)がある。組を持たない街の場所(ホテルのロビーと部屋・英会話カフェ・英語スクール・崖)は XTRA214 に都市つきで載る。
    生成ページの「組を持たない場所」が XTRA214 から漏れていない(新しい寄り道を足したときに気づくため)
  B 生成ページ: 14都市・世界マップ・終わりの場面に 214 の仕組みが入っている
  C 動き(node と小さな作り物のページで trip.js を動かす。14都市):
    C1 着いた直後(到着の場面を1つも見ていない): 街の組・組を持たない街の場所は全部鍵。出発も鍵。到着の場所は TRIP では鍵なし(中の順番はページが決める)
    C2 到着の途中(最後の1か所が残る): まだ街は鍵
    C3 到着を全部終えた: 街は全部開く(210 の決まり)。出発は必須が残っているので鍵
    C4 必須を全部終えた: 出発の鍵が外れる
    C5 出発の日(2日目・c.f): 到着が残っていても出発は開く(210 の決まり)。街は鍵(戻れない)
    C6 チェックモード(__CHK): 214 は何も閉じない(全開放はページ側の lockedPlace・onemap の lockedIn が __CHK で先に外す)
    C7 oneworld(2周目用)・券を買う前・羽田: 214 は何も変えない(羽田の窓口・賢者・羽田のスクールは開いたまま)
    C8 タブの鍵(lockedMode): ドーハの「街」タブは到着が残る間は鍵、終えたら開く
  E 地図の光り(キング決定 2026-12-14「光る＝行ける場所」。onemap.js の states() を取り出して作り物の地図で動かす):
    到着の手続き中は次の手続きの場所だけ光り、街は光らない／到着を終えたら街の行ける場所(寄り道も)が全部光る／済んだ場所は赤いスタンプで光らない(光が減る)／
    2人が立っている場所は光らない(ただし行ける場所がそこしかないときは光る)／鍵の場所は霞む／チェックモード(鍵なし)は済んでいない場所が全部光る。全ページに入っている
  D 画面に「復習」「テスト」「測定」を出さない(214 で足した文に画面の文はない=台詞・札の追加なし)
  実行: python3 -I -B tour-src/tests/test_arrival214.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'tour-src', 'trip.js')
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:400]))
    if not c: fails.append(m)
def node(js):
    r = subprocess.run(['node', '-'], input=js, capture_output=True, text=True, timeout=120)
    if r.returncode: raise SystemExit('node の実行に失敗: ' + r.stderr[:800])
    return r.stdout
TRIPJS = open(SRC, encoding='utf-8').read()
CODES = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
PAGE = {'NBO': 'tour', 'DOH': 'doha', 'RVN': 'rovaniemi', 'ATH': 'athens', 'FCO': 'rome', 'ZRH': 'zurich', 'FRA': 'frankfurt', 'LON': 'london',
        'LIS': 'lisbon', 'JFK': 'newyork', 'HNL': 'honolulu', 'SYD': 'sydney', 'SIN': 'singapore', 'BKK': 'bangkok'}
HTML = dict((c, os.path.join(ROOT, 'tour', 'index.html' if p == 'tour' else p + '/index.html')) for c, p in PAGE.items())
NOT_TOWN = {'camp', 'sage', 'ticket', 'hndschool'}   # チェックモード専用の合宿・羽田(賢者・券の窓口・羽田のスクール)は街ではない

HARNESS = r'''
var LS={};var localStorage={getItem:function(k){return Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null},setItem:function(k,v){LS[k]=String(v)},removeItem:function(k){delete LS[k]}};
var window={};var document={createElement:function(){return {style:{},classList:{add:function(){}},appendChild:function(){},setAttribute:function(){}}},head:{appendChild:function(){}},body:{appendChild:function(){}},getElementById:function(){return null},addEventListener:function(){},removeEventListener:function(){}};
var setTimeout=function(){return 0},clearTimeout=function(){},setInterval=function(){return 0},clearInterval=function(){};
'''

# ---- A 表 ----
T = json.loads(node(HARNESS + TRIPJS + '\nconsole.log(JSON.stringify({A:TRIP.ARRGRP,X:TRIP.XTRA214,PG:TRIP.PLACEGRP,G:TRIP.GROUPS,REQ:TRIP.REQ210,DEP:TRIP.DEP210,PGC:TRIP.PGCODE}))'))
ok(sorted(T['A']) == sorted(CODES) and all(T['REQ'][c][0] == T['A'][c] for c in CODES), 'A1 14都市すべてに到着の組があり、必須の最初が到着の組')
ok(all(T['X'][k] in CODES for k in T['X']), 'A2 XTRA214 の都市は14都市のどれか', T['X'])
missing = []
for c in CODES:
    h = open(HTML[c], encoding='utf-8').read()
    ids = set(re.findall(r'\{"id":\s*"([a-z0-9_]+)",\s*"name"', h)) | set(re.findall(r'"id":"([a-z]{3}school)"', h))
    for i in sorted(ids):
        if i in NOT_TOWN or i in T['PG']: continue
        if T['X'].get(i) != c: missing.append((c, i, T['X'].get(i)))
ok(not missing, 'A3 生成ページの「組を持たない場所」は全部 XTRA214 に正しい都市で載っている(漏れ0)', missing)
ok(all(T['X'].get(s) == c for c, s in [('DOH', 'dohschool'), ('HNL', 'hnlschool'), ('BKK', 'bkkschool'), ('NBO', 'eikai'), ('HNL', 'hncliff'), ('NBO', 'hsong'), ('NBO', 'hroom')]), 'A4 スクール・英会話カフェ・崖・ナイロビのホテルが入っている')

# ---- B 生成ページ ----
for c in CODES:
    h = open(HTML[c], encoding='utf-8').read()
    ok('function lockedPlace(id){if(window.__CHK)return false;if(TRIP.lockedPlace(id))return true;' in h and ('function lockedIn(id,m){\n  if(chk())return false;' in h or 'function lockedIn(id,m){\n  if(chk())return chkNormal()?norm235(id):false;' in h), 'B0 %s: チェックモードはページ側で鍵を全部外す(今までどおり。235 の「通常の開き方で見る」をオンにしたときだけ旅の順番の鍵)' % PAGE[c])
    ok('function town214(' in h and 'if(town214(g))return true;' in h and 'function lockedPlace(id){if(xtra214(id))return true;' in h, 'B1 %s: 214 の鍵が入っている' % PAGE[c])
for p in ['world/index.html', 'tour/ending/index.html']:
    ok('function town214(' in open(os.path.join(ROOT, p), encoding='utf-8').read(), 'B2 %s: 同じ trip.js' % p)

# ---- C 動き ----
SCEN = r'''
var R={},LEGS=TRIP.LEGS.star,PG=TRIP.PLACEGRP,G=TRIP.GROUPS,A=TRIP.ARRGRP,X=TRIP.XTRA214,REQ=TRIP.REQ210,DEP=TRIP.DEP210;
var PAGE=%(page)s;
function ymd(code){var o={};new Intl.DateTimeFormat('en-CA',{timeZone:TRIP.TZ210[code],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value});return o.year+'-'+o.month+'-'+o.day}
function vids(gs){var a=[];gs.forEach(function(g){G[g].forEach(function(row){a.push(row[0])})});return a}
function setup(code,seen,opt){
 opt=opt||{};LS={};window.__CHK=opt.chk?1:0;
 var legs=LEGS.map(function(l,i){return {i:i,fr:l[0],to:l[1],d:null,f:0,l:0}}),i;
 if(code!=='HND')for(i=0;i<legs.length;i++){legs[i].f=1;legs[i].l=1;if(legs[i].to===code)break}
 var td=code==='HND'?1:TRIP.groupTd(A[code]);
 var s={v:1,trip:1,rev:999,tk:opt.tk||'star',day:td,td:td,ph:'day',legs:legs,days:[],cur:{led:[],pick:[]},bun:1,r210:1};
 if(code!=='HND'&&(opt.tk||'star')==='star'){s.c={code:code,t0:Date.now()-(opt.old?30:1)*3600e3,n:opt.f?2:0,ld:ymd(code),lp:Date.now()};if(opt.f)s.c.f=1}
 LS['kanpe-trip-v1']=JSON.stringify(s);
 var sv={};(seen||[]).forEach(function(v){sv[v]=1});LS['kanpe-tour-save-v1']=JSON.stringify({ticket:opt.tk||'star',seen:sv});
 TRIP.load();TRIP.setPage(PAGE[code==='HND'?'NBO':code])}
function places(code){
 var arr=[],town=[],gated=[],dep=[],xt=[],k;
 for(k in PG){var g=PG[k];if(g===A[code])arr.push(k);else if(g===DEP[code])dep.push(k);else if(REQ[code].indexOf(g)>0){if(TRIP.PRE215[g]||TRIP.MORN215[g])gated.push(k);else town.push(k)}}   /* 2026-12-15: 順番の決まり(PRE215・MORN215)がかかる組は gated へ。街は全部開く決まりの数え方から分ける(test_ahead215 が見る) */
 for(k in X)if(X[k]===code)xt.push(k);
 return {arr:arr,town:town,gated:gated,dep:dep,xt:xt}}
function L(ids){return ids.map(function(i){return TRIP.lockedPlace(i)})}
function all(a){return a.length>0&&a.every(function(x){return x})}
function none(a){return a.every(function(x){return !x})}
Object.keys(A).forEach(function(code){
 var P=places(code),r={n:{town:P.town.length+P.gated.length,xt:P.xt.length,arr:P.arr.length,dep:P.dep.length}},av=vids([A[code]]);
 setup(code,[]);r.on=TRIP.stayOn();r.c1={town:all(L(P.town.concat(P.gated))),xt:P.xt.length?all(L(P.xt)):true,dep:all(L(P.dep)),arr:none(L(P.arr)),pend:TRIP.arrPending214(code)};
 setup(code,av.slice(0,-1));r.c2={town:all(L(P.town.concat(P.gated))),xt:P.xt.length?all(L(P.xt)):true};
 setup(code,av);r.c3={town:none(L(P.town)),g:P.gated.length?all(L(P.gated)):true,xt:none(L(P.xt)),dep:all(L(P.dep)),pend:TRIP.arrPending214(code)};
 setup(code,vids(REQ[code]));r.c4={dep:none(L(P.dep)),town:none(L(P.town))};
 setup(code,[],{f:1,old:1});r.c5={dep:none(L(P.dep)),town:all(L(P.town.concat(P.gated))),xt:P.xt.length?all(L(P.xt)):true};
 setup(code,[],{chk:1});r.c6=!TRIP.arrPending214(code)&&none(L(P.xt.concat(P.arr)));r.c6d={p:TRIP.arrPending214(code),x:L(P.xt),a:L(P.arr)};
 R[code]=r});
/* C7 */
setup('NBO',[],{tk:'ow'});R.ow={pend:TRIP.arrPending214('NBO'),xt:TRIP.lockedPlace('eikai'),hsong:TRIP.lockedPlace('hsong')};
LS={};window.__CHK=0;TRIP.load();TRIP.setPage('tour');R.notrip={eikai:TRIP.lockedPlace('eikai'),market:TRIP.lockedPlace('market'),ticket:TRIP.lockedPlace('ticket')};
setup('HND',[]);R.hnd={here:TRIP.here(),sage:TRIP.lockedPlace('sage'),ticket:TRIP.lockedPlace('ticket'),hschool:TRIP.lockedPlace('hndschool'),hcheckin:TRIP.lockedPlace('hcheckin'),eikai:TRIP.lockedPlace('eikai'),pend:TRIP.arrPending214('NBO')};
/* C8 */
setup('DOH',[]);R.tab0=TRIP.lockedMode('city');setup('DOH',vids([A.DOH]));R.tab1=TRIP.lockedMode('city');
console.log(JSON.stringify(R));
''' % dict(page=json.dumps(PAGE))
R = json.loads(node(HARNESS + TRIPJS + SCEN).strip().splitlines()[-1])
for c in CODES:
    r = R[c]; n = r['n']; tag = '%s(街%d・寄り道%d・到着%d)' % (c, n['town'], n['xt'], n['arr'])
    ok(r['on'] and n['town'] >= 3 and n['arr'] >= 2 and n['dep'] >= 3, 'C0 %s 作り物の旅: 滞在中・表の数(到着は2組以上。2026-12-16: アテネのタクシーと地下鉄を1つの組にした)' % tag, r)
    ok(r['c1']['town'] and r['c1']['xt'] and r['c1']['dep'] and r['c1']['arr'] and r['c1']['pend'], 'C1 %s 着いた直後: 街・寄り道・出発は鍵、到着は開く' % tag, r['c1'])
    ok(r['c2']['town'] and r['c2']['xt'], 'C2 %s 到着の途中(最後の1か所が残る): 街はまだ鍵' % c, r['c2'])
    ok(r['c3']['town'] and r['c3']['g'] and r['c3']['xt'] and r['c3']['dep'] and not r['c3']['pend'], 'C3 %s 到着を全部終えた: 街は全部開く(順番の決まりがかかる組=ホテルの夜・ナイロビの空港のカフェ・ドーハのホテルの朝だけは、先に終える所があるので鍵のまま)・出発は必須が残るので鍵' % c, r['c3'])
    ok(r['c4']['dep'] and r['c4']['town'], 'C4 %s 必須を全部終えた: 出発の鍵が外れる' % c, r['c4'])
    ok(r['c5']['dep'] and r['c5']['town'] and r['c5']['xt'], 'C5 %s 出発の日: 到着が残っていても出発は開く・街は鍵' % c, r['c5'])
    ok(r['c6'], 'C6 %s チェックモード: 214 は何も閉じない(ページ側の __CHK でロックは全部外れる・地図の lockedIn も同じ)' % c, r.get('c6d'))
ok(R['ow'] == {'pend': True, 'xt': True, 'hsong': True}, 'C7a oneworld もスター券と同じ: 到着の手続きを終えるまで街と寄り道は開かない(2026-12-24 キング決定)', R['ow'])
ok(R['notrip'] == {'eikai': False, 'market': False, 'ticket': False}, 'C7b 券を買う前(旅の記録なし)は何も閉じない', R['notrip'])
h = R['hnd']
ok(h['here'] == 'HND' and not h['sage'] and not h['ticket'] and not h['hschool'] and not h['hcheckin'], 'C7c 羽田: 賢者・券の窓口・羽田のスクール・チェックインは 214 で閉じない', h)
ok(h['eikai'] and h['pend'], 'C7d 羽田にいる間、ナイロビの英会話カフェ(ナイロビの街)は閉じている(ナイロビの到着がまだ)', h)
ok(R['tab0'] is True and R['tab1'] is False, 'C8 ドーハの「街」タブ: 到着が残る間は鍵・終えたら開く', (R['tab0'], R['tab1']))

# ---- E 地図の光り ----
OMJS = open(os.path.join(ROOT, 'tour-src', 'onemap.js'), encoding='utf-8').read()
m = re.search(r' function states\(\)\{.*?return \{a:out,cur:cur,glow:glow\}\}', OMJS, re.S)
ok(bool(m), 'E0 onemap.js の states() に光る場所の一覧(glow)がある')
if m:
    EJS = r'''
var st={spots:[],pos:null},DONE={},LOCK={},BR={},INN={};
function inNew(i){return !!INN[st.spots[i].id]}   /* 1225: ホテルの中に、いま新しく入れる場所があるか(本物は test_hotel1225.py) */
function idx(id){for(var i=0;i<st.spots.length;i++)if(st.spots[i].id===id)return i;return -1}
function isDone(i){return !!DONE[st.spots[i].id]}function lockedIn(id){return !!LOCK[id]}function isBr(i){return !!BR[st.spots[i].id]}
var WAITI=-1;function waitSpot(){return WAITI}   /* 1225: 断られた後の出発カウンター(本物は test_depclock1225.py) */
function story217(){return null}   /* 217: 旅の順番で光らせる部分(TRIP を読む)は test_task217.py が本物のページで確かめる */
function proc224(){return -1}   /* 224: 手続き中は次の手続きだけ光らせる部分(TRIP を読む)は test_task224.py が本物のページで確かめる */
''' + m.group(0) + r'''
var IDS=['immig','bag','sim','taxi','market','safari','eikai','lounge','duty'];st.spots=IDS.map(function(x){return {id:x,m:'x'}});BR={eikai:1};
function run(pos,done,lock){st.pos=pos;DONE={};LOCK={};done.forEach(function(x){DONE[x]=1});lock.forEach(function(x){LOCK[x]=1});var S=states();return S.glow.map(function(i){return IDS[i]})}
var R={};
R.start=run('immig',[],['bag','sim','taxi','market','safari','eikai','lounge','duty']);
R.mid=run('immig',['immig'],['sim','taxi','market','safari','eikai','lounge','duty']);
R.last=run('sim',['immig','bag','sim'],['market','safari','eikai','lounge','duty']);
R.town=run('taxi',['immig','bag','sim','taxi'],['lounge','duty']);
R.one=run('market',['immig','bag','sim','taxi','market'],['lounge','duty']);
R.standOpen=run('safari',['immig','bag','sim','taxi'],['lounge','duty']);
R.dep=run('safari',['immig','bag','sim','taxi','market','safari','eikai'],['duty']);
R.chk=run('immig',[],[]);
INN={market:1};R.inn=run('market',['immig','bag','sim','taxi','market'],['lounge','duty']);R.innLock=run('safari',['immig','bag','sim','taxi','market'],['market','lounge','duty']);INN={};
console.log(JSON.stringify(R));
'''
    E = json.loads(node(EJS).strip())
    ok(E['start'] == ['immig'], 'E1 着いた直後: 光るのは最初の手続き(入国審査)だけ。2人がそこに立っていても、行ける場所がそこしかないので光る', E['start'])
    ok(E['mid'] == ['bag'], 'E2 手続きの途中: 次の手続き(荷物)だけ光る。街は光らない。立っている場所(済み)は光らない', E['mid'])
    ok(E['last'] == ['taxi'], 'E3 最後の手続きの前: 光るのは最後の手続きだけ', E['last'])
    ok(E['town'] == ['market', 'safari', 'eikai'], 'E4 到着の手続きを終えた: 街の行ける場所が全部光る(寄り道の英会話カフェも)。出発(鍵)は光らない', E['town'])
    ok(E['one'] == ['safari', 'eikai'], 'E5 街を1つ終えた: そこは赤いスタンプで光らず、光が1つ減る', E['one'])
    ok(E['standOpen'] == ['market', 'eikai'], 'E6 2人が立っている場所(まだ済んでいない)は光らせず、次に行く場所が光る', E['standOpen'])
    ok(E['dep'] == ['lounge'], 'E7 必須を全部終えた: 出発の最初の場所だけ光る(出発の中は順番)', E['dep'])
    ok(E['chk'] == ['bag', 'sim', 'taxi', 'market', 'safari', 'eikai', 'lounge', 'duty'], 'E8 鍵も旅の順番の情報もないとき: 立っている場所以外の済んでいない場所が全部光る(チェックモード・券の前は 217 で旅の順番に光る。test_task217.py)', E['chk'])
    ok(E['inn'] == ['safari', 'eikai'] and E['innLock'] == ['eikai'], 'E10 済んだホテルは、中に新しく入れる場所が開いても光らない(2026-12-28 キング「1か所は1回行けば終わる形に」「光っている所は、入れる所だけ」。12-25 の「中に新しい場所があるあいだは光る」をやめた)', (E['inn'], E['innLock']))
ok("(gl?' cur':'')" in OMJS and "if(gl){E('circle'" in OMJS and "(!a.done&&a.lock&&!a.br?' future':'')" in OMJS, 'E9 光の輪と黄色い札は光る場所全部に付く。霞むのは鍵の場所だけ')
for c in CODES:
    h = open(HTML[c], encoding='utf-8').read()
    ok('return {a:out,cur:cur,glow:glow}}' in h and "if(gl){E('circle'" in h, 'E10 %s: 新しい光り方が入っている' % PAGE[c])

# ---- D 画面の文 ----
blk = TRIPJS[TRIPJS.index('タスク214: 到着の手続きの順番'):TRIPJS.index('function xtra214(')]
code_only = re.sub(r'/\*.*?\*/', '', blk, flags=re.S)
ok(not re.search(r"'[^']*[぀-ヿ一-鿿][^']*'", code_only), 'D1 214 は画面の文を足していない(コメント以外に日本語の文字列なし)')
ok(not any(w in code_only for w in ('復習', 'テスト', '測定')), 'D2 「復習」「テスト」「測定」を出さない')

print('\n%s  (FAIL %d)' % ('ALL OK' if not fails else 'NG あり', len(fails)))
sys.exit(1 if fails else 0)
