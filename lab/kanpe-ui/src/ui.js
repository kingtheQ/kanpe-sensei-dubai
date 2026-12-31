/* カンペの発音表示の見くらべ(2026-12-30)。本編には入れない。
   同じ文・同じ声・同じ時刻表で、見せ方(A〜D)だけを替える。画面は時刻 t だけで決まる(render)ので、どのパターンも同じ瞬間を並べて見られる。
   A 今のまま(グレー→黒) / B 強い語だけ、言った所から赤茶 / C 強い音節の下の点が、その音の瞬間に光る / D ばね(弱い語が次の強い語へ縮んで寄り、強い語でトンと戻る。スマホも小さく震える)
   E のばす(動き。どの語も最初はふつうの幅。声がその語を通る間に、強い語は右へ少しずつ伸び、弱い語は潰れる。黒くなる進みと、伸び・潰れの進みは同じ1つの値)
     伸びる分の場所は最初から空けてあるので、行も、ほかの語も動かない(どの語も左の端は動かない)。通りすぎた語は、伸びた形・潰れた形のまま残す。光らせない。声は3つ: ふつう(のばさない)・少し(強い母音が1.4倍)・のばす(約2.1倍)。押すとすぐその声で流れる。動きは、いつも鳴っている声の時刻に合わせる
     ヘルプの流れ(「のばす」か、カンペの下の「ヘルプ」): 弱い塊だけ(ゆっくり→本当の速さ) → のばした文 → ふつうの文。2026-12-31 キング。塊を押すと、その塊だけもう一度。
     「ふつう」だけを押した時は会話の声なので、文字は伸びない(伸びるのはヘルプの時だけ) */
