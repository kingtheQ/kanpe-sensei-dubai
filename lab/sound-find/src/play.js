/* ===== こえで よぶ: 1場面・絵は1つ。ほしい物をよぶ。よんだ音の物が来る(反対の音なら、反対の物が来る) =====
   点数・○×・時間切れは無い。だまっていても、まちがいにしない。保存・通信・録音はしない。 */
const $=i=>document.getElementById(i),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
let RUN=0,TAP=false,NOW=false;const STOP={stop:1},LOG=window.__log=[];
const wait=ms=>{const r=RUN;return new Promise((ok,ng)=>setTimeout(()=>r===RUN?ok():ng(STOP),ms))};
const now=()=>performance.now();
/* ---- 音 ---- */
let AC=null;const BUF={},SRC=new Set();
function ac(){if(!AC)AC=new (window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();return AC}
async function buf(id){if(BUF[id])return BUF[id];const s=atob(VOICE[id]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return BUF[id]=await ac().decodeAudioData(u.buffer)}
function stopAll(){SRC.forEach(s=>{try{s.stop()}catch(e){}});SRC.clear()}
async function play(id){const r=RUN,b=await buf(id);if(r!==RUN)throw STOP;LOG.push('♪'+id);return new Promise((ok,ng)=>{const s=ac().createBufferSource();s.buffer=b;s.connect(AC.destination);s.onended=()=>{SRC.delete(s);r===RUN?ok():ng(STOP)};SRC.add(s);s.start()})}
function tone(l,vol,type){const c=ac(),t=c.currentTime+.02;l.forEach(([f,a,d,g2])=>{const o=c.createOscillator(),g=c.createGain();o.type=type||'square';o.frequency.setValueAtTime(f,t+a);if(g2)o.frequency.exponentialRampToValueAtTime(g2,t+a+d);g.gain.setValueAtTime(.0001,t+a);g.gain.exponentialRampToValueAtTime(vol||.05,t+a+.008);g.gain.exponentialRampToValueAtTime(.0001,t+a+d);o.connect(g);g.connect(c.destination);o.start(t+a);o.stop(t+a+d+.05)})}
const SE={ok:()=>tone([[784,0,.09],[1175,.09,.2]],.045),fly:()=>tone([[330,0,.5,1200]],.05,'triangle'),land:()=>tone([[190,0,.14,70]],.16,'triangle'),bonk:()=>tone([[240,0,.09,120],[200,.1,.1,90]],.13,'triangle'),huh:()=>tone([[520,0,.2,760]],.05,'triangle'),beat:()=>tone([[120,0,.1,50]],.2,'triangle'),end:()=>tone([[523,0,.1],[659,.1,.1],[784,.2,.1],[1047,.3,.35]],.045)};
/* ---- 口の絵(計算で描く。104×72 のドット) ----  o=開き w=横の広さ t=舌の見え方 */
const SHAPE=[{o:.88,w:1,t:1},{o:.5,w:.3,t:.45}],SHUT={o:0,w:.45,t:0};let MO=Object.assign({},SHUT);
function drawMouth(m){const g=$('mouth').getContext('2d'),W=104,H=72,im=g.createImageData(W,H),d=im.data,rx=17+21*m.w,ry=21*m.o,n=2+m.w*.9,cx=52,cy=30+5*m.o,lip=6;
 const put=(x,y,c)=>{const i=(y*W+x)*4;d[i]=c>>16;d[i+1]=c>>8&255;d[i+2]=c&255;d[i+3]=255};
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const X=x+.5-cx,Y=y+.5-cy,up=Y<0,ax=Math.abs(X),lift=m.w*3*(ax/rx)**2,Z=Y+lift;   /* 口のはしが、少し上がる */
  const ins=ry>1?(ax/rx)**n+(Math.abs(Z)/ry)**2:9,out=(ax/(rx+lip))**2.2+(Math.abs(Z)/(ry+(up?lip+1:lip+3)))**2;
  if(ins<1){if(Z<-ry*.45&&Z<-ry+8&&m.o>.2)put(x,y,ax%9<1?0xd8d2c4:0xffffff);else if(m.t>.2&&Z>ry*(1-.95*m.t)&&ax<rx*.8)put(x,y,ax<1&&m.o>.6?0xc95d70:0xee8696);else put(x,y,0x4a1024)}
  else if(out<1)put(x,y,(ins<1.35&&ry>1)||(ry<=1&&Math.abs(Z)<1.2)?0x8a2438:up&&Z<-ry-3&&ax<8&&ax>1?0xf08a94:0xd95566);
  else if(out<1.16)put(x,y,0x2a1a10)}
 g.putImageData(im,0,0)}
let MT=SHUT;function mouth(to,k){MT=to;const c=k==null?1:k;for(const q of ['o','w','t'])MO[q]+=(to[q]-MO[q])*c;drawMouth(MO);LOG.mouth=MO}
const tag=k=>{const t=$('tag');t.hidden=!k;if(k)t.src=IMG[k]};
/* ---- 耳(マイク)。声はこの部品の中で数字にして、すぐ捨てる ---- */
const EAR={ok:false,on:0,cb:null,J:EARLIB.judge(NET),
 async open(){ac();const M=navigator.mediaDevices;if(!M||!M.getUserMedia)throw {name:'NotFoundError'};const s=await M.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false,channelCount:1}});this.s=s;const n=AC.createMediaStreamSource(s),a=this.a=AC.createAnalyser();a.fftSize=2048;n.connect(a);this.n=n;this.b=new Float32Array(2048);this.ok=true;s.getTracks().forEach(t=>t.onended=()=>{if(this.s===s)this.lost()});this.tm=setInterval(()=>this.tick(),12)},
 lost(){this.close();TAP=true;$('mic').hidden=true;if(this.dead)this.dead()},
 close(){clearInterval(this.tm);if(this.s)this.s.getTracks().forEach(t=>{t.onended=null;t.stop()});this.s=null;this.ok=false;this.cb=null},
 listen(cb,live){this.J.reset();this.from=now()+220;this.cb=cb;this.live=live;$('mic').classList.add('live');$('card').classList.add('lit')},
 rest(){this.cb=null;$('mic').classList.remove('live');$('card').classList.remove('lit')},
 tick(){if(!this.cb||!this.a)return;const t=now();if(t<this.from)return;const N=EARLIB.plan(AC.sampleRate).N;this.a.getFloatTimeDomainData(this.b);const r=this.J.push(EARLIB.frame(this.b,2048-N,AC.sampleRate),t);this.live(this.J.live,this.J.loud);if(r)this.cb(r)}};
