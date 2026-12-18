/* ===== 天気(タスク122): 実況の取得・地図の気温と湿度・場面の色づけと雨/雪の重ね絵 =====
 * データ: Open-Meteo(キー不要・CC-BY 4.0・非営利の無料枠)。送るのは「都市の固定の座標」だけ。端末の位置・個人情報・記録は送らない。
 * 失敗(オフライン・時間切れ・形がちがう)のときは、その都市の典型値(月ごとの平年の概数)にもどる。
 * 時間帯(朝・昼・夕・夜)は旅の中の時刻(タスク117/032の TRIP.hourNow)のまま。ここは天気と気温・湿度だけを扱い、時刻の色づけはしない。
 * 置き場所: 世界マップ(world/)は取得と表示だけ。場面の重ね絵は tour/ の各ページ(build.py の common() が場面の始まりで WX.scene(S) を呼ぶ)。
 */
var WX=(function(){
 var KEY='kanpe-wx-v1',FRESH=30*60*1000,STALE=6*3600*1000,TMO=6000;
 /* 都市: 座標は世界マップの空港と同じ。T=月ごとの平均気温(℃)・H=月ごとの平均湿度(%)。どちらも典型値の概数(実況ではない) */
 var CITY={
  haneda:{lat:35.55,lon:139.78,T:[5.4,6.1,9.4,14.3,18.8,21.9,25.7,27.1,23.8,18.5,13,8.1],H:[52,53,57,62,68,75,76,74,76,71,66,57]},
  narita:{lat:35.77,lon:140.39,T:[5.4,6.1,9.4,14.3,18.8,21.9,25.7,27.1,23.8,18.5,13,8.1],H:[52,53,57,62,68,75,76,74,76,71,66,57]},
  guam:{lat:13.48,lon:144.8,T:[26.5,26.5,27,27.5,28,28,27.5,27.5,27.5,27.5,27.5,27],H:[80,79,78,78,79,81,83,84,83,82,81,81]},
  dubai:{lat:25.25,lon:55.37,T:[19,20,22.5,26.5,31,33.5,35,35,32.5,29,24.5,21],H:[65,63,58,50,46,50,54,56,58,58,60,64]},
  nairobi:{lat:-1.32,lon:36.93,T:[17.5,18.5,18.5,18,17,16,15,15.5,17,18,17.5,17],H:[65,62,66,75,77,73,73,70,64,65,72,72]},
  doha:{lat:25.27,lon:51.61,T:[17.5,18.5,21.5,26,31.5,34.5,35.5,35.5,33,29.5,24,19.5],H:[70,68,60,52,45,50,57,60,62,63,64,68]},
  rovaniemi:{lat:66.56,lon:25.83,T:[-11.5,-10.5,-6.5,0,7,13,16,13,7.5,1,-5,-9],H:[88,86,80,73,66,68,73,79,85,89,90,89]},
  athens:{lat:37.94,lon:23.94,T:[10,10.5,12.5,16.5,21.5,26.5,29,29,24.5,20,15.5,11.5],H:[71,69,67,62,56,48,44,46,56,67,72,73]},
  rome:{lat:41.8,lon:12.25,T:[8,9,11,14,18.5,22.5,25.5,25.5,21.5,17,12,8.5],H:[76,72,70,70,67,64,59,61,68,74,77,77]},
  zurich:{lat:47.38,lon:8.54,T:[0.5,1.5,5,9,13.5,17,19,18.5,14.5,10,4.5,1.5],H:[82,77,70,65,66,67,66,70,75,81,84,84]},
  frankfurt:{lat:50.11,lon:8.66,T:[1,2,6,10,14.5,17.5,19.5,19,15,10,5,2],H:[83,78,71,64,64,64,63,66,73,80,85,85]},
  honolulu:{lat:21.32,lon:-157.92,T:[23.5,23.5,24,25,26,27,27.5,28,27.5,27,25.5,24],H:[66,64,62,60,60,60,59,59,60,63,66,67]},
  sydney:{lat:-33.94,lon:151.18,T:[23,23,21.5,19,16,13.5,12.5,14,16,18.5,20,22],H:[64,66,66,65,66,66,62,58,57,59,62,62]},
  singapore:{lat:1.36,lon:103.99,T:[27,27.5,28,28,28.5,28.5,28,28,28,28,27.5,27],H:[84,82,82,83,82,81,81,81,82,82,85,86]},
  london:{lat:51.53,lon:-0.13,T:[5,5.5,7.5,10,13.5,16.5,19,18.5,15.5,12,8,5.5],H:[83,79,73,68,67,67,66,70,75,81,84,85]},
  lisbon:{lat:38.77,lon:-9.13,T:[11.5,12.5,14.5,16,18.5,22,24,24.5,22.5,19,15,12.5],H:[77,73,70,68,66,63,60,62,68,74,78,78]},
  newyork:{lat:40.64,lon:-73.78,T:[0.5,1.5,5.5,11.5,17,22,25,24.5,20.5,14.5,9,3.5],H:[64,62,60,59,64,66,66,67,67,65,64,64]},
  bangkok:{lat:13.69,lon:100.75,T:[27.5,29,30,30.5,30,29.5,29,28.5,28.5,28.5,28,27],H:[65,65,66,69,73,75,76,78,80,78,69,63]},
  helsinki:{lat:60.32,lon:24.96,T:[-4,-5,-1,4.5,10.5,15,18,16.5,11.5,6,1.5,-2],H:[87,85,80,72,66,70,73,78,83,86,89,89]},
  madrid:{lat:40.49,lon:-3.57,T:[6,7.5,10.5,12.5,16.5,22,25.5,25,20.5,15,9.5,6.5],H:[74,67,58,57,52,43,35,37,47,62,71,76]},
  lima:{lat:-12.02,lon:-77.11,T:[22.5,23.5,23.5,21.5,19.5,18,17,16.5,16.5,17.5,19,21],H:[81,80,80,82,83,84,85,85,84,83,82,81]},
  cusco:{lat:-13.54,lon:-71.94,T:[13,13,13,12.5,11.5,10,9.5,10.5,12,13.5,13.5,13],H:[70,72,70,64,55,48,46,48,53,58,60,67]},
  miami:{lat:25.79,lon:-80.29,T:[20,21,22.5,24.5,26.5,28,29,29,28,26,23.5,21],H:[72,70,69,67,70,74,73,74,76,73,72,72]},
  dallas:{lat:32.9,lon:-97.04,T:[7.5,10,14,18.5,23,27.5,30,30,25.5,19.5,12.5,8],H:[65,63,60,62,66,63,58,58,63,63,65,65]},
  istanbul:{lat:41.26,lon:28.82,T:[6,6,8,12.5,17.5,22.5,25,25,21,16.5,12,8],H:[77,75,73,70,68,63,61,63,67,74,77,78]},
  addis:{lat:8.98,lon:38.8,T:[16,17,18.5,18.5,18,16.5,15.5,15.5,16,16,15.5,15],H:[52,50,54,62,63,75,82,83,74,57,49,49]},
  bogota:{lat:4.7,lon:-74.15,T:[14,14.5,14.5,14.5,14.5,14,13.5,13.5,13.5,14,14.5,14],H:[80,79,80,82,82,81,79,78,79,82,83,82]},
  houston:{lat:29.98,lon:-95.34,T:[11,13,17,20.5,25,28,29.5,29.5,26.5,21.5,16,12],H:[74,72,71,73,75,75,75,74,75,73,74,74]}};
 /* 場面のページ(tour/ の各ページ)が使うタイムゾーン → 都市。ページごとに1つずつ(build.py の common(o, tz)) */
 var TZCITY={'Africa/Nairobi':'nairobi','Asia/Qatar':'doha','Europe/Helsinki':'rovaniemi','Europe/Athens':'athens','Europe/Rome':'rome','Europe/Zurich':'zurich','Europe/Berlin':'frankfurt','Pacific/Honolulu':'honolulu','Australia/Sydney':'sydney','Asia/Singapore':'singapore','America/New_York':'newyork','Europe/Lisbon':'lisbon','Europe/London':'london','Asia/Bangkok':'bangkok'};
 var pageCity=null;
 function ok(n,a,b){return typeof n==='number'&&isFinite(n)&&n>=a&&n<=b}
 /* 天気コード(WMO)→ 4種類。霧は曇り・雷雨は雨 */
 function kind(code){
  if(!ok(code,0,99))return 'clear';code=Math.floor(code);
  if(code<=1)return 'clear';
  if(code<=3||code===45||code===48)return 'cloudy';
  if((code>=71&&code<=77)||code===85||code===86)return 'snow';
  if((code>=51&&code<=67)||(code>=80&&code<=82)||code>=95)return 'rain';
  return 'cloudy'}
 /* 降りの強さ(0.6 弱い / 1 ふつう / 1.6 強い) */
 function force(code){
  if(code===51||code===56||code===61||code===66||code===71||code===77||code===80||code===85)return .6;
  if(code===65||code===67||code===75||code===82||code===86||code>=95)return 1.6;
  return 1}
 /* その都市の「いまの時」: そのページの都市は旅の中の時刻(TRIP.hourNow)、ほかは経度からの概算 */
 function hourOf(id){
  try{if(id===pageCity&&typeof TRIP!=='undefined'&&TRIP.hourNow&&pageTz){var h=TRIP.hourNow(pageTz);if(h>=0)return h}}catch(e){}
  var c=CITY[id],u=new Date().getUTCHours()+new Date().getUTCMinutes()/60;
  return c?Math.floor(((u+c.lon/15)%24+24)%24):12}
 var pageTz=null;
 /* 典型値: 月の平均 ± 時間帯のずれ(朝すこし涼しい・昼すこし暑い・夜すこし涼しい)。気温が高いほど、昼は湿度が下がる */
 function typical(id,hour){
  var c=CITY[id];if(!c)return null;
  var m=new Date().getMonth(),h=(typeof hour==='number'&&hour>=0)?hour:12;
  var d=(h>=5&&h<9)?-2:(h>=9&&h<17)?1.5:(h>=17&&h<21)?-.5:-2.5;
  return {T:Math.round(c.T[m]+d),H:Math.max(10,Math.min(99,Math.round(c.H[m]-d*1.5))),C:'clear',F:1,typ:1}}
 /* ---------- 記録(30分) ---------- */
 var mem=null;
 function read(){if(mem)return mem;try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&typeof o==='object'&&typeof o.t==='number'&&o.d&&typeof o.d==='object'){mem=o;return mem}}catch(e){}mem={t:0,d:{}};return mem}
 function write(){try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}}
 function clean(r){
  if(!r||typeof r!=='object')return null;
  var T=r.temperature_2m,H=r.relative_humidity_2m,C=r.weather_code;
  if(!ok(T,-90,60)||!ok(H,0,100)||!ok(C,0,99))return null;
  return {T:Math.round(T),H:Math.round(H),C:kind(C),F:force(Math.floor(C)),code:Math.floor(C)}}
 /* 取れているぶん(30分以内は実況・6時間以内は古い実況)を返し、なければ典型値 */
 function peek(id){
  var m=read(),r=m.d[id],age=Date.now()-m.t;
  if(r&&age<STALE&&ok(r.T,-90,60))return {T:r.T,H:r.H,C:r.C,F:r.F||1,typ:0,old:age>=FRESH?1:0};
  return typical(id,hourOf(id))}
 function stale(ids){var m=read(),age=Date.now()-m.t;if(age<FRESH){for(var i=0;i<ids.length;i++)if(!m.d[ids[i]])return true;return false}return true}
 /* ---------- 取得 ---------- */
 var busy=false,waiters=[],failAt=0;
 function url(ids){
  var la=[],lo=[];ids.forEach(function(i){la.push(CITY[i].lat);lo.push(CITY[i].lon)});
  return 'https://api.open-meteo.com/v1/forecast?latitude='+la.join(',')+'&longitude='+lo.join(',')+'&current=temperature_2m,relative_humidity_2m,weather_code&timezone=auto'}
 function fetchIds(ids,done){
  if(typeof fetch!=='function'){done(false);return}
  var ctl=typeof AbortController==='function'?new AbortController():null,tm=setTimeout(function(){try{ctl&&ctl.abort()}catch(e){}},TMO),fin=false;
  function end(v){if(fin)return;fin=true;clearTimeout(tm);done(v)}
  fetch(url(ids),ctl?{signal:ctl.signal}:{}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
   var arr=Array.isArray(j)?j:[j],got=0,m=read(),d={};
   Object.keys(m.d).forEach(function(k){d[k]=m.d[k]});
   ids.forEach(function(id,i){var v=clean(arr[i]&&arr[i].current);if(v){d[id]=v;got++}});
   if(got){mem={t:Date.now(),d:d};write()}
   end(got>0)}).catch(function(){end(false)})}
 /* get(ids, cb): すぐ(記録か典型値で) cb を呼び、実況が取れたらもう一度 cb を呼ぶ */
 function get(ids,cb){
  ids=ids.filter(function(i){return CITY[i]});
  function now(){var o={};ids.forEach(function(i){o[i]=peek(i)});return o}
  cb(now());
  if(!stale(ids)||Date.now()-failAt<120000)return;   /* 取れなかったあとの2分間は、またすぐには取りにいかない */
  waiters.push({ids:ids,cb:cb,now:now});
  if(busy)return;busy=true;
  var all=[];waiters.forEach(function(w){w.ids.forEach(function(i){if(all.indexOf(i)<0)all.push(i)})});
  fetchIds(all,function(good){
   busy=false;var ws=waiters;waiters=[];if(!good)failAt=Date.now();
   if(good)ws.forEach(function(w){try{w.cb(w.now())}catch(e){}})})}
 function label(r){return r?((r.typ?'~':'')+r.T+'° '+r.H+'%'):''}
 /* ---------- 場面の重ね絵 ---------- */
 /* 屋外の絵(ファイル名で判定) */
 var OUTRE=/street|safari|market|pool|corniche|souq|village|balcony|taxi/;
 /* コードで描く外の場面(bg 名) */
 var OUTBG={taxi:1,dtaxi:1,calley:1,csouq:1,crest:1,ccorn:1,rvil:1,rrein:1,safariK:1,marketK:1};
 /* 室内の絵: 窓の部分だけ連動(絵の 1536×960 の中の [x,y,幅,高さ]) */
 var WIN={
  'nairobi-hotel-room-v2.png':[[15,87,375,570]],
  'athens-hotel-v4.png':[[440,262,272,300]],   /* v4: 窓のガラス(x440〜712・y262〜562)だけ */
  'rome-hotel-v2.png':[[183,72,720,690]],
  'zurich-hotel-v2.png':[[1104,99,381,555]],
  'frankfurt-hotel-v2.png':[[264,129,435,540],[729,129,390,540],[1269,129,240,540]],
  'lisbon-hotel-v2.png':[[807,84,516,540]],
  'london-hotel-v1.png':[[180,78,825,624]],
  'bangkok-hotel-v2.png':[[909,108,360,564]],
  'honolulu-hotel-v2.png':[[312,78,891,744]],
  'honolulu-hotel-v3.png':[[252,145,780,400],[252,545,568,130]],   /* v3: ベランダの引き戸のガラス(x252〜1032・y145〜675)。右下はソファが前にあるので外す */
  'newyork-hotel-v1.png':[[165,78,840,621]],
  'sydney-hotel-v2.png':[[786,160,138,436],[1100,160,332,440]],
  'singapore-hotel-v2.png':[[873,39,495,615]]};
 function cfgOf(S){
  var id=null,f=null,bg=S&&S.d&&S.d.bg;
  try{if(typeof artIdFor==='function')id=artIdFor(S);if(id&&typeof ART!=='undefined'&&ART[id])f=ART[id].bg}catch(e){}
  if(f){
   if(WIN[f])return {rects:WIN[f].map(function(r){return [r[0]/1536,r[1]/960,r[2]/1536,r[3]/960]}),win:1};
   if(OUTRE.test(f)&&!/map-bg/.test(f))return {rects:[[0,0,1,1]],win:0};
   return null}
  if(bg&&OUTBG[bg])return {rects:[[0,0,1,1]],win:0};
  return null}
 var ov=null,cur=null,raf=0,last=0,parts=[],pk='',pf=1,VW=240;
 var TINT={cloudy:['#aeb4be',.42,'multiply'],rain:['#7d91a9',.55,'multiply'],snow:['#eaf1ff',.16,'normal']};
 function mount(){
  var st=document.querySelector('#sceneView .stage');if(!st)return null;
  if(ov&&ov.root.parentNode===st)return ov;
  var root=document.createElement('div');root.id='wxO';root.setAttribute('aria-hidden','true');
  root.style.cssText='position:absolute;left:0;top:0;right:0;bottom:0;pointer-events:none;overflow:hidden;display:none';
  var cv=document.createElement('canvas');cv.style.cssText='position:absolute;left:0;top:0;width:100%;height:100%;image-rendering:pixelated';
  root.appendChild(cv);
  var a=st.querySelector('#sceneA');if(a&&a.nextSibling)st.insertBefore(root,a.nextSibling);else st.appendChild(root);
  ov={root:root,cv:cv,ctx:cv.getContext('2d'),tints:[]};return ov}
 function rnd(){return Math.random()}
 function seed(k,f,w,h){
  var n=Math.round((k==='rain'?150:60)*f*(w*h)/(240*150)),o=[],i;
  n=Math.max(8,Math.min(k==='rain'?320:180,n));
  for(i=0;i<n;i++){var far=rnd()<.5;
   o.push(k==='rain'?{x:rnd(),y:rnd(),v:(far?.9:1.5)+rnd()*.5,l:far?5:9,a:far?.3:.55}
                    :{x:rnd(),y:rnd(),v:(far?.06:.12)+rnd()*.06,s:far?1:2,a:far?.6:.9,p:rnd()*6.28,w:.01+rnd()*.015})}
  return o}
 function size(){
  var r=ov.root,w=r.clientWidth,h=r.clientHeight;if(!w||!h)return false;
  var vh=Math.max(60,Math.round(VW*h/w));
  if(ov.cv.width!==VW||ov.cv.height!==vh){ov.cv.width=VW;ov.cv.height=vh;parts=seed(pk,pf,VW,vh)}
  return true}
 /* 雨/雪のつぶを1コマ描く(場面と都市の地図で共通。c=canvas の 2d・ps=seed() のつぶ・k=rain/snow・rects=描く範囲) */
 function drawParts(c,w,h,ps,kd,dt,rects,pal){
  var i,p,j,rc=pal&&pal.rain||'225,238,255',sc=pal&&pal.snow||'255,255,255',sh=pal&&pal.sh;   /* pal: 地図用の色(明るい地図でも見えるように。場面は今までの色) */
  c.clearRect(0,0,w,h);c.save();c.beginPath();
  rects.forEach(function(q){c.rect(q[0]*w,q[1]*h,q[2]*w,q[3]*h)});c.clip();
  for(i=0;i<ps.length;i++){p=ps[i];
   if(kd==='rain'){
    p.y+=p.v*dt*(1);p.x-=p.v*dt*.18;if(p.y>1.05){p.y=-.05;p.x=rnd()*1.2}if(p.x<-.05)p.x+=1.1;
    c.fillStyle='rgba('+rc+','+p.a+')';
    var x=p.x*w,y=p.y*h;for(j=0;j<p.l;j++)c.fillRect(Math.round(x+j*.25),Math.round(y-j),1,1)
   }else{
    p.y+=p.v*dt;p.p+=dt*1.4;if(p.y>1.03){p.y=-.03;p.x=rnd()}
    var fx=Math.round((p.x+Math.sin(p.p)*p.w)*w),fy=Math.round(p.y*h);
    if(sh){c.fillStyle='rgba('+sh+','+(p.a*.6)+')';c.fillRect(fx+1,fy+1,p.s,p.s)}
    c.fillStyle='rgba('+sc+','+p.a+')';
    c.fillRect(fx,fy,p.s,p.s)}}
  c.restore()}
 function draw(dt){drawParts(ov.ctx,ov.cv.width,ov.cv.height,parts,pk,dt,cur.rects)}
 function frame(t){
  raf=0;if(!ov||!cur||!cur.kind)return;
  if(!ov.root.offsetParent)return;   /* 場面の画面でなくなったら止める。次の場面の始まりで動かし直す */
  if(!document.hidden&&size()){var dt=last?Math.min(.1,(t-last)/1000):.016;last=t;draw(dt)}else last=0;
  raf=requestAnimationFrame(frame)}
 function hide(){cur=null;if(ov){ov.root.style.display='none';if(raf){cancelAnimationFrame(raf);raf=0}}}
 function apply(r){
  if(!cur||!ov)return;var k=r?r.C:'clear';
  while(ov.tints.length){var o=ov.tints.pop();if(o.parentNode)o.parentNode.removeChild(o)}
  if(k==='clear'){cur.kind=null;ov.root.style.display='none';if(raf){cancelAnimationFrame(raf);raf=0}return}
  cur.kind=k;ov.root.style.display='block';
  var T=TINT[k];
  cur.rects.forEach(function(q){var d=document.createElement('div');
   d.style.cssText='position:absolute;pointer-events:none;left:'+(q[0]*100)+'%;top:'+(q[1]*100)+'%;width:'+(q[2]*100)+'%;height:'+(q[3]*100)+'%;background:'+T[0]+';opacity:'+T[1]+';mix-blend-mode:'+T[2];
   ov.root.insertBefore(d,ov.cv);ov.tints.push(d)});
  if(k==='rain'||k==='snow'){
   var rm=false;try{rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){}
   var nk=k,nf=r.F||1;if(nk!==pk||nf!==pf){pk=nk;pf=nf;parts=[];ov.cv.width=0}
   ov.cv.style.display='block';
   if(rm){if(size())draw(0)}else if(!raf){last=0;raf=requestAnimationFrame(frame)}
  }else{ov.cv.style.display='none';if(raf){cancelAnimationFrame(raf);raf=0}}}
 /* 場面の始まり(build.py の common() から) */
 function scene(S){
  try{
   var c=cfgOf(S),city=pageCity;
   if(!c||!city||!mount()){hide();return}
   cur=c;
   get([city],function(m){if(cur===c)apply(m[city])})
  }catch(e){hide()}}
 function setPage(tz){pageTz=tz;pageCity=TZCITY[tz]||null}
 /* 都市の地図(地図の夜と天気(2026-12-13)): 場面と同じ天気の決まり(kind)・同じ色(TINT)・同じつぶ(seed/drawParts)を、地図では軽く(MAP の倍率)。
    look(r): r=peek/get の1都市分 → 雨・雪のときだけ {k,f,c,a,b}(c=色・a=濃さ・b=重ね方・f=つぶの量)。晴れ・くもり・典型値は null(地図には何も重ねない) */
 var MAP={a:.5,f:.6,pal:{rain:'52,96,160',snow:'255,255,255',sh:'40,58,92'}};
 function mapLook(r){
  if(!r||r.typ)return null;var k=r.C;if(k!=='rain'&&k!=='snow')return null;
  var T=TINT[k];return {k:k,f:Math.max(.3,(r.F||1)*MAP.f),c:T[0],a:+(T[1]*MAP.a).toFixed(3),b:T[2]}}
 return {drop:function(){mem=null;failAt=0},TINT:TINT,MAP:MAP,mapLook:mapLook,seed:seed,drawParts:drawParts,CITY:CITY,kind:kind,force:force,typical:typical,peek:peek,get:get,label:label,scene:scene,setPage:setPage,hide:hide,cfgOf:cfgOf,KEY:KEY,WIN:WIN,url:url}
})();
