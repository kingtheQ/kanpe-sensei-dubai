/* ===== 2026-12-22 マップ演出の試作(キング「前よりスムーズ。ただドラクエ的なドキドキ感が足りない」「解放されたときの黄色が、いつの間にか黄色になっている」) =====
 * キングの判定まではロヴァニエミのページだけに入れる(build.py)。onemap.js(OM198)の地図の上に重ねる演出の部品。
 * 演出は4つ。どれも短く、画面のどこかをタップすればすぐ終わる(タップしたスポットにはそのまま入れる。押す回数は増えない)。
 *   1 スタンプ: 場面を終えて地図に戻ると、そのスポットに大きな赤いスタンプが上から落ちて「ドン」と押される(0.7秒)。インクの輪・ほこり・地図が少しゆれる。
 *   2 解放: 押したスタンプ(または2人のいる所)から、新しく行けるようになったスポットまで、道の上を光の玉が走り(0.45秒)、
 *          着いた所で「ピカーン」(白く光る→光の輪が2つ広がる→光の線→きらきら。0.9秒)。札がぽんと黄色に変わり、ルルが英語でひとこと(声つき)。
 *          演出が始まるまで、新しく光る場所は前の見た目のまま(いつの間にか黄色、をなくす)。
 *   3 出発ゲートが開く: 街の必須を終えて出発の最初の場所が開いたときだけ、解放の代わりに特別な演出(1.9秒)。光の柱・広がる光の輪3つ・回る光の線・紙ふぶき・ファンファーレ。
 *          キングとルルが2回はねて、ルルが英語でひとこと。都市クリアのごほうび。
 *   4 歩く2人: 立っているときはキングの頭の上に小さな▼(いまの場所)。歩くあいだは▼を消し、道に足あとが残って消えていく。
 * 音はすべてコード(Web Audio)で作る。録音・外部の音源なし(権利の問題がない)。出口は Snd の master(音オフ・マイクの前のフェード・音量の設定がそのまま効く)。
 *   高い音(約3.5kHz超)は入れない(rules.md)。大きさはドラクエ風のクリア音(Snd.jingle 'pass' 0.07)と同じくらいにそろえ、マップの音楽・環境音より前に出すぎない。
 * 画面に日本語を足さない。ルルの台詞は英語(文字＋英語の声)だけ。「復習」「テスト」「測定」は出さない。保存には何も書かない(進行・セーブは今までどおり)。
 * 恒常テスト: tour-src/tests/test_mapfx1222.py(ブラウザで 390px 幅の前・最中・後の画像を残す)。
 */
