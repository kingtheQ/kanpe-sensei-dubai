/* ===== 会話に溶かす分かれ目と、夢(タスク053 / 設計 015 案2＋夢) =====
   1. 分かれ目(forkOpts): 相手の一言に「今日の語」が入り、プレイヤーは▶で英語の返事を2〜3個から選んで声に出す。
      選ぶまでの時間(ms)を裏で測って、語ごとの記録(noteWord)に入れる。日本語の選択肢・○×・点数は出さない。計時は画面に出さない。
      即答の線は WB(fastFrac)の1か所。時間切れ(LIMIT をこえても選ばない)は裏で記録するだけで、物語は止めない。
   2. 夢(dreamStart): 寝る場面(夜の1枚のあと)で、持ち越し(save.missed)の語が上位5語まで夢の会話に出る。3択にしない。
      自然に通じたら(発音が7割以上で、その語が言えていたら)持ち越しから外れる。通じなかった語は残す(会話は止めない)。 */
var DREAMBANK=DREAMBANK_JSON,DREAMFB=DREAMFB_JSON,D229=DREAM229_JSON,TIP1221=DREAMTIP1221_JSON;
/* 2026-12-21夜(キング決定): 英語・発音の豆知識は、1つの国で1回、賢者の夢で聞ける(賢者は英語・日本語は字幕)。文はキングが判定してから conv_data.DREAM_TIP1221 に入れる。
   入っていない国では何も変わらない。聞いた国は save.tip1221 に残す。最初の夢(229)・水晶の夢(CRYS.take)の夜は出さない(1回の眠りに夢は1回) */
function tip1221(){try{if(typeof TRIP==='undefined'||!TRIP.inTrip||!TRIP.inTrip())return null;var c=String(TRIP.here()),L=TIP1221&&TIP1221[c];if(!L||!L.length)return null;if(save.tip1221&&save.tip1221[c])return null;return {c:c,L:L}}catch(e){return null}}
function forkWord(S,w){var ws=(S&&S.words)||[];for(var i=0;i<ws.length;i++)if(ws[i][0]===w)return ws[i];return [w,'','']}
function forkNote(T,why,ms){var S=G.scene;((T.fork&&T.fork.tw)||[]).forEach(function(w){noteWord(forkWord(S,w),why,ms)})}
function forkOpts(T){
 G.phase='opts';clearPanel();clearInterval(G.typeTimer);msgText.textContent=npcHide()?'':T.npc;var S=G.scene,sid=G.sid;
 var box=el('div','dqbox'),bs=[],t0=performance.now();
 T.opts.forEach(function(o){var b=el('button','dq');b.type='button';b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',cueText(o.y)));
  b.addEventListener('click',function(){forkPick(T,o,performance.now()-t0)});box.appendChild(b);bs.push(b)});
 panel.appendChild(box);
 function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});
 sel(0);
 /* 制限時間をこえても選ばれなければ、裏で「時間切れ」を記録する(画面には何も出さない・物語は止めない) */
 later(LIMIT,function(){if(G.sid===sid&&G.phase==='opts'&&!T.fk){T.fk=1;forkNote(T,'timeout',LIMIT)}});
 /* タスク240(キング 2026-12-15「選択肢は文字だけ見せ、1つずつ発音させない。選んだあとに選んだ文だけ発音する」): 読み上げない */}
function forkPick(T,o,ms){
 if(G.phase!=='opts')return;
 if(!T.fk){T.fk=1;forkNote(T,o.ok?(ms<=fastMs()?'fast':(ms<=LIMIT?'slow':'timeout')):'wrong',ms)}
 evPick(T,o)}
/* ---- 夢 ---- */
var DREAMW={'時間切れ':2,'間違い':2,'遅い':1};
function dreamWords(){   /* 持ち越しの上位5語: 重い(間違い・時間切れ)を先に、同じ重さなら新しい順 */
 var idx=(save.missed||[]).map(function(r,i){return {r:r,i:i}});
 idx.sort(function(a,b){return (DREAMW[b.r[3]]||1)-(DREAMW[a.r[3]]||1)||a.i-b.i});
 return idx.slice(0,5).map(function(x){return x.r})}
function dreamLine(r){var b=DREAMBANK[String(r[0]).toLowerCase()];if(b)return b;
 var tk=String(r[0]).split(' ').map(function(x){return '*'+x+'*'}).join(' ');return [DREAMFB[0],DREAMFB[1],tk+'.','']}
