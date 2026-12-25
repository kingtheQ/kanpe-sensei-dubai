/* ===== 友達からの手紙(タスク148) =====
   全モード共通の旅の出来事(PREF.silent に依存しない)。
   条件: 友達A(kanpe-friends-v1 の met 成立)の host 国の「次の国」C(LTD.pages[A].pg)に着いて、C のホテルの場所に初めて入ったとき、1人1通。
   生成は事前生成が本命: A の host 国のページか C のページを開いた(地図を見た)ときに、裏で中継の POST /letter へ頼み、保存する。間に合わないときは、ホテルに入った時点の地図でまた頼む。
   受け取り: ホテルの場所に入るときの割りこみ(EVSLOTS/evGate の lt スロット)で、フロントの1行の場面 → 手紙の画面。生成が無い・失敗した入場では何も起きない。
   保存: localStorage 'kanpe-letters-v1' = {gen:{A:1}, try:{A:n}, list:[{c, at, text, read, ts, fb?}]}。
     gen=生成は1回だけ(印がついたら二度と頼まない。保存した本文が正本) / try=失敗した回数(通算。何回失敗しても作らずに次の機会へ回す) / at=渡した時刻(0=まだ) / ts=保存した時刻 / read=読んだ(1) / fb=内部フラグ(代替の一言。画面は同じ)。
   材料: 性格(persona)＋国の事実1〜2件＋行動ダイジェスト(met・read・fu、seen の国ごとの大づかみな数、weak の英語文を最大2件)。日本語・個人情報・音声データは送らない。
   失敗(オフライン・中継なし・通信エラー・無料枠切れ・日本語混じり・形が悪い)は、gen にも list にも何も入れず try を1つ増やすだけ。エラーは出さず、ゲームは止めない。
   2026-12-25(キング「友だちの手紙は作らずに次回へ回してください」): 何回失敗しても代わりの文は届けない。次に地図を見たとき(前の失敗から10分以上)・次にページを開いたときに、また頼む。
     その国を出たあとに作れたとき(一度失敗した友達だけ)は、ホテルではなく手紙入れに未読で入れる。
   事実が1つも無い町だけは、AIに頼まず、その友達の CHAT の afterE(無ければ bye)を短い手紙として届ける(fb:1)。
   読み返し: スマホ(chat.js)の「手紙入れ」。未読は 📱 のバッジに足す。🔊 で友達の声(話者ID fr_<国コード>)。
   チェックモード(?check=1)の保存は check_shim.js が chk1: へ分ける(通常のセーブは触らない)。 */
var LTD=LETTERS_JSON,LTKEY='kanpe-letters-v1';
var LT=window.LT={busy:{},tried:{}};
function ltLoad(){
 var o={gen:{},try:{},list:[]};
 try{var s=JSON.parse(localStorage.getItem(LTKEY)||'null');
  if(s&&typeof s==='object'){
   if(s.gen&&typeof s.gen==='object')o.gen=s.gen;
   if(s.try&&typeof s.try==='object')o.try=s.try;
   if(Array.isArray(s.list))o.list=s.list.filter(function(x){return x&&typeof x==='object'&&typeof x.c==='string'&&LTD.persona[x.c]&&typeof x.text==='string'&&x.text})}}catch(e){}
 return o}
var LTS=LT.S=ltLoad();
function ltSave(){try{localStorage.setItem(LTKEY,JSON.stringify(LTS))}catch(e){}}
function ltRec(c){for(var i=0;i<LTS.list.length;i++){if(LTS.list[i].c===c)return LTS.list[i]}return null}
function ltWant(c){var p=LTD.pages[c];return !!(p&&p.pg&&FRS.met[c]&&!LTS.gen[c])}
/* ---- 材料 ---- */
var LT_ASCII=/^[\x20-\x7e‘’“”–—…]+$/;
function ltPick(arr,n){var a=arr.slice(),o=[];while(a.length&&o.length<n){o.push(a.splice(Math.floor(Math.random()*a.length),1)[0])}return o}
function ltDigest(c){
 var sv=(typeof save!=='undefined'&&save)||{},seen=sv.seen||{},a={met:FRS.met[c]?1:0,read:FRS.read[c]?1:0,fu:(seen['fr_'+c+'_trouble']>0?1:0)+(seen['fr_'+c+'_event']>0?1:0)},cnt={},n=0;
 Object.keys(seen).forEach(function(v){var m=/^([a-z]+)_/.exec(v),lb=m&&LTD.seenLabel[m[1]];if(lb&&seen[v]>0)cnt[lb]=(cnt[lb]||0)+Math.min(seen[v],9)});
 var ks=Object.keys(cnt).sort(function(x,y){return cnt[y]-cnt[x]}).slice(0,8);
 if(ks.length){a.seen={};ks.forEach(function(k){a.seen[k]=cnt[k]})}
 var w=(sv.weak||[]).map(function(x){return String(x&&x.c||'').replace(/\*/g,'').replace(/\s+/g,' ').trim()}).filter(function(t){return t&&t.length<=140&&LT_ASCII.test(t)}).slice(0,2);
 if(w.length)a.weak=w;
 return a}
