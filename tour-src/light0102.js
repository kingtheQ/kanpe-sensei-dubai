/* ===== 言葉の荷物を軽く(キング 2027-01-02・試作。枝 light0102 だけ。main には入れていない) =====
   困った場面で、カンペに軽い日本語を1つだけ見せる(例「これ、入らない。助けて。」)。英語は出さず、すぐマイクが開く。
   ・壊れた英語でも、意味が通れば進む(表の ok。語の順番と文法は見ない)。半分だけ伝わった時は、相手が聞き返す(まちがいにしない。前に言った語も合わせて見る)
   ・通じたら、相手がひとこと受ける(hm)→ ルルが、キングの言い方にいちばん近い正しい文を、こっそり言う → いつものカンペが出て、くり返す → 台本の続き
   ・はじめから正しく言えた時は、くり返さずに先へ進む
   ・だまっていても、何も減らない・まちがいにならない。ブザーも鳴らさない。25秒ずっと静かな時・ヘルプ・3回伝わらない時は、ルルがこっそり教える
   ・かばんの絵は小さく1つだけ。通じた時に1回はねる
   ・マイクを使わない設定・使えないスマホでは、日本語を上に出したまま、今までの言い方(単語のボタン)になる
   決まり: 画面のほかの所は変えない。新しい通信はしない(聞き取りは今のゲームと同じ)。AIは使わない。声も言葉も残さない
   表は light0102_data.py、恒常テストは tests/test_light0102.py */