function dreamPass(){
 var S=G.scene,T=S&&S.turns&&S.turns[G.ti];if(!(S&&S.d&&S.d.dream&&T&&T.dw))return;
 var ks=String(T.dw).split(' ').map(missKey),a=plogLoad(),last=a[a.length-1],bad=false;
 if(last&&last.v==='dream_1'&&last.ts>=(T.dts||0))(last.miss||[]).forEach(function(m){if(ks.indexOf(m.t)>=0)bad=true});
 if(!bad)noteWord([T.dw,'',''],'dream',0)}
function dreamGiveUp(){   /* 夢は止めない: 2回言えなければ、そのまま先へ(その語は持ち越しに残る) */
 var S=G.scene,T=S&&S.turns&&S.turns[G.ti];if(!(S&&S.d&&S.d.dream&&T&&T.dw)||G.tries<2)return false;
 G.phase='pass';G.tries=0;var m='Never mind. It is only a dream.';setMsg(m,whoNow());spSay=true;
 sayNpc(m,.9,S.pitch,gd(function(){spSay=false;later((window.gap213?gap213('ok',350):350),advance)}));return true}
var DREAMED=0;   /* 部屋(nbo_room)で夢を見たあとの夜は、もう一度見ない(1回の眠りに夢は1回) */
/* ---- 夢に入るつなぎ(タスク229・キング決定 2026-12-14) ----
   寝たあと、いきなり夢にしない: ①明かりが段々に暗くなる(DIN229.dim) → ②まぶたが上下から閉じる(ひと瞬き・DIN229.lid)
   → 真っ暗の間に夢の場面を始め → ③ぼやけた画面がはっきりして夢に入る(DIN229.blur)。合計 dim+lid+blur ミリ秒(2.9秒)。
   羽田が長いので短く保つ。画面をタップすれば、すぐ③へ飛ぶ。場面の中身(機内)はさわらない(上に暗い膜をかけるだけ)。 */
var DIN229={dim:900,lid:900,blur:1100};
function dreamIn229Total(){return DIN229.dim+DIN229.lid+DIN229.blur}
function dreamIn229(go){
 var ov=null,st=null,fired=false,tm=null,d=DIN229;
 function enter(){if(fired)return;fired=true;clearTimeout(tm);
  try{go()}finally{
   try{if(st){st.style.transition='none';st.style.filter='blur(6px)';void st.offsetWidth;st.style.transition='filter '+d.blur+'ms steps(6,end)';st.style.filter='blur(0px)'}
    if(ov){ov.className+=' out';ov.style.transition='opacity '+d.blur+'ms steps(5,end)';ov.style.opacity='0'}}catch(e){}
   setTimeout(function(){try{if(ov&&ov.parentNode)ov.parentNode.removeChild(ov);if(st){st.style.filter='';st.style.transition=''}}catch(e){}},d.blur+80)}}
 try{
  if(!document.getElementById('din229css')){var cs=document.createElement('style');cs.id='din229css';
   cs.textContent='.din229{position:fixed;left:0;top:0;right:0;bottom:0;z-index:9000;cursor:pointer}'+
    '.din229 .dm{position:absolute;left:0;top:0;right:0;bottom:0;background:#04030c;opacity:0;animation:din229dim '+d.dim+'ms steps(4,end) forwards}'+
    '@keyframes din229dim{to{opacity:.62}}'+
    '.din229 .ld{position:absolute;left:0;right:0;height:0;background:#000;animation:din229lid '+d.lid+'ms '+d.dim+'ms steps(9,end) forwards}'+
    '.din229 .lt{top:0}.din229 .lb{bottom:0}'+
    '@keyframes din229lid{0%{height:0}40%{height:40%}55%{height:24%}100%{height:51%}}';
   (document.head||document.body).appendChild(cs)}
  st=document.querySelector('.stage');
  ov=document.createElement('div');ov.className='din229';
  ['dm','ld lt','ld lb'].forEach(function(k){var e=document.createElement('div');e.className=k;ov.appendChild(e)});
  ov.addEventListener('click',enter);document.body.appendChild(ov)}catch(e){enter();return}
 tm=setTimeout(enter,d.dim+d.lid)}
/* 最初の夢(タスク229): 羽田は日本語なので、まだ練習する言葉はない。賢者の短い英語の豆知識と、
   「言えなかった言葉は、この夢で練習する」約束だけにする(words は空・dw なし)。1回見たら save.dr229=1。
   2回目からは持ち越し(save.missed)の語を練習し、その語が水晶から浮かんで流れる(art.js artDreamWords)。 */