function ltBody(c){
 var p=LTD.pages[c],f=FRD.f[c];
 return JSON.stringify({friend:{name:f.name,city:LTD.city[c],persona:LTD.persona[c]},facts:ltPick(LTD.facts[c]||[],Math.random()<.5?1:2),actions:ltDigest(c),place:'the hotel in '+LTD.city[p.pg]})}
function ltUrl(){return (typeof RELAY_URL==='string'&&/^https:\/\//.test(RELAY_URL))?RELAY_URL.replace(/\/+$/,'')+'/letter':''}
/* 返ってきた手紙が使えるか: 英語だけ(日本語混じりは捨てる)・40〜700字 */
function ltClean(t){
 if(typeof t!=='string')return '';t=t.replace(/\r/g,'').trim();
 if(t.length<40||t.length>700||!LT_ASCII.test(t.replace(/\n/g,' ')))return '';
 return t}
function ltAdd(c,text,fb){
 if(LTS.gen[c]||ltRec(c))return;
 var r={c:c,at:0,text:text,read:0,ts:Date.now()};if(fb)r.fb=1;
 LTS.list.push(r);LTS.gen[c]=1;ltSave()}
function ltFallback(c){var f=FRD.f[c]||{},t=String(f.afterE||f.bye||'').trim();if(t)ltAdd(c,t,1)}
function ltFail(c){
 LTS.try[c]=Math.min(999,(LTS.try[c]||0)+1);ltSave()}
/* その国を出たあとに作れた手紙: 手紙入れに未読で入れる(ホテルの場面はもう来ないため) */
function ltMail(c){var r=ltRec(c);if(!r||r.at)return;r.at=Date.now();ltSave();try{if(window.FR&&FR.btn&&!window.__CHK)FR.btn(1)}catch(e){}}
LT.waitMs=600000;   /* 失敗したあと、同じページで次に頼むまでの間(10分)。何度も呼び続けない */
function ltGen(c,late){
 if(LT.busy[c]||LTS.gen[c])return;LT.busy[c]=1;LT.tried[c]=Date.now();
 function end(){LT.busy[c]=0}
 if(!(LTD.facts[c]||[]).length){ltFallback(c);end();return}   /* 事実が1つも無い町: 作らずに、友達の一言で届ける */
 var url=ltUrl();
 if(!url||navigator.onLine===false){LT.tried[c]=0;ltFail(c);end();return}   /* 頼んでいないので、つながったら次に地図を見たときすぐ頼む */
 var ac=window.AbortController?new AbortController():null,to=setTimeout(function(){try{if(ac)ac.abort()}catch(e){}},14000),body;
 try{body=ltBody(c)}catch(e){ltFail(c);end();return}
 try{
  fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:body,cache:'no-store',signal:ac?ac.signal:undefined})
   .then(function(r){if(!r.ok)throw 0;return r.json()})
   .then(function(j){clearTimeout(to);var t=ltClean(j&&j.letter);if(!t)throw 0;ltAdd(c,t,0);if(late)ltMail(c);end()})
   .catch(function(){clearTimeout(to);ltFail(c);end()})}
 catch(e){clearTimeout(to);ltFail(c);end()}}
/* 地図を見たとき・ページを開いたとき: 事前生成。失敗したら10分あけて、次に地図を見たときにまた頼む。一度失敗したまま国を出た友達のぶんは、ほかの国のページでも頼む */
LT.tick=function(){
 Object.keys(LTD.pages).forEach(function(c){
  if(!ltWant(c)||(LT.tried[c]&&Date.now()-LT.tried[c]<LT.waitMs))return;
  var host=(FRD.f[c]||{}).host,pg=LTD.pages[c].pg;
  if(FRPAGE===host||FRPAGE===pg)ltGen(c);else if(LTS.try[c]>0)ltGen(c,1)})};
