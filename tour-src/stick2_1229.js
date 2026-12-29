/* ===== くっつき方 3パターン(キング 2026-12-29・試作2: まだどの場面からも呼んでいない) =====
   どれも1場面・絵は1つ・選ばせない。紙に出ている短い塊を声に出すと、磁石が物をつかむ。
   a 引きあげる  海の底の影を、go for a … と言うたびに1段ずつ引きあげる。水から出るまで、何センチの何が来るか分からない
   b 打ちあげる  塊を1つ言うたびに、足もとにくっついて火を吹く。前より高く。次の目じるしまで、あと少し
   c ころがす    in … と言えた物が、何でも玉にくっつく。玉が育つと、まわりが小さくなる。お手本に無い言葉でもよい
   マイク: 1回の遊びの間、開きっぱなし(連続・途中経過あり)。閉じたら 0.08秒で開き直す。聞こえ始めた瞬間に、磁石がふるえる。言葉は言い終わりを待たず、聞こえた所から光る
   待つ: だまっていても、何も減らない・戻らない・まちがいにならない。ルルが言うのは、ヘルプを押した時と、25秒ずっと静かな時の1回だけ
   決まり: 外へ通信しない(聞き取りは本編と同じブラウザの機能)。AIを使わない。残すのは kanpe-stick2-v1(いちばん大きい・高い)だけで、声と言葉は残さない
   使い方: STK2.start('a'|'b'|'c', cb)。表は stick2_1229_data.py、絵は stick2_1229_art.py、恒常テスト tests/test_stick2_1229.py */
