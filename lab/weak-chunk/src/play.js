/* ===== ぎゅっと つぶす: 弱い塊を短く言うと、ふくらんだ文字が踏まれて潰れ、2つの強い語のすき間に入る =====
   見ているのは「声の長さ」だけ。音が正しく省略できたかは判定しない(そう書いた報告: README)。
   点数・○×・時間切れは無い。だまっていても、長くても、まちがいにしない。通信・保存はしない。
   文を言った声だけ、すぐ1回聞きかえすためにメモリに置き、聞きかえしたら捨てる。 */
const $=i=>document.getElementById(i),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
let RUN=0,TAP=false,NOW=false;const STOP={stop:1},LOG=window.__log=[],NUM=[];
const wait=ms=>{const r=RUN;return new Promise((ok,ng)=>setTimeout(()=>r===RUN?ok():ng(STOP),ms))},now=()=>performance.now();
const ORDER=Object.keys(LINES),bare=t=>t.replace(/\*/g,'');   /* *語* = 強弱の基準(2026-12-30 キング採用)で大きい語 */
/* ---- 音 ---- */
let AC=null;const BUF={},SRC=new Set();
function ac(){if(!AC)AC=new (window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();return AC}
async function buf(id){if(BUF[id])return BUF[id];const s=atob(VOICE[id]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return BUF[id]=await ac().decodeAudioData(u.buffer)}
function stopAll(){SRC.forEach(s=>{try{s.stop()}catch(e){}});SRC.clear()}
/* cb(すすんだms) を、鳴っている間 1こまごとに呼ぶ */
function ring(b,cb){const r=RUN;return new Promise((ok,ng)=>{const s=ac().createBufferSource();s.buffer=b;s.connect(AC.destination);const t0=AC.currentTime+.03;let on=1;const f=()=>{if(!on||r!==RUN)return;const t=(AC.currentTime-t0)*1000;if(t>=0)cb(t);requestAnimationFrame(f)};s.onended=()=>{on=0;SRC.delete(s);r===RUN?ok():ng(STOP)};SRC.add(s);s.start(t0);if(cb)requestAnimationFrame(f)})}
async function play(id,cb){const r=RUN,b=await buf(id);if(r!==RUN)throw STOP;LOG.push('♪'+id);return ring(b,cb)}
function tone(l,vol,type){const c=ac(),t=c.currentTime+.02;l.forEach(([f,a,d,g2])=>{const o=c.createOscillator(),g=c.createGain();o.type=type||'square';o.frequency.setValueAtTime(f,t+a);if(g2)o.frequency.exponentialRampToValueAtTime(g2,t+a+d);g.gain.setValueAtTime(.0001,t+a);g.gain.exponentialRampToValueAtTime(vol||.05,t+a+.008);g.gain.exponentialRampToValueAtTime(.0001,t+a+d);o.connect(g);g.connect(c.destination);o.start(t+a);o.stop(t+a+d+.05)})}
const buzz=p=>{try{navigator.vibrate&&navigator.vibrate(p)}catch(e){}};
const SE={ok:()=>tone([[784,0,.09],[1175,.09,.2]],.045),jump:()=>tone([[260,0,.16,620]],.05,'triangle'),squash:()=>{tone([[210,0,.16,48]],.24,'triangle');tone([[900,.02,.05,300]],.02)},click:()=>tone([[1400,0,.03],[2100,.05,.05]],.05),boing:()=>tone([[160,0,.13,330],[330,.13,.2,150]],.09,'triangle'),drum:()=>tone([[130,0,.12,50]],.22,'triangle'),roll:()=>tone([[90,0,.6,110]],.05,'triangle'),end:()=>tone([[523,0,.1],[659,.1,.1],[784,.2,.1],[1047,.3,.35]],.045)};
/* ---- 耳(マイク)。長さを数字にして、声はすぐ捨てる。keep=1 の間だけ、聞きかえし用に覚える ---- */
const EAR={ok:false,cb:null,J:EARLIB.hear(),keep:null,
 async open(){ac();const M=navigator.mediaDevices;if(!M||!M.getUserMedia)throw {name:'NotFoundError'};const s=await M.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false,channelCount:1}});this.s=s;const n=AC.createMediaStreamSource(s),p=this.p=AC.createScriptProcessor(1024,1,1),z=AC.createGain();z.gain.value=0;n.connect(p);p.connect(z);z.connect(AC.destination);this.n=n;this.q=new Float32Array(0);p.onaudioprocess=e=>this.feed(e.inputBuffer.getChannelData(0));this.ok=true;s.getTracks().forEach(t=>t.onended=()=>{if(this.s===s)this.lost()})},
 lost(){this.close();TAP=true;$('mic').hidden=true;if(this.dead)this.dead()},
 close(){if(this.p){this.p.onaudioprocess=null;try{this.n.disconnect();this.p.disconnect()}catch(e){}}if(this.s)this.s.getTracks().forEach(t=>{t.onended=null;t.stop()});this.s=null;this.p=null;this.ok=false;this.cb=null;this.keep=null},
 listen(cb,live,o){this.J.set(Object.assign({end:420,max:6000},o||{}));this.J.reset();this.q=new Float32Array(0);this.t=0;this.from=now()+200;this.cb=cb;this.live=live;$('mic').classList.add('live');$('card').classList.add('lit')},
 rest(){this.cb=null;$('mic').classList.remove('live');$('card').classList.remove('lit')},
 feed(x){if(!this.cb||now()<this.from)return;if(this.keep){this.keep.push(new Float32Array(x));if(this.keep.length>AC.sampleRate*12/1024)this.keep.shift()}
  const fs=AC.sampleRate,N=Math.round(fs*.03),H=Math.round(fs*.012),a=new Float32Array(this.q.length+x.length);a.set(this.q);a.set(x,this.q.length);let o=0;
  for(;o+N<=a.length;o+=H){this.t+=12;const r=this.J.push(EARLIB.frame(a,o,fs),this.t);if(r&&this.cb){this.q=new Float32Array(0);this.cb(r);return}}
  this.q=a.slice(o);if(this.cb)this.live(this.J.ms,this.J.loud)},
 /* 覚えた声を、1回だけ鳴らせる形にする。鳴らしたら呼んだ側が捨てる */
 take(){const K=this.keep;this.keep=null;if(!K||!K.length)return null;const n=K.length*1024,x=new Float32Array(n);K.forEach((k,i)=>x.set(k,i*1024));let pk=0;for(const v of x)pk=Math.max(pk,Math.abs(v));if(pk<.004)return null;let a=0,z=n-1;while(Math.abs(x[a])<pk*.12)a++;while(Math.abs(x[z])<pk*.06)z--;const fs=AC.sampleRate;a=Math.max(0,a-Math.round(fs*.06));z=Math.min(n,z+Math.round(fs*.12));const b=AC.createBuffer(1,z-a,fs),d=b.getChannelData(0),g=Math.min(12,.6/pk);for(let i=a;i<z;i++)d[i-a]=x[i]*g;return b}};
