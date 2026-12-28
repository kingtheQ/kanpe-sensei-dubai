/* ===== 世界の友達とスマホチャット(タスク123。設計の正本: TASK.md 2026-11-29) =====
   友達A(A国で友達になる)から、次の国Bに着いたときにチャットが届く。チャットは「イベントの誘い＋最後にさりげない一言の忠告」。
   そのあとBで本当に困りごとが起き(チャットを読んだあと)、最後にAの友達のイベントへ行く。場面そのものは fr_data.py(fr_<A>_meet/_trouble/_event)。
   返信は声が主(ブラウザ標準の SpeechRecognition)。候補(英文チップ)のタップでも返せる。文字を打つ入力は無い(2026-11-15の決定・タスク191)。マイクが使えない・聞き取れないときは候補だけで続く。詰まっても進む(✕でいつでも閉じられる。読んだ時点で困りごとの条件は満たす)。
   友達の返事はゆるいキーワード反応で、間違いの指摘はしない。画面に日本語は出さない。
   保存: localStorage 'kanpe-friends-v1' = {met:{A:1}, read:{A:1}, rep:{A:1}, fu:[{c,k}], lg:{A:[{p?,t,s,k?}]}, at:{A:時刻}}。
     lg=友達ごとのやりとりの記録(2026-12-26 キング実機「開き直すと、自分の文章が消えて相手のだけになる」)。前は「返事をした」という印(rep)だけで、言った文そのものをどこにも残していなかった。
       最初の吹き出し(d.msgs)のあとの分だけを順に持つ。p=1 は自分・t=文・s=時刻・k=どの問いかけか(C=最初の誘い / T・E=つづきの一言)。1人 FRLOG 件まで。この端末の中だけ(送り先は増やさない)。
     前の版で返事をした人(rep はあるが lg に自分の文が無い): 文は残っていないので作らない。友達の誘いと返事の候補を出し、もう一度返事ができる(記録の印は消さない)。
   見た目(2026-12-26 キング「瞬間的にスマホのチャットだと分かる形」): スマホの枠・上に時計と電波・名前の帯・相手は左(顔つき・白)・自分は右(紫)・時刻・下に入力の帯。実在アプリの色・名前・印は使わない。 */
var FRLOG=40;
var FRD=FRDATA_JSON,FRPAGE='FRPAGE_ID',FRBASE='FRBASE_PATH';
var FRS=(function(){var o={met:{},read:{},rep:{},fu:[],lg:{},at:{}};try{var s=JSON.parse(localStorage.getItem('kanpe-friends-v1')||'null');if(s&&typeof s==='object'){['met','read','rep'].forEach(function(k){if(s[k]&&typeof s[k]==='object')o[k]=s[k]});if(s.at&&typeof s.at==='object')Object.keys(s.at).forEach(function(c){if(FRD.f[c]&&+s.at[c]>0)o.at[c]=+s.at[c]});if(s.lg&&typeof s.lg==='object')Object.keys(s.lg).forEach(function(c){if(FRD.f[c]&&Array.isArray(s.lg[c]))o.lg[c]=s.lg[c].filter(function(x){return x&&typeof x.t==='string'&&x.t}).slice(-40).map(function(x){var y={t:x.t.slice(0,300),s:+x.s||0};if(x.p)y.p=1;if(x.k==='C'||x.k==='T'||x.k==='E')y.k=x.k;return y})});if(Array.isArray(s.fu))o.fu=s.fu.filter(function(x){return x&&FRD.f[x.c]&&(x.k==='T'||x.k==='E')})}}catch(e){}return o})();
function frSave(){try{localStorage.setItem('kanpe-friends-v1',JSON.stringify(FRS))}catch(e){}}
var FR=window.FR={S:FRS,D:FRD,ui:null};
/* ---- 話し相手(SP): 友達ごと・国ごとの困りごとの相手。絵(ART)が読めないときのコード描画の保険に、ほかの人と同じ形を借りる ---- */
(function(){var base=null,k;for(k in SP){if(SP[k]&&SP[k].m){base=SP[k];break}}
 function mk(){return {pitch:1.05,m:base?base.m:[]}}
 Object.keys(FRD.f).forEach(function(c){if(!SP['fr_'+c])SP['fr_'+c]=mk()});
 FRD.hosts.forEach(function(h){if(!SP['fr_n_'+h])SP['fr_n_'+h]=mk()})})();
