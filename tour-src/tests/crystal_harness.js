/* 未来の声の水晶(試作)の恒常テストの道具・ブラウザ不要。
   生成ページ(tour/index.html)から CRYS の部分だけを取り出し、node の vm で動かす。画面・マイク・保存(IndexedDB)・声を作る部品は作り物。
   見るもの: 日本語の宣言を残す流れ / 16さい未満は残さない / 3日目の夢で「ほしいか」 / 裏で作る / 約3分後にポケットが光る /
   作れなかったら「何も言わないね」→ 次の夢で「もういちど チャレンジ」/ ルルのポケットで消す(確認つき) / 通信に声を出さない / 点検の欄。
   声の出来・速さ・iPhone の Safari で動くかは見ない(実機で確認)。
   使い方: node crystal_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
const root=process.argv[2]||path.join(__dirname,'..','..');
const html=fs.readFileSync(path.join(root,'tour','index.html'),'utf8');
const a=html.indexOf('var CRYS=(function(){'),b=html.indexOf("try{window.CRYS=CRYS}catch(e){}");
if(a<0||b<0){console.log(JSON.stringify({err:'CRYS not found'}));process.exit(0)}
const SRC=html.slice(a,b+"try{window.CRYS=CRYS}catch(e){}".length);
const tick=()=>new Promise(r=>setImmediate(r));
async function settle(n){for(let i=0;i<(n||30);i++){await tick();if(i%5===4)await new Promise(r=>setTimeout(r,8))}}

function make(opt){
 opt=opt||{};
 const rates=[],lastCh=[],froms=[],ivs=[],net=[],said=[],mic=[],played=[],cacheDel=[],started=[],imported=[],cloned=[],gen=[],wake=[],persist=[],recTy=[];
 /* ---- 小さな DOM ---- */
 function node(tag,cls,text){const n={tag,cls:cls||'',_t:text==null?'':String(text),kids:[],l:{},disabled:false,style:{},id:'',type:'',
  parentNode:null,setAttribute(k,v){this['_a_'+k]=v},get className(){return this.cls},set className(v){this.cls=String(v)},
  appendChild(c){this.kids.push(c);c.parentNode=this;return c},insertBefore(c,ref){const i=this.kids.indexOf(ref);if(i<0)this.kids.push(c);else this.kids.splice(i,0,c);c.parentNode=this;return c},
  removeChild(c){const i=this.kids.indexOf(c);if(i>=0)this.kids.splice(i,1);c.parentNode=null;return c},
  addEventListener(t,f){(this.l[t]=this.l[t]||[]).push(f)},click(){(this.l.click||[]).slice().forEach(f=>f({}))},
  querySelector(sel){const want=sel.split(' ').pop().replace(/^\./,'');let hit=null;(function w(x){if(hit)return;if(x.tag===want||String(x.cls).split(' ').includes(want))hit=x;x.kids.forEach(w)})(this);return hit},
  get textContent(){return this._t+this.kids.map(k=>k.textContent).join('')},set textContent(v){this._t=String(v);this.kids=[]}};return n}
 const panel=node('div','');
 function all(x,out){out=out||[];out.push(x);x.kids.forEach(k=>all(k,out));return out}
 /* 地図の上の帯(🔊 sndBtn の隣に、ルルのポケット 🎒 が入る) */
 const body=node('body'),head=node('head'),mapbar=node('div','mapbar'),snd=node('button','btn sub','🔊');snd.id='sndBtn';mapbar.appendChild(snd);body.appendChild(mapbar);
 function buttons(){return all(panel).concat(all(body)).filter(n=>n.tag==='button'&&n.id!=='sndBtn'&&n.id!=='crysPocket')}
 function press(re){const b=buttons().find(n=>re.test(n.textContent));if(!b)throw new Error('no button '+re+' in ['+buttons().map(x=>x.textContent).join('|')+']');b.click();return b}
 const doc={getElementById:id=>all(body).concat(all(head)).find(n=>n.id===id)||null,createElement:t=>node(t),head,body};
 /* ---- IndexedDB(メモリ。非同期) ---- */
 const DB=opt.db||{};
 const indexedDB={open(){const q={};setImmediate(()=>{q.result={transaction(){const tx={};const os={get(k){const r={};setImmediate(()=>{r.result=DB[k]===undefined?undefined:DB[k];r.onsuccess&&r.onsuccess()});return r},
     put(v,k){DB[k]=v},delete(k){delete DB[k]}};tx.objectStore=()=>os;setImmediate(()=>setImmediate(()=>setImmediate(()=>tx.oncomplete&&tx.oncomplete())));return tx},close(){}};
   q.onsuccess&&q.onsuccess()});return q}};
 /* ---- マイク ---- */
 function MediaRecorder(stream,o){this.state='inactive';this.mimeType=(o&&o.mimeType)||'audio/mp4';recTy.push(this.mimeType)}
 /* android: Chrome は webm も mp4 も録れる(どちらを選ぶかを見る) */
 MediaRecorder.isTypeSupported=t=>opt.android?/^audio\/(webm|mp4)/.test(t):t==='audio/mp4';
 MediaRecorder.prototype.start=function(){this.state='recording';const me=this;setImmediate(()=>me.ondataavailable&&me.ondataavailable({data:{size:4000,_rec:1}}))};
 MediaRecorder.prototype.stop=function(){this.state='inactive';const me=this;setImmediate(()=>me.onstop&&me.onstop())};
 const navigator={mediaDevices:opt.noMic?undefined:{getUserMedia(c){mic.push(c);return opt.micDeny?Promise.reject(new Error('NotAllowed')):Promise.resolve({getTracks:()=>[{stop(){}}]})}}};
 if(opt.android){navigator.userAgent='Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36';
  navigator.wakeLock={request(t){wake.push('on:'+t);return Promise.resolve({release(){wake.push('off');return Promise.resolve()}})}};
  navigator.storage={persist(){persist.push(1);return Promise.resolve(true)}}}
 else navigator.userAgent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1';
 function Blob(parts,o){this.parts=parts;this.type=(o&&o.type)||'';this.size=parts.reduce((s,p)=>s+(p.size||p.byteLength||1),0)}
 Blob.prototype.arrayBuffer=function(){return Promise.resolve(new ArrayBuffer(Math.max(8,this.size)))};
 const URL0=function(u,base){this.href=new URL(u,base).href};
 URL0.createObjectURL=b=>'blob:'+(b&&b.type);URL0.revokeObjectURL=()=>{};
 function Audio(u){this.src=u;played.push(u);const me=this;Object.defineProperty(this,'playbackRate',{set(v){rates.push(v)},get(){return 1}});this.play=()=>{setImmediate(()=>me.onended&&me.onended());return Promise.resolve()};this.pause=()=>{}}
 function AudioContext(){this.sampleRate=48000}
 AudioContext.prototype.decodeAudioData=function(buf,ok){const n=48000*(opt.refSec||4),x=new Float32Array(n);for(let i=0;i<n;i++)x[i]=Math.sin(i/7)*.3;
  setImmediate(()=>ok({length:n,numberOfChannels:1,sampleRate:48000,getChannelData:()=>x}))};
 AudioContext.prototype.close=function(){};
 /* ---- 声を作る部品(作り物) ---- */
 const FAKE={PocketTTS:function(o){this.o=o;this.sampleRate=24000},chunksToWavBlob:(ch,sr)=>{lastCh.length=0;ch.forEach(c=>lastCh.push(c))||0;return new Blob([{size:ch.reduce((s,c)=>s+c.length*2,44)}],{type:'audio/wav'})}};
 FAKE.PocketTTS.prototype.load=function(p){
  if(opt.files){/* 本物と同じく1ファイルずつ: 1つ終わるたびに次のファイルの合計が増える */
   return new Promise((ok,ng)=>{const F=opt.files.slice();(function nx(){const f=F.shift();if(!f){ok();return}let i=0;(function st(){i++;p({type:'progress',label:f[0],loaded:Math.min(f[1],Math.round(f[1]*i/4)),total:f[1]});opt.onP&&opt.onP('load');
     if(i<4)setImmediate(st);else setImmediate(nx)})()})()})}
  if(opt.hang){p({type:'progress',label:'flow_lm_main',loaded:30e6,total:80e6});return new Promise(()=>{})}   /* 部品が止まったまま(Worker が落ちた・読みこみが止まった) */
  [['flow',50,100],['flow',100,100],['enc',21,21]].forEach(x=>p({type:'progress',label:x[0],loaded:x[1],total:x[2]}));return opt.loadFail?Promise.reject(new Error('Failed to fetch flow: 403')):Promise.resolve()};
 FAKE.PocketTTS.prototype.cloneVoice=function(pcm,o){cloned.push({len:pcm.length,sr:o.inputSampleRate,isF32:pcm instanceof Float32Array});return Promise.resolve('clone:1')};
 FAKE.PocketTTS.prototype.generate=function(t,o){gen.push(t);if(opt.files){for(let i=0;i<5;i++){o.onChunk(new Float32Array(24000*13/5));opt.onP&&opt.onP('make')}}else if(opt.speech){/* 話している声(2秒×5文・文のあいだに0.3秒の間)= 約11.2秒・36語 → 毎分約193語(速すぎる声) */const sr=24000;for(let k=0;k<5;k++){const x=new Float32Array(sr*2);for(let i=0;i<x.length;i++)x[i]=Math.sin(i/9)*.3;o.onChunk(x);if(k<4)o.onChunk(new Float32Array(Math.round(sr*.3)))}}else o.onChunk(new Float32Array(24000*13));return Promise.resolve({rtfx:1.4,genTime:9.3,audioDuration:13.2})};
 FAKE.PocketTTS.prototype.destroy=function(){opt.destroyed=(opt.destroyed||0)+1};
 /* ---- ゲームの外側 ---- */
 const G={sid:0,timers:[],view:'map',scene:null,phase:'',evCont:null};
 const save=opt.save||{};if(!save.win)save.win={step:0,m:{}};const trip=opt.trip||{day:1,days:[]};
 const ctx={console,setTimeout:(f,ms)=>{const t=setTimeout(f,(+ms||0)>=20000?1e7:Math.min(+ms||0,5));if((+ms||0)>=20000)t.unref();return t},clearTimeout,setInterval:(f,ms)=>{ivs.push(f);return 0},clearInterval:()=>{},
  document:doc,indexedDB,MediaRecorder,navigator,Blob,URL:URL0,Audio,AudioContext,Float32Array,ArrayBuffer,Promise,Math,JSON,Object,Array,String,Error,
  location:{href:'https://example.invalid/kanpe/tour/'},
  Date:(function(){let T=1.7e12;const D=function(){return new Date(T)};D.now=()=>(T+=1600);D.jump=ms=>{T+=ms};return D})(),
  caches:{delete(n){cacheDel.push(n);return Promise.resolve(true)}},
  fetch:(...x)=>{net.push(['fetch',String(x[0])]);return new Promise(()=>{})},XMLHttpRequest:function(){net.push(['xhr'])},WebSocket:function(u){net.push(['ws',u])},
  G,save,storeSave(){},PREF:{voice:100,silent:!!opt.silent},panel,carlCity:()=>ctx.__city||'',
  el:(t,c,x)=>node(t,c,x),clearPanel(){panel.textContent=''},setMsgInstant(t,w){ctx.MSG=[w,t]},later:(ms,fn)=>{const s=G.sid;setTimeout(()=>{if(G.sid===s)fn()},1)},
  clearTimers(){},stopSay(){},Snd:{go(){}},resetOUT(){},applyCtx(c){ctx.CTX=c},$m:()=>({hidden:false}),
  say(t,r,p,cb,who){said.push({t,who});setImmediate(()=>cb&&cb())},
  startVid(pl,vid,from){started.push(vid);froms.push(from);G.view='scene';G.scene={id:pl.id,vid,pl,d:ctx.DLG[vid],from}},
  /* 窓口の英語の宣言(本物の形: win=1・文ごとの diag/dp/di)と、窓口の場所 */
  DLG:{win_decl:{who:'Lulu',bg:'desk_rtw',sp:'desk_rtw',win:1,auto:0,turns:[{diag:'decl',dp:1,di:0,cue:'This is my promise, Lulu.'}]}},PBY:{ticket:{id:'ticket'}},
  WSTEP:['win_memo','win_decl','win_c1','win_route','win_back','win_price','win_rb','win_name','win_pass'],winRun(){ctx.WINRUN=(ctx.WINRUN||0)+1},
  dreamIn229:go=>go(),
  TRIP:{state:()=>trip},showMap(){G.view='map';G.scene=null},ROOMSC:{bg:'hroom'},
  DREC:{readDay:cb=>setImmediate(()=>cb(opt.en?[{buf:new ArrayBuffer(9),type:'audio/mp4',ms:2000},{buf:new ArrayBuffer(9),type:'audio/mp4',ms:2000},null,null,null,null,null,null,null]:[null,null,null,null,null,null,null,null,null])),
   playClip:(c,cb)=>{played.push('decl');setImmediate(cb)},stop(){}},
  speaker:null,cam:0,spX:0,spSay:false,luTalk:false};
 ctx.window=ctx;vm.createContext(ctx);
 if(!opt.noCore)vm.runInContext(fs.readFileSync(path.join(root,'lab','myvoice-en','core.js'),'utf8'),ctx,{filename:'core'});   /* 計算だけの部品(同じサイトの core.js)。noCore は読みこめない場合 */
 vm.runInContext(SRC,ctx,{filename:'crystal'});
 /* 本物の winAfter(生成ページから)。場面の終わり finishScene は d.win があると winAfter へ行く(本物と同じ1行) */
 const wa=html.indexOf('function winAfter(S){'),wb=html.indexOf('\n}',html.indexOf('W.step++;storeSave();winRun()',wa));
 vm.runInContext(html.slice(wa,html.indexOf('winRun()}',wa)+'winRun()}'.length),ctx,{filename:'winAfter'});
 ctx.finishScene=function(){const S=ctx.G.scene;if(S.d&&S.d.win){ctx.save.seen=ctx.save.seen||{};ctx.save.seen[S.vid]=(ctx.save.seen[S.vid]||0)+1;ctx.winAfter(S);return}ctx.ENDED=(ctx.ENDED||0)+1};
 ctx.__FAKE=FAKE;const C=ctx.CRYS;C._imp(u=>{imported.push(u);return opt.importFail?Promise.reject(new Error('import failed')):Promise.resolve(FAKE)});
 return {C,ctx,G,save,trip,DB,panel,body,froms,press,buttons,ivs,opt,jump:ms=>ctx.Date.jump(ms),
  ov:()=>all(body).find(n=>n.cls==='crysov')||null,ovText:()=>{const o=all(body).find(n=>n.cls==='crysov');return o?o.textContent:''},pocketBtn:()=>doc.getElementById('crysPocket'),
  net,rates,lastCh,said,mic,played,cacheDel,started,imported,cloned,gen,wake,persist,recTy,msg:()=>ctx.MSG,text:()=>panel.textContent};
}

