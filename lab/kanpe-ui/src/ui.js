/* カンペの発音表示の見くらべ(2026-12-30)。本編には入れない。
   同じ文・同じ声・同じ時刻表で、見せ方(A〜D)だけを替える。画面は時刻 t だけで決まる(render)ので、どのパターンも同じ瞬間を並べて見られる。
   A 今のまま(グレー→黒) / B 強い語だけ、言った所から赤茶 / C 強い音節の下の点が、その音の瞬間に光る / D ばね(弱い語が次の強い語へ縮んで寄り、強い語でトンと戻る。スマホも小さく震える)
   E のばす(強い語は字を横に伸ばし、弱い語は横に縮めて間に入れる。光らせない。強い語は左から黒くなり、母音の文字は、母音が鳴っている間だけかけてゆっくり進む) */
(function(){
'use strict';
var D=window.KUI_DATA,$=function(q){return document.querySelector(q)};
var GRAY=[107,101,82],INK=[16,19,31],TINT=[132,60,30],LAT=.3;   /* GRAY=本編の --strong / INK=本編の .cue.ev / LAT=「今の本編」で、言い終わってから判定が出るまで(仮) */
var S={pat:'A',s:'s1',voice:true,slow:false,ul:true,t:-1,play:false},app=$('#app'),els=[],card=null,run=0;
function clamp(x){return x<0?0:x>1?1:x}
function mix(a,b,p){return 'rgb('+a.map(function(v,i){return Math.round(v+(b[i]-v)*p)}).join(',')+')'}
function isOath(){return S.s==='oath'}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}

/* ---- 画面を組む(本編の showCue と同じ並び) ---- */
function build(){
 var o=isOath(),T=D.lines[S.s];app.classList.toggle('oath',o);document.body.classList.toggle('oath1221',o);document.body.classList.toggle('pt1221',o);
 $('#sceneView').innerHTML=o?D.oath:D.desk;
 var im=el('img','bg');im.alt='';im.src=o?D.sage:D.bg;$('.stage').insertBefore(im,$('.stage').firstChild);
 $('#msgText').textContent=o?T.text:D.npc;
 var p=$('#panel');card=$('#panel>.cue');card.className=o?'cue diag':'cue';[].slice.call(card.querySelectorAll('.w,.heard')).forEach(function(x){x.remove()});
 var stat=card.querySelector('.stat');
 els=T.w.map(function(k){var s=el('span','w'+(k.big&&!o?' s':''),k.t);card.insertBefore(s,stat);return {e:s,k:k,dot:null}});
 [].forEach.call($('#sceneView').querySelectorAll('button'),function(b){b.tabIndex=-1;b.setAttribute('aria-hidden','true')});
 if(!o){var hp=$('#panel>.btn.help');if(hp)hp.style.pointerEvents='none'}
 p.style.paddingBottom=o?'70px':'';
 fitCue(card);
 if(S.pat==='C'&&!o)els.forEach(function(x){if(!x.k.big)return;var d=el('i','dot');x.e.appendChild(d);x.dot=d;
  var n=x.e.firstChild,r=document.createRange();r.setStart(n,x.k.syl[0]);r.setEnd(n,x.k.syl[1]);var a=r.getBoundingClientRect(),b=x.e.getBoundingClientRect();d.style.left=((a.left+a.right)/2-b.left).toFixed(1)+'px'});
 spring();wide();render(S.t)}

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
/* ---- E: 折り返しは A と同じまま、行ごとに左から並べ直す。強い語 1.15倍・弱い語 0.80倍・すき間 6px(右にはみ出す行がある文だけ、その文の強い語の倍率を下げる) ---- */
var EB=1.15,EW=.8,EG=6;
function wide(){
 if(S.pat!=='E'||isOath())return;
 var cs=getComputedStyle(card),av=card.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight),L=[],f=EB;
 els.forEach(function(x){var l=L[L.length-1];var q=l&&l[l.length-1].r;if(!l||x.r.l<q.l+q.w-1)L.push([x]);else l.push(x)});
 L.forEach(function(l){var b=0,w=0;l.forEach(function(x){if(x.k.big)b+=x.r.w;else w+=x.r.w});f=Math.min(f,(av-w*EW-EG*(l.length-1))/b)});
 S.eb=f;
 L.forEach(function(l){var at=l[0].r.l;l.forEach(function(x){x.f=x.k.big?f:EW;x.e.style.transformOrigin='0 80%';x.e.style.transform='translateX('+(at-x.r.l).toFixed(2)+'px) scaleX('+x.f.toFixed(4)+')';at+=x.r.w*x.f+EG;
  if(x.k.big){var n=x.e.firstChild,o=x.e.getBoundingClientRect().left;x.v=x.k.vow.map(function(c,i){var r=document.createRange();r.setStart(n,Math.max(0,c-1));r.setEnd(n,Math.max(1,c));var q=r.getBoundingClientRect();return Math.min(x.r.w,((c===0?q.left:q.right)-o)/x.f)})}})})}
/* 強い語の、黒くなった所の先頭(字の中の左からのpx)。母音の文字の上は、母音が鳴っている時間だけかけて進む */
function front(x,t){var k=x.k,P=[[k.a,0],[k.beat,x.v[0]],[k.vend,x.v[1]],[Math.max(k.b,k.vend+.02),x.r.w]],i;
 if(t<=P[0][0]&&k.beat>k.a)return 0;for(i=1;i<4;i++)if(t<P[i][0])return P[i-1][1]+(P[i][1]-P[i-1][1])*(t-P[i-1][0])/Math.max(.001,P[i][0]-P[i-1][0]);return x.r.w}