(function(){
'use strict';
var D=window.KUI_DATA,$=function(q){return document.querySelector(q)};
var GRAY=[107,101,82],INK=[16,19,31],TINT=[132,60,30],LAT=.3;   /* GRAY=本編の --strong / INK=本編の .cue.ev / LAT=「今の本編」で、言い終わってから判定が出るまで(仮) */
var S={pat:'A',s:'s1',voice:true,slow:false,ul:true,lv:2,step:null,t:-1,play:false}   /* step=ヘルプの流れの、いまの段。{c:塊の番号,slow:1/0} か {lv:0〜2}。null=流れていない */
var GAP={c:.12,n:.3,s:.45}   /* 段のあいだ(秒): 同じ塊のゆっくり→本当の速さ / 塊→次の塊 / 文の前 */,app=$('#app'),els=[],card=null,run=0;
function clamp(x){return x<0?0:x>1?1:x}
function mix(a,b,p){return 'rgb('+a.map(function(v,i){return Math.round(v+(b[i]-v)*p)}).join(',')+')'}
function isOath(){return S.s==='oath'}
function isE(){return S.pat==='E'&&!isOath()}
function lv(){return S.step&&S.step.lv!=null?S.step.lv:S.lv}
function chunk(){return isE()&&S.step&&S.step.c!=null?D.chunk[S.s][S.step.c]:null}
function moves(){return isE()&&S.lv!==0}   /* 文字が伸びて潰れるか */
var FAR=1e6;
function line(){
 var c=chunk();if(!c)return (isE()?[D.lines,D.mid,D.long][lv()]:D.lines)[S.s];
 var L=D.lines[S.s],q=S.step.slow?c.slow:c.real;
 return {text:L.text,end:q.end,w:L.w.map(function(k,i){return i>=c.i&&i<c.i+c.n?q.w[i-c.i]:Object.assign({},k,{a:FAR,b:FAR,beat:FAR,vend:FAR,off:1})})}}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}

/* ---- 画面を組む(本編の showCue と同じ並び) ---- */
function build(){
 var o=isOath(),T=line();app.classList.toggle('oath',o);document.body.classList.toggle('oath1221',o);document.body.classList.toggle('pt1221',o);
 $('#sceneView').innerHTML=o?D.oath:D.desk;
 var im=el('img','bg');im.alt='';im.src=o?D.sage:D.bg;$('.stage').insertBefore(im,$('.stage').firstChild);
 $('#msgText').textContent=o?T.text:D.npc;
 var p=$('#panel');card=$('#panel>.cue');card.className=o?'cue diag':'cue';[].slice.call(card.querySelectorAll('.w,.heard')).forEach(function(x){x.remove()});
 var stat=card.querySelector('.stat');
 els=T.w.map(function(k,i){var s=el('span','w'+(k.big&&!o?' s':'')+(k.off?' off':''),k.t);if(S.pat==='E'&&!o)s.addEventListener('click',function(){tap(i)});card.insertBefore(s,stat);return {e:s,k:k,dot:null}});
 [].forEach.call($('#sceneView').querySelectorAll('button'),function(b){b.tabIndex=-1;b.setAttribute('aria-hidden','true')});
 if(!o){var hp=$('#panel>.btn.help');if(hp){if(S.pat==='E')hp.addEventListener('click',help);else hp.style.pointerEvents='none'}}
 p.style.paddingBottom=o?'70px':'';
 room();fitCue(card);
 if(S.pat==='C'&&!o)els.forEach(function(x){if(!x.k.big)return;var d=el('i','dot');x.e.appendChild(d);x.dot=d;
  var n=x.e.firstChild,r=document.createRange();r.setStart(n,x.k.syl[0]);r.setEnd(n,x.k.syl[1]);var a=r.getBoundingClientRect(),b=x.e.getBoundingClientRect();d.style.left=((a.left+a.right)/2-b.left).toFixed(1)+'px'});
 spring();render(S.t)}

/* ---- D: 弱い語の寄る先を、実際に折り返した位置から決める ---- */
var GR=[];
function spring(){
 GR=[];if(isOath())return;var g=[];
 els.forEach(function(x){var q=x.e.getBoundingClientRect();x.r={l:q.left,w:q.width,t:q.top,b:q.bottom};if(x.k.big){GR.push({s:x,weak:g});g=[]}else g.push(x)});
 GR.forEach(function(q){
  var n=q.weak.length,SH=.88,GAP=8,edge=null,i;   /* 右から順に、すき間を8pxに詰めて、幅を88%に縮める */
  for(i=n-1;i>=0;i--){var x=q.weak[i],nx=i===n-1?q.s:q.weak[i+1],same=Math.abs(x.r.b-nx.r.b)<x.e.offsetHeight*.8;
   var right=same?(i===n-1?nx.r.l-GAP:edge-GAP):x.r.l+x.r.w;   /* 強い語が次の行なら、行の終わりへ寄る */
   x.dx=Math.max(0,right-(x.r.l+x.r.w));x.sh=SH;edge=x.r.l+x.r.w+x.dx-x.r.w*SH}})}
/* ---- E: 強い語の右に、伸びる分の場所を先に空ける(折り返しもこの幅で決まる)。1行に入らない長い語は、入る分だけ ---- */
var EB=1.3,EW=.76;
function room(){
 if(!moves())return;var cs=getComputedStyle(card),av=card.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)-1;
 els.forEach(function(x){if(!x.k.big){x.f=EW;return}var w=x.e.getBoundingClientRect().width,add=Math.max(0,Math.min((EB-1)*w,av-w));x.f=1+add/w;x.e.style.marginRight=(add/parseFloat(getComputedStyle(x.e).fontSize)).toFixed(4)+'em'})}
/* その語の進み 0〜1。黒の先頭と、横の伸び・潰れの両方に使う。強い語は、母音の間に大きく進み、前後の子音の間はゆっくり(母音の0.3倍の速さ)。弱い語は、語の長さのまま一息に通る */
function prog(k,t){
 if(k.off)return 0;
 if(!k.big)return clamp((t-k.a)/Math.max(.03,k.b-k.a));
 var R=.3,e=Math.max(k.vend,Math.min(k.b,k.vend+.12));if(t>=e)return 1;var q=R*(Math.min(Math.max(t,k.a),k.beat)-k.a)+Math.max(0,Math.min(t,k.vend)-k.beat)+R*Math.max(0,Math.min(t,e)-k.vend),p=clamp(q/(R*(k.beat-k.a)+k.vend-k.beat+R*(e-k.vend)));
 return .5*p+.5*p*p*(3-2*p)}
var CALM=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;

