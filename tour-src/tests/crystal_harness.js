/* 未来の声の水晶(試作)の恒常テストの道具・ブラウザ不要。
   生成ページ(tour/index.html)から CRYS の部分だけを取り出し、node の vm で動かす。画面・マイク・保存(IndexedDB)・声を作る部品は作り物。
   見るもの: 日本語の宣言を残す流れ / 16さい未満は残さない / 3日目の夢 / 部屋で聞く / 消す / 作れなかったときの賢者の声 / 通信に声を出さない / 点検の欄。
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
 const net=[],said=[],mic=[],played=[],cacheDel=[],started=[],imported=[],cloned=[],gen=[],wake=[],persist=[],recTy=[];
 /* ---- 小さな DOM ---- */
 function node(tag,cls,text){const n={tag,cls:cls||'',_t:text==null?'':String(text),kids:[],l:{},disabled:false,style:{},id:'',type:'',
  appendChild(c){this.kids.push(c);return c},insertBefore(c,ref){const i=this.kids.indexOf(ref);if(i<0)this.kids.push(c);else this.kids.splice(i,0,c);return c},
  addEventListener(t,f){(this.l[t]=this.l[t]||[]).push(f)},click(){(this.l.click||[]).slice().forEach(f=>f({}))},
  querySelector(sel){const want=sel.split(' ').pop().replace(/^\./,'');let hit=null;(function w(x){if(hit)return;if(x.tag===want||String(x.cls).split(' ').includes(want))hit=x;x.kids.forEach(w)})(this);return hit},
  get textContent(){return this._t+this.kids.map(k=>k.textContent).join('')},set textContent(v){this._t=String(v);this.kids=[]}};return n}
 const panel=node('div','');
 function all(x,out){out=out||[];out.push(x);x.kids.forEach(k=>all(k,out));return out}
 function buttons(){return all(panel).filter(n=>n.tag==='button')}
 function press(re){const b=buttons().find(n=>re.test(n.textContent));if(!b)throw new Error('no button '+re+' in ['+buttons().map(x=>x.textContent).join('|')+']');b.click();return b}
 const doc={getElementById:()=>null,createElement:t=>node(t),head:node('head')};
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
 function Audio(u){this.src=u;played.push(u);const me=this;this.play=()=>{setImmediate(()=>me.onended&&me.onended());return Promise.resolve()};this.pause=()=>{}}
 function AudioContext(){this.sampleRate=48000}
 AudioContext.prototype.decodeAudioData=function(buf,ok){const n=48000*(opt.refSec||4),x=new Float32Array(n);for(let i=0;i<n;i++)x[i]=Math.sin(i/7)*.3;
  setImmediate(()=>ok({length:n,numberOfChannels:1,sampleRate:48000,getChannelData:()=>x}))};
 AudioContext.prototype.close=function(){};
 /* ---- 声を作る部品(作り物) ---- */
 const FAKE={PocketTTS:function(o){this.o=o;this.sampleRate=24000},chunksToWavBlob:(ch,sr)=>new Blob([{size:ch.reduce((s,c)=>s+c.length*2,44)}],{type:'audio/wav'})};
 FAKE.PocketTTS.prototype.load=function(p){
  if(opt.files){/* 本物と同じく1ファイルずつ: 1つ終わるたびに次のファイルの合計が増える */
   return new Promise((ok,ng)=>{const F=opt.files.slice();(function nx(){const f=F.shift();if(!f){ok();return}let i=0;(function st(){i++;p({type:'progress',label:f[0],loaded:Math.min(f[1],Math.round(f[1]*i/4)),total:f[1]});opt.onP&&opt.onP('load');
     if(i<4)setImmediate(st);else setImmediate(nx)})()})()})}
  [['flow',50,100],['flow',100,100],['enc',21,21]].forEach(x=>p({type:'progress',label:x[0],loaded:x[1],total:x[2]}));return opt.loadFail?Promise.reject(new Error('Failed to fetch flow: 403')):Promise.resolve()};
 FAKE.PocketTTS.prototype.cloneVoice=function(pcm,o){cloned.push({len:pcm.length,sr:o.inputSampleRate,isF32:pcm instanceof Float32Array});return Promise.resolve('clone:1')};
 FAKE.PocketTTS.prototype.generate=function(t,o){gen.push(t);if(opt.files){for(let i=0;i<5;i++){o.onChunk(new Float32Array(24000*13/5));opt.onP&&opt.onP('make')}}else o.onChunk(new Float32Array(24000*13));return Promise.resolve({rtfx:1.4,genTime:9.3,audioDuration:13.2})};
 FAKE.PocketTTS.prototype.destroy=function(){};
 /* ---- ゲームの外側 ---- */
 const G={sid:0,timers:[],view:'map',scene:null,phase:'',evCont:null};
 const save=opt.save||{};const trip=opt.trip||{day:1,days:[]};
 const ctx={console,setTimeout:(f,ms)=>{const t=setTimeout(f,(+ms||0)>=20000?1e7:Math.min(+ms||0,5));if((+ms||0)>=20000)t.unref();return t},clearTimeout,setInterval:()=>0,clearInterval:()=>{},
  document:doc,indexedDB,MediaRecorder,navigator,Blob,URL:URL0,Audio,AudioContext,Float32Array,ArrayBuffer,Promise,Math,JSON,Object,Array,String,Error,
  location:{href:'https://example.invalid/kanpe/tour/'},
  Date:(function(){let T=1.7e12;const D=function(){return new Date(T)};D.now=()=>(T+=1600);return D})(),
  caches:{delete(n){cacheDel.push(n);return Promise.resolve(true)}},
  fetch:(...x)=>{net.push(['fetch',String(x[0])]);return new Promise(()=>{})},XMLHttpRequest:function(){net.push(['xhr'])},WebSocket:function(u){net.push(['ws',u])},
  G,save,storeSave(){},PREF:{voice:100,silent:!!opt.silent},panel,
  el:(t,c,x)=>node(t,c,x),clearPanel(){panel.textContent=''},setMsgInstant(t,w){ctx.MSG=[w,t]},later:(ms,fn)=>{const s=G.sid;setTimeout(()=>{if(G.sid===s)fn()},1)},
  clearTimers(){},stopSay(){},Snd:{go(){}},resetOUT(){},applyCtx(c){ctx.CTX=c},$m:()=>({hidden:false}),
  say(t,r,p,cb,who){said.push({t,who});setImmediate(()=>cb&&cb())},
  startVid(pl,vid,from){started.push(vid);G.view='scene';G.scene={id:pl.id,vid}},DLG:{},dreamIn229:go=>go(),
  TRIP:{state:()=>trip},showMap(){G.view='map';G.scene=null},ROOMSC:{bg:'hroom'},
  DREC:{readDay:cb=>setImmediate(()=>cb(opt.en?[{buf:new ArrayBuffer(9),type:'audio/mp4',ms:2000},{buf:new ArrayBuffer(9),type:'audio/mp4',ms:2000},null,null,null,null,null,null,null]:[null,null,null,null,null,null,null,null,null])),
   playClip:(c,cb)=>{played.push('decl');setImmediate(cb)},stop(){}},
  speaker:null,cam:0,spX:0,spSay:false,luTalk:false};
 ctx.window=ctx;vm.createContext(ctx);
 vm.runInContext(SRC,ctx,{filename:'crystal'});
 const C=ctx.CRYS;C._imp(u=>{imported.push(u);return opt.importFail?Promise.reject(new Error('import failed')):Promise.resolve(FAKE)});
 return {C,ctx,G,save,trip,DB,panel,press,buttons,net,said,mic,played,cacheDel,started,imported,cloned,gen,wake,persist,recTy,msg:()=>ctx.MSG,text:()=>panel.textContent};
}

