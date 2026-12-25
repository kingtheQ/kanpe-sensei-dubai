/* ===== リズムのテーブル(2026-12-25・小さい試作。設計書 docs/pm/deliverables/rhythm-table-design-v1.md) =====
 * 英会話カフェのテーブルで、ルルが ひざ・手・ひざ・手 と拍を刻み、キングが同じ単語を続けて言う。単語だけ → みじかい文。
 *  - このファイルは部品だけ。ゲーム(rhythmtable_game.js)と、切り離した1ページ(lab/rhythm-table/)が、同じものを使う。
 *  - 拍: 手=強い音=大きな印／ひざ=弱く短い音=小さな印。1小節は半拍8つ(偶数=ひざ、奇数=手)。文も、弱い語はひざ、強い語は手に乗る。
 *  - 声を出さないモードでは、音声認識を1度も作らない。下のパッドを拍に合わせて叩いて遊ぶ。
 *  - 画面に点数・割合・回数・合否は出さない。届かなくても止めない(1段ゆっくりにして、いっしょに言って、次へ)。
 *  - 外への送信はこの中には無い(声を文字にするのはブラウザの音声認識。ほかの場面と同じ)。声はスマホの読み上げ(試作の間の仮)。
 *  - 記録は引っかかった単語だけ(REC)。端末の中の1つのキーに「語: [回数, 日付]」だけを置く。声・聞こえた文字は置かない。 */
