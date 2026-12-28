/* ===== 2026-12-22(キング確定): 知らない人・友達の「横から歩いて登場」(データは walk1222_data.py。素材の加工は art/prep_walk1222.py) =====
 * 目的: 突然話しかけてくる知らない人・友達の登場を、通常サイズの人が横から歩いてきて、キングの前で止まって正面を向いて話す形にする。
 *       全画面のイベント表示にはしない。巨大キャラにもしない。カールは今の形のまま(全画面・テーマ曲。ここは通らない)。
 * 流れ: 1 通常の場面のまま(キングとルルは歩いて入らず、もう立っている) → 2 知らない人が画面の横から通常サイズで歩いて入る(4コマ・1コマごとに同じ量だけ進む)
 *       → 3 キングの前で止まる(足を閉じたコマ) → 4 正面を向く(正面の絵がある人だけ。無い人は足を閉じた横向きのままキングの方を向く=不足の印)
 *       → 5 そこで初めて吹き出し(メッセージ欄)が出る。文字が出るあいだ「ピロピロ」、▶を選ぶと「ピッ」(この登場の場面の中だけ)。
 * 絵: 場面の絵は今までどおり「行こうとしていた場所の場面」を写す(enc1220.js baseOf)。話し相手は、その場面の人の描き方(npcS)では出さず、ここで上に描く
 *     (場面の種類ごとの描き方に入れると、窓口・カウンターの場面で人が出ない・切れることがあった。ここは1か所で、どの場面でも同じ出方にする)。
 *     立てる場面: キングとルルの立つ位置が分かる場面(ok)。乗り物の席・ベルト・広間・窓口の特別な描き方の場面は土台にしない(enc1220.js が別の場面を選ぶ)。
 * 大きさ: 頭 = その場面のキングの頭 × D.fit(ほかの話し相手と同じ決まり)。素材の頭px(hd)との比で、最近傍のまま拡大縮小(ぼかさない)。
 *       歩いて入る人は、ふたりが正面向きで立つ場面(同じ床の線)では、全身も「画面に出ているキングの高さ × D.cap」まで(2026-12-25 キング「同じ大きさに直す」)。
 *       頭だけでそろえると、足の長い歩きの絵(1:2.1)は正面のキング(1:1.8)の約1.3倍の背になっていた。後ろ姿の場面は、奥に立つぶん小さい(D.dk)ので、もともとキングの約0.9倍。
 * 位置: キングの外側(ルルと反対側)から入り、キングのとなりで止まる。ふたりが後ろ姿の場面は、足もとをふたりの D.back px 奥・端から D.near px 以上(タスク254の決まり)。
 * 端末には何も残さない。 */