var LT0102=(function(){
 var TB=/*LT0102*/{},R=null,self={TB:TB},Q={done:350,ok:900,wait:2200,long:25000,re:90};
 self.Q=Q;
 function item(){var S=G.scene,a=S&&!G.camp&&TB[S.vid],r=a&&a[G.ti],T=r&&S.turns[G.ti];if(!T||T.opts)return null;
  if(!T.lt0){T.lt0=1;T.lt=cueText(T.cue).replace(/\s+/g,' ')===r[0]?r:null}return T.lt||null}
 function norm(t){var o=[];String(t||'').split(/\s+/).forEach(function(w){expandTok(w).forEach(function(x){if(x==='cannot')o.push('can','not');else if(x==='ok')o.push('okay');else o.push(x)})});return o}
 var RX={};function rx(p){return RX[p]||(RX[p]=new RegExp('(?:^| )(?:'+p+')(?= |$)'))}
 function has(s,p){return rx(p).test(s)}
 /* 2=通じる 1=半分 0=まだ */
 function level(r,t){var s=norm(t).join(' ');if(!s)return 0;if(r[3].some(function(g){return g.every(function(p){return has(s,p)})}))return 2;return has(s,r[4])?1:0}
 /* いちばん近い言い方: 合う語の割合が高いもの(同じなら表の先のもの) */
 function near(r,t){var h=norm(t),best=0,bs=-1;r[8].forEach(function(y,i){var w=norm(cueText(y)),used=h.slice(),n=0;w.forEach(function(x){var k=used.indexOf(x);if(k>=0){n+=x.length>3?2:1;used.splice(k,1)}});
   var m=w.reduce(function(a,x){return a+(x.length>3?2:1)},0),v=n/m;if(v>bs+1e-9){bs=v;best=i}});return best}
 /* そのまま言えているか: 表のどれかの文と、語の並びが同じ。1語だけの言いまちがい・言いたしは通す(小さい語の聞きのがしを、まちがいにしないため)。
    ただし、大きい字の語(意味の中心)がちがう時は、ルルが教える(例: I forgot my bag on the train → I left my bag on the train。場所を言う時は leave) */
 function words(y){var o=[];y.split(/\s+/).forEach(function(t){var b=t.indexOf('*')>=0;norm(t.replace(/\*/g,'')).forEach(function(x){o.push([x,b])})});return o}
 function clean(r,t){var h=norm(t);for(var i=0;i<r[8].length;i++){var W=words(r[8][i]),w=W.map(function(x){return x[0]}),miss=alignWords(w,h).t.map(function(x,j){return x.ok?-1:j}).filter(function(j){return j>=0});
   if(miss.length<=(w.length>5?1:0)&&!miss.some(function(j){return W[j]&&W[j][1]})&&h.length-(w.length-miss.length)<=1)return i}return -1}
 self.level=function(v,i,t){return level(TB[v][i],t)};self.near=function(v,i,t){return near(TB[v][i],t)};self.clean=function(v,i,t){return clean(TB[v][i],t)};
 function on(){return !!(R&&G.sid===R.sid&&G.view==='scene'&&G.phase==='cue')}

 /* ---------- 見た目: いつものカンペの紙に、日本語を1つ ---------- */
 var BAG=['...KKKK...','...K..K...','.KKKKKKKK.','.KBBYBBBK.','.KBBYBBBK.','.KBBYBBBK.','.KKKKKKKK.','..K....K..'],PAL={K:'#3a2415',B:'#a86f3d',Y:'#f6c62f'};
 function bag(){var c=document.createElement('canvas');c.width=10;c.height=8;c.className='ltbag';c.setAttribute('aria-hidden','true');var x=c.getContext('2d');BAG.forEach(function(r,j){for(var i=0;i<10;i++){var q=PAL[r.charAt(i)];if(q){x.fillStyle=q;x.fillRect(i,j,1,1)}}});return c}
 function css(){if(document.getElementById('lt0102css'))return;var s=el('style');s.id='lt0102css';
  s.textContent='.cue.lt .ltj{flex:0 0 100%;min-width:0;max-width:100%;box-sizing:border-box;margin:0;display:flex;align-items:center;justify-content:center;gap:12px;color:#10131f;font-weight:900;font-size:clamp(24px,7.4vw,34px);line-height:1.45;text-align:left;word-break:keep-all;overflow-wrap:anywhere;line-break:strict}'
   +'.ltbag{flex:none;width:40px;height:32px;image-rendering:pixelated}.ltbag.hop{animation:lthop .34s steps(5) 1}@keyframes lthop{40%{transform:translateY(-9px)}}'
   +'.cue.lt{align-content:center}.cue .ltsm{position:absolute;left:12px;top:6px;max-width:calc(100% - 66px);white-space:nowrap;color:#136a5e;font-weight:800;font-size:clamp(11px,3.4vw,14px);line-height:1.2}'
   +'@media (prefers-reduced-motion:reduce){.ltbag.hop{animation:none}}';document.head.appendChild(s)}
 /* 日本語を、文の切れ目でだけ折り返す */
 function jtext(p,j){j.split(/(?<=。|、|？)\s*/).forEach(function(x){if(!x)return;var s=el('span','',x);s.style.cssText='display:inline-block;white-space:nowrap';p.appendChild(s)})}
 /* くり返す番: 紙の左上(「カンペ」の字と同じ行)に、日本語を小さく残す。英語の場所はとらない */
 function band(r){var c=document.querySelector('#panel>.cue');if(!r||!c||c.querySelector('.ltsm'))return;css();var p=el('span','ltsm',r[2]);p.setAttribute('lang','ja');c.insertBefore(p,c.firstChild);
  /* 長い語(understand など)が、字の幅の広いスマホで紙の右にはみ出す時だけ、その語を紙の幅まで縮める */
  function slim(){if(!c.isConnected)return;var m=c.getBoundingClientRect().right-10;[].forEach.call(c.querySelectorAll('.w'),function(w){for(var i=0,z=parseFloat(getComputedStyle(w).fontSize);i<30&&z>16&&w.getBoundingClientRect().right>m;i++)w.style.fontSize=(z-=1)+'px'})}
  slim();requestAnimationFrame(slim);later(260,slim)}
 /* 日本語を、紙に収まる大きさにする(聞こえた言葉の場所は、紙の下の余白92pxの中) */
 function fitJ(c,p){var b=p.querySelector('.ltbag');p.style.fontSize='';if(b)b.style.display='';var z=parseFloat(getComputedStyle(p).fontSize),cs=getComputedStyle(c);function over(){return p.offsetHeight>c.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)||p.scrollWidth>p.clientWidth+1||[].some.call(p.querySelectorAll('span'),function(x){return x.getBoundingClientRect().right>p.getBoundingClientRect().right+1})}
  function down(){while(z>17&&over()){z-=1;p.style.fontSize=z+'px'}}
  var z0=z;down();if(over()&&b){b.style.display='none';z=z0;p.style.fontSize=z+'px';down()}}   /* かばんを消すのは、いちばん小さい字でも入らない時だけ。消した分、字は大きくし直す */

 function start(T,r){
  css();micOff();G.cueSil=PREF.silent;G.cueMode=PREF.mode;G.phase='cue';clearPanel();clearInterval(G.typeTimer);msgText.textContent=npcHide()?'':T.npc;G.mute=null;G.kick=null;
  R={sid:G.sid,S:G.scene,T:T,r:r,prev:'',base:'',ses:'',miss:0,half:0,talk:0,quiet:Date.now(),fail:0};
  var card=el('div','cue lt'),lab=el('span','lab','カンペ'),p=el('p','ltj');p.setAttribute('lang','ja');card.appendChild(lab);R.bag=bag();p.appendChild(R.bag);var w=el('span','');jtext(w,r[2]);p.appendChild(w);card.appendChild(p);
  card.appendChild(el('div','stat',''));R.hd=el('div','heard','');card.appendChild(R.hd);panel.appendChild(card);
  var row=el('div','row cuerow microw'),act=R.act=el('button','btn','もういちど');act.type='button';row.appendChild(act);panel.appendChild(row);MICFAB.bind(act);
  act.addEventListener('click',function(){if(!on()||R.talk)return;if(text()){decide();return}R.quiet=Date.now();if(!R.rec)listen()});
  act.addEventListener('contextmenu',function(e){e.preventDefault()});
  if(!T.nh&&!G.scene.d.nohelp){var h=el('button','btn help','ヘルプ');h.type='button';h.addEventListener('click',function(){if(on()&&!R.talk)teach(R.r[8][near(R.r,R.prev+' '+text())],0)});panel.appendChild(h)}
  var me=R,fit=function(){if(R===me&&card.isConnected)fitJ(card,p)};fit();requestAnimationFrame(fit);/* 紙の大きさは、絵が縮んだ後などに変わる。変わるたびに、大きい字から合わせ直す */if(window.ResizeObserver)new ResizeObserver(fit).observe(card);else setTimeout(fit,400);R.iv=setInterval(function(){if(R!==me||G.sid!==me.sid||G.view!=='scene'){if(R===me)micOff();clearInterval(me.iv);if(R===me)R=null;return}if(!on()||me.talk)return;
    if(document.hidden){micOff();me.quiet=Date.now();return}
    if(!me.rec&&!me.rt)again(0);
    if(Date.now()-me.quiet>Q.long)teach(me.r[8][near(me.r,me.prev)],0)},300);
  later((window.gap213?gap213('mic',500):500),function(){if(on())listen()})}
 self.start=start;

 /* ---------- マイク: 言い終わるまで開いておく。閉じられたら、静かに開き直す ---------- */
 function text(){return R?(R.base+' '+R.ses).replace(/\s+/g,' ').trim():''}
 function micOff(){if(!R)return;clearTimeout(R.tm);clearTimeout(R.rt);R.tm=R.rt=0;var c=R.rec;R.rec=null;if(c){try{c.onresult=c.onerror=c.onend=c.onaudiostart=c.onstart=null;c.abort()}catch(e){}}Snd.duck(0);if(R.act){R.act.classList.remove('down','prep');R.act.textContent='もういちど'}}
 function again(ms){var me=R;clearTimeout(R.rt);R.rt=setTimeout(function(){if(R!==me)return;me.rt=0;if(on()&&!me.talk&&!me.rec)listen()},ms)}
 /* 途中経過を重ねて返すスマホ(古い Android)では、伸びた文で置きかえる */
 function join(rs){var o=[],i,t;for(i=0;i<rs.length;i++){t=String(rs[i]&&rs[i][0]&&rs[i][0].transcript||'').replace(/\s+/g,' ').trim();if(!t)continue;var l=o.length-1;if(l>=0&&t.toLowerCase().indexOf(o[l].toLowerCase())===0)o[l]=t;else o.push(t)}return o.join(' ')}
 function silent(){var T=R.T;micOff();clearInterval(R.iv);R=null;T.ltd=1;T.lts=1;T.cue=T.lt[8][0];T.cueJp=T.lt[2];showCue()}
 function listen(){
  if(!on()||R.talk||R.rec)return;var me=R,c,err='',t0=Date.now();try{c=new SR()}catch(e){silent();return}
  R.rec=c;c.lang='en-US';c.continuous=true;c.interimResults=true;c.maxAlternatives=3;R.hd.className='heard live';if(!text())R.hd.textContent='…';
  function mine(){return R===me&&me.rec===c}
  c.onaudiostart=function(){if(mine())micLive(me.act)};
  c.onresult=function(ev){if(!mine())return;if(!on()){micOff();return}var rs=ev.results,l=rs[rs.length-1];me.ses=join(rs);me.alt='';if(l)for(var i=1;i<l.length;i++)if(l[i]&&l[i].transcript&&level(me.r,me.prev+' '+me.ses+' '+l[i].transcript)>level(me.r,me.prev+' '+me.ses))me.alt=l[i].transcript;
   var t=text();if(!t||t===me.last&&!(l&&l.isFinal))return;me.hd.textContent=t;me.quiet=Date.now();
   var n=level(me.r,me.prev+' '+t+' '+me.alt),w=clean(me.r,t)>=0?Q.done:n===2?Q.ok:Q.wait;if(t!==me.last||!me.tm){clearTimeout(me.tm);me.tm=setTimeout(function(){if(R===me&&on())decide()},w)}me.last=t};
  c.onerror=function(ev){err=(ev&&ev.error)||''};
  c.onend=function(){if(!mine())return;me.rec=null;me.base=text();me.ses='';if(!on())return;
   if(/not-allowed|service-not|audio-capture/.test(err)){silent();return}
   me.fail=Date.now()-t0<400?me.fail+1:0;again(me.fail>3?1500:Q.re)};
  try{Snd.duck(1);micPrep(me.act);c.start();setTimeout(function(){if(mine()&&me.act.classList.contains('prep'))micLive(me.act)},1500)}catch(e){me.rec=null;again(600)}}

 /* ---------- 聞こえた言葉を見る ---------- */
 function decide(){
  var t=text(),me=R,all=(me.prev+' '+t+' '+(me.alt||'')).trim(),k=clean(me.r,t),n=level(me.r,all);micOff();me.base=me.ses=me.last=me.alt='';me.hd.className='heard';me.hd.textContent=t;
  self.log={t:t,all:all,n:n,k:k};
  if(k>=0){pass(k);return}
  if(n===2){me.talk=1;hop();Snd.jingle('pass');var y=me.r[8][near(me.r,all)];later(450,function(){if(R!==me)return;npc(me.r[6],function(){me.T.npc=me.r[6];teach(y,1)})});return}
  if(n===1){me.prev=all;if(++me.half>2){teach(me.r[8][near(me.r,all)],0);return}ask(me.r[5]);return}
  if(++me.miss>=3){teach(me.r[8][near(me.r,all)],0);return}
  ask(RETRY[Math.min(me.miss-1,RETRY.length-1)])}
 function hop(){if(R.bag)R.bag.classList.add('hop')}
 function npc(line,cb){var me=R;npcMsg(line,whoNow());spSay=true;var d=0,t0=Date.now();function f(){if(d)return;d=1;spSay=false;later(Math.max(0,700+line.length*26-(Date.now()-t0)),function(){if(R===me)cb()})}sayNpc(line,.95,G.scene.pitch,gd(f));later(line.length*110+4000,f)}   /* 声が出ない時も、文字を読み終わるまで置く */
 function ask(line){var me=R;me.talk=1;me.T.npc=line;npc(line,function(){later(250,function(){if(R!==me)return;me.talk=0;me.quiet=Date.now();me.hd.textContent='';listen()})})}
 function end(T,y){clearInterval(R.iv);micOff();R=null;T.ltd=1;T.cue=y;T.cueJp=T.lt[2]}
 /* はじめから正しく言えた: そのまま先へ */
 function pass(k){var me=R,T=me.T,y=me.r[8][k];me.talk=1;hop();if(me.r[7]){Snd.jingle('pass');later(450,function(){if(R===me)npc(me.r[6],function(){end(T,y);G.phase='pass';G.tries=0;later(gap213('ok',350),advance)})});return}end(T,y);onPass()}
 /* ルルがこっそり教える → いつものカンペでくり返す */
 function teach(y,ok){var me=R,T=me.T,tx=cueText(y),sid=G.sid,d=0;me.talk=1;micOff();end(T,y);G.phase='help';T.ltw=ok?1:2;Array.prototype.forEach.call(panel.querySelectorAll('button'),function(b){b.disabled=true});
  setMsgInstant('Psst... '+tx,'Lulu');luHelp=true;var t0=Date.now();
  function f(){if(d||G.sid!==sid)return;d=1;later(Math.max(350,1500-(Date.now()-t0)),function(){luHelp=false;who.textContent=whoNow()||'';G.tries=0;showCue()})}
  sayLulu('Psst. '+tx,.9,1.35,gd(f));later(tx.length*130+5000,f)}

 /* ---------- 本編の流れにはさむ ---------- */
 var sc0=showCue;showCue=function(){var r=item(),T=r&&G.scene.turns[G.ti];
  if(T&&!T.ltd){if(SR&&!PREF.silent){start(T,r);return}T.ltd=1;T.lts=1;T.cue=r[8][0];T.cueJp=r[2]}
  var v=sc0.apply(this,arguments);if(T)try{band(r)}catch(e){}return v};
 var nt0=npcTurn;npcTurn=function(){var r=item();if(r&&r[1]&&!G.scene.turns[G.ti].ltn){G.scene.turns[G.ti].ltn=1;G.scene.turns[G.ti].npc=r[1]}return nt0.apply(this,arguments)};
 /* 台詞の枠をさわった時: 聞いている間は、マイクを閉じてから読み直す(相手の声を、キングの声として拾わないため)。話している間は何もしない */
 $m('msg').addEventListener('click',function(e){if(!R||G.sid!==R.sid)return;e.stopImmediatePropagation();e.stopPropagation();if(!on()||R.talk)return;var me=R;micOff();me.talk=1;npc(me.T.npc,function(){later(200,function(){if(R===me){me.talk=0;me.quiet=Date.now();listen()}})})},true);
 self.state=function(){return R&&{talk:R.talk,miss:R.miss,half:R.half,prev:R.prev,rec:!!R.rec}};
 return self})();