var MAPFX1222=(function(){
 if(typeof OM198==='undefined'||!OM198)return null;
 var NS='http://www.w3.org/2000/svg';
 var DUR={stamp:700,hit:260,road:450,burst:900,gate:1900,line:2600,stag:140};
 var LINES={
  one:['Look, King! A new place is open!','This way, King! It is shining!','Ooh, it is open now! Let\u2019s go!'],
  many:['Wow! Lots of places are open now!'],
  gate:['We did it, King! The gate is open!']};
 var prev=null,prevKey=null,Q=[],HOLD={g:{},s:{}},RUN=null,WAIT=null,lineN=0,LOG=[],DBG={paused:false};
 (function(){if(document.getElementById('mapfx1222css'))return;var c=document.createElement('style');c.id='mapfx1222css';c.textContent=
  '#omap .fx-here{pointer-events:none}'+
  '#omap .fx-here .fx-bob{transform-box:fill-box;transform-origin:center;animation:fxbob 1.1s ease-in-out infinite}'+
  '@keyframes fxbob{0%,100%{transform:translateY(0)}50%{transform:translateY(-28%)}}'+
  '#omap.fxwalk .fx-here{display:none}'+
  '#omap .fx-foot{pointer-events:none;animation:fxfoot 2s linear forwards}'+
  '@keyframes fxfoot{0%{opacity:.85}60%{opacity:.6}100%{opacity:0}}'+
  '#omap .fx-layer{pointer-events:none}'+
  '#omap .fxhop image{transform-box:fill-box;transform-origin:center bottom;animation:fxhop .32s ease-out 2}'+
  '@keyframes fxhop{0%,100%{transform:translateY(0)}45%{transform:translateY(-16%)}}'+
  '#fxLine{position:absolute;z-index:6;max-width:72%;box-sizing:border-box;padding:6px 10px;background:#fffaf0;border:3px solid #3b2a1e;box-shadow:3px 3px 0 #3b2a1e55;'+
   'font:800 15px/1.3 "M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif;color:#2a1d12;pointer-events:none;opacity:0;transform:translateY(6px);transition:opacity .15s,transform .15s}'+
  '#fxLine.on{opacity:1;transform:none}'+
  '#fxLine b{display:block;font-size:11px;line-height:1.2;color:#8e2219;letter-spacing:.04em}'+
  '#fxLine i{position:absolute;bottom:-11px;width:0;height:0;border-left:7px solid transparent;border-right:7px solid transparent;border-top:9px solid #3b2a1e}'+
  '@media (prefers-reduced-motion:reduce){#omap .fx-here .fx-bob,#omap .fxhop image{animation:none}}';
  document.head.appendChild(c)})();
 function E(n,a,p){var e=document.createElementNS(NS,n);if(a)for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
 function mapEl(){return document.getElementById('map')}
 function chk(){return !!window.__CHK}
 function rm(){try{return !!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)}catch(e){return false}}
 /* 出発の場所か(trip.js の DEP210 の組。羽田は除く) */
 function isDep(id){try{var g=TRIP.PLACEGRP[id];if(!g)return false;for(var c in TRIP.DEP210)if(TRIP.DEP210[c]===g)return true}catch(e){}return false}

 /* ---------- 前の見た目と比べる(onemap.js の paint から毎回呼ばれる) ---------- */
 function diff(key,snap){
  var cur={};snap.forEach(function(x){cur[x.id]=x});
  if(!prev||prevKey!==key){prev=cur;prevKey=key;return}
  var st=[],un=[],depDone=snap.some(function(x){return x.done&&isDep(x.id)});
  snap.forEach(function(x){var p=prev[x.id];if(!p)return;
   if(x.done&&!p.done)st.push(x.id);
   else if(x.gw&&!p.gw&&!x.done)un.push(x.id)});
  prev=cur;
  if(!st.length&&!un.length)return;
  var gate=null;if(!depDone)un.forEach(function(id){if(!gate&&isDep(id))gate=id});
  Q.push({st:st,un:un,gate:gate});
  st.forEach(function(id){HOLD.s[id]=1});un.forEach(function(id){HOLD.g[id]=1});
  wait()}
 function hold(){return HOLD}

 /* ---------- 地図が見えて、何もかぶさっていない時に始める ---------- */
 function ready(){
  try{if(typeof G==='undefined'||G.view!=='map'||OM198.walking())return false;
   var m=mapEl(),sv=OM198.svg();if(!m||!sv||!sv.isConnected||!m.offsetParent)return false;
   var r=m.getBoundingClientRect();if(r.width<50||r.height<50)return false;
   var el=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!(el&&m.contains(el))}catch(e){return false}}
 function wait(){
  if(RUN||WAIT)return;var t0=Date.now(),okT=0;
  WAIT=setInterval(function(){
   if(RUN){clearInterval(WAIT);WAIT=null;return}
   if(!Q.length){clearInterval(WAIT);WAIT=null;return}
   if(Date.now()-t0>30000){clearInterval(WAIT);WAIT=null;Q=[];release();return}   /* 30秒見えないまま: 演出なしで今の見た目に */
   if(!ready()){okT=0;return}
   if(!okT){okT=Date.now();return}
   if(Date.now()-okT>=220){clearInterval(WAIT);WAIT=null;start()}},60)}
 function release(){HOLD={g:{},s:{}};try{OM198.repaint()}catch(e){}}

 /* ---------- 音(すべてコード。Snd.fxp の口から。音オフなら何もしない) ---------- */
 function snd(name,fn,len){LOG.push({name:name,len:len,at:RUN?RUN.e:0});
  if(DBG.paused)return;try{if(typeof Snd==='undefined'||!Snd.fxp)return;Snd.fxp(function(AC,out){
   if(RUN&&!RUN.g){RUN.g=AC.createGain();RUN.g.gain.value=1;RUN.g.connect(out);RUN.ac=AC}
   fn(AC,RUN&&RUN.g||out,AC.currentTime+.02)})}catch(e){}}
 function tn(AC,o,type,f0,f1,t,d,v,att){var x=AC.createOscillator(),g=AC.createGain();x.type=type;x.frequency.setValueAtTime(f0,t);if(f1&&f1!==f0)x.frequency.exponentialRampToValueAtTime(f1,t+d);
  g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+(att||.008));g.gain.setValueAtTime(v,t+Math.max(.01,d*.6));g.gain.exponentialRampToValueAtTime(.0001,t+d);x.connect(g);g.connect(o);x.start(t);x.stop(t+d+.05)}
 var NB=null;
 function nz(AC,o,t,d,v,fr,type){if(!NB||NB.sampleRate!==AC.sampleRate){NB=AC.createBuffer(1,AC.sampleRate,AC.sampleRate);var a=NB.getChannelData(0),s=7;for(var i=0;i<a.length;i++){s=(s*16807)%2147483647;a[i]=s/1073741823-1}}
  var b=AC.createBufferSource(),f=AC.createBiquadFilter(),g=AC.createGain();b.buffer=NB;f.type=type||'lowpass';f.frequency.value=fr;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);b.connect(f);f.connect(g);g.connect(o);b.start(t);b.stop(t+d+.03)}
 /* スタンプ「ドン」: 低い太鼓(140→50Hz)＋紙を押す音(ローパスのノイズ)＋小さな2音。0.35秒 */
 function sStamp(){snd('stamp',function(AC,o,t){tn(AC,o,'sine',140,50,t,.26,.2);tn(AC,o,'triangle',220,90,t,.12,.06);nz(AC,o,t,.07,.09,900);
  tn(AC,o,'square',587.33,0,t+.1,.07,.035);tn(AC,o,'square',880,0,t+.17,.16,.035)},.35)}
 /* 解放「ピロリロリーン」: 上がっていく4音(ソ・シ・レ・ソ、矩形波)＋1オクターブ下の三角波＋余韻。0.75秒 */
 function sOpen(){snd('open',function(AC,o,t){[783.99,987.77,1174.66,1567.98].forEach(function(f,i){tn(AC,o,'square',f,0,t+i*.075,.11,.04);tn(AC,o,'triangle',f/2,0,t+i*.075,.13,.05)});
  tn(AC,o,'sine',1567.98,0,t+.3,.45,.03,.02);tn(AC,o,'sine',2093,0,t+.34,.4,.015,.02)},.75)}
 /* 光の玉が道を走る「シュッ」: 上がるノイズ(ローパス 400→2200Hz)。0.45秒 */
 function sRoad(){snd('road',function(AC,o,t){var b=AC.createBufferSource(),f=AC.createBiquadFilter(),g=AC.createGain();nz(AC,o,t,.01,.0001,100);b.buffer=NB;f.type='lowpass';
  f.frequency.setValueAtTime(400,t);f.frequency.exponentialRampToValueAtTime(2200,t+.4);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(.035,t+.25);g.gain.exponentialRampToValueAtTime(.0001,t+.45);
  b.connect(f);f.connect(g);g.connect(o);b.start(t);b.stop(t+.5)},.45)}
 /* 出発ゲート「ファンファーレ」: ド・ミ・ソ・ドーー、シ・ドーーー(矩形波)＋低音(三角波)＋上がる風の音。1.6秒 */
 function sGate(){snd('gate',function(AC,o,t){
  [[0,523.25,.12],[.13,659.25,.12],[.26,783.99,.12],[.39,1046.5,.42],[.85,987.77,.12],[.98,1046.5,.62]].forEach(function(n){tn(AC,o,'square',n[1],0,t+n[0],n[2],.05);tn(AC,o,'square',n[1]*1.003,0,t+n[0],n[2],.02)});
  [[0,130.81,.36],[.39,174.61,.42],[.85,196,.7]].forEach(function(n){tn(AC,o,'triangle',n[1],0,t+n[0],n[2],.09)});
  [[.39,1318.5],[.98,1318.5]].forEach(function(n){tn(AC,o,'sine',n[1],0,t+n[0],.5,.015,.03)});
  nz(AC,o,t+.3,1.2,.02,1200,'lowpass')},1.6)}

 /* ---------- 演出の部品(時刻 u で描く。u<0 まだ / 0..1 動く / u>1 済み) ---------- */
 function layer(){var sv=OM198.svg();if(!sv)return null;var L=sv.querySelector('g.fx-layer');if(!L||L.parentNode!==sv){L=E('g',{'class':'fx-layer'},sv)}else sv.appendChild(L);return L}
 function ease(u){return 1-Math.pow(1-u,3)}
 function back(u){var c=1.7;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)}
 function clamp(u){return Math.max(0,Math.min(1,u))}
 function plateScale(s,sc){var b=null;try{b=s.plate.getBBox()}catch(e){}if(!b||!s.lg)return;var cx=b.x+b.width/2,cy=b.y+b.height/2;
  if(sc===1)s.lg.removeAttribute('transform');else s.lg.setAttribute('transform','translate('+cx.toFixed(1)+' '+cy.toFixed(1)+') scale('+sc.toFixed(3)+') translate('+(-cx).toFixed(1)+' '+(-cy).toFixed(1)+')')}
 /* 1 スタンプ */
 function itStamp(id,t0){var s=OM198.spot(id);if(!s)return null;var g=null,R=s.R,k=s.k,dust=[];
  return {kind:'stamp',id:id,t0:t0,dur:DUR.stamp,cues:[[0,function(){}],[DUR.hit,function(q){delete HOLD.s[id];OM198.repaint();if(!q)sStamp()}]],
   draw:function(e){var L=layer();if(!L)return;if(!g){g=E('g',{'class':'fx-stamp'},L);
     g.big=E('g',{},g);E('circle',{cx:0,cy:0,r:R+5*k,fill:'none',stroke:'#d23a2e','stroke-width':(3.5*k).toFixed(1)},g.big);E('circle',{cx:0,cy:0,r:R+1.5*k,fill:'none',stroke:'#d23a2e','stroke-width':(1.2*k).toFixed(1),'stroke-dasharray':(2.5*k).toFixed(1)+' '+(2*k).toFixed(1)},g.big);
     E('rect',{x:-3*k,y:-R-10*k,width:6*k,height:6*k,fill:'#d23a2e',transform:'rotate(45 0 '+(-R-7*k)+')'},g.big);
     g.ink=E('circle',{cx:0,cy:0,r:R+6*k,fill:'none',stroke:'#d23a2e'},g);
     for(var i=0;i<8;i++){var a=i/8*Math.PI*2+.2;dust.push([E('rect',{width:3*k,height:3*k,fill:i%2?'#c9a46c':'#8a6a48'},g),Math.cos(a),Math.sin(a)])}}
    g.setAttribute('transform','translate('+s.X.toFixed(1)+' '+s.Y.toFixed(1)+')');
    var u=e/DUR.hit,rot=((id.length*37)%24)-12;
    if(e<DUR.hit){var uu=ease(clamp(u));g.big.setAttribute('transform','rotate('+(rot-22*(1-uu)).toFixed(1)+') scale('+(2.8-1.8*uu).toFixed(3)+')');g.big.setAttribute('opacity',(.25+.75*uu).toFixed(2))}
    else{var v=clamp((e-DUR.hit)/120);g.big.setAttribute('transform','rotate('+rot+')');g.big.setAttribute('opacity',(1-v).toFixed(2))}
    var w=clamp((e-DUR.hit)/(DUR.stamp-DUR.hit));g.ink.setAttribute('opacity',e<DUR.hit?0:(.55*(1-w)).toFixed(2));g.ink.setAttribute('r',(R+6*k+12*k*ease(w)).toFixed(1));g.ink.setAttribute('stroke-width',(4*k*(1-w)+.5).toFixed(1));
    dust.forEach(function(d){var dd=(R+6*k)+16*k*ease(w);d[0].setAttribute('x',(d[1]*dd-1.5*k).toFixed(1));d[0].setAttribute('y',(d[2]*dd-1.5*k).toFixed(1));d[0].setAttribute('opacity',e<DUR.hit?0:(1-w).toFixed(2))});
    var m=OM198.svg();if(m){var sh=e>=DUR.hit&&e<DUR.hit+160?Math.round(3*(1-(e-DUR.hit)/160)*(Math.floor(e/40)%2?1:-1)):0;m.style.transform=sh?'translate('+sh+'px,'+(sh>0?1:0)+'px)':''}},
   end:function(){if(g&&g.parentNode)g.parentNode.removeChild(g);g=null;var m=OM198.svg();if(m)m.style.transform=''}}}
 /* 2 道を走る光の玉 */
 function itRoad(from,to,t0){var a=OM198.spot(from),b=OM198.spot(to);if(!a||!b)return null;var pts=OM198.roadPts(from,to)||[[a.X,a.Y],[b.X,b.Y]],k=b.k,acc=[0],g=null;
  for(var i=1;i<pts.length;i++)acc.push(acc[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));var L0=acc[acc.length-1]||1;
  function at(d){for(var j=1;j<pts.length;j++)if(acc[j]>=d){var f=(d-acc[j-1])/((acc[j]-acc[j-1])||1);return [pts[j-1][0]+(pts[j][0]-pts[j-1][0])*f,pts[j-1][1]+(pts[j][1]-pts[j-1][1])*f]}return pts[pts.length-1]}
  return {kind:'road',id:to,t0:t0,dur:DUR.road+150,cues:[[0,function(q){if(!q)sRoad()}]],
   draw:function(e){var Ly=layer();if(!Ly)return;if(!g){g=E('g',{'class':'fx-road'},Ly);g.tr=E('polyline',{fill:'none',stroke:'#ffe07a','stroke-linecap':'round','stroke-linejoin':'round','stroke-width':(8*k).toFixed(1)},g);
     g.ball=E('circle',{r:6.5*k,fill:'#fffbe0',stroke:'#ffcf3a','stroke-width':(3*k).toFixed(1)},g)}
    var u=clamp(e/DUR.road),d=L0*ease(u),p=at(d),tail=[],d0=Math.max(0,d-L0*.35-40*k);
    for(var q=0;q<=10;q++)tail.push(at(d0+(d-d0)*q/10).map(function(v){return v.toFixed(1)}).join(','));
    g.tr.setAttribute('points',tail.join(' '));var fade=e>DUR.road?clamp((e-DUR.road)/150):0;g.tr.setAttribute('opacity',(.75*(1-fade)).toFixed(2));
    g.ball.setAttribute('cx',p[0].toFixed(1));g.ball.setAttribute('cy',p[1].toFixed(1));g.ball.setAttribute('opacity',(1-fade).toFixed(2))},
   end:function(){if(g&&g.parentNode)g.parentNode.removeChild(g);g=null}}}
 function star(g,k,c){var p=E('g',{},g);E('rect',{x:-1*k,y:-4*k,width:2*k,height:8*k,fill:c},p);E('rect',{x:-4*k,y:-1*k,width:8*k,height:2*k,fill:c},p);E('rect',{x:-1*k,y:-1*k,width:2*k,height:2*k,fill:'#ffffff'},p);return p}
 /* 3 解放のピカーン(gate=true なら出発ゲートの特別な光) */
 function itBurst(id,t0,gate,first){var s=OM198.spot(id);if(!s)return null;var R=s.R,k=s.k,g=null,rings=[],rays=[],stars=[],conf=[],dur=gate?DUR.gate:DUR.burst;
  var CC=['#ffd23a','#d23a2e','#2f5fb3','#4f9a4a','#fffaf0','#e8862a'];
  return {kind:gate?'gate':'open',id:id,t0:t0,dur:dur,
   cues:[[0,function(q){delete HOLD.g[id];OM198.repaint();if(!q){if(gate)sGate();else if(first)sOpen()}hop(gate)}]],
   draw:function(e){var Ly=layer();if(!Ly)return;
    if(!g){g=E('g',{'class':gate?'fx-gate':'fx-open'},Ly);
     if(gate){var vb=OM198.svg().viewBox.baseVal;g.pil=E('g',{},g);E('rect',{x:-R*1.25,y:vb.y-s.Y,width:R*2.5,height:s.Y-vb.y,fill:'#ffe07a'},g.pil);E('rect',{x:-R*.55,y:vb.y-s.Y,width:R*1.1,height:s.Y-vb.y,fill:'#fffbe0'},g.pil)}
     g.rays=E('g',{},g);var nr=gate?12:8;for(var i=0;i<nr;i++)rays.push(E('rect',{x:-1.6*k,width:3.2*k,fill:i%2?'#fff1a0':'#ffcf3a'},g.rays));
     for(var j=0;j<(gate?3:2);j++)rings.push(E('circle',{cx:0,cy:0,r:R,fill:'none',stroke:j%2?'#fff1a0':'#ffcf3a'},g));
     g.fl=E('circle',{cx:0,cy:0,r:R*1.05,fill:'#fffbe0'},g);
     for(var m=0;m<(gate?8:6);m++){var a=m/(gate?8:6)*Math.PI*2+.4,rr=R*(1.9+(m%3)*.45);stars.push([star(g,k,'#ffd23a'),Math.cos(a)*rr,Math.sin(a)*rr,m*60])}
     if(gate)for(var c=0;c<26;c++)conf.push([E('rect',{width:3.2*k,height:4.2*k,fill:CC[c%CC.length]},g),((c*53)%100/100-.5)*R*7,-R*(2.2+(c*29)%100/100*2.6),(c*71)%100/100]);
    }
    g.setAttribute('transform','translate('+s.X.toFixed(1)+' '+s.Y.toFixed(1)+')');
    var f=clamp(e/300);g.fl.setAttribute('opacity',(1-f).toFixed(2));g.fl.setAttribute('r',(R*(1.05+.25*ease(f))).toFixed(1));
    rings.forEach(function(r,j){var u=clamp((e-j*(gate?300:150))/(gate?800:600));r.setAttribute('r',(R+(gate?4.2:2.6)*R*ease(u)).toFixed(1));r.setAttribute('stroke-width',((gate?5:4)*k*(1-u)+.4).toFixed(1));r.setAttribute('opacity',(u<=0||u>=1?0:.95*(1-u)).toFixed(2))});
    var ur=clamp(e/(gate?1500:520)),len=(gate?R*3.2:R*1.1)*Math.sin(Math.PI*Math.min(1,ur)),r0=R+5*k+(gate?R*.6:R*.4)*ease(ur);
    rays.forEach(function(r,i){var a=i/rays.length*360+(gate?50*ease(ur):12*ur);r.setAttribute('y',(-r0-len).toFixed(1));r.setAttribute('height',Math.max(0,len).toFixed(1));r.setAttribute('transform','rotate('+a.toFixed(1)+')');r.setAttribute('opacity',(ur>=1?0:.9).toFixed(2))});
    stars.forEach(function(x){var u=clamp((e-200-x[3])/(gate?900:500)),sc=Math.sin(Math.PI*u);x[0].setAttribute('transform','translate('+x[1].toFixed(1)+' '+x[2].toFixed(1)+') scale('+sc.toFixed(3)+')');x[0].setAttribute('opacity',u>0&&u<1?1:0)});
    if(g.pil){var up=clamp(e/1600),pa=up<.25?up/.25:1-(up-.25)/.75;g.pil.setAttribute('opacity',(.5*pa).toFixed(2));g.pil.setAttribute('transform','scale('+(.4+.6*ease(clamp(up*3))).toFixed(3)+' 1)')}
    conf.forEach(function(c){var u=clamp((e-250)/1550);c[0].setAttribute('x',(c[1]+Math.sin(u*6+c[3]*6)*6*k).toFixed(1));c[0].setAttribute('y',(c[2]+u*R*4.4).toFixed(1));c[0].setAttribute('opacity',u<=0?0:(u>.8?(1-u)/.2:1).toFixed(2));c[0].setAttribute('transform','rotate('+(u*360*(c[3]>.5?1:-1)).toFixed(0)+' '+(c[1]).toFixed(1)+' '+(c[2]+u*R*4.4).toFixed(1)+')')});
    var pu=clamp(e/350);plateScale(s,e>=0&&pu<1?1+(gate?.45:.3)*(1-back(pu)):1)},
   end:function(){if(g&&g.parentNode)g.parentNode.removeChild(g);g=null;plateScale(s,1)}}}
 /* キングとルルがはねる(解放=ルル1人、ゲート=2人) */
 function hop(both){try{var a=OM198.actors();if(!a||rm())return;var L=both?[a.king,a.lulu]:[a.lulu];L.forEach(function(x){x.classList.remove('fxhop');void x.getBBox();x.classList.add('fxhop')});
  setTimeout(function(){L.forEach(function(x){x.classList.remove('fxhop')})},760)}catch(e){}}
 /* ルルのひとこと(吹き出し＋英語の声)。地図の上・押せない */
 function itLine(text,t0){var b=null;
  return {kind:'line',id:'',text:text,t0:t0,dur:DUR.line,cues:[[0,function(q){if(!q)try{say(text,.95,1.35,null,'lulu')}catch(e){}}]],
   draw:function(e){var m=mapEl(),a=OM198.actors();if(!m||!a)return;
    if(!b){b=document.getElementById('fxLine');if(!b){b=document.createElement('div');b.id='fxLine';b.setAttribute('aria-live','polite');m.appendChild(b)}b.innerHTML='';var nm=document.createElement('b');nm.textContent='Lulu';b.appendChild(nm);b.appendChild(document.createTextNode(text));b.appendChild(document.createElement('i'))}
    var mr=m.getBoundingClientRect(),lr=a.lulu.getBoundingClientRect(),w=b.offsetWidth,h=b.offsetHeight,cx=lr.left+lr.width/2-mr.left,x=Math.max(6,Math.min(mr.width-w-6,cx-w/2)),y=lr.top-mr.top-h-12;
    if(y<52){y=lr.bottom-mr.top+12;b.classList.add('below')}else b.classList.remove('below');
    b.style.left=x.toFixed(0)+'px';b.style.top=Math.max(4,y).toFixed(0)+'px';var tl=b.querySelector('i');if(tl){tl.style.left=Math.max(6,Math.min(w-20,cx-x-7)).toFixed(0)+'px';tl.style.display=b.classList.contains('below')?'none':''}
    b.classList.toggle('on',e<DUR.line-200)},
   end:function(){if(b&&b.parentNode)b.parentNode.removeChild(b);b=null}}}
 function pick(kind){var L=LINES[kind];var t=L[lineN%L.length];lineN++;return t}

 /* ---------- 並べて動かす ---------- */
 function plan(ev){
  var it=[],t=0;
  ev.st.forEach(function(id,i){var x=itStamp(id,t+i*DUR.stag);if(x)it.push(x)});
  if(ev.st.length)t+=DUR.stamp+(ev.st.length-1)*DUR.stag-120;
  var org=ev.st.length?ev.st[ev.st.length-1]:OM198.pos(),bt=null;
  var sg=ev.un.length>1?Math.min(DUR.stag,600/(ev.un.length-1)):0;   /* たくさん開いても、ずらすのは全部で0.6秒まで */
  ev.un.forEach(function(id,j){var tj=t+j*sg,g=id===ev.gate,r=org&&org!==id?itRoad(org,id,tj):null;if(r)it.push(r);var tb=tj+(r?DUR.road:0);if(bt===null)bt=tb;var b=itBurst(id,tb,g,j===0||g);if(b)it.push(b)});
  if(ev.un.length){var txt=ev.gate?pick('gate'):pick(ev.un.length>1?'many':'one');it.push(itLine(txt,bt+150))}
  var tot=0;it.forEach(function(x){tot=Math.max(tot,x.t0+x.dur)});
  return {items:it,total:tot}}
 function merge(){var ev={st:[],un:[],gate:null};Q.forEach(function(q){q.st.forEach(function(x){if(ev.st.indexOf(x)<0)ev.st.push(x)});q.un.forEach(function(x){if(ev.un.indexOf(x)<0)ev.un.push(x)});if(q.gate&&!ev.gate)ev.gate=q.gate});Q=[];
  ev.un=ev.un.filter(function(x){if(ev.st.indexOf(x)>=0||(prev&&prev[x]&&prev[x].done)){delete HOLD.g[x];return false}return true});   /* 光る前に済んだ所は、解放を出さずスタンプだけ */
  if(ev.gate&&ev.un.indexOf(ev.gate)<0)ev.gate=null;
  if(ev.gate){ev.un.splice(ev.un.indexOf(ev.gate),1);ev.un.unshift(ev.gate)}   /* ゲートを先に(いちばん大事な所) */
  return ev}
 function start(){
  if(RUN||!Q.length)return;var ev=merge(),P=plan(ev);
  RUN={ev:ev,items:P.items,total:P.total,t0:null,e:0,fired:{},g:null,ac:null};
  if(rm()){finish(true);return}
  document.addEventListener('pointerdown',skip,true);document.addEventListener('keydown',skip,true);
  if(DBG.paused)return;   /* 点検用: 止めたまま(seek で好きな時刻を描く) */
  requestAnimationFrame(frame)}
 function render(e,quiet){var R0=RUN;if(!R0)return;R0.e=e;
  R0.items.forEach(function(x,n){x.cues.forEach(function(c,ci){var key=n+':'+ci;if(!R0.fired[key]&&e>=x.t0+c[0]){R0.fired[key]=1;try{c[1](quiet)}catch(er){}}});
   var u=e-x.t0;if(u<0)return;if(u>x.dur){if(!x.gone){x.gone=1;x.end()}return}try{x.draw(u)}catch(er){}})}
 function frame(ts){if(!RUN||DBG.paused)return;if(RUN.t0===null)RUN.t0=ts;var e=ts-RUN.t0;render(e,false);if(e>=RUN.total)finish(false);else requestAnimationFrame(frame)}
 function skip(){if(RUN&&!DBG.paused)finish(true)}
 function finish(skipped){var R0=RUN;if(!R0)return;RUN=null;
  document.removeEventListener('pointerdown',skip,true);document.removeEventListener('keydown',skip,true);
  R0.items.forEach(function(x){try{x.end()}catch(e){}});   /* 飛ばしたときは吹き出しも消す */
  if(skipped&&R0.g&&R0.ac){try{var t=R0.ac.currentTime;R0.g.gain.cancelScheduledValues(t);R0.g.gain.setValueAtTime(R0.g.gain.value,t);R0.g.gain.linearRampToValueAtTime(.0001,t+.06)}catch(e){}}
  if(skipped&&R0.e<R0.total){try{if(R0.items.some(function(x,n){return x.kind==='line'&&R0.fired[n+':0']})&&typeof stopSay==='function')stopSay()}catch(e){}}
  if(R0.ev.un.length)LAST={un:R0.ev.un.slice(),gate:R0.ev.gate};
  release();if(Q.length)wait()}
 var LAST=null;
 /* 点検(テスト)用: 時を止めて、好きな時刻の絵にする。音は鳴らさない */
 function seek(ms){if(!RUN)return false;DBG.paused=true;render(ms,true);return true}

 /* ---------- 4 歩く2人: いまの場所の▼と足あと ---------- */
 function stand(kg,hpx,lg){try{var k=OM198.st.k,h=kg.querySelector('g.fx-here');
  if(!h){h=E('g',{'class':'fx-here'},kg);var b=E('g',{'class':'fx-bob'},h),Rw=[[0,7],[1,5],[2,3],[3,1]];Rw.forEach(function(r){E('rect',{x:(-r[1]/2-.5),y:r[0]-.5,width:r[1]+1,height:1.6,fill:'#3b2a1e'},b)});Rw.forEach(function(r){E('rect',{x:-r[1]/2+.35,y:r[0],width:r[1]-.7,height:1,fill:'#ffd23a'},b)})}
  h.setAttribute('transform','translate(0 '+(-hpx-9*k).toFixed(1)+') scale('+(2.3*k).toFixed(2)+')');kg.appendChild(h)}catch(e){}}
 function walk(on){var sv=OM198.svg();if(sv)sv.classList.toggle('fxwalk',!!on)}
 function step(x,y,fk,k){if(rm())return;var sv=OM198.svg();if(!sv)return;var act=sv.querySelector('g.om-act');if(!act)return;
  var g=sv.querySelector('g.fx-feet');if(!g||g.parentNode!==sv){g=E('g',{'class':'fx-feet'});sv.insertBefore(g,act)}
  var f=E('g',{'class':'fx-foot'},g),dx=(fk?2.2:-2.2)*k;E('rect',{x:(x+dx-2*k).toFixed(1),y:(y-2.6*k).toFixed(1),width:(4*k).toFixed(1),height:(5.2*k).toFixed(1),rx:(1.4*k).toFixed(1),fill:'#3b2a1e',stroke:'#fbf1d6','stroke-width':(.8*k).toFixed(1)},f);
  setTimeout(function(){if(f.parentNode)f.parentNode.removeChild(f)},2100)}

 return {diff:diff,hold:hold,stand:stand,walk:walk,step:step,
  /* 点検(テスト)用 */
  dbg:{pause:function(v){DBG.paused=!!v},seek:seek,running:function(){return !!RUN},
   info:function(){return RUN?{total:RUN.total,items:RUN.items.map(function(x){return {kind:x.kind,id:x.id,t0:x.t0,dur:x.dur,text:x.text||''}})}:null},
   log:function(){return LOG.slice()},queue:function(){return JSON.parse(JSON.stringify(Q))},last:function(){return LAST},end:function(){finish(false)},skip:function(){finish(true)},queued:function(){return Q.length},hold:function(){return JSON.parse(JSON.stringify(HOLD))},DUR:DUR,LINES:LINES}}
})();
try{window.MAPFX1222=MAPFX1222}catch(e){}   /* 恒常テスト(ブラウザ・node)から読む。ページの部品は関数の中にあるので */