/* ---- 絵 ---- 本編と同じ 1536×960。浜辺のまん中だけを見せる */
const CAM={x:372,w:920};function lay(){const w=$('stage').clientWidth,s=w/CAM.w,h=w*960/1536;$('world').style.transform=`scale(${s}) translate(${-CAM.x}px,${-(960-h/s)}px)`}addEventListener('resize',lay);
function sp(img,x,y,h,o){o=o||{};const e=el('img','sp '+(o.c||''));e.src=IMG[img];e.alt='';e.dataset.k=img;e.style.cssText=`left:${x}px;top:${y}px;height:${h}px;z-index:${o.z||Math.round(y)}`;for(const k of ['dx','dy','ro','sc'])if(o[k]!=null)e.style.setProperty('--'+k,o[k]);$('world').appendChild(e);return e}
const set=(e,o)=>{for(const k in o)e.style.setProperty('--'+k,o[k])};
const act=(e,m)=>{e.classList.remove('hop','nod');void e.offsetWidth;e.classList.add(m)};
/* 物の顔: 目2つと口の場所(%) */
const FACE={cap:[52,74,36,64,55],cup:[34,58,46,46,66],bag:[38,60,55,49,72],bug:[44,64,48,55,68],hat:[38,60,34,49,54],hut:[38,62,34,50,84]};
const HOME=[[690,694],[862,694]];let T=[];
function thing(k,i){const b=el('button','t idle'+(i?' two':'')),y=el('div','ty'),c=el('div','tb'),m=el('img'),f=FACE[k];b.type='button';b.setAttribute('aria-label',k);b.dataset.k=k;m.src=IMG[k];m.alt='';c.appendChild(m);
 for(const x of [f[0],f[1]]){const e=el('i','eye');e.style.cssText=`left:${x}%;top:${f[2]}%`;c.appendChild(e)}const o=el('i','mo');o.style.cssText=`left:${f[3]}%;top:${f[4]}%`;c.appendChild(o);y.appendChild(c);b.appendChild(y);
 b.style.cssText=`left:${HOME[i][0]}px;top:${HOME[i][1]}px;z-index:1000`;$('world').appendChild(b);return {k,i,b,y,c,o,home:HOME[i]}}