var RTABLE=(function(){
 var CFG={units:[750,600,500],start:0,tail:1300,ready:1600,lead:160,gap:700};
 /* w=言う単語 / hl=カードで目立たせる字 / ok=聞こえたときに同じ語とみなす綴り / s=短い文 [語, 1=強い(手)・0=弱い(ひざ), 半拍の位置] */
 var ITEMS=[
  {id:'that',w:'that',hl:[0,2],ok:['that','thats','dat'],s:[['Is',0,2],['that',1,3],['all?',1,5]]},
  {id:'then',w:'then',hl:[0,2],ok:['then','than','den'],s:[['And',0,2],['then?',1,3]]},
  {id:'th',w:'thank',hl:[0,2],ok:['thank','thanks','tank'],s:[['Thank',1,1],['you',0,2],['so',1,3],['much!',1,5]]},
  {id:'fl',w:'flight',hl:[0,2],ok:['flight','flights'],s:[['Is',0,2],['that',1,3],['our',0,4],['flight?',1,5]]}];
 var SAY={hi:'Knees, hands! Clap with me, King!',yours:['Your turn, King!','Now you, King!','Go, King!'],nice:['Nice!','Good beat!','I like it!'],all:['Everybody!','All together!'],
  fast:'Faster!',oops:'Oops! Together!',next:'Nice try! Next time!',heard:['I heard that!','Loud and clear!','Oh, I heard you!'],beat:['What a nice beat!','I like that beat!','My feet are moving!'],
  chain:'One more! All together!',bye:'That was fun, King!',again:'One more round!',go:'That was fun. Let\'s go.'};
 var KEYRE=/^[a-z]{1,12}$/;
 /* ---------- 引っかかった単語の記録(端末の中だけ) ---------- */
 function REC(key){
  function load(){var o=null,r={};try{o=JSON.parse(localStorage.getItem(key)||'null')}catch(e){}
   if(o&&o.v===1&&o.w&&typeof o.w==='object')ITEMS.forEach(function(it){var x=o.w[it.w];if(Array.isArray(x)&&x[0]>0)r[it.w]=[Math.min(99,x[0]|0),/^\d{4}-\d\d-\d\d$/.test(x[1])?x[1]:'']});
   return r}
  function put(r){try{if(Object.keys(r).length)localStorage.setItem(key,JSON.stringify({v:1,w:r}));else localStorage.removeItem(key)}catch(e){}}
  return {key:key,load:load,
   add:function(w){if(!KEYRE.test(w))return;var r=load(),d=new Date(),p=function(n){return (n<10?'0':'')+n};r[w]=[Math.min(99,((r[w]||[0])[0])+1),d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())];put(r)},
   pass:function(w){var r=load();if(r[w]){delete r[w];put(r)}},
   clear:function(){try{localStorage.removeItem(key)}catch(e){}}}}
 /* ---------- 言葉の数え方 ---------- */
 function toks(t){return String(t||'').toLowerCase().replace(/[’‘`]/g,"'").replace(/\b(that|what|it)'s\b/g,'$1 is').replace(/[^a-z' ]+/g,' ').replace(/'/g,'').split(/\s+/).filter(Boolean)}
 function count(it,t){return toks(t).filter(function(x){return it.ok.indexOf(x)>=0}).length}
 function same(it,a,b){return a===b||(a===it.w&&it.ok.indexOf(b)>=0)}
 /* 短い文: 並びの順に、聞こえた語が何割あったか */
 function ratio(it,t){
  var a=toks(it.s.map(function(x){return x[0]}).join(' ')),b=toks(t),n=a.length,m=b.length,D=[],i,j;
  for(i=0;i<=n;i++){D.push([]);for(j=0;j<=m;j++)D[i].push(i&&j?(same(it,a[i-1],b[j-1])?D[i-1][j-1]+1:Math.max(D[i-1][j],D[i][j-1])):0)}
  return n?D[n][m]/n:0}
 function sent(it){return it.s.map(function(x){return x[0]}).join(' ')}
 /* タップ: 強い拍(手)の近くに1つでもタップがあれば乗れている。多く叩いても、ひざの所で叩いてもよい */
 function onBeat(taps,beats,u){var tol=Math.max(170,u*.3),hit=beats.filter(function(b){return taps.some(function(t){return Math.abs(t-b)<=tol})}).length;return hit>=Math.ceil(beats.length*.7)}
 /* 確定した文字を足す。Android の Chrome は「ここまで全部」を重ねて返すことがあるので、前の全部で始まる文は置きかえる */
 function join(fin){var out='';fin.forEach(function(t){t=String(t).replace(/\s+/g,' ').trim();if(!t)return;var a=out.toLowerCase(),b=t.toLowerCase();if(out&&b.indexOf(a)===0&&b.length>a.length)out=t;else out=out?out+' '+t:t});return out}

 /* ---------- 見た目 ---------- */
 var CSS='.rt-stage{position:absolute;inset:0;overflow:hidden;z-index:1;background:#b06b48;pointer-events:none}'
  +'.rt-stage img{position:absolute;display:block;image-rendering:pixelated;max-width:none}'
  +'.rt-stage .a{position:absolute;transform-origin:50% 100%;transition:transform .07s steps(2)}.rt-stage .a img{position:static;width:100%;height:auto}'
  +'.rt-stage .lu.clap{transform:translateY(-7%) scale(.97,1.05)}.rt-stage .lu.knee{transform:translateY(1%) scale(1.05,.93)}.rt-stage .ki.clap{transform:translateY(-3%)}'
  +'.rt-stage .lu.yay{animation:rtyay .7s steps(4) 1}@keyframes rtyay{25%{transform:translateY(-12%) scaleX(-1)}50%{transform:translateY(-4%)}75%{transform:translateY(-12%) scaleX(-1)}}'
  +'.rt-stage .fx{position:absolute;opacity:0}.rt-stage .fx.on{opacity:1}.rt-stage .fx svg{display:block;width:100%;height:auto}'
  +'.rt-stage .mk{position:absolute;opacity:0;width:5%}.rt-stage .mk.on{opacity:1;animation:rtmk .5s steps(2) infinite}@keyframes rtmk{50%{transform:translateY(22%)}}'
  +'.rt-wall{position:absolute;top:5%;left:36%;right:14%;display:flex;gap:3%}.rt-wall span{flex:0 0 22.7%;box-sizing:border-box;padding:3px 0 4px;text-align:center;background:#fff6d8;color:#10131f;border:2px solid #10131f;font:800 11px/1.1 "M PLUS Rounded 1c",system-ui,sans-serif;animation:rtpin .3s steps(3) 1}.rt-wall span:nth-child(odd){transform:rotate(-2deg)}.rt-wall span:nth-child(even){transform:rotate(2deg)}@keyframes rtpin{from{transform:translateY(60px) scale(1.6);opacity:0}}'
  +'.rt{flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;font-family:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif;-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}'
  +'.rt-card{flex:1 1 56%;min-height:120px;box-sizing:border-box;background:#fff6d8;color:#10131f;border:3px solid #2a1a10;border-radius:10px;padding:8px 10px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px;overflow:hidden}'
  +'.rt-w{font-weight:900;font-size:clamp(44px,11svh,84px);line-height:1.05;letter-spacing:.02em}.rt-w b{background:#ffe600;border-radius:4px;padding:0 .04em}'
  +'.rt-l{width:100%;display:flex;align-items:flex-end;justify-content:center;gap:4px}.rt-m{display:flex;flex-direction:column;align-items:center;gap:6px;flex:none}.rt-m.s{padding:0 3px}'
  +'.rt-m .d{height:62px;display:flex;align-items:center}.rt-m i{display:block;box-sizing:border-box;background:#10131f;transition:transform .06s steps(2)}'
  +'.rt-m.s i{width:52px;height:52px;border-radius:50%}.rt-m.k i{width:13px;height:13px;border-radius:50%;background:#6b6552}'
  +'.rt-m.on.s i{background:#ffc400;border:4px solid #10131f;transform:scale(1.17)}.rt-m.on.k i{background:#ffc400;border:2px solid #10131f;transform:scale(1.5)}'
  +'.rt-m span{white-space:nowrap;font-weight:900;line-height:1.1}.rt-m.s span{font-size:38px}.rt-m.k span{font-size:19px;font-weight:700;color:#5a5546;padding-bottom:3px}'
  +'.rt-l.w .rt-m.s i{width:48px;height:48px}.rt-l.w{gap:9px}.rt-l.four .rt-m.s span{font-size:23px}.rt-l.four{gap:8px}'
  +'.rt-pad{flex:1 1 40%;min-height:92px;box-sizing:border-box;appearance:none;width:100%;padding:0;margin:0;background:#1a2444;border:3px solid #5b6690;border-radius:12px;display:flex;align-items:center;justify-content:center;touch-action:manipulation;cursor:pointer;color:#8b97bd}'
  +'.rt-pad svg{height:min(46%,96px);width:auto;display:block}.rt-pad.me{border-color:#ffe600;background:#2a3870;color:#ffe600}.rt-pad.hit{background:#ffe600;color:#10131f}.rt-pad.ear svg{animation:rtear .8s steps(2) infinite}@keyframes rtear{50%{transform:scale(1.14)}}'
  +'.rt-box{align-self:stretch;background:#05070f;border:3px double #f4f1e8;border-radius:4px;padding:12px;display:flex;flex-direction:column;gap:6px}'
  +'.rt-box button{appearance:none;background:transparent;border:0;color:#f4f1e8;text-align:left;font:800 20px/1.25 "M PLUS Rounded 1c",system-ui,sans-serif;min-height:52px;padding:6px 6px 6px 32px;position:relative;cursor:pointer}'
  +'.rt-box button.sel:before{content:"\\25B6";position:absolute;left:6px;animation:rtsel 1s steps(2) infinite}@keyframes rtsel{50%{opacity:0}}'
  +'@media (max-height:700px){.rt-m .d{height:42px}.rt-m.s i,.rt-l.w .rt-m.s i{width:36px;height:36px}.rt-m.s span{font-size:27px}.rt-card{padding:4px 8px}}'
  +'@media (prefers-reduced-motion:reduce){.rt-stage .a,.rt-m i{transition:none}}';
 function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 /* 小さなドットの印(人物の絵ではない): 文字の並び1つが1ドット */
 function dots(rows,fill){var NS='http://www.w3.org/2000/svg',s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 '+rows[0].length+' '+rows.length);s.setAttribute('shape-rendering','crispEdges');s.setAttribute('aria-hidden','true');
  rows.forEach(function(r,y){for(var x=0;x<r.length;x++){var c=r.charAt(x);if(c==='.')continue;var q=document.createElementNS(NS,'rect');q.setAttribute('x',x);q.setAttribute('y',y);q.setAttribute('width',1);q.setAttribute('height',1);q.setAttribute('fill',c==='o'?'#10131f':fill||'currentColor');s.appendChild(q)}});return s}
 var HAND=['...x.x.x....','...x.x.x.x..','...x.x.x.x..','...x.x.x.x..','...x.x.x.x..','.x.xxxxxxx..','.x.xxxxxxx..','.xxxxxxxxx..','..xxxxxxxx..','...xxxxxxx..','...xxxxxx...','....xxxx....'],
  MIC=['....xxxx....','...xxxxxx...','...xxxxxx...','...xxxxxx...','.x.xxxxxx.x.','.x.xxxxxx.x.','.x..xxxx..x.','.xx......xx.','..xxxxxxxx..','.....xx.....','.....xx.....','...xxxxxx...'],
  BURST=['x.....x.....x','.x....x....x.','..x...x...x..','.............','xx.........xx'],PAT=['x..x..x'],ARW=['ooooooooo','oxxxxxxxo','.oxxxxxo.','..oxxxo..','...oxo...','....o....'];
 function css(){if(document.getElementById('rtcss'))return;var s=el('style');s.id='rtcss';s.textContent=CSS;document.head.appendChild(s)}
 /* テーブルのまわりを大きく見せる: 背景 1536x960 のうち (245,400) から 768x480。人物は今ある立ち絵(手拍子・ひざの絵が届くまで、体の上下で見せる仮の形) */
 var RX=245,RY=400,RW=768,RH=480;
 function scene(o){
  css();var st=el('div','rt-stage'),bg=el('img');bg.alt='';bg.src=o.art+'nairobi-eikaiwa-cafe-v1.png';bg.style.cssText='width:'+(1536/RW*100)+'%;left:'+(-RX/RW*100)+'%;top:'+(-RY/RH*100)+'%';st.appendChild(bg);
  function man(src,cx,by,w,h,c){var d=el('div','a '+c),im=el('img');im.alt='';im.src=o.art+src;d.appendChild(im);d.style.cssText='width:'+(w/RW*100)+'%;left:'+((cx-w/2-RX)/RW*100)+'%;top:'+((by-h-RY)/RH*100)+'%';st.appendChild(d);return d}
  function fx(rows,cx,y,w,c,fill){var d=el('div',c);d.appendChild(dots(rows,fill));d.style.cssText='width:'+(w/RW*100)+'%;left:'+((cx-w/2-RX)/RW*100)+'%;top:'+((y-RY)/RH*100)+'%';st.appendChild(d);return d}
  var v={st:st};
  v.te=man('teacher-stand-front.png',446,728,172,286,'te');v.lu=man('room-lulu-idle.png',585,868,149,199,'lu');v.ki=man('npc/hall-king-back.png',926,872,148,248,'ki');
  v.b=fx(BURST,585,622,112,'fx','#ffe600');v.p=fx(PAT,585,846,96,'fx','#fff6d8');v.m=fx(ARW,926,578,44,'mk','#ffe600');
  v.wall=el('div','rt-wall');st.appendChild(v.wall);o.stage.appendChild(st);return v}

 /* ---------- 本体 ----------
    o: stage(絵の枠) panel(下の枠) art(絵の置き場) clap(手拍子の音) SR()(音声認識の作り手か null) silent() clapVol() voiceVol() duck(b) alive() paused() msg(文,名前) tname(先生の名札) pick(文,次) done() log(記録) key(保存キー) unit(速さを固定) beat(キングの番も拍の音を出す) only(1つの語だけ・1回だけ) */
 var cur=null;
 function open(o){
  if(cur)cur.stop();
  var rec=REC(o.key||'kanpe-rtable-v1'),V=scene(o),box=el('div','rt'),card=el('div','rt-card'),pad=el('button','rt-pad');
  pad.type='button';pad.setAttribute('aria-label','Clap');
  o.panel.textContent='';box.appendChild(card);box.appendChild(pad);o.panel.appendChild(box);
  var S={on:1,ph:'',it:null,q:[],T0:0,u:o.unit||CFG.units[CFG.start],lv:CFG.start,i:0,lane:null,snd:1,king:0,taps:[],L:null,lat:140,step:null,pz:0,marks:[],noSR:0,seq:[]};
  var AC=null,BUF=null,said=0;
  function now(){return performance.now()}
  function log(k,x){x=x||{};x.k=k;x.it=S.it?S.it.w:'';x.u=S.u;if(o.log)try{o.log(x)}catch(e){}}
  function vol(f){try{var x=f?+f():1;return isFinite(x)?Math.max(0,Math.min(1.5,x)):1}catch(e){return 1}}
  function quiet(){try{return !!(o.silent&&o.silent())}catch(e){return false}}
  /* ---- 音 ---- */
  function audio(){try{var C=window.AudioContext||window.webkitAudioContext;if(!C)return;if(!AC){AC=new C();fetch(o.clap).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(b){return new Promise(function(y,n){AC.decodeAudioData(b,y,n)})}).then(function(b){BUF=b}).catch(function(){})}if(AC.state==='suspended')AC.resume()}catch(e){}}
  function snd(hand,v,at){   /* at=鳴らす時刻(performance.now)。省略=いま */
   v*=vol(o.clapVol);if(!AC||v<=0)return;
   try{var t=AC.currentTime+(at==null?0:Math.max(0,(at-now())/1000)),g=AC.createGain();g.connect(AC.destination);
    if(hand&&BUF){var s=AC.createBufferSource();s.buffer=BUF;g.gain.value=v;s.connect(g);s.start(t);return}
    var f=AC.createOscillator();f.type='triangle';f.frequency.setValueAtTime(hand?420:170,t);f.frequency.exponentialRampToValueAtTime(hand?200:80,t+.09);g.gain.setValueAtTime(v*.8,t);g.gain.exponentialRampToValueAtTime(.001,t+.12);f.connect(g);f.start(t);f.stop(t+.14)}catch(e){}}
  function speak(t,rate){
   var v=vol(o.voiceVol);if(v<=0||!window.speechSynthesis||!window.SpeechSynthesisUtterance)return;
   try{var sy=window.speechSynthesis;if(sy.speaking||sy.pending)sy.cancel();var x=new SpeechSynthesisUtterance(t),t0=now();x.lang='en-US';x.rate=rate||1;x.pitch=1.4;x.volume=Math.min(1,v);
    x.onstart=function(){var d=now()-t0;if(d>=0&&d<900)S.lat=Math.min(420,S.lat*.6+d*.4)};S.say=x;sy.speak(x)}catch(e){}}
  function hush(){try{if(window.speechSynthesis)window.speechSynthesis.cancel()}catch(e){}}
  /* ---- 拍の時計: 半拍ごと。音は少し先に予約、絵は同じ時刻に動かす ---- */
  function T(i){return S.T0+i*S.u/2}
  function at(t,fn){S.q.push({t:t,fn:fn})}
  function clock(){S.T0=now()+420;S.i=0;S.q=[]}
  function speed(u){if(u===S.u)return;var k=S.i,t=T(k);if(k%2){k++;t=T(k);beatOut(S.i);S.i=k}S.u=u;S.T0=t-k*u/2}
  function beatOut(i){var t=T(i),hand=i%2===1;if(S.snd>0)snd(hand,(hand?1:.45)*S.snd,t);at(t,function(){show(i,hand)})}
  function tick(){
   if(!S.on)return;if(o.alive&&!o.alive()){stop();return}
   var pz=document.hidden||(o.paused&&o.paused());
   if(pz){if(!S.pz){S.pz=1;S.q=[];earOff();hush()}return}
   if(S.pz){S.pz=0;clock();S.snd=1;if(S.step)S.step();return}
   if(S.ph==='end')return;
   var n=now();while(T(S.i)<n+130){beatOut(S.i);S.i++}
   for(var k=0;k<S.q.length;){if(S.q[k].t<=n){var f=S.q.splice(k,1)[0].fn;f();if(!S.on)return}else k++}}
  function pulse(e,c,ms){if(!e)return;e.classList.remove('clap','knee');e.classList.add(c);setTimeout(function(){e.classList.remove(c)},ms)}
  function show(i,hand){
   var ms=Math.min(150,S.u*.24);pulse(V.lu,hand?'clap':'knee',ms);if(hand&&(S.king||S.all))pulse(V.ki,'clap',ms);
   var f=hand?V.b:V.p;f.classList.add('on');setTimeout(function(){f.classList.remove('on')},ms);
   var L=S.lane;if(!L)return;var k=L.at[i-L.b];if(k==null)return;
   S.marks.forEach(function(m,j){m.classList.toggle('on',j===k)});var m=S.marks[k];setTimeout(function(){if(m)m.classList.remove('on')},S.u*.42);
   if(hand&&quiet()&&!S.king)padHit()}
  function padHit(){pad.classList.add('hit');setTimeout(function(){pad.classList.remove('hit')},110)}
  /* マイクの印は、本当に聞いている間だけ。ほかは手の印 */
  function icon(){var q=!S.L||!S.L.open,k=q?'h':'m';if(pad.__k===k)return;pad.__k=k;pad.textContent='';pad.appendChild(dots(q?HAND:MIC))}
  pad.addEventListener('pointerdown',function(e){e.preventDefault();audio();padHit();var n=now();S.taps.push(n);if(!S.L)snd(true,.9);log('tap')});
  /* ---- カード(字と拍の印) ---- */
  function word(it){var w=el('div','rt-w'),a=it.hl[0],b=it.hl[1];if(a)w.appendChild(document.createTextNode(it.w.slice(0,a)));w.appendChild(el('b','',it.w.slice(a,b)));if(b<it.w.length)w.appendChild(document.createTextNode(it.w.slice(b)));return w}
  function lane(ms,cls){var l=el('div','rt-l '+(cls||''));S.marks=ms.map(function(m){var x=el('div','rt-m '+(m[1]?'s':'k')),d=el('div','d');d.appendChild(el('i'));x.appendChild(d);if(m[0])x.appendChild(el('span','',m[0]));l.appendChild(x);return x});return l}
  function fit(l){try{var k=1;l.style.zoom='';while(l.scrollWidth>l.clientWidth+1&&k>.6){k-=.05;l.style.zoom=k}}catch(e){}}
  var EIGHT=[0,1,2,3,4,5,6,7].map(function(i){return ['',i%2]});
  function paint(k){
   card.textContent='';var l,at={},it=S.it;
   if(k==='warm'){l=lane([['knee',0],['CLAP',1],['knee',0],['CLAP',1]]);for(var i=0;i<8;i++)at[i]=i%4}
   else if(k==='word'){card.appendChild(word(it));l=lane(EIGHT,'w');for(var j=0;j<8;j++)at[j]=j}
   else if(k==='sent'){l=lane(it.s);it.s.forEach(function(x,n){at[x[2]]=n})}
   else{l=lane(S.seq.map(function(x){return [x.w,1]}),'four');S.seq.forEach(function(x,n){at[n*2+1]=n})}
   card.appendChild(l);fit(l);S.at=at}
  /* ---- 1小節 ---- */
  function next(lead){var b=S.i;while(b%4||T(b)<now()+(lead||0))b++;return b}
  function bar(p,done){
   var b=next(p.lead||CFG.lead);S.lane=null;
   at(T(b)-140,function(){S.snd=p.snd});   /* 音は130ミリ秒先まで予約するので、その前に大きさを決める */
   at(T(b)-20,function(){S.king=p.king?1:0;S.all=p.all?1:0;S.lane={b:b,at:S.at};S.taps=[];S.b=b;S.ph=p.ph;V.m.classList.toggle('on',!!p.king);pad.classList.toggle('me',!!(p.king||p.all));if(p.go)p.go(b)});
   if(p.say==='word')for(var k=1;k<8;k+=2)(function(i){at(T(b+i)-Math.min(S.lat,S.u*.45),function(){speak(S.it.w,S.u<600?1.25:1.05)})})(k);
   if(p.say==='sent')at(T(b+S.it.s[0][2])-S.lat,function(){speak(sent(S.it),S.u>=700?.8:S.u>=600?.95:1.1)});
   if(p.say==='chain')S.seq.forEach(function(x,n){at(T(b+n*2+1)-Math.min(S.lat,S.u*.45),function(){speak(x.w,S.u<600?1.25:1.05)})});
   at(T(b+8)-10,function(){S.lane=null;S.king=0;S.all=0;V.m.classList.remove('on');pad.classList.remove('me');done(b)})}
  function strong(b){return Object.keys(S.at).filter(function(k){return k%2==1}).map(function(k){return T(b+ +k)})}
  /* ---- 聞く(声を出すモードだけ)。話す時間が来る前に開き、開いたのを見てから小節を始める ---- */
  function earOn(go){
   var C=quiet()||S.noSR?null:o.SR&&o.SR();if(!C){go();return}
   var L=S.L={raw:[],fin:[],it:'',txt:'',n:0,t0:now(),rd:0,first:0,err:'',end:0,re:0,dead:0},gone=0;
   function ready(){if(gone||L.dead)return;gone=1;L.rd=Math.round(now()-L.t0);L.open=!L.err;icon();go()}
   function begin(){
    var r;try{r=new C()}catch(e){L.err='make';S.noSR=1;ready();return}
    L.r=r;r.lang='en-US';r.continuous=true;r.interimResults=true;r.maxAlternatives=1;
    var base=L.fin.slice();
    r.onaudiostart=ready;r.onstart=function(){setTimeout(ready,450)};
    r.onresult=function(ev){if(L.dead)return;var f=base.slice(),im='',i,row=[];for(i=0;i<ev.results.length;i++){var x=ev.results[i],t=String(x[0]&&x[0].transcript||'').replace(/\s+/g,' ').trim();row.push((x.isFinal?'':'~')+t);if(x.isFinal)f.push(t);else im+=(im?' ':'')+t}
     L.fin=f;L.it=im;var a=join(f);L.txt=(a+(im?' '+im:'')).trim();L.n=count(S.it,L.txt);if(!L.first)L.first=Math.round(now()-(L.bt||L.t0));L.last=now();
     if(L.raw.length<60)L.raw.push([Math.round(now()-(L.bt||L.t0)),row.join(' | ')])};
    r.onerror=function(ev){L.err=String(ev&&ev.error||'error');if(/not-allowed|service-not-allowed|audio-capture/.test(L.err))S.noSR=1};
    r.onend=function(){L.end=1;if(L.dead||S.L!==L)return;if(!gone){ready();return}if(!L.fini&&!S.noSR&&L.re<2){L.re++;L.end=0;setTimeout(function(){if(!L.dead&&S.L===L&&!L.fini)begin()},60)}};
    try{r.start()}catch(e){L.err='start';ready()}}
   if(o.duck)try{o.duck(1)}catch(e){}
   S.snd=o.beat?.5:0;pad.classList.add('ear');begin();setTimeout(ready,CFG.ready)}
  function earOff(){var L=S.L;S.L=null;icon();pad.classList.remove('ear');if(!L)return;L.dead=1;try{if(L.r)L.r.abort()}catch(e){}}
  function earEnd(enough,done){   /* 小節のあと、遅れて返る文字を少し待ってから閉じる */
   var L=S.L;if(!L){done(null);return}var t0=now(),fin=0;
   function out(){if(fin)return;fin=1;if(S.L===L)earOff();done({txt:L.txt,n:L.n,raw:L.raw,err:L.err,rd:L.rd,first:L.first,re:L.re})}
   function look(){if(S.L!==L||!S.on)return;var n=now();
    if((L.txt&&!L.it&&enough(L)&&n-L.last>250)||n-t0>CFG.tail){L.fini=1;try{L.r.stop()}catch(e){}var w=now();(function z(){if(S.L!==L||!S.on)return;if(L.end||now()-w>700)out();else at(now()+40,z)})();return}
    at(n+50,look)}
   look()}
  /* ---- 流れ ---- */
  function msg(t,w){if(o.msg)o.msg(t,w==null?'Lulu':w)}
  function any(a){return a[said++%a.length]}
  function go(ph,f){S.step=function(){S.ph=ph;icon();f()};S.step()}
  function king(p,done){   /* キングの番。声: 聞きながら1小節／声なし: 叩いた拍を見る */
   earOn(function(){
    if(!S.on||S.pz)return;
    var L=S.L;
    bar({ph:p.ph,king:1,snd:L?(o.beat?.5:0):.4,lead:L?120:CFG.lead,go:function(b){if(L)L.bt=T(b)}},function(b){
     if(!L){var ok=quiet()?onBeat(S.taps,strong(b),S.u):true;log('tapbar',{ok:ok,taps:S.taps.length,stage:p.ph});S.snd=.6;done({ok:ok,none:!quiet()});return}
     S.ph=p.ph+'-wait';earEnd(p.enough,function(r){S.snd=.6;log('ear',{stage:p.ph,n:r.n,txt:r.txt,raw:r.raw,err:r.err,rd:r.rd,first:r.first,re:r.re});r.ok=p.judge(r);done(r)})})})}
  function warm(){go('warm',function(){S.it=null;paint('warm');msg(SAY.hi);bar({ph:'warm',snd:1,all:1},function(){bar({ph:'warm',snd:1,all:1},function(){if(o.only)solo();else item(0)})})})}
  function item(k){
   if(k>=S.seq.length){chain();return}
   go('listen',function(){S.it=S.seq[k];S.k=k;S.miss=0;paint('word');msg(S.it.w+', '+S.it.w+', '+S.it.w+', '+S.it.w+'!');
    bar({ph:'listen',snd:.7,say:'word'},function(){myWord(k)})})}
  function myWord(k){go('word',function(){paint('word');msg(any(SAY.yours));king({ph:'word',enough:function(L){return L.n>=4},judge:function(r){return r.n>=3}},function(r){S.w=r;
    if(quiet()&&!r.ok&&!S.miss){S.miss=1;msg(SAY.oops)}else msg(r.ok&&!r.none?any(SAY.nice)+' '+any(SAY.all):any(SAY.all));together(k)})})}
  function together(k){go('all',function(){paint('word');bar({ph:'all',snd:.8,say:'word',all:1},function(){sentence(k)})})}
  function sentence(k){go('sent-listen',function(){paint('sent');msg(sent(S.it));bar({ph:'sent-listen',snd:.7,say:'sent'},function(){mySent(k,0)})})}
  function mySent(k,again){go('sent',function(){paint('sent');msg(any(SAY.yours));
    king({ph:'sent',enough:function(L){return ratio(S.it,L.txt)>=.99},judge:function(r){return ratio(S.it,r.txt)>=.7}},function(r){
     var hush1=!quiet()&&!r.none&&!r.txt,good=r.ok||r.none||(hush1&&S.noSR);
     if(hush1&&!good){S.empty=(S.empty||0)+1;if(S.empty>1){msg(any(SAY.all));wall();gap(function(){item(k+1)});return}}   /* 何も返らないのはマイクの都合のことが多い。いっしょに言うのは最初の1回だけにして、あとは止めずに次へ */
     if(good){if(!again&&!quiet()&&r.txt)rec.pass(S.it.w);cheer(k,again);return}
     if(!again){slow(k);return}
     if(!quiet()&&r.txt&&!count(S.it,r.txt))rec.add(S.it.w);   /* 2回とも届かず、その単語が聞こえなかったときだけ残す。何も聞こえなかった(マイクの都合)ときは残さない */
     msg(SAY.next);wall();gap(function(){item(k+1)})})})}
  function slow(k){go('slow',function(){paint('sent');msg(SAY.oops);if(!o.unit&&S.lv>0){S.lv--;speed(CFG.units[S.lv])}bar({ph:'slow',snd:.9,say:'sent',all:1},function(){mySent(k,1)})})}
  function cheer(k,again){go('cheer',function(){S.lane=null;msg(any(quiet()?SAY.beat:SAY.heard),o.tname||'');V.lu.classList.remove('yay');void V.lu.offsetWidth;V.lu.classList.add('yay');wall();
    var up=!again&&!o.unit&&S.lv<CFG.units.length-1&&k<S.seq.length-1;
    gap(function(){if(up){S.lv++;speed(CFG.units[S.lv]);msg(SAY.fast);gap(function(){item(k+1)},.6)}else item(k+1)})})}
  function gap(f,m){at(now()+CFG.gap*(m||1.6),f)}
  function wall(){if(S.pinned.indexOf(S.it)<0){V.wall.appendChild(el('span','',S.it.w));S.pinned.push(S.it)}}
  function chain(){go('chain',function(){S.it=S.seq[S.seq.length-1];paint('chain');msg(SAY.chain);bar({ph:'chain',snd:.9,say:'chain',all:1},function(){bar({ph:'chain',snd:.9,say:'chain',all:1},end)})})}
  /* たしかめ用(lab): 1つの語をキングの番だけ1小節。結果は log で渡す */
  function solo(){go('word',function(){S.it=S.seq[0];paint('word');msg('');king({ph:'word',enough:function(){return false},judge:function(r){return r.n>=3}},function(r){stop();o.done(r)})})}
  function end(){
   S.ph='end';S.step=null;S.q=[];S.lane=null;earOff();if(o.duck)try{o.duck(0)}catch(e){}V.lu.classList.add('yay');msg(SAY.bye);speak(SAY.bye,1);
   o.panel.textContent='';var b=el('div','rt-box'),used=0,bs=[[SAY.again,again],[SAY.go,function(){stop();o.done()}]].map(function(r,i){var x=el('button',i?'':'sel',r[0]);x.type='button';
    ['focus','pointerenter','pointerdown'].forEach(function(ev){x.addEventListener(ev,function(){bs.forEach(function(y,j){y.classList.toggle('sel',j===i)})})});
    x.addEventListener('click',function(){if(used||!S.on)return;used=1;hush();(o.pick||function(t,f){speak(t,.95);setTimeout(f,1100)})(r[0],function(){if(S.on)r[1]()})});b.appendChild(x);return x});
   o.panel.appendChild(b)}
  function again(){V.wall.textContent='';o.panel.textContent='';o.panel.appendChild(box);begin()}
  function begin(){
   S.pinned=[];S.empty=0;var r=rec.load(),a=ITEMS.filter(function(x){return r[x.w]}),b=ITEMS.filter(function(x){return !r[x.w]});   /* 前に引っかかった語から先に出す */
   S.seq=o.only?ITEMS.filter(function(x){return x.w===o.only}):a.concat(b);
   S.lv=CFG.start;S.u=o.unit||CFG.units[S.lv];audio();clock();warm()}
  function stop(){if(!S.on)return;S.on=0;clearInterval(tm);S.q=[];earOff();hush();if(o.duck)try{o.duck(0)}catch(e){}
   if(V.st.parentNode)V.st.parentNode.removeChild(V.st);if(box.parentNode)box.parentNode.removeChild(box);if(AC)try{AC.close()}catch(e){}if(cur===api)cur=null}
  var tm=setInterval(tick,12);
  var api={stop:stop,state:function(){return {on:S.on,ph:S.ph,it:S.it?S.it.w:'',k:S.k,u:S.u,lv:S.lv,ear:!!S.L,icon:pad.__k||'',king:S.king,lat:Math.round(S.lat),seq:S.seq.map(function(x){return x.w}),strong:S.lane?strong(S.lane.b).map(function(t){return t-now()}):[],wall:V.wall.children.length}}};
  cur=api;begin();return api}
 return {CFG:CFG,ITEMS:ITEMS,SAY:SAY,REC:REC,css:css,open:open,cur:function(){return cur},_t:{toks:toks,count:count,ratio:ratio,onBeat:onBeat,join:join,sent:sent}}})();