/* ---- 絵 ---- 本編と同じ 1536×960。荷物のベルト */
const CAM={x:320,w:880,b:948};function lay(){const st=$('stage'),w=st.clientWidth,h=st.clientHeight,s=Math.max(w/CAM.w,h/860);$('world').style.transform=`scale(${s}) translate(${-(760-w/s/2)}px,${-(CAM.b-h/s)}px)`}addEventListener('resize',lay);
function sp(img,x,y,h,o){o=o||{};const e=el('div','sp '+(o.c||'')),i=el('img','in');i.src=IMG[img];i.alt='';e.appendChild(i);e.style.cssText=`left:${x}px;top:${y}px;height:${h}px;z-index:${o.z||Math.round(y)}`;$('world').appendChild(e);return e}
const set=(e,o)=>{for(const k in o)e.style.setProperty('--'+k,o[k])};
const act=(e,m)=>{if(!e)return;e.classList.remove(m);void e.offsetWidth;e.classList.add(m)};
let KI,LU,W=null,BAG=[],K0=430,KY=940;
const BELT=612,FLAT=.36;
/* 主役の文字 */
function word(k){if(W)W.remove();const t=bare(LINES[k].t),e=W=el('div');e.id='word';for(const c of t)e.appendChild(el('i','',c));e.style.fontSize=Math.min(190,Math.round(690/(t.length*.6)))+'px';$('world').appendChild(e);e.gap=Math.min(1,270/(e.offsetWidth||400));fat(1);return e}
function fat(q){W.classList.remove('flat','slide');W.classList.add('fat');W.lv=0;set(W,{x:q,y:1.12*q})}
/* lv: 0=ふくらみ 1=半分 2=ぺたんこ */
const SHAPE=[[1,1.12],[.98,.7],[0,FLAT]];
function shape(lv){W.lv=lv;const [x,y]=SHAPE[lv];W.classList.toggle('fat',lv<2);W.classList.add('flat');set(W,{x:lv===2?W.gap:x,y})}
function puffs(){const w=W.offsetWidth*.5;for(let i=0;i<6;i++){const p=el('i','puff'),l=i%2?1:-1;p.style.cssText=`left:${760+l*(w*.6+i*12)}px;top:${BELT-34}px;--px:${l*(60+i*14)}px`;$('world').appendChild(p);setTimeout(()=>p.remove(),460)}}
const wordH=()=>W.offsetHeight*(parseFloat(W.style.getPropertyValue('--y'))||1);
/* だれか(キング/ルル)が跳んで、文字を踏む */
async function stomp(e,lv,home){SE.jump();e.classList.remove('fast');set(e,{dx:(760-home)+'px',dy:-(KY-BELT+wordH()+70)+'px'});e.style.zIndex=900;await wait(300);e.classList.add('fast');const h=W.offsetHeight*(lv===2?FLAT:SHAPE[lv][1]);set(e,{dy:-(KY-BELT+h-12)+'px'});await wait(110);shape(lv);SE.squash();buzz(lv===2?45:25);puffs();cueSmall(lv===2);await wait(230);e.classList.remove('fast');set(e,{dx:'0px',dy:'0px'});await wait(360);e.style.zIndex=KY}
/* ---- 窓とカンペ ---- */
const quiet=()=>{$('who').textContent='';$('msg').className='win';$('msgText').textContent=''};
const lulu=t=>{$('who').textContent='LULU';$('msg').className='win lulu';$('msgText').textContent=t;LOG.push('“'+t)};
const parts=(e,t)=>{t.split(' ').forEach((w,i)=>{if(i)e.append(' ');e.appendChild(el('b',w.includes('*')?'big':'weak',bare(w)))});return e};
function cue(k,full){const c=$('cue');c.textContent='';const s=LINES[k].s;c.className=bare(full?s.join(' '):LINES[k].t).length>17?'long':'';if(!full){c.appendChild(parts(el('span','w'),LINES[k].t));return}
 s.forEach((t,i)=>{if(!t)return;if(i)c.append(' ');const e=parts(el('span',i===1?'w s':'s'),t);e.dataset.i=i;c.appendChild(e)})}
