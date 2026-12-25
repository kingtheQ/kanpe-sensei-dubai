/* ===== 知らない人との雑談・フリートーク・再訪の任意会話・きっかけ帳(キング 2026-12-16。設計 experience-design-v2.md 12章) =====
 * データは stalk_data.py / stalk_trouble.py(build.py の school_patch が全ページに入れる)。
 *  1. 地元のカフェ(タスク242 の「その国のカフェ」)の注文のあと、来た回数(CAF242.visits)で:
 *     1回目=何もしない / 2回目=ルル「Shall we talk to someone here?」→ きっかけ2択 / 3回目=3択 / 4回目=4択 /
 *     5回目から=知らない人とのフリートーク(3分・8往復・1日2回まで)。その日の3回目・声で話せないとき・AIが止まった直後は決まった台詞の雑談(c.rot の順に1つずつ。
 *     <都市>_chat5 → _rv_talk → _chat4 → _chat3 → はじめから。続けて同じきっかけは出ない。キング 2026-12-24「2つとも直す」)。
 *     「Not today.」を選んでも何も減らない。
 *  2. 地図の場所に2回目以降に来たとき、まだ見ていない再訪の会話(トラブル・食べ物)があれば、聞かずにそのままその会話に入る(キング 2026-12-22)。
 *     見終わった場所は、いつもの場面。1回目は今の本編のまま。
 *     2026-12-23 の再訪(rv1223_data.py。1回目に会った人がキングを覚えている会話)は、その人の場面(rvn)を見たあとだけ出す。
 *  3. どれも寄り道(trip.js afterScene が素通し): 日付・お金・進み具合・都市のクリア・出発の条件に何も足さない=1回チェックインすればクリアのまま。
 *  4. きっかけ帳: 雑談で選んで言えたきっかけの一言がたまる、ルルのポケットの持ち物。型ごとに並べるだけ(点数・回数・「復習」の語は出さない)。
 *  - 選択肢は文字だけ見せて読み上げない。選んだ1文だけを読む(タスク240)。画面の会話は英語だけ。
 *  - 端末に残すのは kanpe-stalk-v1 だけ(今日の日付・今日のフリートークの回数・きっかけ帳の文・決まった雑談の順番)。声・会話の中身は残さない。 */