const face=(t,m)=>{t.o.style.setProperty('--o',m.o);t.o.style.setProperty('--w',m.w)};
const lift=(t,ly,sc)=>{t.c.style.setProperty('--ly',ly+'px');t.c.style.setProperty('--sc',sc||1)};
/* 物が鳴く。口の絵も、母音の始まりと終わりに合わせて、同じ形になる */
async function sing(t){const [a,z]=VT[t.k],m=SHAPE[t.i],r=RUN;tag(t.k);t.b.classList.add('sing');const nt=el('div','note1','♪');nt.style.cssText=`left:${t.home[0]+44}px;top:${t.home[1]-150}px`;$('world').appendChild(nt);
 const step=(x,ms,k)=>setTimeout(()=>{if(r===RUN){mouth(x,k);face(t,x)}},ms),end={o:t.k==='cap'||t.k==='cup'?0:.14,w:m.w*.7,t:.3};
 const p=play(t.k),d=30;step(m,Math.max(0,a-60+d),.55);step(m,a+d,1);step(end,z+d,.7);step(end,z+40+d,1);step(SHUT,VT[t.k][2]+120,1);
 try{await p;await wait(140)}finally{nt.remove();t.b.classList.remove('sing')}}
/* 飛んでいく(弧)・もどる */
async function fly(t,x,y,o){o=o||{};const b=t.b;b.classList.remove('idle');b.classList.add('fly');b.style.zIndex=1200;lift(t,0,o.sc||1);t.c.style.setProperty('--ro',(o.ro||0)+'deg');b.style.setProperty('--dx',(x-t.home[0])+'px');t.y.style.setProperty('--dy',(y-t.home[1]-82*((o.sc||1)-1))+'px');SE.fly();LOG.push('→'+t.k+(o.big?'大':''));await wait(740);if(o.z)b.style.zIndex=o.z;SE.land()}
async function back(t){const b=t.b;b.style.zIndex=1200;t.c.style.setProperty('--ro','0deg');lift(t,0,1);b.style.setProperty('--dx','0px');t.y.style.setProperty('--dy','0px');await wait(740);b.classList.remove('fly');b.classList.add('idle');b.style.zIndex=1000}
/* ---- 会話の窓 ---- */
const NAME={uncle:'Uncle Joe',girl:'Mia',frog:'Frog',magic:'Anna',mom:'Rosa'};
async function say(id){const [w,t]=LINES[id];$('who').textContent=NAME[w];$('msg').className='win npc';$('msgText').textContent=t;LOG.push('“'+t);await play(id)}
const quietWin=()=>{$('who').textContent='';$('msg').className='win';$('msgText').textContent=''};
/* ---- 6つの「ほしい」 ----  at=来る所 no=反対の物が来る所 set=場面 done=来たあと oops=反対が来たあと */
const NEED={
 cap:{who:'uncle',h:250,at:[1118,748,{sc:.86}],no:[1122,728,{ro:180,sc:.72}],bub:[1034,690],set:S=>{S.sun=sp('sun',1232,548,120,{c:'glow',z:300});S.d=[sp('drop',1062,770,34,{c:'drip',z:1100}),sp('drop',1182,790,34,{c:'drip',z:1100})]},done:S=>{S.d.forEach(e=>e.remove());act(S.p,'hop')},oops:S=>act(S.p,'nod')},
 cup:{who:'uncle',h:250,at:[930,946,{sc:.72,z:930}],no:[930,946,{ro:180,sc:.72,z:930}],bub:[1034,690],set:S=>{S.pot=sp('pot',1010,858,120,{ro:'20deg',z:1150});S.d=[sp('drop',936,860,30,{c:'drip',z:1100})]},done:S=>act(S.p,'hop'),oops:S=>act(S.p,'nod')},
 bag:{who:'girl',h:250,at:[985,952,{z:960}],no:[966,910,{sc:.62}],bub:[1034,690],set:S=>{S.f=[['apple',930,948],['banana',1005,952],['orange',1206,950]].map(([k,x,y],i)=>{const e=sp(k,x,y,70,{dx:(1110-x)+'px',dy:'-170px',z:970});setTimeout(()=>{set(e,{dx:'0px',dy:'0px'});e.classList.add('slow')},200+i*160);return e})},done:async S=>{S.f.forEach((e,i)=>{const x=parseFloat(e.style.left);setTimeout(()=>set(e,{dx:(985-x)+'px',dy:'-60px',sc:0}),i*130)});await wait(650);act(S.p,'hop')},oops:S=>{set(S.p,{dx:'44px'});act(S.p,'hop')},calm:S=>set(S.p,{dx:'0px'})},
 bug:{who:'frog',h:150,at:[985,944,{sc:.76}],no:[1116,954,{sc:1.1}],bub:[1034,690],set:()=>{},done:async S=>{for(let i=0;i<2;i++){act(S.p,'hop');act(S.t.b,'hop');await wait(430)}},oops:()=>{}},
 hat:{who:'magic',h:250,at:[976,952,{ro:180,sc:.9,z:960}],no:[976,954,{sc:1,z:940}],bub:[1034,690],set:S=>{S.r=sp('rabbit',976,942,96,{z:945});S.w=sp('wand',1196,850,96,{z:1150})},done:async S=>{set(S.r,{dy:'-150px'});await wait(330);S.r.style.zIndex=950;set(S.r,{dy:'10px'});await wait(420);SE.ok();set(S.r,{dy:'-78px'});set(S.w,{ro:'-30deg'});await wait(250)},oops:async S=>{act(S.r,'hop')}},
 hut:{who:'mom',h:200,x:1160,at:[1146,958,{sc:1.62}],no:[1212,808,{sc:.46}],bub:[1034,690],set:S=>{S.sky=el('div','dim');S.rain=sp('rain',1186,732,160,{z:1300});S.p.classList.add('shiver')},done:S=>{S.p.classList.remove('shiver')},oops:()=>{}}};
