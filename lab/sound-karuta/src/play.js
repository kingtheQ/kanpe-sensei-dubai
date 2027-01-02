/* ===== 発音カードかるた: ルルが1文よむ → きこえた音の札を取る → 取った言葉を声に出す → 文カードの裏で答え =====
   録音・保存・自分からの通信はしない。声の聞き取りは、ブラウザの機能だけを使う。 */
const $=i=>document.getElementById(i),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const R=RULES,COL={'æ':['#f7c9a9','#33497a'],'iː':['#ffd84d','#5a3d00'],'uː':['#cdb8f2','#3f2a78'],'m':['#f9a8c0','#7a1f45'],'f':['#a9dcf7','#14507a'],'θ':['#56b8a4','#05302a'],'l':['#b9d94a','#35480a'],'r':['#e0bb8c','#1b4279'],'ʌ':['#8ea2f6','#131c52'],'ɑ':['#ff8a5c','#4a1400'],'ɪ':['#79d3e3','#06363f'],'ɛ':['#a8503f','#fff3dc']};
const SHOW={'æ':'bag','iː':'need','uː':'two','m':'map','f':'flash','θ':'thin','l':'like','r':'try'};
let RUN=0,TAP=false;const STOP={stop:1},LOG=window.__log=[];
const now=()=>performance.now(),wait=ms=>{const r=RUN;return new Promise((ok,ng)=>setTimeout(()=>r===RUN?ok():ng(STOP),ms))};
/* ---- 音 ---- */
let AC=null;const BUF={},SRC=new Set();
function ac(){if(!AC)AC=new (window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();return AC}
async function buf(id){if(BUF[id])return BUF[id];const s=atob(VOICE[id]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return BUF[id]=await ac().decodeAudioData(u.buffer)}
function hush(){SRC.forEach(s=>{try{s.stop()}catch(e){}});SRC.clear()}
/* 鳴り始める時刻(ミリ秒)を at で返し、終わりは done で待てる */
async function play(id){const b=await buf(id),c=ac(),s=c.createBufferSource();s.buffer=b;s.connect(c.destination);const r=RUN;LOG.push('♪'+id);const done=new Promise(ok=>{s.onended=()=>{SRC.delete(s);ok()}});SRC.add(s);s.start(c.currentTime+.03);return {at:now()+30+1000*(c.outputLatency||c.baseLatency||0),done:done.then(()=>{if(r!==RUN)throw STOP})}}
const say=async id=>{const p=await play(id);p.done.catch(()=>{});return p.done};
function tone(l,vol,type){const c=ac(),t=c.currentTime+.005;l.forEach(([f,a,d,g2])=>{const o=c.createOscillator(),g=c.createGain();o.type=type||'square';o.frequency.setValueAtTime(f,t+a);if(g2)o.frequency.exponentialRampToValueAtTime(g2,t+a+d);g.gain.setValueAtTime(.0001,t+a);g.gain.exponentialRampToValueAtTime(vol||.05,t+a+.006);g.gain.exponentialRampToValueAtTime(.0001,t+a+d);o.connect(g);g.connect(c.destination);o.start(t+a);o.stop(t+a+d+.05)})}
function slap(){const c=ac(),n=c.sampleRate*.09|0,b=c.createBuffer(1,n,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.exp(-i/n*9);const s=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain();f.type='bandpass';f.frequency.value=1500;f.Q.value=.6;g.gain.value=.55;s.buffer=b;s.connect(f);f.connect(g);g.connect(c.destination);s.start();tone([[150,0,.08,60]],.2,'triangle')}   /* 札をはらう「パシッ」 */
const SE={take:p=>{slap();tone([[p>20?1047:p>10?880:740,.04,.12]],.035)},ng:()=>tone([[130,0,.22,95]],.07),foe:()=>{slap();tone([[330,.03,.14,220]],.05,'triangle')},ok:()=>tone([[784,0,.09],[1175,.09,.2]],.045),flip:()=>tone([[520,0,.05],[690,.05,.07]],.03,'triangle'),end:()=>tone([[523,0,.1],[659,.1,.1],[784,.2,.1],[1047,.3,.35]],.045)};
/* ---- 札 ---- */
function card(s){const b=el('button','c');b.type='button';b.dataset.s=s;b.style.setProperty('--c',COL[s][0]);b.style.setProperty('--i',COL[s][1]);b.append(el('b','',s),el('em'));b.setAttribute('aria-label',s);return b}
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
function float(c,n){const f=el('span','fl'+(n>0?'':' m'),n?(n>0?'+':'−')+Math.abs(n):'お手つき');c.appendChild(f);setTimeout(()=>f.remove(),900)}
const cap=(c,t)=>{c.lastChild.textContent=t;c.lastChild.className=t.length>7?'s':''};
let G;const add=n=>{G.pt+=n;$('score').textContent=G.pt};
const main=(x,s)=>x.S[s][0];   /* その札で声に出す言葉 */
const vs=()=>G.B,tally=()=>{$('me').textContent=Math.max(0,G.k);$('fo').textContent=G.f};
/* ---- 耳(ブラウザの聞き取り) ---- */
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;let REC=null;
function unhear(){const r=REC;REC=null;$('mic').classList.remove('live');if(r){r.onresult=r.onerror=r.onend=r.onstart=null;try{r.abort()}catch(e){}}}
function hearOnce(on){unhear();const r=REC=new SR();r.lang='en-US';r.interimResults=true;r.maxAlternatives=5;let err='';
 r.onstart=()=>$('mic').classList.add('live');
 r.onresult=e=>{const A=[];let fin=true;for(let n=0;n<5;n++){let t='';for(const q of e.results){const a=q[Math.min(n,q.length-1)];t+=' '+a.transcript;fin=fin&&q.isFinal}A.push(t.trim())}on.words(A,fin)};
 r.onerror=e=>{err=e.error};r.onend=()=>{if(REC!==r)return;REC=null;$('mic').classList.remove('live');on.end(err)};
 try{r.start()}catch(e){REC=null;on.end('start')}}
const BAD=e=>['not-allowed','service-not-allowed','audio-capture','language-not-supported','start'].includes(e);
/* ---- 1. よむ・取る ---- */
function setNext(t,f){const b=$('next');b.disabled=!t;if(t)$('nextT').textContent=t;b.onclick=f||null}
async function read(x){const r=RUN,T=TIMES,W=R.words(x.t),ON=T[x.id][0],all=Object.keys(x.S),got={},lost={},full=()=>all.every(k=>got[k]||lost[k]);
 $('msg').className='win';$('sub').textContent='';const tx=$('text');tx.textContent='';const sp=W.map((w,i)=>{const e=el('i','',w);tx.append(e,i<W.length-1?' ':'');return e});
 $('cards').className='grid';[...$('cards').children].forEach(c=>{c.className='c'+(vs()&&G.B.new.includes(c.dataset.s)?' new':'');c.lastChild.textContent=''});setNext('');
 return new Promise((ok,ng)=>{let t0=null,froze=0,over=0;const end=()=>{if(over)return;over=1;[...$('cards').children].forEach(c=>c.onpointerdown=c.onclick=null);$('lulu').classList.remove('talk');hush();r===RUN?ok(got):ng(STOP)};
  const tap=(c,ev)=>{const t=now();if(over||t0==null||t<froze||got[c.dataset.s]||lost[c.dataset.s])return;if(ev&&ev.preventDefault)ev.preventDefault();const s=c.dataset.s,v=R.touch(x,T,s,t-t0);
   if(v.ok){got[s]=v;c.classList.add('got','take','in');cap(c,main(x,s));SE.take(v.pt);if(vs()){G.k++;tally();float(c,1)}else{add(v.pt);float(c,v.pt)}G.n++;if(!G.best||v.d<G.best.d)G.best={d:v.d,w:main(x,s)};LOG.push('取 '+s+' '+Math.round(v.d)+' +'+v.pt);if(full())setTimeout(end,520)}
   else{froze=t+R.FREEZE;G.ng++;SE.ng();if(vs()){G.f++;tally();float(c,0)}else{add(v.pt);float(c,v.pt)}c.classList.add('ng');$('cards').classList.add('frozen');LOG.push('お手つき '+s);setTimeout(()=>{c.classList.remove('ng');$('cards').classList.remove('frozen')},R.FREEZE)}};
  [...$('cards').children].forEach(c=>{c.onpointerdown=e=>tap(c,e);c.onclick=e=>{if(!e.detail)tap(c)}});
  (async()=>{$('lulu').classList.add('talk');const p=await play(x.id);if(r!==RUN)throw STOP;t0=p.at;if(vs())Object.entries(R.plan(x,T,G.B.T,G.f-G.k,Math.random)).forEach(([s,d])=>{setTimeout(()=>{if(over||got[s]||r!==RUN)return;const c=[...$('cards').children].find(c=>c.dataset.s===s);lost[s]=1;G.f++;tally();c.classList.add('foe');c.lastChild.textContent='とられた';SE.foe();hopFoe();LOG.push('相手 '+s+' '+d);if(full())setTimeout(end,520)},Math.max(0,t0+d-now()))});sp.forEach((e,i)=>setTimeout(()=>e.classList.add('on'),Math.max(0,t0+ON[i]-now())));await p.done;$('lulu').classList.remove('talk');if(over)return;
   setNext('もう ない',end);await wait(R.GAP);if(over)return;$('lulu').classList.add('talk');const q=await play(x.id);await q.done;$('lulu').classList.remove('talk');await wait(vs()?R.AFTERV:R.AFTER);end()})().catch(e=>{if(!over)ng(e)})})}
/* ---- 2. 取った言葉を声に出す ---- */
async function speak(x,got){const r=RUN,ws=[...new Set(Object.keys(got).map(s=>main(x,s)))];if(!ws.length)return;
 $('text').textContent='';$('cards').classList.add('rest');$('who').textContent='Lulu';$('sub').textContent=TAP?'声に出したら、言葉を さわってね':'声に出してね。さわると お手本';
 const B={},left=new Set(ws),bad={};ws.forEach(w=>{const b=B[w]=el('button','w',w);b.type='button';$('text').appendChild(b)});
 return new Promise((ok,ng)=>{let over=0,tries=0,tm;const end=()=>{if(over)return;over=1;clearTimeout(tm);unhear();r===RUN?ok():ng(STOP)};
  const done=w=>{if(!left.delete(w))return;B[w].className='w done';G.said++;B[w].style.position='relative';if(!vs()){add(R.SAY);float(B[w],R.SAY)}SE.ok();LOG.push('言えた '+w);if(!left.size){clearTimeout(tm);tm=setTimeout(end,650)}};
  const listen=()=>{if(over||TAP||!left.size||r!==RUN)return;let last='';hearOnce({words:(A,fin)=>{if(over)return;const v=R.hear(A,[...left],HEAR);last=v.top;v.ok.forEach(done);if(!left.size){unhear();return}
    if(fin){if(v.ng.length)v.ng.forEach(([w,t])=>{bad[w]=(bad[w]||0)+1;B[w].classList.add('miss');$('sub').textContent=w+' が '+t+' に きこえた';LOG.push('ちがう音 '+w+'→'+t);if(bad[w]===2){SE.ng();if(vs()){const q=Object.keys(got).filter(s=>main(x,s)===w).length;G.k-=q;tally();float(B[w],-q);$('sub').textContent=w+' が '+t+' に きこえて、札が にげた'}else{add(R.SAYNG);float(B[w],R.SAYNG)}}});else if(v.top&&!v.ok.length)$('sub').textContent='「'+v.top.slice(0,24)+'」に きこえた'}},
   end:err=>{if(over||!left.size)return;if(BAD(err)){TAP=true;$('mic').hidden=true;$('sub').textContent='マイクが使えないので、声に出したら 言葉を さわってね';return}tries++;LOG.push('聞き直し '+tries+' '+err);if(tries<4)tm=setTimeout(listen,350);else $('sub').textContent='マイクを さわると、もういちど 聞くよ'}})};
  ws.forEach(w=>B[w].onclick=async()=>{if(over||!left.size)return;clearTimeout(tm);unhear();hush();try{await say('w_'+w);if(TAP)done(w);else if(!over)tm=setTimeout(listen,150)}catch(e){if(!over&&e===STOP&&r!==RUN)ng(e)}});
  $('mic').onclick=()=>{if(TAP||REC||over)return;tries=0;listen()};setNext('つぎへ',end);const iv=setInterval(()=>{if(over||r!==RUN){clearInterval(iv);if(!over){over=1;unhear();ng(STOP)}}},200);tm=setTimeout(listen,250)})}
/* ---- 3. 文カードの裏 ---- */
async function back(x,got){const m=$('msg');unhear();SE.flip();m.classList.add('edge');await wait(170);const tx=$('text');tx.textContent='';const W=R.words(x.t);
 W.forEach((w,i)=>{const k=R.norm(w),ss=Object.keys(x.S).filter(s=>x.S[s].includes(k));if(ss.length){const e=el('span','a',w);const s=ss.find(s=>!got[s])||ss[0];e.style.setProperty('--c',COL[s][0]);e.style.setProperty('--i',COL[s][1]);tx.append(e)}else tx.append(w);if(i<W.length-1)tx.append(' ')});
 const [d,a,b]=x.D[0];$('sub').textContent=d.toLowerCase()+' は '+a+'。'+b+' じゃないよ';
 m.className='win back';$('cards').classList.add('rest');[...$('cards').children].forEach(c=>{const s=c.dataset.s;if(x.S[s]){c.classList.add('in');cap(c,main(x,s))}});LOG.push('裏 '+x.id);
 const r=RUN;await new Promise((ok,ng)=>{setNext(vs()?'つぎへ':G.i<LINES.length-1?'つぎの 文':'おわり',()=>r===RUN?ok():ng(STOP));const iv=setInterval(()=>{if(r!==RUN){clearInterval(iv);ng(STOP)}},200);RES=()=>clearInterval(iv)});RES();setNext('')}
let RES=()=>{};
const layCards=S=>{const c=$('cards');c.textContent='';shuffle(S).forEach(s=>c.appendChild(card(s)))};
const scene=(B)=>{$('stage').classList.toggle('two',!!B);$('foe').hidden=!B;$('solo').hidden=!!B;$('vs').hidden=!B;if(B){$('bg').src=IMG[B.bg];$('town').textContent=B.town;$('foe').src=IMG[B.img];$('foN').textContent=B.name}};
async function game(){G={pt:0,n:0,ng:0,said:0,i:0,best:null,k:0,f:0,B:null};scene(null);add(0);layCards(R.SND);
 const first=LINES.find(x=>x.id==='s6'),Q=[first,...shuffle(LINES.filter(x=>x!==first))];Q.forEach(x=>buf(x.id));
 for(G.i=0;G.i<Q.length;G.i++){const x=Q[G.i];$('bg').src=IMG[x.bg];$('town').textContent=x.town;$('no').textContent=(G.i+1)+' / '+Q.length;await wait(G.i?350:700);const got=await read(x);await speak(x,got);await back(x,got)}
 RUN++;SE.end();$('eS').textContent=G.pt;const tot=LINES.reduce((a,x)=>a+Object.keys(x.S).length,0);$('eT').textContent='';[`とった札 ${G.n} / ${tot} まい`,`声に出した言葉 ${G.said}`,G.best?`いちばん はやい札 ${G.best.w}　${(G.best.d/1000).toFixed(1)}びょう`:''].filter(Boolean).forEach(t=>$('eT').append(t,el('br')));$('end').hidden=false;$('app').hidden=true;LOG.push('END '+G.pt)}
/* ---- だれかと勝負: 友達に教わる1戦 → 次の町で、とつぜん2戦。勝つと札が2まい。負けても札は へらない ---- */
const ORDER=['æ','iː','uː','m','f','θ','l','r','ʌ','ɑ','ɪ','ɛ'];   /* 40の席のうち、この試作で うまる所 */
let HAVE=[],FT=R.FOE0,BI=0;const byId=Object.fromEntries([...LINES,...BATTLE.flatMap(b=>b.L.filter(x=>x.id))].map(x=>[x.id,x]));
const hopFoe=()=>{const f=$('foe');f.classList.remove('hop');void f.offsetWidth;f.classList.add('hop')};
async function talk(B,k,i){const [t,jp]=i==null?B.say[k]:B.say[k][i];$('msg').className='win';$('who').textContent=B.name;$('text').textContent=t;$('sub').textContent=jp;hopFoe();LOG.push('“'+t);const r=RUN;let go;const tap=new Promise(ok=>go=ok);setNext('つぎへ',go);const p=await play(B.id+'_'+k+(i==null?'':i));p.done.catch(()=>{});await tap;if(r!==RUN)throw STOP;hush();setNext('')}
function pick(a){const r=RUN,t=$('text');setNext('');return new Promise((ok,ng)=>{const iv=setInterval(()=>{if(r!==RUN){clearInterval(iv);ng(STOP)}},200);$('sub').textContent='';t.textContent='';a.forEach(([x,v])=>{const b=el('button','w',x);b.type='button';b.onclick=()=>{clearInterval(iv);r===RUN?ok(v):ng(STOP)};t.appendChild(b)})})}
function deck(fresh,msg,go,f){const S=$('seats');S.textContent='';for(let i=0;i<40;i++){const s=ORDER[i],e=el('i',s&&HAVE.includes(s)?'have'+(fresh.includes(s)?' fresh':''):'');if(s&&HAVE.includes(s)){e.textContent=s;e.style.setProperty('--c',COL[s][0]);e.style.setProperty('--i',COL[s][1])}S.appendChild(e)}
 $('dN').textContent=HAVE.length;$('dT').textContent=msg;$('dGoT').textContent=go;$('dGo').onclick=()=>{SE.flip();$('deck').hidden=true;f()};$('deck').hidden=false;$('app').hidden=true;LOG.push('デッキ '+HAVE.length+' '+msg);SE.end()}
async function match(B){const Q=B.L.map(x=>typeof x==='string'?byId[x]:x);G={pt:0,n:0,ng:0,said:0,i:0,best:null,k:0,f:0,B:{...B,T:B.id==='g'?R.TEACH:FT}};tally();$('no').textContent='';Q.forEach(x=>buf(x.id));
 for(G.i=0;G.i<B.n||G.k===G.f;G.i++){const x=Q[G.i%Q.length];$('no').textContent=G.i<B.n?(G.i+1)+' / '+B.n:'もう1文！';$('who').textContent='Lulu';await wait(450);const got=await read(x);await speak(x,got);await back(x,got)}
 const win=G.k>G.f;if(B.id!=='g')FT=R.next(FT,G.k-G.f);LOG.push((win?'勝ち ':'負け ')+G.k+'-'+G.f+' 相手 '+G.B.T);return win}
async function battle(i){RUN++;BI=i;const B=BATTLE[i];$('app').hidden=false;$('deck').hidden=true;scene(B);$('no').textContent='';$('msg').className='win';$('text').textContent='';$('sub').textContent='';setNext('');G={k:0,f:0,B};tally();layCards(B.board);$('cards').className='grid'+(B.new.length?' rest':'');[...$('cards').children].forEach(c=>{if(B.new.includes(c.dataset.s))c.classList.add('new','in')});   /* 勝つと もらえる2まいだけを 明るく見せる */
 const f=$('foe');f.style.transition='none';f.classList.add('out');void f.offsetWidth;f.style.transition='';await wait(500);f.classList.remove('out');SE.foe();await wait(700);for(let k=0;k<B.say.in.length;k++)await talk(B,'in',k);
 for(;;){const win=await match(B);$('cards').className='grid rest';if(win||B.id==='g'){if(win)SE.ok();await talk(B,win?'win':'lose');const fresh=B.id==='g'?B.board:B.new;HAVE=ORDER.filter(s=>HAVE.includes(s)||fresh.includes(s));const last=i===BATTLE.length-1;RUN++;return deck(fresh,B.id==='g'?'友達の 古いデッキを もらった':'新しい札が 2まい！',last?'もう いちど はじめから':i?'歩いていくと…':'つぎの 国へ',()=>run(()=>battle(last?(HAVE=[],0):i+1)))}
  await talk(B,'lose');if(!await pick([['もう いっかい',1],['つぎの 国へ',0]])){RUN++;return deck([],'相手は つぎの国で 待っているよ。\n札は へらない','もう いっかい 勝負',()=>run(()=>battle(i)))}}}
const run=f=>f().catch(e=>{if(e!==STOP){LOG.push('ERR '+(e&&e.stack||e));throw e}});
/* ---- はじめ ---- */
function probe(){return new Promise(ok=>{if(!SR)return ok('none');let d=0;const f=v=>{if(!d){d=1;unhear();ok(v)}};hearOnce({words:()=>{},end:e=>f(e||'')});if(REC)REC.onstart=()=>f('')})}
let busy=0;
let MODE=0;async function start(tap,f){if(busy)return;busy=1;RUN++;hush();TAP=tap;ac();$('micmsg').hidden=true;try{if(!tap){const e=await probe();if(e&&e!=='no-speech'&&e!=='aborted'){LOG.push('マイク '+e);const m=$('micmsg');m.hidden=false;m.textContent=e==='not-allowed'||e==='service-not-allowed'?'マイクが まだ使えません。「許可」を選んだあとは、もう一度「▶」を押してください。Claudeアプリの中では使えないので、Chromeで開いてください。':'この画面では 声を聞き取れません。「さわって」を選ぶと 遊べます。';return}}}finally{busy=0}
 for(const i of ['top','end','deck'])$(i).hidden=true;$('app').hidden=false;$('mic').hidden=tap;RUN++;await run(f||game)}
function home(){RUN++;hush();unhear();for(const i of ['app','end','deck'])$(i).hidden=true;$('top').hidden=false}
R.SND.forEach(s=>{const c=card(s);c.lastChild.textContent=SHOW[s];c.onclick=()=>{hush();RUN++;say('w_'+SHOW[s]).catch(()=>{})};$('show').appendChild(c)});
const mode=t=>{MODE=t;$('mV').classList.toggle('on',!t);$('mT').classList.toggle('on',!!t);$('mV').setAttribute('aria-pressed',!t);$('mT').setAttribute('aria-pressed',!!t)};mode(0);$('mV').onclick=()=>mode(0);$('mT').onclick=()=>mode(1);
$('go').onclick=()=>start(!!MODE);$('goB').onclick=()=>start(!!MODE,()=>{HAVE=[];FT=R.FOE0;return battle(0)});$('dBack').onclick=home;$('again').onclick=()=>start(TAP);$('home').onclick=$('exit').onclick=home;
document.addEventListener('visibilitychange',()=>{if(document.hidden&&!$('app').hidden)home()});   /* 画面を離れたら、マイクを閉じる */
$('hbg').src=IMG['athens-street-v1'];for(const i of ['lulu','hlulu'])$(i).src=IMG.lulu;$('micimg').src=IMG.mic;