/* ---- 絵: 友達の場面は、同じ国・同じ場所の既存の絵(ART)を写して、話し相手だけ友達の絵に替える。写せないときは今までの描画 ---- */
var __frAI=artIdFor;
artIdFor=function(S){var v=String(S&&S.vid||'');if(v.indexOf('fr_')===0){var r=frArt(v);return r}return __frAI(S)};
function frArt(v){
 var m=FRD.scn[v];if(!m)return null;var key='frx_'+v;if(ART[key])return key;if(ART[key]===0)return null;
 var c;
 if(m.cfg){try{c=JSON.parse(JSON.stringify(m.cfg))}catch(e){ART[key]=0;return null}if(typeof ART253SC==='function')ART253SC(c,key)}   /* タスク253: 背景ごとの大きさ */   /* タスク242: 元の場面が DLG に無い友達(ナイロビの歌手=歌の場面のあと)は、fr_data.MEET_CFG の絵の設定をそのまま使う */
 else{var rv=DLG[m.art];if(!rv){ART[key]=0;return null}
 var b=null;try{b=(/^(fr_|enc_)/.test(String(m.art))?__frAI:artIdFor)({vid:m.art,d:rv,hub:null,ctx:null})}catch(e){}   /* 2026-12-22夜: いまの artIdFor で引く(あとから足された絵の対応=空港の寄り道 apt_… も写せる。前は、この部品を読みこんだ時点の古い対応で引いて見つからず、旧いドット絵の場面になっていた) */
 var cf=b&&ART[b];if(!cf){ART[key]=0;return null}
 try{c=JSON.parse(JSON.stringify(cf))}catch(e){ART[key]=0;return null}}
 /* タスク159: 友達(m.hd=絵の頭px)は、その場面のキングの頭×1.04 になる倍率(z)で出す。キングの頭: 後ろ姿 hall=54px・tk=108px(大きさ指定 h があればその割合)、
    歩いて入る場面の前向き: wide=70px・room(室内の大きさ。cast/big2)=140px。困りごとの通行人(hd なし)は今までどおり */
 function kHead(){if(c.dep){var K=c.dep.king||{},tk=K.n==='tk-king-back';return (tk?108:54)*(K.h?K.h/(tk?229:114):1)}var rm=(c.mode==='room'||c.cast==='room'||c.big2);return (rm?140:70)*(c.kh?c.kh/(rm?248:124):1)}   /* タスク253: 背景ごとの大きさ(kh)を変えた場面は、その頭 */
 var fz=m.hd?Math.round(kHead()*1.04/m.hd*1000)/1000:0;
 if(c.dep){var D=c.dep,ks=D.npcS?Object.keys(D.npcS):[],f=ks.length?D.npcS[ks[0]]:null;if(f&&f.p)(D.people||[]).forEach(function(q){if(q.id===f.p)f=q});   /* 2026-12-23: 話し相手が people の中の人の場面は、その人の立つ所(前は x が空で、友達が描かれなかった) */
  var pos=(f&&typeof f==='object')?{x:f.x,by:f.by}:{x:1010,by:890},ns={};
  if(fz&&m.w&&D.king&&D.lulu){var hw=Math.round(m.w*fz*1.12/2),kr=D.king.x+Math.round((D.king.w||(D.king.n==='tk-king-back'?136:68))/2)+8,ll=D.lulu.x-Math.round((D.lulu.w||(D.lulu.n==='tk-lulu-back'?131:66))/2)-8;   /* タスク159: 友達の絵(持ち物も含む幅)がふたりに重ならないよう、右側なら右へ・左側なら左へずらす(画面の中に収まる範囲で) */
   if(pos.x>=D.king.x){if(pos.x-hw<kr)pos.x=Math.min(kr+hw,1530-hw)}else if(pos.x<=D.lulu.x){if(pos.x+hw>ll)pos.x=Math.max(ll-hw,6+hw)}else pos.x=Math.max(pos.x,6+hw)}
  if(fz&&m.w)pos.x=Math.max(6+Math.round(m.w*fz*1.12/2),Math.min(1530-Math.round(m.w*fz*1.12/2),pos.x));   /* タスク170: 友達も実表示の高さをキングにそろえる拡大(約1.12倍。art.js の artFitZ)ぶんの横幅を見込む */
  ns[m.sp]={n:m.png,x:pos.x,by:pos.by,sw:Math.round(m.sw||90)};if(fz)ns[m.sp].z=fz;if(f&&f.at1228)ns[m.sp].at1228=1;   /* 2026-12-28: 立つ場所を決めてある背景(art.js の ART1228AT)では、友達も同じ床の上に立つ(奥へ動かさない) */
  if(/^enc_/.test(String(v))&&D.king)ns[m.sp].slide=pos.x<D.king.x?-1:1;   /* 2026-12-23(キング「突然の出会いには見える理由が要る。横から歩いて入って正面を向く形は既存の仕組みを使う」): 知らない人・友達は、立つ側から歩いて入ってきて止まる(art.js の npc.slide と同じ spX) */
  D.npcS=ns}
 else{c.npcS={};c.npcS[m.sp]=m.png;if(fz){c.npcZ=c.npcZ||{};c.npcZ[m.sp]=fz}
  /* 2026-12-22夜(キング実機「入国審査の背景で Traveler が話すが、画面に誰もいない」): 写した場面が「窓口の係官」(booths)や「相手を絵に出さない窓口」(vbubble)だと、
     相手の立つ場所(npc)が無く、描くところで例外になって絵の全体が止まっていた(キング・ルルも出ない)。友達・知らない人は、ふたりの横(同じ床)に全身で立たせる。
     窓口の係官は、話し相手ではないので「…」を出さない(lead を外す)。立つ側は、画面に余白のある方(右が先) */
  if(c.booths)c.booths.forEach(function(b){if(b){delete b.lead;delete b.by}});
  if(c.vbubble)delete c.vbubble;
  if(!c.npc||c.npc.x==null||c.npc.clip){var rm2=(c.mode==='room'||c.cast==='room'||c.big2),gap=rm2?230:150,hw2=Math.round((m.w||160)*(fz||1)/2)+8,hi=Math.max(c.king||0,c.lulu||0),lo=Math.min(c.king||1536,c.lulu||1536);
   var nx=hi+gap;if(nx+hw2>1530){nx=lo-gap;if(nx-hw2<6)nx=Math.max(6+hw2,Math.min(1530-hw2,hi+gap))}
   c.npc={x:nx,px:(c.npc&&c.npc.px)||12};if(c.npcP)delete c.npcP[m.sp]}
  if(/^enc_/.test(String(v))&&c.npc&&!c.npc.clip){var nx3=(c.npcP&&c.npcP[m.sp]&&c.npcP[m.sp].x!=null)?c.npcP[m.sp].x:c.npc.x;c.npc.slide=nx3<Math.min(c.king||0,c.lulu||0)?-1:1}}   /* 2026-12-23: 知らない人・友達は横から歩いて入ってくる(上と同じ) */
 ART[key]=c;return key}
