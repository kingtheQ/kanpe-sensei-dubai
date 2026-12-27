/* ===== ルルのポケットの「集めたカード」(キング 2026-12-26) =====
   キングの言葉: 「集めた単語カードを、ルルのポケットからあとで見られるようにしてください。」「集めたカードだけが並ぶ。まだ集めていないカードは出さない」
   「カードを1回タップすると、その語が発音される。声は、選んでいる先生の声で切り替わる」「指でスワイプすると、次のカードが表示される。前のカードにも戻れる」
   「キングがその語を発音して練習できる。うまく言えたらカードが光る」「画面に『復習』『テスト』『測定』の言葉は出さない」
   ・集めた記録は、英会話カフェのレッスン(cafe242.js の lesPick)が端末に残す kanpe-les1223-v1 = {都市:{語:回数}} を読むだけ。このファイルは保存に何も書かない・消さない。
   ・めくる動きは、ブラウザ本来の横スクロール(scroll-snap)。指にぴったりついてきて、1回のスワイプで1枚。
   ・声: 選んでいる先生(school208.js の TEACHER_NOW)の声。まだ選んでいなければルルの声。say() をそのまま使う(新しい送り先はない)。
     待たせないため、いま見えているカードと、となりのカードの声を先に作っておく(AZV.get。タップしたらすぐ鳴る)。
   キング 2026-12-26 7:06(判定2): 「絵が大きすぎて情報量が多い。今の80%くらい」「カードをめくる時に紙の音」「『いってみる』ボタンはやめる。いつものマイク表示にして、最初からマイクが開いていて話せる形」
     「最初は絵と発音記号だけ出す」「発音が合っていたら、英単語が出てくる」「間違えたら、英単語が出てきつつ、ヒントの文字(マル秘テクニック)も出る」
   ・聞き取り: ふだんの発音と同じブラウザの音声認識(SR。「こえを ださない モード」では micGate1224 が開かない)と、ふだんの会話と同じ判定(analyze)。
     1語だけなので、同じ音の別のつづり(clothes と close)と、認識の2番目以降の候補も「言えた」にする。録音しない・点数を出さない・発音の記録(kanpe-pron-v1)にも書かない。
   ・マイクは開いたまま: 聞き取りは数秒で自分から止まるので、止まったら すぐ開き直す。先生の声・紙の音・光る音が鳴っているあいだは必ず閉じ、鳴り終わってから開く(スピーカーの音を本人の声として聞かない)。
     めくったら前のカードの聞き取りは捨てる。画面が裏にあるあいだと、1分さわらず何も聞こえないときは休む(さわると また開く)。
   ・マイクを使えないとき(「こえを ださない モード」・許可なし・音声認識なし): タップ1回目=先生の声のあとに英単語、2回目=声のあとにマル秘も(案。キングの判定待ち)。
   キング 2026-12-27 19:02(判定3・実機): 「めくる音はふわっとでいい」「最初、どこを触っていいか分からない」「スワイプして、そのカードが出た瞬間に発音してほしい」「タップでもう1回聞ける形は残す」
   ・カードが出た瞬間(開いた1枚目も、めくった時も)に、その語を自動で言う。となりのカードの声は先に作ってあるので待たない。続けてめくったら、前の声は止めて新しい語だけ。
   ・最初の案内は、指の絵の動きと短い1行だけ(下の guide)。
   ・めくる音は、この中で計算して作る(外の音源なし)。 */