/* 割りこみが始まったのに渡せていないもの(途中で閉じた等): 手紙入れに入れる */
LT.repair=function(){
 var f=(typeof save!=='undefined'&&save&&save.ev&&save.ev.fired)||{},ch=0;
 LTS.list.forEach(function(r){if(!r.at&&f['lt_'+r.c]){r.at=Date.now();ch=1}});
 if(ch)ltSave()};
LT.isFront=function(v){return Object.prototype.hasOwnProperty.call(LTD.hotel,v)};
LT.has=function(){return LTS.list.some(function(r){return r.at>0})};
LT.unread=function(){var n=0;LTS.list.forEach(function(r){if(r.at>0&&!r.read)n++});return n};
/* ---- 割りこみ(evGate): 保存された手紙があって、まだ渡していないときだけ通す ---- */
LT.ok=function(x){var r=ltRec(x.lt);if(r&&!r.at)return true;if(!r)LT.tick();return false};
LT.friendHere=function(){var o='';Object.keys(LTD.pages).forEach(function(c){if(LTD.pages[c].pg===FRPAGE)o=c});return o};
/* フロント場面が終わったとき(evFinish): 手紙の画面を開き、閉じたら続きへ */
LT.show=function(cont){
 var c=LT.friendHere(),r=c&&ltRec(c);
 function go(){if(cont)cont();else showMap()}
 if(!r){go();return}
 if(!r.at)r.at=Date.now();r.read=1;ltSave();
 ltOverlay(r,go)};
/* ---- 画面 ---- */
var LTCSS='.ltv{position:fixed;inset:0;z-index:9100;background:rgba(10,14,28,.7);display:flex;align-items:center;justify-content:center;padding:12px}.ltv[hidden]{display:none}'
+'.ltp{width:min(92vw,372px);max-height:96%;display:flex;flex-direction:column;gap:10px;color:#2a1a10}'   /* 2026-12-26: 黄色い四角をやめて、下に便箋(trip.js の paper)を置く */
+'.ltp .lth{flex:none;display:flex;align-items:center;gap:10px}.ltp .lta{width:44px;height:44px;border-radius:50%;background:#fff center top/cover no-repeat;border:2px solid #2a1a10;flex:none}.ltp .ltn{flex:1;font-weight:800;font-size:17px;color:#f4f1e8}'
+'.ltp button{border:3px solid #2a1a10;border-radius:8px;background:#fff;font-size:20px;min-width:44px;min-height:44px;cursor:pointer;padding:0 8px;font-family:inherit;color:#2a1a10}'
+'.ltp .ltt{flex:0 1 auto;min-height:0;display:flex}.ltp .ltt .lp26{max-height:100%}'
+'.ltenv{display:flex;align-items:center;gap:10px;width:100%;box-sizing:border-box;min-height:64px;padding:8px 12px;border:3px solid #2a1a10;border-radius:4px;background:#fffef9;color:#1c2233;font-family:inherit;font-weight:800;font-size:18px;text-align:left;cursor:pointer;border-left:10px solid #c8182a;border-right:10px solid #143fb0}.ltenv i{font-style:normal;font-size:26px;line-height:1}.ltenv b{flex:1}.ltenv u{text-decoration:none;color:#2f6fde}'
+'.ltbar{display:flex;gap:10px;justify-content:flex-end;flex:none}.ltbar button{min-width:52px;min-height:44px;border:3px solid #2a1a10;border-radius:8px;background:#fffef9;font-size:20px;cursor:pointer;padding:0 10px;font-family:inherit;color:#2a1a10}.frl .lp26{align-self:center;width:100%;flex:none}.frl .lp26-sc{overflow:visible}';
/* 友だちの手紙の便箋(ふつうの画面・スマホの手紙入れ・ホノルルの朝の手紙で同じ紙)。英語は前の約2倍: 18px→36px */
var LTPX=36;
function ltPaper(r){return TRIP.paper({code:TRIP.FCODE[r.c]||'HND',from:((FRD.f[r.c]||{}).name||'')+(LTD.city[r.c]?', '+LTD.city[r.c]:''),en:r.text,px:LTPX})}
function ltStyle(){if(LT.css)return;LT.css=1;var st=document.createElement('style');st.textContent=LTCSS;document.head.appendChild(st)}
function ltNote(r){if(!r.fb&&typeof AIRP!=='undefined')AIRP.note(r.text,'letter',LTD.city[r.c])}   /* AIが書いた手紙だけ、せっていから知らせられる(aireport1225.js) */
function ltSpeak(r){try{stopSay()}catch(e){}try{say(r.text,.9,1,function(){},'fr_'+r.c)}catch(e){}}
function ltOverlay(r,done){
 ltNote(r);ltStyle();var f=FRD.f[r.c]||{},v=document.createElement('div');v.className='ltv';
 v.innerHTML='<div class="ltp"><div class="lth"><div class="lta"></div><div class="ltn"></div><button type="button" class="ltsp" aria-label="Listen">🔊</button><button type="button" class="ltx" aria-label="Close">✕</button></div><div class="ltt"></div></div>';
 v.querySelector('.lta').style.backgroundImage=frAvatar(r.c);v.querySelector('.ltn').textContent=f.name||'';var pp=ltPaper(r);v.querySelector('.ltt').appendChild(pp);
 document.body.appendChild(v);TRIP.paperFit(pp);pp.addEventListener('click',function(){if(TRIP.paperMore(pp))TRIP.paperDown(pp)});   /* 紙を押すと下へ送る。閉じるのは ✕ だけ */
 var closed=false;function close(){if(closed)return;closed=true;try{stopSay()}catch(e){}if(v.parentNode)v.parentNode.removeChild(v);if(FR.btn)try{FR.btn(1)}catch(e){}done()}
 v.querySelector('.ltsp').addEventListener('click',function(){ltSpeak(r)});
 v.querySelector('.ltx').addEventListener('click',close)}