var STALK=(function(){
 var D=/*STALKDATA*/null;
 var KEY='kanpe-stalk-v1';
 function today(){var d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
 var mem=(function(){var m={d:'',n:0,k:{},r:{}};try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&typeof o==='object'){
   if(typeof o.d==='string'&&o.d.length<12)m.d=o.d;if(typeof o.n==='number')m.n=Math.max(0,Math.min(99,o.n|0));
   if(o.k&&typeof o.k==='object')Object.keys(o.k).forEach(function(c){if(/^[a-z]{3}$/.test(c)&&Array.isArray(o.k[c]))m.k[c]=o.k[c].filter(function(t){return typeof t==='string'&&t.length<120}).slice(0,20)});
   if(o.r&&typeof o.r==='object')Object.keys(o.r).forEach(function(c){if(/^[a-z]{3}$/.test(c)&&typeof o.r[c]==='number')m.r[c]=Math.max(0,Math.min(99,o.r[c]|0))})}}catch(e){}return m})();
 function sv(){try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}}
 function codeOf(v){var m=/^([a-z]{3})_/.exec(String(v||''));return m?m[1]:null}
 function here(){var a=Object.keys(D.c);return a[0]||null}
 function stop(){try{if(typeof stopSay==='function')stopSay()}catch(e){}}
 function sayPicked(t,done){var ok=false;function k(){if(ok)return;ok=true;if(done)done()}try{(typeof sayD==='function'?sayD:say)(t,.9,1,k)}catch(e){k()}setTimeout(k,6000)}
 /* ---------- フリートークの回数(1日2回まで。日付は端末の今日) ---------- */
 function ftToday(){if(mem.d!==today()){mem.d=today();mem.n=0;sv()}return mem.n}
 function ftLeft(){return Math.max(0,D.ft.day-ftToday())}
 function canFree(){return typeof FT!=='undefined'&&!!FT.startStranger&&typeof SR!=='undefined'&&!!SR&&!(typeof PREF!=='undefined'&&PREF.silent)}
 /* ---------- ルルの2択(タスク242 のルルの案内と同じ見た目 #wait242) ---------- */
 var AINOTE='相手の声はAIで作っています';
 function ask(q,rows,cb,note){
  if(typeof CAF242!=='undefined'&&CAF242.css)CAF242.css();
  var o=document.createElement('div');o.id='wait242';o.setAttribute('role','dialog');o.setAttribute('data-stalk','1');
  var lu=document.createElement('div');lu.className='lu';var im=document.createElement('img');im.alt='';
  try{im.src=(typeof ARTBASE!=='undefined'?ARTBASE:'../assets/art/')+'npc/cd159-lulu.png'}catch(e){}im.onerror=function(){im.remove()};lu.appendChild(im);
  var qq=document.createElement('div');qq.className='q';var b=document.createElement('b');b.textContent='LULU';qq.appendChild(b);qq.appendChild(document.createTextNode(q));lu.appendChild(qq);o.appendChild(lu);
  var op=document.createElement('div');op.className='opt';o.appendChild(op);
  if(note){var nt=document.createElement('div');nt.className='ainote';nt.setAttribute('data-stalk-ai','1');nt.textContent=note;nt.style.cssText='margin-top:6px;font:700 12px/1.4 system-ui,sans-serif;color:#fffaf0;opacity:.85;text-align:center';o.appendChild(nt)}   /* 規約の行動規範: 相手の声がAIだと分かるように */
  var btns=[],sel=0,used=false;
  function paint(){btns.forEach(function(x,i){x.className=i===sel?'sel':''})}
  function close(){document.removeEventListener('keydown',kd,true);try{o.remove()}catch(e){}}
  function go(i){if(used)return;used=true;var r=rows[i];stop();close();sayPicked(r[1],function(){setTimeout(function(){cb(r[0])},150)})}
  rows.forEach(function(r,i){var x=document.createElement('button');x.type='button';x.setAttribute('data-stalk',r[0]);x.textContent=r[1];x.addEventListener('click',function(){sel=i;paint();go(i)});x.addEventListener('pointerenter',function(){sel=i;paint()});op.appendChild(x);btns.push(x)});
  function kd(e){if(used)return;if(e.key==='ArrowDown'||e.key==='ArrowRight'){sel=(sel+1)%btns.length;paint();e.preventDefault()}else if(e.key==='ArrowUp'||e.key==='ArrowLeft'){sel=(sel+btns.length-1)%btns.length;paint();e.preventDefault()}
   else if(e.key==='Enter'||e.key===' '){go(sel);e.preventDefault()}else if(e.key==='Escape'){used=true;stop();close();cb('no');e.preventDefault()}}
  document.addEventListener('keydown',kd,true);document.body.appendChild(o);paint();
  try{say(q,.95,1.35,null,'lulu')}catch(e){}}
 /* ---------- 1. 地元のカフェのあと ---------- */
 function cafePl(code){var c=D.c[code];var p0=null;try{Object.keys(PBY).forEach(function(k){var p=PBY[k];if(!p0&&p&&p.v&&p.v.indexOf(c.base)>=0)p0=p})}catch(e){}
  return {id:'stalk',snd:(p0&&(p0.snd||p0.id))||'cafe',tip:['Cafe'],v:[],cam:p0&&p0.cam||0}}
 /* 来た回数 n の場面(フリートークのときは null) */
 function chatFor(code,n){var c=D.c[code];if(!c||n<2)return null;if(n<=4)return c.chat[String(n)];return null}
 /* 5回目からの決まった雑談: 来るたびに次の場面へ(順番は端末に残す) */
 function rotFor(code){var a=D.c[code].rot,i=(mem.r[code]||0)%a.length;mem.r[code]=(i+1)%a.length;sv();return a[i]}
 function after(S0,cont){
  var code=codeOf(S0&&S0.vid),c=D.c[code];if(!c||typeof CAF242==='undefined'||window.__STALK_OFF)return false;
  var n=CAF242.visits(code);if(n<2)return false;
  ask(D.ask.q,D.ask.o,function(k){
   if(k!=='yes'){cont();return}
   if(n<D.c[code].frm){startChat(code,chatFor(code,n),cont);return}
   if(canFree()&&!FT.down()&&ftLeft()>0&&DLG[c.ft]){mem.n=ftToday()+1;sv();startVid(cafePl(code),c.ft,'stalk');return}
   startChat(code,rotFor(code),cont)},AINOTE);
  return true}
 function startChat(code,vid,cont){if(!vid||typeof DLG==='undefined'||!DLG[vid]){cont();return}startVid(cafePl(code),vid,'stalk')}
 /* フリートークの場面の台本(相手のあいさつ1往復)が終わったら、知らない人とのフリートークへ。終わったら場面を閉じる */
 function free(){
  var S=G.scene;if(!S||!S.d||!S.d.stalk){finishScene();return}
  /* 2026-12-25: AIが1回も返事をしないまま止まったときは、今日の回数(2回まで)を使わなかったことにする */
  FT.startStranger({ms:D.ft.ms,turns:D.ft.turns},function(r){if(r&&r.failed&&!r.ai&&ftToday()>0){mem.n--;sv()}finishScene()})}
 /* ---------- 2. 地図の場所に2回目以降に来たとき: まだ見ていない再訪の会話があれば、聞かずにそのまま入る(キング 2026-12-22) ---------- */
 function todOk(b){try{var t=b&&window.TODONLY&&window.TODONLY[b];return !t||typeof TOD==='undefined'||t.indexOf(TOD.now())>=0}catch(e){return true}}
 function todoOf(c,list){return list.filter(function(v){var nd=c.rvn&&c.rvn[v];return !(save.seen&&save.seen[v])&&typeof DLG!=='undefined'&&DLG[v]&&!(nd&&!(save.seen&&save.seen[nd]))&&todOk(nd)})}
 /* 2026-12-25: ホテルの中を選ぶ画面(hotel1225.js)用。その場面(base)の人の、待っている再訪の会話を1つ返す(なければ null)。出す条件は place と同じ */
 function wait(pl,base){
  try{if(!pl||window.__STALK_OFF)return null;var c=D.c[here()],l=c&&c.rv&&c.rv[pl.id];if(!l||!(save.seen&&save.seen[base]))return null;
   return todoOf(c,l).filter(function(v){return ((c.rvn&&c.rvn[v])||(c.rvb&&c.rvb[v]))===base})[0]||null}catch(e){return null}}
 function place(pl){
  try{
   if(!pl||!pl.v||!pl.v.length||pl.school||window.__STALK_OFF||G.view!=='map')return false;
   if(pl.hub&&!(pl.menu&&pl.menu.every(function(m){return save.seen&&save.seen[m[1]]})))return false;   /* 2026-12-23: ▶で選ぶ場所(タクシーか地下鉄か)は、選択肢を全部やったあとの再訪で出す */
   var code=here(),c=D.c[code];if(!c||!c.rv)return false;
   var list=c.rv[pl.id];if(!list)return false;
   var seen=0;pl.v.forEach(function(v){seen+=(save.seen&&save.seen[v])||0});if(seen<1)return false;   /* 1回目は今の本編のまま */
   var todo=todoOf(c,list);if(!todo.length)return false;   /* 2026-12-23: 覚えている人の再訪(rvn)は、その人の場面を見たあとだけ。その人が時間帯の決まった場面(TODONLY。朝食など)の人なら、その時間帯だけ */
   startVid(pl,todo[0],'stalk');
   return true}catch(e){return false}}
 /* ---------- 4. きっかけ帳 ---------- */
 function note(S0){
  try{var code=codeOf(S0&&S0.vid);if(!code||!S0.pick)return;var t0=S0.turns&&S0.turns.filter(function(T){return T&&T.opts})[0];if(!t0)return;
   var o=t0.opts.filter(function(x){return x.k===S0.pick})[0];if(!o)return;var txt=String(o.y||'').replace(/\*/g,'');var c=D.c[code];if(!c||!c.k[txt])return;
   var a=mem.k[code]||(mem.k[code]=[]);if(a.indexOf(txt)<0){a.push(txt);sv()}try{pocketBtn()}catch(e){}}catch(e){}}
 function cards(){var out=[];Object.keys(mem.k).forEach(function(code){(mem.k[code]||[]).forEach(function(t){out.push({code:code,text:t})})});return out}
 function typeOf(code,t){var c=D.all&&D.all[code];return (c&&c[t])||'hello'}
 var BCSS='#stalkBook{position:fixed;inset:0;z-index:3200;background:rgba(16,19,31,.86);display:flex;align-items:center;justify-content:center;padding:14px;box-sizing:border-box}'
  +'#stalkBook .bk{width:min(94%,640px);max-height:86vh;overflow:auto;background:#fffaf0;border:4px solid #10131f;border-radius:10px;padding:12px 14px;box-sizing:border-box;font:700 clamp(14px,3.6vw,18px)/1.35 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f}'
  +'#stalkBook h2{margin:0 0 8px;font-size:1.15em}#stalkBook h3{margin:10px 0 4px;font-size:.95em;color:#7a5b00}'
  +'#stalkBook button.cd{display:block;width:100%;text-align:left;margin:4px 0;padding:6px 8px;background:#fff;border:2px solid #10131f;border-radius:6px;font:inherit;color:inherit;cursor:pointer}'
  +'#stalkBook .ct{font-size:.75em;color:#555}#stalkBook .x{margin-top:10px;min-height:44px;width:100%;font:inherit;background:#ffe600;border:3px solid #10131f;border-radius:6px;cursor:pointer}';
 function book(){
  if(!document.getElementById('stalkBookCss')){var st=document.createElement('style');st.id='stalkBookCss';st.textContent=BCSS;document.head.appendChild(st)}
  var o=document.createElement('div');o.id='stalkBook';o.setAttribute('role','dialog');var bk=document.createElement('div');bk.className='bk';o.appendChild(bk);
  var h=document.createElement('h2');h.textContent='きっかけ帳';bk.appendChild(h);
  var cs=cards();
  if(!cs.length){var p=document.createElement('p');p.textContent='まだ からっぽ。カフェで話しかけると、ここにたまるよ。';bk.appendChild(p)}
  D.types.forEach(function(tp){
   var mine=cs.filter(function(x){return typeOf(x.code,x.text)===tp[0]});if(!mine.length)return;
   var h3=document.createElement('h3');h3.textContent=tp[1];bk.appendChild(h3);
   mine.forEach(function(x){var b=document.createElement('button');b.type='button';b.className='cd';b.textContent=x.text;var ct=document.createElement('div');ct.className='ct';ct.textContent=(D.city[x.code]||'');b.appendChild(ct);
    b.addEventListener('click',function(){try{stop();(typeof sayD==='function'?sayD:say)(x.text,.9,1,null)}catch(e){}});bk.appendChild(b)})});
  var x=document.createElement('button');x.type='button';x.className='x';x.textContent='とじる';x.addEventListener('click',function(){stop();try{o.remove()}catch(e){}});bk.appendChild(x);
  document.body.appendChild(o)}
 /* ルルのポケットのボタン: ナイロビは未来の声の水晶のポケット(crystal.js)の中に「きっかけ帳」を出す。ほかの都市は、きっかけが1枚でもたまったら地図に🎒を出す */
 function pocketBtn(){
  var b=document.getElementById('stalkPocket');
  if(document.getElementById('crysPocket')){if(b&&b.parentNode)b.parentNode.removeChild(b);return}   /* 水晶のポケットがあるときは、その中に「きっかけ帳」 */if(!cards().length){if(b&&b.parentNode)b.parentNode.removeChild(b);return}if(b)return;
  var ref=document.getElementById('sndBtn');if(!ref||!ref.parentNode)return;
  b=document.createElement('button');b.id='stalkPocket';b.type='button';b.className='btn sub';b.textContent='🎒';b.setAttribute('aria-label','ルルのポケット');
  b.addEventListener('click',function(){if(typeof PKMAP!=='undefined'&&PKMAP.menu)PKMAP.menu([{t:'きっかけ帳',f:book}]);else book()});ref.parentNode.insertBefore(b,ref)}   /* 2026-12-20: ポケットの中に「世界マップ」と「きっかけ帳」(pocketmap.js) */
 /* ---------- 寄り道の場面の後(trip.js afterScene から) ---------- */
 function done(S0,cont){
  var v=String(S0&&S0.vid||'');
  if(/^[a-z]{3}_cafe242[br]?$/.test(v)){if(after(S0,cont))return true;return false}
  if(/^[a-z]{3}_(chat[2-5]|ft|rv_\w+)$/.test(v)){note(S0);cont();return true}
  return false}
 function init(){
  Object.keys(D.c).forEach(function(code){var c=D.c[code];if(typeof SP==='undefined')return;
   Object.keys(c.chat).forEach(function(n){var v=c.chat[n];if(SP[c.base]&&!SP[v])SP[v]=SP[c.base]});if(SP[c.base]&&!SP[c.ft])SP[c.ft]=SP[c.base];
   Object.keys(c.rvb||{}).forEach(function(v){var b=c.rvb[v];if(SP[b]&&!SP[v])SP[v]=SP[b]})});
  if(typeof artIdFor==='function'){var a0=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||''),code=codeOf(v),c=code&&D.c[code],b=null;
    if(c&&/^[a-z]{3}_(chat[2-5]|ft)$/.test(v))b=c.base;else if(c&&c.rvb&&c.rvb[v])b=c.rvb[v];
    if(b&&typeof DLG!=='undefined'&&DLG[b])return a0({vid:b,d:DLG[b],hub:S.hub,ctx:S.ctx});return a0(S)}}
  if(typeof showMap==='function'){var m0=showMap;showMap=function(){var r=m0.apply(this,arguments);try{pocketBtn()}catch(e){}return r}}
  try{pocketBtn()}catch(e){}}
 return {init:init,after:after,done:done,place:place,wait:wait,free:free,book:book,cards:cards,ftLeft:ftLeft,note:note,
  reset:function(){mem={d:'',n:0,k:{},r:{}};sv()},state:function(){return JSON.parse(JSON.stringify(mem))},_D:function(){return D}}})();