const JA={buf:new ArrayBuffer(9),type:'audio/mp4',ms:9000};
const FILES=[['mimi_encoder',20e6],['text_conditioner',5e6],['flow_lm_main',80e6],['flow_lm_flow',20e6],['mimi_decoder',21e6]];
/* 地図にいるときの見回り(2秒ごと)を、時間を進めて回す */
async function bagTime(h){h.G.view='map';h.jump(181000);h.C._tick();await settle(4);h.C._tick();await settle(10)}
(async()=>{
 const out={};
 try{
  /* 1. オープニング: はい → 5文 → 残す → 次は英語 */
  let h=make();await settle();
  let nexted=0;h.C.jpScene(()=>{nexted++});await settle();
  out.ageAsk=/16さい以上？/.test(h.text());
  h.press(/^はい$/);await settle();
  out.paperJP=h.C.JP.every(t=>h.text().includes(t));out.paperN=h.C.JP.length;
  out.noBadWords=!/録音|テスト|測定/.test(h.text()+h.msg()[1]);
  h.press(/声を のこす/);await settle();
  out.recShows=/■ おわり/.test(h.text());
  h.press(/■ おわり/);await settle(40);
  out.canListen=/▶ きく/.test(h.text());
  h.press(/これで決まり/);await settle(40);
  out.jaSaved=!!(h.DB.ja&&h.DB.ja.buf);out.next1=nexted;out.jd=h.save.crys.jd;out.age=h.save.crys.age;
  out.micCalls=h.mic.length;
  /* 2. 3日目より前は水晶の夢にならない */
  h.trip.day=2;h.trip.days=[{d:1},{d:2}];out.due2=h.C.due(false)||h.C.due(true);
  h.trip.day=3;h.trip.days=[{d:1},{d:2},{d:3}];out.due3night=h.C.due(false);out.due3room=h.C.due(true);
  /* 3. 3日目の夢: 賢者が「ほしいかい？」。答えるまでは何も読みこまない */
  let fin=0;out.take=h.C.take(()=>{fin++},false);await settle();
  out.dreamVid=h.started.slice(-1)[0];
  const L=h.ctx.DLG.dream_c245.lines;out.dreamGift=L.some(l=>/Crystal of Your Future Voice/.test(l.n||''));out.dreamAsk=L.slice(-1)[0];
  out.dreamOwn=L.some(l=>/Your own voice will sleep inside/.test(l.n||''));
  out.importBeforeAnswer=h.imported.length;
  h.G.evCont();await settle();out.askSaid=h.said.map(x=>x.t);
  out.askText=/未来の声の水晶が、ほしいかい？/.test(h.text());out.askButtons=h.buttons().map(b=>b.textContent);
  out.noDownloadWord=!/ダウンロード|MB|読みこ/.test(h.text());
  h.press(/^ほしい$/);
  out.importRightAway=h.imported.length;out.gotAtYes=h.save.crys.got;out.waitText=!/お待ちください|待ってね/.test(h.text());
  out.byeText=/できあがったら、光って知らせる/.test(h.text());
  await settle(80);out.finished=fin;out.futSaved=!!(h.DB.fut&&h.DB.fut.buf);out.futGen=h.DB.fut&&h.DB.fut.gen;out.cloned=h.cloned;out.genText=h.gen[0];
  out.mkCleared=h.save.crys.mk===undefined;out.ph=h.C.state().st.ph;
  out.pocketShown=!!h.pocketBtn();out.pocketAria=h.pocketBtn()&&h.pocketBtn()['_a_aria-label'];
  const mb=h.body.kids[0].kids.map(n=>n.id);out.pocketOrder=mb;
  /* 4. 約3分たつまでは光らない → たったら(地図に2回続けていたら)ルルのポケットが光る */
  h.ctx.showMap();h.C._tick();h.C._tick();await settle();out.before3min=!!h.ov();
  h.G.view='scene';h.jump(181000);h.C._tick();h.C._tick();await settle();out.notInScene=!!h.ov();
  h.G.view='map';h.C._tick();await settle();out.firstTick=!!h.ov();h.C._tick();await settle();
  out.bag=/キング、ポケットが光ってる！/.test(h.ovText());out.bagButtons=h.buttons().map(b=>b.textContent);
  h.press(/とり出す/);await settle();
  out.shine=/水晶が光ってる！ できあがってるよ。/.test(h.ovText());out.luluDelete=/声はこのスマホの中だけだよ。消したくなったら、ポケットから消せるよ。/.test(h.ovText());
  out.openButtons=h.buttons().map(b=>b.textContent);out.aiLabel=/この声はAIで作りました/.test(h.ovText());out.credit=/CC BY 4\.0/.test(h.ovText());
  const p0=h.played.length;h.press(/▶ 水晶をなでる/);await settle(20);out.playedFuture=h.played.slice(p0);out.afterPat=/キングの声に聞こえる？|キングの声だ…！/.test(h.ovText());   /* 2026-12-22: 聞いたあとはルルの質問(作り直せる) */
  h.press(/水晶をしまう/);await settle();out.closed=!h.ov();out.bagFlag=h.save.crys.bag;
  h.C._tick();h.C._tick();await settle();out.bagOnce=!h.ov();out.takeAgain=h.C.take(()=>{},false);
  /* 5. ルルのポケット: なでる・水晶を消す(確認つき) */
  h.pocketBtn().click();await settle();
  out.pocket={text:/ルルのポケット/.test(h.ovText())&&/いま: 光っている/.test(h.ovText()),buttons:h.buttons().map(b=>b.textContent)};
  h.press(/水晶を消す/);await settle();
  out.pocket.confirm=h.ovText().replace(/^.*水晶を消す/,'').replace(/削除する.*$/,'');out.pocket.confirmButtons=h.buttons().map(b=>b.textContent);
  h.press(/^やめる$/);await settle();out.pocket.cancelKeeps=!!(h.DB.fut&&h.DB.ja)&&/いま: 光っている/.test(h.ovText());
  h.press(/水晶を消す/);await settle();h.press(/^削除する$/);await settle(40);
  out.afterDel={ja:h.DB.ja===undefined,fut:h.DB.fut===undefined,cache:h.cacheDel.slice(),got:h.save.crys.got,jd:h.save.crys.jd,bag:h.save.crys.bag,
   text:/消したよ/.test(h.ovText()),pocketGone:!h.pocketBtn()};
  h.press(/とじる/);await settle();out.net1=h.net.slice();

  /* 6. いらない: 何も読みこまない・水晶はもらわない・もう聞かない */
  let n=make({db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]}});await settle();
  n.C.take(()=>{},false);await settle();n.G.evCont();await settle();n.press(/^いらない$/);await settle(20);
  out.no={import:n.imported.length,got:n.save.crys.got,no:n.save.crys.no,dueAgain:n.C.due(false),pocket:!!n.pocketBtn(),text:/ゆっくりおやすみ/.test(n.text())};
  /* 6b. いらない でも、あとの国の夢でもう一度聞く(2026-12-16 KING: チャンスは1回で終わらない) */
  {const q=make({db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]}});await settle();q.ctx.__city='NBO';
   const first=q.C.due(false);q.C.take(()=>{},false);await settle();q.G.evCont();await settle();q.press(/^いらない$/);await settle(20);
   const sameCity=q.C.due(false);q.ctx.__city='DOH';const laterCity=q.C.due(false);const asked=q.C.take(()=>{},false);await settle();q.G.evCont();await settle();
   const askedText=/ほしいかい/.test(q.text())||q.started.slice(-1)[0]==='dream_c245';q.press(/^いらない$/);await settle(20);const sameAgain=q.C.due(false);const noKey=q.save.crys.no;q.ctx.__city='RVN';
   const third=q.C.due(false);q.ctx.__city='DOH';q.save.crys.no=undefined;
   /* もらっていない人(夢をまだ見ていない・マイクが使えなかった夜)は、次の夢でも聞かれる */
   out.reoffer={first,sameCity,laterCity,asked,sameAgain,third,noKey,askedText,vid:q.started.slice(-1)[0]}}

  /* 7. 16さい未満: 声を残さない・水晶の中身は賢者の声 */
  let k=make();await settle();let n2=0;k.C.jpScene(()=>{n2++});await settle();k.press(/^いいえ$/);await settle(20);
  out.u16={next:n2,mic:k.mic.length,ja:!!k.DB.ja,age:k.save.crys.age};
  k.trip.day=3;k.trip.days=[{d:3}];k.C.take(()=>{},false);await settle();
  out.u16dream=k.ctx.DLG.dream_c245.lines.some(l=>/my voice will be inside/.test(l.n||''));
  k.G.evCont();await settle();k.press(/^ほしい$/);await settle(20);out.u16import=k.imported.length;
  await bagTime(k);out.u16bag=/ポケットが光ってる/.test(k.ovText());k.press(/とり出す/);await settle();
  out.u16text=/賢者の声が入ってる/.test(k.ovText());out.u16ai=/AIで作りました/.test(k.ovText());
  k.press(/▶ 水晶をなでる/);await settle(30);out.u16said=k.said.filter(s=>s.who==='sage'&&k.C.EN.includes(s.t)).map(s=>s.t);
  k.press(/水晶をしまう/);await settle();k.pocketBtn().click();await settle();k.press(/水晶を消す/);await settle();
  out.u16confirm=/未来の声の水晶は削除されます。削除しますか？/.test(k.ovText());

  /* 8. 作れなかった(通信なし) → ルル「何も言わないね」→ 次に眠った夢で「もういちど チャレンジ」 */
  let f=make({loadFail:true,db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]}});await settle(20);
  f.C.take(()=>{},false);await settle();f.G.evCont();await settle();f.press(/^ほしい$/);await settle(60);
  out.fail={ph:f.C.state().st.ph,why:f.C.state().st.why,fut:!!f.DB.fut,dueBeforeLulu:f.C.due(true)};
  await bagTime(f);out.fail.silent=/あれ？ 水晶、何も言わないね。/.test(f.ovText());out.fail.silentButtons=f.buttons().map(b=>b.textContent);
  out.fail.sageVoice=f.said.filter(s=>f.C.EN.includes(s.t)).length;
  f.press(/水晶をしまう/);await settle();out.fail.quiet=f.save.crys.quiet;out.fail.dueRoom=f.C.due(true);
  /* 8a. もういちど(まだ通信なし) → 「水晶は 復活しなかった」で目がさめる */
  let fd=0;const st0=f.started.length;f.C.take(()=>{fd++},true);await settle(20);out.retryVid=f.started.length>st0?'scene':(f.G.scene&&f.G.scene.d&&f.G.scene.d.bg==='dream'?f.G.scene.vid:null);   /* 2026-12-22: 賢者だけが話す夢は会話の場面を作らず、夢の背景のまま台詞を流す */
  out.retryLines=f.ctx.DLG.dream_c245r.lines.map(l=>l.jp);
  out.retryButtons=f.buttons().map(b=>b.textContent);out.retrySaid=f.said.map(x=>x.t).slice(-3);
  f.press(/チャレンジする/);out.retryWait=/1〜2分お待ちください/.test(f.text());await settle(60);
  out.retryFail={text:/水晶は 復活しなかった/.test(f.text()),done:fd,quiet:f.save.crys.quiet,dueAgain:f.C.due(true)};
  /* 8b. 通信がもどった夜: その場で「1〜2分お待ちください」→ ％は戻らない → その場で聞ける */
  f.opt.loadFail=false;f.opt.files=FILES;const snaps=[];
  f.opt.onP=ph=>{const t=f.text(),m=t.match(/(\d+)%/);snaps.push({ph,pct:m?+m[1]:null,wait:/1〜2分お待ちください/.test(t),btn:f.buttons().map(b=>b.textContent).join('|')})};
  let fd2=0;f.C.take(()=>{fd2++},true);await settle(20);f.press(/チャレンジする/);await settle(200);f.opt.onP=null;
  const pc=snaps.map(x=>x.pct);out.retryOk={n:snaps.length,pcts:pc,mono:pc.every((v,i)=>i===0||v>=pc[i-1]),wait:snaps.every(x=>x.wait),btns:[...new Set(snaps.map(x=>x.btn))],
   text:/水晶が目をさました/.test(f.text()),buttons:f.buttons().map(b=>b.textContent),fut:!!f.DB.fut,quiet:f.save.crys.quiet,bag:f.save.crys.bag};
  const p1=f.played.length;f.press(/▶ 水晶をなでる/);await settle(20);out.retryOk.played=f.played.slice(p1);
  f.press(/目をさます/);await settle();out.retryOk.done=fd2;out.retryOk.dueAfter=f.C.due(true);

  /* 9. 大人で日本語の声がまだない: 「ほしい」→ 夢の中で日本語を残す → 裏で作る */
  let q=make({save:{crys:{age:'y'}},trip:{day:3,days:[{d:3}]}});await settle();q.C.take(()=>{},false);await settle();q.G.evCont();await settle();q.press(/^ほしい$/);await settle();
  out.noja={paper:q.C.JP.every(t=>q.text().includes(t)),bg:q.ctx.CTX&&q.ctx.CTX.bg};
  q.press(/声を のこす/);await settle();q.press(/■ おわり/);await settle(40);out.noja.btn=/これで決まり/.test(q.text());const qn0=q.started.length;q.press(/これで決まり/);await settle(20);out.noja.en=q.started.slice(qn0);out.noja.enCrys=!!q.ctx.DLG.win_decl_crys;await settle(80);
  out.noja.got=q.save.crys.got;out.noja.import=q.imported.length;out.noja.fut=!!(q.DB.fut&&q.DB.fut.buf);
  let qm=make({noMic:true,save:{crys:{age:'y'}},trip:{day:3,days:[{d:3}]}});await settle();qm.C.take(()=>{},false);await settle();qm.G.evCont();await settle();qm.press(/^ほしい$/);await settle(20);
  out.noja.noMic={text:/声を あずけられる夜に、また会おう/.test(qm.text()),got:qm.save.crys.got,import:qm.imported.length};

  /* 10. 作っている途中でアプリを閉じた → 次に開いたら続きから作る。3回続けて止まったら「作れなかった」 */
  let r=make({db:{ja:JA},save:{crys:{age:'y',jd:1,got:1,gt:1,mk:1}},trip:{day:3,days:[{d:3}]}});await settle(80);
  out.resume={ph:r.C.state().st.ph,fut:!!(r.DB.fut&&r.DB.fut.buf),mk:r.save.crys.mk,import:r.imported.length,pocket:!!r.pocketBtn()};
  let r3=make({db:{ja:JA},save:{crys:{age:'y',jd:1,got:1,gt:1,mk:3}},trip:{day:3,days:[{d:3}]}});await settle(80);
  out.resume3={ph:r3.C.state().st.ph,why:r3.C.state().st.why,mk:r3.save.crys.mk,import:r3.imported.length};
  await bagTime(r3);out.resume3.silent=/何も言わないね/.test(r3.ovText());

  /* 11. 作っている途中で「水晶を消す」→ あとから届いた声は残さない */
  const o11={db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]},files:FILES};let x=make(o11);await settle();
  let cut=0;o11.onP=()=>{if(!cut){cut=1;x.C.clearAll()}};
  x.C.take(()=>{},false);await settle();x.G.evCont();await settle();x.press(/^ほしい$/);await settle(200);o11.onP=null;
  out.cancel={fut:!!x.DB.fut,ja:!!x.DB.ja,ph:x.C.state().st.ph,got:x.save.crys.got,pocket:!!x.pocketBtn()};

  /* 11b. 3分たっても できていなければ光らせない → できてから光る */
  let lt=make({db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]}});await settle();let go=null;
  lt.C._imp(u=>{lt.imported.push(u);return new Promise(ok=>{go=ok})});
  lt.C.take(()=>{},false);await settle();lt.G.evCont();await settle();lt.press(/^ほしい$/);await settle(20);
  await bagTime(lt);lt.C._tick();lt.C._tick();await settle();out.late={before:!!lt.ov(),ph:lt.C.state().st.ph,bag:lt.save.crys.bag};
  go(lt.ctx.__FAKE);await settle(80);lt.C._tick();await settle();lt.C._tick();await settle();
  out.late.after=/ポケットが光ってる/.test(lt.ovText());out.late.ph2=lt.C.state().st.ph;
  /* 14b. 作り方の改善: ① 手本を音の高さそのまま1.3倍ゆっくり ② 文の区切りに間＋最大1.25倍で毎分150語へ(KING 実機 2026-12-16) */
  let pz=make({speech:true,db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]}});await settle();
  pz.C.take(()=>{},false);await settle();pz.G.evCont();await settle();pz.press(/^ほしい$/);await settle(80);
  const MVc=pz.ctx.MVCORE,pcmOut=MVc.concat(pz.lastCh),fut=pz.DB.fut||{};
  out.pz={fut:!!fut.buf,gen:fut.gen,pace:fut.pace,pre:fut.pre,ms:fut.ms,chunks:pz.lastCh.length,clone:pz.cloned[0]||{},
   wpm:Math.round(MVc.speechWpm(pcmOut,24000,36)*10)/10,sec:Math.round(pcmOut.length/24000*100)/100,words:pz.gen[0].split(/\s+/).length,imports:pz.imported.length,ph:pz.C.state().st.ph};
  await bagTime(pz);pz.press(/とり出す/);await settle();pz.press(/▶ 水晶をなでる/);await settle(20);
  out.pz.rates=pz.rates.slice();out.pz.played=pz.played.slice(-1);
  out.pz.fit={newClip:pz.C.cmpApi.fitRate({gen:'pocket',ms:5000,pace:1}),oldClip:pz.C.cmpApi.fitRate({gen:'pocket',ms:5000}),slow:pz.C.cmpApi.fitRate({gen:'pocket',ms:20000})};
  /* 14c. core.js が読みこめないときだけ、これまでどおり(①②なし)で作る */
  let nc=make({noCore:true,speech:true,db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]}});await settle();
  nc.C.take(()=>{},false);await settle();nc.G.evCont();await settle();nc.press(/^ほしい$/);await settle(120);
  const nf=nc.DB.fut||{};out.nc={fut:!!nf.buf,pace:nf.pace,pre:nf.pre,ms:nf.ms,cloneSr:(nc.cloned[0]||{}).sr,cloneLen:(nc.cloned[0]||{}).len,ph:nc.C.state().st.ph};
  /* 15. 点検モード: 「日本語の宣言を のこす」→ 日本語 →「これで決まり ▶」→ 地図(2026-12-21夜: 英語の宣言はもう言わない。英語は旅立ちの誓いの声) */
  let e1=make({save:{crys:{}},trip:{day:1,days:[]}});await settle();
  const sec1=e1.C.chkSec((t,cl,x2)=>e1.ctx.el(t,cl,x2),(t,fn)=>{const b=e1.ctx.el('button','',t);b.addEventListener('click',fn);return b},()=>{},()=>{});
  all2(sec1).find(nn=>nn.tag==='button'&&/日本語の宣言を のこす/.test(nn.textContent)).click();await settle();
  e1.press(/^はい$/);await settle();e1.press(/声を のこす/);await settle();e1.press(/■ おわり/);await settle(40);
  const w0=JSON.stringify(e1.save.win),en0=e1.started.length;e1.press(/これで決まり/);await settle(40);
  out.e1={started:e1.started.slice(en0),crysScene:!!e1.ctx.DLG.win_decl_crys,ja:!!(e1.DB.ja&&e1.DB.ja.buf),jd:e1.save.crys.jd};
  await settle(20);
  out.e1.after={view:e1.G.view,winRun:e1.ctx.WINRUN||0,winSame:JSON.stringify(e1.save.win)===w0,ended:e1.ctx.ENDED||0,ja:!!(e1.DB.ja&&e1.DB.ja.buf),evCont:e1.G.evCont};
  /* 16. 本編: 3日目の夢 → ほしい → 16さい以上 → 日本語 → これで決まり → 賢者 → 目がさめる → 約3分後にポケット → なでる(2026-12-21夜: 英語の宣言はもう言わない) */
  let e2=make({save:{crys:{}},trip:{day:3,days:[{d:3}]}});await settle();let e2d=0;
  e2.C.take(()=>{e2d++;e2.ctx.showMap()},false);await settle();e2.G.evCont();await settle();e2.press(/^ほしい$/);await settle();
  out.e2={age:/16さい以上？/.test(e2.text())};e2.press(/^はい$/);await settle();out.e2.paper=e2.C.JP.every(t=>e2.text().includes(t));
  e2.press(/声を のこす/);await settle();e2.press(/■ おわり/);await settle(40);const e2n0=e2.started.length;e2.press(/これで決まり/);await settle(40);
  out.e2.started=e2.started.slice(e2n0);out.e2.crysScene=!!e2.ctx.DLG.win_decl_crys;
  await settle(80);
  out.e2.bye=e2d===1;out.e2.got=e2.save.crys.got;out.e2.import=e2.imported.length;out.e2.fut=!!(e2.DB.fut&&e2.DB.fut.buf);out.e2.ja=!!(e2.DB.ja&&e2.DB.ja.buf);out.e2.winRun=e2.ctx.WINRUN||0;
  await bagTime(e2);out.e2.bag=/ポケットが光ってる/.test(e2.ovText());e2.press(/とり出す/);await settle();const p2=e2.played.length;e2.press(/▶ 水晶をなでる/);await settle(20);out.e2.played=e2.played.slice(p2);
  /* 12. マイクが使えない・こえを ださない モード */
  let m=make({micDeny:true});await settle();let n3=0;m.C.jpScene(()=>{n3++});await settle();m.press(/^はい$/);await settle();m.press(/声を のこす/);await settle(20);
  out.micDeny={msg:/マイクが使えない/.test(m.text()),ja:!!m.DB.ja};m.press(/つぎへ/);await settle();out.micDeny.next=n3;

  /* 13. Android の Chrome: webm で録る・裏で作るあいだ画面を消さない・録音を消されないようにたのむ */
  let a=make({android:true});await settle();a.C.jpScene(()=>{});await settle();a.press(/^はい$/);await settle();a.press(/声を のこす/);await settle();a.press(/■ おわり/);await settle(40);a.press(/これで決まり/);await settle(40);
  out.and={recTy:a.recTy.slice(),persist:a.persist.length,ja:!!(a.DB.ja&&a.DB.ja.buf)};
  a.trip.day=3;a.trip.days=[{d:3}];a.C.take(()=>{},false);await settle();a.G.evCont();await settle();a.press(/^ほしい$/);out.and.wakeDuring=a.wake.slice();await settle(80);
  out.and.wakeAfter=a.wake.slice();out.and.fut=!!(a.DB.fut&&a.DB.fut.buf);out.and.ph=a.C.state().st.ph;
  out.iosRecTy=h.recTy.slice();out.interval=h.ivs.length;
  out.netAll=[h,n,k,f,q,qm,r,r3,x,m,a,e1,e2,pz,nc].reduce((t,y)=>t.concat(y.net),[]);

  /* 14. 点検の欄 */
  let c=make({db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:1,days:[]}});await settle();
  const sec=c.C.chkSec((t,cl,x2)=>c.ctx.el(t,cl,x2),(t,fn)=>{const b=c.ctx.el('button','',t);b.addEventListener('click',fn);return b},()=>{},()=>{});
  out.chkButtons=all2(sec).filter(nn=>nn.tag==='button').map(nn=>nn.textContent);
  c.save.crys.got=1;c.save.crys.no=1;const b3=all2(sec).find(nn=>nn.tag==='button'&&/3日目の夢/.test(nn.textContent));b3.click();await settle();
  out.chkDream={vid:c.started.slice(-1)[0],got:c.save.crys.got,no:c.save.crys.no};
  c.G.evCont();await settle();c.press(/^ほしい$/);await settle(60);c.ctx.showMap();
  const b4=all2(sec).find(nn=>nn.tag==='button'&&/ポケットが光るまで待たない/.test(nn.textContent));b4.click();c.C._tick();await settle();c.C._tick();await settle();
  out.chkBag=/ポケットが光ってる/.test(c.ovText());
  const b5=all2(sec).find(nn=>nn.tag==='button'&&/作れなかったあとの夢へ/.test(nn.textContent));b5.click();await settle();out.chkRetry=(c.G.scene&&c.G.scene.vid)||c.started.slice(-1)[0];

  /* 10. 水晶がなかなか聞けない(2026-12-16 KING 実機「カバンの中で光をためている」のまま、ポケットに聞くボタンがない) */
  {
   const FUT={buf:new ArrayBuffer(9),type:'audio/wav',ms:12000,gen:'pocket',pace:1};const N={};
   /* (1) できあがっているのに、まだ地図で知らせていない(3分前・地図に寄っていない) → ポケットで聞ける */
   let a=make({db:{ja:JA,fut:FUT},save:{crys:{age:'y',jd:1,got:1,gt:9e12}},trip:{day:3,days:[{d:3}]}});await settle();
   a.pocketBtn().click();await settle();
   N.ready={text:a.ovText(),buttons:a.buttons().map(b=>b.textContent),bag:a.save.crys.bag};
   const p0=a.played.length;a.press(/水晶をきく/);await settle(20);N.ready.played=a.played.slice(p0);
   a.press(/^水晶をしまう$/);await settle();a.G.view='map';a.jump(400000);a.C._tick();a.C._tick();a.C._tick();await settle();N.ready.noBagAfter=!a.ov();
   /* (2) 作っている途中: ％と残り時間・「とじる」「水晶を消す」だけ(聞くボタンはまだ) */
   const ho={db:{ja:JA},save:{crys:{age:'y',jd:1,got:1,gt:9e12}},trip:{day:3,days:[{d:3}]},hang:true};
   let w=make(ho);await settle();w.C.make();await settle(20);
   w.pocketBtn().click();await settle();
   N.work={text:w.ovText(),buttons:w.buttons().map(b=>b.textContent),ph:w.C.state().st.ph,pct:w.C.state().st.pct};
   /* (3) 止まったまま: 画面が消えている時間は数えない → 見えているあいだ3分なにも来なければ「作れなかった」 */
   w.ctx.document.visibilityState='hidden';for(let i=0;i<40;i++){w.jump(10000);w.C._watch()}N.hiddenPh=w.C.state().st.ph;
   w.ctx.document.visibilityState='visible';let n=0;while(w.C.state().st.ph!=='fail'&&n<60){w.jump(10000);w.C._watch();n++}await settle(20);
   N.stall={ph:w.C.state().st.ph,why:w.C.state().st.why,ticks:n,destroyed:ho.destroyed||0,mk:w.save.crys.mk,text:w.ovText(),buttons:w.buttons().map(b=>b.textContent),quiet:w.save.crys.quiet,bag:w.save.crys.bag};
   w.press(/^とじる$/);await settle();
   N.stall.due=w.C.due(false);let fin=0;w.C.take(()=>{fin++},false);await settle();N.stall.dream=(w.G.scene&&w.G.scene.vid)||w.started.slice(-1)[0];
   /* (4) 声はあるのに作っていない(止まっていた) → ポケットを開くと作りはじめ、できたらその場で「水晶をきく」に変わる */
   let r=make({db:{ja:JA},save:{crys:{age:'y',jd:1,got:1,gt:9e12}},trip:{day:3,days:[{d:3}]},files:FILES});await settle();
   r.pocketBtn().click();const seen=[];r.opt.onP=()=>{const t=r.ovText();if(/%/.test(t))seen.push((t.match(/(\d+)%/)||[])[1]|0)};await settle(200);
   N.start={imported:r.imported.length,ph:r.C.state().st.ph,text:r.ovText(),buttons:r.buttons().map(b=>b.textContent),seen:seen.length,mono:seen.every((v,i)=>i===0||v>=seen[i-1])};
   /* (5) 開いた直後(端末の中をまだ読んでいる)にポケットを開いても、早まって「何も言わない」にしない */
   out.pocket1216=N;
  }

  /* 9. 手紙の声の水晶玉(2026-12-16 KING。カールの重ね聞きをやめた代わり) */
  {
   const TXT='Dear Grandpa, are you in Japan now? I put a little gift in your bag.';
   const base=()=>({db:{ja:JA,fut:{buf:new ArrayBuffer(9),type:'audio/wav',ms:12000,gen:'pocket',pace:1}},save:{crys:{age:'y',jd:1,got:1,gt:1,bag:1}},trip:{day:4,days:[{d:4}]}});
   const rec=x=>({blob:new x.ctx.Blob([{size:4000}],{type:'audio/webm'}),ms:2400});
   const OUT={};out.L=OUT;
   let L=make(base());await settle();
   OUT.ok=L.C.letterOk();OUT.begin=L.C.letterBegin(TXT,rec(L));OUT.beginAgain=L.C.letterBegin(TXT,rec(L));   /* 作っている最中の2回目は始めない */
   OUT.makingPh=L.save.crys.cl&&L.save.crys.cl.ph;OUT.litWhileMaking=L.C.lit();
   await settle(120);
   OUT.ph=L.save.crys.cl&&L.save.crys.cl.ph;OUT.cv=L.DB.cv?{type:L.DB.cv.type,ms:L.DB.cv.ms,text:L.DB.cv.text,pace:L.DB.cv.pace,pre:L.DB.cv.pre}:null;OUT.cvb=L.DB.cvb?{type:L.DB.cvb.type,ms:L.DB.cvb.ms}:null;
   OUT.gen=L.gen.slice();OUT.refSec=L.cloned[0]?+(L.cloned[0].len/L.cloned[0].sr).toFixed(2):0;OUT.futKept=!!L.DB.fut&&L.DB.fut.ms===12000;
   OUT.lit=L.C.lit();L.ctx.CE={};OUT.litKarl=L.C.lit();L.ctx.CE=null;L.ctx.CARL_RUN={};OUT.litRun=L.C.lit();L.ctx.CARL_RUN=null;
   /* 光りはじめた場面のままでは言わない → 場面が切りかわって地図に落ち着いたら、ルルが言う */
   L.G.view='map';L.G.sid=5;L.C._letterTick();L.C._letterTick();L.C._letterTick();await settle();OUT.noEarly=!L.ov();
   L.G.sid=6;L.G.view='scene';L.C._letterTick();L.C._letterTick();await settle();OUT.noInScene=!L.ov();
   L.G.view='map';L.C._letterTick();await settle();OUT.oneTick=!L.ov();L.C._letterTick();await settle();
   OUT.ev=L.ovText();OUT.evBtns=L.buttons().map(b=>b.textContent);OUT.evSel=all2(L.ov()||{kids:[]}).filter(n=>/copt/.test(n.cls)).map(n=>n.cls);OUT.litInOv=L.C.lit();
   const p0=L.played.length;L.press(/声の水晶玉をきく/);await settle(80);OUT.played=L.played.slice(p0);OUT.menuAgain=L.buttons().map(b=>b.textContent);
   L.press(/水晶玉をしまう/);await settle(40);
   OUT.after={ov:!!L.ov(),cv:L.DB.cv===undefined,cvb:L.DB.cvb===undefined,cl:L.save.crys.cl===undefined,lit:L.C.lit(),futKept:!!L.DB.fut,jaKept:!!L.DB.ja};
   L.C._letterTick();L.C._letterTick();await settle();OUT.afterNoEvent=!L.ov();OUT.net=L.net.slice();
   /* 作れなかった: 何も言わず捨てる(無理に聞かせない) */
   let F=make(Object.assign(base(),{importFail:true}));await settle();OUT.fBegin=F.C.letterBegin(TXT,rec(F));await settle(80);
   F.G.sid=3;F.G.view='map';F.C._letterTick();F.G.sid=4;F.C._letterTick();F.C._letterTick();await settle();
   OUT.fail={cl:F.save.crys.cl===undefined,cv:F.DB.cv===undefined,cvb:F.DB.cvb===undefined,lit:F.C.lit(),ov:!!F.ov(),fut:!!F.DB.fut,again:F.C.letterOk()};
   /* 水晶がない・16さい未満・まだ水晶の声ができていない人は、何も起きない */
   const N1=make({db:{ja:JA},save:{crys:{age:'y',jd:1}},trip:{day:4,days:[{d:4}]}});await settle();
   const N2=make(Object.assign(base(),{save:{crys:{age:'n',jd:1,got:1,bag:1}}}));await settle();
   const b3=base();delete b3.db.fut;const N3=make(b3);await settle();
   const N4=make(Object.assign(base(),{silent:true}));await settle();
   OUT.none={noGot:N1.C.letterBegin(TXT,rec(N1)),kid:N2.C.letterBegin(TXT,rec(N2)),noFut:N3.C.letterBegin(TXT,rec(N3)),emptyRec:L.C.letterBegin(TXT,null),noText:N1.C.letterBegin('',rec(N1)),gen:N1.gen.length+N2.gen.length+N3.gen.length};
   /* 作っている途中で「水晶を消す」: あとから届いた声は残さない */
   let D=make(base());await settle();D.C.letterBegin(TXT,rec(D));D.C.clearAll();await settle(120);
   OUT.clear={cv:D.DB.cv===undefined,cvb:D.DB.cvb===undefined,cl:D.save.crys.cl===undefined,ja:D.DB.ja===undefined,lit:D.C.lit()};
   /* できたあとに「水晶を消す」(ポケット)でも消える */
   let E=make(base());await settle();E.C.letterBegin(TXT,rec(E));await settle(120);const hadE=!!E.DB.cv&&!!E.DB.cvb;E.C.clearAll();await settle(60);
   OUT.clear2={had:hadE,cv:E.DB.cv===undefined,cvb:E.DB.cvb===undefined,cl:E.save.crys.cl===undefined};
   /* 作りかけでアプリを閉じたら、続けず捨てる(次の機会に回す) */
   const R0=base();R0.save.crys.cl={ph:'make',t:1};R0.db.cvb={buf:new ArrayBuffer(9),type:'audio/webm',ms:1};let R=make(R0);await settle(60);
   OUT.resume={cl:R.save.crys.cl===undefined,cvb:R.DB.cvb===undefined};
   /* 通信なし: 手紙の声の部分に fetch などの呼び出しが無い */
   OUT.netCalls=[L,F,D,E,R].reduce((n,x)=>n+x.net.length,0);
  }
 }catch(e){out.err=String(e&&e.stack||e)}
 console.log(JSON.stringify(out));
})();
function all2(x,o){o=o||[];o.push(x);(x.kids||[]).forEach(k=>all2(k,o));return o}
