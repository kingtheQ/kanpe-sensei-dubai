/* test_pause1226.py の道具: 生成ページの「自分の番」(analyze・clarCheck・renderEval・setupAction)を、ページの文字のまま取り出して node で動かす。
   時計・画面・音声認識は作り物。音声認識は「何秒に、どの語を言ったか」を渡すと、開いている間に言った語だけを拾う(つなぎ直しの間の語は落とす)。実機のマイクの代わりにはならない。
   機種(eng):
     seg   … いまの Android / パソコンの Chrome(continuous): 途中経過は確定でない結果、一息ごとに確定、聞き取りは続く
     multi … 古い Android の Chrome(continuous): 途中経過も「確定」で、ここまで全部の形で重ねて届く。1.5秒静かだと切れる
     mseg  … 古い Android で、一息ごとに次のかたまりへ移る形(確定が重なるのは、かたまりの中だけ)
     cut   … continuous がきかない端末: 一息(0.7秒)で確定して切れる
     loop  … 開くたびに同じ文をすぐ返して切れる(雑音・こわれた端末の代わり)
   使い方: node pause1226_harness.js <index.html> <筋書きのJSON> → 標準出力に JSON */
const fs=require('fs');
const src=fs.readFileSync(process.argv[2],'utf8'),cases=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
function cut(a,b,from){const i=src.indexOf(a,from||0);if(i<0)throw new Error('no '+a);const j=src.indexOf(b,i+a.length);if(j<0)throw new Error('no '+b);return src.slice(i,j)}
const ordl=/^ ?var ORD=\{[^]*?\};/m.exec(src.slice(0));
const code=[
 cut("var ONES=['zero'","/* ---------- 発音チェック: ブラウザ標準の音声認識"),
 cut('function missKey(s)','/* ---- タスク134: 四角いマイクボタン'),
 cut('function micPrep(act)','/* ---------- 羽田空港 発音教室'),
 cut('function lev(a,b)','/* 合宿で言えた'),
 cut('var CLAR_STOP=',"/* タスク141: 画面は「Sorry, cross?」で")
].join('\n');
function run(cs){
 let now=0,seq=0,q=[];
 const st=(f,ms)=>{const id=++seq;q.push({id,t:now+(ms||0),f});return id},ct=id=>{q=q.filter(x=>x.id!==id)};
 const si=(f,ms)=>{const id=++seq;const go=()=>{q.push({id,t:now+ms,f:()=>{go();f()}})};go();return id};
 const log=[],heard=[];let marks=0,starts=0,open=0,maxOpen=0,duck=0,duckFlips=0,recs=[];
 class El{constructor(c,t){this.className=c||'';this._t=t||'';this.kids=[];this.parentNode=null;this.isConnected=true;this.style={};const s=this;
   this.classList={add(...a){a.forEach(x=>{if(!s.has(x))s.className=(s.className+' '+x).trim();if(x==='bad'||x==='ev')marks++})},remove(...a){a.forEach(x=>{s.className=s.className.split(/\s+/).filter(y=>y&&y!==x).join(' ')})},contains:x=>s.has(x),toggle(x,v){v?this.add(x):this.remove(x)}}}
  has(x){return this.className.split(/\s+/).includes(x)}
  get textContent(){return this._t+this.kids.map(k=>k.textContent).join('')}set textContent(v){this._t=String(v);this.kids=[];if(this.isHeard)heard.push([now,String(v)])}
  appendChild(k){this.kids.push(k);if(k&&typeof k==='object')k.parentNode=this;return k}
  addEventListener(e,f){(this['on_'+e]=this['on_'+e]||[]).push(f)}click(){(this.on_click||[]).forEach(f=>f())}
  cloneNode(){return new El()}replaceChild(){}}
 const words=cs.say||[];   // [[語, 始まりms, 終わりms], ...]
 function SR(){if(cs.throwOn&&starts+1===cs.throwOn){starts++;throw new Error('x')}this.id=++starts;recs.push(this)}
 SR.prototype.start=function(){const me=this,E=cs.eng;me.on=1;open++;maxOpen=Math.max(maxOpen,open);me.t0=now;const t1=now+250;log.push([now,'start',me.id]);
  if(E==='loop'){st(()=>{if(!me.on)return;me.onresult({results:[Object.assign([{transcript:cs.loop,confidence:.9}],{isFinal:true})]});me.fin()},60);return}
  const errAt=cs.err&&cs.err[me.id];
  if(errAt){st(()=>{if(me.on){me.onerror&&me.onerror({error:errAt});me.fin()}},60);return}
  st(()=>{if(me.on&&me.onaudiostart)me.onaudiostart({})},250);
  const ML=E==='multi'||E==='mseg',cont=me.continuous&&E!=='cut',res=[];let utt=[],lastEnd=null,sp=0;
  const emit=()=>{if(me.on&&me.onresult)me.onresult({resultIndex:Math.max(0,res.length-1),results:res.map(r=>Object.assign([{transcript:r.t,confidence:r.f?.9:0}],{isFinal:r.f}))})};
  const gap=E==='multi'?1500:E==='cut'?700:800;
  me.flush=()=>{if(!utt.length)return;const t=utt.join(' ');if(ML&&cont){res.push({t,f:true})}else{if(res.length&&!res[res.length-1].f)res.pop();res.push({t,f:true})}utt=[];emit()};
  words.forEach(([w,a,b])=>{if(b<=now)return;if(a<t1)return;
   st(()=>{if(me.on&&!sp){sp=1;me.onspeechstart&&me.onspeechstart({})}},Math.max(0,a+150-now));
   st(()=>{if(!me.on||me.stopd)return;utt.push(w);lastEnd=b;const t=utt.join(' ');
    if(ML&&cont)res.push({t,f:true});else{if(res.length&&!res[res.length-1].f)res.pop();res.push({t,f:false})}emit();
    st(()=>{if(!me.on||me.stopd||lastEnd!==b)return;me.flush();if(!(cont&&(E==='seg'||E==='mseg')))me.fin()},gap)},b+200-now)});
  st(()=>{if(me.on&&!sp){me.onerror&&me.onerror({error:'no-speech'});me.fin()}},8000)};
 SR.prototype.fin=function(){const me=this;if(!me.on)return;st(()=>{if(!me.on)return;me.on=0;open--;log.push([now,'end',me.id]);me.onend&&me.onend({})},20)};
 SR.prototype.stop=function(){const me=this;if(!me.on||me.stopd)return;me.stopd=1;st(()=>{if(me.on)me.flush();me.fin()},cs.stopLag||150)};
 SR.prototype.abort=function(){if(!this.on)return;this.on=0;open--;log.push([now,'abort',this.id])};
 const done=[];const T={cue:cs.cue};
 const G={sid:1,view:'scene',phase:'cue',ti:0,tries:0,clar:null,timers:[],scene:{vid:'v',d:cs.camp?{camp78:1}:{},turns:[T]}};
 const env={G,PREF:{silent:false,mode:0},window:cs.old?{__GAP213OLD:1}:{},document:{createTextNode:t=>({textContent:t}),createElement:()=>new El()},
  SR,setTimeout:st,clearTimeout:ct,setInterval:si,clearInterval:ct,Date:{now:()=>now},localStorage:{},
  MICFAB:{bind(){}},Snd:{duck(v){if(v!==duck){duck=v;duckFlips++}}},el:(t,c,x)=>new El(c,x),later:(ms,f)=>{const s=G.sid;return st(()=>{if(G.sid===s)f()},ms)},
  stopSay(){},setupChips(){done.push([now,'chips'])},plogAdd(r){done.push([now,'plog',r.hd,r.ok,r.n])},f2:()=>false,hideNum:()=>true,gap213:(k,d)=>k==='live'?600:d,
  gsRecOn(){},onPass(){G.phase='pass';done.push([now,'pass'])},onFail(){G.phase='retry';done.push([now,'fail'])},onNoResult(){done.push([now,'nores'])},onClarify(h,t){done.push([now,'clar',h,t])},ORD:{1:'first',2:'second',3:'third'}};
 const mk=new Function(...Object.keys(env),code+'\nreturn setupAction');
 const setup=mk(...Object.values(env));
 const card=new El('cue'),toks=cs.cue.split(' ').map(t=>({txt:t,s:false})),spans=toks.map(t=>card.appendChild(new El('w',t.txt))),act=new El('btn'),stat=new El('stat');new El('row').appendChild(act);
 const ap=card.appendChild.bind(card);card.appendChild=k=>{if(k.has&&k.has('heard'))k.isHeard=1;return ap(k)};
 setup(act,stat,toks,spans,T);
 let dead=0;st(()=>{G.kick()},cs.kick||0);
 if(cs.tap)st(()=>act.click(),cs.tap);
 if(cs.leave)st(()=>{G.sid++;G.view='map'},cs.leave);
 if(cs.mute)st(()=>G.mute(),cs.mute);
 const vis=[];const end=cs.until||60000;let firstDone=null,marksBefore=0,liveDrop=0;
 while(q.length){q.sort((a,b)=>a.t-b.t||a.id-b.id);if(q[0].t>end)break;const x=q.shift();now=x.t;x.f();
  if(!done.length){marksBefore=marks;if(act.has('down'))dead=1;else if(dead)liveDrop=1}
  if(done.some(d=>/pass|fail|nores|clar|chips/.test(d[1]))){if(!firstDone){firstDone=now}if(now-firstDone>9000)break}}
 return {name:cs.name,done,marksBefore,liveDrop,starts,open,maxOpen,duckFlips,duck,cont:recs.map(r=>!!r.continuous),heard:heard.filter(h=>h[1]),log,down:act.has('down')}}
console.log(JSON.stringify(cases.map(c=>{try{return run(c)}catch(e){return {name:c.name,err:String(e.stack||e)}}})));