(async()=>{
 const out={};
 try{
  /* 1. オープニング: はい → 5文 → 残す → 次は英語 */
  let h=make();await settle();
  out.jpDue0=h.C.jpDue();
  let nexted=0;h.C.jpScene(()=>{nexted++});await settle();
  out.ageAsk=/16さい以上？/.test(h.text());
  h.press(/^はい$/);await settle();
  out.paperJP=h.C.JP.every(t=>h.text().includes(t));out.paperN=h.C.JP.length;
  out.noBadWords=!/録音|テスト|測定/.test(h.text()+h.msg()[1]);
  h.press(/声を のこす/);await settle();
  out.recShows=/■ おわり/.test(h.text());
  h.press(/■ おわり/);await settle(40);
  out.canListen=/▶ きく/.test(h.text());
  h.press(/つぎは英語/);await settle(40);
  out.jaSaved=!!(h.DB.ja&&h.DB.ja.buf);out.next1=nexted;out.jd=h.save.crys.jd;out.age=h.save.crys.age;out.jpDueAfter=h.C.jpDue();
  out.micCalls=h.mic.length;
  /* 2. 3日目より前は水晶の夢にならない */
  h.trip.day=2;h.trip.days=[{d:1},{d:2}];out.due2=h.C.due(false)||h.C.due(true);
  h.trip.day=3;h.trip.days=[{d:1},{d:2},{d:3}];out.due3night=h.C.due(false);out.due3room=h.C.due(true);
  /* 3. 3日目の夢 → 部屋で聞く */
  let fin=0;out.take=h.C.take(()=>{fin++},false);await settle();
  out.dreamVid=h.started.slice(-1)[0];
  const L=h.ctx.DLG.dream_c245.lines;out.dreamOwn=L.some(l=>/Your voice from the first day/.test(l.n||''));out.dreamGift=L.some(l=>/Crystal of Your Future Voice/.test(l.n||''));
  out.sayLines=L.filter(l=>l.y).map(l=>l.y);
  out.makeStartedInDream=h.imported.length;out.importUrl=h.imported[0];
  h.G.evCont();await settle(80);
  out.roomBg=h.ctx.CTX&&h.ctx.CTX.bg;out.luluSays=h.msg()[0]==='Lulu';
  out.luluDelete=/声はこのスマホの中だけだよ。消したくなったら消せるよ。/.test(h.msg()[1]);
  out.futSaved=!!(h.DB.fut&&h.DB.fut.buf);out.futGen=h.DB.fut&&h.DB.fut.gen;out.futMs=h.DB.fut&&h.DB.fut.ms;
  out.cloned=h.cloned;out.genText=h.gen[0];
  out.aiLabel=/この声はAIで作りました/.test(h.text());out.credit=/CC BY 4\.0/.test(h.text());
  const p0=h.played.length;h.press(/▶ 未来の声/);await settle();out.playedFuture=h.played.slice(p0);
  out.gotFlag=h.save.crys.got;out.takeAgain=h.C.take(()=>{},false);
  h.press(/おわる/);await settle();out.finished=fin;
  /* 4. 消す */
  h.C.room(()=>{});await settle();
  h.press(/声を けす/);await settle();out.confirm=/けす？/.test(h.text());
  h.press(/^けす$/);await settle(40);
  out.afterDel={ja:h.DB.ja===undefined,fut:h.DB.fut===undefined,cache:h.cacheDel.slice(),got:h.save.crys.got,jd:h.save.crys.jd};
  out.relearn=/日本語の声を のこす/.test(h.text());
  out.net1=h.net.slice();

  /* 5. 16さい未満: 声を残さない・水晶の中身は賢者の声 */
  let k=make();await settle();let n2=0;k.C.jpScene(()=>{n2++});await settle();k.press(/^いいえ$/);await settle(20);
  out.u16={next:n2,mic:k.mic.length,ja:!!k.DB.ja,age:k.save.crys.age};
  k.trip.day=3;k.trip.days=[{d:3}];k.C.take(()=>{},false);await settle();
  out.u16dream=k.ctx.DLG.dream_c245.lines.some(l=>/my voice is inside/.test(l.n||''));out.u16import=k.imported.length;
  k.G.evCont();await settle(20);out.u16text=/賢者の声/.test(k.text());out.u16ai=/AIで作りました/.test(k.text());
  k.press(/▶ 未来の声/);await settle(30);out.u16said=k.said.filter(s=>s.who==='sage').map(s=>s.t);
  out.u16noRecButton=!/日本語の声を のこす/.test(k.text());

  /* 6. 作れなかった(通信なし): 賢者の声で聞ける・もう一度作れる */
  let f=make({loadFail:true,db:{ja:{buf:new ArrayBuffer(9),type:'audio/mp4',ms:9000}},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]}});await settle(20);
  f.C.take(()=>{},false);await settle();f.G.evCont();await settle(60);
  out.fail={ph:f.C.state().st.ph,why:f.C.state().st.why,text:/目をさまさなかった/.test(f.text()),retry:/もういちど 作る/.test(f.text()),fut:!!f.DB.fut};
  out.fail.buttons=f.buttons().map(b=>b.textContent);out.fail.reason=/水晶の声を作れませんでした。声のしくみを読みこめませんでした。通信/.test(f.text());out.failSage=f.said.filter(s=>s.who==='sage').length;
  f.press(/もういちど 作る/);await settle(60);out.fail.retried=f.imported.length;

  /* 10. 読みこみ中: ％は戻らない・ボタンの並びは固定・▶ 未来の声は押せない(賢者の声で終わらない) */
  const o10={db:{ja:{buf:new ArrayBuffer(9),type:'audio/mp4',ms:9000}},save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]},en:1,
   files:[['mimi_encoder',20e6],['text_conditioner',5e6],['flow_lm_main',80e6],['flow_lm_flow',20e6],['mimi_decoder',21e6]]};
  const snaps=[];let g=make(o10);
  o10.onP=ph=>{const t=g.text(),m=t.match(/(\d+)%/);const fb=g.buttons().find(b=>/未来の声/.test(b.textContent));
   snaps.push({ph,pct:m?+m[1]:null,btn:g.buttons().map(b=>b.textContent).join('|'),dis:fb?fb.disabled:null,load:/声のしくみを読みこんでいます/.test(t),mk:/きみの声を作っています/.test(t),wait:/この画面のまま待ってね/.test(t)})};
  await settle();g.C.take(()=>{},false);g.G.evCont();await settle(200);
  const sn=snaps.filter(x=>x.btn);out.load10pre=snaps.length-sn.length;snaps.length=0;sn.forEach(x=>snaps.push(x));
  out.load10={n:snaps.length,pcts:snaps.map(x=>x.pct),btns:[...new Set(snaps.filter(x=>x.btn).map(x=>x.btn))],dis:snaps.every(x=>x.dis!==false),
   loadText:snaps.filter(x=>x.ph==='load').every(x=>x.load&&x.wait),makeText:snaps.filter(x=>x.ph==='make').every(x=>x.mk),
   sage:g.said.filter(s=>s.who==='sage').length,ph:g.C.state().st.ph,fut:!!g.DB.fut,after:g.buttons().map(b=>b.textContent)};
  o10.onP=null;
  /* 11. 大人で日本語の声がない: 理由と「日本語の声を のこす」(賢者の声に切りかえない) */
  let q=make({save:{crys:{age:'y',jd:1}},trip:{day:3,days:[{d:3}]}});await settle();q.C.take(()=>{},false);await settle();
  out.noja={line:q.ctx.DLG.dream_c245.lines.some(l=>/Leave your Japanese voice/.test(l.n||''))};q.G.evCont();await settle(40);
  out.noja.text=/日本語の声が のこっていないため/.test(q.text());out.noja.buttons=q.buttons().map(b=>b.textContent);out.noja.import=q.imported.length;

  /* 7. マイクが使えない・こえを ださない モード */
  let m=make({micDeny:true});await settle();let n3=0;m.C.jpScene(()=>{n3++});await settle();m.press(/^はい$/);await settle();m.press(/声を のこす/);await settle(20);
  out.micDeny={msg:/マイクが使えない/.test(m.text()),ja:!!m.DB.ja};m.press(/つぎへ/);await settle();out.micDeny.next=n3;
  let s=make({silent:true});await settle();out.silentDue=s.C.jpDue();

  /* 9. Android の Chrome: webm で録る・声を作るあいだ画面を消さない・録音を消されないようにたのむ */
  let a=make({android:true});await settle();a.C.jpScene(()=>{});await settle();a.press(/^はい$/);await settle();a.press(/声を のこす/);await settle();a.press(/■ おわり/);await settle(40);a.press(/つぎは英語/);await settle(40);
  out.and={recTy:a.recTy.slice(),persist:a.persist.length,ja:!!(a.DB.ja&&a.DB.ja.buf)};
  a.trip.day=3;a.trip.days=[{d:3}];a.C.take(()=>{},false);await settle();out.and.wakeDuring=a.wake.slice();a.G.evCont();await settle(80);
  out.and.wakeAfter=a.wake.slice();out.and.fut=!!(a.DB.fut&&a.DB.fut.buf);out.and.ph=a.C.state().st.ph;
  out.iosRecTy=h.recTy.slice();
  /* 8. 点検の欄 */
  let c=make();await settle();const sec=c.C.chkSec((t,cl,x)=>c.ctx.el(t,cl,x),(t,fn)=>{const b=c.ctx.el('button','',t);b.addEventListener('click',fn);return b},()=>{},()=>{});
  out.chkButtons=all2(sec).filter(n=>n.tag==='button').map(n=>n.textContent);
  c.save.crys={got:1};const b3=all2(sec).find(n=>n.tag==='button'&&/3日目の夢/.test(n.textContent));b3.click();await settle();
  out.chkDream=c.started.slice(-1)[0];
 }catch(e){out.err=String(e&&e.stack||e)}
 console.log(JSON.stringify(out));
})();
function all2(x,o){o=o||[];o.push(x);(x.kids||[]).forEach(k=>all2(k,o));return o}