const cueSmall=v=>{const e=$('cue').querySelector('.w');if(e)e.classList.toggle('s',v)};
/* ---- お手本 ---- はっきり=文字がふくらむ / つぶす=文字がぺたんこ */
async function model(k,n){if(n==='c'){fat(1);cueSmall(false);act(LU,'hop');await play(k+'-c',t=>set(W,{x:1.06+.05*Math.sin(t/60),y:1.2}));set(W,{x:1,y:1.12})}
 else{act(LU,'hop');const p=play(k+'-r');shape(2);SE.squash();cueSmall(true);await p}await wait(240)}
/* ---- 自分の番 ---- 返す物: {dur,peaks} / {dur:-1}=ずっと静か / {tap:1} */
function turn(still,live,o){const r=RUN;return new Promise((ok,ng)=>{let tm=null,over=0;const end=v=>{if(over)return;over=1;clearTimeout(tm);EAR.rest();EAR.dead=null;$('stage').onclick=null;if(r!==RUN)return ng(STOP);LOG.push('🎤'+(v.tap?'tap':v.dur));ok(v)};
 const arm=()=>{clearTimeout(tm);tm=setTimeout(()=>end({dur:-1}),still)};arm();
 if(TAP||!EAR.ok){$('stage').onclick=()=>end({tap:1,dur:0});return}
 EAR.dead=()=>{EAR.dead=null;$('stage').onclick=()=>end({tap:1,dur:0})};
 EAR.listen(v=>end(v),ms=>{if(ms>0)arm();live(ms)},o)})}