var CALM=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;

/* ---- 時刻 t(秒。声の頭が0。-1=まだ)の絵 ---- */
function render(t){
 S.t=t;var T=D.lines[S.s],i;
 if(isOath()){   /* 本編の hl() と同じ: いま届いた語1つだけに .on(下線・一瞬ふくらむ)。色は最初から濃い */
  var last=-1;els.forEach(function(x,j){if(t>=x.k.a)last=j});els.forEach(function(x,j){var on=j===last;if(x.e.classList.contains('on')!==on)x.e.classList.toggle('on',on)});return}
 var now=!S.voice,done=t>=T.end+LAT;
 card.classList.toggle('ev',now&&done);
 els.forEach(function(x){
  var k=x.k,p=now?(done?1:0):clamp((t-k.a)/Math.max(.03,k.b-k.a)),to=S.pat==='B'&&k.big?TINT:INK;
  x.e.style.color=p<=0?'':mix(GRAY,to,p);
  if(S.pat==='E'&&k.big){var c=now||t<=k.a||t>=k.b&&t>=k.vend?-1:front(x,t),y=x.e.style,h=.09*parseFloat(y.fontSize||getComputedStyle(x.e).fontSize);
   if(c<0){y.backgroundImage='';y.webkitBackgroundClip=y.backgroundClip='';if(!now)y.color=t<=k.a?'':mix(GRAY,INK,1)}
   else{y.color='transparent';y.webkitBackgroundClip=y.backgroundClip='text';y.backgroundImage='linear-gradient(90deg,'+mix(GRAY,INK,1)+' '+(c-h).toFixed(1)+'px,'+mix(GRAY,INK,0)+' '+(c+h).toFixed(1)+'px)'}}
  if(x.dot){var dt=now?(done?1:-1):t-k.beat,g=dt<0?0:Math.exp(-dt/.22),st=x.dot.style;   /* 光って、0.4秒ほどで落ち着く */
   st.background=dt<0?'':mix([176,128,48],[255,190,40],g);st.boxShadow=g>.02?'0 0 '+(10*g).toFixed(1)+'px '+(2.5*g).toFixed(1)+'px rgba(255,176,32,'+(.65*g).toFixed(2)+')':''}
  if(S.pat!=='D'&&S.pat!=='E')x.e.style.transform=''});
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
function stop(){run++;S.play=false;if(src){try{src.stop()}catch(e){}src=null}}
function play(){
 stop();var id=run,T=D.lines[S.s],r=S.slow?D.slow:1;render(-1);S.play=true;
 buf(S.s+(S.slow?'-slow':'')).then(function(b){
  if(id!==run)return;var c=ac(),n=c.createBufferSource(),at=c.currentTime+.35,buzz=0;src=n;n.buffer=b;n.connect(c.destination);n.start(at);
  var big=T.w.filter(function(k){return k.big}),fin=T.end+(S.voice||isOath()?.6:LAT+.3);
  (function f(){
   if(id!==run)return;var t=(c.currentTime-at-(c.outputLatency||c.baseLatency||0))*r;
   render(t);
   if(S.pat==='D'&&S.voice&&!isOath())while(buzz<big.length&&t>=big[buzz].beat){buzz++;try{navigator.vibrate&&navigator.vibrate(buzz===big.length?24:12)}catch(e){}}
   if(t<fin)requestAnimationFrame(f);else{S.play=false;render(fin)}})()}).catch(function(e){S.play=false;S.err=String(e)})}

/* ---- 切り替え ---- */
function bar(){
 var b=$('#bar'),o=isOath();b.textContent='';var r1=el('div'),r2=el('div');b.appendChild(r1);b.appendChild(r2);
 function btn(r,x,on,fn,c,lab){var e=el('button',c||'',x);e.type='button';if(on!==null)e.setAttribute('aria-pressed',on?'true':'false');if(lab)e.setAttribute('aria-label',lab);e.addEventListener('click',fn);r.appendChild(e);return e}
 function set(o2){for(var k in o2)S[k]=o2[k];S.t=-1;bar();build();play()}
 if(o){btn(r1,'下線あり',S.ul,function(){set({ul:true})},'w2');btn(r1,'下線なし',!S.ul,function(){set({ul:false})},'w2')}
 else ['A','B','C','D','E'].forEach(function(p){btn(r1,p,S.pat===p,function(){set({pat:p})},'pat')});
 btn(r1,'▶',null,play,'','もういちど');
 ['s1','s2','s3','s4'].forEach(function(k,i){btn(r2,String(i+1),S.s===k,function(){set({s:k})},'','文'+(i+1))});
 btn(r2,'誓い',o,function(){set({s:'oath'})},'w2');
 var v=btn(r2,S.voice?'声どおり':'今の本編',S.voice,function(){set({voice:!S.voice})},'w3','進み方');v.disabled=o;
 btn(r2,'ゆっくり',S.slow,function(){set({slow:!S.slow})},'w3');
 app.classList.toggle('nound',!S.ul)}
window.addEventListener('resize',function(){clearTimeout(window.__kr);window.__kr=setTimeout(build,120)});
window.KUI={S:S,set:function(o){stop();for(var k in o)S[k]=o[k];bar();build()},render:function(t){stop();render(t)},play:play,buf:buf,els:function(){return els},front:function(i,t){return front(els[i],t)},data:D};
$('#micFab').addEventListener('click',play);
bar();build();
})();
