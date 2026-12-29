/* ===== くっつき方(キング 2026-12-29。試作: まだどの場面からも呼んでいない) =====
   声が磁石。前置詞(接着剤)と物が、声に引かれてカチャッとくっつき、塊になって文のうしろに1両ずつつながる。終わりはない(出たい時に ◀)。
   1両の流れ: ①引く  場に 物2〜3 と 前置詞3〜4 が浮いている。"with my dog" と言うと with が my dog へ飛んで、くっつく。何通りもくっつき、くっつけた物で上の場面が変わる
              ②言う  いま伸びた文を頭から言う。聞こえた車両から光る。光っていない車両だけ言えばよい。2回で足りなければルルが言って次へ
              ひと息で文ごと言えたら(I go for a walk with my dog)、①と②が1回で終わり、大きくくっつく
   返り方は3つ: くっつく / はじく(ふつう言わない組: in Sundays) / すべる(意味は通るが、ふつうは言わない組・人によって違う組)。×・点数・残り回数は出さない。
     はじかれた前置詞は、合う前置詞を玉突きで物のそばへ寄せる。前置詞なしで言うと、物は文の先まで来て、すべって戻る(のりが無い)。home・shopping は、そのままくっつく
   待つと、合う2つが引き合う。何度もくっつけた組ほど、引き合い始めるのが遅い
   声で選ぶ。指で動かせるのは、話せないモードと、マイクが使えない時だけ(引っぱると磁石の手ざわり。言う代わりに文をなぞる)
   決まり: 外へ通信しない。AIを使わない。残すのは kanpe-stick-v1(くっつけた塊の番号と回数)だけで、声と文は残さない。並べる順番は選ばせない(文は自分で伸びる)
   使い方: STICK.start(cb)。表は stick1229_data.py、絵は stick1229_art.py、恒常テスト tests/test_stick1229.py */