const PAIR=[['cap','cup'],['bag','bug'],['hat','hut']];
const sizeOf=d=>Math.max(.92,Math.min(2.3,.95+(d-230)/520));   /* 長くのばすほど、大きい物が来る(ふつうに言えば、ふつうの大きさ) */
/* 自分の番。返す物: {k:0/1=どちらの物 2=まんなか 3=ほかの音 -1=ずっと静か, dur} */
function turn(still){const r=RUN;return new Promise((ok,ng)=>{let tm=null,over=0,busy=0;
 const end=v=>{if(over)return;over=1;clearTimeout(tm);EAR.rest();EAR.dead=null;T.forEach(t=>{t.b.onclick=null;lift(t,0,1);face(t,SHUT);t.b.classList.remove('soft')});mouth(SHUT);if(r!==RUN)return ng(STOP);LOG.push('🎤'+v.k+(v.s!=null?' '+v.s.toFixed(1):''));ok(v)};
 const rearm=()=>{clearTimeout(tm);tm=setTimeout(()=>end({k:-1}),still)};
 /* 声が出ている間ずっと: 近い方の物が浮き、遠い方がしぼむ。口の絵も声に合わせて動く */
 const live=q=>{if(q==null){if(EAR.up){EAR.up=0;T.forEach(t=>{lift(t,0,1);face(t,SHUT)})}mouth(SHUT,.25);return}EAR.up=1;rearm();tag('king');const u=(q+1)/2,m={};for(const c of ['o','w','t'])m[c]=SHAPE[0][c]*(1-u)+SHAPE[1][c]*u;mouth(m,.35);T.forEach((t,i)=>{const s=Math.max(0,i?q:-q);lift(t,-16-74*s,1+.22*s-.12*(1-s));face(t,{o:s*m.o,w:m.w})})};
 const hear=()=>{if(!over&&EAR.ok&&!TAP)EAR.listen(v=>end(v),live)};
 EAR.dead=()=>{if(!over)micGone()};
 T.forEach(t=>t.b.onclick=async()=>{if(over||busy)return;busy=1;EAR.rest();clearTimeout(tm);try{await sing(t);if(TAP)return end({k:t.i,dur:230});busy=0;tag('');rearm();hear()}catch(e){ng(e)}});
 tag(TAP?'':'king');rearm();hear()})}