const LIM=k=>VT.lim[k];   /* [短すぎる下, 短いと見る上, お手本のつぶす長さ, はっきりの長さ] ミリ秒 */
/* 塊だけ: 短く言えたら踏む。2回でぺたんこ */
async function squashTurn(k,first){const [lo,hi,,cl]=LIM(k);let lv=0,long=0,sil=0,tries=0;fat(1);cueSmall(false);lulu(first?'省略で 言ってみて！':'言ってみて！');
 while(lv<2){const v=await turn(sil?30000:20000,ms=>{if(ms>0){const e=Math.min(1.5,1+Math.max(0,ms-hi)/900),b=SHAPE[lv];set(W,{x:b[0]*e*(1-.12*Math.min(1,ms/hi)),y:b[1]*(1-.1*Math.min(1,ms/hi))});W.classList.remove('slide')}});
  if(v.dur===-1){sil++;if(sil>=3){await stomp(LU,2,LU.home);break}quiet();await model(k,'r');await wait(200);const l=lv;fat(1);if(l)shape(l);cueSmall(false);lulu('言ってみて！');continue}   /* 静かなら、お手本をもう1回。3回目はルルが踏んで進む */
  if(!v.tap){if(v.dur<lo){shape(lv);act(W,'boing');continue}tries++;NUM.push(k+' '+v.dur+'ms/'+v.peaks)}
  if(v.tap||v.dur<=hi){lv++;await stomp(KI,lv,KI.home);continue}
  /* 長い: 文字がのびて、ぽよんともどる。だめとは言わない。2回つづいたら、お手本のあとルルもいっしょに踏む */
  long++;shape(lv);SE.boing();act(W,'boing');LOG.push('のび');await wait(520);if(long%2===0){quiet();const l=lv;await model(k,'r');fat(1);if(l)shape(l);cueSmall(false);lulu('言ってみて！');lv++;await stomp(LU,lv,LU.home)}else await play(k+'-r')}
 quiet();SE.click();const c=el('div','lock','カチャ');c.style.cssText=`left:760px;top:${BELT-60}px`;$('world').appendChild(c);setTimeout(()=>c.remove(),800);await wait(420)}
