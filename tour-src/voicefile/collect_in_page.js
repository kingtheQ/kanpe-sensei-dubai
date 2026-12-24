/* ページの中(ゲームの部品が見えるところ)で動かす収集。通信しない。声は sayVoiced と同じ式で決める */
(function(PAGE,EXT){
 var O=[],CTXV='',WARN=[];
 function decide(text,rate,pitch,who){   /* azvoice.js の sayVoiced と同じ順番 */
  var sp=AZV.who(text,pitch,who),vo=sp?AZV.voiceOf(sp):null,ja=AZV.isJa(text);
  var lj=(sp==='lulu'&&ja)?AZV.luJa(text):null;
  if(sp==='lulu'&&ja&&!lj)return {m:'silent',sp:sp};
  var jq=lj||AZV.jaLine(text,sp,who);if(jq)vo=jq;
  if(!vo)return {m:'native',sp:sp||'',rate:rate};
  vo=AZV.withWeak(vo,text);return {m:'azure',sp:sp,v:vo.v,p:vo.p||'',rate:+(+AZV.rate(vo,rate)||1).toFixed(2),ml:vo.ml?1:0,ph:vo.ph||'',ja:jq?1:0}}
 /* 数えた声・速さが、本物の sayVoiced が求める鍵と同じかを1行ずつ確かめる(合成はしない: AZV.get を差しかえて、求めた鍵だけ見る) */
 var CAP=null,NC=0;AZV.enabled=function(){return true};AZV.get=function(vo,t,r){if(CAP===null)CAP=AZV.keyStr(vo,t,r);return {then:function(){return this},catch:function(){return this}}};
 function same(d,text,rate,pitch,who){CAP=null;sayVoiced(text,rate,pitch,null,who);NC++;var k=AZV.keyStr({v:d.v,p:d.p,ph:d.ph||undefined},text,d.rate);if(CAP!==k)WARN.push(PAGE+' '+CTXV+' 鍵が違う: '+k.slice(0,90)+' ≠ '+String(CAP).slice(0,90))}
 function rec(kind,text,rate,pitch,who,x){
  text=String(text==null?'':text);if(!text.trim())return;
  var d=decide(text,rate,pitch==null?1:pitch,who);if(d.m==='azure')same(d,text,rate,pitch==null?1:pitch,who);d.k=kind;d.t=text;d.vid=CTXV;d.pg=PAGE;if(x)for(var q in x)d[q]=x[q];O.push(d)}
 function demo(kind,text,rate){text=String(text||'');if(!text.trim())return;O.push({m:'king',k:kind,t:text,rate:rate,vid:CTXV,pg:PAGE,sp:'king'})}   /* キングの台詞・お手本(端末の読み上げ) */
 function pa(text){O.push({m:'pa',k:'放送(端末の声)',t:text,rate:.95,vid:CTXV,pg:PAGE,sp:'pa'})}
 function safe(n,f){try{f()}catch(e){WARN.push(PAGE+' '+n+': '+(e&&e.message))}}
 var ct=function(c){return cueText(String(c||''))};
 function isQ(id){return !!(window.__quiet218&&__quiet218.scene(id))}

 /* ===== 1. 場面(TOURDLG): npcTurn / stg197 / advance / luSayCue / onFail / fin1222 と同じ決め方 ===== */
 function sceneOf(vid,d,label){
  CTXV=vid;resetOUT();G.camp=null;
  var S=G.scene={id:'x',vid:vid,pl:{id:'x',tip:['']},d:d,turns:turnsOf(vid),words:d.words||[],pitch:1,from:null,anim:null,lastSp:null,tables:null};
  var sch=!!d.school,win=!!d.win,K=label||'場面の台詞';
  var parts=function(t){return win?sents197(t):[t]};
  S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=T.ctx.sp==='lulu'?1.35:(SP[T.ctx.sp]?SP[T.ctx.sp].pitch:1)});
  S.turns.forEach(function(T,i){
   G.ti=i;S.pick=null;applyCtx(T.ctx);
   var isPa=paTurn(S,T),V=[T.npc];
   (T.vr||[]).forEach(function(v){V.push(v.n)});
   if(T.by)Object.keys(T.by).forEach(function(k){V.push(T.by[k].n)});
   if(T.todN)Object.keys(T.todN).forEach(function(k){if(T.todN[k]&&T.todN[k].n)V.push(T.todN[k].n)});
   V.filter(Boolean).forEach(function(n){
    if(/%s|\{T\}/.test(n)){O.push({m:'var',k:K,t:n,vid:vid,pg:PAGE});return}
    parts(n).forEach(function(t){if(isPa)pa(t);else rec(K,t,T.fast||.95,S.pitch,'npc')});
    if(T.fast&&!isPa)rec('聞き直し(枠をタップ)',n,.95,S.pitch,'npc')});
   var C=[],push=function(y){if(y&&ct(y).trim())C.push(ct(y))};
   var reps=[];if(T.rep)reps.push(T.rep);
   if(!T.opts)push(T.cue);
   (T.vr||[]).forEach(function(v){push(v.y)});
   if(T.cueBy)Object.keys(T.cueBy).forEach(function(k){push(T.cueBy[k].y)});
   if(T.todY)Object.keys(T.todY).forEach(function(k){if(T.todY[k])push(T.todY[k].y)});
   (T.opts||[]).forEach(function(o){push(o.y);if(o.rep)reps.push(o.rep);if(o.then){push(o.then.y);if(o.then.n)rec(K,o.then.n,.95,S.pitch,'npc');if(o.then.rep)reps.push(o.then.rep)}
    if(o.rl)rec('ルルの合いの手',o.rl[0],.95,S.pitch,o.rl[1]==='Lulu'?'lulu':'npc')});
   if(T.cards)(Array.isArray(T.cards)?T.cards:[]).forEach(function(c){if(c&&c.y)push(c.y)});
   reps.forEach(function(r){if(!r||!r.n)return;parts(r.n).forEach(function(t){if(paRep(S,r))pa(t);else rec(K+'(あとの一言)',t,.95,S.pitch,r.who==='Lulu'?'lulu':'npc')})});
   if(T.diag){if(T.cue){demo('お手本(キングの台詞)',ct(T.cue),.8);rec('宣言をルル(先生)が読む',ct(T.cue),AZV.luStd,1.75)}return}
   /* キングの台詞: お手本(端末)と、ルルが代わりに言う(Azure) */
   C.forEach(function(y){
    demo('お手本(キングの台詞)',y,.8);if(T.opts||T.fork)demo('お手本(選んだ文)',y,.9);
    if(!d.dream&&!(d.shop&&T.slow&&T.slow[2]))rec('ルルが代わりに言う(カンペの文)',y,AZV.luStd,1.75)});
   if(!C.length)return;
   /* 聞き返し(1回目・2回目) */
   if(!d.dream||1){var RT=ja223On()?RETRYJA:RETRY;[0,1].forEach(function(j){if(T.slow&&T.slow[j])rec('ゆっくり言い直し',T.slow[j],.72,S.pitch,'npc');else rec('聞き返し(共通)',RT[j],.9,S.pitch,'npc')})}
   if(T.slow&&T.slow[2])rec('ゆっくり言い直し',T.slow[2],.8,S.pitch,'npc');
   /* 発音のあとの相槌 */
   var last=i===S.turns.length-1;
   if(ja223On()){THANKSJA.forEach(function(a){rec('相槌(共通)',a,1,S.pitch,'npc')});return}
   if(last&&!T.rep&&typeof d.fin==='string'){if(d.fin)rec('会話の締めの一言',d.fin,AZV.ackRate(d.fin,S.pitch),S.pitch,'npc');return}
   if(!ackSkip()){var near=ackNear();THANKS.forEach(function(a){if(near.indexOf(ackKey(a))>=0)return;if(d.ackSoft&&ACKSOFT1223.test(a))return;if(last&&!T.rep&&FIN_STIFF.test(a))return;rec('相槌(共通)',a,AZV.ackRate(a,S.pitch),S.pitch,'npc')})}});
  (d.inter||[]).forEach(function(n){(n.cap||[]).forEach(function(c){if(c&&c.say)rec('演出のルル',c.say,.95,1.35)});if(n.sp&&n.sp.cap)n.sp.cap.forEach(function(c){if(c.say)rec('演出のルル',c.say,.95,1.35)})});
  if(!(d.win||d.ev||d.conv||d.dream||d.camp78)&&(d.words||[]).length)d.words.forEach(function(w){demo('単語カード(Word Battle)',w[0],.9)});
  G.scene=null}
 var ids=typeof TOURDLG==='undefined'?[]:Object.keys(TOURDLG),OLD=/^win_(c2|c5|c7|c8|rules|count|rec)$|^win_.*_v\d+$|^win_route_full$|_ow4$/;   /* OLD=古いセーブ・チェックモードだけの窓口の場面(window.js の nm/skip)。数えない */
 ids=ids.filter(function(v){if(OLD.test(v)){O.push({m:'old',k:'使われていない窓口の場面',t:v,vid:v,pg:PAGE});return false}return true});
 ids.forEach(function(v){safe('scene '+v,function(){sceneOf(v,DLG[v])})});

 if(PAGE!=='end'){   /* 終わりのページには、下の部品はない */
 /* ===== 2. ルルの決まり文句 ===== */
 CTXV='(ルル)';
 safe('grow',function(){GROW.praise.forEach(function(p){rec('ルルの褒め言葉',p[0],.95,1.35,'lulu')});GROW.nag.forEach(function(t){rec('ルルの褒め言葉',t,.95,1.35,'lulu')});[GROW.away,GROW.quiet].forEach(function(t){rec('ルルの褒め言葉',t,.95,1.35,'lulu')})});
 (EXT.lulu||[]).forEach(function(q){CTXV=q.s;q.L.forEach(function(t){rec('ルルの一言(地図・ミニゲーム)',t,q.r||.95,1.35,'lulu')})});
 (EXT.king||[]).forEach(function(q){CTXV=q.s;q.L.forEach(function(t){demo('選んだ文(ミニゲーム等)',t,q.r||.95)})});
 safe('jw',function(){if(typeof JW!=='undefined'){CTXV='jewel';rec('ルルの一言(地図・ミニゲーム)',JW.q,.95,1.35,'lulu');JW.opts.forEach(function(o){demo('選んだ文(ミニゲーム等)',o[1],.95)})}});
 safe('gospel',function(){if(typeof GOS1220!=='undefined'){CTXV='gospel';O.push({m:'native',k:'その他(端末の声)',t:GOS1220.ask,rate:.95,vid:CTXV,pg:PAGE,sp:''});(GOS1220.opts||[]).forEach(function(o){demo('選んだ文(ミニゲーム等)',o[1]||o.y||'',.95)})}});
 safe('box',function(){if(typeof BOX!=='undefined'&&BOX){CTXV='box';rec('ルルの一言(地図・ミニゲーム)',BOX.ask,.95,1.2,'lulu');(BOX.songs||[]).forEach(function(s){(s.ad||s.lines||[]).forEach&&(s.ad||s.lines||[]).forEach(function(l){if(l&&l.t){if(l.w==='king')demo('選んだ文(ミニゲーム等)',l.t,.95);else rec('ルルの一言(地図・ミニゲーム)',l.t,.95,1.2,l.w)}})});(BOX.ad||[]).forEach&&(BOX.ad||[]).forEach(function(l){if(l&&l.t){if(l.w==='king')demo('選んだ文(ミニゲーム等)',l.t,.95);else rec('ルルの一言(地図・ミニゲーム)',l.t,.95,1.2,l.w)}})}});
 safe('song',function(){if(typeof SONGSC!=='undefined'&&SONGSC){CTXV=SONGSC.id||'song';if(SONGSC.notice)rec('ルルの一言(地図・ミニゲーム)',SONGSC.notice.en,AZV.luStd,1.35);if(SONGSC.call){var pp=(SP.singer||{}).pitch||1;rec('その他(端末の声)',SONGSC.call.en,.9,pp)}
  if(!isQ(SONGSC.id))(SONGSC.after||[]).forEach(function(L){if(L.w!=='king')rec('その他(端末の声)',L.en,L.w==='lulu'?AZV.luStd:.9,L.w==='lulu'?1.35:1)});
  Object.keys(SONGSC.lobby||{}).forEach(function(k){rec('その他(端末の声)',SONGSC.lobby[k],.9,1)})}});
 ['ROOMSC','POOLSC','BARSC','BARQSC'].forEach(function(n){safe(n,function(){var d;try{d=eval(n)}catch(e){return}if(!d||isQ(d.id))return;CTXV=d.id||n;(d.lines||[]).forEach(function(L){var A=[L];if(L.tod)Object.keys(L.tod).forEach(function(k){A.push({w:L.tod[k].w||L.w,en:L.tod[k].en||L.en})});A.forEach(function(a){if(a.w!=='king')rec('その他(端末の声)',a.en,a.w==='lulu'?AZV.luStd:.9,a.w==='lulu'?1.35:1)})})})});
 safe('hubs',function(){CTXV='(入口の一言)';var pls=[];Object.keys(MODES).forEach(function(m){pls=pls.concat(MODES[m].p||[])});pls=pls.concat(PLACES);
  pls.forEach(function(p){if(!p.hub)return;var L=[p.hubEn,p.hubBack];Object.keys(p.hubEnBy||{}).forEach(function(k){L.push(p.hubEnBy[k])});L.filter(Boolean).forEach(function(t){rec('入口の一言',t,.9,1,p.id==='sage'?'sage':undefined)})})});

 /* ===== 3. 賢者 ===== */
 CTXV='(賢者)';
 safe('rev',function(){if(typeof REVLINES!=='undefined'){REVLINES.forEach(function(l){rec('賢者',l.en,.85,1,'sage')})}if(typeof OATH1221!=='undefined'){rec('賢者',OATH1221.sage.en,.85,1,'sage');rec('ルルの日本語の案内',OATH1221.lulu,AZV.luStd,1.35,'lulu')}});
 safe('seal',function(){['I will keep this voice. One day, you will hear it again.','Never mind. It is only a dream.'].forEach(function(t){rec('賢者',t,.9,1,'sage')})});
 (EXT.sage||[]).forEach(function(t){rec('賢者',t,.9,.8,'sage')});
 CTXV='(夢)';
 safe('dream',function(){Object.keys(DREAMBANK).forEach(function(w){var b=DREAMBANK[w];rec('賢者(夢)',b[0],.95,1,'dream');demo('お手本(キングの台詞)',ct(b[2]),.8)});
  rec('賢者(夢)',DREAMFB[0],.95,1,'dream');[].concat(D229.first,[{n:D229.open[0]}]).forEach(function(l){if(l.n)rec('賢者(夢)',l.n,.95,1,'dream');if(l.y)demo('お手本(キングの台詞)',ct(l.y),.8)});
  Object.keys(TIP1221).forEach(function(c){(TIP1221[c]||[]).forEach(function(l){if(l.n)rec('賢者(夢)',l.n,.95,1,'dream');if(l.y)demo('お手本(キングの台詞)',ct(l.y),.8)})});
  RETRY.slice(0,1).forEach(function(t){rec('賢者(夢)',t,.9,1,'dream')});THANKS.forEach(function(t){rec('賢者(夢)',t,1,1,'dream')})});

 /* ===== 4. カールの手紙 ===== */
 safe('carl',function(){if(typeof CARL==='undefined')return;
  var A=[];CTXV='(カール)';
  CARL.greetNamed.forEach(function(g){CARL.ask.forEach(function(a){A.push(g+' '+a)})});
  CARL.meet1.forEach(function(g){A.push(g)});
  function L3(x){(x||[]).forEach(function(l){if(Array.isArray(l)&&typeof l[1]==='string'){if(l[2]&&l[2].sp==='lulu')LUB.push(l[1]);else A.push(l[1])}else if(Array.isArray(l))L3(l)})}
  var LUB=[];L3(CARL.chat);L3(CARL.tips);L3(CARL.later);L3(CARL.bridge);
  A.forEach(function(t){rec('カール',t,CARL.rate,CARL.pitch,'carl')});
  [CARL.choice.read,CARL.choice.later].forEach(function(t){demo('お手本(選んだ文)',t,1)});
  Object.keys(CARL.letters).forEach(function(k){CTXV='letter:'+k;var l=CARL.letters[k];L3(l.thanks);});
  var TT=[['lulu',.95]].concat(Object.keys(AZV.map.tch).map(function(t){return ['tch_'+t,AZV.map.tch[t].r]}));
  TT.forEach(function(q){CTXV='(手紙の練習)';var kd=q[0]==='lulu'?'手紙の読み方(ルル)':'手紙の読み方(ほかの先生30人)';LUB.forEach(function(t){rec(kd,t,q[1],1.35,q[0])});['copy','listen','again'].forEach(function(k){rec(kd,MTH.lines[k],q[1],1.35,q[0])});
   Object.keys(CARL.letters).forEach(function(k){CTXV='letter:'+k;rec(kd,CARL.letters[k].sent||(CARL.letters[k].paper||[]).join(' '),q[1],1.35,q[0])})})});

 /* ===== 5. 英会話カフェ・フリートーク・地元のカフェ ===== */
 safe('ft',function(){if(typeof FT==='undefined'||!FT.lines)return;var L=FT.lines,D=(typeof CAF242!=='undefined')?CAF242._D():null;
  var T1=[].concat(L.open242,L.time242,[L.soft242,L.bye242],L.reask,L.nudge,L.again,L.ack,D?[D.m.q].concat(D.m.done):[]);
  var T0=[L.invite,L.decline,L.open,L.bye,L.soft,L.busy].concat(L.time||[]);
  var spk=['eikai_teacher'].concat(Object.keys(AZV.map.tch).map(function(t){return 'tch_'+t}));
  CTXV='(フリートーク)';spk.forEach(function(s){T1.concat(s==='eikai_teacher'?T0:[]).forEach(function(t){if(t)rec('フリートークの決まり文(先生)',t,.95,1,s)})});
  if(D){rec('ルルの一言(地図・ミニゲーム)',D.g.q,.95,1.35,'lulu');rec('ルルの一言(地図・ミニゲーム)',D.g.sleep,.95,1.35,'lulu');
   }
  if(typeof STALK!=='undefined'&&STALK._D){var X=STALK._D();if(X&&X.c)Object.keys(X.c).forEach(function(c){var s=X.c[c].sp,cc=c;G.scene={vid:cc+'_ft',d:{},turns:[]};CTXV=cc+'_ft';[].concat(L.openSt,L.timeSt,[L.softSt,L.byeSt],L.reask,L.nudge,L.again,L.ack).forEach(function(t){rec('フリートークの決まり文(地元の人)',t,.95,1,s)});G.scene=null});
   if(X&&X.ask){CTXV='(地元のカフェ)';rec('ルルの一言(地図・ミニゲーム)',X.ask.q,.95,1.35,'lulu')}}
  CTXV='(英語スクール)';['Who would you like to talk to?','Who is your voice teacher?','Change teacher?'].forEach(function(t){rec('ルルの一言(地図・ミニゲーム)',t,.95,1.35,'lulu')});
  var TS=(typeof SCH208!=='undefined'&&SCH208._D)?SCH208._D().t:null;if(TS)Object.keys(TS).forEach(function(k){if(TS[k].by){CTXV='(先生の見送り)';rec('先生の見送り',TS[k].by,.95,1,TS[k].sp)}})});

 /* ===== 6. 友達のチャット・手紙 ===== */
 safe('frd',function(){if(typeof FRD==='undefined')return;Object.keys(FRD.f).forEach(function(c){var f=FRD.f[c];CTXV='chat:'+c;[].concat(f.msgs,f.react.map(function(r){return r[1]}),[f.dflt,f.bye,f.afterT,f.afterE,'Ha ha, anytime!']).filter(Boolean).forEach(function(t){rec('友達のメッセージ(🔊を押すと鳴る)',t,.9,1,'fr_'+c)})})});

 /* ===== 7. 道で会う人(ENC) ===== */
 safe('enc',function(){if(typeof ENC==='undefined'||!ENC._D)return;var D=ENC._D();
  D.nat.forEach(function(N){N.v.forEach(function(V){var s='enc_'+N.k+'_'+V[1];CTXV=s;var kd='知らない人(声は毎回くじ引き)';
   D.op.forEach(function(t){rec(kd,t,.95,1,s)});D.nb.forEach(function(t){rec(kd,t,.95,1,s)});D.close.forEach(function(t){rec(kd,t[0],.95,1,s)});
   D.tp.forEach(function(t){rec(kd,t.lit,.95,1,s,{tp:t.k});rec(kd,t.can,.95,1,s,{tp:t.k});if(N.fr&&t.kind!=='shady')D.intro.forEach(function(q){O.push({m:'combo',k:'知らない人の自己紹介つき',t:q.replace('%s',N.fr)+' '+t.can,vid:s,pg:PAGE,sp:s})});
    t.o.forEach(function(o){if(o.rep)rec(kd,o.rep,.95,1,s,{tp:t.k})})});
   RETRY.slice(0,2).forEach(function(t){rec(kd,t,.9,1,s)});THANKS.forEach(function(t){rec(kd,t,1,1,s)})})});
  CTXV='enc';D.lv.forEach(function(x){demo('お手本(選んだ文)',x[1],.9);rec('ルルが代わりに言う(カンペの文)',x[1],AZV.luStd,1.75)});
  D.close.forEach(function(t){demo('お手本(キングの台詞)',t[1],.8);rec('ルルが代わりに言う(カンペの文)',t[1],AZV.luStd,1.75)});
  D.tp.forEach(function(t){t.o.forEach(function(o){demo('お手本(選んだ文)',o.y,.9);rec('ルルが代わりに言う(カンペの文)',o.y,AZV.luStd,1.75)})});
  var SC=(typeof FRD!=='undefined'?FRD:FR.D);
  Object.keys(D.ru||{}).concat([]).forEach(function(c){var P=D.ru[c],s='fr_'+c,nm=(SC.f[c]||{}).name||'';CTXV=s;var kd='友達とばったり';
   function pair(x){demo('お手本(選んだ文)',x[0],.9);rec('ルルが代わりに言う(カンペの文)',x[0],AZV.luStd,1.75);if(x[1])rec(kd,x[1],.95,1,s)}
   P.hi.forEach(function(h){rec(kd,h[0].replace('%s',nm),.95,1,s);h[1].forEach(pair)});P.ask.forEach(function(a){rec(kd,a[0],.95,1,s);a[1].forEach(pair)});P.bye.forEach(function(b){rec(kd,b[0],.95,1,s);demo('お手本(キングの台詞)',b[1],.8);rec('ルルが代わりに言う(カンペの文)',b[1],AZV.luStd,1.75)});
   D.rh.forEach(function(h){rec(kd,h.replace('%s',nm),.95,1,s)});D.rm.forEach(pair);D.ra.forEach(function(a){rec(kd,a[0],.95,1,s);a[1].forEach(pair)});D.rb.forEach(function(b){rec(kd,b[0],.95,1,s)});
   Object.keys(D.ca||{}).forEach(function(h){(D.ca[h]||[]).forEach(function(a){rec(kd,a[0],.95,1,s);a[1].forEach(pair)})});
   RETRY.slice(0,2).forEach(function(t){rec(kd,t,.9,1,s)});THANKS.forEach(function(t){rec(kd,t,1,1,s)})})});

 /* ===== 8. 出発を断るスタッフ・上達の一言(trip.js srSay) ===== */
 safe('stay',function(){var R=TRIP.STAYREF;if(!R)return;Object.keys(R.c).forEach(function(c){var x=R.c[c];CTXV='stayref:'+c;['arr','tom','later','again'].forEach(function(k){if(x[k])rec('出発を断るスタッフ',x[k],1,1,x.sp)});if(x.t24)O.push({m:'var',k:'出発を断るスタッフ',t:x.t24,vid:CTXV,pg:PAGE});if(R.after)O.push({m:'var',k:'出発を断るスタッフ',t:x.again+' '+R.after,vid:CTXV,pg:PAGE});if(R.todoGate)rec('出発を断るスタッフ',R.todoGate,1,1,x.sp)});
  CTXV='stayref:lulu';var W=[];(function w(o){if(typeof o==='string')W.push(o);else if(o&&typeof o==='object')Object.keys(o).forEach(function(k){w(o[k])})})(R.lulu);W.forEach(function(t){rec('ルルの一言(地図・ミニゲーム)',t,AZV.luStd,1,'lulu')})});
 safe('u212',function(){var U=TRIP.U212,CC={NBO:'nbo',DOH:'doh',RVN:'rvn',ATH:'ath',FCO:'rom',ZRH:'zur',FRA:'fra',LON:'lon',LIS:'lis',JFK:'nyc',HNL:'hnl',SYD:'syd',SIN:'sin',BKK:'bkk'};
  Object.keys(U).forEach(function(c){if(!(TRIP.REQ210[c]||[]).length)return;var seen={};(TRIP.REQ210[c]).slice(1).forEach(function(g){(TRIP.GROUPS[g]||[]).forEach(function(a){a.forEach(function(v){var d=TOURDLG[v];if(!d||!d.sp||d.sp==='lulu'||seen[d.sp])return;seen[d.sp]=1;G.scene={vid:v,d:d,turns:[]};CTXV=v;rec('上達の一言(場面の人)',U[c].e,1,1,d.sp);G.scene=null})})})})});

 }
 /* ===== 8b. 窓口・終わりのページの、場面データの外にある文(元の JS から count.js が渡す) ===== */
 (EXT.lines||[]).forEach(function(q){CTXV=q.vid;if(q.sp==='desk_rtw')G.scene={vid:'win_x',d:{ja:1},turns:[],lastSp:'desk_rtw'};safe(q.vid,function(){rec(q.k,q.t,q.r||.95,q.p||1,q.sp)});G.scene=null});
 (EXT.c||[]).forEach(function(q){O.push({m:'var',k:q.k,t:q.t,vid:q.vid,pg:PAGE})});
 if(PAGE==='end')return JSON.stringify({o:O,w:WARN,nc:NC});
 /* ===== 9. 発音の練習(強化合宿・フォニックス) ===== */
 safe('camp',function(){CTXV='camp_demo1';if(typeof GSD!=='undefined'&&GSD){var W=[];(function w(o,k){if(typeof o==='string')W.push([k,o]);else if(o&&typeof o==='object')Object.keys(o).forEach(function(q){w(o[q],k+'.'+q)})})(GSD,'');G.camp=null;
   W.forEach(function(q){if(/\.(repeat|all|outro|intro|sentence)$|\.(words|chunks|intro|outro)\.\d+$/.test(q[0])&&/[a-z]/i.test(q[1])&&!/\.(png|webp|mp3|jpg)$/.test(q[1]))rec('発音の練習(強化合宿)',q[1],AZV.luStd,1.35,'lulu')})}
  rec('発音の練習(強化合宿)','Say it again. Slowly, and clearly.',.95,1.35,'lulu');rec('発音の練習(強化合宿)','Listen, then try again.',.95,1.35,'lulu');
  CTXV='phonics';['Listen.','Repeat after me.','Great!','Try again.'].forEach(function(t){rec('発音の練習(フォニックス)',t,AZV.luStd,1,'lulu')});Object.keys(SNDSAY).forEach(function(k){rec('発音の練習(フォニックス)',SNDSAY[k],AZV.luStd,1,'lulu')});
  Object.keys(SND).forEach(function(k){(SND[k].def||[]).forEach(function(w){rec('発音の練習(フォニックス)',w,AZV.luStd,1,'lulu')})})});
 return JSON.stringify({o:O,w:WARN,nc:NC})
})