/* ---- 時刻 t(秒。声の頭が0。-1=まだ)の絵 ---- */
function render(t){
 S.t=t;var T=line(),i;
 if(isOath()){   /* 本編の hl() と同じ: いま届いた語1つだけに .on(下線・一瞬ふくらむ)。色は最初から濃い */
  var last=-1;els.forEach(function(x,j){if(t>=x.k.a)last=j});els.forEach(function(x,j){var on=j===last;if(x.e.classList.contains('on')!==on)x.e.classList.toggle('on',on)});return}
 var ex=isE(),mv=moves(),still=!!(chunk()&&S.step.slow),now=!S.voice&&!ex,done=t>=T.end+LAT;
 card.classList.toggle('ev',now&&done);
 els.forEach(function(x){
  var k=x.k,p=now?(done?1:0):clamp((t-k.a)/Math.max(.03,k.b-k.a)),to=S.pat==='B'&&k.big?TINT:INK;
  x.e.style.color=p<=0?'':mix(GRAY,to,p);
  if(mv){var y=x.e.style,q=prog(k,t),h=.09*parseFloat(y.fontSize||getComputedStyle(x.e).fontSize);
   y.transformOrigin='0 80%';y.transform=q<=0||still?'':'scaleX('+(1+(x.f-1)*q).toFixed(4)+')';
   if(k.big&&q>0&&q<1){var c=q*(x.r.w+2*h)-h;y.color='transparent';y.webkitBackgroundClip=y.backgroundClip='text';y.backgroundImage='linear-gradient(90deg,'+mix(GRAY,INK,1)+' '+(c-h).toFixed(1)+'px,'+mix(GRAY,INK,0)+' '+(c+h).toFixed(1)+'px)'}
   else{y.backgroundImage='';y.webkitBackgroundClip=y.backgroundClip='';y.color=q<=0?'':mix(GRAY,INK,q)}}
  if(x.dot){var dt=now?(done?1:-1):t-k.beat,g=dt<0?0:Math.exp(-dt/.22),st=x.dot.style;   /* 光って、0.4秒ほどで落ち着く */
   st.background=dt<0?'':mix([176,128,48],[255,190,40],g);st.boxShadow=g>.02?'0 0 '+(10*g).toFixed(1)+'px '+(2.5*g).toFixed(1)+'px rgba(255,176,32,'+(.65*g).toFixed(2)+')':''}
  if(S.pat!=='D'&&!mv)x.e.style.transform=''});
 if(S.pat==='D')GR.forEach(function(q){
  var b=q.s.k.beat,q0=q.weak.length?q.weak[0].k.a:b-.1,c=0,pop=0,d=t-b;
  if(!now&&!CALM&&t>=0){
   if(d<0)c=q.weak.length?Math.pow(clamp((t-q0)/Math.max(.08,b-q0)),1.4):0;
   else{c=Math.max(-.12,Math.exp(-d/.085)*Math.cos(d*26));pop=Math.exp(-d/.10)*Math.cos(d*20)}}
  q.weak.forEach(function(x){x.e.style.transformOrigin='100% 80%';x.e.style.transform=Math.abs(c)<.004?'':'translateX('+(x.dx*c).toFixed(2)+'px) scaleX('+(1-(1-x.sh)*c).toFixed(4)+')'});
  q.s.e.style.transformOrigin='50% 85%';q.s.e.style.transform=Math.abs(pop)<.004?'':'scale('+(1+Math.min(.09,9/q.s.r.w)*pop).toFixed(4)+')'})}

