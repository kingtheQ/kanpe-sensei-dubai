/* ===== ルルのポケットの「世界マップ」(キング 2026-12-20) =====
   キングの言葉: 「ルルのポケット(道具箱)の中に『世界マップ』を入れてください。クリックすると世界一周のルートが見られ、
   今いる都市が分かり、済んだ都市にはスタンプが付く形。設定画面には入れないこと。」
   「世界マップを開いたときの音は、小さめのタイトル/オープニング曲ではなく、もう一つのテーマソングが流れる形に。」
   ・ポケット(🎒)は 地図の音のボタンの左。ナイロビは水晶をもらうと水晶のポケット(crystal.js の #crysPocket)、ほかの都市は
     きっかけ帳がたまるとそのポケット(stalk.js の #stalkPocket)になる。どちらも無いときは、このファイルの #mapPocket を出す(🎒は いつも1つだけ)。
   ・中身: 「世界マップ」(いつも)。水晶とポケットは今までどおりで、その画面に「世界マップ」のボタンを足す(crystal.js / stalk.js から PKMAP を呼ぶ)。
   ・世界マップ: 日本が真ん中の世界地図(陸の形は world/index.html の LAND をビルドで入れる)。旅の券(TRIP の tk。無ければスター券)の区間を順に線で結ぶ。
     着いた区間は実線、これからの区間は点線。いまの都市は黄色い輪と「いま」。済んだ都市(世界マップの保存 kanpe-world-v1 の cleared)は赤いスタンプ。
     乗り継ぎだけの空港(オークランド・ヘルシンキ)は小さい点で、スタンプは付けない。下に同じ順番の一覧(番号・都市・スタンプ/いま)。
   ・曲: メインテーマ「This Is My Promise, Lulu」(tour/assets/song/song-theme.mp3・74.6秒)を くり返し。タイトルの曲(song-chant.mp3 =
     Travel Together・音量0.2)ではない。開いたときに少しずつ大きく、閉じるときは少しずつ小さく(ピタッと止めない)。
     鳴っているあいだは 地図の音楽と環境音(Snd.go)を止め、閉じたら元の音に戻す。音オフ(kd_snd=off)なら鳴らさない。タブが見えないあいだは止める。
   ・保存データには何も書かない(読むだけ)。通信しない。絵の素材は使わない(線と丸と文字だけ)。 */