var PCARD=(function(){
 var D=/*PCARDDATA*/null;
 var LKEY='kanpe-les1223-v1',OV=null,L=[],cur=0,flt='',rec=null,glow={},ui={},tok=0,rafS=0;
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
 function hush(){tok++;busy=0;try{stopSay()}catch(e){}[].forEach.call(OV?OV.querySelectorAll('.pc.on'):[],function(e){e.classList.remove('on')})}
 function speak(i,done){var x=L[i];if(!x)return;hush();drop();busy=1;var my=tok,T=teacher(),c=ui.cards[i];c.classList.add('on');
  say(x.w,.95,T.pitch,function(){if(my!==tok)return;busy=0;c.classList.remove('on');if(done)done();arm(350);guideSoon(200)},T.sp)}   /* 声の余韻が消えてからマイクを開く */
 /* ---------- めくる音(計算で作る) ----------
    キング 2026-12-27「今はマイクが壊れたみたいな音。紙をめくるような、短く柔らかい音に」→ 確認ページの A さらっ・B ぺらっ・C ふわっ を聞き比べて「めくる音はふわっとでいい」。
    これは、その C ふわっ と同じ式・同じ大きさ: 角を丸めた雑音(300〜1500Hz)を0.20秒。70ミリ秒かけてふくらみ、すっと消える */
 var PAC=null,PB=[],pk=0;
 function paperWave(R,k){var len=.2,at=.07,n=Math.round(R*len),a=new Float32Array(n),i,s=209458*(k+1),l1=0,l2=0,h=0,mx=0;
  function rnd(){s=(s*1103515245+12345)%2147483648;return s/1073741824-1}
  var lo=1-Math.exp(-6.2832*1500/R),hi=1-Math.exp(-6.2832*300/R);
  for(i=0;i<n;i++){var t=i/R;l1+=lo*(rnd()-l1);l2+=lo*(l1-l2);h+=hi*(l2-h);var e=t<at?.5-.5*Math.cos(3.1416*t/at):Math.pow(.5+.5*Math.cos(3.1416*(t-at)/(len-at)),2);
   a[i]=(l2-h)*e;if(Math.abs(a[i])>mx)mx=Math.abs(a[i])}
  for(i=0;i<n;i++)a[i]*=.32/mx;return a}
 function sndOn(){try{return localStorage.getItem('kd_snd')!=='off'}catch(e){return true}}
 function paperReady(){try{if(!PAC){var C=window.AudioContext||window.webkitAudioContext;if(!C)return;PAC=new C();[0,1,2].forEach(function(k){var w=paperWave(PAC.sampleRate,k),b=PAC.createBuffer(1,w.length,PAC.sampleRate);b.getChannelData(0).set(w);PB.push(b)})}if(PAC.state==='suspended')PAC.resume()}catch(e){PAC=null}}
 function paper(){if(!PAC||!PB.length||!sndOn())return;try{var s=PAC.createBufferSource(),g=PAC.createGain();s.buffer=PB[pk=(pk+1)%PB.length];g.gain.value=.7;s.connect(g);g.connect(PAC.destination);s.start()}catch(e){}}
 /* ---------- マイク(開いたまま) ---------- */
 var busy=0,dying=null,dyT=0,tA=0,tS=0,act=0,deny=false,rest=0,nerr=0,mic0=null,IDLE=60000;
 function canMic(){try{return !!SR&&!PREF.silent&&!deny}catch(e){return false}}
 function toks(s){var o=[];String(s).split(/\s+/).forEach(function(t){o=o.concat(expandTok(t))});return o}
 /* alts=認識の候補。1つでも「その語」になっていれば言えた */
 function judge(x,alts){var want=x.w.split(' '),j=want.join('');
  return alts.some(function(a){var h=toks(a);if(!h.length)return false;
   if(analyze(want,a).okN>=want.length)return true;
   for(var i=0;i<h.length;i++){var s='';for(var k=i;k<h.length&&s.length<j.length;k++){s+=h[k];if(s===j)return true}}   /* bird cage = birdcage、sealion = sea lion */
   return x.h.some(function(k){return h.indexOf(k)>=0})})}
 function mic(st){if(!ui.mic)return;clearTimeout(tS);ui.mic.className='mt'+(st==='live'?' down':st==='prep'?' prep':'');try{MICFAB.tick()}catch(e){}}   /* いつものマイク(#micFab)が、このボタンの状態をうつす */
 function drop(){clearTimeout(tA);var r=rec;rec=null;if(r){dying=r;dyT=Date.now();try{r.abort()}catch(e){}}if(canMic()&&!rest)mic('prep')}
 function arm(ms){clearTimeout(tA);if(OV&&L.length&&canMic()&&!rest)tA=setTimeout(listen,ms||0)}
 /* rest: 1=1分なにもなくて休んでいる(さわれば開く) 2=本人がマイクの絵をタップして閉じた(もう一度タップするまで開かない) */
 function touch(){act=Date.now();nerr=0;if(rest===1)rest=0}
 function wake(){touch();if(!rec&&!busy)arm(60)}
 function sleep(k){rest=k;drop();mic('')}
 function state(i,st){var c=ui.cards[i];if(!c)return;if(st)unguide();c.classList.remove('ok','ng','see');if(st)c.classList.add(st);if(i===cur)tip(st==='ng'?L[i].tip:'')}
 function win(i){var c=ui.cards[i];drop();hush();glow[L[i].c+':'+L[i].w]=1;c.classList.remove('win');void c.offsetWidth;c.classList.add('gold','win');state(i,'ok');
  try{Snd.jingle('pass')}catch(e){}arm(800)}   /* 光る音が鳴り終わってから、また開く */
 function miss(i){drop();state(i,'ng');busy=1;var my=tok;setTimeout(function(){if(OV&&my===tok&&cur===i)speak(i)},450)}   /* 英単語とマル秘を出して、先生がもう一度言う。ブザーも点数も出さない */
 function done(i){return ui.cards[i].classList.contains('ok')}   /* もう言えたカード: 続けて聞こえた声で、ヒントに戻したり光り直したりしない */
 function listen(){
  if(rec||busy||rest||!OV||!L.length||!canMic()||document.hidden)return;
  if(dying&&Date.now()-dyT<900){arm(90);return}   /* 前の聞き取りが閉じきってから(Android は重ねて開けない) */
  if(Date.now()-act>IDLE){sleep(1);return}
  var i=cur,r,err='';try{r=new SR()}catch(e){noMic();return}
  rec=r;r.lang='en-US';r.interimResults=true;r.maxAlternatives=5;r.continuous=false;
  r.onresult=function(ev){if(rec!==r||i!==cur)return;var rs=ev.results[ev.results.length-1],a=[],k;for(k=0;k<rs.length;k++)a.push(rs[k].transcript);
   if(!a.join('').trim())return;act=Date.now();nerr=0;if(judge(L[i],a)){if(!done(i))win(i)}else if(rs.isFinal&&!done(i))miss(i)};   /* 合っていれば、途中の結果でもすぐ出す。違うときは最後の結果まで待つ */
  r.onerror=function(ev){err=(ev&&ev.error)||'error'};
  r.onaudiostart=function(){if(rec===r)mic('live')};
  r.onend=function(){if(dying===r)dying=null;if(rec!==r)return;rec=null;if(!OV)return;
   if(err==='not-allowed'||err==='service-not-allowed'||err==='audio-capture'){noMic();return}
   if(err==='network'){if(++nerr>=4){sleep(1);note('ネットワークエラー');return}arm(500*Math.pow(2,nerr));return}
   tS=setTimeout(function(){mic('prep')},700);arm(150)};   /* 自分から止まっただけ: すぐ開き直す(そのあいだ表示はちらつかせない) */
  try{if(ui.mic.className==='mt')mic('prep');r.start();setTimeout(function(){if(rec===r&&!ui.mic.classList.contains('down'))mic('live')},1500)}
  catch(e){rec=null;if(++nerr<8)arm(350);else noMic()}}
 function noMic(){rec=null;deny=true;mute()}
 function mute(){if(!OV||!ui.ft)return;ui.ft.classList.add('nomic');ui.mic.hidden=true;try{MICFAB.tick()}catch(e){}if(!ui.nt.textContent)note('タップで もう1回。つづりも出るよ')}
 function vis(){if(document.hidden)drop();else wake()}
 function tapCard(i){if(i!==cur){go(i,true);return}   /* となりのカードをタップ: めくるだけ(めくれた瞬間に声が鳴る) */
  tapped=true;unguide();touch();if(canMic()&&rest!==2){speak(i);return}
  var c=ui.cards[i],st=c.classList.contains('see')||c.classList.contains('ng')?'ng':'see';note('');speak(i,function(){if(cur===i)state(i,st)})}
 /* ---------- 最初の案内(キング 2026-12-27「どこを触っていいか分からない」) ----------
    gd 0=まだ一度もめくっていない → 指の絵が横へ動き、カードも少し引っぱられる「よこに めくってね」。1=めくれた → 声のあとに1度だけ「タップで もう1回」。2=もう出さない。
    さわったら消える。まためくらずに止まっていたら、もう一度出る。保存はしない(ゲームを開き直すと、また1回だけ出る) */
 var gd=0,tapped=false,gT=0,gE=0,gA=[],gN=false;
 function still(){try{return matchMedia('(prefers-reduced-motion:reduce)').matches}catch(e){return false}}
 function guideSoon(ms){clearTimeout(gT);if(!OV||!ui.hand||gd===2)return;gT=setTimeout(function(){
  if(!OV||busy||ui.hand.className!=='hand')return;var c=ui.cards[cur];if(!c||/\b(ok|ng|see)\b/.test(c.className))return;
  if(gd===0&&L.length>1)guide(1);else if(!tapped){gd=2;guide(2)}else if(gd===1)gd=2},ms)}
 function guide(k){var r=ui.cards[cur].getBoundingClientRect(),h=ui.hand;h.style.left=Math.round(r.left+r.width*(k===1?.62:.5))+'px';h.style.top=Math.round(r.bottom-86)+'px';h.className='hand '+(k===1?'sw':'tp');
  note(k===1?'よこに めくってね':'タップで もう1回');gN=true;
  if(k===1&&!still())gA=[cur-1,cur,cur+1].map(function(i){var c=ui.cards[i],a=c&&c.parentNode.animate?c.parentNode.animate([{transform:'none'},{transform:'none',offset:.2,easing:'ease-in-out'},{transform:'translateX(-44px)',offset:.52},{transform:'translateX(-44px)',offset:.6,easing:'ease-in-out'},{transform:'none',offset:.85},{transform:'none'}],{duration:2200,iterations:Infinity}):null;return a&&{e:c.parentNode,a:a}}).filter(Boolean);
  if(k===2)gE=setTimeout(unguide,3600)}
 function unguide(){clearTimeout(gT);clearTimeout(gE);if(!ui.hand)return;ui.hand.className='hand';
  gA.splice(0).forEach(function(o){var m=getComputedStyle(o.e).transform;o.a.cancel();if(m&&m!=='none')o.e.animate([{transform:m},{transform:'none'}],{duration:140,easing:'ease-out'})});   /* さわった所から、すっと戻す */
  if(gN){gN=false;note('');if(OV&&!canMic())mute()}}
 /* ---------- 画面 ---------- */
 var HAND='<svg viewBox="0 0 12 14" width="48" height="56" shape-rendering="crispEdges"><path fill="#10131f" d="M3 0h2v1h-2zM2 1h1v1h-1zM5 1h1v1h-1zM2 2h1v1h-1zM5 2h1v1h-1zM2 3h1v1h-1zM5 3h1v1h-1zM2 4h1v1h-1zM5 4h3v1h-3zM2 5h1v1h-1zM5 5h1v1h-1zM8 5h2v1h-2zM2 6h1v1h-1zM5 6h1v1h-1zM8 6h1v1h-1zM10 6h1v1h-1zM0 7h3v1h-3zM11 7h1v1h-1zM0 8h1v1h-1zM2 8h1v1h-1zM11 8h1v1h-1zM0 9h1v1h-1zM11 9h1v1h-1zM1 10h1v1h-1zM11 10h1v1h-1zM1 11h1v1h-1zM10 11h1v1h-1zM2 12h1v1h-1zM10 12h1v1h-1zM2 13h9v1h-9z"/><path fill="#fff" d="M3 1h2v1h-2zM3 2h2v1h-2zM3 3h2v1h-2zM3 4h2v1h-2zM3 5h2v1h-2zM6 5h2v1h-2zM3 6h2v1h-2zM6 6h2v1h-2zM9 6h1v1h-1zM3 7h8v1h-8zM1 8h1v1h-1zM3 8h8v1h-8zM1 9h10v1h-10zM2 10h9v1h-9zM2 11h8v1h-8zM3 12h7v1h-7z"/></svg>';   /* 指の絵(この中で描いたドット絵) */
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
 +'#pcard .w{font-weight:800;line-height:1.15;white-space:nowrap}#pcard .p{font-weight:700;line-height:1.25;white-space:nowrap;font-family:"Noto Sans",Roboto,"Segoe UI",system-ui,sans-serif}#pcard .w u,#pcard .p u{text-decoration:none}#pcard .ng u{background:#ffe600;border-radius:4px;box-shadow:0 0 0 2px #ffe600}'
 +'#pcard .pc .w{visibility:hidden}#pcard .pc.ok .w,#pcard .pc.ng .w,#pcard .pc.see .w{visibility:visible;animation:pcpop .22s ease-out}@keyframes pcpop{0%{transform:scale(.7);opacity:0}70%{transform:scale(1.08);opacity:1}100%{transform:none}}'
 +'#pcard .pc.gold{border-color:#ffc400;box-shadow:0 0 0 4px #ffe600}#pcard .pc.win{animation:pcwin .9s ease-out}'
 +'@keyframes pcwin{0%{box-shadow:0 0 0 4px #ffe600,0 0 0 0 #fff}25%{background:#fff7b0;box-shadow:0 0 0 14px #ffe600,0 0 46px 26px #fff2a0}100%{box-shadow:0 0 0 4px #ffe600,0 0 0 0 transparent}}'
 +'#pcard .sp{position:absolute;left:50%;top:42%;width:12px;height:12px;margin:-6px;background:#ffc400;opacity:0;pointer-events:none}#pcard .pc.win .sp{animation:pcsp .9s steps(9) both}@keyframes pcsp{0%{opacity:1;transform:translate(0,0)}80%{opacity:1}100%{opacity:0;transform:translate(var(--x),var(--y)) rotate(90deg)}}'
 +'#pcard .ft{position:relative;flex:none;height:116px;box-sizing:border-box;padding:12px 84px 12px 14px;background:#f4f1e8;color:#10131f;border-top:4px solid #10131f;display:flex;align-items:center}#pcard .ft.nomic{padding-right:14px}'
 +'#pcard .tip{width:100%;font-weight:700;font-size:17px;line-height:1.5;word-break:auto-phrase;text-wrap:pretty}#pcard .tip[hidden],#pcard .nt:empty{display:none}#pcard .tip em{display:inline-block;margin-right:8px;padding:0 8px;font-style:normal;font-size:13px;line-height:20px;color:#fffaf0;background:#1d2a4d;border-radius:4px;vertical-align:1px}'
 +'#pcard .nt{width:100%;font-weight:800;font-size:17px;color:#1d2a4d;word-break:auto-phrase}'
 +'#pcard .mt{position:absolute;right:8px;bottom:10px;width:64px;height:64px;padding:0;border:0;background:none;opacity:0}#pcard .mt[hidden]{display:none}body.pcon #micFab{z-index:10075}'
 +'#pcard .hand{position:absolute;display:none;pointer-events:none;width:48px;height:56px;margin-left:-15px;filter:drop-shadow(0 3px 0 rgba(16,19,31,.25))}#pcard .hand svg{display:block}#pcard .hand.sw{display:block;animation:pcsw 2.2s infinite}#pcard .hand.tp{display:block;animation:pctp 1.2s infinite}'
 +'@keyframes pcsw{0%{opacity:0;transform:none}12%{opacity:1}20%{opacity:1;transform:scale(.92);animation-timing-function:ease-in-out}52%{opacity:1;transform:translateX(-110px) scale(.92)}62%{opacity:0;transform:translateX(-110px)}100%{opacity:0;transform:none}}@keyframes pctp{0%,100%{transform:none}35%{transform:translateY(-6px)}55%{transform:translateY(3px) scale(.9)}75%{transform:none}}'
 +'#pcard .no{margin:auto;padding:0 28px;font-size:18px;font-weight:800;line-height:1.7;text-align:center;word-break:auto-phrase;text-wrap:balance}'
 +'@media (max-height:700px){#pcard .ft{height:104px;padding-top:8px;padding-bottom:8px}#pcard .tip{font-size:16px;line-height:1.45}}'
 +'@media (prefers-reduced-motion:reduce){#pcard .pc.win,#pcard .pc.win .sp,#pcard .pc .w,#pcard .hand{animation:none!important}}';
 function marked(cls,t,m,pre,suf){var e=el('div',cls),i=m?t.indexOf(m):-1;if(pre)e.appendChild(document.createTextNode(pre));
  if(i<0)e.appendChild(document.createTextNode(t));else{e.appendChild(document.createTextNode(t.slice(0,i)));e.appendChild(el('u','',m));e.appendChild(document.createTextNode(t.slice(i+m.length)))}
  if(suf)e.appendChild(document.createTextNode(suf));return e}
 function cardOf(x,i){var s=el('div','sl'),c=el('div','pc');c.setAttribute('role','button');c.tabIndex=0;c.setAttribute('data-w',x.w);c.setAttribute('aria-label',x.w);
  var im=document.createElement('img');im.className='im';im.alt='';im.draggable=false;c.appendChild(im);c.__im=im;
  c.appendChild(c.__p=marked('p',x.p,x.mp,'/','/'));c.appendChild(c.__w=marked('w',x.w,x.ms));   /* 上から 絵 → 発音記号 → (言ったあとに)英単語 */
  for(var k=0;k<10;k++){var sp=el('span','sp'),a=k/10*6.283;sp.style.setProperty('--x',Math.round(Math.cos(a)*190)+'px');sp.style.setProperty('--y',Math.round(Math.sin(a)*230)+'px');c.appendChild(sp)}
  if(glow[x.c+':'+x.w])c.classList.add('gold');
  c.addEventListener('click',function(){tapCard(i)});
  c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();tapCard(i)}});
  s.appendChild(c);ui.cards.push(c);return s}
 /* 絵は見えている所の前後だけ読む(359枚あっても重くしない) */
 function near(i){for(var k=i-2;k<=i+3;k++){var c=ui.cards[k];if(c&&!c.__im.src)c.__im.src=base()+L[k].f}}
 /* となりのカードは少し小さく。指の動きにそのままついてくる */
 function tilt(){rafS=0;if(!OV||!L.length)return;var x=ui.tr.scrollLeft/ui.step,i=Math.abs(x-cur)<.55?cur:Math.max(0,Math.min(L.length-1,Math.round(x))),k;   /* .55: まん中で指を止めたとき、2枚の声が行ったり来たりしないように */
  for(k=i-2;k<=i+2;k++){var c=ui.cards[k];if(c)c.style.transform='scale('+(1-Math.min(1,Math.abs(k-x))*.05).toFixed(3)+')'}
  if(i!==cur){var p=cur;cur=i;touch();if(gd===0)gd=1;unguide();state(p,'');state(i,'');note('');if(!canMic())mute();near(i);pos();paper();speak(i);warm(i+1);warm(i-1)}}   /* めくった: カードが入れかわった瞬間に、そのカードの声(キング 2026-12-27)。前の声と聞き取りは speak が止める。言い終わったらマイクを開く */
 function tip(t){ui.tp.hidden=!t;ui.tp.textContent='';if(t){note('');ui.tp.appendChild(el('em','','マル秘'));ui.tp.appendChild(document.createTextNode(t))}}
 function note(t){if(ui.nt)ui.nt.textContent=t||''}
 function pos(){ui.n.textContent=(cur+1)+' / '+L.length+'まい'}
 function go(i,smooth){i=Math.max(0,Math.min(L.length-1,i));ui.tr.scrollTo({left:i*ui.step,behavior:smooth?'smooth':'auto'})}
 function fit(e,f,max){e.style.fontSize=f+'px';while(f>14&&e.scrollWidth>max){f--;e.style.fontSize=f+'px'}}
 function size(){if(!OV||!L.length)return;var W=ui.tr.clientWidth,H=ui.tr.clientHeight,cw=Math.min(420,W-56),u=32/Math.max(1,Math.floor(window.devicePixelRatio||1)),
   old=Math.floor((cw-34)/u)*u,im=Math.max(96,Math.min(Math.round(old*.8/u),Math.floor((H-26-172)/u))*u),ch=Math.min(H-26,im+192);   /* 絵は前の80%(キング 2026-12-26)。1ドットが画面の点の整数倍になる大きさだけ使う。上下13px: 光の枠が切れないように */
  ui.step=cw+6;ui.pads.forEach(function(p){p.style.width=(W-ui.step)/2+'px'});
  ui.cards.forEach(function(c){c.parentNode.style.width=ui.step+'px';c.style.width=cw+'px';c.style.height=ch+'px';c.__im.style.width=c.__im.style.height=im+'px';fit(c.__w,46,cw-36);fit(c.__p,40,cw-36)});
  go(cur);tilt()}
 function list(f){flt=f;L=[];(f?[f]:cities()).forEach(function(c){L=L.concat(got(c))})}
 function fill(at){
  ui.tr.textContent='';ui.cards=[];ui.pads=[el('div','pad'),el('div','pad')];ui.tr.appendChild(ui.pads[0]);L.forEach(function(x,i){ui.tr.appendChild(cardOf(x,i))});ui.tr.appendChild(ui.pads[1]);
  cur=Math.max(0,Math.min(L.length-1,at||0));near(cur);size();pos();warm(cur);warm(cur+1);warm(cur-1);
  [].forEach.call(ui.ct.children,function(b){b.classList.toggle('sel',b.__c===flt)})}
 function key(e){if(!OV)return;if(e.key==='Escape'){close();return}if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();e.stopPropagation();go(cur+(e.key==='ArrowRight'?1:-1),true)}}
 function close(){if(!OV)return;drop();hush();unguide();clearTimeout(tA);clearTimeout(tS);document.removeEventListener('visibilitychange',vis);document.body.classList.remove('pcon');try{MICFAB.bind(mic0)}catch(e){}try{PKMAP.hold(false)}catch(e){}window.removeEventListener('resize',size);document.removeEventListener('keydown',key,true);try{OV.remove()}catch(e){}OV=null;L=[];ui={}}
 function open(){close();
  if(!document.getElementById('pcardCss')){var st=el('style');st.id='pcardCss';st.textContent=CSS;document.head.appendChild(st)}
  OV=el('div');OV.id='pcard';OV.setAttribute('role','dialog');OV.setAttribute('aria-label','集めたカード');OV.lang='ja';
  var h=el('div','hb');h.appendChild(el('b','','集めたカード'));ui.n=el('i','','');h.appendChild(ui.n);var x=el('button','','とじる');x.type='button';x.addEventListener('click',close);h.appendChild(x);OV.appendChild(h);
  var cs=cities();ui.ct=el('div','ct');ui.cards=[];ui.pads=[];
  if(!cs.length){OV.appendChild(el('div','no','カードは まだ ないよ。英会話カフェの先生が、見せてくれるよ。'));document.body.appendChild(OV);document.addEventListener('keydown',key,true);return OV}
  if(cs.length>1)[''].concat(cs).forEach(function(c){var b=el('button','',(c?D.n[c]:'ぜんぶ')+' '+(c?got(c).length:count()));b.type='button';b.__c=c;b.setAttribute('data-c',c);b.addEventListener('click',function(){drop();hush();touch();list(c);fill(0);tip('');note('');unguide();if(!canMic())mute();speak(0)});ui.ct.appendChild(b)});
  if(cs.length>1)OV.appendChild(ui.ct);
  ui.tr=el('div','tr');OV.appendChild(ui.tr);
  var f=ui.ft=el('div','ft');ui.tp=el('div','tip');ui.tp.hidden=true;ui.tp.setAttribute('aria-live','polite');f.appendChild(ui.tp);ui.nt=el('div','nt');f.appendChild(ui.nt);
  ui.mic=el('button','mt');ui.mic.type='button';ui.mic.tabIndex=-1;ui.mic.setAttribute('aria-hidden','true');ui.mic.addEventListener('click',function(){if(!rest)sleep(2);else{rest=0;hush();wake()}});f.appendChild(ui.mic);OV.appendChild(f);ui.hand=el('div','hand');ui.hand.setAttribute('aria-hidden','true');ui.hand.innerHTML=HAND;OV.appendChild(ui.hand);
  ui.tr.addEventListener('pointerdown',function(){unguide();guideSoon(2600)},{passive:true});   /* マイクの絵をタップ: 休む/また開く */
  document.body.appendChild(OV);
  ui.tr.addEventListener('scroll',function(){if(!rafS)rafS=requestAnimationFrame(tilt)},{passive:true});
  list('');var hc=here(),at=0;L.some(function(y,i){if(y.c===hc){at=i;return true}return false});fill(at);
  window.addEventListener('resize',size);document.addEventListener('keydown',key,true);document.addEventListener('visibilitychange',vis);
  document.body.classList.add('pcon');try{mic0=MICFAB.t||null;MICFAB.bind(ui.mic)}catch(e){}try{PKMAP.hold(true)}catch(e){}   /* 地図の音楽と環境音は、マイクに入らないように閉じるまで止める */
  paperReady();act=Date.now();rest=0;deny=false;nerr=0;busy=0;dying=null;if(canMic())mic('prep');else mute();speak(cur);   /* 開いた1枚目も、出た瞬間に声 */
  try{if(document.fonts&&document.fonts.ready)document.fonts.ready.then(size)}catch(e){}
  return OV}
 return {open:open,close:close,count:count,cities:cities,judge:judge,isOpen:function(){return !!OV},cur:function(){return cur},list:function(){return L},go:go,_D:function(){return D}};
})();
try{window.PCARD=PCARD}catch(e){}   /* ポケットの画面(pocketmap.js・crystal.js)と恒常テストから呼ぶ */