/* ---- 場面を終えたとき(evFinish から) ---- */
FR.fin=function(vid){
 var m=/^fr_([a-z]+)_(meet|trouble|event)$/.exec(vid);if(!m)return;var c=m[1],k=m[2];
 if(k==='meet'){FRS.met[c]=1;frSave()}
 else if(k==='trouble'){FRS.fu.push({c:c,k:'T'});frSave()}
 else{FRS.fu.push({c:c,k:'E'});frSave()}};
/* ---- 場面の起こり方(evGate から): 困りごと=チャットを読んだあと / イベント=困りごとが起きたあと ---- */
FR.ok=function(x,fired){
 if(!x.fr)return true;var c=x.fr;
 if(x.k==='m')return !FRS.met[c];
 if(x.k==='t')return !!(FRS.met[c]&&FRS.read[c]);
 if(x.k==='e')return !!(FRS.met[c]&&FRS.read[c]&&save.seen['fr_'+c+'_trouble']>0);
 return false};
/* ---- 画面 ---- */
var FRCSS='.frb{position:fixed;left:10px;bottom:10px;z-index:60;width:52px;height:52px;border-radius:12px;border:3px solid var(--line,#222);background:var(--win,#fffdf3);font-size:26px;line-height:1;cursor:pointer;padding:0;box-shadow:0 3px 0 rgba(0,0,0,.35)}.frb[hidden]{display:none}.frb i{position:absolute;top:-8px;right:-8px;min-width:20px;height:20px;border-radius:10px;background:#2f6fde;color:#fff;font:800 12px/20px sans-serif;font-style:normal;text-align:center;border:2px solid #fff}'
+'.frp{position:fixed;inset:0;z-index:9000;background:rgba(10,14,28,.72);display:flex;align-items:center;justify-content:center;padding:8px;box-sizing:border-box}.frp[hidden]{display:none}'
+'.frph{position:relative;width:100%;max-width:420px;height:100%;max-height:780px;box-sizing:border-box;background:#e6e2f3;display:flex;flex-direction:column;border:9px solid #15172a;border-radius:34px;box-shadow:0 0 0 2px #5a5f80,0 8px 0 rgba(0,0,0,.45);overflow:hidden;font-family:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif;color:#1b1d30}'
+'.frst{flex:none;position:relative;display:flex;align-items:center;justify-content:space-between;height:26px;padding:0 18px;background:#27325a;color:#fff;font-size:13px;font-weight:800}.frst::before{content:"";position:absolute;left:50%;top:0;width:96px;height:15px;margin-left:-48px;background:#15172a;border-radius:0 0 11px 11px}.frst .frsg{display:flex;align-items:flex-end;gap:2px}.frst .frsg i{width:3px;background:#fff}.frst .frsg i:nth-child(1){height:4px}.frst .frsg i:nth-child(2){height:7px}.frst .frsg i:nth-child(3){height:10px}.frst .frsg b{width:20px;height:10px;margin-left:5px;border:2px solid #fff;border-radius:3px;box-sizing:border-box;background:linear-gradient(90deg,#fff 70%,transparent 70%)}'
+'.frh{flex:none;display:flex;align-items:center;gap:10px;padding:7px 10px;background:#27325a;color:#fff}.frh .frav{position:relative;width:42px;height:42px;border-radius:50%;background:#fff center top/cover no-repeat;border:2px solid #fff;flex:none}.frh .frnm{font-weight:800;font-size:18px;flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.frh .frlt,.frh .frx{width:40px;height:40px;border:0;border-radius:50%;background:rgba(255,255,255,.16);color:#fff;font-size:18px;cursor:pointer;padding:0;flex:none}.frh .frlt[hidden]{display:none}'
+'.frl{flex:1;overflow-y:auto;padding:12px 10px 14px;display:flex;flex-direction:column;gap:8px;-webkit-overflow-scrolling:touch}'
+'.frw{display:flex;align-items:flex-end;gap:6px;max-width:100%}.frw.p{justify-content:flex-end}.frw .fri{width:34px;height:34px;border-radius:50%;background:#fff center top/cover no-repeat;border:2px solid #27325a;box-sizing:border-box;flex:none;align-self:flex-start}.frw.c .fri{visibility:hidden}.frw time{flex:none;font-size:11px;font-weight:700;color:#5d5a78;padding-bottom:2px}.frw.p time{order:-1}'
+'.frm{position:relative;max-width:74%;box-sizing:border-box;padding:9px 13px;border-radius:18px;font-size:17px;font-weight:700;line-height:1.4;overflow-wrap:anywhere;color:#1b1d30}.frm.f{background:#fff;border-top-left-radius:4px}.frm.p{background:#6246c8;color:#fff;border-top-right-radius:4px}'
+'.frm.f::before,.frm.p::before{content:"";position:absolute;top:0;width:10px;height:12px}.frm.f::before{left:-7px;background:#fff;clip-path:polygon(0 0,100% 0,100% 100%)}.frm.p::before{right:-7px;background:#6246c8;clip-path:polygon(0 0,100% 0,0 100%)}.frw.c .frm{border-radius:18px}.frw.c .frm::before{display:none}'
+'.frm .frsp{margin-left:6px;font-size:14px;opacity:.75;cursor:pointer}'
+'.frm.t{letter-spacing:3px;color:#5d5a78}.frm.t b{animation:frdot 1s steps(3) infinite;font-weight:800}@keyframes frdot{50%{opacity:.3}}'
+'.frr{flex:none;padding:10px 10px 8px;background:#fff;border-top:2px solid #c9c3e2;display:flex;flex-direction:column;align-items:center;gap:8px}.frr[hidden]{display:none}'
+'.frc{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;width:100%}.frc button{border:2px solid #6246c8;border-radius:16px;background:#fff;color:#4a32a4;padding:5px 11px;font-size:14px;font-weight:800;cursor:pointer;font-family:inherit}'
+'.frin{display:flex;justify-content:center;align-items:center;width:100%;box-sizing:border-box;padding:4px;border-radius:44px;background:#eeebf8}.frin[hidden]{display:none}.frin .frmic{width:76px;height:76px;border:4px solid #fff;border-radius:50%;background:#6246c8;color:#fff;font-size:34px;line-height:1;cursor:pointer;padding:0;box-shadow:0 3px 0 rgba(0,0,0,.3)}.frin .frmic.on{background:#e8452c;animation:frmic 1s steps(2) infinite}@keyframes frmic{50%{box-shadow:0 0 0 8px rgba(232,69,44,.35)}}'
+'.frhm{flex:none;height:16px;display:flex;align-items:center;justify-content:center;background:#fff}.frhm::before{content:"";width:112px;height:4px;border-radius:2px;background:#15172a}'
+'.frm.p.live{opacity:.65}';
function frUI(){
 if(FR.ui)return FR.ui;
 var st=document.createElement('style');st.textContent=FRCSS;document.head.appendChild(st);
 var b=document.createElement('button');b.type='button';b.className='frb';b.hidden=true;b.setAttribute('aria-label','Messages');b.innerHTML='📱<i hidden></i>';document.body.appendChild(b);
 var p=document.createElement('div');p.className='frp';p.hidden=true;
 p.innerHTML='<div class="frph"><div class="frst" aria-hidden="true"><span class="frck"></span><span class="frsg"><i></i><i></i><i></i><b></b></span></div><div class="frh"><div class="frav"></div><div class="frnm"></div><button type="button" class="frlt" aria-label="Letters" hidden>✉</button><button type="button" class="frx" aria-label="Close">✕</button></div><div class="frl"></div>'
  +'<div class="frr" hidden><div class="frc"></div><div class="frin"><button type="button" class="frmic" aria-label="Speak">🎤</button></div></div><div class="frhm" aria-hidden="true"></div></div>';
 document.body.appendChild(p);
 var u={btn:b,badge:b.querySelector('i'),pan:p,av:p.querySelector('.frav'),nm:p.querySelector('.frnm'),list:p.querySelector('.frl'),rep:p.querySelector('.frr'),chips:p.querySelector('.frc'),row:p.querySelector('.frin'),mic:p.querySelector('.frmic'),x:p.querySelector('.frx'),lt:p.querySelector('.frlt'),ck:p.querySelector('.frck')};
 FR.ui=u;
 u.x.addEventListener('click',frClose);
 u.lt.addEventListener('click',function(){frClose();frLetters()});   /* タスク148: 手紙入れ */
 p.addEventListener('click',function(e){if(e.target===p)frClose()});
 u.btn.addEventListener('click',function(){frOpenNext(true)});
 u.mic.addEventListener('click',frMic);
 return u}