function dreamFirst229(){return !(typeof save!=='undefined'&&save&&save.dr229)}
function dreamLines229(seal,ws,first){
 var lines=seal?seal.slice():[];
 if(first){D229.first.forEach(function(l){lines.push(Object.assign({},l))});return lines}
 ws.forEach(function(r,i){var b=dreamLine(r),n=b[0],jp=b[1];if(i===0){n=D229.open[0]+' '+n;jp=D229.open[1]+(jp||'')}
  lines.push({n:n,jp:jp,dw:r[0]});lines.push({y:b[2],jp:b[3]})});
 return lines}
function dreamStart(done,fromRoom){
 if(!fromRoom&&DREAMED){DREAMED=0;done();return}
 if(typeof CRYS!=='undefined'&&CRYS.take(done,fromRoom)){if(fromRoom)DREAMED=1;return}   /* 未来の声の水晶(試作): 3日目からの最初の夢は、賢者が水晶をくれる回。持ち越しの語は次の夢へ残る */
 var first=dreamFirst229();
 var seal=(typeof DREC!=='undefined'&&DREC.sealOn())?DREC.sealTake():null;   /* タスク116: 宣言の声が端末に残っていれば、最初の夢で賢者が「声を預かる」(1回だけ。説明はしない) */
 var ws=dreamWords(),tip=first?null:tip1221();if(!ws.length&&!seal&&!first&&!tip){done();return}
 if(fromRoom)DREAMED=1;
 if(first){try{save.dr229=1;if(typeof storeSave==='function')storeSave()}catch(e){}ws=[]}
 var lines=dreamLines229(seal,ws,first);
 if(tip){lines=tip.L.map(function(l){return Object.assign({},l)}).concat(lines);try{if(!save.tip1221||typeof save.tip1221!=='object')save.tip1221={};save.tip1221[tip.c]=1;if(typeof storeSave==='function')storeSave()}catch(e){}}
 DLG.dream_1={who:'Sage',story:1,bg:'dream',sp:'dream',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'Zzz…',lines:lines,
  words:ws.map(function(r){return [r[0],r[1],r[2]]}),ev:1,auto:1,kind:'ev',dream:1,first229:first?1:0};
 if(seal){DLG.dream_1.intro=DREC.SEALINTRO;DLG.dream_1.idelay=3400}
 var pl={id:'dream',name:'Dream',snd:'dream',tip:['Zzz…',''],v:[]};
 G.evCont=function(){try{done()}finally{if(G.view==='scene'&&G.scene&&G.scene.vid==='dream_1')showMap()}};
 dreamIn229(function(){startVid(pl,'dream_1','ev')})}
(function(){try{if(typeof TRIP!=='undefined'&&TRIP.hooks)TRIP.hooks.dream=function(done){dreamStart(done)};window.__dreamRoom=function(done){dreamStart(done,1)}}catch(e){}})();
SP.dream={pitch:.8,m:[[trav({}),P(4,{o:'#5a3a8a',p:'#3a2a5a',h:'#d9d4c6'})]]};
BGS.dream=function(){grad(0,98,'#1b1646','#4a3a8a',16);
 for(var i=0;i<30;i++){var sx=(i*53)%320,sy=(i*31)%70;if((Math.floor(t*2)+i)%6)R('#ffe9a8',sx,sy,2,2);else R('#fff',sx,sy,1,1)}
 for(var dy=0;dy<22;dy++){var w=Math.floor(Math.sqrt(121-(dy-11)*(dy-11)));R('#fff3c0',212-w,10+dy,w*2,1)}
 for(dy=0;dy<22;dy++){w=Math.floor(Math.sqrt(100-(dy-10)*(dy-10)));R('#2c2563',216-w,9+dy,w*2,1)}
 R('#6a5aa8',20,58,70,10);R('#8a7ac8',34,52,44,8);R('#6a5aa8',200,66,86,10);R('#8a7ac8',214,60,52,8);
 R('#d9d2f0',0,98,VW,52);for(var x=0;x<VW;x+=22)R('#c7bee6',x+((x/22)%2)*8,104+((x/22)%3)*12,16,3);R('#bdb2e0',0,98,VW,2);
 for(i=0;i<7;i++){var by=96-((t*12+i*23)%70),bx=24+i*42+Math.sin(t+i)*6;c.globalAlpha=.5;R('#e8e2ff',bx,by,5,5);R('#fff',bx+1,by+1,2,2);c.globalAlpha=1}
 R('#9a8ad0',120,96,80,6);R('#7a6ab0',124,102,6,14);R('#7a6ab0',190,102,6,14);R('#fff',150,88,10,8);R('#caa06a',152,90,6,4)};