var PKMAP=(function(){
 var LAND=/*PKLAND*/'';
 var SONGF=(typeof ARTBASE==='string'?ARTBASE:'assets/art/').replace(/art\/$/,'song/')+'song-theme.mp3',VOL=.55;
 /* 場面のない空港(通り過ぎるだけ)。オークランド・ヘルシンキ・oneworld のマドリード〜ダラス。正本は trip.js の IMPL */
 function noStop(c){return !(TRIP.IMPL&&TRIP.IMPL[c])}
 var X0=-30,VW=360,Y0=-78,VH=130;   /* 経度 -30〜330(日本が真ん中)。緯度 78N〜52S */
 var OV=null,AU=null,FT=null,HOLD=false,WANT,HASW=false;
 function $(id){return document.getElementById(id)}
 function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 function W(){try{var w=JSON.parse(localStorage.getItem('kanpe-world-v1')||'null');return w&&typeof w==='object'?w:{}}catch(e){return {}}}
 function sndOn(){try{return localStorage.getItem('kd_snd')!=='off'}catch(e){return true}}
 function tk(){try{var s=TRIP.state();return s&&s.tk&&TRIP.LEGS[s.tk]?s.tk:'star'}catch(e){return 'star'}}
 /* 旅の順番: [{code,id,n,lon,lat,tr(乗り継ぎ),last(羽田に帰る)}] と、区間ごとの着いた印 */
 function route(){var L=TRIP.LEGS[tk()]||[],out=[],st=null;try{st=TRIP.state()}catch(e){}
  var lg=(st&&Array.isArray(st.legs))?st.legs:[];
  /* 1224: 旅の途中で2回通る空港(oneworld のドーハ・リマ)は、次の便までに旅の表(ROWS)にその都市の日がなければ「乗り継ぎ」。ドーハは 1回目=乗り継ぎ・2回目=滞在 */
  var cnt={};L.forEach(function(l){cnt[l[1]]=(cnt[l[1]]||0)+1});
  function pass(c,i){if(!(cnt[c]>1)||i<1||i>=L.length)return false;var R=(TRIP.ROWS&&TRIP.ROWS[tk()])||[],a=L[i-1][3],b=L[i][3];return !R.some(function(r){return r[1]===c&&r[0]>a&&r[0]<=b})}
  function stop(c,i){var a=TRIP.AIRP[c]||{};return {code:c,id:a.id||c,n:a.n||c,lon:+a.lon||0,lat:+a.lat||0,tr:noStop(c)||pass(c,i),ps:pass(c,i),last:i===L.length}}
  if(L.length)out.push(stop(L[0][0],0));
  L.forEach(function(l,i){out.push(stop(l[1],i+1))});
  var landed=L.map(function(l,i){var g=lg.filter(function(x){return x&&x.i===i})[0];return !!(g&&g.l)});
  var dm=demo();if(dm>=0)landed=L.map(function(l,i){return i<dm});
  return {s:out,landed:landed}}
 /* 点検モードだけの見本(?check=1&pkdemo=N): 保存を変えずに「N区間 着いた・その都市まで済み・いまはN番目の都市」で描く(スクリーンショット用) */
 /* 1224: いまの都市は、旅の途中なら旅の記録(着いた区間の印)から決める。旅の外は今までどおり世界マップの保存 */
 function hereId(){try{if(window.__CHK||!TRIP.exists()||!TRIP.inTrip())return '';var a=TRIP.AIRP[TRIP.here()];return (a&&a.id)||''}catch(e){return ''}}
 function demo(){try{if(!window.__CHK)return -1;var m=/[?&]pkdemo=(\d{1,2})/.exec(location.search);return m?Math.min(16,+m[1]):-1}catch(e){return -1}}
 function px(lon){var x=lon;if(x<X0)x+=360;return x}
 function NSv(t,a,p){var e=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
 function stamp(g,x,y,r,i){var s=NSv('g',{'class':'pkm-stamp',transform:'rotate('+(((i*37)%24)-12)+' '+x+' '+y+')'},g);
  NSv('circle',{cx:x,cy:y,r:r+1.6,fill:'none',stroke:'#d23a2e','stroke-width':.9,opacity:.95},s);
  NSv('circle',{cx:x,cy:y,r:r+.5,fill:'none',stroke:'#d23a2e','stroke-width':.35,'stroke-dasharray':'.8 .6',opacity:.85},s);
  NSv('rect',{x:x-.8,y:y-r-3,width:1.6,height:1.6,fill:'#d23a2e',transform:'rotate(45 '+x+' '+(y-r-2.2)+')'},s);return s}
 function css(){if($('pkmCss'))return;var s=el('style');s.id='pkmCss';s.textContent=
  '.pkmov{position:fixed;inset:0;z-index:10060;background:rgba(10,16,34,.82);display:flex;align-items:center;justify-content:center;padding:10px;box-sizing:border-box}'+
  '.pkmbox{background:#f4f1e8;color:#1d2a4d;border:3px solid #1d2a4d;border-radius:8px;box-shadow:0 0 0 3px #f4f1e8,0 6px 18px rgba(0,0,0,.4);width:min(760px,100%);max-height:100%;overflow:auto;box-sizing:border-box;padding:10px 12px;font-size:15px;line-height:1.5}'+
  '.pkmbox h2{margin:0 0 6px;font-size:17px}.pkmbox .lu{margin:4px 0 8px;color:#7a5a00;font-weight:bold}'+
  '.pkmscr{overflow-x:auto;overflow-y:hidden;border:2px solid #1d2a4d;border-radius:4px;background:#2a5b8c;-webkit-overflow-scrolling:touch}'+
  '.pkmscr svg{display:block;height:min(52vh,380px);width:auto;aspect-ratio:'+VW+'/'+VH+'}'+
  '.pkm-land{fill:#6aa84f;stroke:#2d7a2c;stroke-width:.5;stroke-linejoin:round}'+
  '.pkmkey{display:flex;flex-wrap:wrap;gap:4px 14px;margin:6px 0;font-size:13px}.pkmkey i{font-style:normal;display:inline-block;width:12px;height:12px;border-radius:50%;vertical-align:-1px;margin-right:4px}'+
  '.pkmlist{list-style:none;margin:6px 0;padding:0;display:flex;flex-wrap:wrap;gap:4px}'+
  '.pkmlist li{border:1px solid #9aa3b8;border-radius:12px;padding:1px 8px;font-size:13px;background:#fff}'+
  '.pkmlist li.done{border-color:#d23a2e;color:#a3261c}.pkmlist li.now{border:2px solid #e0a800;background:#fff6cf;font-weight:bold}.pkmlist li.tr{color:#7a8296;font-size:12px}'+
  '.pkmbs{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.pkmbs button{font:inherit;padding:8px 14px;border:2px solid #1d2a4d;border-radius:6px;background:#fff;color:#1d2a4d;cursor:pointer}'+
  '.pkmbs button.main{background:#1d2a4d;color:#f4f1e8}'+
  '@keyframes pkmPulse{0%{opacity:.95}50%{opacity:.35}100%{opacity:.95}}.pkm-now{animation:pkmPulse 1.4s ease-in-out infinite}';
  document.head.appendChild(s)}
 /* ---------- 曲(メインテーマ) ---------- */
 function fade(to,ms,done){if(!AU){if(done)done();return}clearInterval(FT);var a=AU,from=a.volume,t0=Date.now();
  FT=setInterval(function(){var k=Math.min(1,(Date.now()-t0)/ms);try{a.volume=Math.max(0,Math.min(1,from+(to-from)*k))}catch(e){}if(k>=1){clearInterval(FT);FT=null;if(done)done()}},40)}
 function songOn(){songOff(true);if(!sndOn())return false;
  try{if(typeof CHANT!=='undefined'&&CHANT.has&&CHANT.has())CHANT.stop()}catch(e){}
  hold(true);
  var a=new Audio(SONGF);a.preload='auto';a.loop=true;a.volume=0;AU=a;
  var p;try{p=a.play()}catch(e){p=null}
  if(p&&p.catch)p.catch(function(){if(AU===a){AU=null;hold(false)}});
  fade(VOL,700);return true}
 function songOff(now){var a=AU;if(!a){hold(false);return}
  function end(){try{a.pause();a.removeAttribute('src');a.load()}catch(e){}if(AU===a)AU=null;hold(false)}
  if(now){clearInterval(FT);AU=null;try{a.pause()}catch(e){}end();return}
  fade(0,450,end)}
 /* 地図の音楽と環境音: 開いているあいだは止め、閉じたら最後に頼まれた音へ戻す */
 var G0=null;
 function wrapSnd(){if(G0||typeof Snd==='undefined'||!Snd||typeof Snd.go!=='function')return;G0=Snd.go;
  Snd.go=function(k){WANT=k;HASW=true;if(HOLD)return;return G0.call(Snd,k)}}
 function hold(on){if(on===HOLD)return;HOLD=on;if(!G0)return;try{if(on)G0.call(Snd,null);else if(HASW)G0.call(Snd,WANT)}catch(e){}}
 document.addEventListener('visibilitychange',function(){if(!AU)return;try{if(document.hidden)AU.pause();else{var p=AU.play();if(p&&p.catch)p.catch(function(){})}}catch(e){}});
 /* ---------- 世界マップ ---------- */
 function close(){songOff(false);if(OV){try{OV.parentNode.removeChild(OV)}catch(e){}}OV=null;sync()}
 function draw(atId){
  var R=route(),w=W(),at=atId||hereId()||w.at||'',cl=w.cleared&&typeof w.cleared==='object'?w.cleared:{};
  var dm=demo();if(dm>=0){cl={};R.s.forEach(function(p,i){if(i<dm&&i>0)cl[p.id]=1});at=(R.s[dm]||{}).id||at;if(R.s[dm]&&R.s[dm].tr)at=(R.s[dm+1]||{}).id||at}
  var s=NSv('svg',{viewBox:X0+' '+Y0+' '+VW+' '+VH,role:'img','aria-label':'世界一周のルート',preserveAspectRatio:'xMidYMid meet'});
  /* 海の目安の線(経度30度・緯度30度ごと) */
  var gr=NSv('g',{stroke:'#3d70a3','stroke-width':.25},s);
  for(var gx=0;gx<=330;gx+=30)NSv('line',{x1:gx,y1:Y0,x2:gx,y2:Y0+VH},gr);
  for(var gy=-60;gy<=30;gy+=30)NSv('line',{x1:X0,y1:gy,x2:X0+VW,y2:gy},gr);
  /* 陸(2つ並べて、日本が真ん中の窓で切る) */
  var lg=NSv('g',{},s);lg.innerHTML='<g class="pkm-land">'+LAND+'</g><g class="pkm-land" transform="translate(360 0)">'+LAND+'</g>';
  try{[].forEach.call(lg.querySelectorAll('polygon'),function(p){p.removeAttribute('class')})}catch(e){}
  /* 道 */
  var rg=NSv('g',{fill:'none','stroke-linecap':'round'},s),S2=R.s;
  for(var i=0;i+1<S2.length;i++){var a=S2[i],b=S2[i+1],x1=px(a.lon),y1=-a.lat,x2=px(b.lon),y2=-b.lat,on=R.landed[i];
   var st={stroke:on?'#ffd23f':'#ffffff','stroke-width':on?1.3:.8,opacity:on?1:.85};if(!on)st['stroke-dasharray']='2 1.6';
   function seg(ax,ay,bx,by){var mx=(ax+bx)/2,my=(ay+by)/2,dx=bx-ax,dy=by-ay,ln=Math.sqrt(dx*dx+dy*dy)||1,k=Math.min(10,ln*.18),cx=mx,cy=my-k;
    var o={d:'M'+ax.toFixed(2)+' '+ay.toFixed(2)+' Q'+cx.toFixed(2)+' '+cy.toFixed(2)+' '+bx.toFixed(2)+' '+by.toFixed(2)};for(var q in st)o[q]=st[q];return NSv('path',o,rg)}
   if(Math.abs(x2-x1)>180){   /* 窓の端をまたぐ区間(大西洋): 左の端へ出て、右の端から入る */
    var x2b=x2>x1?x2-360:x2+360,x1b=x1>x2?x1-360:x1+360;seg(x1,y1,x2b,y2);seg(x1b,y1,x2,y2)}
   else seg(x1,y1,x2,y2)}
  /* 大西洋で地図の端をまたぐ所: 行き先の札(右の端=ヨーロッパへ、左の端=アメリカへ) */
  [[X0+VW-1.5,-54,'end','ヨーロッパへ ▶'],[X0+1.5,-26,'start','◀ アメリカへ']].forEach(function(e){var t=NSv('text',{x:e[0],y:e[1],'font-size':3.6,'text-anchor':e[2],fill:'#e8f0fa',stroke:'#1d2a4d','stroke-width':.9,'paint-order':'stroke','class':'pkm-edge'},s);t.textContent=e[3]});
  /* 都市 */
  var cg=NSv('g',{},s),nowXY=null,seen={};
  S2.forEach(function(p,i){if((p.ps&&!noStop(p.code))||(seen[p.code]&&!p.last))return;var x=px(p.lon),y=-p.lat,id=p.id;   /* 2回通る空港の乗り継ぎの回は、滞在の回の丸と同じ所なので描かない */
   if(p.last)return;   /* 帰りの羽田は はじめの羽田と同じ点 */
   seen[p.code]=1;
   if(p.tr){NSv('circle',{cx:x,cy:y,r:.9,fill:'#ffffff',stroke:'#1d2a4d','stroke-width':.3},cg);return}
   var done=p.code!=='HND'&&!!cl[id],now=at===id;
   NSv('circle',{cx:x,cy:y,r:1.7,fill:done?'#ffeee8':'#ffffff',stroke:'#1d2a4d','stroke-width':.45},cg);
   if(done)stamp(cg,x,y,1.7,i);
   if(now){nowXY=[x,y];NSv('circle',{'class':'pkm-now',cx:x,cy:y,r:3.6,fill:'none',stroke:'#ffd23f','stroke-width':1.1},cg)}
   var lb=NSv('text',{x:x+(p.code==='HND'?2.6:0),y:y+(p.lat<-20?6.6:-3.4),'font-size':now?4.8:4.2,'font-weight':now?'bold':'normal','text-anchor':p.code==='HND'?'start':'middle',fill:'#ffffff',stroke:'#1d2a4d','stroke-width':1,'paint-order':'stroke','data-c':p.code},cg);
   lb.textContent=(now?'いま ':'')+p.n+(p.code==='HND'?'(スタート)':'')});
  return {svg:s,now:nowXY,R:R,at:at,cl:cl}}
 /* 札の置き場所 [横, 縦, 寄せ]。ヨーロッパは都市が近いので、1つずつ重ならない向きに決めておく(単位は経度・緯度の1度) */
 var LBL={HND:[2.6,1.4,'start'],NBO:[0,7,'middle'],DOH:[3.6,4.6,'start'],RVN:[0,-3.6,'middle'],ATH:[3,1.4,'start'],FCO:[-2.4,2.2,'end'],
  ZRH:[2.4,3.4,'start'],FRA:[2.4,-1.6,'start'],LON:[3,-3.2,'end'],LIS:[0,6.2,'middle'],JFK:[0,-3.6,'middle'],HNL:[0,-3.6,'middle'],
  SYD:[0,6.4,'middle'],SIN:[0,6.2,'middle'],BKK:[0,-3.6,'middle']};
 function nudge(svg){try{[].forEach.call(svg.querySelectorAll('text[data-c]'),function(t){var c=t.getAttribute('data-c'),L=LBL[c];
   if(L){var a=TRIP.AIRP[c],x=px(a.lon),y=-a.lat;t.setAttribute('x',(x+L[0]).toFixed(2));t.setAttribute('y',(y+L[1]).toFixed(2));t.setAttribute('text-anchor',L[2])}})}catch(e){}}
 function open(opt){close();css();wrapSnd();
  var o=el('div','pkmov');o.id='pkmOv';OV=o;var b=el('div','pkmbox');o.appendChild(b);
  b.appendChild(el('h2','','🗺 世界マップ'));
  var D=draw(),here='';D.R.s.forEach(function(p){if(p.id===D.at)here=p.n});
  var nDone=0,nAll=0,seen={};D.R.s.forEach(function(p){if(p.tr||p.last||p.code==='HND'||seen[p.code])return;seen[p.code]=1;nAll++;if(D.cl[p.id])nDone++});
  b.appendChild(el('p','lu','ルル「'+(here?'いまは '+here+' だよ。':'世界一周の道だよ。')+(nDone?'スタンプは '+nDone+'こ。':'')+'」'));
  var sc=el('div','pkmscr');nudge(D.svg);sc.appendChild(D.svg);b.appendChild(sc);
  var k=el('div','pkmkey');
  [['#ffd23f','いま いる都市(黄色い輪)'],['#d23a2e','赤いスタンプ = 済んだ都市'],['#ffffff','点線 = これからの道']].forEach(function(r){var sp=el('span');var i=el('i');i.style.background=r[0];i.style.border='1px solid #1d2a4d';sp.appendChild(i);sp.appendChild(document.createTextNode(r[1]));k.appendChild(sp)});
  b.appendChild(k);
  var ul=el('ol','pkmlist'),num=0,seen2={};
  D.R.s.forEach(function(p){if(!p.ps&&seen2[p.code]&&!p.last)return;if(!p.ps)seen2[p.code]=1;var li=el('li');   /* 1224: 2回通る空港は、乗り継ぎの回も滞在の回も出す */
   if(p.tr){li.className='tr';li.textContent='(乗り継ぎ '+p.n+')';ul.appendChild(li);return}
   num++;var done=p.code!=='HND'&&!!D.cl[p.id],now=!p.last&&D.at===p.id;
   li.className=(done?'done':'')+(now?' now':'');li.textContent=num+' '+p.n+(p.last?'(ゴール)':p.code==='HND'?'(スタート)':'')+(now?' ← いま':done?' 済':'');ul.appendChild(li)});
  b.appendChild(ul);
  var bs=el('div','pkmbs'),x=el('button','main','とじる');x.type='button';x.addEventListener('click',close);bs.appendChild(x);
  if(opt&&opt.gate){var gb=el('button','','✈ 搭乗ゲートにいく');gb.type='button';gb.id='pkmGate';gb.addEventListener('click',function(){close();location.href=opt.gate});bs.appendChild(gb)}
  b.appendChild(bs);
  o.addEventListener('click',function(e){if(e.target===o)close()});
  document.body.appendChild(o);
  /* いまの都市が見えるところまで横にずらす */
  try{if(D.now){var r=sc.scrollWidth/VW;sc.scrollLeft=Math.max(0,(D.now[0]-X0)*r-sc.clientWidth/2)}}catch(e){}
  songOn();sync();return o}
 /* ---------- 2026-12-21(キング決定): 券を買ったあと、チケットセンターで渡された世界マップを見る ----------
    言葉で長く説明する代わりに、選んだ券の区間(TRIP.LEGS[券])を飛行機が都市から都市へ ちょん、ちょんと飛び、最後に羽田へ戻る。
    1区間 0.42秒＋とまる 0.16秒(16区間で約9秒)。どこをタップしても最後まで飛ばす。飛び終わったら ▶ で次へ(cb)。保存には何も書かない */
 var FLY={seg:420,stop:160};
 function flight(cb){close();css();wrapSnd();
  var o=el('div','pkmov');o.id='pkmOv';OV=o;var b=el('div','pkmbox');o.appendChild(b);
  b.appendChild(el('h2','','🗺 世界一周マップ'));
  var D=draw();nudge(D.svg);
  var sc=el('div','pkmscr');sc.appendChild(D.svg);b.appendChild(sc);
  var S2=D.R.s,pts=[];
  for(var i=0;i+1<S2.length;i++){var a=S2[i],c=S2[i+1],x1=px(a.lon),y1=-a.lat,x2=px(c.lon),y2=-c.lat;
   if(Math.abs(x2-x1)>180){var x2b=x2>x1?x2-360:x2+360,x1b=x1>x2?x1-360:x1+360;pts.push({a:[x1,y1],b:[x2b,y2],cut:1});pts.push({a:[x1b,y1],b:[x2,y2],join:1})}
   else pts.push({a:[x1,y1],b:[x2,y2]})}
  var trail=NSv('g',{fill:'none',stroke:'#ffd23f','stroke-width':1.3,'stroke-linecap':'round'},D.svg);
  var pl=NSv('text',{'font-size':7,'text-anchor':'middle','dominant-baseline':'central','class':'pkm-plane',fill:'#ffffff',stroke:'#1d2a4d','stroke-width':.6,'paint-order':'stroke'},D.svg);pl.textContent='✈';
  var bs=el('div','pkmbs'),go=el('button','main','▶ 羽田へ');go.type='button';go.hidden=true;bs.appendChild(go);b.appendChild(bs);
  document.body.appendChild(o);
  function q(P,f){var ax=P.a[0],ay=P.a[1],bx=P.b[0],by=P.b[1],mx=(ax+bx)/2,my=(ay+by)/2,dx=bx-ax,dy=by-ay,ln=Math.sqrt(dx*dx+dy*dy)||1,k=Math.min(10,ln*.18),cx=mx,cy=my-k,u=1-f;
   return [u*u*ax+2*u*f*cx+f*f*bx,u*u*ay+2*u*f*cy+f*f*by,Math.atan2(2*u*(cy-ay)+2*f*(by-cy),2*u*(cx-ax)+2*f*(bx-cx))]}
  function put(P,f){var r=q(P,f);pl.setAttribute('x',r[0].toFixed(2));pl.setAttribute('y',r[1].toFixed(2));pl.setAttribute('transform','rotate('+(r[2]*180/Math.PI).toFixed(1)+' '+r[0].toFixed(2)+' '+r[1].toFixed(2)+')');
   try{var sw=sc.scrollWidth/VW;sc.scrollLeft=Math.max(0,(r[0]-X0)*sw-sc.clientWidth/2)}catch(e){}}
  function line(P){var c=q(P,.5);var ax=P.a[0],ay=P.a[1],bx=P.b[0],by=P.b[1],mx=(ax+bx)/2,my=(ay+by)/2,dx=bx-ax,dy=by-ay,ln=Math.sqrt(dx*dx+dy*dy)||1,k=Math.min(10,ln*.18);
   NSv('path',{d:'M'+ax.toFixed(2)+' '+ay.toFixed(2)+' Q'+mx.toFixed(2)+' '+(my-k).toFixed(2)+' '+bx.toFixed(2)+' '+by.toFixed(2)},trail)}
  var n=pts.length,t0=0,done=false,raf=0,drawn=0,per=FLY.seg+FLY.stop;
  function fin(){if(done)return;done=true;cancelAnimationFrame(raf);for(;drawn<n;drawn++)line(pts[drawn]);if(n)put(pts[n-1],1);go.hidden=false;try{go.focus({preventScroll:true})}catch(e){}}
  function step(ts){if(done)return;if(!t0)t0=ts;var e=ts-t0,i=Math.floor(e/per);
   while(drawn<Math.min(i,n)){line(pts[drawn]);drawn++}
   if(i>=n){fin();return}
   var f=Math.min(1,(e-i*per)/FLY.seg);put(pts[i],f);raf=requestAnimationFrame(step)}
  if(n){put(pts[0],0);raf=requestAnimationFrame(step)}else fin();
  o.addEventListener('click',function(ev){if(!done){fin();return}if(ev.target===go||ev.target===o){}});
  go.addEventListener('click',function(ev){ev.stopPropagation();close();if(cb)cb()});
  songOn();sync();return o}
 /* ---------- 2026-12-21夜(キング決定): 次の国へ行くときの演出。この世界マップを土台に、いまの都市から次の都市へ乗り物が自動で進む ----------
    キング「演出は単純に、作ってある世界マップを土台にして、飛行機が今いる都市から次の都市へプーンと飛んでいくだけ。タップなしで自動で進み、着いたら到着/DAYカードへ」。
    ・飛行機は、羽田出発の飛ぶ画面の「キングとルルが窓から見える飛行機」(世界マップの PLANE_ROWS)をそのまま使う(呼ぶ側が opt.icon で渡す。新しい絵は作らない)。
    ・鉄道の区間(ローマ→チューリッヒ→フランクフルト→ロンドン)は飛行機を使わない。線路の線が伸びていくだけ(合う電車の絵がないので、絵はおちゃの一覧へ)。
    ・ルートの都市は全部名前つきで見える(羽田→ナイロビの「？」はやめた)。
    ・時間で必ず次へ進む(T のあと cb。アニメーションが止まっても setTimeout で進む)。タップすると早送り。保存には何も書かない。
    恒常テスト: tour-src/tests/test_legfly1221.py */
 var LEG={T:3600,hold:500,planeW:34},LEGN=0;
 var RAIL={FCO_ZRH:1,ZRH_FRA:1,FRA_LON:1};
 function legHow(fr,to){return RAIL[fr+'_'+to]?'train':'plane'}
 function legFly(fr,to,opt,cb){opt=opt||{};close();css();
  var a=TRIP.AIRP[fr],c=TRIP.AIRP[to];if(!a||!c){if(cb)cb();return null}
  var how=opt.how||legHow(fr,to),T=opt.T||LEG.T,o=el('div','pkmov');o.id='pkmOv';o.setAttribute('data-how',how);OV=o;var b=el('div','pkmbox');o.appendChild(b);
  b.appendChild(el('h2','',(how==='train'?'🛤 ':'✈ ')+(a.n||fr)+' → '+(c.n||to)));
  var D=draw(a.id||fr);nudge(D.svg);
  var sc=el('div','pkmscr');sc.appendChild(D.svg);b.appendChild(sc);document.body.appendChild(o);
  var ax=px(a.lon),ay=-a.lat,bx=px(c.lon),by=-c.lat;if(Math.abs(bx-ax)>180){if(bx>ax)bx-=360;else bx+=360}
  var mx=(ax+bx)/2,my=(ay+by)/2,dx=bx-ax,dy=by-ay,ln=Math.sqrt(dx*dx+dy*dy)||1,k=Math.min(10,ln*.18),cx=mx,cy=my-k;
  function q(f){var u=1-f;return [u*u*ax+2*u*f*cx+f*f*bx,u*u*ay+2*u*f*cy+f*f*by]}
  var dd='M'+ax.toFixed(2)+' '+ay.toFixed(2)+' Q'+cx.toFixed(2)+' '+cy.toFixed(2)+' '+bx.toFixed(2)+' '+by.toFixed(2);
  var rg=D.svg,mp=null;
  if(how==='train'){   /* 線路(濃い線に白い枕木の点線)。まだ通っていない所はマスクで見せない=線路が伸びて見える */
   var mid='pkmRail'+(++LEGN);var df=NSv('defs',{},D.svg),ms=NSv('mask',{id:mid,maskUnits:'userSpaceOnUse',x:X0,y:Y0,width:VW,height:VH},df);
   mp=NSv('path',{d:dd,fill:'none',stroke:'#ffffff','stroke-width':4,'stroke-linecap':'butt'},ms);
   rg=NSv('g',{mask:'url(#'+mid+')'},D.svg);NSv('path',{d:dd,fill:'none',stroke:'#1d2a4d','stroke-width':2.2,'stroke-linecap':'round'},rg)}
  var tr=NSv('path',{d:dd,fill:'none',stroke:how==='train'?'#f4f1e8':'#ffd23f','stroke-width':how==='train'?1:1.3,'stroke-linecap':'round','class':'pkm-legtrail'},rg),L=0;
  try{L=tr.getTotalLength()}catch(e){L=0}
  if(how==='train')tr.setAttribute('stroke-dasharray','1.4 1.2');
  var mk=null,W0=LEG.planeW,H0=W0;
  if(how==='plane'&&opt.icon){try{mk=opt.icon();var vb=(mk.getAttribute('viewBox')||'0 0 72 34').split(/\s+/).map(Number);H0=W0*vb[3]/vb[2];mk.setAttribute('width',W0);mk.setAttribute('height',H0);
   var gm=NSv('g',{'class':'pkm-legplane'},D.svg);var gi=NSv('g',{},gm);gi.appendChild(mk);mk=gm;mk._in=gi}catch(e){mk=null}}
  if(!mk){mk=NSv('circle',{r:2.2,fill:'#ffd23f',stroke:'#1d2a4d','stroke-width':.6,'class':'pkm-legdot'},D.svg)}
  var right=bx>ax;
  function put(f){var r=q(f);
   if(mk.tagName.toLowerCase()==='circle'){mk.setAttribute('cx',r[0].toFixed(2));mk.setAttribute('cy',r[1].toFixed(2))}
   else{mk.setAttribute('transform','translate('+(r[0]-W0/2).toFixed(2)+' '+(r[1]-H0/2).toFixed(2)+')');mk._in.setAttribute('transform',right?'translate('+W0+' 0) scale(-1 1)':'')}
   if(L&&how!=='train'){tr.setAttribute('stroke-dasharray',L.toFixed(2)+' '+L.toFixed(2));tr.setAttribute('stroke-dashoffset',(L*(1-f)).toFixed(2))}
   o.setAttribute('data-f',f.toFixed(2));
   try{var sw=sc.scrollWidth/VW;sc.scrollLeft=Math.max(0,(r[0]-X0)*sw-sc.clientWidth/2)}catch(e){}}
  if(how==='train'&&mp&&L){var p0=put;put=function(f){p0(f);mp.setAttribute('stroke-dasharray',L.toFixed(2)+' '+L.toFixed(2));mp.setAttribute('stroke-dashoffset',(L*(1-f)).toFixed(2))};D.svg.appendChild(mk)}
  var t0=0,raf=0,done=false,ended=false,tm1=0,tm2=0;
  function end(){if(ended)return;ended=true;cancelAnimationFrame(raf);clearTimeout(tm1);clearTimeout(tm2);close();if(cb)cb()}
  function fin(){if(done)return;done=true;cancelAnimationFrame(raf);put(1);o.setAttribute('data-done','1');tm2=setTimeout(end,LEG.hold)}
  function step(ts){if(done)return;if(!t0)t0=ts;var f=Math.min(1,(ts-t0)/T);put(f);if(f>=1){fin();return}raf=requestAnimationFrame(step)}
  put(0);raf=requestAnimationFrame(step);
  tm1=setTimeout(fin,T+150);   /* 画面が描かれなくても(タブが裏・アニメーションが止まった)、時間で必ず次へ */
  o.addEventListener('click',function(){if(!done)fin();else end()});
  return o}
 /* owlap1224: 場面のない都市をいくつも通り過ぎる便(oneworld のロヴァニエミ→マドリード→リマ→クスコ→リマ→マイアミ→ダラス→ホノルル)。
    同じ地図・同じ飛行機のまま、都市を順にたどる。上を通った都市は名前が出て、上の1行が「のりつぎ: ◯◯」に変わる。大西洋は地図の左の端へ出て、右の端から入る。
    時間で必ず次へ・タップで早送りは legFly と同じ。約8秒 */
 var VIA={seg:850,stop:300},VLBL={MAD:[-2,-3,'middle'],LIM:[-3,3,'end'],CUZ:[3,4.4,'start'],MIA:[3,2,'start'],DFW:[0,-3.4,'middle']};
 function viaFly(stops,opt,cb){close();css();
  var A=stops.map(function(c){return TRIP.AIRP[c]}),o=el('div','pkmov');o.id='pkmOv';o.setAttribute('data-how','plane');o.setAttribute('data-via',stops.slice(1,-1).join(','));OV=o;var b=el('div','pkmbox');o.appendChild(b);
  b.appendChild(el('h2','','✈ '+A[0].n+' → '+A[A.length-1].n));var cap=el('p','lu','');cap.style.minHeight='1.5em';b.appendChild(cap);
  var D=draw(A[0].id);nudge(D.svg);var sc=el('div','pkmscr');sc.appendChild(D.svg);b.appendChild(sc);document.body.appendChild(o);
  var tg=NSv('g',{fill:'none',stroke:'#ffd23f','stroke-width':1.3,'stroke-linecap':'round','class':'pkm-legtrail'},D.svg),lg=NSv('g',{},D.svg),W0=LEG.planeW,H0=W0,mk=null;
  try{var ic=opt.icon(),vb=(ic.getAttribute('viewBox')||'0 0 72 34').split(/\s+/).map(Number);H0=W0*vb[3]/vb[2];ic.setAttribute('width',W0);ic.setAttribute('height',H0);mk=NSv('g',{'class':'pkm-legplane'},D.svg);mk._in=NSv('g',{},mk);mk._in.appendChild(ic)}catch(e){mk=null}
  if(!mk)mk=NSv('circle',{r:2.2,fill:'#ffd23f',stroke:'#1d2a4d','stroke-width':.6,'class':'pkm-legdot'},D.svg);
  var P=[];for(var i=0;i+1<A.length;i++){var x1=px(A[i].lon),y1=-A[i].lat,x2=px(A[i+1].lon),y2=-A[i+1].lat;if(Math.abs(x2-x1)>180)x2+=x2>x1?-360:360;
   var dx=x2-x1,dy=y2-y1,ln=Math.sqrt(dx*dx+dy*dy)||1;P.push({a:[x1,y1],b:[x2,y2],c:[(x1+x2)/2,(y1+y2)/2-Math.min(10,ln*.18)]})}
  function q(p,f){var u=1-f;return [u*u*p.a[0]+2*u*f*p.c[0]+f*f*p.b[0],u*u*p.a[1]+2*u*f*p.c[1]+f*f*p.b[1]]}
  function wrap(x){return x<X0?x+360:x>X0+VW?x-360:x}
  var named={},n=P.length,right=true;
  function trail(p){[0,360,-360].forEach(function(d){if(d&&p.a[0]+d<X0&&p.b[0]+d<X0||d&&p.a[0]+d>X0+VW&&p.b[0]+d>X0+VW)return;
   NSv('path',{d:'M'+(p.a[0]+d).toFixed(2)+' '+p.a[1].toFixed(2)+' Q'+(p.c[0]+d).toFixed(2)+' '+p.c[1].toFixed(2)+' '+(p.b[0]+d).toFixed(2)+' '+p.b[1].toFixed(2)},tg)})}
  function pass(k){var c=stops[k],a=A[k];if(k<=0||k>=stops.length-1)return;cap.textContent='のりつぎ: '+a.n;if(named[c])return;named[c]=1;
   var L=VLBL[c]||[0,-3.4,'middle'],t=NSv('text',{x:(px(a.lon)+L[0]).toFixed(2),y:(-a.lat+L[1]).toFixed(2),'font-size':4.2,'text-anchor':L[2],fill:'#ffd23f',stroke:'#1d2a4d','stroke-width':1,'paint-order':'stroke','data-via':c},lg);t.textContent=a.n}
  function put(k,f){var r=q(P[k],f),x=wrap(r[0]);right=P[k].b[0]>P[k].a[0];
   if(mk._in){mk.setAttribute('transform','translate('+(x-W0/2).toFixed(2)+' '+(r[1]-H0/2).toFixed(2)+')');mk._in.setAttribute('transform',right?'translate('+W0+' 0) scale(-1 1)':'')}else{mk.setAttribute('cx',x.toFixed(2));mk.setAttribute('cy',r[1].toFixed(2))}
   o.setAttribute('data-f',((k+f)/n).toFixed(2));try{var sw=sc.scrollWidth/VW;sc.scrollLeft=Math.max(0,(x-X0)*sw-sc.clientWidth/2)}catch(e){}}
  var per=VIA.seg+VIA.stop,T=per*n,t0=0,raf=0,dr=0,done=false,ended=false,tm1=0,tm2=0;
  function upto(m){for(;dr<m;dr++){trail(P[dr]);pass(dr+1)}}
  function end(){if(ended)return;ended=true;cancelAnimationFrame(raf);clearTimeout(tm1);clearTimeout(tm2);close();if(cb)cb()}
  function fin(){if(done)return;done=true;cancelAnimationFrame(raf);upto(n);cap.textContent=A[n].n+'に着いたよ！';put(n-1,1);o.setAttribute('data-done','1');tm2=setTimeout(end,LEG.hold+400)}
  function step(ts){if(done)return;if(!t0)t0=ts;var e=ts-t0,k=Math.floor(e/per);if(k>=n){fin();return}upto(k);var f=Math.min(1,(e-k*per)/VIA.seg);put(k,f);if(f>=1)upto(k+1);raf=requestAnimationFrame(step)}
  put(0,0);raf=requestAnimationFrame(step);tm1=setTimeout(fin,T+150);
  o.addEventListener('click',function(){if(!done)fin();else end()});
  return o}
 /* ---------- ポケットの中(どの都市でも「世界マップ」。ほかの持ち物は呼ぶ側が足す) ---------- */
 function menu(items){close();css();var o=el('div','pkmov');o.id='pkmOv';OV=o;var b=el('div','pkmbox');o.appendChild(b);
  b.appendChild(el('h2','','ルルのポケット'));b.appendChild(el('p','lu','ルル「なにを 出す？」'));
  var bs=el('div','pkmbs'),m=el('button','main','🗺 世界マップ');m.type='button';m.addEventListener('click',function(){open()});bs.appendChild(m);
  if(typeof PCARD!=='undefined'&&PCARD){var cd=el('button','','🎴 集めたカード');cd.type='button';cd.id='pkCards';cd.addEventListener('click',function(){close();PCARD.open()});bs.appendChild(cd)}   /* 2026-12-26 キング: 英会話カフェで集めた単語カード(cards1226.js) */
  (items||[]).forEach(function(it){var x=el('button','',it.t);x.type='button';x.addEventListener('click',function(){close();it.f()});bs.appendChild(x)});
  var c=el('button','','とじる');c.type='button';c.addEventListener('click',close);bs.appendChild(c);b.appendChild(bs);
  o.addEventListener('click',function(e){if(e.target===o)close()});document.body.appendChild(o);return o}
 /* ---------- 地図の 🎒(水晶・きっかけ帳のポケットが無いときだけ) ---------- */
 function sync(){try{if(window.__PKM_NOINIT)return;var m=$('mapPocket'),other=$('crysPocket')||$('stalkPocket');
  if(other){if(m&&m.parentNode)m.parentNode.removeChild(m);return}
  if(m&&m.isConnected)return;var ref=$('sndBtn');if(!ref||!ref.parentNode)return;
  m=el('button','btn sub','🎒');m.id='mapPocket';m.type='button';m.setAttribute('aria-label','ルルのポケット');
  m.addEventListener('click',function(){menu([])});ref.parentNode.insertBefore(m,ref)}catch(e){}}
 function init(){wrapSnd();sync();setInterval(sync,700);
  if(typeof showMap==='function'){var m0=showMap;showMap=function(){var r=m0.apply(this,arguments);try{sync()}catch(e){}return r}}}
 return {init:init,open:open,flight:flight,fly:FLY,legFly:legFly,viaFly:viaFly,VIA:VIA,legHow:legHow,LEG:LEG,menu:menu,close:close,route:route,sync:sync,playing:function(){return !!AU},hold:function(on){wrapSnd();hold(on)},held:function(){return HOLD},vol:function(){return AU?AU.volume:-1},file:SONGF,isOpen:function(){return !!OV}};
})();
try{window.PKMAP=PKMAP}catch(e){}   /* 水晶(crystal.js)・きっかけ帳(stalk.js)・恒常テストから呼ぶ(ページの部品は関数の中にあるので、窓に置く) */
try{if(!window.__PKM_NOINIT)PKMAP.init()}catch(e){}   /* 世界マップのページ(world/)は、次の国への演出(legFly)だけに使う(🎒は出さない) */