var frCur=null,frTm=[],frRec=null;
function frT(f,ms){var t=setTimeout(function(){f()},ms);frTm.push(t);return t}
function frClear(){frTm.forEach(clearTimeout);frTm=[]}
/* 今、読める(まだ読んでいない・あとから届いた)チャット。ここ(このページ)に着いたときの友達のチャット→つづきの一言の順 */
function frQueue(){
 var q=[];FRD.hosts.indexOf(FRPAGE)>=0&&Object.keys(FRD.f).forEach(function(c){var d=FRD.f[c];if(d.host===FRPAGE&&FRS.met[c]&&!FRS.read[c])q.push({c:c,k:'C'})});
 FRS.fu.forEach(function(x){if(FRD.f[x.c]&&FRD.f[x.c].host===FRPAGE)q.push({c:x.c,k:x.k,fu:1})});
 return q}
function frCount(){return frQueue().length+(window.LT?LT.unread():0)}   /* タスク148: 未読の手紙もバッジに足す */
FR.btn=function(show){var n=frCount(),any=(FRD.hosts.indexOf(FRPAGE)>=0&&Object.keys(FRD.f).some(function(c){return FRD.f[c].host===FRPAGE&&FRS.met[c]}))||!!(window.LT&&LT.has());
 if(!FR.ui&&!(show&&(any||n>0)))return;var u=frUI();
 u.btn.hidden=!(show&&(any||n>0));u.badge.hidden=!n;u.badge.textContent=n||''};