function micGone(){$('mic').hidden=true;$('card').classList.remove('lit');LOG.push('マイクなし')}
/* ルルといっしょに、手びょうしで3回 */
async function chant(t){for(let i=0;i<3;i++){SE.beat();act(LU,'hop');await sing(t);await wait(60)}}
async function both(){await sing(T[0]);await wait(120);await sing(T[1]);tag('')}
let LU,KI;
async function need(k,first){const i=PAIR.findIndex(p=>p.includes(k)),q=PAIR[i].indexOf(k),D=NEED[k],good=T[q],bad=T[1-q];const S={p:null};
 S.p=sp(D.who,D.x||1120,936,D.h,{dx:'330px',c:'walk'});quietWin();await wait(30);set(S.p,{dx:'0px'});await wait(920);S.p.classList.remove('walk');D.set(S);LOG.push('?'+k);await say(k+'_q');
 const bub=el('div','bub'),bi=el('img');bi.src=IMG[k];bi.alt='';bub.appendChild(bi);bub.style.cssText=`left:${D.bub[0]}px;top:${D.bub[1]}px`;$('world').appendChild(bub);await wait(420);
 if(first)await both();
 let quiet=0,odd=0,miss=0,v;
 for(;;){v=await turn(quiet?25000:15000);
  if(v.k===-1){quiet++;if(quiet===1)await both();else if(quiet===2)await chant(good);else{await sing(good);v={k:q,dur:230};break}continue}   /* ずっと静かなら、物のほうから来る */
  if(v.k===q)break;
  if(v.k>1){odd++;if(v.k===2){SE.bonk();T.forEach(t=>{t.b.style.setProperty('--bk',(t.i?-34:34)+'px');t.b.classList.remove('idle');t.b.classList.add('bonk')});await wait(520);T.forEach(t=>{t.b.classList.remove('bonk');t.b.classList.add('idle')})}   /* どちらとも決められない時は、決めない */
   else{SE.huh();T.forEach(t=>{t.b.classList.add('soft');t.c.style.setProperty('--ro',(t.i?-14:14)+'deg')});await wait(620);T.forEach(t=>{t.c.style.setProperty('--ro','0deg')});await wait(200);T.forEach(t=>t.b.classList.remove('soft'))}
   if(odd%3===0)await chant(good);else if(odd%3===2)await both();
   if(odd+miss>=7){await sing(good);v={k:q,dur:230};break}continue}
  miss++;const [x,y,o]=D.no;bub.hidden=true;await fly(bad,x,y,Object.assign({},o,{sc:(o.sc||1)*Math.min(1.5,sizeOf(v.dur))}));await D.oops(S);await say(k+'_n');await wait(350);if(D.calm)D.calm(S);await back(bad);bub.hidden=false;await sing(bad);await sing(good);tag('');$('msgText').textContent=LINES[k+'_q'][1];
  if(miss%2===0)await chant(good);if(odd+miss>=7){v={k:q,dur:230};break}}
 bub.remove();act(KI,'hop');const z=sizeOf(v.dur),big=z>1.5,[x,y,o]=D.at;S.t=good;await fly(good,x,y,Object.assign({},o,{big,sc:(o.sc||1)*(k==='hut'?Math.min(z,1.08):z)}));SE.ok();const sc=say(k+(big?'_b':'_y'));sc.catch(()=>{});await D.done(S);await sc;act(LU,'hop');await wait(500);
 /* 人が帰り、物は棚の所へもどる */
 const rest=[...$('world').querySelectorAll('.sp')].filter(e=>e!==KI&&e!==LU);S.p.classList.add('walk');set(S.p,{dx:'420px'});rest.forEach(e=>{if(e!==S.p)e.classList.add('gone');if(e!==S.p)set(e,{sc:0})});await back(good);rest.forEach(e=>e.remove());quietWin()}
