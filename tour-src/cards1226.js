/* ===== ルルのポケットの「集めたカード」(キング 2026-12-26) =====
   キングの言葉: 「集めた単語カードを、ルルのポケットからあとで見られるようにしてください。」「集めたカードだけが並ぶ。まだ集めていないカードは出さない」
   「カードを1回タップすると、その語が発音される。声は、選んでいる先生の声で切り替わる」「指でスワイプすると、次のカードが表示される。前のカードにも戻れる」
   「キングがその語を発音して練習できる。うまく言えたらカードが光る」「画面に『復習』『テスト』『測定』の言葉は出さない」
   ・集めた記録は、英会話カフェのレッスン(cafe242.js の lesPick)が端末に残す kanpe-les1223-v1 = {都市:{語:回数}} を読むだけ。このファイルは保存に何も書かない・消さない。
   ・めくる動きは、ブラウザ本来の横スクロール(scroll-snap)。指にぴったりついてきて、1回のスワイプで1枚。
   ・声: 選んでいる先生(school208.js の TEACHER_NOW)の声。まだ選んでいなければルルの声。say() をそのまま使う(新しい送り先はない)。
     待たせないため、いま見えているカードと、となりのカードの声を先に作っておく(AZV.get。タップしたらすぐ鳴る)。
   ・聞き取り: ふだんの発音と同じブラウザの音声認識(SR。「こえを ださない モード」では micGate1224 が開かない)と、ふだんの会話と同じ判定(analyze)。
     1語だけなので、同じ音の別のつづり(clothes と close)と、認識の2番目以降の候補も「言えた」にする。録音しない・点数を出さない・発音の記録(kanpe-pron-v1)にも書かない。 */