/* 手紙入れ(スマホの画面。chat.js の frLetters から): 一覧 → 1通を開く(🔊つき)。未読の印は読むと消える */
LT.render=function(u,avatar){
 ltStyle();var list=u.list;list.innerHTML='';u.nm.textContent='✉';
 var rs=LTS.list.filter(function(r){return r.at>0}).sort(function(a,b){return b.at-a.at});
 function row(r){
  var d=document.createElement('button');d.type='button';d.className='ltenv ltrow';var f=FRD.f[r.c]||{};
  [['i','✉'],['b',f.name||''],['u',r.read?'':'●']].forEach(function(x){var e=document.createElement(x[0]);e.textContent=x[1];d.appendChild(e)});d.addEventListener('click',function(){open(r)});list.appendChild(d)}
 function open(r){
  ltNote(r);list.innerHTML='';r.read=1;ltSave();try{FR.btn(1)}catch(e){}
  u.av.hidden=false;u.av.style.backgroundImage=avatar(r.c);u.nm.textContent=(FRD.f[r.c]||{}).name||'';
  var bar=document.createElement('div');bar.className='ltbar';
  function bt(t,l,fn){var b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-label',l);b.addEventListener('click',fn);bar.appendChild(b)}
  bt('🔊','Listen',function(){ltSpeak(r)});bt('✉','Letters',function(){u.av.style.backgroundImage='none';LT.render(u,avatar)});
  list.appendChild(bar);var pp=ltPaper(r);list.appendChild(pp);TRIP.paperFit(pp);list.scrollTop=0}
 u.av.hidden=true;u.av.style.backgroundImage='none';
 rs.forEach(row)};
/* ---- つなぎ: 絵(フロントの場面はホテルの絵を借りる)・地図に戻ったとき ---- */
var __ltAI=artIdFor;artIdFor=function(S){
 var v=String(S&&S.vid||'');
 if(LT.isFront(v)){var hv=LTD.hotel[v],rv=hv&&DLG[hv];if(rv){try{return __ltAI({vid:hv,d:rv,hub:null,ctx:null})}catch(e){}}return null}
 return __ltAI(S)};
var __ltSM=showMap;showMap=function(){var r=__ltSM.apply(this,arguments);try{LT.repair();LT.tick();if(window.FR&&FR.btn&&!window.__CHK&&!/[?&]fr=off/.test(location.search))FR.btn(1)}catch(e){}return r};
setTimeout(function(){try{LT.repair();LT.tick()}catch(e){}},1800);
