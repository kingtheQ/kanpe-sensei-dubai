/* ===== くっつき方 試作3(キング 2027-01-02: まだどの場面からも呼んでいない) =====
   試作2への判定「英語が入ってこない。考える時間がない」「くっつくだけで、言葉の意味と関係ない」への直し。
   意味: 言った塊が、そのまま画面で起きる。前置詞ごとに動きがちがう(in=両がわから包む / on=下から乗せる / by=となりで止まる / with=横に来て、ずっと一緒 / at=1点にポン)
   間  : 先に出るのは絵だけ。文字は裏返しのカンペ(めくりたい時にめくる。12秒だまっていたら、自分でめくれる)。言うまで、何も始まらない・減らない
   a 言ったとおりになる      キングの頭にうかぶ絵を見て言う。ちがうことを言えば、そのとおりの世界になる。最後に写真になり、そこで初めて文になる
   b 引きあげて やってみる   影を見て、何かを言う。1人では半分。with … で来た相手と引きあげると、それを一緒にやる場面が見られる
   c ルルとクッキー          クッキーのある所へ、ルルを声で動かす。in / on / under / behind / next to が、そのまま行き先になる
   マイク: 1回の遊びの間、開きっぱなし。だまっていても、まちがいにならない
   決まり: 外へ通信しない(聞き取りは本編と同じブラウザの機能)。AIを使わない。残すのは kanpe-stick3-v1(表の塊を何回言えたか)だけで、声と、表に無い言葉は残さない
   使い方: STK3.start('a'|'b'|'c', cb)。表は stick3_0102_data.py、絵は stick3_0102_art.py、恒常テスト tests/test_stick3_0102.py */