function frAvatar(c){return 'url('+FRBASE+'npc/fr-'+c+'.png)'}
/* 時刻: その都市の時計(地図のチップと同じ TRIP.clockText)。無ければ端末の時計 */
function frTime(ms){if(!ms)return '';var t='';try{t=TRIP.clockText(TRIP.FCODE[FRPAGE]||'HND',ms)}catch(e){}if(!t){var d=new Date(ms);t=d.getHours()+':'+('0'+d.getMinutes()).slice(-2)}return t}
/* 吹き出し1つ。入れもの(.frw)に、相手の顔・吹き出し・時刻を並べる。文字は textContent で入れる(HTML としては読まない)。s=時刻(ミリ秒。無ければ時刻なし) */
function frBub(cls,text,speak,s){
 var u=frUI(),d=document.createElement('div'),w=document.createElement('div'),me=/^p/.test(cls),last=u.list.lastElementChild;d.className='frm '+cls;d.textContent=text;w.className='frw '+(me?'p':'f');
 if(last&&last.classList.contains('frw')&&last.classList.contains(me?'p':'f'))w.classList.add('c');   /* 同じ人が続けて話すとき、顔としっぽは最初だけ */
 if(!me){var a=document.createElement('span');a.className='fri';if(frCur&&frCur.c)a.style.backgroundImage=frAvatar(frCur.c);w.appendChild(a)}
 if(speak){var q=document.createElement('span');q.className='frsp';q.textContent='🔊';q.addEventListener('click',function(e){e.stopPropagation();try{say(text,.9,1,function(){},frCur?'fr_'+frCur.c:undefined)}catch(x){}   /* タスク135: 友達の声はスマホチャットも場面と同じ(話者ID fr_<国コード>) */});d.appendChild(q)}
 w.appendChild(d);var tt=frTime(s);if(tt){var m=document.createElement('time');m.textContent=tt;w.appendChild(m)}
 d.frw=w;u.list.appendChild(w);u.list.scrollTop=u.list.scrollHeight;return d}