var STICK=(function(){
 var D=/*STICK*/null,KEY='kanpe-stick-v1',R=null,self={},PI=Math.PI;
 function $(i){return document.getElementById(i)}
 function on(){return !!(R&&G.scene===R.S&&G.view==='scene')}
 function now(){return performance.now()}
 function rnd(a,b){return a+Math.random()*(b-a)}
 self.on=on;self.D=function(){return D};
 /* ---------- 記録(スマホの中だけ): c=塊→回数, r=文→回数, n=くっつけた数 ---------- */
 function load(){try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&o.v===1)return {v:1,c:o.c||{},r:o.r||{},n:o.n|0}}catch(e){}return {v:1,c:{},r:{},n:0}}
 function store(){try{localStorage.setItem(KEY,JSON.stringify(R.M))}catch(e){}}
 self.clear=function(){try{localStorage.removeItem(KEY)}catch(e){}};
 function txt(g,k){return (g?g+' ':'')+D.T[k].t}

 /* ---------- 聞き取り: 聞こえた文 → どの物に、どの前置詞か ---------- */
 var FIX=[[/\btogo\b/g,'to go'],[/\binline\b/g,'in line'],[/\bonline\b/g,'on line'],[/\b(embed|inbed)\b/g,'in bed'],[/\bmy self\b/g,'myself'],[/\bbe four\b/g,'before'],[/\ba long\b/g,'along'],[/\binfront\b/g,'in front']],
     DET={a:1,an:1,the:1,my:1,your:1,our:1,his:1,some:1,this:1,that:1,his:1,to:0};
 function norm(t){t=' '+String(t).toLowerCase().replace(/[’‘`]/g,"'").replace(/é/g,'e').replace(/[^a-z0-9' ]+/g,' ')+' ';FIX.forEach(function(f){t=t.replace(f[0],f[1])});return t.split(/\s+/).filter(Boolean)}
 function lev1(a,b){if(a===b)return true;if(Math.abs(a.length-b.length)>1||Math.min(a.length,b.length)<4)return false;var i=0,j=0,e=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++}else{if(++e>1)return false;if(a.length>b.length)i++;else if(b.length>a.length)j++;else{i++;j++}}}return e+(a.length-i)+(b.length-j)<=1}
 function hit(k,w){return D.T[k].h.some(function(h){return h.normalize?lev1(h.normalize('NFD').replace(/[\u0300-\u036f]/g,''),w):lev1(h,w)})}
 function full(k,w){return D.T[k].h.indexOf(w)>=0}
 function gl(g,W,j){   /* W[..j] が前置詞 g で終わっているか → 始まりの位置+1、ちがえば0 */
  var a=g.split(' '),i,k=j-a.length+1;if(k<0)return 0;for(i=0;i<a.length;i++){var h=D.hear[a[i]]||[a[i]];if(h.indexOf(W[k+i])<0)return 0}return k+1}
 function kind(st,g,k){var x=st.T.filter(function(q){return q.k===k})[0];if(!x)return null;if(!g)return st.own===k?'ok':'bare';return x.ok.indexOf(g)>=0?'ok':x.soft.indexOf(g)>=0?'soft':'no'}
 function known(w){return Object.keys(D.hear).some(function(g){return D.hear[g].indexOf(w)>=0})}
 /* → {k:物, g:前置詞, c:'ok'|'soft'|'no'|'bare'} / {g} だけ(前置詞だけ聞こえた) / null */
 self.parse=function(st,text,fin){
  var W=norm(text),GL=st.glue.slice().sort(function(a,b){return b.split(' ').length-a.split(' ').length}),best=null,RK={ok:4,soft:2,no:1,bare:3},j,i;
  if(st.T.some(function(x){return x.k==='night'}))W=[].concat.apply([],W.map(function(w){return w==='tonight'?['at','night']:[w]}));
  if(st.T.some(function(x){return x.k==='noon'}))W=[].concat.apply([],W.map(function(w){return w==='afternoon'?['at','noon']:[w]}));
  st.T.forEach(function(x){var own={};norm(D.T[x.k].t).forEach(function(w){own[w]=1});
   for(i=W.length-1;i>=0;i--){if(!hit(x.k,W[i]))continue;if(!full(x.k,W[i])&&st.T.some(function(q){return q!==x&&full(q.k,W[i])}))continue;   /* room と roof のように似た語: ぴったりのほうを取る */
    j=i-1;while(j>=0&&(own[W[j]]||DET[W[j]]))j--;
    var g='',s=0,look=function(){return GL.some(function(q){s=gl(q,W,j);if(s)g=q;return !!s})};
    if(!look()&&j>0&&!known(W[j])&&!st.T.some(function(q){return hit(q.k,W[j])})){j--;while(j>=0&&DET[W[j]])j--;if(!look())j=i-1}   /* for a long walk: 間に1語はさんでも、くっつく */
    if(!g&&j>=0){var other=Object.keys(D.hear).concat(['in front of','forward to']).filter(function(q){return st.glue.indexOf(q)<0&&gl(q,W,j)})[0];if(other)continue}   /* 場に浮いていない前置詞: 何も起こさない */
    var c=kind(st,g,x.k);if(!best||RK[c]>RK[best.c])best={k:x.k,g:g,c:c,at:s?s-1:i};break}});
  if(best)return best;
  if(fin){   /* 地名は言い方が違っても通す: 前置詞のあとに知らない語が続けば、その地名 */
   for(i=W.length-1;i>0;i--){for(var n=0;n<st.T.length;n++){var x=st.T[n];if(!D.T[x.k].nm)continue;for(var m=0;m<x.ok.length;m++)if(gl(x.ok[m],W,i-1)&&!DET[W[i]])return {k:x.k,g:x.ok[m],c:'ok',at:i-1}}}}
  if(W.length&&W.length<=3){var o='';GL.some(function(q){if(gl(q,W,W.length-1))o=q;return !!o});if(o)return {g:o}}
  return null};
 function pick(st,A,fin){var r=null;A.forEach(function(t){var p=self.parse(st,t,fin);if(p&&(!r||(p.c==='ok'&&r.c!=='ok')||(p.k&&!r.k))){r=p;r.t=t}});return r}
 self.pick=pick;
 /* 車両が聞こえたか。head=はじめの車両は動詞などの語、ほかは物の語。地名は、ほかに何か聞こえていればよい */
 function heard(c,W){if(!W.length)return false;if(c.nm)return true;if(c.k)return W.some(function(w){return hit(c.k,w)});var a=norm(c.t).filter(function(w){return !/^(i|i'm|a|i've|let's|been)$/.test(w)});return a.some(function(w){return W.some(function(h){return lev1(w,h)||h===w.replace(/ing$/,'')})})||(c.t==='I go'&&W.indexOf('gonna')>=0)}

 /* ---------- 音(ぜんぶこのページの中で作る) ---------- */
 var AU=(function(){var A=null,out,mus,noise,lay=[],tm=null,step=0,next=0,duck=0,lv=0,key=0,on1=true;
  function ok(){try{on1=localStorage.getItem('kd_snd')!=='off'}catch(e){}return on1}
  function boot(){if(!ok())return false;if(!A){var K=window.AudioContext||window.webkitAudioContext;if(!K)return false;try{A=new K({latencyHint:'interactive'})}catch(e){return false}
    out=A.createGain();out.gain.value=.55;var c=A.createDynamicsCompressor();c.threshold.value=-12;c.ratio.value=6;out.connect(c);c.connect(A.destination);
    mus=A.createGain();mus.gain.value=.0001;mus.connect(out);for(var i=0;i<5;i++){var g=A.createGain();g.gain.value=.0001;g.connect(mus);lay.push(g)}
    noise=A.createBuffer(1,A.sampleRate*.3|0,A.sampleRate);var d=noise.getChannelData(0);for(i=0;i<d.length;i++)d[i]=Math.random()*2-1}
   if(A.state!=='running')try{A.resume().catch(function(){})}catch(e){}return true}
  function env(t,g,a,d,to){var e=A.createGain();e.gain.setValueAtTime(.0001,t);e.gain.linearRampToValueAtTime(g,t+a);e.gain.exponentialRampToValueAtTime(.0001,t+a+d);e.connect(to||out);return e}
  function osc(ty,f0,f1,t,g,a,d,to){var o=A.createOscillator();o.type=ty;o.frequency.setValueAtTime(f0,t);if(f1!==f0)o.frequency.exponentialRampToValueAtTime(f1,t+a+d*.7);o.connect(env(t,g,a,d,to));o.start(t);o.stop(t+a+d+.05)}
  function hit(f,q,t,g,d,to){var s=A.createBufferSource(),b=A.createBiquadFilter();s.buffer=noise;b.type='bandpass';b.frequency.value=f;b.Q.value=q;s.connect(b);b.connect(env(t,g,.001,d,to));s.start(t);s.stop(t+d+.03)}
  function hz(m){return 440*Math.pow(2,(m-69)/12)}
  var PENT=[60,62,64,67,69,72,74,76,79,81];
  function up(n){return hz(PENT[Math.min(PENT.length-1,n)]+key)}
  var FX={
   snap:function(t){   /* カチャッ: 地球儀のパズルで決まった音と同じ作り(キング 2026-12-26) */
     hit(3100,1.3,t,2.2,.007);hit(1700,2.4,t+.001,2.0,.016);osc('triangle',1150,760,t,.20,.001,.018);hit(2300,1.4,t+.055,2.8,.009);hit(1050,2.0,t+.056,3.8,.026);osc('triangle',820,470,t+.055,.46,.001,.034);osc('sine',230,110,t+.056,.66,.001,.075)},
   join:function(t,n){FX.snap(t);osc('sine',140,62,t+.05,.8,.002,.16);osc('triangle',up(n),up(n),t+.06,.26,.004,.34);osc('sine',up(n)*2,up(n)*2,t+.06,.08,.004,.24)},   /* 文につながる: 車両が増えるほど、音が上がる */
   big:function(t,n){FX.join(t,n);[2,4,6].forEach(function(k,i){osc('triangle',up(n+k),up(n+k),t+.10+i*.05,.16,.004,.4)});osc('sine',90,40,t+.05,.9,.002,.3)},
   lift:function(t){osc('sine',240,420,t,.12,.01,.07)},
   boing:function(t){osc('sine',150,310,t,.62,.004,.10);osc('sine',300,190,t+.09,.4,.01,.16);osc('sine',210,250,t+.2,.12,.01,.14)},   /* 同じ極どうし: ぽよん(ブザーにしない) */
   slip:function(t){osc('sine',520,260,t,.3,.02,.18)},
   lit:function(t,n){osc('triangle',up(n+2),up(n+2),t,.34,.003,.16);hit(900,3,t,.8,.02)},
   go:function(t,n){[0,2,4,5].forEach(function(k,i){osc('triangle',up(k),up(k),t+i*.07,.2,.004,.5);osc('sine',up(k)/2,up(k)/2,t+i*.07,.16,.004,.6)});osc('sine',70,180,t+.1,.3,.2,.5)},
   crunch:function(t){for(var i=0;i<5;i++)FX.snap(t+i*.07);[0,2,4,5,7].forEach(function(k,i){osc('triangle',up(k),up(k),t+.4+i*.08,.24,.004,.7)})}};
  /* 伴奏: 車両が増えるたびに楽器が1つ増える。1=低い音 2=和音 3=木の打楽器 4=かけあい 5=高い歌。3kHzより上はほとんど使わない */
  var CH=[[48,55,64,67],[45,52,60,64],[41,48,57,60],[43,50,59,62]],MEL=[72,0,76,74,0,72,69,0,67,0,69,72,0,74,0,0];
  function bar(s,t){var c=CH[(s>>4)%4],q=s%16,k=key;
   if(q===0||q===6||q===10)osc('triangle',hz(c[0]+k),hz(c[0]+k),t,.42,.006,.24,lay[0]);
   if(q%4===2)c.slice(1).forEach(function(m){osc('triangle',hz(m+k),hz(m+k),t,.09,.005,.18,lay[1])});
   if(q%2===0)hit(q%8===4?700:420,6,t,q%8===4?1.3:.6,.03,lay[2]);
   if(q===3||q===7||q===11||q===14)osc('sine',hz(c[(q%3)+1]+12+k),hz(c[(q%3)+1]+12+k),t,.14,.005,.2,lay[3]);
   var m=MEL[(q+((s>>4)%2)*5)%16];if(m)osc('triangle',hz(m+k),hz(m+k),t,.12,.01,.26,lay[4])}
  function tick(){if(!A||A.state!=='running')return;if(next<A.currentTime)next=A.currentTime+.05;while(next<A.currentTime+.15){if(!duck)bar(step,next);step++;next+=60/104/4}}
  function ramp(g,v,s){var t=A.currentTime,c=g.gain.value;try{g.gain.cancelScheduledValues(t);g.gain.setValueAtTime(Math.max(.0001,c),t);g.gain.linearRampToValueAtTime(Math.max(.0001,v),t+s)}catch(e){g.gain.value=v}}
  return {boot:boot,start:function(){if(!boot())return;if(!tm)tm=setInterval(tick,50);this.level(0)},
   stop:function(){clearInterval(tm);tm=null;if(A){ramp(mus,0,.2);var a=A;setTimeout(function(){if(!tm)try{a.suspend()}catch(e){}},400)}},
   play:function(n,v){if(!ok()||!A||A.state!=='running')return;FX[n](A.currentTime+.002,v||0)},
   level:function(n){lv=n;if(A)lay.forEach(function(g,i){ramp(g,i<=n?1:0,.12)})},
   key:function(){key=(key+5)%12;if(key>7)key-=12},
   /* マイクの間は 0.18秒でなめらかに消し(聞き取りに音を混ぜない)、閉じたら 0.12秒で戻す。声の間は小さく */
   mic:function(f){duck=f?1:0;if(A)ramp(mus,f?0:.75,f?.18:.12)},talk:function(f){if(A&&!duck)ramp(mus,f?.3:.75,.12)},st:function(){return {duck:duck,lv:lv,on:!!(A&&A.state==='running'),mus:A?mus.gain.value:0}}}})();
 self.AU=AU;
 function buzz(p){try{if(navigator.vibrate)navigator.vibrate(p)}catch(e){}}

 /* ---------- 画面: 形は本編のまま(上の絵・黒い窓・カンペの紙・ヘルプ・マイク)。紙の中だけが、くっつく場になる ---------- */
 var CSS='.skc{flex:1;min-height:0;position:relative;box-sizing:border-box;background:var(--paper);color:var(--ink);border:3px solid var(--brown);border-radius:10px;overflow:hidden;touch-action:none;-webkit-user-select:none;user-select:none}.skc .lab{position:absolute;top:5px;right:10px;font-size:11px;color:#8a7b55;font-weight:800;letter-spacing:.06em}'
  +'.skt{position:absolute;left:8px;right:8px;top:22px;display:flex;flex-wrap:wrap;gap:7px 0;align-items:center;font-weight:900;font-size:24px;line-height:1.15;z-index:2;transition:transform .5s cubic-bezier(.5,-.3,.9,.5)}.skc.say .skt{bottom:8px;align-content:center}.skt.go{transform:translateX(130%)}'
  +'.skcar{display:flex;gap:.26em;align-items:center;white-space:nowrap;border:3px solid #3a2a1a;border-radius:6px;padding:.16em .36em;background:#fffdf4;color:#6b6552;position:relative;margin-right:9px}.skcar:not(:last-child):after{content:"";position:absolute;right:-12px;top:50%;width:9px;height:8px;margin-top:-4px;background:#3a2a1a}.skcar .g{color:#b07a3c}.skcar.on{background:#ffe27a;color:#10131f}.skcar.on .g{color:#c2410c}.skcar.on .g.q{color:#b07a3c}.skcar.in{animation:skin .26s cubic-bezier(.2,1.6,.4,1)}.skt.weld .skcar{border-color:#c2410c;background:#ffd23e}.skt.weld .skcar:after{background:#c2410c}'
  +'@keyframes skin{0%{transform:translateX(34px) scale(1.25,.8)}45%{transform:translateX(-5px) scale(.92,1.12)}100%{transform:none}}'
  +'.skf{position:absolute;left:0;right:0;bottom:0;top:0;transition:opacity .15s}.skc.say .skf{opacity:0;pointer-events:none}'
  +'.skp{position:absolute;left:0;top:0;margin:0;font:inherit;font-weight:900;white-space:nowrap;cursor:pointer;touch-action:none;will-change:transform;padding:0;box-sizing:border-box}'
  +'.skp.t{background:#fffdf4;border:3px solid #3a2a1a;border-radius:8px;box-shadow:0 4px 0 #3a2a1a;color:#10131f;font-size:16px;line-height:1.1;padding:4px 8px 5px;display:flex;flex-direction:column;align-items:center;gap:1px}.skf.low .skp.t{flex-direction:row;gap:5px;font-size:15px;padding:3px 7px}.skp i,.skfly{display:block;width:44px;height:44px;background-repeat:no-repeat;image-rendering:pixelated;flex:none;pointer-events:none}.skf.low .skp i{width:32px;height:32px}'
  +'.skp.g{background:#e8590c;color:#fff;border:3px solid #3a2a1a;border-right-width:3px;border-radius:19px 4px 4px 19px;box-shadow:0 4px 0 #3a2a1a;font-size:21px;line-height:1;padding:10px 7px 11px 13px;min-width:46px;min-height:45px;text-align:center}.skp.g:before,.skp.g:after{content:"";position:absolute;right:-14px;width:15px;height:15px;box-sizing:border-box;border:3px solid #3a2a1a;border-left:0;background:linear-gradient(90deg,#e8590c 5px,#fff 5px)}.skp.g:before{top:-3px}.skp.g:after{bottom:-3px;box-shadow:0 4px 0 #3a2a1a}'   /* 前置詞=横向きのU字の磁石。右の2本の足で、うしろに来る物をつかむ */
  +'.skc.tiny:not(.say) .skt{flex-wrap:nowrap;top:18px}.skc.tiny .skcar{padding:.1em .3em}.skf.tiny .skp.t{font-size:14px;padding:1px 5px 2px;box-shadow:0 3px 0 #3a2a1a;gap:3px}.skf.tiny .skp i{width:26px;height:26px}.skf.tiny .skp.g{font-size:18px;min-height:36px;padding:6px 6px 7px 11px;box-shadow:0 3px 0 #3a2a1a}.skf.tiny .skp.g:before,.skf.tiny .skp.g:after{height:12px}'   /* 低い画面: 文は1行で、頭のほうが左へかくれる */
  +'.skp.near,.skcar.nx{outline:3px solid #ffb300;outline-offset:2px}.skp.hold{outline:4px solid #ffb300;outline-offset:2px}.skp:focus-visible{outline:3px solid #1f4e9a}'
  +'.skz{position:absolute;left:0;top:0;width:18px;height:5px;background:#ffb300;z-index:7;pointer-events:none}.skz.no{background:#2f6db5}'
  +'.skfly{position:fixed;z-index:80;left:0;top:0}.skov{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:2;image-rendering:pixelated}'
  +'.skc.jolt{animation:skj .16s linear}.skc.jolt2{animation:skj2 .3s linear}@keyframes skj{30%{transform:translate(3px,2px)}70%{transform:translate(-2px,-1px)}}@keyframes skj2{15%{transform:translate(6px,4px)}35%{transform:translate(-5px,-3px)}60%{transform:translate(4px,-2px)}80%{transform:translate(-2px,1px)}}@media (prefers-reduced-motion:reduce){.skc.jolt,.skc.jolt2,.skcar.in{animation:none}}';
 var STRIP=null,Z=44;
 function css(){if($('sk1229css'))return;var s=el('style');s.id='sk1229css';s.textContent=CSS;document.head.appendChild(s)}
 function strip(){if(!STRIP){STRIP=new Image();STRIP.src=ARTBASE+'stick1229-items.png'}return STRIP}
 function pic(e,k,z){e.style.backgroundImage='url('+ARTBASE+'stick1229-items.png)';e.style.backgroundSize=(D.pics.length*z)+'px '+z+'px';e.style.backgroundPosition=(-D.pics.indexOf(D.T[k].p)*z)+'px 0'}

 /* 上の場面: 本編の絵の置き方をそのまま使い、店員など話し相手だけ外した写し(sk_…)を作る。要る絵が全部読めてから切りかえる(読めるまで、前の場面のまま) */
 function art(w){var id='sk_'+w,c=ART[w],o,d,k;if(ART[id]||!c)return id;o={};for(k in c)o[k]=c[k];if(c.dep){d={};for(k in c.dep)d[k]=c.dep[k];d.npcS={};delete d.clerk;o.dep=d}o.npcS={};ART[id]=o;return id}
 function need(w){var c=ART[art(w)],L,i,ok=true;if(!c)return true;L=[c.bg];['king-idle','lulu-idle','king-walk-a','king-walk-b','lulu-walk-a','lulu-walk-b','lulu-walk-c'].forEach(function(n){L.push((c.cast||(c.big2?'room':c.mode))+'-'+n+'.png')});
  artExtra(c).forEach(function(n){L.push(artNpcSrc(n))});if(c.dep)L=L.concat(artDepImgs(c.dep));(c.strips||[]).forEach(function(q){L.push(artStripSrc(q))});(c.ovl||[]).forEach(function(q){[q.img,q.mask].forEach(function(n){if(n)L.push(n)})});(c.mot||[]).forEach(function(q){if(q.img)L.push(q.img)});
  for(i=0;i<L.length;i++){var im=artImg(L[i]);if(!im.bad&&!artOKimg(im))ok=false}return ok}
 var aid=artIdFor;artIdFor=function(S){var a=S&&S.d&&S.d.skArt;return a&&ART[a]?a:aid(S)};
 self.start=function(cb){
  G.sid++;clearTimers();stopSay();try{Snd.go(G.snd=null)}catch(e){}resetOUT();css();strip();G.clar=null;G.ack=null;
  var d={id:'stick',bg:'nroom',who:'Lulu',sp:null,hero:'blue',lulu:'plain',nogold:1,ev:1,story:1,skArt:art(D.R[0].w0),lines:[],inter:[],intro:''},pl={id:'stick',name:'',v:[]};
  G.scene={id:'stick',vid:'stick',pl:pl,d:d,turns:[],words:[],pitch:1.35,from:null,anim:null,lastSp:null,tables:null};
  speaker=null;applyCtx({bg:d.bg,who:'Lulu',sp:null,hero:'blue',lulu:'plain',gold:0});cam=0;spX=360;spSay=false;luTalk=false;
  G.view='scene';G.ti=0;G.tries=0;$('mapView').hidden=true;$('sceneView').hidden=false;try{$('boothView').hidden=true}catch(e){}
  clearPanel();setMsgInstant('','');$('tapHint').textContent='';G.phase='inter';
  R={S:G.scene,sid:G.sid,cb:cb,M:load(),P:[],run:0,last:[],bag:[],bub:[],fl:0,mode:'',heat:0,part:[],w:'',fx:'',t0:now(),ov:null};
  R.bag=[];for(var i=0;i<R.M.n%12;i++)R.bag.push(null);   /* 前に遊んだ続き: 磁石にぶらさがっている物(絵は忘れているので、くっついた塊から選ぶ) */
  var kn=Object.keys(R.M.c);R.bag=R.bag.map(function(_,i){var q=kn[(i*7)%Math.max(1,kn.length)]||'';return q.split('|')[1]||'dog'}).filter(function(k){return D.T[k]});
  build();AU.boot();AU.start();loop();world(D.R[0].w0);var w8=now();(function go(){if(!R||!on())return;if(R.w||now()-w8>6000)nextTrain();else later(120,go)})();return R};
 function fing(){return !SR||!!PREF.silent||!!(R&&R.nomic)}
 function build(){
  clearPanel();var c=el('div','skc');c.appendChild(el('span','lab','カンペ'));R.t=el('div','skt');R.t.setAttribute('lang','en');R.f=el('div','skf');R.f.setAttribute('lang','en');c.appendChild(R.f);c.appendChild(R.t);panel.appendChild(c);R.c=c;
  var h=el('button','btn help','ヘルプ');h.type='button';h.addEventListener('click',help);panel.appendChild(h);
  var row=el('div','row microw mic211row');row.style.minHeight='0';row.style.display='flex';R.mic=el('button','btn','');R.mic.type='button';R.mic.setAttribute('aria-label','Speak');R.mic.style.display='none';row.appendChild(R.mic);panel.appendChild(row);
  R.mic.addEventListener('click',function(){if(!on()||fing())return;R.quiet=0;micOff();later(120,listen)});MICFAB.bind(fing()?null:R.mic);
  var st=document.querySelector('#sceneView .stage'),old=st.querySelector('.skov');if(old)old.remove();R.ov=el('canvas','skov');st.insertBefore(R.ov,$('exitBtn'));
  c.addEventListener('pointerdown',down);c.addEventListener('pointermove',move);c.addEventListener('pointerup',upp);c.addEventListener('pointercancel',upp);R.fing=fing()}
 function mode(m){R.mode=m;R.c.classList.toggle('say',m==='say');fit()}
 /* 文の大きさ: 言う時は紙いっぱい、引く時は上に小さく。1両が横にはみ出す時と、下にはみ出す時は小さくする */
 function fit(){var say=R.mode==='say',H=R.c.clientHeight,tiny=H<262;R.c.classList.toggle('tiny',tiny);R.f.classList.toggle('tiny',tiny);R.t.style.marginLeft='';
  if(tiny&&!say){R.t.style.fontSize='17px';var l=R.t.lastElementChild,ov=l?l.offsetLeft+l.offsetWidth+6-R.t.clientWidth:0;if(ov>0)R.t.style.marginLeft=-ov+'px';R.top=l?18+l.offsetHeight+7:26;return}
  var mx=say?H-34:Math.min(H*.42,130),s=say?40:25,W=R.t.clientWidth-14;if(!W)return;
  for(;s>13;s--){R.t.style.fontSize=s+'px';var o=0,i,C=R.t.children;for(i=0;i<C.length;i++)if(C[i].offsetWidth>W)o=1;if(!o){var b=C.length?C[C.length-1].offsetTop+C[C.length-1].offsetHeight-C[0].offsetTop:0;if(b<=mx)break}}
  R.top=say?0:(R.t.children.length?R.t.children[R.t.children.length-1].offsetTop+R.t.children[R.t.children.length-1].offsetHeight+24:30)}
 function car(t,k,g){var e=el('span','skcar'),c={t:t,k:k||'',g:g||'',e:e,on:0,W:[],nm:k&&D.T[k].nm?1:0};
  if(g)g.split(' ').forEach(function(w){var s=el('span','g',w);e.appendChild(s);c.W.push(s)});(g?D.T[k].t:t).split(' ').forEach(function(w){var s=el('span','',w);e.appendChild(s);c.W.push(s)});return c}
 function light(c,quiet){if(c.on)return;c.on=1;c.e.classList.add('on');if(!quiet){AU.play('lit',R.C.indexOf(c));var r=c.e.getBoundingClientRect();}}
 function msg(t){setMsg(t,'Lulu')}
 function luSay(t,cb){var d=0,s=R;function f(){if(d)return;d=1;luTalk=false;spSay=false;AU.talk(0);if(R===s&&on()&&cb)cb()}luTalk=true;spSay=true;AU.talk(1);sayLulu(t,.95,1.35,gd(f));later(1200+t.length*110,f)}
 function model(t,cb,who){var d=0,s=R;function f(){if(d)return;d=1;AU.talk(0);if(R===s&&on()&&cb)cb()}AU.talk(1);(who==='l'?sayLulu:sayD)(t,.95,who==='l'?1.35:1,gd(f));later(900+t.length*110,f)}

 /* ---------- 文を1つ始める ---------- */
 function choose(){var i;if(R.nx){i=D.R.filter(function(t){return t.k===R.nx})[0];if(i)return i}for(i=0;i<D.R.length;i++)if(!R.M.r[D.R[i].k])return D.R[i];var A=D.R.filter(function(t){return R.last.indexOf(t.k)<0});return A[Math.floor(Math.random()*A.length)]}
 function nextTrain(){if(!on())return;var t=choose(),n=R.M.r[t.k]|0;R.T=t;R.i=-1;R.got=[];R.fx='';R.max=n||R.nx?t.S.length:t.first;R.nx='';R.done1=0;R.bub=[];R.last.push(t.k);if(R.last.length>5)R.last.shift();
  R.t.style.transition='none';R.t.classList.remove('go','weld');R.t.textContent='';void R.t.offsetWidth;R.t.style.transition='';R.C=[car(t.head)];R.t.appendChild(R.C[0].e);R.C[0].e.classList.add('in');AU.level(0);AU.play('lift');
  world(t.w0);msg(t.q);mode('pull');clearField();
  var first=!R.M.n&&!R.run;R.run++;field();
  luSay(t.q,function(){if(first)demo();else pull()})}
 function step(){return R.st}
 function field(){   /* 次の場を出す。条件に合わない物は出さない。物が無い場は飛ばす */
  var t=R.T,s;do{R.i++;s=t.S[R.i];if(!s||R.done1>=R.max)return false;R.st={ask:s.ask,glue:s.glue,own:s.own,T:s.T.filter(function(x){return !x.cond||(x.cond.charAt(0)==='!'?R.got.indexOf(x.cond.slice(1))<0:R.got.indexOf(x.cond)>=0)})}}while(!R.st.T.length);
  R.try=0;R.quiet=0;R.bare={};R.held='';R.miss=0;clearField();fit();
  var T=shuffle(R.st.T.slice()),g=shuffle(R.st.glue.slice());T.forEach(function(x){piece('t',x.k)});g.forEach(function(x){piece('g',x)});place();
  R.st.T.forEach(function(x){warm(D.T[x.k].w)});R.t1=now();R.pull=null;return true}
 /* 次に出るかもしれない場面の絵を、先に読んでおく(くっついた瞬間に変わるように) */
 function warm(w){if(w)need(w)}
 function clearField(){R.P.forEach(function(p){p.e.remove()});R.P=[]}
 function piece(ty,k){var e=el('button','skp '+ty),p={ty:ty,k:k,e:e,x:0,y:0,vx:0,vy:0,r:0,vr:0,sc:0,ph:rnd(0,6)};e.type='button';if(ty==='t'){var i=el('i');e.appendChild(i);e.appendChild(el('span','',D.T[k].t))}else e.textContent=k;e.setAttribute('aria-label',ty==='t'?D.T[k].t:k);e.__p=p;
  e.addEventListener('click',function(ev){if(ev.detail===0&&fing()&&on())tapped(p)});   /* キーボードで選ぶ時 */
  R.f.appendChild(e);R.P.push(p);return p}
 function place(){   /* 浮く場所: 物は上の段、前置詞は下の段。少しずつ高さをずらす */
  var W=R.c.clientWidth,H=R.c.clientHeight,top=R.top,tiny=H<262,low=tiny||H-top<190;R.f.classList.toggle('low',low);Z=tiny?26:low?32:44;
  R.P.forEach(function(p){if(p.ty==='t')pic(p.e.firstChild,p.k,Z);p.w=p.e.offsetWidth+(p.ty==='g'?13:0);p.h=p.e.offsetHeight});R.free=now()+650;
  [['t',top,(H-top)*.56],['g',top+(H-top)*.58,(H-top)*.4]].forEach(function(q){var L=R.P.filter(function(p){return p.ty===q[0]}),sum=L.reduce(function(a,p){return a+p.w},0),rows=[L];if(sum+8*(L.length+1)>W){rows=[L.slice(0,Math.ceil(L.length/2)),L.slice(Math.ceil(L.length/2))]}
   rows.forEach(function(L,ri){var s=L.reduce(function(a,p){return a+p.w},0),gap=(W-s)/(L.length+1),x=gap,rh=q[2]/rows.length;L.forEach(function(p,i){p.hx=x+p.w/2;p.hy=Math.min(H-p.h/2-8,Math.max(top+p.h/2,q[1]+rh*(ri+.5)+((i%2)?1:-1)*Math.min(9,Math.max(0,(rh-p.h)/2))));p.x=p.hx+rnd(-20,20);p.y=H+60+rnd(0,40);x+=p.w+gap})})})}
 function P(ty,k){return R.P.filter(function(p){return p.ty===ty&&p.k===k})[0]}

 /* ---------- 動き(1コマずつ)。家=浮く場所へのばね + ゆらぎ + おしあい ---------- */
 function loop(){var me=R,lt=now(),ps=0;(function fr(){if(R!==me)return;if(!on()){end();return}var t=now(),dt=Math.min(.034,(t-lt)/1000);lt=t;tick(t,dt);
   if(t-ps>250){ps=t;var sv=$('setView'),op=!!(sv&&!sv.hidden&&sv.offsetParent!==null)||document.hidden;if(op&&!me.hold){me.hold=1;micOff();if(document.hidden)AU.stop()}else if(!op&&me.hold){me.hold=0;AU.start();AU.level(me.C?me.C.length-1:0);if(fing()!==me.fing){me.fing=fing();MICFAB.bind(me.fing?null:me.mic)}if(me.wait)later(200,listen)}}
   requestAnimationFrame(fr)})()}
 function tick(t,dt){var i,j,L=R.P,pl=R.pull;
  if(R.mode==='pull'&&R.wait&&!R.anim)hint(t);
  if(R.mode==='say'&&R.fing){var nl=R.wait&&t%900<600?R.C.filter(function(c){return !c.on})[0]:null;if(nl!==R.nl){if(R.nl)R.nl.e.classList.remove('nx');if(nl)nl.e.classList.add('nx');R.nl=nl}}   /* 指の時: 次になぞる車両が光って待つ */
  for(i=0;i<L.length;i++){var p=L[i];if(p.sc<1)p.sc=Math.min(1,p.sc+dt*5);if(p.lock||p.drag)continue;
   var hx=p.hx+Math.sin(t/900+p.ph)*4,hy=p.hy+Math.cos(t/700+p.ph*1.7)*4;
   if(pl&&(p===pl.g||p===pl.x)){var o=p===pl.g?pl.x:pl.g,k=pl.s;hx+=(o.hx-p.hx)*k*(p===pl.g?.55:.16);hy+=(o.hy-p.hy)*k*(p===pl.g?.55:.22);hx+=rnd(-2.2,2.2)*k*2;hy+=rnd(-2.2,2.2)*k*2}
   p.vx+=(hx-p.x)*70*dt;p.vy+=(hy-p.y)*70*dt;var dm=Math.pow(.0016,dt);p.vx*=dm;p.vy*=dm;p.vr+=-p.r*90*dt;p.vr*=Math.pow(.004,dt);p.r+=p.vr*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;
   var W=R.c.clientWidth,H=R.c.clientHeight;if(p.x<p.w/2){p.x=p.w/2;p.vx=Math.abs(p.vx)*.8}if(p.x>W-p.w/2){p.x=W-p.w/2;p.vx=-Math.abs(p.vx)*.8}if(p.y<p.h/2&&p.vy<0){p.y=p.h/2;p.vy*=-.8}if(t>R.free&&p.y>H-p.h/2-5){p.y=H-p.h/2-5;p.vy=-Math.abs(p.vy)*.6}}
  if(t>R.free)for(i=0;i<L.length;i++)for(j=i+1;j<L.length;j++){var a=L[i],b=L[j];if(a.lock||b.lock)continue;var ox=(a.w+b.w)/2+2-Math.abs(a.x-b.x),oy=(a.h+b.h)/2+2-Math.abs(a.y-b.y);if(ox>0&&oy>0){var f=pl&&(a===pl.g||a===pl.x)&&(b===pl.g||b===pl.x)?160:420;if(ox<oy){var s=a.x<b.x?-1:1;if(!a.drag)a.vx+=s*ox*f*dt;if(!b.drag)b.vx-=s*ox*f*dt}else{s=a.y<b.y?-1:1;if(!a.drag)a.vy+=s*oy*f*dt;if(!b.drag)b.vy-=s*oy*f*dt}}}
  for(i=0;i<L.length;i++)draw(L[i]);stage(t,dt)}
 function draw(p){var q=p.sq||0;p.e.style.transform='translate('+(p.x-p.w/2).toFixed(1)+'px,'+(p.y-p.h/2).toFixed(1)+'px) rotate('+(p.r||0).toFixed(3)+'rad) scale('+(p.sc*(1+q)).toFixed(3)+','+(p.sc*(1-q)).toFixed(3)+')';if(p.sq)p.sq*=.82}
 /* 引き合い: 合う2つがふるえて近づく。物を順番に替えて見せる */
 function pairs(){return R.st.T.map(function(x){return x.ok.length?{g:P('g',x.ok[0]),x:P('t',x.k),n:R.M.c[x.ok[0]+'|'+x.k]|0}:{g:null,x:P('t',x.k),n:R.M.c['|'+x.k]|0}}).filter(function(q){return q.x})}
 function hint(t){var L=pairs();if(!L.length)return;var dl=[900,2200,3800][L.reduce(function(a,q){return Math.min(a,q.n)},9)]||6000;if(R.held||R.miss)dl=300;var e=t-R.t1-dl;if(e<0){R.pull=null;return}
  if(R.held){var h=L.filter(function(q){return kind(R.st,R.held,q.x.k)==='ok'});if(h.length)L=h.map(function(q){return {g:P('g',R.held),x:q.x}})}
  if(R.miss)L=L.filter(function(q){return q.x.k===R.miss}).concat(L).slice(0,1);
  var q=L[Math.floor(e/2100)%L.length],u=(e%2100)/2100,s=Math.min(1,u*2.5)*(u>.86?(1-u)/.14:1);
  if(!q.g){R.pull=null;q.x.vy+=Math.sin(t/60)*8;mark(null,q.x);return}
  R.pull={g:q.g,x:q.x,s:s};mark(q.g,q.x)}
 function mark(g,x){R.P.forEach(function(p){p.e.classList.toggle('near',!!(p===g||p===x))})}

 /* ---------- ①引く ---------- */
 function pull(){if(!on())return;if(!R.st){return}R.wait=1;R.anim=0;R.t1=now();if(R.mode!=='pull')mode('pull');listen()}
 function demo(){   /* いちばん始めの1回だけ: ルルの声で動く所を見せる */
  R.wait=0;msg(D.open);luSay(D.open,function(){later(150,function(){msg('For a walk!');model('for a walk',null,'l');later(420,function(){stick('for','walk',{lulu:1})})})})}
 function react(r,fin){   /* 聞こえた文から、場を動かす。動いたら true */
  if(!r)return false;
  if(!r.k){if(R.held!==r.g){R.held=r.g;AU.play('lift');R.P.forEach(function(p){p.e.classList.toggle('hold',p.ty==='g'&&p.k===r.g)})}return false}
  if(r.c==='bare'&&R.held&&kind(R.st,R.held,r.k)){r={k:r.k,g:R.held,c:kind(R.st,R.held,r.k),t:r.t,at:0}}
  if(r.c==='ok'){R.wait=0;micOff();var W=norm(r.t||'');stick(r.g,r.k,{one:!!r.t&&R.C.every(function(c){return heard(c,W.slice(0,r.at))})&&W.slice(0,r.at).length>0});return true}
  if(!fin)return false;
  R.wait=0;micOff();R.try++;
  if(R.try>=3){var x=R.st.T.filter(function(q){return q.k===r.k})[0];lulu(x);return true}
  if(r.c==='no')bounce(r.g,r.k);else if(r.c==='soft')slip(r.g,r.k);else bare(r.k);return true}
 /* ルルが代わりに引く */
 function lulu(x){x=x||R.st.T[0];var g=x.ok[0]||'',t=txt(g,x.k);R.wait=0;micOff();msg(cap(t)+'!');model(t,null,'l');later(380,function(){stick(g,x.k,{lulu:1})})}
 function cap(t){return t.charAt(0).toUpperCase()+t.slice(1)}

 /* 動きの道具: ms かけて p を f(0〜1) で動かす */
 function tween(ms,f,cb){var s=R,t0=now();(function st(){if(R!==s||!on())return;var u=Math.min(1,(now()-t0)/ms);f(u);if(u<1)requestAnimationFrame(st);else if(cb)cb()})()}
 /* 前置詞ごとの入り方。その言葉の感じが、動きになる: in=上から中へ落ちる / on=上に乗る / at=1点へまっすぐ / to=助走してぶつかる / from=背中から離れるように回りこむ / with=並んでから寄りそう
    for=ゆっくり引かれて急に / by・near=となりで止まってから / about・around=ぐるっと回って / over=上をこえて / before・until・since=横からすべって手前で止まる */
 var WAY={in:function(u){return [0,-90*(1-u)*(1-u),0,.3*(1-u)]},on:function(u){return [30*(1-u),-70*Math.sin(PI*(.5+u/2)),0,0]},at:function(u){var k=Math.pow(1-u,3);return [120*k,30*k,0,0]},to:function(u){var k=u<.35?1+.25*Math.sin(u/.35*PI):Math.pow(1-(u-.35)/.65,2);return [-130*k,0,0,0]},
  from:function(u){var a=PI*(1-u);return [70*Math.sin(a)+60*(1-u),40*Math.sin(a*1.5),0,a*.4]},with:function(u){var k=u<.6?1-u/.6*.7:.3*(1-(u-.6)/.4);return [-110*k,0,Math.sin(u*PI*4)*3,0]},for:function(u){var k=1-u*u*u;return [-60*k,60*k,0,-.3*k]},
  about:function(u){var a=PI*2*u,k=(1-u);return [Math.cos(a)*70*k,Math.sin(a)*60*k,0,0]},over:function(u){return [-120*Math.cos(PI*u)*(1-u),-80*Math.sin(PI*u),0,0]},by:function(u){var k=u<.5?1-u:.5*(1-Math.pow((u-.5)*2,4));return [90*k,0,0,0]},before:function(u){var k=1-Math.sin(u*PI/2);return [-140*k,0,0,0]}};
 WAY.near=WAY.by;WAY.along=WAY.before;WAY.until=WAY.since=WAY.before;WAY.without=function(u){var w=WAY.with(u);return [-w[0],w[1],0,0]};WAY['in front of']=WAY.before;WAY['forward to']=WAY.to;WAY.of=WAY.at;self.WAY=WAY;
 function fly(g,x,ms,cb){var x0=g.x,y0=g.y,w=WAY[g.k]||WAY.at,tx=function(){return x.x-(x.w+g.w)/2+12},a=w(0);g.lock=1;g.e.style.zIndex=5;x.e.style.zIndex=4;g.e.classList.add('hold');AU.play('lift');
  tween(ms,function(u){var q=w(u),b=Math.min(1,u*2.2),b2=1-b;g.x=(x0)*b2+(tx()+q[0])*b;g.y=(y0)*b2+(x.y+q[1])*b;g.r=q[3]||0;if(u<1){x.vx+=(g.x-x.x)*.02;}},cb)}
 function spark(x,y,n,ty){for(var i=0;i<n;i++)(function(i){var e=el('b','skz '+ty),a=2*PI*(i+.5)/n,s=R,f=R.f;if(ty==='no')a=(i%2?0:PI)+((i>>1)-(n/2-1)/2)*.42;f.appendChild(e);tween(ty==='no'?300:240,function(u){var d=14+(1-(1-u)*(1-u))*46;e.style.transform='translate('+(x+Math.cos(a)*d-9)+'px,'+(y+Math.sin(a)*d-2)+'px) rotate('+a+'rad) scaleX('+(1-u*.75)+')'},function(){e.remove()});setTimeout(function(){e.remove()},700)})(i)}
 function part(x,y,n,c){for(var i=0;i<n;i++)R.part.push({x:x,y:y,vx:rnd(-1,1)*180,vy:rnd(-1.4,.3)*190,l:rnd(.25,.55),c:c||['#ffb300','#fff','#e8590c'][i%3]});}
 function jolt(b){var c=R.c;c.classList.remove('jolt','jolt2');void c.offsetWidth;c.classList.add(b?'jolt2':'jolt')}

 /* くっつく: 前置詞 → 物(カチャ) → 塊が文のうしろへ(ガチャン) */
 function stick(g,k,o){
  o=o||{};R.wait=0;R.anim=1;R.pull=null;R.held='';mark();var x=P('t',k),q=g?P('g',g):null,n=R.C.length,key=(g||'')+'|'+k,kn=R.M.c[key]|0,fast=kn>=2||o.one;if(!x)return;
  x.vx=x.vy=0;x.lock=1;
  function two(){AU.play('snap');spark(q?x.x-x.w/2:x.x,x.y,10,'ok');buzz(12);jolt(0);x.sq=.16;if(q)q.sq=.16;later(fast?60:130,three)}
  function three(){   /* 塊が、文の終わりへ */
   var c=car(txt(g,k),k,g);R.t.appendChild(c.e);c.e.style.visibility='hidden';R.C.push(c);fit();
   var b=R.c.getBoundingClientRect(),r=c.e.getBoundingClientRect(),dx=r.left-b.left+r.width/2-(q?(q.x-q.w/2+x.x+x.w/2)/2:x.x),dy=r.top-b.top+r.height/2-x.y,L=q?[q,x]:[x],s=L.map(function(p){return [p.x,p.y]});
   tween(o.one?120:170,function(u){var e=u*u;L.forEach(function(p,i){p.x=s[i][0]+dx*e;p.y=s[i][1]+dy*e;p.sc=1-.35*e})},function(){
    L.forEach(function(p){p.e.remove();R.P.splice(R.P.indexOf(p),1)});c.e.style.visibility='';c.e.classList.add('in');joined(c)})}
  function joined(c){
   AU.level(n);AU.play(o.one?'big':'join',n);buzz(o.one?[18,30,28]:22);jolt(o.one);var b=R.c.getBoundingClientRect(),r=c.e.getBoundingClientRect(),st=R.ov.getBoundingClientRect();
   part(st.width*.66,st.height*.55,o.one?26:12);
   if(!o.lulu||1){R.M.c[key]=kn+1;R.M.n++;store()}
   R.got.push(k);R.done1++;scatter();lift(k,r);
   if(D.T[k].w)world(D.T[k].w);if(D.T[k].fx)R.fx=D.T[k].fx;
   if(o.one){R.C.forEach(function(q){light(q,1)});later(260,grow);return}
   mode('say');   /* 文が大きくなり、読む番になる */
   if(R.go1&&!o.lulu){}
   var say2=function(){if(o.lulu&&!R.M.r.go&&R.run===1&&R.done1===1){msg(D.you);luSay(D.you,speak)}else speak()};
   if(fast||o.lulu)later(o.lulu?500:120,say2);else model(txt(g,k),say2)}
  if(q)fly(q,x,fast?170:260,two);else tween(120,function(u){x.y-=u*3},two)}
 function scatter(){R.P.forEach(function(p){p.vx+=rnd(-1,1)*200;p.vy+=260})}
 /* はじく: 同じ極どうし。ぶつかる手前で押しもどされ、飛んで、ほかの磁石に当たる。合う磁石が物のそばへ寄る */
 function bounce(g,k,cb){var x=P('t',k),q=P('g',g),it=R.st.T.filter(function(z){return z.k===k})[0],f=it.ok[0]?P('g',it.ok[0]):null;R.anim=1;R.pull=null;mark();
  fly(q,x,190,function(){AU.play('boing');spark((q.x+q.w/2+x.x-x.w/2)/2,(q.y+x.y)/2,8,'no');buzz([8,24,8]);var a=Math.atan2(q.y-x.y,q.x-x.x)||PI;if(Math.abs(Math.cos(a))>.9)a+=rnd(-.5,.5);q.sq=-.26;x.sq=.2;q.lock=0;q.e.classList.remove('hold');q.vx=Math.cos(a)*1050;q.vy=-Math.abs(Math.sin(a))*300+rnd(200,520);q.vr=rnd(12,22)*(Math.random()<.5?-1:1);x.vx+=260;R.bn=(R.bn||0)+1;
   later(160,function(){if(f){f.vx+=(x.x-f.x)*7;f.vy+=(x.y-f.y)*7;f.vr+=rnd(-9,9)}R.miss=k;R.t1=now()});
   later(480,function(){if(cb)cb();else pull()})})}
 /* すべる: ふれるが、とまらない */
 function slip(g,k,cb){var x=P('t',k),q=P('g',g);R.anim=1;R.pull=null;mark();fly(q,x,240,function(){AU.play('slip');R.sl=(R.sl||0)+1;var y=q.y,xx=q.x;tween(260,function(u){q.y=y+u*u*70;q.x=xx-u*14;q.r=-u*.5},function(){q.lock=0;q.e.classList.remove('hold');q.vy=60;R.t1=now();if(cb)cb();else pull()})})}
 /* のりが無い: 物だけが文の先まで来て、とまらずに戻る。2回目は、合う磁石がついて来る */
 function bare(k){var x=P('t',k),it=R.st.T.filter(function(z){return z.k===k})[0];R.bare[k]=(R.bare[k]||0)+1;if(R.bare[k]>=2){stick(it.ok[0],k,{});return}
  R.anim=1;R.pull=null;mark();var x0=x.x,y0=x.y,b=R.c.getBoundingClientRect(),r=R.C[R.C.length-1].e.getBoundingClientRect(),tx=Math.min(R.c.clientWidth-x.w/2,r.right-b.left+x.w/2),ty=r.bottom-b.top+x.h/2;x.lock=1;
  tween(220,function(u){x.x=x0+(tx-x0)*u;x.y=y0+(ty-y0)*u},function(){AU.play('slip');tween(240,function(u){x.y=ty+(y0-ty)*u*u;x.r=u*.3;x.x=tx+(x0-tx)*u},function(){x.lock=0;R.miss=k;R.t1=now();pull()})})}

 /* ---------- ②言う ---------- */
 function speak(){if(!on())return;R.C.forEach(function(c){c.on=0;c.e.classList.remove('on','in');c.W.forEach(function(w){w.classList.remove('q')})});R.anim=0;R.try=0;R.quiet=0;R.wait=1;listen()}
 function whole(){return R.C.map(function(c){return c.t}).join(' ')}
 self.whole=whole;
 function lights(A){   /* 聞こえた語で、車両を光らせる。全部光ったら true */
  A.forEach(function(t){var W=norm(t);R.C.forEach(function(c){if(c.on)return;if(c.nm){if(self.near(c,W))light(c);return}if(heard(c,W)){light(c);if(c.g&&!c.g.split(' ').every(function(g){return W.some(function(w){return (D.hear[g]||[g]).indexOf(w)>=0})}))c.W.slice(0,c.g.split(' ').length).forEach(function(w){w.classList.add('q')})}})});
  return R.C.every(function(c){return c.on})}
 /* 地名の車両: 地名か、そのあと・前の車両が聞こえていればよい(地名は判定しない) */
 self.near=function(c,W){var i=R.C.indexOf(c);return heard({k:c.k},W)||(i>0&&(R.C[i-1].on||heard(R.C[i-1],W)))&&W.length>1};
 function grow(){if(!on())return;R.wait=0;micOff();
  if(field()){mode('pull');place();var a=R.st.ask;if(a){msg(a);luSay(a,pull)}else pull()}else depart()}
 function rescue(){   /* 光っていない車両だけ、ルルが言う */
  R.wait=0;micOff();var L=R.C.filter(function(c){return !c.on});(function nx(){var c=L.shift();if(!c){later(120,grow);return}model(c.t,function(){light(c);nx()},'l')})()}
 function depart(){   /* 文が走り出し、次の文がすぐ来る */
  R.anim=1;R.M.r[R.T.k]=(R.M.r[R.T.k]|0)+1;store();mode('say');R.C.forEach(function(c){light(c,1)});R.t.classList.add('weld');AU.level(4);AU.play('go');buzz([15,40,15,40,30]);var st=R.ov.getBoundingClientRect();part(st.width*.4,st.height*.7,30);R.hop=now();hang();
  var e=D.end[R.T.k+':'+R.got[0]]||'';later(520,function(){R.t.classList.add('go')});msg(e);var d=0;function nx(){if(d||!on())return;d=1;R.skip=null;AU.key();nextTrain()}R.skip=nx;luSay(e,function(){later(160,nx)})}

 /* ---------- マイク ---------- */
 function micOff(){var c=R&&R.rec;if(!R)return;R.rec=null;clearTimeout(R.sil);if(R.mic){R.mic.classList.remove('down','ftlisten')}if(c){try{c.onresult=c.onerror=c.onend=c.onaudiostart=null;c.abort()}catch(e){}}AU.mic(0)}
 self.micOff=micOff;
 function lit(){if(R&&R.rec&&R.mic){R.mic.classList.add('down','ftlisten')}}
 function listen(){
  if(!on()||!R.wait||R.hold||R.rec||document.hidden)return;if(fing()){if(!R.fing){R.fing=true;MICFAB.bind(null)}return}
  var me=R,c,got=[],err='',say=R.mode==='say',done=0;try{c=new SR()}catch(e){R.nomic=1;R.fing=true;MICFAB.bind(null);return}
  R.rec=c;AU.mic(1);c.lang='en-US';c.interimResults=true;c.maxAlternatives=5;c.continuous=say&&whole().split(' ').length>3;   /* 長い文は、息つぎで切れない形(本編のカンペと同じ) */
  c.onaudiostart=function(){if(R===me&&R.rec===c)lit()};later(900,function(){if(R===me&&R.rec===c)lit()});
  function alts(rs){var n=0,A=[],i,j;for(i=0;i<rs.length;i++)n=Math.max(n,rs[i].length||1);for(j=0;j<n;j++){var t='';for(i=0;i<rs.length;i++){var x=rs[i][j]||rs[i][0];t+=' '+(x&&x.transcript||'')}t=t.trim();if(t)A.push(t)}return A}
  function fin(){if(done||R!==me||R.rec!==c)return;done=1;if(!got.length)return;if(R.mode==='say'){if(lights(got)){ok();return}R.try++;micOff();if(R.try>=2)rescue();else later(120,listen)}
   else{var r=pick(R.st,got,true);if(react(r,true))return;micOff();R.dull=(R.dull|0)+1;if(!r)R.P.forEach(function(p){p.vy-=rnd(40,120);p.vr+=rnd(-3,3)});if(++R.un>=4){R.un=0;lulu();return}later(120,listen)}}   /* 聞こえたが、どれでもない: 場が少しゆれるだけ */
  function ok(){done=1;R.wait=0;micOff();R.hot=now();later(140,grow)}
  c.onresult=function(ev){if(R!==me||R.rec!==c||done)return;if(!on()){micOff();return}got=alts(ev.results);var f=ev.results.length&&ev.results[ev.results.length-1].isFinal!==false;if(!got.length)return;R.quiet=0;
   if(say){if(lights(got)){ok();return}clearTimeout(R.sil);R.sil=setTimeout(fin,f?1300:2200);return}
   var r=pick(R.st,got,f);if(r&&(r.c==='ok'||!r.k)){if(r.k)done=1;if(react(r,false))return;done=0}
   if(f)fin()};
  c.onerror=function(ev){err=(ev&&ev.error)||''};
  c.onend=function(){if(R!==me||R.rec!==c)return;clearTimeout(R.sil);if(!on()){micOff();return}
   if(/not-allowed|audio-capture|service/.test(err)){micOff();R.nomic=1;R.fing=true;MICFAB.bind(null);return}
   if(got.length&&!done){fin();if(R.rec===c)micOff();return}if(done)return;micOff();
   R.quiet=(R.quiet|0)+1;if(R.quiet===2){nudge();return}if(R.quiet<4)later(250,listen)};   /* だまっている: 2回目にルルが小さく言い、4回でマイクを休ませる(押すとまた聞く) */
  try{c.start()}catch(e){micOff();later(600,listen)}}
 function nudge(){if(R.mode==='say')model(whole(),function(){later(120,listen)});else{var q=pairs()[0];if(!q){later(200,listen);return}var t=txt(q.g?q.g.k:'',q.x.k);msg(cap(t)+'?');model(t,function(){later(120,listen)},'l')}}
 function help(){if(!on()||R.anim||!R.st)return;micOff();R.quiet=0;if(R.mode==='say'){model(whole(),function(){if(fing())return;later(120,listen)});return}
  if(!R.wait)return;var q=pairs()[0],t=txt(q.g?q.g.k:'',q.x.k);if(R.hp===R.st){R.hp=null;lulu(R.st.T.filter(function(x){return x.k===q.x.k})[0]);return}R.hp=R.st;R.miss=q.x.k;msg(cap(t)+'!');model(t,function(){later(120,listen)},'l')}

 /* ---------- 指(話せないモード・マイクが使えない時): 引っぱると磁石。合えば手から飛んでくっつき、合わなければ指が押しもどされる ---------- */
 function pos(e){var b=R.c.getBoundingClientRect();return [e.clientX-b.left,e.clientY-b.top]}
 function down(e){if(!on())return;AU.boot();var q=pos(e);if(R.mode==='say'){if(fing()&&R.wait){R.trace=1;trace(e)}return}
  var b=e.target.closest&&e.target.closest('.skp'),p=b&&b.__p;if(!p||R.anim||!R.wait)return;
  if(!fing()){p.vy-=160;p.vr+=rnd(-8,8);try{var f=$('micFab');f.style.transition='transform .12s';f.style.transform='translateY(-8px)';setTimeout(function(){f.style.transform=''},140)}catch(x){}if(!R.rec){R.quiet=0;listen()}return}   /* 声で選ぶ時に押したら、玉がゆれてマイクがはねるだけ */
  e.preventDefault();p.drag=1;p.e.style.zIndex=6;R.dg={p:p,dx:q[0]-p.x,dy:q[1]-p.y,x:q[0],y:q[1],m:0};R.pull=null;mark();AU.play('lift');try{R.c.setPointerCapture(e.pointerId)}catch(x){}}
 function move(e){if(!on())return;if(R.trace){trace(e);return}var d=R.dg;if(!d)return;var q=pos(e),p=d.p,x=q[0]-d.dx,y=q[1]-d.dy;if(Math.abs(q[0]-d.x)+Math.abs(q[1]-d.y)>9)d.m=1;
  p.x=x;p.y=y;var best=null,bd=1e9;R.P.forEach(function(o){if(o.ty===p.ty)return;var dd=Math.max(Math.abs(o.x-x)-(o.w+p.w)/2,Math.abs(o.y-y)-(o.h+p.h)/2);if(dd<bd){bd=dd;best=o}});
  if(p.ty==='t'&&R.st.own===p.k&&y<R.top+20){drop();stick('',p.k,{});return}
  if(!best)return;var g=p.ty==='g'?p:best,t=p.ty==='t'?p:best,k=kind(R.st,g.k,t.k);
  if(k==='ok'){if(bd<26){drop();stick(g.k,t.k,{});return}if(bd<70){best.vx+=(x-best.x)*.5;best.vy+=(y-best.y)*.5}}
  else if(k==='soft'){if(bd<2){if(!d.s){d.s=1;AU.play('slip')}best.vy+=30}}
  else if(bd<46){var a=Math.atan2(y-best.y,x-best.x),f=(46-bd);p.x=x+Math.cos(a)*f*.8;p.y=y+Math.sin(a)*f*.8;best.vx-=Math.cos(a)*f*3;best.vy-=Math.sin(a)*f*3;p.vr+=rnd(-1,1)*f*.3;p.r=rnd(-.05,.05)*f/10;if(bd<14&&now()-(d.b||0)>420){d.b=now();AU.play('boing');spark((p.x+best.x)/2,(p.y+best.y)/2,8,'no');buzz([6,16,6]);p.sq=-.18;R.bn=(R.bn||0)+1}}}
 function drop(){var d=R.dg;R.dg=null;if(d){d.p.drag=0;d.p.r=0;d.p.vx=d.p.vy=0}}
 function upp(){if(!R)return;R.trace=0;var d=R.dg;if(!d)return;drop();if(!d.m)tapped(d.p);else R.t1=now()}
 function tapped(p){   /* 押すだけでも選べる: 1つ押して持ち、もう1つを押す */
  if(!R.wait||R.anim||R.mode!=='pull')return;if(p.ty==='t'&&R.st.own===p.k){stick('',p.k,{});return}
  if(!R.sel||R.sel.ty===p.ty||R.P.indexOf(R.sel)<0){R.sel=p;R.P.forEach(function(q){q.e.classList.toggle('hold',q===p)});return}
  var g=p.ty==='g'?p:R.sel,t=p.ty==='t'?p:R.sel,k=kind(R.st,g.k,t.k);R.sel=null;R.P.forEach(function(q){q.e.classList.remove('hold')});R.wait=0;if(k==='ok')stick(g.k,t.k,{});else if(k==='no')bounce(g.k,t.k);else slip(g.k,t.k)}
 function trace(e){var o=document.elementFromPoint(e.clientX,e.clientY),b=o&&o.closest&&o.closest('.skcar');if(!b)return;R.C.forEach(function(c,i){if(c.e===b&&!c.on&&(i===0||R.C[i-1].on))light(c)});if(R.C.every(function(c){return c.on})){R.trace=0;R.wait=0;later(200,grow)}}

 /* ---------- 上の場面: くっつけた物の場所に変わる・磁石に物がぶらさがる ---------- */
 function world(id){if(!ART[id])return;R.nw=id===R.w?null:{id:id,t:now()};need(id)}
 /* くっつけた物は、キングのふきだしへ飛んで並ぶ(文の意味が、絵で伸びていく)。文が走り出す時に、1つずつ磁石へ飛んでくっつく */
 function king(W,H){var c=ART[art(R.w||D.R[0].w0)]||{},K=(c.dep&&c.dep.king)||(c.hall&&c.hall.king)||(c.room&&c.room.king);return K&&K.x!=null&&K.by!=null?[K.x/1536*W,(K.by-(K.h||262))/960*H]:[W*.45,H*.58]}
 function bubble(W,H,n){var s=W/390,z=Math.round(26*s),k=king(W,H),w=n*z+Math.round(10*s),h=z+Math.round(8*s);return {s:s,z:z,w:w,h:h,k:k[0],x:Math.round(Math.max(5,Math.min(W-w-5,k[0]-w/2))),y:Math.round(Math.max(H*.2,k[1]-h-12*s))}}
 function fly2(k,a,b,ms,z0,z1,cb){var f=el('div','skfly'),s=R;pic(f,k,44);document.body.appendChild(f);tween(ms,function(u){var e=u*u*(3-2*u);f.style.transform='translate('+(a[0]+(b[0]-a[0])*e-22)+'px,'+(a[1]+(b[1]-a[1])*e-22-Math.sin(PI*u)*46)+'px) scale('+(z0+(z1-z0)*e)+')'},function(){f.remove();if(R===s)cb()});setTimeout(function(){f.remove()},ms+1100)}
 function lift(k,r){var st=R.ov.getBoundingClientRect(),n=R.bub.length+R.fl,b=bubble(st.width,st.height,n+1);R.fl++;fly2(k,[r.left+r.width/2,r.top],[st.left+b.x+5*b.s+(n+.5)*b.z,st.top+b.y+b.h/2],400,1,b.z/44,function(){R.fl--;R.bub.push([k,now()]);AU.play('lift')})}
 function hang(){var L=R.bub.slice(),st=R.ov.getBoundingClientRect(),b=bubble(st.width,st.height,L.length);L.forEach(function(q,i){later(260+i*130,function(){R.bub.shift();var to=slot(Math.min(11,R.bag.length+R.fl),st);R.fl++;fly2(q[0],[st.left+b.x+5*b.s+(i+.5)*b.z,st.top+b.y+b.h/2],[st.left+to[0],st.top+to[1]],240,b.z/44,.64,function(){R.fl--;R.bag.push(q[0]);R.bagT=now();AU.play('snap');if(R.bag.length>=12&&!R.cr){R.cr=now();AU.play('crunch');buzz([20,40,20,40,60])}})})})}
 function lvl(){return Math.min(6,Math.max(0,Math.floor((R.M.n-R.bag.length-R.bub.length-R.fl)/12)))}
 function slot(i,st){var s=st.width/390,cx=st.width*.79,cy=st.height*.20,A=[[-26,30],[0,36],[26,30],[-40,50],[-14,58],[14,58],[40,50],[-28,76],[0,82],[28,76],[-12,100],[14,102]];var a=A[i%12];return [cx+a[0]*s,cy+a[1]*s]}
 var MC=['#e8452c','#2f6db5','#2f8f82','#7a4fc0','#ffb300','#e85c9a','#ffd23e'];
 function stage(t,dt){var cv=R.ov,b=cv.parentNode,W=b.clientWidth,H=b.clientHeight,c,i;if(!W)return;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}c=cv.getContext('2d');c.imageSmoothingEnabled=false;c.clearRect(0,0,W,H);
  var wt=R.wt;if(!wt&&R.nw&&need(R.nw.id)){wt=R.wt={id:R.nw.id,t:R.w?t:t-150,sw:0};R.nw=null}
  if(wt&&!wt.sw&&t-wt.t>=150){wt.sw=t;R.w=wt.id;R.S.d.skArt=art(wt.id)}
  if(!R.w){c.fillStyle='#10131f';c.fillRect(0,0,W,H);return}   /* いちばん始めの場面が読めるまでは、幕を閉じておく */
  fxs(c,W,H,t);
  if(wt){var k=wt.sw?Math.max(0,1-(t-wt.sw)/220):Math.min(1,(t-wt.t)/150);c.fillStyle='#10131f';for(i=0;i<13;i++)c.fillRect(i*W/13,0,Math.ceil(W/13*k),H);if(wt.sw&&k<=0)R.wt=null}
  /* 磁石 */
  var s=W/390,n=lvl(),q=Math.max(2,Math.round((3+n*.35)*s)),mx=W*.79,my=H*.20,kick=R.bagT?Math.max(0,1-(t-R.bagT)/260):0,sw=Math.sin(t/900)*3*s+kick*4*Math.sin(t/25),M=['.XXXXXXXXX.','XccccccccccX'];
  if(R.cr&&t-R.cr>700){R.cr=0;R.bag=R.bag.slice(12)}
  /* キングのふきだし(四角い点で描く) */
  if(R.bub.length&&!wt){var bb=bubble(W,H,R.bub.length+R.fl),u2=Math.max(2,Math.round(3*bb.s)),tx=Math.max(bb.x+8,Math.min(bb.x+bb.w-14,bb.k-3)),im2=strip();c.fillStyle='#10131f';c.fillRect(bb.x+u2,bb.y,bb.w-2*u2,bb.h);c.fillRect(bb.x,bb.y+u2,bb.w,bb.h-2*u2);c.fillRect(tx-u2,bb.y+bb.h,4*u2,u2);c.fillRect(tx,bb.y+bb.h+u2,2*u2,u2);c.fillStyle='#fffdf4';c.fillRect(bb.x+u2,bb.y+u2,bb.w-2*u2,bb.h-2*u2);c.fillRect(tx,bb.y+bb.h-u2,2*u2,2*u2);
   if(im2.complete&&im2.naturalWidth)R.bub.forEach(function(q,i){var a=Math.min(1,(t-q[1])/160),z=Math.round((bb.z-2)*(a<1?.6+.6*a:1)),ix=D.pics.indexOf(D.T[q[0]].p);c.drawImage(im2,ix*32,0,32,32,Math.round(bb.x+5*bb.s+(i+.5)*bb.z-z/2),Math.round(bb.y+bb.h/2-z/2),z,z)})}
  var cr=R.cr?1-Math.min(1,(t-R.cr)/650):1,im=strip();
  if(im.complete&&im.naturalWidth)for(i=0;i<R.bag.length;i++){var p=slot(i,{width:W,height:H}),z=Math.round(28*s),ix=D.pics.indexOf(D.T[R.bag[i]].p);p=[mx+(p[0]-mx)*cr+sw*(1+(p[1]-my)/60)+Math.sin(t/500+i)*1.2,my+10*s+(p[1]-my-10*s)*cr];c.drawImage(im,ix*32,0,32,32,Math.round(p[0]-z/2),Math.round(p[1]-z/2),z,z)}
  mag(c,mx+sw,my-(R.cr?Math.sin(Math.min(1,(t-R.cr)/650)*PI)*6*s:0),q*(R.cr?1+.35*Math.sin(Math.min(1,(t-R.cr)/650)*PI):1),MC[n]);
  for(i=R.part.length-1;i>=0;i--){var a=R.part[i];a.l-=dt;if(a.l<=0){R.part.splice(i,1);continue}a.vy+=420*dt;a.x+=a.vx*dt;a.y+=a.vy*dt;c.fillStyle=a.c;c.fillRect(Math.round(a.x),Math.round(a.y),5,5)}
  if(R.hop){var h=(t-R.hop)/600;OUT.hdy=OUT.ldy=0;if(h>1)R.hop=0}}
 var MAG=['..KKKKKKKK..','.KccccccccK.','KccccccccccK','KcchccccccK.','KcccKKKKcccK','KccK....KccK','KccK....KccK','KwwK....KwwK','KwwK....KwwK','KKKK....KKKK'];
 function mag(c,x,y,q,col){var i,j,r,h;for(i=0;i<MAG.length;i++)for(j=0;j<12;j++){r=MAG[i].charAt(j);if(r==='.')continue;if(i===3&&j===11)r='K';c.fillStyle=r==='K'?'#10131f':r==='w'?'#f4f1e8':r==='h'?'#fff':col;c.fillRect(Math.round(x+(j-6)*q),Math.round(y+(i-8)*q),Math.ceil(q),Math.ceil(q))}}
 /* 時刻・天気: 平らな色と、四角い粒だけ(ぼかし・グラデーションなし) */
 var DROP=[];(function(){for(var i=0;i<46;i++)DROP.push([((i*73)%100)/100,((i*37)%100)/100,(i%5)/5])})();
 function fxs(c,W,H,t){var f=R.fx,i,d;if(!f)return;
  if(f==='night'){c.fillStyle='rgba(12,18,58,.52)';c.fillRect(0,0,W,H);c.fillStyle='#fff6c8';for(i=0;i<18;i++){d=DROP[i];if(Math.sin(t/500+i*2)>-.3)c.fillRect(Math.round(d[0]*W),Math.round(d[1]*H*.4),3,3)}}
  else if(f==='evening'){c.fillStyle='rgba(226,92,40,.30)';c.fillRect(0,0,W,H)}
  else if(f==='morning'){c.fillStyle='rgba(255,214,92,.22)';c.fillRect(0,0,W,H)}
  else if(f==='rain'){c.fillStyle='rgba(40,60,96,.34)';c.fillRect(0,0,W,H);c.fillStyle='#bfe0ff';for(i=0;i<46;i++){d=DROP[i];c.fillRect(Math.round(((d[0]+t/9000)%1)*W),Math.round(((d[1]+t/(520+d[2]*200))%1)*H),2,9)}}
  else if(f==='petal'){for(i=0;i<26;i++){d=DROP[i];c.fillStyle=i%2?'#ffb7d5':'#ff8fbe';c.fillRect(Math.round(((d[0]+Math.sin(t/900+i)*.04+t/14000)%1)*W),Math.round(((d[1]+t/(4200+d[2]*2600))%1)*H),5,4)}}}

 function end(){var r=R;R=null;if(!r)return;R=r;micOff();R=null;AU.stop();try{r.ov.remove()}catch(e){}document.querySelectorAll('.skfly').forEach(function(e){e.remove()});luTalk=false;spSay=false}
 self.stop=end;
 $('msg').addEventListener('click',function(){if(on()&&R.skip)R.skip()});   /* 文が走り出したあとは、黒い窓を押すとすぐ次へ */
 window.addEventListener('resize',function(){if(on()&&R.st){fit();place()}});
 self.state=function(){return R?{mode:R.mode,wait:R.wait,anim:R.anim,i:R.i,t:R.T&&R.T.k,got:R.got,cars:(R.C||[]).map(function(c){return [c.t,c.on]}),st:R.st,rec:!!R.rec,fing:R.fing,try:R.try,held:R.held,bag:R.bag.length,bub:R.bub.map(function(q){return q[0]}),world:R.w,fx:R.fx,run:R.run,max:R.max,P:R.P.map(function(p){return [p.ty,p.k,Math.round(p.x),Math.round(p.y),p.w,p.h]}),M:R.M,bn:R.bn|0,sl:R.sl|0,whole:R.C?whole():''}:null};
 self._={world:world,next:function(k){R.nx=k},bounce:bounce,slip:slip,stick:stick,bare:bare,R:function(){return R}};
 return self})();