async function end(){/* おわり: 6つがならんで、手びょうしで歌う */
 quietWin();$('msg').className='win song';T.forEach(t=>t.b.remove());T=[];const X=[452,590,752,890,1052,1190],K=PAIR.flat(),A=K.map((k,j)=>{HOME[2]=[X[j]-0,684];const t=thing(k,2);t.i=j%2;t.home=[X[j],684];set(t.c,{sc:.8});return t});SE.end();await wait(700);const W=k=>LINES[k][1].slice(0,-1);let said='';
 for(let n=0;n<2;n++)for(const [j,t] of A.entries()){if(!n){said+=(j?j%2?', ':'!  ':'')+(j%2?W(t.k).toLowerCase():W(t.k));$('msgText').textContent=said+(j===5?'!':'')}SE.beat();act(j2(t),'hop');await sing(t)}
 tag('');act(KI,'hop');act(LU,'hop');LOG.push('END');const c=$('card'),b=el('div','dqbox');b.id='again';[['もう いっかい',()=>start(TAP)],['はじめの がめん',home]].forEach(([t,f],i)=>{const q=el('button','dq'+(i?'':' sel'));q.type='button';q.append(el('span','cur','▶'),el('span','',t));q.onclick=()=>{SE.ok();f()};b.appendChild(q)});$('mouth').hidden=true;$('mic').hidden=true;c.appendChild(b)}
const j2=t=>t.i?LU:KI;
async function game(){const w=$('world');w.textContent='';const g=el('img','bg');g.src=IMG.beach;g.alt='';w.appendChild(g);lay();LU=sp('lulu',462,948,206);KI=sp('king',584,948,230);
 for(const p of PAIR){T=p.map((k,i)=>{const t=thing(k,i);t.b.classList.add('pop');return t});SE.ok();const o=Math.random()<.5?[0,1]:[1,0];for(let n=0;n<2;n++)await need(p[o[n]],n===0);T.forEach(t=>t.b.classList.add('away'));await wait(520);T.forEach(t=>t.b.remove())}
 await end()}
async function start(tap){RUN++;stopAll();TAP=tap;NOW=true;ac();const a=$('again');if(a)a.remove();$('mouth').hidden=false;$('micmsg').hidden=true;
 if(!tap&&!EAR.ok){if(EAR.busy)return;EAR.busy=1;try{await EAR.open()}catch(e){LOG.push('マイク '+(e&&e.name));NOW=false;const m=$('micmsg');m.hidden=false;m.textContent=e&&e.name==='NotAllowedError'?'マイクが まだ使えません。「許可」を選んだあとは、もう一度「こえで よぶ」を押してください。Claudeアプリの中では使えないので、Chromeで開いてください。':'マイクが見つかりません。「さわって よぶ」で遊べます。';return}finally{EAR.busy=0}}
 $('top').hidden=true;$('mic').hidden=tap;tag('');mouth(SHUT);const r=++RUN;try{await game()}catch(e){if(e!==STOP){LOG.push('ERR '+(e&&e.stack||e));throw e}}}
function home(){RUN++;stopAll();EAR.close();EAR.rest();NOW=false;$('top').hidden=false}
$('go').onclick=()=>start(false);$('gotap').onclick=()=>start(true);$('exit').onclick=home;
document.addEventListener('visibilitychange',()=>{if(document.hidden&&NOW&&$('top').hidden)home()});   /* 画面を離れたら、マイクを閉じる */
$('hbg').src=IMG.beach;$('h1').src=IMG.cap;$('h2').src=IMG.cup;$('h3').src=IMG.lulu;$('h4').src=IMG.king;$('micimg').src=IMG.mic;drawMouth(MO);
