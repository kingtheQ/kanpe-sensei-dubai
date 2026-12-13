# -*- coding: utf-8 -*-
"""タスク212(恒常テスト・ブラウザ不要): 引きの手紙・都市ごとの「上達したね」・つづきから写真。
  A 文言: 14都市の手紙と一言がそろう。英語は英字だけ(数字なし)。日本語の字幕に「復習」「テスト」「測定」がない。人の名前を書かない(差出人は場所と役目)
  B 生成ページ: 全14都市・世界マップ・終わりの場面に 212 の仕組みが入っている。世界マップの「つづきから」の上に写真の枠・出発前の手紙
  C 動き(node と小さな作り物のページで trip.js を動かす):
    C1 着いた日の夜(必須が残っている)は手紙なし。次の日の夜は 夜の1枚→手紙(DOHA の次=Rovaniemi)→夢→朝。読んだら記録され、二度と出ない
    C2 記録 l212・u212 は読み直し(clean)で残る。はじめから(reset)で消える
    C3 上達の一言: 到着の手続きが残っている間は出ない。終えたあと、街の場面のあとに1回だけ(スタッフの声)。到着・出発の場面では出ない
    C4 字幕: 設定が英語だけ(intro=1)なら日本語を出さない
    C5 つづきから写真: 夜は今夜の写真・昼(場面のあと)はその日の写真・朝はアルバムの最後の1枚・旅の記録なしは null
    C6 夜を通らない出発: 手紙が未読なら letter212Go で1回だけ渡す
  実行: python3 tour-src/tests/test_task212.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'tour-src', 'trip.js')
fails = []
def ok(c, m):
    print(('OK   ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
def node(js):
    r = subprocess.run(['node', '-'], input=js, capture_output=True, text=True, timeout=60)   # 長いので標準入力で渡す
    if r.returncode: raise SystemExit('node の実行に失敗: ' + r.stderr[:800])
    return r.stdout
TRIPJS = open(SRC, encoding='utf-8').read()
CODES = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
NG = ['復習', 'テスト', '測定']

# ---- A 文言 ----
D = json.loads(node(TRIPJS + '\nconsole.log(JSON.stringify({L:TRIP.L212,U:TRIP.U212}))'))
ok(sorted(D['L']) == sorted(CODES) and sorted(D['U']) == sorted(CODES), 'A1 14都市の手紙と一言がそろう')
NEXT = {'NBO': 'Doha', 'DOH': 'Rovaniemi', 'RVN': 'Athens', 'ATH': 'Rome', 'FCO': 'Zurich', 'ZRH': 'Frankfurt', 'FRA': 'London', 'LON': 'Lisbon',
        'LIS': 'New York', 'JFK': 'Honolulu', 'HNL': 'Sydney', 'SYD': 'Singapore', 'SIN': 'Bangkok', 'BKK': 'Tokyo'}
ok(all(D['L'][c]['c'] == NEXT[c] for c in CODES), 'A2 手紙は次の都市から(スターの券の順)')
en = [D['L'][c]['t'] for c in CODES] + [D['L'][c]['f'] for c in CODES] + [D['U'][c]['e'] for c in CODES]
ok(all(re.fullmatch(r"[A-Za-z ,.!?'\n]+", t) for t in en), 'A3 英語は英字と記号だけ(数字なし)')
ja = [D['L'][c]['j'] + D['L'][c]['jf'] for c in CODES] + [D['U'][c]['j'] for c in CODES]
ok(not any(w in t for t in ja + en for w in NG), 'A4 「復習」「テスト」「測定」を出さない')
ok(not any(re.search(r'[0-9０-９]', t) for t in ja), 'A5 日本語の字幕に数字なし')
ok(len(set(D['U'][c]['e'] for c in CODES)) == 14 and len(set(D['L'][c]['t'] for c in CODES)) == 14, 'A6 都市ごとに違う文')
ok(all(len(D['U'][c]['e'].split()) <= 12 for c in CODES), 'A7 一言は短い(12語まで)')
SIG = ["G'day", 'No worries', 'Come hungry']   # 友達(fr_data)の決まり文句と重ねない
ok(not any(w in t for t in en for w in SIG), 'A8 友達の決まり文句と重ならない')
ok(D['L']['NBO']['c'] == 'Doha' and 'Istanbul' not in ''.join(en), 'A9 羽田→イスタンブール→ナイロビの便には手紙を付けない(滞在の都市だけ)')

# ---- B 生成ページ ----
PAGES = ['tour/index.html'] + ['tour/%s/index.html' % p for p in ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']]
for p in PAGES:
    h = open(os.path.join(ROOT, p), encoding='utf-8').read()
    ok('function letter212(' in h and 'up212Want(S0)' in h and 'letter212(lc,go)' in h and 't212sec()' in h, 'B1 %s: 手紙・一言・点検の見本が入っている' % p)
W = open(os.path.join(ROOT, 'world/index.html'), encoding='utf-8').read()
ok('id="cPhoto"' in W and 'TRIP.lastPhoto()' in W and 'TRIP.letter212Go(function(){fly(to)})' in W and 'function lastPhoto(' in W, 'B2 世界マップ: つづきから写真・出発前の手紙')
E = open(os.path.join(ROOT, 'tour/ending/index.html'), encoding='utf-8').read()
ok('function letter212(' in E, 'B3 終わりの場面にも同じ trip.js')

# ---- C 動き ----
HARNESS = r'''
var LS={};var localStorage={getItem:function(k){return Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null},setItem:function(k,v){LS[k]=String(v)},removeItem:function(k){delete LS[k]}};
function El(tag){this.tagName=tag;this.children=[];this.parent=null;this.attrs={};this.style={};this.textContent='';this.className='';this.L={};var me=this;
 this.classList={add:function(c){me.className+=' '+c},remove:function(){},toggle:function(){},contains:function(c){return (' '+me.className+' ').indexOf(' '+c+' ')>=0}}}
El.prototype.appendChild=function(c){if(c.parent)c.parent.removeChild(c);c.parent=this;this.children.push(c);return c};
El.prototype.insertBefore=function(c,ref){if(c.parent)c.parent.removeChild(c);c.parent=this;var i=this.children.indexOf(ref);if(i<0)this.children.push(c);else this.children.splice(i,0,c);return c};
El.prototype.removeChild=function(c){var i=this.children.indexOf(c);if(i>=0)this.children.splice(i,1);c.parent=null};
El.prototype.remove=function(){if(this.parent)this.parent.removeChild(this)};
El.prototype.setAttribute=function(k,v){this.attrs[k]=String(v)};El.prototype.getAttribute=function(k){return this.attrs[k]};
El.prototype.addEventListener=function(t,f){(this.L[t]=this.L[t]||[]).push(f)};El.prototype.removeEventListener=function(){};
El.prototype.focus=function(){};El.prototype.getContext=function(){var cv=this;return new Proxy({canvas:cv},{get:function(o,k){if(k in o)return o[k];return function(){return {width:0}}},set:function(o,k,v){o[k]=v;return true}})};
El.prototype.click=function(){(this.L.click||[]).slice().forEach(function(f){f({stopPropagation:function(){},preventDefault:function(){}})})};
function allText(e){var t=e.textContent||'';e.children.forEach(function(c){t+='|'+allText(c)});return t}
var body=new El('body'),head=new El('head');
var document={body:body,head:head,createElement:function(t){return new El(t)},createTextNode:function(t){var e=new El('#text');e.textContent=t;return e},
 getElementById:function(id){function f(e){if(e.id===id)return e;for(var i=0;i<e.children.length;i++){var r=f(e.children[i]);if(r)return r}return null}return f(head)||f(body)},
 querySelector:function(){return null},addEventListener:function(){},removeEventListener:function(){}};
function Image(){El.call(this,'img')};Image.prototype=Object.create(El.prototype);
var window={};var setTimeout=function(f){return 0};var clearTimeout=function(){};var setInterval=function(){return 0};var clearInterval=function(){};
var SAID=[];function sayAs(sp,t){SAID.push([sp,t])}
function ovs(){return body.children.slice()}
function top(){var c=body.children;return c[c.length-1]}
'''
SCEN = r'''
var R={};
function setup(code,n,seen){
 LS={};TRIP.reset();
 var legs=TRIP.LEGS.star.map(function(l,i){return {i:i,fr:l[0],to:l[1],d:null,f:0,l:0}});
 var i;for(i=0;i<legs.length;i++){legs[i].f=1;legs[i].l=1;if(legs[i].to===code)break}
 var t0=Date.now()-30*3600e3;
 LS['kanpe-trip-v1']=JSON.stringify({v:1,trip:1,rev:999,tk:'star',day:7,td:8,ph:'day',legs:legs,days:[{d:6,td:7,ph:{s:'raw',k:'face',f:0},led:[],pick:[],sp:0}],cur:{led:[],pick:[],bg:'dalley'},bun:1,r210:1,
  c:{code:code,t0:t0,n:n,ld:ymd(),lp:Date.now()}});
 var sv={};(seen||[]).forEach(function(v){sv[v]=1});LS['kanpe-tour-save-v1']=JSON.stringify({ticket:'star',seen:sv});
 TRIP.load();TRIP.setPage('doha')}
function ymd(){var o={};new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Qatar',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value});return o.year+'-'+o.month+'-'+o.day}
var ARR=['doh_immig1','doh_bag1','doh_sim1','doh_taxi'];
/* C1 */
setup('DOH',0,ARR);R.n0=TRIP.l212Due();R.here=TRIP.here();R.on=TRIP.stayOn();
setup('DOH',1,ARR);R.n1=TRIP.l212Due();
var st=TRIP.state();st.ph='night';st.nph={s:'raw',k:'snack',f:0};TRIP.save();
var done=0;TRIP.night(function(){done++});
var o1=top();R.nightCard=allText(o1).indexOf('DAY')>=0;o1.busy=false;o1.click();
var o2=top();R.letterAttr=o2.getAttribute('data-l212');R.letterSub=allText(o2);o2.click();
R.letterOpen=allText(top());R.jp=R.letterOpen.indexOf('キングとルルへ')>=0;
top().click();R.marked=!!(TRIP.state().l212&&TRIP.state().l212.DOH);R.morning=allText(top()).indexOf('DAY 8')>=0;
R.left=body.children.filter(function(e){return e.getAttribute&&e.getAttribute('data-l212')}).length;
R.after=TRIP.l212Due();
/* C2 */
TRIP.load();R.keep=!!(TRIP.state().l212&&TRIP.state().l212.DOH);
TRIP.reset();TRIP.load();R.gone=!TRIP.state().l212;
/* C3 */
body.children=[];
setup('DOH',0,['doh_immig1']);
R.u_before=TRIP.up212Want({vid:'doh_city_t1',d:{sp:'d_tea'},lastSp:'d_tea'});
setup('DOH',0,ARR);
R.u_arr=TRIP.up212Want({vid:'doh_taxi',d:{sp:'d_taxi'},lastSp:'d_taxi'});
R.u_lulu=TRIP.up212Want({vid:'doh_city_t1',d:{sp:'lulu'},lastSp:'lulu'});
R.u_ok=TRIP.up212Want({vid:'doh_city_t1',d:{sp:'d_tea'},lastSp:'d_tea'});
var cont=0;SAID=[];TRIP.afterScene({vid:'doh_city_t1',d:{sp:'d_tea'},lastSp:'d_tea'},function(){cont++});
var u=top();R.u_card=u&&u.getAttribute('data-u212');R.u_text=allText(u);R.u_voice=SAID.length?SAID[0][0]:'';
u.click();R.u_cont=cont;R.u_mark=!!(TRIP.state().u212&&TRIP.state().u212.DOH);
R.u_again=TRIP.up212Want({vid:'doh_city_s1',d:{sp:'d_shop'},lastSp:'d_shop'});
/* C4 */
body.children=[];LS['kd_prefs_v1']=JSON.stringify({intro:1});
TRIP.letter212('SIN',null,true);top().click();R.en_only=allText(top());top().click();
R.prev_nomark=!(TRIP.state().l212&&TRIP.state().l212.SIN);
LS['kd_prefs_v1']=JSON.stringify({intro:0});
/* C5 */
setup('DOH',1,ARR);
var p=TRIP.state();R.ph_day=TRIP.lastPhoto();p.ph='night';p.nph={s:'raw',k:'snack',f:0};R.ph_night=TRIP.lastPhoto();
p.ph='morning';p.cur={led:[],pick:[]};R.ph_morning=TRIP.lastPhoto();
TRIP.reset();R.ph_none=TRIP.lastPhoto();
/* C6 */
body.children=[];setup('DOH',1,ARR);R.pend=TRIP.l212Pending();var g=0;TRIP.letter212Go(function(){g++});top().click();top().click();R.go1=g;R.pend2=TRIP.l212Pending();
var g2=0;R.go2ret=TRIP.letter212Go(function(){g2++});R.go2=g2;
console.log(JSON.stringify(R));
'''
R = json.loads(node(HARNESS + TRIPJS + SCEN).strip().splitlines()[-1])
ok(R['here'] == 'DOH' and R['on'], 'C0 作り物の旅: ドーハに滞在中')
ok(R['n0'] is False, 'C1a 着いた日の夜(必須が残る)は手紙なし')
ok(R['n1'] is True, 'C1b 着いた次の日の夜は手紙が届く')
ok(R['nightCard'] and R['letterAttr'] == 'DOH' and 'Rovaniemi' in R['letterSub'], 'C1c 夜の1枚のあとにロヴァニエミからの手紙')
ok('Snow is falling' in R['letterOpen'] and R['jp'], 'C1d 開くと英語＋日本語の字幕')
ok(R['marked'] and R['morning'] and R['left'] == 0 and R['after'] is False, 'C1e 読んだら記録・続き(次の朝の1枚)へ・二度と出ない')
ok(R['keep'] and R['gone'], 'C2 記録は読み直しで残り、はじめからで消える')
ok(R['u_before'] is False and R['u_arr'] is False and R['u_lulu'] is False and R['u_ok'] is True, 'C3a 一言は到着後・街の場面・スタッフのときだけ')
ok(R['u_card'] == 'DOH' and 'You speak very clearly now' in R['u_text'] and R['u_voice'] == 'd_tea', 'C3b 場面のスタッフが一言(声もスタッフ)')
ok(R['u_cont'] == 1 and R['u_mark'] and R['u_again'] is False, 'C3c 1都市に1回')
ok('Sawasdee' in R['en_only'] and not re.search('[\u3040-\u30ff\u4e00-\u9fff]', R['en_only']), 'C4a 英語だけの設定では字幕を出さない')
ok(R['prev_nomark'], 'C4b チェックの見本は記録しない')
ok(R['ph_day'] and R['ph_day']['s'] == 'dalley', 'C5a 昼はその日の場面の写真')
ok(R['ph_night'] and R['ph_night']['k'] == 'snack', 'C5b 夜は今夜の写真')
ok(R['ph_morning'] and R['ph_morning']['k'] == 'face', 'C5c 朝はアルバムの最後の1枚')
ok(R['ph_none'] is None, 'C5d 旅の記録なしは写真なし')
ok(R['pend'] and R['go1'] == 1 and not R['pend2'] and R['go2ret'] is False and R['go2'] == 1, 'C6 夜を通らない出発で1回だけ手紙')

print('\n%d failed' % len(fails))
sys.exit(1 if fails else 0)