function frDrop(d){try{(d.frw||d).remove()}catch(e){}}
function frFriendSays(arr,done,i){
 i=i||0;if(!frCur)return;if(i>=arr.length){if(done)done();return}
 var u=frUI(),t=frBub('f t','',false);t.innerHTML='<b>•••</b>';u.list.scrollTop=u.list.scrollHeight;
 frT(function(){if(!frCur)return;frDrop(t);frBub('f',arr[i],true,Date.now());try{Snd.fx('ding')}catch(e){}frT(function(){frFriendSays(arr,done,i+1)},500)},Math.min(1700,500+arr[i].length*16))}
/* ---- やりとりの記録(lg)。frLog は1件足して保存。frHist は残っている分を一気に出す ---- */
function frLog(c,x){var a=FRS.lg[c]=(FRS.lg[c]||[]).concat([x]);if(a.length>FRLOG)FRS.lg[c]=a.slice(-FRLOG);frSave()}
function frHist(c){var d=FRD.f[c];d.msgs.forEach(function(m){frBub('f',m,true,FRS.at[c])});(FRS.lg[c]||[]).forEach(function(x){frBub(x.p?'p':'f',x.t,!x.p,x.s)})}
var FRTHX=["Thank you!","See you!","That was fun!"];
function frOpenNext(manual){
 if(frCur)return;var q=frQueue(),it=q[0];
 if(!it&&manual&&window.LT&&LT.unread()>0){frLetters();return}   /* タスク148: 新しいチャットが無く、未読の手紙があるとき */
 if(!it){if(manual){var c=Object.keys(FRD.f).filter(function(c){return FRD.f[c].host===FRPAGE&&FRS.met[c]})[0];if(c)it={c:c,k:'C',again:1}}}
 if(!it&&manual&&window.LT&&LT.has()){frLetters();return}
 if(!it)return;frOpen(it)}