var PCARD=(function(){
 var D=/*PCARDDATA*/null;
 var LKEY='kanpe-les1223-v1',OV=null,L=[],cur=0,flt='',rec=null,recOn=0,glow={},ui={},tok=0,rafS=0,said=-1;
 function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 function base(){try{return ARTBASE}catch(e){return '../assets/art/'}}
 /* ---------- 集めたカード(読むだけ) ---------- */
 function mem(){try{var o=JSON.parse(localStorage.getItem(LKEY)||'null');return (o&&typeof o==='object'&&!Array.isArray(o))?o:{}}catch(e){return {}}}
 function got(code){var m=mem()[code];if(!m||typeof m!=='object'||Array.isArray(m)||!D.w[code])return [];
  return D.w[code].filter(function(w){return Object.prototype.hasOwnProperty.call(m,w[0])&&(m[w[0]]|0)>0}).map(function(w){return {c:code,w:w[0],p:w[1],f:w[2],ms:w[3],mp:w[4],tip:w[5],h:w[6]?w[6].split(' '):[]}})}
 function cities(){return D.o.filter(function(c){return got(c).length})}
 function count(){return D.o.reduce(function(n,c){return n+got(c).length},0)}
 function here(){try{return CAF242&&Object.keys(CAF242._D().c).filter(function(c){return c!=='hnd'})[0]||''}catch(e){return ''}}
 /* ---------- 声 ---------- */
 function teacher(){try{var t=typeof window.TEACHER_NOW==='function'?window.TEACHER_NOW():null;if(t&&t.sp)return {sp:t.sp,pitch:1}}catch(e){}return {sp:'lulu',pitch:1.35}}
 function warm(i){var x=L[i];if(!x)return;try{var T=teacher(),p=AZV.prep(x.w,.95,T.pitch,T.sp);if(p)AZV.get(p.vo,x.w,p.rate).catch(function(){})}catch(e){}}
 function hush(){tok++;said=-1;try{stopSay()}catch(e){}[].forEach.call(OV?OV.querySelectorAll('.pc.on'):[],function(e){e.classList.remove('on')})}
 function speak(i,done){var x=L[i];if(!x)return;hush();said=i;var my=tok,T=teacher(),c=ui.cards[i];c.classList.add('on');
  say(x.w,.95,T.pitch,function(){if(my!==tok)return;c.classList.remove('on');if(done)done()},T.sp)}
 /* ---------- 言ってみる ---------- */
 function canMic(){try{return !!SR&&!PREF.silent}catch(e){return false}}
 function toks(s){var o=[];String(s).split(/\s+/).forEach(function(t){o=o.concat(expandTok(t))});return o}
 /* alts=認識の候補。1つでも「その語」になっていれば言えた */
 function judge(x,alts){var want=x.w.split(' '),j=want.join('');
  return alts.some(function(a){var h=toks(a);if(!h.length)return false;
   if(analyze(want,a).okN>=want.length)return true;
   for(var i=0;i<h.length;i++){var s='';for(var k=i;k<h.length&&s.length<j.length;k++){s+=h[k];if(s===j)return true}}   /* bird cage = birdcage、sealion = sea lion */
   return x.h.some(function(k){return h.indexOf(k)>=0})})}
 function mic(st){ui.mic.className='mc '+st;ui.ml.textContent=st==='prep'?'…':st==='live'?'きいてます…':'いってみる'}
 function heard(t,ng){ui.hd.textContent=t||'';ui.hd.className='hd'+(ng?' ng':'')}
 function micEnd(){var r=rec;rec=null;if(r){try{r.abort()}catch(e){}}try{Snd.duck(0)}catch(e){}mic('')}
 function win(i){var c=ui.cards[i];glow[L[i].c+':'+L[i].w]=1;c.classList.remove('win');void c.offsetWidth;c.classList.add('gold','win');heard('');
  try{Snd.jingle('pass')}catch(e){}}
 function result(i,alts){
  if(judge(L[i],alts)){win(i);return}
  heard(alts[0],1);var my=tok;setTimeout(function(){if(OV&&my===tok&&cur===i)speak(i)},700)}   /* 違って聞こえた: 聞こえた文字を青で見せて、先生がもう一度言う。ブザーも点数も出さない */
 function listen(){
  if(rec){try{rec.stop()}catch(e){}return}
  if(!canMic())return;hush();heard('');var i=cur,r,fin=false,last='',err='';
  try{r=new SR()}catch(e){noMic();return}
  rec=r;r.lang='en-US';r.interimResults=true;r.maxAlternatives=5;r.continuous=false;
  r.onresult=function(ev){if(rec!==r)return;var rs=ev.results[ev.results.length-1],a=[],k;for(k=0;k<rs.length;k++)a.push(rs[k].transcript);
   if(!rs.isFinal){last=a[0]||last;return}
   if(!a.join('').trim())return;fin=true;micEnd();result(i,a)};
  r.onerror=function(ev){err=(ev&&ev.error)||'error'};
  r.onaudiostart=function(){if(rec===r)mic('live')};
  r.onend=function(){if(rec!==r)return;micEnd();if(!OV||fin)return;
   if(err==='not-allowed'||err==='service-not-allowed'||err==='audio-capture'){noMic();return}
   if(last){result(i,[last]);return}
   heard(err==='network'?'ネットワークエラー':'きこえませんでした')};
  try{Snd.duck(1)}catch(e){}
  try{mic('prep');r.start();setTimeout(function(){if(rec===r&&ui.mic.classList.contains('prep'))mic('live')},1500);
   setTimeout(function(){if(rec===r){try{r.stop()}catch(e){}}},8000)}
  catch(e){micEnd();noMic()}}
 function noMic(){rec=null;ui.mic.hidden=true;heard('マイクが使えません')}
 /* ---------- 画面 ---------- */
 var CSS='#pcard{position:fixed;inset:0;z-index:10070;background:#1d2a4d;color:#fffaf0;display:flex;flex-direction:column;box-sizing:border-box;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px);font-family:"M PLUS Rounded 1c",system-ui,sans-serif;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none;overflow:hidden}'
 +'#pcard .hb{flex:none;display:flex;align-items:center;gap:10px;padding:10px 14px 6px}#pcard .hb b{font-size:18px}#pcard .hb i{font-style:normal;font-weight:800;font-size:18px;color:#ffe600}'
 +'#pcard .hb button,#pcard .ct button{font:inherit;font-weight:800;cursor:pointer;touch-action:manipulation}'
 +'#pcard .hb button{margin-left:auto;min-height:44px;padding:0 16px;font-size:15px;background:#fffaf0;color:#1d2a4d;border:3px solid #10131f;border-radius:8px}'
 +'#pcard .ct{flex:none;display:flex;gap:8px;overflow-x:auto;padding:2px 14px 8px;scrollbar-width:none}#pcard .ct::-webkit-scrollbar,#pcard .tr::-webkit-scrollbar{display:none}'
 +'#pcard .ct button{flex:none;min-height:36px;padding:0 14px;font-size:14px;background:transparent;color:#fffaf0;border:2px solid #7f8bb0;border-radius:18px}#pcard .ct button.sel{background:#ffe600;border-color:#ffe600;color:#10131f}'
 +'#pcard .tr{flex:1;min-height:0;display:flex;align-items:center;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;scrollbar-width:none;-webkit-overflow-scrolling:touch}'
 +'#pcard .sl{flex:none;scroll-snap-align:center;scroll-snap-stop:always;display:flex;justify-content:center;align-items:center;height:100%}#pcard .pad{flex:none}'
 +'#pcard .pc{position:relative;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding:12px 12px 14px;background:#fffaf0;color:#10131f;border:5px solid #10131f;border-radius:16px;cursor:pointer;will-change:transform;touch-action:pan-x}'
 +'#pcard .pc:active{background:#fff3d6}#pcard .pc.on{border-color:#2f86d8}'
 +'#pcard .im{display:block;image-rendering:pixelated;image-rendering:crisp-edges;pointer-events:none;-webkit-user-drag:none}'
 +'#pcard .w{font-weight:800;line-height:1.15;white-space:nowrap}#pcard .p{font-weight:700;line-height:1.25;white-space:nowrap;font-family:"Noto Sans",Roboto,"Segoe UI",system-ui,sans-serif}#pcard .w u,#pcard .p u{text-decoration:none;background:#ffe600;border-radius:4px;box-shadow:0 0 0 2px #ffe600}'
 +'#pcard .tip{width:100%;box-sizing:border-box;padding:9px 12px 10px;background:#fff;border:3px solid #10131f;border-radius:10px;font-weight:700;font-size:17px;line-height:1.5;text-align:left;word-break:auto-phrase;text-wrap:pretty}#pcard .tip em{display:inline-block;margin-right:8px;padding:0 8px;font-style:normal;font-size:13px;line-height:20px;color:#fffaf0;background:#1d2a4d;border-radius:4px;vertical-align:1px}'
 +'#pcard .so{position:absolute;right:6px;top:6px;width:40px;height:40px;display:flex;align-items:center;justify-content:center;color:#6b7596;background:#fffaf0;border-radius:10px}#pcard .pc.on .so{color:#2f86d8}'
 +'#pcard .pc.gold{border-color:#ffc400;box-shadow:0 0 0 4px #ffe600}#pcard .pc.win{animation:pcwin .9s ease-out}'
 +'@keyframes pcwin{0%{box-shadow:0 0 0 4px #ffe600,0 0 0 0 #fff}25%{background:#fff7b0;box-shadow:0 0 0 14px #ffe600,0 0 46px 26px #fff2a0}100%{box-shadow:0 0 0 4px #ffe600,0 0 0 0 transparent}}'
 +'#pcard .sp{position:absolute;left:50%;top:42%;width:12px;height:12px;margin:-6px;background:#ffc400;opacity:0;pointer-events:none}#pcard .pc.win .sp{animation:pcsp .9s steps(9) both}@keyframes pcsp{0%{opacity:1;transform:translate(0,0)}80%{opacity:1}100%{opacity:0;transform:translate(var(--x),var(--y)) rotate(90deg)}}'
 +'#pcard .ft{flex:none;height:128px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:6px;padding:0 14px 14px}#pcard .hd{min-height:26px;font-size:19px;font-weight:800;color:#fffaf0}#pcard .hd.ng{color:#7cc4ff}'
 +'#pcard .mc{display:flex;align-items:center;justify-content:center;gap:12px;min-width:220px;height:76px;padding:0 24px 0 16px;font:inherit;font-weight:800;font-size:20px;color:#10131f;background:#fffaf0;border:4px solid #7a4a1e;border-radius:12px;box-shadow:0 4px 0 #7a4a1e;cursor:pointer;touch-action:manipulation}#pcard .mc[hidden]{display:none}#pcard .mc:active{transform:translateY(3px);box-shadow:0 1px 0 #7a4a1e}#pcard .mc canvas{width:48px;height:48px;image-rendering:pixelated}#pcard .mc.live{background:#ffe600}'
 +'#pcard .no{margin:auto;padding:0 28px;font-size:18px;font-weight:800;line-height:1.7;text-align:center;word-break:auto-phrase;text-wrap:balance}'
 +'@media (max-height:700px){#pcard .ft{height:112px;padding-bottom:10px}#pcard .mc{height:64px}}'
 +'@media (prefers-reduced-motion:reduce){#pcard .pc.win,#pcard .pc.win .sp{animation:none}}';
 function marked(cls,t,m,pre,suf){var e=el('div',cls),i=m?t.indexOf(m):-1;if(pre)e.appendChild(document.createTextNode(pre));
  if(i<0)e.appendChild(document.createTextNode(t));else{e.appendChild(document.createTextNode(t.slice(0,i)));e.appendChild(el('u','',m));e.appendChild(document.createTextNode(t.slice(i+m.length)))}
  if(suf)e.appendChild(document.createTextNode(suf));return e}
 var SPKR='<svg viewBox="0 0 13 12" width="26" height="24" fill="currentColor" shape-rendering="crispEdges" aria-hidden="true"><path d="M0 4h2v4H0zM2 3h1v6H2zM3 2h1v8H3zM4 1h1v10H4zM5 0h1v12H5zM8 4h1v4H8zM10 2h1v8h-1z"/></svg>';
 function cardOf(x,i){var s=el('div','sl'),c=el('div','pc');c.setAttribute('role','button');c.tabIndex=0;c.setAttribute('data-w',x.w);c.setAttribute('aria-label',x.w);
  var im=document.createElement('img');im.className='im';im.alt='';im.draggable=false;c.appendChild(im);c.__im=im;
  c.appendChild(c.__w=marked('w',x.w,x.ms));c.appendChild(c.__p=marked('p',x.p,x.mp,'/','/'));
  if(x.tip){var t=el('div','tip');t.appendChild(el('em','','マル秘'));t.appendChild(document.createTextNode(x.tip));c.appendChild(t)}
  var so=el('div','so');so.innerHTML=SPKR;c.appendChild(so);
  for(var k=0;k<10;k++){var sp=el('span','sp'),a=k/10*6.283;sp.style.setProperty('--x',Math.round(Math.cos(a)*190)+'px');sp.style.setProperty('--y',Math.round(Math.sin(a)*230)+'px');c.appendChild(sp)}
  if(glow[x.c+':'+x.w])c.classList.add('gold');
  c.addEventListener('click',function(){if(rec)return;if(i!==cur)go(i,true);speak(i)});
  c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();if(!rec)speak(i)}});
  s.appendChild(c);ui.cards.push(c);return s}
 /* 絵は見えている所の前後だけ読む(359枚あっても重くしない) */
 function near(i){for(var k=i-2;k<=i+3;k++){var c=ui.cards[k];if(c&&!c.__im.src)c.__im.src=base()+L[k].f}}
 /* となりのカードは少し小さく。指の動きにそのままついてくる */
 function tilt(){rafS=0;if(!OV||!L.length)return;var x=ui.tr.scrollLeft/ui.step,i=Math.max(0,Math.min(L.length-1,Math.round(x))),k;
  for(k=i-2;k<=i+2;k++){var c=ui.cards[k];if(c)c.style.transform='scale('+(1-Math.min(1,Math.abs(k-x))*.05).toFixed(3)+')'}
  if(i!==cur){cur=i;if(rec)micEnd();if(said!==i)hush();heard('');near(i);pos();warm(i);warm(i+1);warm(i-1)}}
 function pos(){ui.n.textContent=(cur+1)+' / '+L.length+'まい'}
 function go(i,smooth){i=Math.max(0,Math.min(L.length-1,i));ui.tr.scrollTo({left:i*ui.step,behavior:smooth?'smooth':'auto'})}
 function fit(e,f,max){e.style.fontSize=f+'px';while(f>14&&e.scrollWidth>max){f--;e.style.fontSize=f+'px'}}
 function size(){if(!OV||!L.length)return;var W=ui.tr.clientWidth,H=ui.tr.clientHeight,cw=Math.min(420,W-56),ch=Math.min(H-26,Math.round(cw*1.72));   /* 上下13px: 光の枠が切れないように */
  ui.step=cw+6;var any=L.some(function(x){return x.tip}),rest=(any?ui.tipH(cw):0)+145,s=Math.max(96,Math.min(cw-34,ch-rest)),u=32/Math.max(1,Math.floor(window.devicePixelRatio||1)),im=Math.floor(s/u)*u;   /* 1ドットが画面の点の整数倍になる大きさだけ使う */
  ui.pads.forEach(function(p){p.style.width=(W-ui.step)/2+'px'});
  ui.cards.forEach(function(c){c.parentNode.style.width=ui.step+'px';c.style.width=cw+'px';c.style.height=ch+'px';c.__im.style.width=c.__im.style.height=im+'px';fit(c.__w,46,cw-36);fit(c.__p,30,cw-36)});
  go(cur);tilt()}
 function list(f){flt=f;L=[];(f?[f]:cities()).forEach(function(c){L=L.concat(got(c))})}
 function fill(at){
  ui.tr.textContent='';ui.cards=[];ui.pads=[el('div','pad'),el('div','pad')];ui.tr.appendChild(ui.pads[0]);L.forEach(function(x,i){ui.tr.appendChild(cardOf(x,i))});ui.tr.appendChild(ui.pads[1]);
  cur=Math.max(0,Math.min(L.length-1,at||0));near(cur);size();pos();warm(cur);warm(cur+1);warm(cur-1);
  [].forEach.call(ui.ct.children,function(b){b.classList.toggle('sel',b.__c===flt)})}
 function key(e){if(!OV)return;if(e.key==='Escape'){close();return}if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();e.stopPropagation();go(cur+(e.key==='ArrowRight'?1:-1),true)}}
 function close(){if(!OV)return;micEnd();hush();window.removeEventListener('resize',size);document.removeEventListener('keydown',key,true);try{OV.remove()}catch(e){}OV=null;L=[];ui={}}
 function open(){close();
  if(!document.getElementById('pcardCss')){var st=el('style');st.id='pcardCss';st.textContent=CSS;document.head.appendChild(st)}
  OV=el('div');OV.id='pcard';OV.setAttribute('role','dialog');OV.setAttribute('aria-label','集めたカード');OV.lang='ja';
  var h=el('div','hb');h.appendChild(el('b','','集めたカード'));ui.n=el('i','','');h.appendChild(ui.n);var x=el('button','','とじる');x.type='button';x.addEventListener('click',close);h.appendChild(x);OV.appendChild(h);
  var cs=cities();ui.ct=el('div','ct');ui.cards=[];ui.pads=[];
  if(!cs.length){ui.mic=el('button');ui.ml=el('span');ui.hd=el('div');OV.appendChild(el('div','no','カードは まだ ないよ。英会話カフェの先生が、見せてくれるよ。'));document.body.appendChild(OV);document.addEventListener('keydown',key,true);return OV}
  if(cs.length>1)[''].concat(cs).forEach(function(c){var b=el('button','',(c?D.n[c]:'ぜんぶ')+' '+(c?got(c).length:count()));b.type='button';b.__c=c;b.setAttribute('data-c',c);b.addEventListener('click',function(){if(rec)micEnd();hush();heard('');list(c);fill(0)});ui.ct.appendChild(b)});
  if(cs.length>1)OV.appendChild(ui.ct);
  ui.tr=el('div','tr');OV.appendChild(ui.tr);
  var f=el('div','ft');ui.hd=el('div','hd','');ui.hd.setAttribute('aria-live','polite');f.appendChild(ui.hd);
  ui.mic=el('button','mc');ui.mic.type='button';try{ui.mic.appendChild(MICFAB.icon())}catch(e){}ui.ml=el('span','','いってみる');ui.mic.appendChild(ui.ml);ui.mic.hidden=!canMic();ui.mic.addEventListener('click',listen);f.appendChild(ui.mic);OV.appendChild(f);
  document.body.appendChild(OV);
  /* いちばん長いポイントの高さ(絵の大きさを決める前に測る) */
  ui.tipH=function(cw){var t=el('div','tip'),m=0;t.style.cssText='position:absolute;visibility:hidden;width:'+(cw-34)+'px';OV.appendChild(t);L.forEach(function(y){if(!y.tip)return;t.textContent='';t.appendChild(el('em','','マル秘'));t.appendChild(document.createTextNode(y.tip));m=Math.max(m,t.offsetHeight)});t.remove();return m};
  ui.tr.addEventListener('scroll',function(){if(!rafS)rafS=requestAnimationFrame(tilt)},{passive:true});
  list('');var hc=here(),at=0;L.some(function(y,i){if(y.c===hc){at=i;return true}return false});fill(at);
  window.addEventListener('resize',size);document.addEventListener('keydown',key,true);
  try{if(document.fonts&&document.fonts.ready)document.fonts.ready.then(size)}catch(e){}
  return OV}
 return {open:open,close:close,count:count,cities:cities,judge:judge,isOpen:function(){return !!OV},cur:function(){return cur},list:function(){return L},go:go,_D:function(){return D}};
})();
try{window.PCARD=PCARD}catch(e){}   /* ポケットの画面(pocketmap.js・crystal.js)と恒常テストから呼ぶ */