/* 強い語のスーツケースが両側から来て、文字がすき間に入る */
function bag(t,x,im,from){const b=el('div','bag'),i=el('img');i.src=IMG[im];i.alt='';b.append(i,el('b','',t.replace(/[^A-Za-z']/g,'').toUpperCase()));b.style.cssText=`left:${x}px;top:${BELT+8}px;z-index:620`;set(b,{dx:from+'px'});$('world').appendChild(b);return b}
async function bags(k){const s=LINES[k].s;SE.roll();BAG=[bag(s[0],505,'bagA',-620),bag(s[2],1015,'bagB',620)];await wait(40);BAG.forEach(b=>set(b,{dx:'0px'}));W.classList.add('slide');await wait(780);SE.click();cue(k,true);LOG.push('文'+k)}
const light=i=>$('cue').querySelectorAll('span').forEach(e=>e.classList.toggle('on',+e.dataset.i===i));
/* お手本の文: 強い語でスーツケースがはね、文字は小さいまま */
async function sentence(k,b){const T=VT[k],hit=[0,0];act(LU,'hop');const cb=t=>{for(const [i,q] of [[0,T.a],[1,T.b]])if(!hit[i]&&t>=q[0]-30){hit[i]=1;SE.drum();act(BAG[i],'hop');light(i*2)}if(t>=T.w[0]&&t<T.w[1])light(1)};await play(k+'-'+(b||'rs'),cb);light(-1)}
async function sayIt(k){lulu('言ってみて！');let sil=0;for(;;){EAR.keep=[];let up=0;const v=await turn(sil?30000:20000,(ms,l)=>{if(l>up*1.6&&l>.01){up=l;act(BAG[(BAG.n=(BAG.n||0)+1)%2],'hop')}up*=.93},{end:620,max:8000});
  if(v.dur===-1){sil++;EAR.keep=null;if(sil>=3)return null;quiet();await sentence(k);lulu('言ってみて！');continue}
  if(!v.tap&&v.dur<260){act(W,'boing');continue}
  if(!v.tap)NUM.push(k+' 文'+v.dur+'ms/'+v.peaks);return v.tap?null:EAR.take()}}
/* お手本 → 自分の声 を続けて聞く。聞いたら捨てる */
async function compare(k,mine){if(!mine)return;$('ab').hidden=false;$('mic').hidden=true;{$('abL').className='on';$('abK').className='';await sentence(k);await wait(260);$('abL').className='';$('abK').className='on';act(KI,'hop');LOG.push('♪じぶん');await ring(mine,()=>{});await wait(260)}$('ab').hidden=true;$('abK').className='';$('mic').hidden=TAP}
async function chunk(k,first){cue(k,false);word(k);act(W,'boing');SE.ok();quiet();await wait(500);LOG.push('?'+k);
 await model(k,'c');await wait(160);await model(k,'r');await wait(120);if(first){await model(k,'c');await wait(160);await model(k,'r')}
 await squashTurn(k,first);await bags(k);await sentence(k);await wait(150);const mine=await sayIt(k);quiet();SE.ok();act(KI,'hop');act(LU,'hop');await wait(300);await compare(k,mine);
 /* 荷物ごとベルトで流れていく */
 SE.roll();BAG.forEach(b=>set(b,{dx:'980px'}));W.classList.add('slide');set(W,{dx:'980px'});await wait(760);BAG.forEach(b=>b.remove());W.remove();W=null;BAG=[]}
async function end(){quiet();$('mic').hidden=true;$('cue').textContent='';$('cue').className='long';for(const k of ORDER){cue(k,true);word(k);shape(2);const s=LINES[k].s;BAG=[bag(s[0],505,'bagA',0),bag(s[2],1015,'bagB',0)];await sentence(k);await wait(90);BAG.forEach(b=>b.remove());W.remove();W=null}SE.end();act(KI,'hop');act(LU,'hop');$('cue').textContent='';LOG.push('END');
 const c=$('card'),b=el('div','dqbox');b.id='again';c.classList.add('fin');const L=[['もう いっかい',()=>start(TAP)],['はじめの がめん',home]];if(NUM.length)L.push(['声の長さを コピー',async q=>{const t='ぎゅっとつぶす 試作 '+NUM.join(' / ');try{await navigator.clipboard.writeText(t);q.lastChild.textContent='コピーしました'}catch(e){q.lastChild.textContent='コピーできませんでした'}},1]);
 L.forEach(([t,f,stay],i)=>{const q=el('button','dq'+(i?'':' sel'));q.type='button';q.append(el('span','cur','▶'),el('span','',t));q.onclick=()=>{SE.ok();f(q)};b.appendChild(q)});c.appendChild(b)}
async function game(){const w=$('world');w.textContent='';W=null;BAG=[];const g=el('img','bg');g.src=IMG.belt;g.alt='';w.appendChild(g);lay();LU=sp('lulu',560,KY,196);LU.home=560;KI=sp('king',420,KY,220);KI.home=420;let first=true;for(const k of ORDER){await chunk(k,first);first=false}await end()}
async function start(tap){RUN++;stopAll();TAP=tap;NOW=true;NUM.length=0;ac();const a=$('again');if(a)a.remove();$('card').classList.remove('fin');$('ab').hidden=true;$('micmsg').hidden=true;
 if(!tap&&!EAR.ok){if(EAR.busy)return;EAR.busy=1;try{await EAR.open()}catch(e){LOG.push('マイク '+(e&&e.name));NOW=false;const m=$('micmsg');m.hidden=false;$('gotap').hidden=false;m.textContent=e&&e.name==='NotAllowedError'?'マイクが まだ使えません。「許可」を選んだあとは、もう一度「こえで つぶす」を押してください。Claudeアプリの中では使えないので、Chromeで開いてください。':'マイクが見つかりません。「マイクなしで あそぶ」は、絵をさわって つぶします。';return}finally{EAR.busy=0}}
 $('top').hidden=true;$('mic').hidden=tap;const r=++RUN;try{await game()}catch(e){if(e!==STOP){LOG.push('ERR '+(e&&e.stack||e));throw e}}}
function home(){RUN++;stopAll();EAR.close();EAR.rest();EAR.keep=null;NOW=false;$('hear').hidden=true;$('top').hidden=false}
/* ---- ききくらべ ---- */
function hearPage(){const L=$('hlist');RUN++;stopAll();ac();$('hear').hidden=false;$('top').hidden=true;if(L.children.length)return;
 for(const k of ORDER){const c=el('div','hc'),h=el('h2');h.append(bare(LINES[k].t)+' ',el('small','',bare(LINES[k].s.filter(Boolean).join(' '))));c.appendChild(h);
  for(const [n,A] of [['ことばだけ',[['c','はっきり'],['r','つぶす']]],['文の中',[['cs','はっきり'],['rs','つぶす']]],['文から切りだし',[['x','つぶす']]]]){const r=el('div','hr');r.appendChild(el('span','',n));A.forEach(([i,t])=>{const b=el('button',i==='x'?'one':'','▶ '+t);b.type='button';b.dataset.id=k+'-'+i;b.onclick=async()=>{RUN++;stopAll();L.querySelectorAll('.on').forEach(q=>q.classList.remove('on'));b.classList.add('on');try{await play(k+'-'+i)}catch(e){if(e!==STOP)throw e}finally{b.classList.remove('on')}};r.appendChild(b)});c.appendChild(r)}L.appendChild(c)}}
$('go').onclick=()=>start(false);$('gotap').onclick=()=>start(true);$('gohear').onclick=hearPage;$('exit').onclick=$('hback').onclick=home;
document.addEventListener('visibilitychange',()=>{if(document.hidden&&NOW&&$('top').hidden)home()});   /* 画面を離れたら、マイクを閉じて、覚えた声も捨てる */
$('hbg').src=IMG.belt;$('h3').src=$('abLi').src=IMG.lulu;$('h4').src=$('abKi').src=IMG.king;$('micimg').src=IMG.mic;