/* タスク148: 手紙入れ(一覧は letters.js の LT.render) */
function frLetters(){
 if(frCur)return;var u=frUI();frCur={k:'L',c:''};frClear();frStopRec();u.rep.hidden=true;u.chips.innerHTML='';u.ck.textContent=frTime(Date.now());u.pan.hidden=false;u.btn.hidden=true;u.lt.hidden=true;LT.render(u,frAvatar)}
function frOpen(it){
 var u=frUI(),d=FRD.f[it.c];frCur=it;frClear();u.list.innerHTML='';u.rep.hidden=true;u.chips.innerHTML='';FR.mode='';u.ck.textContent=frTime(Date.now());
 u.av.hidden=false;u.av.style.backgroundImage=frAvatar(it.c);u.nm.textContent=d.name;u.pan.hidden=false;u.btn.hidden=true;
 u.row.hidden=!frMicOK();u.lt.hidden=!(window.LT&&LT.has());   /* タスク148: 無声のときはマイクを出さない。タスク191: マイクが使えない環境・拒否されたあとも同じ(候補だけで続く) */
 if(it.k==='C'){
  FRS.read[it.c]=1;if(!it.again&&!FRS.at[it.c])FRS.at[it.c]=Date.now();frSave();
  if(it.again){/* 読み直し: いままでのやりとり(友達の文も自分の文も)を一気に出す。まだ返していない問いかけがあれば、その候補を出す */
   frHist(it.c);var lg=FRS.lg[it.c]||[],z=lg[lg.length-1];
   if(z&&!z.p&&(z.k==='T'||z.k==='E'))frAsk(FRTHX,z.k);else if(!FRS.rep[it.c]||!lg.some(function(x){return x.p}))frAsk(d.cands,'C');return}
  frFriendSays(d.msgs,function(){frAsk(d.cands,'C')})}
 else{var one=it.k==='T'?d.afterT:d.afterE;if(!one){frClose();return}
  FRS.fu=FRS.fu.filter(function(x){return !(x.c===it.c&&x.k===it.k)});frHist(it.c);frLog(it.c,{t:one,s:Date.now(),k:it.k});   /* 前のやりとりの下に、新しい一言が届く */
  frFriendSays([one],function(){frAsk(FRTHX,it.k)})}}
function frAsk(cands,mode){
 var u=frUI();u.rep.hidden=false;u.chips.innerHTML='';
 cands.forEach(function(t){var b=document.createElement('button');b.type='button';b.textContent=t;b.addEventListener('click',function(){frSend(t)});u.chips.appendChild(b)});
 FR.mode=mode}
function frReact(c,text){
 var d=FRD.f[c],w=String(text||'').toLowerCase();
 for(var i=0;i<d.react.length;i++){var ks=d.react[i][0];for(var j=0;j<ks.length;j++){if(new RegExp('\\b'+ks[j]+'\\b').test(w))return d.react[i][1]}}
 return d.dflt}
function frSend(text){
 text=String(text||'').replace(/\s+/g,' ').trim();if(!text||!frCur)return;
 var u=frUI(),it=frCur,md=FR.mode||it.k,now=Date.now(),back=md==='C'?[frReact(it.c,text),FRD.f[it.c].bye]:["Ha ha, anytime!"];
 text=text.slice(0,300);frStopRec();u.rep.hidden=true;frBub('p',text,false,now);
 /* 自分の文も友達の返事も、言った瞬間に記録する(返事が出そろう前に閉じても、開き直せば全部ある) */
 if(md==='C')FRS.rep[it.c]=1;frLog(it.c,{p:1,t:text,s:now,k:md});back.forEach(function(t){frLog(it.c,{t:t,s:now})});
 frT(function(){frFriendSays(back,function(){})},500)}
/* ---- マイク(声が主)。話している途中の言葉は薄い吹き出しで見せ、話し終えたら送る。
   使えない(音声認識が無い・無声)・拒否された・聞き取れないときは、マイクを静かに引っこめるか何も起こさず、候補のボタンだけで続けられる(文字を打つ入力は無い) ---- */