var STK3=(function(){
 var D=/*STK3*/null,KEY='kanpe-stick3-v1',R=null,self={},PI=Math.PI,LONG=25000,THINK=12000;
 function $(i){return document.getElementById(i)}
 function on(){return !!(R&&G.scene===R.S&&G.view==='scene')}
 function now(){return performance.now()}
 function rnd(a,b){return a+Math.random()*(b-a)}
 function lim(v,a,b){return Math.max(a,Math.min(b,v))}
 self.on=on;self.D=function(){return D};
 function load(){try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&o.v===1)return {v:1,e:o.e||{},n:o.n|0,c:o.c|0}}catch(e){}return {v:1,e:{},n:0,c:0}}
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
  R.rec=c;R.H=null;R.cred={};R.sT=[];R.cut=0;R.free={};c.lang='en-US';c.continuous=true;c.interimResults=true;c.maxAlternatives=4;R.opens=(R.opens|0)+1;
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
   card:function(t){hit(1800,1,t,1.2,.03);hit(1200,1,t+.07,1.4,.03)},
   clap:function(t){FX.snap(t);hit(420,.9,t+.02,3,.09);osc('sine',150,60,t+.02,.9,.002,.2)},   /* in: 両がわから閉じる */
   drop:function(t){osc('sine',420,90,t,.5,.005,.14);hit(240,1,t+.1,3,.12);osc('sine',90,45,t+.1,.9,.002,.22)},   /* on: 上に乗る */
   pin:function(t){osc('sine',1250,1250,t,.42,.002,.4);osc('sine',1870,1870,t,.16,.002,.3);FX.snap(t)},   /* at: 1点にポン */
   shutter:function(t){hit(3000,1,t,2.4,.02);hit(1500,1.4,t+.07,2.6,.03)},
   munch:function(t){[0,.11,.22].forEach(function(d){hit(900,1.2,t+d,2.6,.045);osc('triangle',240,150,t+d,.2,.002,.05)})},
   burp:function(t){osc('sawtooth',150,70,t,.24,.02,.3);osc('sawtooth',112,62,t,.18,.02,.34)},
   whoosh:function(t){hit(500,.8,t,1.8,.26,1700,.03)},
   lit:function(t,n){osc('triangle',up(n+3),up(n+3),t,.12,.003,.09)}};
  return {boot:boot,rest:function(){if(A)try{A.suspend()}catch(e){}},play:function(n,v){if(!ok()||!A||A.state!=='running')return;FX[n](A.currentTime+.002,v||0)},FX:FX,ctx:function(){return A}}})();
 self.AU=AU;
 function buzz(p){try{if(navigator.vibrate)navigator.vibrate(p)}catch(e){}}

 /* ---------- 画面: 上の場面・黒い窓・カンペの紙・ヘルプ・マイク。場面を広くとり、紙には塊だけを出す ---------- */
 var CSS='#sceneView.sk3 .stage{flex:1 1 auto;min-height:0;overflow:hidden}#sceneView.sk3 #scene,#sceneView.sk3 #sceneA,#sceneView.sk3 #tip,#sceneView.sk3 #msg,#sceneView.sk3 .stage .setbtn{display:none!important}#sceneView.sk3 #panel{flex:none}'
  +'.k3cv{position:absolute;left:0;top:0;width:100%;height:100%;display:block;image-rendering:pixelated}'
  +'.k3w{position:absolute!important;left:14px;right:14px;bottom:14px;z-index:2;min-height:0!important;padding:13px 14px 10px!important;transition:opacity .15s;pointer-events:none}.k3w p{min-height:0!important;font-size:21px;white-space:nowrap;line-height:1.35!important;text-align:center}.k3w[hidden]{display:none}.k3w.top{bottom:auto;top:62px}'
  +'.k3p{flex:none;height:112px;box-sizing:border-box;position:relative;background:var(--paper);border:3px solid var(--brown);border-radius:10px;display:flex;align-items:center;justify-content:center;padding:14px 8px 6px;touch-action:none;-webkit-user-select:none;user-select:none;overflow:hidden;font-weight:900;line-height:1.12;cursor:pointer}.k3p .lab{position:absolute;top:4px;right:10px;font-size:11px;color:#8a7b55;font-weight:800;letter-spacing:.06em}'
  +'.k3p.back{background:#8a5a32;border-color:#4a2e16;box-shadow:inset 0 0 0 5px #a87242,inset 0 0 0 8px #6e4524;flex-direction:column;gap:2px;padding:6px}.k3p.back .lab{display:none}.k3p.back i{font-style:normal;font-size:38px;line-height:1;color:#ffe2b0}.k3p.back u{text-decoration:none;font-size:13px;font-weight:800;color:#ffe2b0}'
  +'.k3p.turn{animation:k3t .22s linear}@keyframes k3t{0%{transform:scaleX(1)}45%{transform:scaleX(.04)}100%{transform:scaleX(1)}}'
  +'.k3c{display:inline-flex;gap:.26em;padding:.1em .24em;white-space:nowrap;border-radius:6px;color:#5f5a4a}.k3c b{font-weight:900;border-bottom:.1em solid transparent}.k3c b.g{color:#d9531e}.k3c b.on{color:#10131f;border-color:#ffb300}.k3c b.g.on{color:#c2410c}.k3c.ok{background:#ffd23e}.k3c.ok b{color:#10131f}.k3c.ok b.g{color:#c2410c}'
  +'@media (max-height:700px){.k3p{height:92px}}@media (prefers-reduced-motion:reduce){.k3p.turn{animation:none}}';
 var IM={};
 function img(n){var i=IM[n];if(!i){i=IM[n]=new Image();i.src=ARTBASE+n}return i}
 function rdy(i){return i.complete&&i.naturalWidth>0}
 function css(){if($('stk3css'))return;var s=el('style');s.id='stk3css';s.textContent=CSS;document.head.appendChild(s)}
 self.start=function(k,cb){
  if(R)self.stop();G.sid++;clearTimers();stopSay();try{Snd.go(G.snd=null)}catch(e){}resetOUT();css();G.clar=null;G.ack=null;
  var d={id:'stick3',bg:'nroom',who:'Lulu',sp:null,hero:'blue',lulu:'plain',nogold:1,ev:1,story:1,lines:[],inter:[],intro:''},pl={id:'stick3',name:'',v:[]};
  G.scene={id:'stick3',vid:'stick3',pl:pl,d:d,turns:[],words:[],pitch:1.35,from:null,anim:null,lastSp:null,tables:null};
  speaker=null;applyCtx({bg:d.bg,who:'Lulu',sp:null,hero:'blue',lulu:'plain',gold:0});cam=0;spX=360;spSay=false;luTalk=false;
  G.view='scene';G.ti=0;G.tries=0;$('mapView').hidden=true;$('sceneView').hidden=false;try{$('boothView').hidden=true}catch(e){}
  clearPanel();setMsgInstant('','');$('tapHint').textContent='';G.phase='inter';$('sceneView').classList.add('sk3');
  R={S:G.scene,sid:G.sid,cb:cb,k:k,M:load(),part:[],sh:0,hs:0,snd:now(),hum:0,cred:{},free:{},cut:0,card:'',W:null,H:null,opens:0,talk:0,hinted:0,t0:now(),n:0};
  IMG.forEach(img);build();AU.boot();size();R.g=GAME[k]();R.g.init();paper();loop();tell(D.t[k+(fing()?'0f':'0')],3600,1);listen();return R};
 var IMG=['stick3-0102-items.png','nyc-central-park.png','honolulu-beach-relax-bit.png','bkk-car-traffic.png','fra-iron-bridge.png','pty-hotel-room.png','nyc-liberty-pier.png','room-king-idle.png','room-king-walk-a.png','room-king-walk-b.png','room-lulu-idle.png','room-lulu-walk-a.png','room-lulu-walk-b.png'];
 function build(){
  clearPanel();var st=document.querySelector('#sceneView .stage');st.querySelectorAll('.k3cv,.k3w').forEach(function(e){e.remove()});
  R.cv=el('canvas','k3cv');R.cv.addEventListener('pointerdown',function(){if(on()&&R.g.tap)R.g.tap()});st.insertBefore(R.cv,$('exitBtn'));R.w=el('div','win k3w');R.w.setAttribute('role','status');R.w.appendChild(el('span','who','Lulu'));R.wp=el('p');R.w.appendChild(R.wp);R.w.hidden=true;st.appendChild(R.w);
  var c=R.p=el('div','k3p');c.setAttribute('lang','en');panel.appendChild(c);
  var h=el('button','btn help','ヘルプ');h.type='button';h.addEventListener('click',help);panel.appendChild(h);
  var row=el('div','row microw mic211row');row.style.minHeight='0';row.style.display='flex';R.mic=el('button','btn','');R.mic.type='button';R.mic.setAttribute('aria-label','Speak');R.mic.style.display='none';row.appendChild(R.mic);panel.appendChild(row);
  R.mic.addEventListener('click',function(){if(!on()||fing())return;AU.boot();R.hum=now();if(!R.rec||now()-R.snd>6000){R.snd=now();micOff();again(60)}});   /* 押さなくても開いている。押すと、つなぎ直す */
  R.fing=fing();MICFAB.bind(R.fing?null:R.mic);
  c.addEventListener('pointerdown',function(e){if(!on())return;AU.boot();if(R.card==='back'){flip();return}R.trace=1;try{c.setPointerCapture(e.pointerId)}catch(x){}trace(e)});c.addEventListener('pointermove',function(e){if(R&&R.trace)trace(e)});['pointerup','pointercancel'].forEach(function(n){c.addEventListener(n,function(){if(R)R.trace=0})})}
 /* 黒い窓: ルルの短い一言。しばらくすると消える */
 function tell(t,ms,top){R.wp.textContent=t;R.w.hidden=false;R.w.classList.toggle('top',!!top);for(var z=21;z>13;z--){R.wp.style.setProperty('font-size',z+'px','important');if(R.wp.scrollWidth<=R.wp.clientWidth)break}clearTimeout(R.tt);R.tt=setTimeout(gd2(function(){R.w.hidden=true}),ms||2200)}
 function hush(){clearTimeout(R.tt);R.w.hidden=true}
 /* カンペ: はじめは裏返し(絵だけ見て考える)。めくりたい時に押す。言えたら、答え合わせではなく、言った塊がそのまま表に出る */
 function face(t,g,ok){R.p.className='k3p';R.p.textContent='';R.p.appendChild(el('span','lab','カンペ'));var e=el('span','k3c'+(ok?' ok':'')),B=t.split(' ').map(function(w,j){var b=el('b',(g.indexOf(j)>=0?'g':'')+(ok?' on':''),w);b.__c=j;e.appendChild(b);return b});R.p.appendChild(e);R.W={e:e,B:B,ok:ok?1:0};fit()}
 function turn(){R.p.classList.remove('turn');void R.p.offsetWidth;R.p.classList.add('turn')}
 function paper(){clearTimeout(R.pt);R.W=null;R.card='back';R.tAt=now();R.flipAt=0;R.p.className='k3p back';R.p.textContent='';R.p.appendChild(el('span','lab','カンペ'));R.p.appendChild(el('i','','?'));R.p.appendChild(el('u','',D.t.back))}
 function flip(){var q=R.g.words();if(R.card!=='back'||!q)return;R.card='front';R.flipAt=now();R.flips=(R.flips|0)+1;face(q.t,q.g,0);turn();AU.play('card')}
 function said(t,g,ms,cb){R.card='done';R.flipAt=0;face(t,g,1);turn();clearTimeout(R.pt);R.pt=setTimeout(gd2(function(){if(cb)cb();else paper()}),ms||1500)}
 function fit(){if(!R.W)return;var s=46,W=R.p.clientWidth-18;if(W<50)return;for(;s>14;s--){R.p.style.fontSize=s+'px';if(R.W.e.offsetWidth<=W)break}}
 function lights(T){if(R.card!=='front'||!R.W||R.W.ok)return;R.W.B.forEach(function(b){if(b.classList.contains('on'))return;var w=norm(b.textContent)[0];if(T.some(function(x){return x===w||(w==='for'&&FOR[x])||lev1(x,w)})){b.classList.add('on');AU.play('lit',R.lk=((R.lk|0)+1)%5)}})}
 function trace(e){var o=document.elementFromPoint(e.clientX,e.clientY);if(!o||o.__c==null||R.card!=='front'||!R.W||R.W.ok||!R.p.contains(o)||!fing()||R.talk)return;if(!o.classList.contains('on')){o.classList.add('on');AU.play('lit',R.lk=((R.lk|0)+1)%5);R.snd=R.hum=now()}
  var B=R.W.B,i=B.indexOf(o);if(i>1&&B[i-2].classList.contains('on'))B[i-1].classList.add('on');   /* 速くなぞって1語とばしても、つながる */
  if(B.every(function(b){return b.classList.contains('on')})){R.W.ok=1;R.trace=0;R.g.said()}}
 /* ルルの声。その間だけマイクを閉じ、言い終わったらすぐ開く */
 function voice(t,cb){var s=R,d=0;R.talk=1;micOff();function f(){if(d)return;d=1;if(R!==s||!on())return;R.talk=0;R.snd=now();again(60);if(cb)cb()}sayLulu(t,.95,1.35,gd(f));later(1500+t.length*120,f);R.hushv=function(){if(!d){stopSay();f()}}}
 function model(){var q=R.g.words();if(!on()||R.talk||!q)return;if(R.card==='back')flip();voice(q.t)}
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
    /* 考える間: 12秒だまっていたら、カンペが自分でめくれる(話せないモードは3秒)。ルルの声は、そのあと25秒ずっと静かな時だけ1回 */
    if(!me.hold&&!me.talk&&me.g.words()){if(me.card==='back'&&t-Math.max(me.tAt,me.snd)>(me.fing?3000:THINK))flip();else if(me.card==='front'&&!me.hinted&&t-Math.max(me.flipAt,me.snd)>LONG){me.hinted=1;model()}}}
   if(me.hs>0){me.hs-=dt;dt*=.08}
   var b=me.cv.parentNode,w=b.clientWidth,h=b.clientHeight,dp=Math.min(2,window.devicePixelRatio||1);if(w&&h){if(me.cv.width!==Math.round(w*dp)||me.cv.height!==Math.round(h*dp)){me.cv.width=Math.round(w*dp);me.cv.height=Math.round(h*dp)}W=w;H=h;c=me.cv.getContext('2d');c.setTransform(dp,0,0,dp,0,0);c.imageSmoothingEnabled=false;
    me.sh*=Math.pow(.002,dt);c.save();if(me.sh>.4)c.translate(Math.round(rnd(-me.sh,me.sh)),Math.round(rnd(-me.sh,me.sh)));me.g.frame(t,dt);
    for(var i=me.part.length-1;i>=0;i--){var a=me.part[i];a.l-=dt;if(a.l<=0){me.part.splice(i,1);continue}a.vy+=a.g*dt;a.x+=a.vx*dt;a.y+=a.vy*dt;px(a.x,a.y,a.z,a.z,a.c)}c.restore()}
   requestAnimationFrame(fr)})()}
 function size(){var b=R.cv.parentNode;W=b.clientWidth||390;H=b.clientHeight||460}
 function listen0(t){if(!R.lost)R.lost=t;else if(t-R.lost>2500){R.lost=0;listen()}}   /* 見張り: 何かの拍子に閉じたままなら、開き直す */

 var GAME={};
 function ez(u){return 1-(1-u)*(1-u)}
 function prog(t,at,ms){return lim((t-at)/ms,0,1)}
 function key2(k){return D.E[k]}
 /* いま聞こえた文の中の、新しい塊を全部さがす → [{k:キー, glue:のりがあったか}]。名前や、表に無い語は、言い終わってから {k:'', p:'with'|'in'…, w:語} */
 function found(X,fin){var o=[],k,e,n;for(k in D.E){e=D.E[k];n=cnt(X,e.h);if(n<=(R.cred[k]|0))continue;if(glued(X,e.h,e.G)){R.cred[k]=n;o.push({k:k,glue:1,i:pos(X,e.h)})}else if(X.fin){R.cred[k]=n;o.push({k:k,glue:0,i:pos(X,e.h)})}}
  X.S.forEach(function(s){if(!s.fin||R.free[s.i])return;R.free[s.i]=1;var A=s.A[0];for(var i=0;i<A.length-1;i++){if(!/^(with|in|on|at|by)$/.test(A[i]))continue;var j=i+1;while(j<A.length&&DET[A[j]])j++;var w=A[j];if(!w||D.stop.indexOf(w)>=0||FOR[w]||w.length<2)continue;if(Object.keys(D.E).some(function(q){return D.E[q].h.indexOf(w)>=0}))continue;o.push({k:'',p:A[i],w:w,i:s.i*100+j})}});
  return o.sort(function(a,b){return a.i-b.i})}
 function pos(X,h){for(var i=X.S.length-1;i>=0;i--){var q=at(X.S[i].A[0],h);if(q.length)return X.S[i].i*100+q[q.length-1]}return 9e9}

 /* ==================== 世界: 言った塊が、そのまま起きる ====================
    S = {v:すること, w:[だれと], p:どこ, r:天気, n:いつ, at:{…始まった時刻}, sc:進んだ長さ, mini:頭の中の絵} */
 function blank(){return {v:'',w:[],p:'',p0:'',r:'',n:'',at:{},sc:0,done:{}}}
 var SP={walk:70,run:210,swim:60,ride:170,drive:290,drink:0},BG={park:['nyc-central-park.png',.90],beach:['honolulu-beach-relax-bit.png',.90],city:['bkk-car-traffic.png',.93],river:['fra-iron-bridge.png',.93],room:['pty-hotel-room.png',.86]};
 /* 塊を1つ、世界に入れる。前置詞ごとに入り方がちがう */
 function put(S,q,t,quiet){var e=q.k?D.E[q.k]:null,kd=e?e.k:q.p==='with'?'w':'p';
  if(kd==='v'){S.v=q.k;S.at.v=t}
  else if(kd==='w'){if(q.k==='myself'){S.w.forEach(function(x){x.out=t});S.alone=t}else{S.w.forEach(function(x){if(!x.out)x.out=t});S.w.push({k:q.k,tag:q.w,at:t,snap:0})}}
  else if(kd==='p'){S.p0=S.p;S.tag0=S.tag;S.p=q.k||'tag';S.tag=q.k?'':q.w;S.at.p=t;S.how=q.k?{beach:'on',moon:'on',river:'by'}[q.k]||'in':q.p;S.hit=0}
  else if(kd==='r'){S.r=q.k;S.at.r=t}else{S.n=q.k;S.at.n=t;S.nh=0}
  S.done[kd==='n'||kd==='r'?'x':kd]=q;if(!quiet&&kd==='v'){AU.play('whoosh');shake(4)}}
 function place(S,k,tg,t){   /* 場所の絵を1枚 */
  var G2=S.G,i,b=BG[k];
  if(b){var im=img(b[0]),bh=Math.max(G2/b[1]+2,W*.64),bw=bh*1.6,o0=(S.sc*.5)%(bw*2);px(0,0,W,H,k==='room'?'#aba192':'#7cc0f4');if(rdy(im))for(i=-1;i<4;i++){var x1=i*bw-o0;if(x1>W||x1+bw<0)continue;c.save();c.translate(Math.round(x1),0);if(i%2){c.translate(bw,0);c.scale(-1,1)}c.drawImage(im,0,G2-bh*b[1],bw+1,bh);c.restore()}
   if(G2+bh*(1-b[1])<H)px(0,G2+bh*(1-b[1])-1,W,H,{park:'#e9c27a',beach:'#f6dca0',city:'#ecd3a8',river:'#8b8078',room:'#e4e6ea'}[k])}
  else if(k==='moon'||k==='space'){px(0,0,W,H,'#070d24');for(i=0;i<46;i++)px((i*149-S.sc*.08+9999*W)%W,(i*83)%H,i%5?2:4,i%5?2:4,i%7?'#fff':'#ffe08a');pic(k==='moon'?'earth':'saturn',W*.84,H*.42,H*.15);
   if(k==='moon'){px(0,G2,W,H,'#c9ccd8');px(0,G2,W,4,'#f4f5fa');for(i=-1;i<7;i++){var xx=i*92-S.sc%92;px(xx+8,G2+14+(i%2?16:0),44,8,'#a3a8ba');px(xx+14,G2+12+(i%2?16:0),32,4,'#888ea3')}}}
  else if(k==='sea'){px(0,0,W,H,'#7cc0f4');for(i=-1;i<4;i++)pic('cloud',i*150-S.sc*.2%150+40,H*.2+(i%2?26:0),70);px(0,G2-S.kh*.5,W,H,'#2f7fc4')}
  else if(k==='tag'){px(0,0,W,H,'#3a4a86');px(0,G2,W,H,'#5b6cab');for(i=-1;i<8;i++)px(i*70-S.sc%70,G2+14+(i%2?10:0),30,4,'#7686c4');var sx=W*.8;px(sx-3,G2-70,7,70,'#5e3c22');tag(tg,sx,G2-84,Math.min(20,150/Math.max(5,tg.length)*1.4),0)}
  else{px(0,0,W,H,'#1b2448');px(0,G2,W,H,'#2b3768');for(i=-1;i<8;i++)px(i*70-S.sc%70,G2+14+(i%2?10:0),30,4,'#40508c')}}
 function tag(w,x,y,z,r){c.save();c.translate(x,y);if(r)c.rotate(r);c.font='900 '+z+'px "M PLUS Rounded 1c",system-ui,sans-serif';var m=c.measureText(w).width+z;px(-m/2-3,-z*.8-3,m+6,z*1.6+6,'#10131f');px(-m/2,-z*.8,m,z*1.6,'#ffd23e');txt(w,0,1,z,'#10131f');c.restore()}
 function world(S,t,dt){var mini=S.mini,i,x,y,u,e,G2=S.G=H*(mini?.86:.82),kh=S.kh=mini?H*.52:lim(H*.27,84,130),sp=SP[S.v]||0,mv=sp>0,K0=S.w.length?(S.w.some(function(q){return q.k==='elephant'||q.tag})||S.v==='ride'||S.v==='drive'?.60:.52):.42,K=mini?W*(S.w.length?.60:.42):(S.K=(S.K||W*(S.kx||K0))+(W*K0-(S.K||W*(S.kx||K0)))*Math.min(1,dt*3)),lift=0,tilt=0;
  S.sc+=(S.wet?sp*.6:sp)*dt*(mini?.5:1);S.wet=S.v==='swim'||S.p==='sea';
  /* どこ: in=両がわから来て、包んで閉じる / on=下からせり上がって、乗せる / by=横からすべって来て、となりで止まる */
  u=mini?1:prog(t,S.at.p||-9e9,S.how==='by'?620:440);
  if(S.p&&u<1){place(S,S.p0,S.tag0,t);if(S.how==='on'){y=(1-ez(u))*H;c.save();c.beginPath();c.rect(0,y+S.G*0,W,H);c.clip();c.translate(0,y);place(S,S.p,S.tag,t);c.restore();lift=-Math.sin(u*PI)*H*.16}
   else if(S.how==='by'){x=(1-ez(u))*W;c.save();c.beginPath();c.rect(x,0,W,H);c.clip();c.translate(x,0);place(S,S.p,S.tag,t);c.restore();px(x-5,0,5,H,'#10131f')}
   else{x=(1-u*u)*W/2;[-1,1].forEach(function(s){c.save();c.beginPath();c.rect(s<0?0:W/2+x,0,W/2-x+(s<0?0:x),H);c.clip();c.translate(s*x,0);place(S,S.p,S.tag,t);c.restore();px(s<0?W/2-x:W/2+x-5,0,5,H,'#10131f')})}}
  else{place(S,S.p,S.tag,t);if(S.p&&!S.hit&&!mini){S.hit=1;if(S.how==='on'){AU.play('drop');shake(9);part(K,G2,12,['#fff','#ffd23e'],180,500)}else if(S.how==='by'){AU.play('snap');shake(3)}else{AU.play('clap');shake(8);part(W/2,H*.4,14,['#fff','#ffb300'],260,300)}buzz(16);S.sq=.2}}
  /* 天気(うしろ) */
  if(S.r==='snow'){e=mini?1:prog(t,S.at.r,1600);if(S.p!=='sea'){px(0,G2-6*e,W,H,'#f2f6ff');px(0,G2-6*e,W,4,'#fff')}if(e>.6)pic('snowman',W*.84,G2-H*.07,H*.17)}
  /* いつ: at=空の1点に、ポンと止まる */
  if(S.n){e=mini?1:prog(t,S.at.n,360);if(e>=1&&!S.nh&&!mini){S.nh=1;AU.play(S.n==='night'?'pin':'show',1);shake(5);part(W*.2,H*.38,12,['#ffe08a','#fff'],200,100)}
   x=W*(mini?.78:.2);if(S.n==='night'){if(e>=1){c.fillStyle='rgba(8,12,50,.62)';c.fillRect(0,0,W,H);for(i=0;i<16;i++)if(Math.sin(t/400+i*2)>-.4)px((i*97)%W,(i*41)%(H*.45),3,3,'#fff6c8')}pic('moon',x,H*(mini?.28:.38)-(1-e)*H*.5,H*(mini?.3:.17))}
   else if(S.n==='morning'){c.fillStyle='rgba(255,210,90,.20)';c.fillRect(0,0,W,H);pic('sun',x,H*(mini?.28:.38)+(1-ez(e))*H*.6,H*(mini?.34:.2),{r:t/3000})}
   else{c.fillStyle='rgba(232,84,32,.36)';c.fillRect(0,0,W,H);pic('lowsun',x,H*.28+ez(e)*H*.34,H*(mini?.34:.2))}}
  /* だれと: with=走って来て、横にくっつく。そのあとは、ずっと同じ動き */
  var fl=S.p==='space'?-H*.12+Math.sin(t/600)*7:S.p==='moon'&&mv?-Math.abs(Math.sin(t/420))*H*.10:0,bob=S.wet?Math.sin(t/260)*4:mv?-Math.abs(Math.sin(t/(S.v==='run'?80:130)))*4:0;S.sq=(S.sq||0)*Math.pow(.005,dt);
  for(i=S.w.length-1;i>=0;i--){var w=S.w[i],z=(w.k==='elephant'?1.35:w.k==='lulu'?.9:w.k==='penguin'?.62:w.k==='lion'?.66:.6)*kh,gap=((w.k==='elephant'?.34:w.tag?.22:0)+(S.v==='drive'?1.06:S.v==='ride'?.84:.62))*kh,tx=K-gap;
   if(w.out){e=prog(t,w.out,500);if(e>=1){S.w.splice(i,1);continue}x=tx-e*e*(W*.7);y=-Math.abs(Math.sin(e*9))*12}
   else{e=mini?1:prog(t,w.at,520);x=-z+(tx+z)*ez(e);y=e<1?-Math.abs(Math.sin(e*10))*14:bob;if(e>=1&&!w.snap&&!mini){w.snap=t;AU.play('stick',3);buzz([12,20,18]);shake(5);R.hs=.04;part(K-gap*.5,G2-kh*.4,12,['#fff','#ffb300','#ff7a9a'],210,300);S.sq=.16}}
   y+=G2+fl+lift+(S.wet?-z*.16:0);var hj=w.snap?Math.max(0,1-(t-w.snap)/260):0;
   if(w.tag)tag(w.tag,x,y-22,Math.min(20,kh*.2),Math.sin(t/200)*.08);else if(w.k==='lulu')spr(mv?'room-lulu-walk-'+(((t/130)|0)%2?'b':'a')+'.png':'room-lulu-idle.png',x,y,z*(1+hj*.1),{});else pic(w.k,x,y-z*.48,z*(1+hj*.16),{sx:-1,r:mv&&!S.wet?Math.sin(t/120)*.07:0});
   if(w.snap&&!w.out&&t-w.snap<900)pic('heart',(x+K)/2,G2-kh*1.05-(t-w.snap)*.03,26)}
  /* キング */
  var ky=G2+fl+lift+bob,sq=S.sq,f=((t/(S.v==='run'?75:130))|0)%2?'b':'a',side='room-king-walk-'+f+'.png',fr='room-king-idle.png',s0=mini?1:prog(t,S.at.v||-9e9,260);
  if(S.p==='space'&&!S.v)tilt=Math.sin(t/900)*.25;
  if(S.v==='ride'&&!S.wet){pic('ride',K,ky-kh*.30,kh*1.02,{sx:-1,r:Math.sin(t/60)*.02});spr(side.replace('-b','-a'),K-kh*.04,ky-kh*.28,kh*.92,{f:1,r:.06});pic('ride',K,ky-kh*.30,kh*1.02,{sx:-1,a:.0})}
  else if(S.v==='drive'){spr(side.replace('-b','-a'),K-kh*.02,ky-kh*.56,kh*.8,{f:1});pic('drive',K,ky-kh*.40+Math.sin(t/40)*1.5,kh*1.45,{sx:-1})}
  else if(S.v==='swim'||S.wet){spr(mv?side:fr,K,ky+kh*.10,kh,{f:mv,r:mv?.22:0});}
  else if(S.v==='drink'){spr(fr,K,ky,kh,{sx:1+sq*.5,sy:1-sq*.5});pic('drink',K+kh*.36,ky-kh*(.40+.12*Math.max(0,Math.sin(t/420))),kh*.42,{r:-.3*Math.max(0,Math.sin(t/420))})}
  else if(mv)spr(side,K,ky,kh,{f:1,r:S.v==='run'?.16:.02,sx:1+sq*.5,sy:1-sq*.5});
  else spr(fr,K,ky,kh,{r:tilt,sx:1+sq*.5,sy:1-sq*.5});
  if((S.v==='run'||S.v==='drive')&&!S.wet&&!mini&&Math.random()<dt*16)R.part.push({x:K-kh*.5,y:G2-4,vx:rnd(-160,-60),vy:rnd(-60,-10),l:.3,c:'#fff',g:200,z:6});
  /* 水は、手前にも来る(中に入っている) */
  if(S.wet){u=mini?1:S.v==='swim'&&S.p!=='sea'?prog(t,S.at.v,420):S.p==='sea'?prog(t,S.at.p,440):1;y=G2-kh*.30+(1-u)*kh;c.fillStyle='rgba(47,127,196,.90)';c.fillRect(0,y,W,H);for(i=-1;i<9;i++)px(i*56-(S.sc+t/30)%56,y-3+(i%2?3:0),34,5,i%2?'#bfe6ff':'#fff');if(S.v==='swim')pic('swim',K+kh*.03,y-2+Math.sin(t/260)*3,kh*.62,{sy:.5});for(i=0;i<10;i++)px((i*71+Math.sin(t/900+i)*14)%W,y+16+(i*37)%(Math.max(20,H-y-20)),30,3,'#7cc4f0')}
  /* 天気(手前): in the rain / in the snow = まわり全部が降っている中にいる */
  if(S.r==='rain'){e=mini?1:prog(t,S.at.r,500);c.fillStyle='rgba(30,48,90,'+(.34*e)+')';c.fillRect(0,0,W,H);for(i=0;i<(mini?16:54)*e;i++)px((i*61+t*.12)%W,(i*97+t*(.55+(i%5)*.05))%H,2.5,mini?6:12,'#bfe0ff');for(i=0;i<5;i++)pic('cloud',W*(.02+i*.25),H*.02-(1-ez(e))*80,W*.36);if(!S.rh&&!mini&&e>=1){S.rh=1;AU.play('splash')}if(e>.5)pic('umbrella',K+kh*.16,ky-kh*(S.wet?1.14:S.v==='ride'||S.v==='drive'?1.5:1.26),kh*.86)}else S.rh=0;
  if(S.r==='snow'){e=mini?1:prog(t,S.at.r,700);for(i=0;i<(mini?14:44)*e;i++)px((i*61+Math.sin(t/700+i)*16+W)%W,(i*97+t*(.05+(i%5)*.012))%H,mini?4:6,mini?4:6,'#fff')}
  if(S.lone&&t-S.lone.at<800){e=(t-S.lone.at)/800;x=-40+(W+120)*e;y=G2-50-Math.abs(Math.sin(e*8))*40;if(D.pics.indexOf(S.lone.k)>=0)pic(S.lone.k,x,y,kh*.5,{r:e*8});else tag(D.E[S.lone.k].h[0],x,y,18,e*8)}}   /* のり(with・in など)がない: 来るけれど、そのまま通りすぎる */
 /* 頭の中の絵: キングが思い浮かべていること。文字はない */
 function bubble(M,t,dt,x,y,w,h,hx,hy,pop){var a=ez(lim(pop,0,1)),oc=c,W0=W,H0=H;if(a<=0)return;c.save();c.translate(x+w/2,y+h/2);c.scale(a,a);c.translate(-w/2,-h/2);
  [[0,7,w,h-14],[7,0,w-14,h]].forEach(function(q){px(q[0]-4,q[1]-4,q[2]+8,q[3]+8,'#10131f')});[[0,7,w,h-14],[7,0,w-14,h]].forEach(function(q){px(q[0],q[1],q[2],q[3],'#fffdf4')});
  c.beginPath();c.rect(7,7,w-14,h-14);c.clip();c.translate(7,7);W=w-14;H=h-14;world(M,t,dt);W=W0;H=H0;c.restore();
  [[.30,11],[.62,8],[.9,6]].forEach(function(q){var px0=x+w*.18+(hx-x-w*.18)*q[0],y1=hy<y?y:y+h,py0=y1+(hy-y1)*q[0];px(px0-q[1]-3,py0-q[1]-3,2*q[1]+6,2*q[1]+6,'#10131f');px(px0-q[1],py0-q[1],2*q[1],2*q[1],'#fffdf4')})}
 function mini(k){var S=blank();S.mini=1;put(S,{k:k},0,1);if(D.E[k].k!=='v'&&D.E[k].k!=='w')S.v='';return S}
 /* 写真: 起きたことを1枚に。言った言葉は、ここで初めて文になって並ぶ */
 function photo(P,t,at2){var u=ez(prog(t,at2,320)),w=Math.min(W*.86,H*.60),h=w*.95+66,y=H*.47;c.fillStyle='rgba(8,12,30,.78)';c.fillRect(0,0,W,H);c.save();c.translate(W/2,y+(1-u)*H*.5);c.rotate(-.05*u+(1-u)*.5);px(-w/2-4,-h/2-4,w+8,h+8,'#10131f');px(-w/2,-h/2,w,h,'#fffdf4');
  if(P.cv){var ih=w*.95-14,iw=w-20,sw=P.cv.width,sh=sw*ih/iw,sy=lim(P.cv.height*.86-sh,0,P.cv.height-sh);if(sh>P.cv.height){sh=P.cv.height;sy=0}c.drawImage(P.cv,0,sy,sw,sh,-w/2+10,-h/2+10,iw,ih)}
  var z=21,L=P.say,rows,m;for(;z>11;z--){c.font='900 '+z+'px "M PLUS Rounded 1c",system-ui,sans-serif';rows=[[]];m=0;L.forEach(function(q){var tw=c.measureText(q.t+' ').width;if(m+tw>w-26&&m){rows.push([]);m=0}rows[rows.length-1].push([q,m]);m+=tw});if(rows.length<=2)break}
  rows.forEach(function(r,ri){var l=r[r.length-1],tw=l[1]+c.measureText(l[0].t).width,x0=-tw/2,yy=h/2-33+(ri-(rows.length-1)/2)*(z+7);r.forEach(function(q){var x=x0+q[1];q[0].t.split(' ').forEach(function(wd,wi){c.font='900 '+z+'px "M PLUS Rounded 1c",system-ui,sans-serif';txt(wd,x,yy,z,q[0].g.indexOf(wi)>=0?'#d9531e':'#10131f',null,'left');x+=c.measureText(wd+' ').width})})});c.restore();
  if(t-at2<110){c.fillStyle='#fff';c.fillRect(0,0,W,H)}}
 function snapshot(){var q=document.createElement('canvas');q.width=R.cv.width;q.height=R.cv.height;q.getContext('2d').drawImage(R.cv,0,0);return q}
 function sayOf(S){var o=[],v=S.done.v,w=S.done.w,p=S.done.p,x=S.done.x,f=function(q){return q.k?{t:D.E[q.k].t,g:D.E[q.k].g}:{t:q.p+' '+q.w,g:[0]}};if(v){var e=f(v);o.push({t:'I '+e.t,g:e.g.map(function(n){return n+1})})}[w,p,x].forEach(function(q){if(q)o.push(f(q))});return o}

 /* ==================== a 言ったとおりになる ==================== */
 GAME.a=function(){
  var g={},S=blank(),M=null,T='',tAt=0,plan=[],Q=[],qt=0,mode='play',mAt=0,ph=null,shots=0,recent=[];
  g.S=function(){return {mode:mode,v:S.v,w:S.w.filter(function(x){return !x.out}).map(function(x){return x.k||x.tag}),p:S.p,tag:S.tag||'',r:S.r,n:S.n,T:T,plan:plan,shots:shots,q:Q.length,say:ph?ph.say.map(function(q){return q.t}).join(' '):'',lone:S.lone&&now()-S.lone.at<800?S.lone.k:''}};
  /* 次の写真の組: 最近出た物はさける。全部出てしまっていたら、直前の組に無い物から選ぶ(ここで空になると、遊びが止まる) */
  function mix(){var k=shuffle(D.av.slice())[0],by=function(kd){var L=shuffle(Object.keys(D.E).filter(function(q){return D.E[q].k===kd&&q!=='myself'}));return L.filter(function(q){return recent.indexOf(q)<0})[0]||L.filter(function(q){return plan.indexOf(q)<0})[0]||L[0]},o=[k,by('w')],x=by(Math.random()<.5?'r':'n');if(k==='swim'&&x==='rain')x='night';o.push(by('p'));if(o[2]==='sea'&&k!=='swim')o[2]='beach';if(o[2]==='room'&&x!=='night')x='night';if((o[2]==='moon'||o[2]==='space')&&x!=='snow')x='snow';o.push(x);recent=recent.concat(o).slice(-9);plan=o;return o.slice()}
  g.mix=mix;
  function round(){S=blank();plan=(D.a0[R.M.n]||mix()).slice();Q=[];ph=null;mode='play';if(R.H&&R.H.S.length)mark();next()}
  function mark(){for(var k in D.E)R.cred[k]=cnt(R.H,D.E[k].h);R.H.S.forEach(function(s){R.free[s.i]=1})}
  function kd(k){var q=D.E[k].k;return q==='r'||q==='n'?'x':q}
  function next(){T='';for(var i=0;i<plan.length;i++)if(!S.done[kd(plan[i])]){T=plan[i];break}tAt=now();M=T?mini(T):null;if(T)paper();else{mode='wait';mAt=now()}}
  g.init=function(){round()};
  g.words=function(){return T&&mode==='play'?{t:D.E[T].t,g:D.E[T].g}:null};
  g.said=function(){doit({k:T,glue:1})};
  g.hear=function(X){lights(tail(X,null));if(mode==='photo')return;found(X).forEach(doit)};
  function doit(q){if(mode!=='play'&&mode!=='wait')return;R.n++;hush();if(q.k&&!q.glue){S.lone={k:q.k,at:now()};AU.play('slip');return}Q.push(q)}
  function run(q,t){put(S,q,t);if(q.k)R.M.e[q.k]=(R.M.e[q.k]|0)+1;store();
   var ph2=q.k?{t:D.E[q.k].t,g:D.E[q.k].g}:{t:q.p+' '+q.w,g:[0]};if(mode==='wait')mAt=t;M=T&&S.done[kd(T)]?null:M;
   said(ph2.t,ph2.g,1700,function(){if(mode!=='play')return;if(!T||S.done[kd(T)])next();else paper()})}
  function shoot(t){ph={say:sayOf(S),cv:snapshot()};mode='photo';mAt=t;shots++;R.M.n++;store();AU.play('shutter');buzz([14,30,14]);R.card='none';R.p.className='k3p back';R.p.textContent='';var me=ph;later(420,function(){if(ph!==me)return;voice(ph.say.map(function(q){return q.t}).join(' '),function(){later(900,function(){if(ph===me)round()})})})}
  g.tap=function(){if(mode==='photo'&&now()-mAt>900&&!R.talk)round()};
  g.frame=function(t,dt){if(mode==='photo'){photo(ph,t,mAt);return}if(Q.length&&t-qt>520){qt=t;run(Q.shift(),t)}
   world(S,t,dt);if(mode==='wait'&&!Q.length&&t-mAt>1500){shoot(t);return}
   var bw=lim(W*.47,150,210),bh=bw*.72;if(M&&mode==='play'&&R.card!=='done')bubble(M,t,dt,W-bw-12,122,bw,bh,W*.44,S.G-S.kh*1.12,(t-tAt-250)/220);
   var hm=hum(t);if(hm>0)for(var i=0;i<3;i++)px(W*.40-16+i*13,S.G-S.kh*1.10-8-hm*6*Math.abs(Math.sin(t/60+i)),7,8,'#ffb300')};
  return g};

 /* ==================== b 引きあげて やってみる ==================== */
 GAME.b=function(){
  var g={},SEA=['#3e95d5','#2f7fc4','#2468ad','#1b5494','#15437c','#103465','#0c2750'],ix=-1,order=[],it=null,mode='',mAt=0,up=0,want=0,mg={y:0,v:0},kp=0,V='',Wk='',help2=null,M=null,S=null,hx=-90,n=0,bw0='',crk=0,say=null,bub=[];
  g.S=function(){return {mode:mode,it:it&&it[0],up:up,v:V,w:Wk,n:n,T:bw0,say:say?say.map(function(q){return q.t}).join(' '):''}};
  function next(){ix++;if(!order.length)order=ix?shuffle(D.B.slice()):D.B.slice();it=order.shift();mode='drop';mAt=now();up=want=0;V=Wk='';help2=null;say=null;hx=-90;M=null;mg.y=-60;bw0=D.bw[ix%D.bw.length];if(R.H){for(var k in D.E)R.cred[k]=cnt(R.H,D.E[k].h);R.H.S.forEach(function(s){R.free[s.i]=1})}paper()}
  g.init=function(){next()};
  g.words=function(){var k=mode==='drop'?it[1][0]:mode==='stuck'?bw0:'';return k?{t:D.E[k].t,g:D.E[k].g}:null};
  g.said=function(){take1({k:mode==='drop'?it[1][0]:bw0,glue:1})};
  g.hear=function(X){lights(tail(X,null));if(mode==='cut'||mode==='show')return;found(X).forEach(take1)};
  function take1(q){var e=q.k?D.E[q.k]:null;R.n++;hush();
   if(e&&e.k==='v'){if(V||mode!=='drop')return;if(it[1].indexOf(q.k)<0){mg.sh=now();AU.play('boing');return}if(!q.glue){mg.sh=now();AU.play('slip');up=Math.max(up,.06);return}V=q.k;said(e.t,e.g,1500,function(){if(mode==='stuck')paper();else if(mode==='crank'){R.card='none';R.p.className='k3p back'}});mode='crank';mAt=now();want=Wk?1:.52;if(Wk)come();return}
   if((e&&e.k==='w'&&q.k!=='myself')||(!e&&q.p==='with')){if(Wk)return;if(e&&!q.glue){AU.play('slip');return}Wk=q.k||'tag';help2={k:q.k,tag:q.w,at:now()};say=null;said(e?e.t:'with '+q.w,[0],1500,function(){if(mode==='drop')paper()});if(V)come()}}
  function come(){help2.at=now();hx=-90;later(560,function(){if(!help2)return;help2.on=now();AU.play('stick',4);buzz([12,20,18]);shake(5);mode='crank';want=1;M=null})}
  function land(t){mode='show';mAt=t;AU.play('splash');later(170,function(){AU.play('show',2)});buzz([20,40,30]);shake(10);part(W*.56,sea(),30,['#fff','#bfe6ff','#7cc4f0'],420,900);n++;R.M.c++;R.M.e[V]=(R.M.e[V]|0)+1;store();
   later(1250,function(){S=blank();S.p=V==='swim'?'sea':V==='drink'?'beach':V==='drive'?'city':'park';S.kx=.5;S.at.p=-9e9;S.hit=1;var q=now();put(S,{k:V},q,1);put(S,help2.k?{k:help2.k}:{k:'',p:'with',w:help2.tag},q+350,1);S.done.p=null;mode='cut';mAt=q;AU.play('zoom');
    say=[{t:D.E[V].t,g:[1,2]},help2.k?{t:D.E[help2.k].t,g:[0]}:{t:'with '+help2.tag,g:[0]}];var me=S;R.card='none';later(900,function(){if(S===me)voice(say.map(function(q){return q.t}).join(' '),function(){later(1300,function(){if(S===me&&mode==='cut')next()})})})})}
  function sea(){return Math.round(H*.36)}
  g.tap=function(){if(mode==='cut'&&now()-mAt>2200&&!R.talk)next()};
  g.frame=function(t,dt){var i,o,sy=sea(),mx=W*.56,kh=lim(sy*.56,62,92),ky=sy-6,kx=W*.27,z=lim(H*.22,78,112);
   if(mode==='cut'){world(S,t,dt);var zz=Math.min(26,W/16),yy=H-26;say.forEach(function(q,j){if(t-mAt<300+j*450)return;var u=Math.min(1,(t-mAt-300-j*450)/120);c.font='900 '+zz+'px "M PLUS Rounded 1c",system-ui,sans-serif';var m=c.measureText(q.t).width+22,y=yy-(say.length-1-j)*(zz+20);px(W/2-m/2-3,y-zz*.75-3,m+6,zz*1.5+6,'#10131f');px(W/2-m/2,y-zz*.75,m*u,zz*1.5,'#ffd23e');txt(q.t,W/2,y+1,zz,'#10131f')});return}
   px(0,0,W,sy,'#a5d1f7');var bg=img('nyc-liberty-pier.png'),bw=Math.max(W*1.25,sy*2.3);o=bw*960/1536;if(rdy(bg))c.drawImage(bg,0,0,1536,556,-(bw-W)*.62,sy-o*556/960,bw,o*556/960);
   for(i=0;i<SEA.length;i++)px(0,sy+(H-sy)*i/SEA.length,W,(H-sy)/SEA.length+1,SEA[i]);for(i=0;i<9;i++)px(((i*61+t/40)%(W+60))-30,sy+3+(i%3)*4,26,3,i%2?'#bfe6ff':'#7cc4f0');px(0,H-20,W,20,'#2b2238');px(0,H-20,W,4,'#4a3a57');
   if(Math.random()<dt*2)bub.push({x:rnd(10,W-10),y:H-24,s:rnd(3,7)});for(i=bub.length-1;i>=0;i--){o=bub[i];o.y-=dt*50;if(o.y<sy+6){bub.splice(i,1);continue}px(o.x,o.y,o.s,o.s,'#7cc4f0')}
   px(0,ky,W*.42,10,'#8a5a32');px(0,ky,W*.42,3,'#b98050');for(i=0;i<5;i++)px(i*W*.1+6,ky+10,8,H-ky,'#5e3c22');
   /* 引く: 1人で半分、だれかと(with)で最後まで。くっついた相手は、同じ力で一緒に引く */
   if(mode==='crank'&&t-crk>230){crk=t;up=Math.min(want,up+.14);kp=1;AU.play('pull',Math.round(up*7));buzz(14);shake(5);part(mx,mg.y+50,6,['#fff','#ffb300','#e8590c'],160,200);if(up>=want){if(want>=1)later(160,function(){if(mode==='crank')land(now())});else{mode='stuck';mAt=t;M=mini(bw0);if(!Wk)tell(D.t.stuck,2600,1);if(R.card!=='done')paper()}}}
   kp*=Math.pow(.02,dt);var st=mode==='stuck'?Math.sin(t/38)*.03:0;
   if(help2&&V){var e=help2.on?1:prog(t,help2.at,540);hx=-60+(kx-kh*.52+60)*ez(e);var hz=(help2.k==='elephant'?1.5:help2.k==='lulu'?.9:.62)*kh;if(help2.tag)tag(help2.tag,hx,ky-18,15,-kp*.2);else if(help2.k==='lulu')spr('room-lulu-idle.png',hx-kp*8,ky,hz,{r:-kp*.22});else pic(help2.k,hx-kp*8,ky-hz*.47-(e<1?Math.abs(Math.sin(e*9))*12:0),hz,{sx:-1,r:-kp*.22})}
   spr('room-king-walk-a.png',kx-kp*10,ky+1,kh,{f:1,r:-kp*.24-st-(mode==='stuck'?.12:0)});if(mode==='stuck'&&(t/260|0)%2){px(kx-kh*.34,ky-kh*.9,5,8,'#bfe6ff');px(kx-kh*.42,ky-kh*.72,5,8,'#bfe6ff')}
   px(W*.38,ky-58,8,58,'#5e3c22');px(W*.38,ky-62,mx-W*.38+5,8,'#8a5a32');px(W*.38,ky-62,mx-W*.38+5,3,'#b98050');px(mx-6,ky-66,13,13,'#10131f');px(mx-3,ky-63,7,7,'#d7dde8');
   var deep=H-58-z*.5,y1=sy+z*.55,ty=(deep+(y1-deep)*up),my=mode==='show'?sy-34:ty-z*.5-44;if(mode==='drop'&&!V)my=deep-z*.5-70;mg.v+=(my-mg.y)*150*dt;mg.v*=Math.pow(.0009,dt);mg.y+=mg.v*dt;
   var hm=hum(t),tr=hm*3*Math.sin(t/16)+(mg.sh&&t-mg.sh<500?Math.sin(t/22)*6:0)+(mode==='stuck'?Math.sin(t/30)*1.5:0),ox=mode==='drop'?Math.sin(t/800)*7:0;
   px(mx-2+tr*.3,ky-54,4,Math.max(0,mg.y-ky+56),kp>.3?'#fff':'#e9dcc0');
   if(mode!=='show'){var oy=V?mg.y+44+z*.5:deep+Math.sin(t/620)*5;pic(it[0],mx+ox+(V?tr*.4:0),oy,z,{col:'#061633',line:'#5fb4e8',r:Math.sin(t/900)*.08});if(!V)txt('?',mx+ox,oy,z*.4,'#bfe6ff');mag(mx,mg.y,5,'#e8590c',tr)}
   else{e=(t-mAt)/1000;var q=Math.min(1,e/.28),c0=1-(1-q)*(1-q),cy=sy+(H*.58-sy)*c0-Math.sin(q*PI)*90,z2=z+(Math.min(W*.5,180)-z)*c0;if(e>.2)for(i=0;i<12;i++){c.save();c.translate(mx-W*.04,cy);c.rotate(i*PI/6+t/2600);px(z2*.62,-5,50+20*Math.sin(t/120+i),10,i%2?'#fff':'#ffd23e');c.restore()}pic(it[0],mx-W*.04,cy,z2,{line:'#10131f',r:q<1?q*2*PI:Math.sin(t/140)*.06});mag(mx,sy-96,4,'#e8590c')}
   if(mode==='stuck'&&M&&!Wk){var w2=lim(W*.44,140,196);bubble(M,t,dt,12,H-w2*.70-12,w2,w2*.70,kx,ky+16,(t-mAt-300)/220)}};
  return g};

 /* ==================== c ルルとクッキー ==================== */
 GAME.c=function(){
  var g={},ci=0,ob='box',O=null,at3='',ck='',ck2='',mv=null,fat=0,ate=0,n3=0,cAt=0,oAt=0,eat2=0,look=0,cb=0,old=null,nolog=0;
  g.S=function(){return {ob:ob,at:at3,ck:ck,ate:ate,n:n3,fat:+fat.toFixed(2),move:!!mv,look:!!look}};
  function G2(){return H*.84}function Lh(){return lim(H*.25,84,118)}
  function ox(){return W*.47}
  function u1(){return lim(H*.0024,.84,1.2)}
  /* 物: 奥の板と手前の板に分けて描く。ルルは、その間に入る */
  var OBJ={
   box:{w:132,h:92,b:function(x,y,s){px(x-66*s,y-92*s,132*s,92*s,'#5e3818');px(x-60*s,y-86*s,120*s,20*s,'#3f2510')},f:function(x,y,s){px(x-69*s,y-69*s,138*s,69*s,'#10131f');px(x-66*s,y-66*s,132*s,63*s,'#d09a58');px(x-66*s,y-66*s,132*s,7*s,'#e8b878');px(x-11*s,y-66*s,22*s,30*s,'#f0d9a8');px(x-84*s,y-74*s,20*s,10*s,'#d09a58');px(x+64*s,y-74*s,20*s,10*s,'#d09a58')}},
   table:{w:186,h:104,b:function(x,y,s){[-74,62].forEach(function(d){px(x+d*s,y-94*s,12*s,82*s,'#5e3c22')})},f:function(x,y,s){px(x-96*s,y-107*s,192*s,24*s,'#10131f');px(x-93*s,y-104*s,186*s,18*s,'#b0703a');px(x-93*s,y-104*s,186*s,6*s,'#d08c50');[-86,72].forEach(function(d){px(x+(d-3)*s,y-86*s,20*s,86*s,'#10131f');px(x+d*s,y-86*s,14*s,83*s,'#8a5a32')})}},
   bed:{w:214,h:72,b:function(x,y,s){px(x-110*s,y-118*s,16*s,118*s,'#10131f');px(x-107*s,y-115*s,10*s,112*s,'#8a5a32');y-=14*s;px(x-96*s,y-60*s,206*s,30*s,'#10131f');px(x-94*s,y-58*s,202*s,26*s,'#f4f1e8');px(x-90*s,y-72*s,48*s,20*s,'#10131f');px(x-87*s,y-69*s,42*s,15*s,'#fff')},f:function(x,y,s){px(x+93*s,y-46*s,18*s,46*s,'#10131f');px(x+96*s,y-46*s,12*s,43*s,'#8a5a32');y-=14*s;px(x-34*s,y-64*s,146*s,38*s,'#10131f');px(x-31*s,y-61*s,140*s,32*s,'#2f6db5');px(x-31*s,y-61*s,140*s,7*s,'#5a93d6');px(x-99*s,y-35*s,212*s,14*s,'#10131f');px(x-96*s,y-32*s,206*s,8*s,'#8a5a32')}},
   car:{w:176,h:112,b:function(){},f:function(x,y,s){pic('car',x,y-62*s,186*s,{sx:-1})}}};
  function ps(p,x,y,s,lh){var o=OBJ[ob],h=lh;   /* ルルの足もと。z: 0=物の奥 1=物の間 2=手前 */
   if(p==='in')return ob==='bed'?{x:x-2*s,y:y-50*s,r:-PI/2,z:1,sx:.72,sy:.95}:ob==='car'?{x:x-4*s,y:y-56*s,z:1,sx:1,sy:1}:{x:x,y:y-8*s,z:1,sx:1,sy:1};
   if(p==='on')return {x:x+(ob==='bed'?40*s:0),y:y-(ob==='box'?68:ob==='table'?104:ob==='bed'?76:104)*s,z:2,sx:1,sy:1};
   if(p==='under')return ob==='table'?{x:x,y:y,z:1,sx:1.12,sy:Math.min(1,82*s/h)}:ob==='bed'?{x:x+6*s,y:y,z:1,sx:1.45,sy:42*s/h}:{x:x,y:y,z:1,sx:1.3,sy:.60,lift:h*.56};
   if(p==='behind')return {x:x+o.w*(ob==='box'?.44:.34)*s,y:y-(ob==='table'?16:12)*s,z:0,sx:.94,sy:.94};
   if(p==='next')return {x:x+(o.w/2)*s+h*.34,y:y,z:2,sx:1,sy:1,r:-.07};
   return {x:x-(o.w/2)*s-h*.55,y:y,z:2,sx:1,sy:1}}
  function cp(p,x,y,s){var o=OBJ[ob],z=42*s;
   if(p==='in')return ob==='bed'?{x:x-50*s,y:y-84*s,z:1,s:z}:ob==='car'?{x:x-4*s,y:y-112*s,z:1,s:z}:{x:x+14*s,y:y-78*s,z:1,s:z};
   if(p==='on')return {x:x-20*s,y:y-(ob==='box'?68:ob==='table'?104:ob==='bed'?76:106)*s-z*.42,z:2,s:z};
   if(p==='under')return ob==='table'?{x:x+6*s,y:y-z*.42,z:1,s:z}:ob==='bed'?{x:x+10*s,y:y-17*s,z:1,s:34*s}:{x:x-26*s,y:y-z*.36,z:2,s:z,lift:z*.8};
   if(p==='behind')return {x:x-o.w*.5*s-4*s,y:y-44*s,z:0,s:z};
   return {x:x+(o.w/2)*s+26*s,y:y-z*.42,z:2,s:z}}
  function deal(){var L=D.C[ci%D.C.length][1].filter(function(p){return p!==at3});ck=L[n3<5&&ob==='box'?0:Math.floor(Math.random()*L.length)];if(ob==='box'&&n3<4)ck=['in','on','under','behind'].filter(function(p){return p!==at3})[0+Math.min(n3,2)]||L[0];cAt=now();look=0;paper();mark()}
  function mark(){if(R.H){R.cred.ob={};R.H.S.forEach(function(s){R.free[s.i]=1});R.cut=R.H.S.length?R.H.S[R.H.S.length-1].i+(R.H.fin?1:0):0;seen=R.H.fin?0:count(R.H).length}else seen=0}
  var seen=0;
  function swap(k){old={k:ob,at:now()};ob=k;ci=D.C.map(function(q){return q[0]}).indexOf(k);oAt=now();at3='';mv=null;nolog=0;later(330,function(){AU.play('drop');shake(9);part(ox(),G2(),12,['#fff','#c9d8a0'],200,500)})}
  g.init=function(){ob=D.C[0][0];oAt=now()-900;at3='';deal()};
  g.words=function(){return ck&&!eat2?{t:D.P[ck].t+' the '+ob,g:ck==='next'?[0,1]:[0]}:null};
  g.said=function(){go(ck,ob)};
  /* 「どこ」+「何の」。同じ文の中で何度言ってもよい */
  function count(X){var o=[];X.S.forEach(function(s){if(s.i<R.cut)return;var A=s.A.map(function(W){var r=[];for(var i=0;i<W.length;i++){var k='';for(var q in D.ch)if(D.ch[q].indexOf(W[i])>=0)k=q;if(!k&&W[i]==='it')k=ob;if(!k)continue;for(var j=i-1;j>=Math.max(0,i-3);j--){var p='';for(var z in D.P)if(D.P[z].h.indexOf(W[j])>=0)p=z;if(p){r.push([p,k]);break}}}
    if(!r.length&&s.fin&&W.length<=2)for(var z in D.P)if(D.P[z].h.indexOf(W[0])>=0)r.push([z,ob]);return r});A.sort(function(a,b){return b.length-a.length});o=o.concat(A[0]||[])});return o}
  g.find=function(X){return count(X)};
  g.hear=function(X){lights(tail(X,null));var L=count(X);if(L.length>seen){var q=L[L.length-1];seen=L.length;go(q[0],q[1])}};
  function go(p,k){if(eat2)return;R.n++;hush();if(k!==ob){swap(k);var want=p;ck2=ck;later(620,function(){var L=D.C[ci][1];if(L.indexOf(ck)<0)ck=L[0];move(want)});return}move(p)}
  function move(p){var L=D.C[ci][1];if(at3===p){look=now();AU.play('boing');return}   /* もうそこにいる */
   if(L.indexOf(p)<0){mv={p:at3,q:p,at:now(),no:1};AU.play('boing');buzz([8,24,8]);later(520,function(){mv=null});return}
   mv={p:at3,q:p,at:now()};AU.play('whoosh');later(430,function(){arrive(p)})}
  function arrive(p){mv=null;at3=p;look=0;AU.play(p==='on'?'drop':p==='in'?'clap':p==='next'?'stick':'snap',2);buzz(16);shake(p==='on'||p==='under'?8:5);part(ox(),G2()-30,8,['#fff','#ffd23e'],160,400);R.M.e[p+ob]=(R.M.e[p+ob]|0)+1;store();cb=now();
   if(p===ck){eat2=now();said(D.P[p].t+' the '+ob,p==='next'?[0,1]:[0],1900,function(){});later(260,function(){AU.play('munch')});later(620,function(){fat=Math.min(.62,fat+.1);n3++;ate++;part(ox(),G2()-60,16,['#c98a4a','#8a5a32','#ffd23e'],240,600)});
    later(1750,function(){eat2=0;R.M.c++;store();if(ate>=3){ate=0;if(fat>=.55){AU.play('burp');shake(10);tell('げふっ',1100,1);fat=0}swap(D.C[(ci+1)%D.C.length][0]);later(700,deal)}else deal()})}
   else{look=now()+200;said(D.P[p].t+' the '+ob,p==='next'?[0,1]:[0],1500)}}
  g.frame=function(t,dt){var y=G2(),s=u1(),x=ox(),lh=Lh(),e,i,hm=hum(t),bg=img('pty-hotel-room.png');
   var bh=y/.80,bw=bh*1.6;px(0,0,W,H,'#aba192');if(rdy(bg))c.drawImage(bg,-bw*.06,y-bh*.80,bw,bh);px(0,y-2,W,H,'#d9cdb8');px(0,y-2,W,4,'#10131f');for(i=0;i<5;i++)px(i*86+20,y+18+(i%2?12:0),32,4,'#c3b59c');
   var ou=prog(t,oAt,330),oy=y-(1-ou*ou)*H;if(old){e=prog(t,old.at,300);if(e>=1)old=null;else{var k0=ob;OBJ[old.k].b(x-e*W,y,s);OBJ[old.k].f(x-e*W,y,s)}}
   var A=ps(at3,x,y,s,lh),L=A;if(mv){e=prog(t,mv.at,430);var Z=mv.no?ps('next',x,y,s,lh):ps(mv.q,x,y,s,lh),q=mv.no?Math.sin(e*PI)*.5:e*e*(3-2*e);L={x:A.x+(Z.x-A.x)*q,y:A.y+(Z.y-A.y)*q-Math.sin(e*PI)*lh*(mv.q==='under'||mv.q==='next'?.25:.95),sx:A.sx+(Z.sx-A.sx)*q,sy:A.sy+(Z.sy-A.sy)*q,r:(A.r||0)+((Z.r||0)-(A.r||0))*q,z:e<.55?Math.max(A.z,mv.p==='behind'?0:2):Z.z,lift:e<.5?(1-e*2)*(A.lift||0):(e*2-1)*(Z.lift||0)}}
   var C0=ck&&!eat2?cp(ck,x,y,s):null,cu=prog(t,cAt,260),li=Math.max(L.lift||0,C0&&C0.lift&&!mv&&at3!=='under'?C0.lift*ez(cu):0),sq=Math.max(0,1-(t-cb)/240)*.16,wb=cb&&t-cb<300?Math.sin((t-cb)/22)*3*(1-(t-cb)/300):0;
   var obj=function(f){c.save();c.translate(x+wb,oy-li);if(li>2&&!L.lift)c.rotate(-.10);c.translate(-x,-oy);OBJ[ob][f](x,oy,s);c.restore()};
   var lulu=function(){var z=L.z,hw=lh*.44*L.sx*(1+fat);L.x=lim(L.x,hw*.9,W-hw*.9);var fx=(1+fat)*L.sx*(1+sq*.6),fy=L.sy*(1-sq*.6),mv2=mv&&!mv.no,nm='room-lulu-idle.png';spr(nm,L.x+hm*2*Math.sin(t/18),L.y+(at3===''&&!mv?-Math.abs(Math.sin(t/340))*4:0),lh,{r:(L.r||0)+(mv2?Math.sin(t/60)*.05:0),sx:fx,sy:fy})},
    cook=function(){if(C0&&ou>=1&&cu>0)pic('cookie',C0.x,C0.y-Math.abs(Math.sin(t/300))*(ck==='on'||ck==='next'?5:2),C0.s*(cu<1?cu*1.3:1),{line:'#fff',r:Math.sin(t/380)*.12})};
   if(C0&&C0.z===0)cook();if(L.z===0)lulu();obj('b');if(C0&&C0.z===1)cook();if(L.z===1)lulu();obj('f');if(C0&&C0.z===2)cook();if(L.z===2)lulu();
   if(look&&t>look&&t-look<1500&&!mv)txt((t/420|0)%2?'?':'…',L.x+lh*.38,L.y-lh*1.02*L.sy,30,'#fff','#10131f');
   if(eat2&&t-eat2>200&&t-eat2<1500)pic('heart',L.x+Math.sin(t/120)*6,L.y-lh*1.1*L.sy-(t-eat2)*.03,30);
   if(hm>0&&!mv)for(i=0;i<3;i++)px(L.x-16+i*13,L.y-lh*L.sy*1.1-10-hm*6*Math.abs(Math.sin(t/60+i)),7,8,'#ffb300')};
  return g};

 function end(){var r=R;R=null;if(!r)return;R=r;micOff();clearTimeout(r.tt);clearTimeout(r.rt);clearTimeout(r.pt);R=null;AU.rest();try{r.cv.remove();r.w.remove()}catch(e){}$('sceneView').classList.remove('sk3');luTalk=false;spSay=false}
 self.stop=end;
 window.addEventListener('resize',function(){if(on())fit()});
 self.state=function(){return R?{k:R.k,g:R.g.S(),rec:!!R.rec,opens:R.opens,talk:R.talk,fing:R.fing,n:R.n,helped:R.helped|0,hinted:R.hinted,flips:R.flips|0,card:R.card,win:R.w.hidden?'':R.wp.textContent,paper:R.card==='back'||!R.W?'':R.W.B.map(function(b){return b.textContent}).join(' '),want:(R.g.words()||{}).t||'',lit:R.W?R.W.B.map(function(b){return b.classList.contains('on')?1:0}).join(''):'',M:R.M}:null};
 self._={R:function(){return R},think:THINK,wait:LONG};
 return self})();