var WK1222=(function(){
 var D=/*WK1222DATA*/null,AWD=1536,BY={};
 (D&&D.w||[]).forEach(function(w){BY[w.k]=w});
 function now(){return (typeof performance!=='undefined'&&performance.now)?performance.now():Date.now()}
 function im(n){return artImg('npc/'+n+'.png')}
 function good(i){return !!(i&&!i.bad&&i.complete&&i.naturalWidth>0)}
 /* ---- この場面の絵に、歩いて入る人を立たせられるか ---- */
 function ok(c){
  if(!c||c.belt||c.seat||c.meal||c.stage||c.hall||c.tk)return false;
  if(c.dep){var K=c.dep.king,L=c.dep.lulu;return !!(K&&L&&typeof K.x==='number'&&typeof K.by==='number'&&typeof L.x==='number'&&!c.dep.ride&&!K.clipY)}
  return typeof c.king==='number'&&typeof c.lulu==='number'&&typeof c.base==='number'}
 /* キングの足もと・頭px・絵の幅(chat.js frArt の kHead と同じ決まり) */
 function geom(c){
  if(c.dep){var K=c.dep.king,L=c.dep.lulu,tk=K.n==='tk-king-back',k=K.h?K.h/(tk?229:114):1;
   return {kx:K.x,lx:L.x,by:K.by,head:(tk?108:54)*k,kw:K.w||Math.round((tk?136:68)*k),lw:L.w||Math.round((tk?131:66)*k),back:1}}
  var rm=(c.mode==='room'||c.cast==='room'||!!c.big2),k2=c.kh?c.kh/(rm?248:124):1;
  return {kx:c.king,lx:c.lulu,by:c.base,head:(rm?140:70)*k2,kw:Math.round((rm?150:76)*k2),lw:Math.round((rm?130:66)*k2),h:Math.round((rm?248:124)*k2),back:(c.booths||(c.npc&&c.npc.clip))?1:0}}   /* 窓口・カウンターの場面は、ふたりが後ろ姿で立つ(art.js wb253)→ 後ろ姿の場面の決まりで立つ */
 /* 場面の絵の設定から、話し相手の描き方(場面の種類ごと)を外す。「…」の決まった場所も外す(人の上に出す) */
 function strip(c){if(!c||c.wk1222)return c;c.wk1222=1;if(c.dep){c.dep.npcS={};c.dep.bubble=null}else{c.npcS={};c.npcP={};delete c.vbubble;(c.booths||[]).forEach(function(b){b.lead=false})}return c}   /* booths の lead=窓口の係官の「…」。話すのは歩いてきた人なので外す */
 /* ---- 歩く人をえらぶ(声の性別と同じ性別の絵。すぐ前と同じ人は避ける) ---- */
 var last='';
 function pick(g){var a=D.w.filter(function(w){return w.g===g});if(!a.length)a=D.w.slice();var b=a.filter(function(w){return w.k!==last});var w=(b.length?b:a)[Math.floor(Math.random()*(b.length?b:a).length)];last=w.k;return w.k}
 function preload(k){var w=BY[k];if(!w)return;w.f.forEach(im);if(w.front)im(w.front)}
 /* ---- 歩きの計画: どちらから入り、どこで止まり、何コマで着くか ---- */
 function plan(c,A){
  var g=geom(c),hd,sw,shh;
  if(A.k==='walk'){var w=BY[A.who];hd=w.hd;sw=w.w;shh=w.h}else{hd=A.hd||140;sw=A.w||150;shh=A.h||0}
  var fit=(A.k==='walk'?D.fit:D.fitfr)*(g.back?D.dk:1);   /* ふたりが後ろ姿の場面は D.back px 奥に立つ → 奥の人を手前のキングより大きく見せない(タスク237・253: 60〜150px 奥は 0.85倍まで) */
  var z=Math.round(g.head*fit/hd*1000)/1000;if(A.k==='walk'&&!g.back&&g.h&&shh)z=Math.min(z,Math.floor(g.h*D.cap/shh*1000)/1000);   /* 全身の上限。h=正面のキングの表示の高さ */
  var W=Math.round(sw*z),H=shh?Math.round(shh*z):0;
  var side=g.kx>=g.lx?1:-1,by=g.by-(g.back?D.back:0),fl=(typeof ARTFLOOR1228!=='undefined'&&(ARTFLOOR1228[c.bg]||[])[0])||0,x28=(typeof ARTWK1228!=='undefined'&&ARTWK1228[c.bg])||0;
  if(fl&&by<fl)by=Math.min(g.by,fl);   /* 2026-12-28(キング「浮いて見えます」): 足裏は背景の床の上(art.js の ARTFLOOR1228) */
  var kside=side,bw=Math.round(W*.38);   /* bw: 体の半分の幅(枠は頭の中心でそろえてあるので、左右に空きがある) */
  function stopAt(sd){var edge=sd===kside?g.kx:g.lx,ew=sd===kside?g.kw:g.lw,d=Math.round(ew/2+W*.44+D.pad);if(g.back)d=Math.max(d,D.near);return edge+sd*d}
  var xs=stopAt(side);
  if(xs+bw>AWD-6||xs-bw<6){side=-side;xs=stopAt(side)}   /* キングの外側に立つ場所が無い背景だけ、ルルの外側へ */
  if(x28){side=x28>=(g.kx+g.lx)/2?1:-1;xs=x28}   /* 2026-12-28: 机・ほかの人・水面・画面の端に重なる背景は、止まる場所を決めておく(art.js の ARTWK1228) */
  xs=Math.round(Math.max(6+bw,Math.min(AWD-6-bw,xs)));
  var P={k:A.k,who:A.who||'',png:A.png||'',z:z,W:W,H:H,side:side,xs:xs,by:by,back:g.back,n:0,ms:D.ms,step:0,off:0,dur:0,alt:A.alt||'',ahd:A.ahd||0};
  if(A.k==='walk'){
   var xo=side>0?AWD+Math.ceil(W/2)+4:-Math.ceil(W/2)-4,dist=Math.abs(xo-xs),step=Math.max(4,Math.round(D.step*H)),n=Math.ceil(dist/step),ms=D.ms;
   if(n*ms>D.max){ms=D.fast;step=Math.max(step,Math.min(Math.round(D.smax*H),Math.ceil(dist/Math.floor(D.max/ms))));n=Math.ceil(dist/step)}
   P.n=n;P.ms=ms;P.step=step;P.off=(n%2)?0:1;P.dur=n*ms}   /* off: 着いたコマ(n)が「足を閉じたコマ」(2・4コマ目)になるように */
  return P}
 /* 経過時間(ms)→ いまの形。st: 'walk'(歩いている)・'stop'(止まった・横向き)・'front'(正面) */
 function pose(P,el){
  if(P.k!=='walk')return {st:'front',x:P.xs,f:-1};
  var i=Math.floor(el/P.ms);
  if(i<P.n)return {st:'walk',x:P.xs+P.side*(P.n-i)*P.step,f:(i+P.off)%4,i:i};
  return {st:(el>=P.dur+D.turn&&BY[P.who].front)?'front':'stop',x:P.xs,f:(P.n+P.off)%4,i:P.n}}
 /* ---- 描く(ARTframe のあと。場面の絵の上に重ねる) ---- */
 function flipDraw(img,cx,by,h,flip){var w=Math.round(img.naturalWidth*h/img.naturalHeight),x=Math.round(cx-w/2),y=Math.round(by-h);
  ca.imageSmoothingEnabled=false;if(flip){ca.save();ca.translate(x+w,y);ca.scale(-1,1);ca.drawImage(img,0,0,w,h);ca.restore()}else ca.drawImage(img,x,y,w,h)}
 function draw(S){
  var P=S&&S.wk1222;if(!P||P.t0==null||!S.d||!S.d.wk1222)return;
  var el=now()-P.t0,q=pose(P,el),img,h,flip=false,bob=0;
  if(P.k==='walk'){var w=BY[P.who];
   if(q.st==='front'){img=im(w.front);h=Math.round(img.naturalHeight*(P.z*w.hd/(w.fhd||w.hd)))}
   else{img=im(w.f[q.f]);h=P.H;flip=P.side>0}   /* 素材は右向き。右から入る(左へ歩く)ときは左右反転。止まったあとも同じ向き=キングの方を向く */
   if(!good(img)){img=im(w.f[1]);h=P.H;flip=P.side>0}
   if(!good(img)&&img.bad&&P.alt){img=im(P.alt);flip=false;q={st:'front',x:P.xs,f:-1};h=good(img)?Math.round(img.naturalHeight*P.z*w.hd/(P.ahd||w.hd)):0}}   /* 保険: 歩きの絵が読めないときは、仮の絵(enc1220_data.TEMP_ART)で止まる位置に立って出る(いない人が話す形にしない) */
  else{img=im(P.png);h=good(img)?Math.round(img.naturalHeight*P.z):0}
  if(!good(img))return;
  if(q.st!=='walk'&&typeof SAYN240==='function'&&SAYN240())bob=Math.floor(t*6)%2?-3:0;   /* 話すあいだ小さくうなずく(ほかの話し相手と同じ) */
  var sw=Math.round(P.W*.62);if(P.back&&typeof artShadowP==='function')artShadowP(q.x,P.by,sw);else artShadow(q.x,P.by,Math.round(sw/2));
  flipDraw(img,q.x,P.by+bob,h,flip);
  P.last={st:q.st,x:q.x,f:q.f,i:q.i,h:h,flip:flip,el:el};
  if(q.st!=='walk'&&typeof SAYN240==='function'&&SAYN240())artBubble(q.x+Math.round(P.W*.3)*(P.side>0?-1:1)-(P.side>0?20:0),P.by-h-18)}
 /* ---- 音(コードで作る。録音なし)。文字の「ピロピロ」・▶の「ピッ」・メッセージの着信。高い音(約3.5kHz超)は入れない・小さめ ---- */
 var SND={txt:[988,1319],pik:1319,msg:[784,1047]};
 function beep(f,d,v,dl){try{if(typeof Snd==='undefined'||!Snd.fxp)return;Snd.fxp(function(a,out){var x=a.createOscillator(),g=a.createGain(),t0=a.currentTime+.01+(dl||0);x.type='square';x.frequency.setValueAtTime(f,t0);
   g.gain.setValueAtTime(.0001,t0);g.gain.exponentialRampToValueAtTime(v,t0+.004);g.gain.exponentialRampToValueAtTime(.0001,t0+d);x.connect(g);g.connect(out);x.start(t0);x.stop(t0+d+.03)})}catch(e){}}
 var LOG=[];function note(k){LOG.push(k);if(LOG.length>400)LOG.shift()}
 function pik(){note('pik');beep(SND.pik,.07,.03)}
 function ring(){note('msg');beep(SND.msg[0],.09,.035);beep(SND.msg[1],.14,.035,.1)}
 var tyT=null;
 function tyStop(){if(tyT){clearInterval(tyT);tyT=null}}
 function tyStart(len){tyStop();if(!(len>0))return;var n=0,sid=G.sid,max=Math.ceil(len*26/78);   /* 文字は 26ms に1字(typeText)。3字に1回、高さを交互に */
  tyT=setInterval(function(){if(G.sid!==sid||n>=max){tyStop();return}note('txt');beep(SND.txt[n%2],.03,.016);n++},78)}
 function on(S){S=S||G.scene;return !!(S&&S.d&&S.d.wk1222&&G.view==='scene')}
 /* ---- 吹き出し(メッセージ欄)は、止まるまで出さない ---- */
 var CSS='body.wk1222in #msg,body.wk1222in #panel{visibility:hidden}'
  +'#wk1222m{position:fixed;inset:0;z-index:8800;display:flex;align-items:flex-start;justify-content:center;padding:56px 12px 0;background:rgba(10,14,28,.28);font-family:inherit}'
  +'#wk1222m .c{width:100%;max-width:366px;background:#05070f;color:#fff;border:5px double #f4f1e8;border-radius:6px;padding:10px 12px 12px;box-shadow:0 4px 0 rgba(0,0,0,.4)}'
  +'#wk1222m .h{display:flex;align-items:center;gap:10px;margin-bottom:8px}#wk1222m .av{width:44px;height:44px;border-radius:50%;background:#fff center top/150% no-repeat;border:2px solid #fff;flex:none;image-rendering:pixelated}'
  +'#wk1222m .nm{font-weight:800;font-size:16px;color:#ffc72c}#wk1222m .tx{font-size:18px;font-weight:800;line-height:1.45;min-height:2.9em;word-break:break-word}'
  +'#wk1222m .dqbox{margin-top:10px}#wk1222m[hidden]{display:none}';
 function css(){if(document.getElementById('wk1222css'))return;var s=document.createElement('style');s.id='wk1222css';s.textContent=CSS;document.head.appendChild(s)}
 function hide(v){try{document.body.classList.toggle('wk1222in',!!v)}catch(e){}}
 var safeT=null;
 function enter(S,ss0){
  var d=S.d,A=d.wk1222,id=null,c=null;
  try{id=artIdFor(S);c=id&&ART[id]}catch(e){c=null}
  if(!c||!ok(c))return false;
  css();clearPanel();if(d.story)applyCtx(S.turns[0].ctx);setMsgInstant('','');try{$m('tapHint').textContent=''}catch(e){}
  if(d.fx&&typeof evFx==='function')evFx(d.fx);
  S.artT0=-100;   /* 通常の場面のまま: キングとルルは歩いて入らない(もう立っている) */
  var P=plan(c,A);S.wk1222=P;hide(true);
  clearTimeout(safeT);safeT=setTimeout(function(){hide(false)},9000);   /* 保険: 何があっても吹き出しは戻す */
  var sid=G.sid,t00=now(),imgs=A.k==='walk'?BY[A.who].f.map(im):[im(A.png)];
  function go(){if(G.sid!==sid)return;P.t0=now();
   later(P.dur+(A.k==='walk'?D.turn+D.after:D.after+200),function(){hide(false);clearTimeout(safeT);if(d.auto)playInter(-1,npcTurn);else ss0()})}   /* 自動で始まる場面(出来事)はそのまま相手の番へ。ふつうの場面は、いつもの始まり方(GO！の決まりもそのまま) */
  (function wait(){if(G.sid!==sid)return;if(imgs.every(good)||imgs.some(function(i){return i.bad})||now()-t00>1500)go();else setTimeout(wait,40)})();
  return true}
 /* ---- 友達からの「会おう」のメッセージ(友達の再登場の前置き)。英語だけ。▶を選ぶ(またはタップ)と会いに行く ---- */
 function meetMsg(name,png,done){
  css();var used=false,o=document.createElement('div');o.id='wk1222m';o.setAttribute('role','dialog');
  var c=document.createElement('div');c.className='c';var h=document.createElement('div');h.className='h';
  var av=document.createElement('div');av.className='av';try{if(png)av.style.backgroundImage='url('+(typeof ARTBASE!=='undefined'?ARTBASE:'../assets/art/')+'npc/'+png+'.png)'}catch(e){}
  var nm=document.createElement('div');nm.className='nm';nm.textContent='\u2709 '+name;h.appendChild(av);h.appendChild(nm);c.appendChild(h);
  var tx=document.createElement('div');tx.className='tx';c.appendChild(tx);
  var box=document.createElement('div');box.className='dqbox';var b=document.createElement('button');b.className='dq sel';b.type='button';
  var cur=document.createElement('span');cur.className='cur';cur.textContent='\u25B6';var lb=document.createElement('span');lb.textContent=D.ok;b.appendChild(cur);b.appendChild(lb);box.appendChild(b);box.style.display='none';c.appendChild(box);
  o.appendChild(c);document.body.appendChild(o);
  var text=D.msg[Math.floor(Math.random()*D.msg.length)].replace('%s',name),i=0,n=0;ring();
  var tm=setInterval(function(){i++;tx.textContent=text.slice(0,i);if(i%3===0){note('txt');beep(SND.txt[n++%2],.03,.016)}if(i>=text.length){clearInterval(tm);box.style.display='';try{b.focus()}catch(e){}}},26);
  function fin(){if(used)return;used=true;clearInterval(tm);document.removeEventListener('keydown',kd,true);pik();try{o.remove()}catch(e){}setTimeout(done,160)}
  function kd(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();if(i>=text.length)fin();else{i=text.length-1}}}
  b.addEventListener('click',fin);document.addEventListener('keydown',kd,true);
  return {text:text,fin:fin}}
 function init(){
  if(!D||typeof ARTframe!=='function'||typeof startScene!=='function')return;
  var ss0=startScene;startScene=function(){hide(false);tyStop();var S=G.scene;
   /* 地元のカフェの雑談・フリートークの相手(話者 st_<国>): 絵が無く声だけだった(いない人が話す形) → 同じ性別の人が歩いてきて話す */
   try{if(S&&S.d&&S.d.stalk&&D.st&&D.st[S.d.sp]&&!(S.d.wk1222&&S.d.wk1222.k!=='walk')){var wk=pick(D.st[S.d.sp]);preload(wk);S.d.wk1222={k:'walk',who:wk}}}catch(e){}
   try{if(S&&S.d&&S.d.wk1222&&enter(S,ss0))return}catch(e){hide(false)}return ss0.apply(this,arguments)};
  if(typeof showMap==='function'){var sm0=showMap;showMap=function(){hide(false);tyStop();return sm0.apply(this,arguments)}}
  if(typeof typeText==='function'){var tt0=typeText;typeText=function(text){try{if(on())tyStart(String(text==null?'':text).length)}catch(e){}return tt0.apply(this,arguments)}}
  if(typeof evPick==='function'){var ep0=evPick;evPick=function(){try{if(on()&&G.phase==='opts'){tyStop();pik()}}catch(e){}return ep0.apply(this,arguments)}}
  }
 return {init:init,draw:draw,ok:ok,geom:geom,strip:strip,pick:pick,plan:plan,pose:pose,preload:preload,meetMsg:meetMsg,on:on,log:function(){return LOG.slice()},_D:function(){return D},_snd:SND}})();