var STK2=(function(){
 var D=/*STK2*/null,KEY='kanpe-stick2-v1',R=null,self={},PI=Math.PI,LONG=25000;
 function $(i){return document.getElementById(i)}
 function on(){return !!(R&&G.scene===R.S&&G.view==='scene')}
 function now(){return performance.now()}
 function rnd(a,b){return a+Math.random()*(b-a)}
 function lim(v,a,b){return Math.max(a,Math.min(b,v))}
 self.on=on;self.D=function(){return D};
 function load(){try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&o.v===1)return {v:1,a:o.a||{},an:o.an|0,b:+o.b||0,s:o.s||{},c:+o.c||0,cn:o.cn|0}}catch(e){}return {v:1,a:{},an:0,b:0,s:{},c:0,cn:0}}
 function store(){try{localStorage.setItem(KEY,JSON.stringify(R.M))}catch(e){}}
 self.clear=function(){try{localStorage.removeItem(KEY)}catch(e){}};

 /* ---------- 言葉 ---------- */
 var FIX=[[/\bgopher\b/g,'go for'],[/\bgoforit\b/g,'go for it'],[/\bbe four\b/g,'before'],[/\binfront\b/g,'in front'],[/\b(embed|inbed)\b/g,'in bed'],[/\binspace\b/g,'in space'],[/\blap top\b/g,'laptop'],[/\bafter noon\b/g,'afternoon'],[/\bweek end\b/g,'weekend']],
     DET={a:1,an:1,the:1,my:1,your:1,our:1,his:1,her:1,their:1,some:1,this:1,that:1},FOR={'for':1,four:1,'4':1,fore:1,'or':1,'from':1};
 function norm(t){t=' '+String(t||'').toLowerCase().replace(/[’‘`]/g,"'").replace(/é/g,'e').replace(/[^a-z0-9' ]+/g,' ')+' ';FIX.forEach(function(f){t=t.replace(f[0],f[1])});return t.split(/\s+/).filter(Boolean)}
 function lev1(a,b){if(a===b)return true;if(Math.abs(a.length-b.length)>1||Math.min(a.length,b.length)<4)return false;var i=0,j=0,e=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++}else{if(++e>1)return false;if(a.length>b.length)i++;else if(b.length>a.length)j++;else{i++;j++}}}return e+(a.length-i)+(b.length-j)<=1}
 function at(W,h){var o=[],i;for(i=0;i<W.length;i++)if(h.indexOf(W[i])>=0)o.push(i);return o}
 self.norm=norm;

 /* ---------- マイク: 開きっぱなし。言葉は「この回で何回聞こえたか」で数えるので、続けて何度言ってもよい ---------- */
 function fing(){return !SR||!!PREF.silent||!!(R&&R.nomic)}
 function micOff(){var c=R&&R.rec;if(!R)return;R.rec=null;clearTimeout(R.rt);R.H=null;if(R.mic)R.mic.classList.remove('down','ftlisten');if(c){try{c.onresult=c.onerror=c.onend=c.onstart=c.onaudiostart=c.onsoundstart=c.onspeechstart=null;c.abort()}catch(e){}}}
 function toFing(){micOff();R.nomic=1;R.fing=true;MICFAB.bind(null);tell(D.t[R.k+'0f'],2600,1)}
 function again(ms){clearTimeout(R.rt);R.rt=setTimeout(gd2(listen),ms)}
 function gd2(f){var s=R;return function(){if(R===s&&on())f()}}
 function listen(){
  if(!on()||R.hold||R.rec||R.talk||document.hidden||fing())return;
  var me=R,c,err='',t0=now(),fresh=1;try{c=new SR()}catch(e){toFing();return}
  R.rec=c;R.H=null;R.cred={};R.sT=[];R.cut=0;c.lang='en-US';c.continuous=true;c.interimResults=true;c.maxAlternatives=4;R.opens=(R.opens|0)+1;
  function mine(){return R===me&&R.rec===c}
  function live(){if(mine()){R.mic.classList.add('down','ftlisten')}}
  c.onaudiostart=live;c.onstart=function(){setTimeout(live,500)};
  c.onsoundstart=c.onspeechstart=function(){if(mine()){R.snd=now();R.hum=now();R.hinted=0}};   /* 声が入った瞬間: まだ言葉になっていなくても、磁石がふるえる */
  c.onresult=function(ev){if(!mine())return;if(!on()){micOff();return}R.snd=R.hum=now();R.hinted=0;fresh=0;take(ev.results,false)};
  c.onerror=function(ev){err=(ev&&ev.error)||''};
  c.onend=function(){if(!mine())return;if(R.H&&!R.H.fin)take(R.H.raw,true);R.rec=null;R.mic.classList.remove('down','ftlisten');if(!on())return;
   if(/not-allowed|audio-capture|service-not/.test(err)){toFing();return}
   R.fail=now()-t0<350&&fresh?(R.fail|0)+1:0;again(R.fail>3?1500:80)};   /* 閉じたら、すぐ開き直す。続けてすぐ閉じられた時だけ、少し間を置く */
  try{c.start()}catch(e){R.rec=null;again(500)}}
 /* 聞こえた文 → 区切りごとの候補。古い Android は、伸びていく文を別々の区切りで返すので、前の区切りを飲みこむ(同じ文がもう一度来た時は、0.35秒より近ければ同じ声、離れていれば言い直し) */
 function take(rs,end){var S=[],i,j,n,p;for(i=0;i<rs.length;i++){var r=rs[i],A=[];if(!R.sT[i])R.sT[i]=now();n=r.length||1;for(j=0;j<n;j++){var x=r[j];if(x&&x.transcript)A.push(norm(x.transcript))}if(!A.length||!A[0].length)continue;
   p=S[S.length-1];if(p&&(p.A[0].length<A[0].length||p.A[0].length===A[0].length&&R.sT[i]-R.sT[p.i]<350)&&p.A[0].every(function(w,q){return w===A[0][q]}))S.pop();S.push({i:i,A:A,fin:end||r.isFinal!==false})}
  var H={raw:rs,S:S,fin:!S.length||S[S.length-1].fin};R.H=H;if(!S.length)return;R.g.hear(H)}
 /* h のどれかが何回聞こえたか(候補のうち、いちばん多いもの) */
 function cnt(H,h){return H.S.reduce(function(a,s){return a+Math.max.apply(null,s.A.map(function(W){return at(W,h).length}))},0)}
 function fresh(H,k,h){var n=cnt(H,h),c=R.cred[k]|0;if(n>c){R.cred[k]=n;return n-c}return 0}
 function eat(H,k,h){if(H)R.cred[k]=Math.max(R.cred[k]|0,cnt(H,h))}
 /* 最後に聞こえた h の前に、のり(for / in)があるか */
 function glued(H,h,GL){for(var i=H.S.length-1;i>=0;i--){var A=H.S[i].A,hit=false;for(var j=0;j<A.length;j++){var q=at(A[j],h);if(!q.length)continue;hit=true;var z=q[q.length-1];if(A[j].slice(Math.max(0,z-4),z).some(function(w){return GL[w]}))return true}if(hit)return false}return false}
 function tail(H,h){var W=H.S.length?H.S[H.S.length-1].A[0]:[],q=h?at(W,h):[];return W.slice(q.length?q[q.length-1]+1:0).slice(-9)}

 /* ---------- 音(ぜんぶこのページの中で作る。マイクが開いているので、曲は流さず、短い音だけ) ---------- */
 var AU=(function(){var A=null,out,noise,PENT=[60,62,64,67,69,72,74,76,79,81,84];
  function ok(){try{return localStorage.getItem('kd_snd')!=='off'}catch(e){return true}}
  function boot(){if(!ok())return false;if(!A){var K=window.AudioContext||window.webkitAudioContext;if(!K)return false;try{A=new K({latencyHint:'interactive'})}catch(e){return false}
    out=A.createGain();out.gain.value=.5;var c=A.createDynamicsCompressor();c.threshold.value=-12;c.ratio.value=6;out.connect(c);c.connect(A.destination);noise=A.createBuffer(1,A.sampleRate|0,A.sampleRate);var d=noise.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=Math.random()*2-1}
   if(A.state!=='running')try{A.resume().catch(function(){})}catch(e){}return true}
  function env(t,g,a,d){var e=A.createGain();e.gain.setValueAtTime(.0001,t);e.gain.linearRampToValueAtTime(g,t+a);e.gain.exponentialRampToValueAtTime(.0001,t+a+d);e.connect(out);return e}
  function osc(ty,f0,f1,t,g,a,d){var o=A.createOscillator();o.type=ty;o.frequency.setValueAtTime(f0,t);if(f1!==f0)o.frequency.exponentialRampToValueAtTime(f1,t+a+d*.7);o.connect(env(t,g,a,d));o.start(t);o.stop(t+a+d+.05)}
  function hit(f,q,t,g,d,f1,a){var s=A.createBufferSource(),b=A.createBiquadFilter();s.buffer=noise;b.type='bandpass';b.frequency.setValueAtTime(f,t);if(f1)b.frequency.exponentialRampToValueAtTime(f1,t+d);b.Q.value=q;s.connect(b);b.connect(env(t,g,a||.001,d));s.start(t,Math.random()*.4);s.stop(t+d+(a||0)+.03)}
  function hz(m){return 440*Math.pow(2,(m-69)/12)}function up(n){return hz(PENT[lim(n|0,0,PENT.length-1)])}
  var FX={
   snap:function(t){hit(3100,1.3,t,2.0,.007);hit(1700,2.4,t+.001,1.8,.016);osc('triangle',1150,760,t,.20,.001,.018);hit(2300,1.4,t+.055,2.5,.009);hit(1050,2.0,t+.056,3.4,.026);osc('triangle',820,470,t+.055,.42,.001,.034);osc('sine',230,110,t+.056,.6,.001,.075)},   /* カチャッ: 地球儀のパズルで決まった音と同じ作り */
   pull:function(t,n){FX.snap(t);osc('sine',95,60,t+.06,.7,.005,.2);[0,1,2].forEach(function(i){hit(500+i*90,5,t+.1+i*.055,1.5,.03)});osc('triangle',up(n),up(n+1),t+.08,.28,.01,.3)},   /* 巻きあげ: 引くほど音が上がる */
   weak:function(t){hit(700,4,t,1.2,.03);osc('sine',190,150,t,.25,.01,.12)},
   bit:function(t,n){hit(2600,2,t,1.1,.01);osc('triangle',up(n+4),up(n+4),t,.12,.002,.09)},
   splash:function(t){hit(900,.7,t,2.6,.5,300,.01);hit(2400,.8,t+.05,1.2,.35,900,.02);osc('sine',120,50,t,.7,.004,.25)},
   show:function(t,n){[0,2,4,5+n].forEach(function(k,i){osc('triangle',up(k),up(k),t+i*.075,.24,.004,.42);osc('sine',up(k)/2,up(k)/2,t+i*.075,.14,.004,.42)})},
   best:function(t){[0,2,4,7,9,10].forEach(function(k,i){osc('triangle',up(k),up(k),t+i*.07,.24,.004,.6)});osc('sine',80,40,t,.7,.004,.4)},
   boost:function(t,n){FX.snap(t);hit(220+n*30,.8,t+.05,3.2,.5,900+n*160,.02);osc('sawtooth',70+n*9,150+n*26,t+.05,.12,.02,.4);osc('triangle',up(n),up(n+2),t+.07,.26,.01,.36);osc('sine',110,46,t+.05,.8,.004,.22)},
   fall:function(t){osc('sine',900,220,t,.16,.02,.7)},land:function(t){hit(300,1.2,t,2,.09);osc('sine',110,55,t,.7,.002,.12)},
   stick:function(t,n){FX.snap(t);osc('triangle',up(n),up(n),t+.06,.28,.004,.3);osc('sine',150,64,t+.05,.7,.002,.14)},
   boing:function(t){osc('sine',150,310,t,.6,.004,.10);osc('sine',300,190,t+.09,.4,.01,.16);osc('sine',210,250,t+.2,.12,.01,.14)},
   slip:function(t){osc('sine',520,260,t,.26,.02,.18)},
   zoom:function(t){hit(300,.8,t,2.4,.8,2200,.1);[0,1,2,3,4,5,6,7].forEach(function(k){osc('triangle',up(k),up(k),t+k*.07,.16,.004,.3)});osc('sine',60,140,t,.5,.1,.7)},
   lit:function(t,n){osc('triangle',up(n+3),up(n+3),t,.12,.003,.09)}};
  return {boot:boot,rest:function(){if(A)try{A.suspend()}catch(e){}},play:function(n,v){if(!ok()||!A||A.state!=='running')return;FX[n](A.currentTime+.002,v||0)},FX:FX,ctx:function(){return A}}})();
 self.AU=AU;
 function buzz(p){try{if(navigator.vibrate)navigator.vibrate(p)}catch(e){}}

 /* ---------- 画面: 上の場面・黒い窓・カンペの紙・ヘルプ・マイク。場面を広くとり、紙には塊だけを出す ---------- */
 var CSS='#sceneView.sk2 .stage{flex:1 1 auto;min-height:0;overflow:hidden}#sceneView.sk2 #scene,#sceneView.sk2 #sceneA,#sceneView.sk2 #tip,#sceneView.sk2 #msg,#sceneView.sk2 .stage .setbtn{display:none!important}#sceneView.sk2 #panel{flex:none}'
  +'.k2cv{position:absolute;left:0;top:0;width:100%;height:100%;display:block;image-rendering:pixelated}'
  +'.k2w{position:absolute!important;left:14px;right:14px;bottom:14px;z-index:2;min-height:0!important;padding:13px 14px 10px!important;transition:opacity .15s;pointer-events:none}.k2w p{min-height:0!important;font-size:21px;white-space:nowrap;line-height:1.35!important;text-align:center}.k2w[hidden]{display:none}.k2w.top{bottom:auto;top:62px}'
  +'.k2p{flex:none;height:112px;box-sizing:border-box;position:relative;background:var(--paper);border:3px solid var(--brown);border-radius:10px;display:flex;flex-wrap:wrap;gap:2px 0;align-items:center;align-content:center;justify-content:center;padding:14px 8px 6px;touch-action:none;-webkit-user-select:none;user-select:none;overflow:hidden;font-weight:900;line-height:1.12}.k2p.tall{height:158px}.k2p .lab{position:absolute;top:4px;right:10px;font-size:11px;color:#8a7b55;font-weight:800;letter-spacing:.06em}'
  +'.k2c{display:inline-flex;gap:.26em;padding:.1em .24em;white-space:nowrap;border-radius:6px;color:#5f5a4a}.k2c b{font-weight:900;border-bottom:.1em solid transparent}.k2c b.g{color:#d9531e}.k2c b.on{color:#10131f;border-color:#ffb300}.k2c b.g.on{color:#c2410c}.k2c.ok{background:#ffd23e}.k2c.ok b{color:#10131f}.k2c.ok b.g{color:#c2410c}.k2c.sub{opacity:.62;font-size:.72em}.k2c.sub.ok{opacity:1}.k2p.nx .k2c:not(.ok) b:not(.on){animation:k2n .9s steps(2) infinite}@keyframes k2n{50%{color:#d9531e}}'
  +'@media (max-height:700px){.k2p{height:92px}.k2p.tall{height:128px}}@media (prefers-reduced-motion:reduce){.k2p.nx .k2c b{animation:none!important}}';
 var IM={};
 function img(n){var i=IM[n];if(!i){i=IM[n]=new Image();i.src=ARTBASE+n}return i}
 function rdy(i){return i.complete&&i.naturalWidth>0}
 function css(){if($('stk2css'))return;var s=el('style');s.id='stk2css';s.textContent=CSS;document.head.appendChild(s)}
 self.start=function(k,cb){
  if(R)self.stop();G.sid++;clearTimers();stopSay();try{Snd.go(G.snd=null)}catch(e){}resetOUT();css();G.clar=null;G.ack=null;
  var d={id:'stick2',bg:'nroom',who:'Lulu',sp:null,hero:'blue',lulu:'plain',nogold:1,ev:1,story:1,lines:[],inter:[],intro:''},pl={id:'stick2',name:'',v:[]};
  G.scene={id:'stick2',vid:'stick2',pl:pl,d:d,turns:[],words:[],pitch:1.35,from:null,anim:null,lastSp:null,tables:null};
  speaker=null;applyCtx({bg:d.bg,who:'Lulu',sp:null,hero:'blue',lulu:'plain',gold:0});cam=0;spX=360;spSay=false;luTalk=false;
  G.view='scene';G.ti=0;G.tries=0;$('mapView').hidden=true;$('sceneView').hidden=false;try{$('boothView').hidden=true}catch(e){}
  clearPanel();setMsgInstant('','');$('tapHint').textContent='';G.phase='inter';$('sceneView').classList.add('sk2');
  R={S:G.scene,sid:G.sid,cb:cb,k:k,M:load(),part:[],sh:0,hs:0,snd:now(),hum:0,cred:{},H:null,opens:0,talk:0,hinted:0,t0:now(),n:0};
  IMG.forEach(img);build();AU.boot();size();R.g=GAME[k]();R.g.init();paper();loop();tell(D.t[k+(fing()?'0f':'0')],3600,1);listen();return R};
 var IMG=['stick2-1229-items.png','nyc-liberty-pier.png','lon-park.png','pty-hotel-room.png','nyc-central-park.png','fra-iron-bridge.png','wide-king-walk-a.png','wide-king-walk-b.png','room-king-idle.png','room-lulu-idle.png'];
 function build(){
  clearPanel();var st=document.querySelector('#sceneView .stage');st.querySelectorAll('.k2cv,.k2w').forEach(function(e){e.remove()});
  R.cv=el('canvas','k2cv');st.insertBefore(R.cv,$('exitBtn'));R.w=el('div','win k2w');R.w.setAttribute('role','status');R.w.appendChild(el('span','who','Lulu'));R.wp=el('p');R.w.appendChild(R.wp);R.w.hidden=true;st.appendChild(R.w);
  var c=R.p=el('div','k2p'+(R.k==='b'?' tall':''));c.setAttribute('lang','en');panel.appendChild(c);
  var h=el('button','btn help','ヘルプ');h.type='button';h.addEventListener('click',help);panel.appendChild(h);
  var row=el('div','row microw mic211row');row.style.minHeight='0';row.style.display='flex';R.mic=el('button','btn','');R.mic.type='button';R.mic.setAttribute('aria-label','Speak');R.mic.style.display='none';row.appendChild(R.mic);panel.appendChild(row);
  R.mic.addEventListener('click',function(){if(!on()||fing())return;AU.boot();R.hum=now();if(!R.rec||now()-R.snd>6000){R.snd=now();micOff();again(60)}});   /* 押さなくても開いている。押すと、つなぎ直す */
  R.fing=fing();MICFAB.bind(R.fing?null:R.mic);
  c.addEventListener('pointerdown',function(e){if(!on())return;AU.boot();R.trace=1;try{c.setPointerCapture(e.pointerId)}catch(x){}trace(e)});c.addEventListener('pointermove',function(e){if(R&&R.trace)trace(e)});['pointerup','pointercancel'].forEach(function(n){c.addEventListener(n,function(){if(R)R.trace=0})})}
 /* 黒い窓: ルルの短い一言。しばらくすると消える */
 function tell(t,ms,top){R.wp.textContent=t;R.w.hidden=false;R.w.classList.toggle('top',!!top);for(var z=21;z>13;z--){R.wp.style.setProperty('font-size',z+'px','important');if(R.wp.scrollWidth<=R.wp.clientWidth)break}clearTimeout(R.tt);R.tt=setTimeout(gd2(function(){R.w.hidden=true}),ms||2200)}
 function hush(){clearTimeout(R.tt);R.w.hidden=true}
 /* カンペの紙: いま言う塊。オレンジ=のり */
 function paper(){var L=R.g.words();R.p.textContent='';R.p.appendChild(el('span','lab','カンペ'));R.W=L.map(function(q,i){var e=el('span','k2c'+(q.sub?' sub':'')),B=q.t.split(' ').map(function(w,j){var b=el('b',q.g&&q.g.indexOf(j)>=0?'g':'',w);b.__c=i;e.appendChild(b);return b});R.p.appendChild(e);return {q:q,e:e,B:B,ok:0}});fit()}
 function fit(){var s=R.k==='b'?34:46,W=R.p.clientWidth-18,H=R.p.clientHeight-22,i;if(W<50)return;for(;s>14;s--){R.p.style.fontSize=s+'px';var o=0,C=R.W;for(i=0;i<C.length;i++)if(C[i].e.offsetWidth>W)o=1;if(!o&&C.length){var a=C[0].e,b=C[C.length-1].e;if(b.offsetTop+b.offsetHeight-a.offsetTop<=H)break}}}
 function okc(i){var c=R.W[i];if(!c||c.ok)return;c.ok=1;c.e.classList.add('ok');c.B.forEach(function(b){b.classList.add('on')})}
 function wipe(){R.W.forEach(function(c){c.ok=0;c.e.classList.remove('ok');c.B.forEach(function(b){b.classList.remove('on')})})}
 function lights(T){   /* 言い終わる前から、聞こえた語が光る */
  R.W.forEach(function(c){if(c.ok)return;c.B.forEach(function(b){if(b.classList.contains('on'))return;var w=norm(b.textContent)[0];if(T.some(function(x){return x===w||(w==='for'&&FOR[x])||lev1(x,w)})){b.classList.add('on');AU.play('lit',R.lk=((R.lk|0)+1)%5)}})})}
 function trace(e){var o=document.elementFromPoint(e.clientX,e.clientY);if(!o||o.__c==null||!o.isConnected||!R.p.contains(o)||!fing()||R.talk)return;var c=R.W[o.__c];if(!c||c.ok||!R.g.can(o.__c))return;if(!o.classList.contains('on')){o.classList.add('on');AU.play('lit',R.lk=((R.lk|0)+1)%5);R.snd=R.hum=now()}
  var i=c.B.indexOf(o);if(i>1&&c.B[i-2].classList.contains('on'))c.B[i-1].classList.add('on');   /* 速くなぞって1語とばしても、つながる */
  if(c.B.every(function(b){return b.classList.contains('on')})){R.hinted=0;R.g.said(o.__c)}}
 /* ルルが言う(ヘルプ・25秒の静けさ)。その間だけマイクを閉じ、言い終わったらすぐ開く */
 function model(){if(!on()||R.talk)return;var t=R.g.model(),s=R,d=0;if(!t)return;R.talk=1;micOff();tell(t,Math.max(2400,t.length*110));function f(){if(d)return;d=1;if(R!==s||!on())return;R.talk=0;R.snd=now();again(60)}sayLulu(t,.95,1.35,gd(f));later(1500+t.length*120,f)}
 function help(){if(!on())return;AU.boot();R.helped=(R.helped|0)+1;model()}

 /* ---------- 絵の道具(平らな色の四角だけ) ---------- */
 var c,W,H;
 function px(x,y,w,h,f){c.fillStyle=f;c.fillRect(Math.round(x),Math.round(y),Math.ceil(w),Math.ceil(h))}
 function txt(s,x,y,z,f,k,al){c.font='900 '+z+'px "M PLUS Rounded 1c",system-ui,sans-serif';c.textAlign=al||'center';c.textBaseline='middle';if(k){c.lineJoin='round';c.lineWidth=Math.max(4,z*.24);c.strokeStyle=k;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}
 var TINT={};
 function strip(col){var i=img(IMG[0]);if(!rdy(i))return null;if(!col)return i;if(!TINT[col]){var q=TINT[col]=document.createElement('canvas');q.width=i.naturalWidth;q.height=32;var x=q.getContext('2d');x.drawImage(i,0,0);x.globalCompositeOperation='source-in';x.fillStyle=col;x.fillRect(0,0,q.width,32)}return TINT[col]}
 function pic(k,x,y,z,o){o=o||{};var s=strip(o.col),i=D.pics.indexOf(k);if(!s||i<0)return;c.save();c.translate(Math.round(x),Math.round(y));if(o.r)c.rotate(o.r);if(o.sx||o.sy)c.scale(o.sx||1,o.sy||1);if(o.a!=null)c.globalAlpha=o.a;if(o.line){var l=strip(o.line),w=Math.max(2,z/22);[[w,0],[-w,0],[0,w],[0,-w]].forEach(function(q){c.drawImage(l,i*32,0,32,32,-z/2+q[0],-z/2+q[1],z,z)})}c.drawImage(s,i*32,0,32,32,-z/2,-z/2,z,z);if(o.gold){c.globalAlpha=.45;c.drawImage(strip('#ffcf1a'),i*32,0,32,32,-z/2,-z/2,z,z)}c.restore()}
 function spr(n,x,y,h,o){o=o||{};var i=img(n);if(!rdy(i))return;var w=i.naturalWidth*h/i.naturalHeight;c.save();c.translate(Math.round(x),Math.round(y));if(o.r)c.rotate(o.r);c.scale((o.f?-1:1)*(o.sx||1),o.sy||1);c.drawImage(i,-w/2,-h,w,h);c.restore()}   /* 足もとの真ん中が (x,y) */
 var MAG=['..KKKKKKKK..','.KccccccccK.','KccccccccccK','KcchccccccK.','KcccKKKKcccK','KccK....KccK','KccK....KccK','KwwK....KwwK','KwwK....KwwK','KKKK....KKKK'];
 function mag(x,y,q,col,sh){for(var i=0;i<MAG.length;i++)for(var j=0;j<12;j++){var r=MAG[i].charAt(j);if(r==='.')continue;if(i===3&&j===11)r='K';px(x+(j-6)*q+(sh||0),y+i*q,q,q,r==='K'?'#10131f':r==='w'?'#f4f1e8':r==='h'?'#fff':col)}}   /* 足が下向きのU字。上のまん中が (x,y) */
 function part(x,y,n,col,v,g){for(var i=0;i<n;i++)R.part.push({x:x,y:y,vx:rnd(-1,1)*(v||200),vy:rnd(-1.3,.3)*(v||200),l:rnd(.3,.7),c:col[i%col.length],g:g==null?520:g,z:rnd(4,8)})}
 function shake(n){R.sh=Math.max(R.sh,n)}
 function hum(t){return Math.max(0,1-(t-R.hum)/420)}

 function loop(){var me=R,lt=now(),ps=0;(function fr(){if(R!==me)return;if(!on()){end();return}var t=now(),dt=Math.min(.034,(t-lt)/1000);lt=t;
   if(t-ps>250){ps=t;var sv=$('setView'),op=!!(sv&&!sv.hidden&&sv.offsetParent!==null)||document.hidden;if(op&&!me.hold){me.hold=1;micOff();if(document.hidden)AU.rest()}else if(!op&&me.hold){me.hold=0;AU.boot();if(fing()!==me.fing){me.fing=fing();MICFAB.bind(me.fing?null:me.mic)}me.snd=t;listen()}
    if(!me.hold&&!me.rec&&!me.talk&&!me.rt0&&!fing()&&!document.hidden)listen0(t);else me.lost=0;
    me.p.classList.toggle('nx',t-me.snd>6000);
    if(!me.hold&&!me.talk&&!me.hinted&&t-me.snd>LONG){me.hinted=1;model()}}   /* 25秒ずっと静かな時だけ、1回。声が入るまで、もう言わない */
   if(me.hs>0){me.hs-=dt;dt*=.08}
   var b=me.cv.parentNode,w=b.clientWidth,h=b.clientHeight,dp=Math.min(2,window.devicePixelRatio||1);if(w&&h){if(me.cv.width!==Math.round(w*dp)||me.cv.height!==Math.round(h*dp)){me.cv.width=Math.round(w*dp);me.cv.height=Math.round(h*dp)}W=w;H=h;c=me.cv.getContext('2d');c.setTransform(dp,0,0,dp,0,0);c.imageSmoothingEnabled=false;
    me.sh*=Math.pow(.002,dt);c.save();if(me.sh>.4)c.translate(Math.round(rnd(-me.sh,me.sh)),Math.round(rnd(-me.sh,me.sh)));me.g.frame(t,dt);
    for(var i=me.part.length-1;i>=0;i--){var a=me.part[i];a.l-=dt;if(a.l<=0){me.part.splice(i,1);continue}a.vy+=a.g*dt;a.x+=a.vx*dt;a.y+=a.vy*dt;px(a.x,a.y,a.z,a.z,a.c)}c.restore()}
   requestAnimationFrame(fr)})()}
 function size(){var b=R.cv.parentNode;W=b.clientWidth||390;H=b.clientHeight||460}
 function listen0(t){if(!R.lost)R.lost=t;else if(t-R.lost>2500){R.lost=0;listen()}}   /* 見張り: 何かの拍子に閉じたままなら、開き直す */

 var GAME={};
 /* ==================== a 引きあげる ==================== */
 GAME.a=function(){
  var g={},SEA=['#3e95d5','#2f7fc4','#2468ad','#1b5494','#15437c','#103465','#0c2750'],th=null,pile=[],last=[],bag=[],mg={y:-40,ty:0,x:0},kp=0,bits=[],mode='',mt=0,caught=0,bub=[],big={t:now()+9000,x:-1},ropeK=0,trail=0;
  g.S=function(){return {mode:mode,k:th&&th.k,got:th&&th.got,need:th&&th.need,cm:th&&th.cm,caught:caught,pile:pile.length,giant:th&&th.giant,gold:th&&th.gold}};
  function sea(){return Math.round(H*.36)}
  function deep(){return H-(H<400?56:74)}
  function next(){var k,L=D.first;if(caught<3&&R.M.an===caught)k=L[caught];else{if(!bag.length){bag=shuffle(L.slice());if(caught===3)bag=bag.filter(function(q){return last.indexOf(q)<0});if(bag[0]===last[last.length-1])bag.push(bag.shift())}k=bag.shift()}last.push(k);   /* 7つを、混ぜた袋から順に出す(かたよらない) */
   var giant=R.M.an+caught>=2&&Math.random()<.17,gold=caught>0&&Math.random()<.14,f=giant?rnd(4,9):Math.exp(rnd(-.45,.75));
   th={k:k,cm:Math.max(3,Math.round(D.A[k].cm*f)),giant:giant,gold:gold,z:Math.min(giant?150:lim(58+f*24,64,104),H*.3),need:giant?6:caught?3+Math.floor(Math.random()*2):3,got:0,x:rnd(-1,1)*20,vy:0,w:0,on:0,ph:rnd(0,6)};
   th.y=H+90;mode='drop';mt=now();bits=[];if(R.W)paper();if(R.H&&R.H.S.length){R.cut=R.H.S[R.H.S.length-1].i+1;R.cred.f=0}eat(R.H,k,D.A[k].h);eat(R.H,'t',g.th());R.p.classList.remove('nx')}
  g.th=function(){return norm(D.A[th.k].tail).slice(-1).concat(norm(D.A[th.k].tail).slice(-1).map(function(w){return w.replace(/s$/,'')}))};
  g.init=function(){next()};
  g.words=function(){var L=[{t:'go for a '+th.k,g:[1,2]}];if(caught>=2||R.M.an>=2)L.push({t:D.A[th.k].tail,g:tg(D.A[th.k].tail),sub:1});return L};
  g.model=function(){return 'go for a '+th.k};
  g.can=function(i){return mode==='up'||mode==='drop'};
  g.said=function(i){okc(i);pull(i?.8:1,i);later(260,wipe)};
  g.hear=function(X){if(mode==='show'){eat(X,th.k,D.A[th.k].h);eat(X,'t',g.th());return}
   var h=D.A[th.k].h,n=fresh(X,th.k,h);lights(tail(X,h));
   if(n){var ok=glued(X,h,FOR);okc(0);while(n--)pull(ok?1:.4,0,!ok);later(260,wipe)}
   if(R.W.length>1){n=fresh(X,'t',g.th());if(n){okc(1);pull(.8,1);later(300,wipe)}}
   /* 物の名前が別の語に聞こえた時も、for a まで言えていれば引ける */
   if(!R.cred.f)R.cred.f=0;var F=X.S.filter(function(s){return s.i>=R.cut&&s.fin&&!s.A.some(function(q){return at(q,h).length})&&s.A.some(function(q){var i=q.indexOf('for');return i>=0&&q.slice(i+1).some(function(w){return !DET[w]})})}).length;if(F>R.cred.f){R.cred.f=F;okc(0);pull(1);later(260,wipe)}};
  function pull(p,tailed,weak){if(mode==='show')return;if(mode==='drop'){mode='up';th.on=1}hush();R.n++;th.on=1;var a=th.got;th.got=Math.min(th.need,th.got+p);kp=1;ropeK=1;mt=now();
   if(weak){AU.play('weak');buzz(8);th.w=1;return}
   var n=Math.round(th.got/th.need*7);AU.play('pull',n);buzz(tailed?[14,30,22]:18);shake(tailed?9:6);R.hs=.045;part(W*.5+th.x,mg.y+60,10,['#fff','#ffb300','#e8590c'],190,200);
   for(var i=0;i<(tailed?4:2);i++)bits.push({s:Math.random()<.5?-1:1,t:now()+i*90,a:rnd(0,2*PI),k:Math.floor(rnd(0,4)),on:0})}
  function land(){mode='show';mt=now();caught++;R.M.an++;var b=R.M.a[th.k]|0;th.best=b>0&&th.cm>b;if(th.cm>b)R.M.a[th.k]=th.cm;store();AU.play('splash');later(170,function(){AU.play(th.best||th.gold||th.giant?'best':'show',Math.min(4,bits.length>>1))});buzz([20,40,30]);shake(10);part(W*.5,sea(),34,['#fff','#bfe6ff','#7cc4f0'],420,900);
   tell((th.gold?'金色！ ':'')+fmt(th.cm)+(th.best?'！ いちばん大きい！':th.giant?'！？ でっかい！':'！'),2000,1);
   later(th.giant||th.best||th.gold?2100:1500,function(){pile.push({k:th.k,gold:th.gold,z:lim(th.z*.42,26,60)});if(pile.length>7)pile.shift();AU.play('land');next()})}
  function fmt(v){return v>=100?(Math.round(v/10)/10)+'m':v+'cm'}
  var BC=[['#ffd23e','#c98a00'],['#d7dde8','#7a859b'],['#ff8f5a','#b4461a'],['#8fe0c8','#2f8f82']];
  function bit(b,x,y){var q=BC[b.k];px(x-6,y-6,12,12,'#10131f');px(x-4,y-4,8,8,q[0]);px(x-4,y+1,8,3,q[1])}
  g.frame=function(t,dt){var sy=sea(),mx=W*.5,h=hum(t),i,bg=img('nyc-liberty-pier.png'),z,o;
   /* 空と岸 */
   px(0,0,W,sy,'#a5d1f7');if(rdy(bg)){z=Math.max(W*1.25,sy*2.3);o=z*960/1536;c.drawImage(bg,0,0,1536,556,-(z-W)*.62,sy-o*556/960,z,o*556/960)}
   for(i=0;i<SEA.length;i++)px(0,sy+(H-sy)*i/SEA.length,W,(H-sy)/SEA.length+1,SEA[i]);
   for(i=0;i<9;i++){var wx=((i*61+t/40)%(W+60))-30;px(wx,sy+3+(i%3)*4,26,3,i%2?'#bfe6ff':'#7cc4f0')}
   for(i=0;i<6;i++){var ry=sy+40+i*((H-sy)/6.4);px((i*97+Math.sin(t/1700+i)*16)%W,ry,34,3,SEA[Math.max(0,Math.min(6,i))])}
   px(0,H-22,W,22,'#2b2238');px(0,H-22,W,4,'#4a3a57');for(i=0;i<7;i++)px(i*W/7+10,H-26-(i%3)*3,14+(i%2)*10,8+(i%3)*3,'#3a2f4a');
   /* 大きな影が、ときどき奥を通る */
   if(big.x<-.5&&t>big.t){big.x=0;big.k=D.first[Math.floor(Math.random()*7)]}if(big.x>=0){big.x+=dt*.13;pic(big.k,-110+(W+220)*big.x,H-96+Math.sin(t/600)*8,190,{col:'#0a1f42',a:.55});if(big.x>1){big.x=-1;big.t=t+rnd(14000,26000)}}
   if(Math.random()<dt*2.2)bub.push({x:rnd(10,W-10),y:H-24,s:rnd(3,7)});for(i=bub.length-1;i>=0;i--){o=bub[i];o.y-=dt*50;o.x+=Math.sin(t/300+i)*.4;if(o.y<sy+6){bub.splice(i,1);continue}px(o.x,o.y,o.s,o.s,'#7cc4f0')}
   /* 桟橋とキング。言うたびに、うしろへそって引く */
   kp*=Math.pow(.01,dt);var kx=W*.16,ky=sy-6;px(0,ky,W*.33,10,'#8a5a32');px(0,ky,W*.33,3,'#b98050');for(i=0;i<4;i++)px(i*W*.1+6,ky+10,8,H-ky,'#5e3c22');
   var pl=0;pile.forEach(function(q,j){var row=j%3,lv=Math.floor(j/3);pic(q.k,20+row*24,ky-q.z*.42-lv*24,q.z,{gold:q.gold})});
   spr('wide-king-walk-a.png',kx+26-kp*12,ky+1,84,{f:1,r:-kp*.26-(h&&mode==='up'?.04*Math.sin(t/28)*h:0),sy:1-kp*.08});
   px(W*.30,ky-66,8,66,'#5e3c22');px(W*.30,ky-70,mx-W*.30+5,8,'#8a5a32');px(W*.30,ky-70,mx-W*.30+5,3,'#b98050');px(mx-6,ky-74,13,13,'#10131f');px(mx-3,ky-71,7,7,'#d7dde8');
   /* 磁石と物。つながっていれば一緒に上がる */
   var top=mode==='show'?sy-10:0;if(th.on){var u=th.got/th.need,y1=sy+8+th.z*.1,y0=deep();mg.ty=y0+(y1-y0)*u-th.z*.5-62;if(mode==='show')mg.ty=sy-40}
   else mg.ty=deep()-th.z*.62-66;
   var v=(mg.ty-mg.y);mg.v=(mg.v||0)+v*150*dt;mg.v*=Math.pow(.0009,dt);mg.y+=mg.v*dt;if(mode==='drop'&&!th.on&&t-mt<700)mg.y=Math.min(mg.y,mg.ty);
   var sx=mx+Math.sin(t/700)*4+(mode==='up'?Math.sin(t/110)*1.6:0),tr=h*3*Math.sin(t/16);ropeK*=Math.pow(.02,dt);
   var my=mg.y;px(sx-2+tr*.3,ky-62,4,Math.max(0,my-ky+64),ropeK>.3?'#fff':'#e9dcc0');
   if(th.on){th.y=my+60+th.z*.5-4;th.x*=Math.pow(.02,dt)}else{var ry2=deep()-th.z*.12;th.y+=(ry2-th.y)*Math.min(1,dt*3.4)}
   var tx=sx+th.x+(th.on?Math.sin(t/170+th.ph)*2:Math.sin(t/800+th.ph)*7)+(th.w>.05?Math.sin(t/24)*5*th.w:0),ty=th.y+(th.on?Math.max(0,Math.sin(t/430+th.ph))*3:Math.sin(t/620)*5);th.w*=Math.pow(.06,dt);
   if(mode!=='show'){
    pic(th.k,tx,ty,th.z,{col:'#061633',line:th.gold?'#ffcf1a':'#5fb4e8',r:Math.sin(t/900+th.ph)*.09,a:1});txt('?',tx,ty+2,th.z*.42,th.gold?'#ffcf1a':'#bfe6ff');
    bits.forEach(function(b){var a=Math.min(1,(t-b.t)/210);if(a<0)return;var bx=tx+Math.cos(b.a)*th.z*.46,by=ty+Math.sin(b.a)*th.z*.42;if(a>=1&&!b.on){b.on=1;AU.play('bit',Math.min(6,bits.length));}bit(b,b.s<0?bx*a:W+(bx-W)*a,by-(1-a)*40)});
    if(!th.on&&t-mt>500){var gp=(t/140)%3|0;for(i=0;i<3;i++)if(i===gp)px(sx-9,my+68+i*8,18,4,'#ffb300')}   /* 引き合う線 */
    mag(sx,my,6,'#e8590c',tr);txt('for a',sx+tr,my+17,17,'#fff');
    txt(th.k,tx,Math.min(H-15,ty+th.z*.5+11),20,'#fff','#0c2750');
    if(th.got>=th.need-.01&&mg.y<=mg.ty+26)land()}
   else{var e=(t-mt)/1000,q=Math.min(1,e/.28),ez=1-(1-q)*(1-q),cx=mx,cy=sy+(H*.53-sy)*ez-Math.sin(q*PI)*90,zz=th.z+(Math.min(W*.5,th.giant?230:150)-th.z)*ez,out=th.giant||th.best||th.gold?2.1:1.5;
    if(e>.2){var n=th.gold||th.best||th.giant?16:10;for(i=0;i<n;i++){var a2=i*2*PI/n+t/2600;c.save();c.translate(cx,cy);c.rotate(a2);px(zz*.62,-5,60+20*Math.sin(t/120+i),10,th.gold?'#ffcf1a':i%2?'#fff':'#ffd23e');c.restore()}}
    if(e>out-.24){var f=(e-(out-.24))/.24;cx=cx+(30-cx)*f;cy=cy+(ky-30-cy)*f;zz=zz*(1-.72*f)}
    pic(th.k,cx,cy,zz,{line:'#10131f',gold:th.gold,r:q<1?q*2*PI:Math.sin(t/140)*.06});mag(mx,sy-96,4,'#e8590c');
    if(e>.3&&e<out-.3)txt('go for a '+th.k,mx,Math.min(H-24,cy+zz*.5+26),25,'#fff','#10131f')}
  };return g};
 function tg(t){var o=[],W=t.split(' ');if(/^(in|on|at|for|with|by|to|from|near|since)$/.test(W[0]))o.push(0);return o}

 /* ==================== b 打ちあげる ==================== */
 GAME.b=function(){
  var g={},S=null,ix=0,n=2,i0=0,mode='wait',p=1,tp=1,v=0,Q=[],qt=0,car=[],ch=0,la=0,mt=0,peak=0,dust=0,near=null,wob=0,flew=0,kick=0,full=0,hs=0,bestAt=0;
  var SKY=[[1.9,'#97cbf5'],[2.4,'#7db9ef'],[2.9,'#62a6e8'],[3.4,'#4a92dd'],[3.9,'#3a7ccb'],[4.4,'#2d66b3'],[4.8,'#235099'],[5.2,'#1a3c7e'],[5.6,'#132c62'],[6.0,'#0e1f49'],[6.6,'#0a1535'],[99,'#070d24']],U=440;
  g.S=function(){return {mode:mode,p:p,tp:tp,i:i0,n:n,s:S&&S.k,car:car.length,best:R.M.b,ch:ch,full:full}};
  function pick(){var s=R.M.s,L=D.B.filter(function(q){return !(s[q.k]>=99)});S=L[0]||D.B[Math.floor(Math.random()*D.B.length)];n=lim(s[S.k]|0||S.first,S.first,S.c.length);full=0}
  g.init=function(){pick();reset()};
  function reset(){if(R.W)hush();mode='wait';p=tp=1;v=0;Q=[];car=[];i0=0;ch=0;la=0;if(R.W){paper()}if(R.H)S.c.forEach(function(q,i){R.cred[S.k+i]=cnt(R.H,q.h)});R.snd=Math.max(R.snd,now()-3000)}
  g.words=function(){return S.c.slice(0,n).map(function(q){return {t:q.t,g:tg(q.t)}})};
  g.model=function(){return S.c.slice(i0>=n?0:i0,n).map(function(q){return q.t}).join(' ')};
  g.can=function(i){return (mode==='wait'||mode==='up')&&i===i0+Q.length};
  g.said=function(i){fire(i,1)};
  function fire(i,own){var t=now();ch=la&&t-la<1700?ch+1:0;la=t;Q.push([i,own,ch]);okc(i)}
  g.hear=function(X){if(mode==='peak'||mode==='fall')return;var j,k,a,H2=[];
   for(j=i0+Q.length;j<n;j++){if(!fresh(X,S.k+j,S.c[j].h))continue;
    for(a=i0+Q.length;a<j;a++){R.cred[S.k+a]=cnt(X,S.c[a].h)+1;fire(a,0)}   /* 間の塊が聞き取れていなくても、先の塊が聞こえたら、つながったことにする */
    fire(j,1)}
   lights(tail(X,i0+Q.length?S.c[i0+Q.length-1].h:null).filter(function(w){var q=S.c[i0+Q.length];return q&&norm(q.t).indexOf(w)>=0}))};
  function go(q,t){if(mode==='wait'){mode='up';hush();R.n++}var i=q[0];i0=i+1;car.push({t:S.c[i].t,at:t});var last=i===n-1,gain=.92*(q[1]?1:.72)*(1+.11*Math.min(6,q[2]))*rnd(.93,1.07);if(last)gain*=1.12;tp+=gain;v+=1.2;kick=1;AU.play('boost',Math.min(8,i+(q[2]>2?2:0)));buzz(last?[20,20,40]:16);shake(6+i);R.hs=.03;
   var y=ry();part(W*.5,y,14,['#ffd23e','#ff8f1a','#fff'],260,200)}
  function ry(){return H-64-Math.min(H*.16,al()*.5)}   /* ロケットのいちばん下の、画面の高さ */
  function al(){return (p-1)*U}
  function camY(){return al()-(H-64-ry())}
  function scY(q){return H-64-((q-1)*U-camY())}
  function fmt(q){var m=Math.pow(10,q);if(q<=1.02)return '0m';if(m<1000)return Math.round(m)+'m';if(m<1e4)return (m/1000).toFixed(1)+'km';if(m<1e7)return Math.round(m/1000).toLocaleString('en-US')+'km';if(m<1e11)return Math.round(m/1e7).toLocaleString('en-US')+'万km';return Math.round(m/1e11).toLocaleString('en-US')+'億km'}
  self.fmt=fmt;
  function top(){mode='peak';mt=now();peak=p;var b=R.M.b,rec=p>b+.005,nx=D.mark.filter(function(q){return q[0]>p})[0],ps=D.mark.filter(function(q){return q[0]<=p}).pop();
   R.M.s[S.k]=Math.max(R.M.s[S.k]|0,Math.min(S.c.length,n+1));if(rec)R.M.b=p;store();bestAt=rec?now():0;AU.play(rec&&b?'best':'show',n-2);buzz(rec?[20,30,20,30,50]:20);
   if(rec)part(W*.5,H*.3,30,['#ffd23e','#fff','#ff8f1a','#8fe0c8'],360,420);
   var d=nx?Math.pow(10,nx[0])-Math.pow(10,p):0;tell(nx&&nx[0]-p<1.25?'「'+nx[1]+'」まで あと '+fmt(Math.log10(d))+'！':rec&&b?'いちばん高い！':ps?'「'+ps[1]+'」を こえた！':fmt(p)+'！',2600);
   later(1500,function(){mode='fall';mt=now();AU.play('fall');later(760,function(){AU.play('land');shake(5);part(W*.5,H-64,14,['#fff','#c9d8a0'],180,500);
     if(n>=S.c.length){full++;if(full>=2){R.M.s[S.k]=99;store();pick()}}else n++;reset()})})}
  g.frame=function(t,dt){var h=hum(t),i,y,q;
   if(Q.length&&t-qt>250){qt=t;go(Q.shift(),t)}
   if(mode==='up'){v+=((tp-p)*9-v*3.2)*dt;p=Math.min(tp+.03,p+Math.max(0,v)*dt);if(i0>=n&&!Q.length&&tp-p<.05&&t-la>500)top()}
   else if(mode==='fall'){var u=Math.min(1,(t-mt)/740);p=1+(peak-1)*Math.pow(1-u,2)}
   var cy=camY(),step=22;for(y=0;y<H;y+=step){var ph=1+(cy+(H-64-y))/U;for(i=0;i<SKY.length;i++)if(ph<SKY[i][0])break;px(0,y,W,step+1,SKY[Math.min(i,SKY.length-1)][1])}
   for(i=0;i<70;i++){var sp=5+((i*37)%100)/100*14,yy=scY(1+((sp-1)*1));if(p>4.6){yy=((i*83%H)+cy*.35)%H;var hp=1+(cy+(H-64-yy))/U;if(hp>5.0){var k=(i%4===0)?4:2;px(i*149%W,yy,k,k,i%7?'#fff':'#ffe08a')}}}
   for(i=0;i<12;i++){var cp=2.05+i*.17;yy=scY(cp);if(yy>-60&&yy<H+60)pic('sky',((i*173)%(W+80))-40+Math.sin(t/3000+i)*12,yy,i%3?64:104,{a:1})}
   yy=scY(1);if(yy<H+W){var bg=img('lon-park.png'),z=Math.max(W*1.5,620),o=z*960/1536;if(rdy(bg))c.drawImage(bg,-(z-W)*.12,yy-o*.86,z,o);px(0,yy+o*.14-1,W,H,'#377f3b')}
   /* 目じるし(次の1つだけ、名前つき) */
   var nxt=D.mark.filter(function(m){return m[0]>p-.05})[0];D.mark.forEach(function(m,j){var y2=scY(m[0]);if(y2<-140||y2>H+120)return;var z2=m[0]>7?150:64;pic(m[2],j%2?W*.80:W*.19,y2+(m[0]>7?0:Math.sin(t/500+j)*5),z2,{line:'#10131f'});if(m===nxt)txt(m[1],j%2?W*.80:W*.19,y2+z2*.5+12,15,'#fff','#10131f')});
   if(R.M.b>1){y=scY(R.M.b);if(y>-20&&y<H+20){for(i=0;i<W;i+=22)px(i,y,12,3,'#ffd23e');px(W-34,y-28,3,30,'#10131f');px(W-31,y-28,24,15,'#e8452c');txt('さいこう',W-60,y-13,13,'#ffd23e','#10131f')}}
   if(mode==='up'&&v>.25)for(i=0;i<8;i++){px((i*97+13)%W,((i*131+t*(.5+v))%(H+80))-60,3,26+v*24,'#fff')}
   /* ロケット: キング + くっついた塊 */
   var L=car.length,ch0=lim((H-250)/6,20,30),kh=lim(H*.27,78,124),b=ry(),x=W*.5+(mode==='up'?Math.sin(t/60)*1.5*v:Math.sin(t/900)*2)+h*3*Math.sin(t/15);kick*=Math.pow(.004,dt);
   if(mode==='fall')b-=10;
   if((mode==='up'||mode==='peak')&&L){var fl=(mode==='up'?16+v*26+kick*40:9)*(.75+.25*Math.sin(t/22));px(x-15,b,30,fl*.7,'#ff8f1a');px(x-9,b,18,fl,'#ffd23e');px(x-4,b,8,fl*.6,'#fff');if(v>.4&&Math.random()<dt*50)R.part.push({x:x+rnd(-10,10),y:b+fl,vx:rnd(-50,50),vy:rnd(120,260),l:.35,c:['#ffd23e','#ff8f1a','#d7dde8'][Math.floor(rnd(0,3))],g:0,z:7})}
   y=b;for(i=L-1;i>=0;i--){q=car[i];var a=Math.min(1,(t-q.at)/110),sq=a>=1?Math.max(0,1-(t-q.at-110)/160):0,z3=Math.round(ch0*.62);c.font='900 '+z3+'px "M PLUS Rounded 1c",system-ui,sans-serif';var w=c.measureText(q.t).width+26,yy2=y-ch0+(1-a)*70,ww=w*(1+sq*.14),hh=ch0*(1-sq*.12);
     px(x-ww/2,yy2,ww,hh,'#10131f');px(x-ww/2+3,yy2+3,ww-6,hh-6,sq>0?'#ffd23e':'#fffdf4');px(x-ww/2+3,yy2+3,7,hh-6,'#e8590c');px(x+ww/2-10,yy2+3,7,hh-6,'#e8590c');txt(q.t,x,yy2+hh/2+1,z3,'#10131f');y-=ch0-2}
   if(mode==='fall'){px(x-34,y-kh-34,68,18,'#e8452c');px(x-44,y-kh-22,88,10,'#e8452c');px(x-14,y-kh-34,28,22,'#fff');px(x-42,y-kh-12,3,26,'#10131f');px(x+39,y-kh-12,3,26,'#10131f')}
   spr('room-king-idle.png',x,y+2,kh,{sy:1-kick*.12,sx:1+kick*.1});
   if(mode==='wait'){mag(x,y-2-4*0,0.01,'#e8590c');txt('▼',x,b+10+Math.sin(t/200)*3,14,'#e8590c','#fff')}
   if(mode!=='wait'){txt(fmt(p),W*.5,34,30,bestAt&&t-bestAt<2500&&Math.sin(t/60)>0?'#ffd23e':'#fff','#10131f')}
  };return g};

 /* ==================== c ころがす ==================== */
 GAME.c=function(){
  var g={},IN={'in':1,inn:1,and:1,an:1,'end':1,'into':1,inside:1},st=0,it=0,step=0,used={},ball={r:28,a:0,vr:0,sq:0},on2=[],fl=[],sc=0,sp=0,mode='roll',mt=0,obj=null,size=0,own=0,stars=0,N=0,kp=0,wd=null,bn=null;
  g.S=function(){return {mode:mode,st:st,it:it,step:step,n:N,own:own,size:size,k:obj&&obj.k,ready:!!(obj&&obj.x<=tx()+2),fly:fl.length,on:on2.length,stars:stars}};
  function gy(){return H-46}
  function bx(){return W*.41}
  function tx(){return W*.79}
  function need(){return D.C[st].need}
  function rt(){return r00()+Math.min(1,step/need())*lim(H*.15,34,70)}
  function r00(){return lim(H*.085,28,40)}
  function sz(){var u=Math.min(1,step/need()),a=Math.log(D.size[st]),b=Math.log(D.size[st+1]);return Math.exp(a+(b-a)*u)}
  function fmt(m){return m<1?Math.round(m*100)+'cm':m<1000?(m<10?m.toFixed(1):Math.round(m))+'m':m<1e7?Math.round(m/1000).toLocaleString('en-US')+'km':(Math.round(m/1e6)*1000).toLocaleString('en-US')+'km'}
  function nextObj(){var L=D.C[st].it,q;for(;;){q=L[it%L.length];if(!used[q[1]]||it>=L.length)break;it++}if(used[q[1]]){used[q[1]]=0;eat(R.H,'c'+q[1],D.dic[q[1]])}   /* 自分の言葉で先に使って、物が足りなくなった時: もう一度出す。前に言った分では、くっつかない */
   obj={t:q[0],k:q[1],x:W+70,at:now()};it++;paper0();}
  function paper0(){if(R.W)paper()}
  g.init=function(){st=0;it=0;step=0;used={};on2=[];N=0;own=0;size=D.size[0];nextObj()};
  g.words=function(){return [{t:obj.t,g:[0]}]};
  g.model=function(){return obj.t};
  g.can=function(){return mode==='roll'&&!!obj};
  g.said=function(){okc(0);catchIt(obj.k,null,false)};
  function key(w){for(var k in D.dic)if(D.dic[k].indexOf(w)>=0)return k;return ''}
  /* 聞こえた文から「in + 物」を全部さがす → [{w:語, k:絵のキー or '', g:のりがあるか}] */
  g.find=function(X){var o=[],s2=D.stop;X.S.forEach(function(s){if(s.i<R.cut)return;s.A.forEach(function(A,ai){for(var i=0;i<A.length;i++){
     var w=A[i],k=obj&&(D.dic[obj.k].indexOf(w)>=0||(D.near[obj.k]||[]).indexOf(w)>=0)?obj.k:key(w);
     if(k){var b=i-1;while(b>=0&&(DET[A[b]]||(b>0&&!IN[A[b]]&&i-b<3&&s2.indexOf(A[b])<0)))b--;var gl=b>=0&&(A[b]==='in'||A[b]==='inside'||A[b]==='into'||(obj&&k===obj.k&&IN[A[b]]));o.push({w:w,k:k,g:gl,fin:s.fin});continue}
     if(ai===0&&A[i]==='in'&&s.fin){var j=i+1;while(j<A.length&&DET[A[j]])j++;var L=[];while(j<A.length&&L.length<2&&s2.indexOf(A[j])<0&&!DET[A[j]]&&!key(A[j])){L.push(A[j]);j++}if(L.length&&!(j<A.length&&key(A[j]))){var z=L.join(' ');o.push({w:z,k:'',g:true,no:D.no.indexOf(L[0])>=0,fin:true})}}
     else if(A[i]==='in'&&A[i+1]&&D.no.indexOf(A[i+1])>=0)o.push({w:A[i+1],k:'',g:true,no:true,fin:s.fin})}})});return o};
  g.hear=function(X){lights(tail(X,null));if(mode!=='roll')return;var F=g.find(X),me=obj;
   F.forEach(function(f){if(mode!=='roll')return;var id=f.k||f.w,mine=me&&f.k===me.k&&obj===me&&cnt(X,D.dic[me.k].concat(D.near[me.k]||[]))>(R.cred['c'+me.k]|0);if(used[id]||me&&f.k===me.k&&!mine)return;
    if(f.no){if(!f.fin||used['!'+f.w])return;used['!'+f.w]=1;bounce(f.w);return}
    if(!f.g){if(mine&&f.fin&&!me.slid&&me.x<=tx()+40){me.slid=now();AU.play('slip')}return}
    if(mine)okc(0);catchIt(f.k,f.k?null:f.w,!mine)})};
  function bounce(w){hush();AU.play('boing');buzz([8,24,8]);bn={w:w,at:now(),x:bx()+ball.r+30,y:gy()-ball.r};ball.sq=-.2;later(320,wipe)}
  function catchIt(k,w,mineOwn){if(mode!=='roll')return;hush();R.n++;used[k||w]=1;var o;if(!mineOwn&&obj){o={k:k,x:obj.x,y:obj.y||gy()-40};obj=null}else o={k:k,w:w,x:W+30,y:rnd(H*.2,H*.5)};o.own=mineOwn;o.at=now();o.x0=o.x;o.y0=o.y;fl.push(o);if(mineOwn){own++;later(320,wipe);tell('きみの ことば！',1300,1)}}
  function join(o){var a=rnd(0,2*PI),t=now();N++;step+=o.own?2:1;on2.push({k:o.k,w:o.w,a:a-ball.a,d:.86,z:lim(ball.r*1.05,36,80),at:t});if(on2.length>46)on2.shift();AU.play('stick',Math.min(9,step+st));buzz(o.own?[16,24,30]:16);shake(o.own?11:6);R.hs=.05;ball.sq=.22;part(bx()+Math.cos(a)*ball.r,gy()-ball.r+Math.sin(a)*ball.r,o.own?26:12,['#fff','#ffb300','#e8590c'],o.own?330:210,420);size=sz();R.M.cn=Math.max(R.M.cn,own);if(size>R.M.c)R.M.c=size;store();
   if(mode!=='roll')return;
   if(step>=need()){mode='grow';mt=t;later(330,function(){AU.play('zoom');buzz([30,30,60]);if(st+1>=D.C.length)finish();else{later(520,function(){st++;it=0;step=0;on2.forEach(function(q){q.z*=r00()/ball.r*.9;q.d*=1});on2=on2.filter(function(q){return q.z>5});sc=0;mode='roll';ball.r=r00();obj=null;nextObj();if(R.H)g.hear(R.H)})}})}
   else later(o.own?80:160,function(){if(!obj&&mode==='roll')nextObj()})}
  function finish(){mode='star';mt=now();stars++;tell('きみの玉が、星になった！',3000);later(500,function(){AU.play('best');part(W*.5,H*.3,40,['#ffd23e','#fff','#ff8f1a'],420,300)});later(3000,function(){ball={r:r00(),a:0,vr:0,sq:0};mode='roll';if(R.H&&R.H.S.length){var z=R.H.S[R.H.S.length-1];R.cut=z.i+(z.fin?1:0)}g.init()})}
  g.frame=function(t,dt){var h=hum(t),i,q,G2=gy(),C=D.C[st],z=1,B=bx();
   if(mode==='grow'){var u=Math.max(0,(t-mt-330)/520);z=1/(1+u*u*2.2)}
   var wait=obj&&obj.x<=tx();sp+=((wait||mode!=='roll'?0:300)-sp)*Math.min(1,dt*7);if(mode==='grow'||mode==='star')sp*=.9;sc+=sp*dt;
   if(obj&&obj.x>tx())obj.x=Math.max(tx(),obj.x-Math.max(sp,40)*dt);
   /* うしろの景色。玉が育つと、景色が縮んで、次の大きさの景色に変わる */
   c.save();if(z!==1){c.translate(B,G2);c.scale(z,z);c.translate(-B,-G2)}
   var X0=z===1?0:B-B/z-4,X1=z===1?W:B+(W-B)/z+4,Y0=z===1?0:G2-G2/z-4;
   if(C.bg){var bg=img(C.bg),fr=[.80,.95,.92][st],bh=Math.max(W*1.06,G2/fr+2),bw=bh*1.6;px(X0,Y0,X1-X0,G2-Y0,st===0?'#aba192':'#7cc0f4');if(rdy(bg)){var by=G2-bh*fr,o0=(sc*.32)%(bw*2);for(i=-3;i<5;i++){var x1=i*bw-o0;if(x1>X1||x1+bw<X0)continue;c.save();c.translate(Math.round(x1),0);if(i%2){c.translate(bw,0);c.scale(-1,1)}c.drawImage(bg,0,by,bw+1,bh);c.restore()}}
     px(X0,G2,X1-X0,H/z,['#d9cdb8','#58a851','#8b8078'][st]);px(X0,G2,X1-X0,4,'#10131f');for(i=-2;i<14;i++)px(((i*70-sc%70)),G2+14+(i%2?8:0),26,4,['#c3b59c','#468f42','#756b64'][st])}
   else{px(X0,Y0,X1-X0,H*3,'#070d24');for(i=0;i<60;i++)px((i*149-sc*.06+9999*W)%W,(i*83)%G2,i%5?2:4,i%5?2:4,i%7?'#fff':'#ffe08a');px(X0,G2,X1-X0,H,'#2468ad');px(X0,G2,X1-X0,5,'#bfe6ff');for(i=-2;i<9;i++){px(i*110-sc%110,G2+12,54,9,'#4ba849');px(i*110+16-sc%110,G2+20,30,8,'#347c3d')}}
   for(i=0;i<stars;i++)pic('star',30+i*30,30,24,{});
   c.restore();
   /* 前に浮いている物(1つだけ) */
   if(obj){obj.y=G2-64-Math.sin(t/420)*7;var s0=obj.slid?Math.min(1,(t-obj.slid)/620):0,ox=obj.x;if(s0>0&&s0<1)ox=obj.x+(B+ball.r+34-obj.x)*Math.sin(s0*PI);else if(s0>=1)obj.slid=0;
     var pu=wait?.5+.5*Math.sin(t/260):0;pic(obj.k,ox-pu*5+h*3*Math.sin(t/17),obj.y,lim(H*.2,70,92),{line:'#fff',r:Math.sin(t/500)*.07});if(wait){var gp=(t/150)%4|0;for(i=0;i<4;i++)if(i===gp)px(ox-46-i*9,obj.y-9,4,18,'#ffb300')}}
   /* 飛んで来る物 */
   for(i=fl.length-1;i>=0;i--){q=fl[i];var a=Math.min(1,(t-q.at)/(q.own?340:210)),e=a*a,fx=q.x0+(B-q.x0)*e,fy=q.y0+(G2-ball.r-q.y0)*e-Math.sin(a*PI)*40;if(q.k)pic(q.k,fx,fy,74-24*a,{line:'#fff',r:a*5});else tag(q.w,fx,fy,17,a*.6);if(a>=1){fl.splice(i,1);join(q)}}
   if(bn){a=(t-bn.at)/900;if(a>1)bn=null;else tag('in '+bn.w,bn.x+a*W*.6,bn.y-Math.sin(a*PI)*H*.42,17,a*9)}
   /* 玉 */
   var r0=rt();if(mode==='roll'||mode==='grow'&&t-mt<330)ball.r+=(r0-ball.r)*Math.min(1,dt*11);ball.sq*=Math.pow(.004,dt);ball.a+=(sp/ball.r+(wait?.25*Math.cos(t/600):0))*dt;var rr=ball.r*(mode==='grow'?1-Math.min(1,Math.max(0,(t-mt-330)/520))*(1-r00()/ball.r):1),by2=G2-rr,X=B+h*3*Math.sin(t/16);
   if(mode==='star'){var su=Math.min(1,Math.max(0,(t-mt)/900));X=B+(W*.5-B)*su;by2=G2-rr-(G2-rr-H*.3)*su;rr=rr*(1-.45*su);if(su>=1)for(i=0;i<12;i++){c.save();c.translate(X,by2);c.rotate(i*PI/6+t/1500);px(rr*1.5,-4,40+14*Math.sin(t/110+i),8,'#ffd23e');c.restore()}}
   c.save();c.translate(X,by2);c.scale(1+ball.sq*.6,1-ball.sq*.6);c.save();c.rotate(ball.a);disc(rr);on2.forEach(function(q){var gk=Math.min(1,(t-q.at)/140),zz=q.z*(rr/ball.r)*(1+.5*(1-gk));c.save();c.rotate(q.a);c.translate(rr*q.d,0);c.rotate(PI/2);if(q.k)pic(q.k,0,0,zz,{line:'#10131f'});else tag(q.w,0,0,Math.max(7,zz*.26),0);c.restore()});c.restore();
   txt('in',0,1,Math.max(20,rr*.62),'#fff','#10131f');c.restore();
   /* キングが押す */
   if(mode!=='star'){var kf=sp>30?((t/130)|0)%2:0;spr('wide-king-walk-'+(kf?'b':'a')+'.png',B-rr-lim(H*.055,18,28)+(sp>30?0:Math.sin(t/300)*1.5),G2+2,lim(H*.24,70,116),{f:1,r:.10})}
   if(N)txt(fmt(size),X,Math.max(20,by2-rr-24),22,'#fff','#10131f')};
  var BALL=null;   /* 玉: 26×26 の点で描いた丸を1枚だけ作り、大きさに合わせて伸ばす(すき間・すじが出ない) */
  function disc(r){if(!BALL){BALL=document.createElement('canvas');BALL.width=BALL.height=26;var x=BALL.getContext('2d');for(var a=0;a<26;a++)for(var b=0;b<26;b++){var q=Math.sqrt((a-12.5)*(a-12.5)+(b-12.5)*(b-12.5));if(q>13)continue;x.fillStyle=q>11.4?'#10131f':b<7?'#f4f1e8':b<8?'#10131f':(a>5&&a<9&&b>9&&b<12)?'#ffb300':b>19?'#c2410c':'#e8590c';x.fillRect(a,b,1,1)}}c.drawImage(BALL,-r-1,-r-1,2*r+2,2*r+2)}
  function tag(w,x,y,z,r){c.save();c.translate(x,y);if(r)c.rotate(r);c.font='900 '+z+'px "M PLUS Rounded 1c",system-ui,sans-serif';var m=c.measureText(w).width+z;px(-m/2-3,-z*.8-3,m+6,z*1.6+6,'#10131f');px(-m/2,-z*.8,m,z*1.6,'#ffd23e');txt(w,0,1,z,'#10131f');c.restore()}
  g.key=key;return g};

 function end(){var r=R;R=null;if(!r)return;R=r;micOff();clearTimeout(r.tt);clearTimeout(r.rt);R=null;AU.rest();try{r.cv.remove();r.w.remove()}catch(e){}$('sceneView').classList.remove('sk2');luTalk=false;spSay=false}
 self.stop=end;
 window.addEventListener('resize',function(){if(on())fit()});
 self.state=function(){return R?{k:R.k,g:R.g.S(),rec:!!R.rec,opens:R.opens,talk:R.talk,fing:R.fing,n:R.n,helped:R.helped|0,hinted:R.hinted,win:R.w.hidden?'':R.wp.textContent,paper:R.W.map(function(c){return c.q.t}),lit:R.W.map(function(c){return c.B.map(function(b){return b.classList.contains('on')?1:0}).join('')}),ok:R.W.map(function(c){return c.ok}),M:R.M}:null};
 self._={R:function(){return R},wait:LONG};
 return self})();