/* ---- 声。時刻は AudioContext の時計から(スマホの音の遅れ outputLatency も引く) ---- */
var AC=null,BUF={},src=null;
function ac(){if(!AC)AC=new (window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();return AC}
function buf(k){if(BUF[k])return BUF[k];var s=atob(D.voice[k].split(',')[1]),u=new Uint8Array(s.length);for(var i=0;i<s.length;i++)u[i]=s.charCodeAt(i);
 return BUF[k]=new Promise(function(ok,ng){ac().decodeAudioData(u.buffer,ok,ng)})}
function halt(){run++;S.play=false;if(src){try{src.stop()}catch(e){}src=null}}
function stop(){halt();if(S.step){S.step=null;relink()}}
/* ヘルプの流れ。塊ごとに「ゆっくり→本当の速さ」、そのあと、のばした文、ふつうの文。動きも、その時に鳴っている声の時刻に合わせる */
function one(c){return [{c:c,slow:1},{c:c,slow:0}]}
function flow(){return D.chunk[S.s].reduce(function(a,c,i){return a.concat(one(i))},[]).concat([{lv:2},{lv:0}])}
function play(){stop();if(isE()&&S.lv===2)seq(flow());else go()}
/* 段が替わる時は、画面を組み直さず、語の時刻だけ入れ替える(背景がちらつかない・どの語も動かない) */
function relink(){var T=line();els.forEach(function(x,i){x.k=T.w[i];x.e.classList.toggle('off',!!x.k.off)});render(S.t)}
function seq(q){halt();S.step=q[0];S.t=-1;relink();go(q.slice(1))}
function help(){halt();S.step=null;S.t=-1;if(S.lv!==2){S.lv=2;bar();build()}play()}   /* 会話の並びからは、伸びる場所を空けた並びに組み直す */
function tap(i){var C=D.chunk[S.s];for(var n=0;n<C.length;n++)if(i>=C[n].i&&i<C[n].i+C[n].n){seq(one(n));return}}
function go(rest){
 var id=run,ck=chunk(),T=line(),r=S.slow&&!ck?D.slow:1;render(-1);S.play=true;
 buf(ck?S.s+'-c'+S.step.c+(S.step.slow?'s':''):S.s+(isE()?['','-mid','-long'][lv()]:'')+(S.slow?'-slow':'')).then(function(b){
  if(id!==run)return;var c=ac(),n=c.createBufferSource(),at=c.currentTime+(ck?.15:.35),buzz=0;src=n;n.buffer=b;n.connect(c.destination);n.start(at);
  var big=T.w.filter(function(k){return k.big}),fin=ck?T.end+.1:T.end+(S.voice||isOath()||isE()?.6:LAT+.3);
  (function f(){
   if(id!==run)return;var t=(c.currentTime-at-(c.outputLatency||c.baseLatency||0))*r;
   render(t);
   if(S.pat==='D'&&S.voice&&!isOath())while(buzz<big.length&&t>=big[buzz].beat){buzz++;try{navigator.vibrate&&navigator.vibrate(buzz===big.length?24:12)}catch(e){}}
   if(t<fin)requestAnimationFrame(f);else if(rest&&rest.length){render(fin);setTimeout(function(){if(id===run)seq(rest)},GAP[rest[0].c==null?'s':rest[0].slow?'n':'c']*1000)}
   else if(ck){S.step=null;S.play=false;S.t=-1;relink()}else{S.play=false;render(fin)}})()}).catch(function(e){S.play=false;S.err=String(e)})}

/* ---- 切り替え ---- */
function bar(){
 var b=$('#bar'),o=isOath();b.textContent='';var r1=el('div'),r2=el('div');b.appendChild(r1);b.appendChild(r2);
 function btn(r,x,on,fn,c,lab){var e=el('button',c||'',x);e.type='button';if(on!==null)e.setAttribute('aria-pressed',on?'true':'false');if(lab)e.setAttribute('aria-label',lab);e.addEventListener('click',fn);r.appendChild(e);return e}
 function set(o2){halt();S.step=null;for(var k in o2)S[k]=o2[k];S.t=-1;bar();build();play()}
 if(o){btn(r1,'下線あり',S.ul,function(){set({ul:true})},'w2');btn(r1,'下線なし',!S.ul,function(){set({ul:false})},'w2')}
 else ['A','B','C','D','E'].forEach(function(p){btn(r1,p,S.pat===p,function(){set({pat:p})},'pat')});
 btn(r1,'▶',null,play,'','もういちど');
 ['s1','s2','s3','s4'].forEach(function(k,i){btn(r2,String(i+1),S.s===k,function(){set({s:k})},'','文'+(i+1))});
 btn(r2,'誓い',o,function(){set({s:'oath'})},'w2');
 b.classList.toggle('e3',isE());if(isE())['ふつう','少し','のばす'].forEach(function(x,i){btn(r2,x,S.lv===i,function(){set({lv:i})},'v'+i,['ふつうの声','少しのばす声','ヘルプ：弱い所だけ、のばした文、ふつうの文'][i])});
 else{var v=btn(r2,S.voice?'声どおり':'今の本編',S.voice,function(){set({voice:!S.voice})},'w3','進み方');v.disabled=o}
 btn(r2,'ゆっくり',S.slow,function(){set({slow:!S.slow})},'w3');
 app.classList.toggle('nound',!S.ul)}
window.addEventListener('resize',function(){clearTimeout(window.__kr);window.__kr=setTimeout(build,120)});
window.KUI={S:S,set:function(o){halt();S.step=null;for(var k in o)S[k]=o[k];bar();build()},render:function(t){halt();render(t)},play:play,step:function(q){halt();S.step=q;S.t=-1;relink()},buf:buf,els:function(){return els},prog:function(i,t){return prog(els[i].k,t)},line:line,data:D};
$('#micFab').addEventListener('click',play);
bar();build();
})();