var frMicDead=false,frLive=null;
function frSR(){return micGate1224(window.SpeechRecognition||window.webkitSpeechRecognition)||null}   /* こえを ださない モードでは開かない(voice.js) */
function frMicOK(){return !!frSR()&&!PREF.silent&&!frMicDead}
function frLiveOff(){if(frLive){frDrop(frLive);frLive=null}}
function frStopRec(){if(frRec){var r=frRec;frRec=null;try{r.abort()}catch(e){}}frLiveOff();var u=FR.ui;if(u)u.mic.classList.remove('on');try{window.__ambDuck&&window.__ambDuck(false)}catch(e){}}
function frMicGone(){frMicDead=true;frStopRec();var u=FR.ui;if(u)u.row.hidden=true}   /* 使えないとわかったら、このあとはマイクを出さない(候補は残る) */
function frMic(){
 var u=frUI();if(frRec){frStopRec();return}
 var SR=frSR();if(!SR||PREF.silent){frMicGone();return}
 try{stopSay()}catch(e){}
 var r;try{r=new SR()}catch(e){frMicGone();return}
 frRec=r;r.lang='en-US';r.interimResults=true;r.maxAlternatives=1;r.continuous=false;
 var got='',my=r;u.mic.classList.add('on');try{window.__ambDuck&&window.__ambDuck(true)}catch(e){}
 r.onresult=function(ev){if(frRec!==my)return;var t='',i;for(i=0;i<ev.results.length;i++)t+=(t?' ':'')+String(ev.results[i][0]&&ev.results[i][0].transcript||'');got=t.replace(/\s+/g,' ').trim();
  if(got){if(!frLive)frLive=frBub('p live','',false);frLive.textContent=got}}
 r.onerror=function(ev){if(frRec!==my)return;var e=ev&&ev.error;if(e==='not-allowed'||e==='service-not-allowed'||e==='audio-capture'||e==='language-not-supported')frMicGone()}
 r.onend=function(){if(frRec!==my)return;frRec=null;u.mic.classList.remove('on');try{window.__ambDuck&&window.__ambDuck(false)}catch(e){}frLiveOff();if(/[A-Za-z0-9]/.test(got))frSend(got)};
 try{r.start()}catch(e){frMicGone()}}
function frClose(){
 var u=FR.ui;if(!u)return;frClear();frStopRec();try{stopSay()}catch(e){}
 u.pan.hidden=true;frCur=null;
 /* つづき(困りごとのあとの一言など)がまだ残っていれば、地図に戻ったとき自動では出さない。ボタンのしるしだけ */
 if(typeof G!=='undefined'&&G.view==='map')FR.btn(1)}
/* ---- 点検モード(?check=1)の「友達」の入口から: 友達のチャットを直接開く。k='C'=最初のチャット / 'T'=困りごとのあとの一言 / 'E'=イベントのあとの一言。
   出会ったか・読んだかに関係なく開く。通常のプレイからは呼ばれない(__CHK が無ければ何もしない)。記録は点検の専用の置き場(chk1:)だけに書かれる ---- */
FR.chk=function(c,k){
 if(!window.__CHK||!FRD.f[c])return false;
 var d=FRD.f[c];k=(k==='T'||k==='E')?k:'C';if((k==='T'&&!d.afterT)||(k==='E'&&!d.afterE))return false;
 if(frCur)frClose();frOpen({c:c,k:k});return true};
/* ---- 地図に戻ったとき: 届いたチャットがあれば開く。場面中はボタンを隠す ---- */
FR.onMap=function(){
 if(window.__CHK||/[?&]fr=off/.test(location.search))return;
 if(frCur){return}
 FR.btn(1);var q=frQueue(),sid0=G.sid;   /* タスク197: 自動で開くのは「地図のまま・場面が1つも始まっていない」ときだけ。場面の再生の途中で上に重なって開かない */
 if(q.length&&!/[?&]fr=quiet/.test(location.search))frT(function(){if(!frCur&&G.view==='map'&&G.phase!=='opts'&&G.sid===sid0)frOpenNext(false)},700)};
var __frSM=showMap;showMap=function(){var r=__frSM.apply(this,arguments);try{FR.onMap()}catch(e){}return r};
var __frSV=startVid;startVid=function(){try{if(FR.ui){if(frCur)frClose();FR.ui.btn.hidden=true}}catch(e){}return __frSV.apply(this,arguments)};   /* タスク197: 場面が始まったら、開いていたチャットは閉じる(読んだ記録はそのまま) */
setTimeout(function(){try{if(typeof G!=='undefined'&&G.view==='map')FR.onMap()}catch(e){}},1400);
