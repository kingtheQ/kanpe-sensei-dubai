/* ===== タスク240: 話している人が分かる見せ方(キング 2026-12-15「文字だけの会話は誰が喋っているか分かる形にする。名前札だけに頼らず、
   喋っているキャラを明るく・少し動かし、相手を暗くする。吹き出しの色分けも含めて全場面でそろえる」) =====
   ・話している人は、メッセージ欄の名前札から決める(全場面共通。Lulu=ルル / King=キング / 空=語り(だれも光らせない) / それ以外=話し相手)。
     名前札を書く道がいろいろあっても同じになるよう、typeText・setMsgInstant に加えて、毎コマ名前札の変化も見る。
   ・自分の番(カンペ・選択肢・見本の音声)は、キングが話す人。
   ・明るさ: 話す人のまわりだけ明るいまま、ほかを TK240.dim の濃さで暗くする(やわらかいふち)。※タスク245: キングとルルだけの会話の場面に限る(下の others245)。切りかえは TK240.fade 秒でなめらかに。
   ・動き: 声のある行は今までどおり(声のあいだ上下にゆれて「…」)。文字だけの行も、読む時間(TK240.readMs)のあいだ同じ動きと「…」を出す。
   ・色分け: メッセージ欄のわくと名前札を、話す人の色にする(TK240.col)。ルルの色は話者ハイライト(タスク172)と同じ黄色。
   数値の決定値はここ1か所(恒常テスト test_task240.py が見る)。 */
var TK240={dim:.45,fade:.18,inner:.72,outer:1.18,readMs:[600,80,9000],bobArt:6,bobPx:2,
 col:{lulu:'#ffe600',king:'#7cc8ff',npc:'#ffa463'},kingPh:['cue','sample','opts','retry'],dimOn:0};
/* タスク253(キング 2026-12-16 実機「ナイロビの部屋の無言会話で、ルルの番に部屋が暗くなり、キングの番に明るくなる。ロヴァニエミのベッド会話のように暗転なしが正解」):
   話者が変わっても画面の明るさは変えない。dimOn が 0 のあいだ(いま)は、どの場面でも暗くしない(暗さ TALK240.a は 0 のまま・dimPaint240 は何も描かない)。
   タスク245の暗くする表示は、キングとルルだけの場面(ナイロビのホテルの部屋・プール・閉まっているバー・エンディングほか全14ページで計11場面)で
   部屋全体の暗転として出ていたため、同じ仕組みごと止めた。話す人の色分け(わく・名前札)・小さな動き・▼送りは残す。恒常テスト test_nodim253.py。 */
var TALK240={w:null,t0:0,len:0,lastWho:null,a:0,ts:0,box:null};
function talkKind240(w){var s=String(w==null?'':w).replace(/\s+/g,' ').trim();if(!s)return null;var l=s.toLowerCase();
 if(l==='lulu'||s==='ルル')return 'lulu';if(l==='king'||s==='キング')return 'king';return 'npc'}
function talkNow240(){return (typeof performance!=='undefined'&&performance.now)?performance.now():Date.now()}
function talk240(text,w){
 var k=talkKind240(w);TALK240.w=k;TALK240.t0=talkNow240();TALK240.len=String(text==null?'':text).length;TALK240.lastWho=String(w==null?'':w);
 try{var m=document.getElementById('msg');if(m&&m.classList){m.classList.remove('t240-lulu','t240-king','t240-npc');if(k)m.classList.add('t240-'+k)}}catch(e){}}
/* 名前札が別の道で書きかえられたとき(カラオケ・旅の1枚の画面など)も追いつく。毎コマ呼ぶ */
function talkPoll240(){try{var e=document.getElementById('who');if(!e)return;var w=String(e.textContent||'');if(w!==TALK240.lastWho){var mt=document.getElementById('msgText');talk240(mt?mt.textContent:'',w)}}catch(e){}}
function readMs240(){var R=TK240.readMs;return Math.min(R[2],R[0]+TALK240.len*R[1])}
/* 文字だけの行を読んでいるあいだ(声のある行は spSay が受け持つ) */
function txt240(){return !!TALK240.w&&(talkNow240()-TALK240.t0)<readMs240()}
/* ===== タスク245(キング 2026-12-15「会話で話していない人を暗くする表示は、キングとルルの文字だけの会話のときだけにする。
   スタッフなど他の人が話す場面では、背景や他の人を暗転させない。全場面を確認して直す」) =====
   暗くするのは、その場面で話す人がキングとルルだけのときだけ。場面の中にほかの人(スタッフ・先生・賢者・客・歌手・アナウンス・電話の声など)が
   1人でも話すなら、その場面のあいだは誰の番でも(ルルの合いの手・キングのカンペの番も)暗くしない。
   「ほかの人が話す場面」の見分け(どれか1つでも当てはまれば暗くしない):
    1 話し相手(speaker)がいる  2 場面の台本の番(turns)に、キングとルル以外の話し手(ctx.sp / cx.sp。アナウンスのように札だけの相手は札 who)がいる
    3 場面のデータの台詞の表(lines・after など)に、キングとルル以外の話し手(w / who)がいる。呼びかけ(call・notice)も同じ
    4 その場面でキングとルル以外の名前札が一度でも出た
   一度ほかの人が話す場面と分かったら、その場面(G.sid)のあいだずっとそのまま。
   色分け(わく・名前札)・話す人の小さな動き・▼送り(タスク240)はそのまま。 */
function self245(w){var s=String(w==null?'':w).replace(/\s+/g,' ').trim().toLowerCase();return s===''||s==='lulu'||s==='king'||s==='ルル'||s==='キング'}
function scan245(S){
 var d=(S&&S.d)||{},i,k,v,x,T;
 if(d.sp&&!self245(d.sp))return true;
 for(i=0;S&&S.turns&&i<S.turns.length;i++){T=S.turns[i];if(!T)continue;
  if(T.ctx&&T.ctx.sp&&!self245(T.ctx.sp))return true;if(T.cx&&T.cx.sp&&!self245(T.cx.sp))return true;
  if(T.npc&&String(T.npc).trim()){var sp0=T.cx&&T.cx.sp?T.cx.sp:(T.ctx?T.ctx.sp:null),w0=T.cx&&T.cx.who?T.cx.who:(T.ctx?T.ctx.who:d.who);if(!(sp0&&self245(sp0))&&!self245(w0))return true}}   /* 話し手の札だけの相手(アナウンス・電話の声など sp が空) */
 for(k in d){if(!Object.prototype.hasOwnProperty.call(d,k)||k==='who')continue;v=d[k];
  if(Array.isArray(v)){for(i=0;i<v.length;i++){x=v[i];if(!x||typeof x!=='object'||Array.isArray(x))continue;
    if(typeof x.w==='string'&&!self245(x.w))return true;if(typeof x.who==='string'&&('en' in x||'n' in x||'t' in x)&&!self245(x.who))return true}}
  else if(v&&typeof v==='object'&&typeof v.who==='string'&&'en' in v&&!self245(v.who))return true}
 return false}
function others245(){
 try{var S=typeof G!=='undefined'&&G?G.scene:null,sid=typeof G!=='undefined'&&G?G.sid:0;
  if(!S)return !!speaker||TALK240.w==='npc';
  if(S.o245sid!==sid){S.o245sid=sid;S.o245=false;try{S.o245=scan245(S)}catch(e){S.o245=false}}
  if(!S.o245&&(speaker||TALK240.w==='npc'))S.o245=true;
  return !!S.o245}catch(e){return false}}
function focusW240(){if(others245())return null;var p=typeof G!=='undefined'&&G?G.phase:'';if(TK240.kingPh.indexOf(p)>=0)return 'king';return TALK240.w}
/* 話し相手の「…」とゆれ(art.js・ドットの drawFront が使う)。声があるときは今までどおり spSay */
function SAYN240(){return !!spSay||(TALK240.w==='npc'&&txt240())}
/* ルルの「…」とゆれ */
function SAYL240(){return (!!luTalk&&!!spSay)||(TALK240.w==='lulu'&&txt240())}
/* キングのゆれ(文字だけの行を読むあいだ)。px=1コマの大きさ */
function kbob240(px){return (TALK240.w==='king'&&txt240()&&Math.floor(t*6)%2)?-(px||TK240.bobArt):0}
/* ---- 暗くする板: 話す人の箱 b={x:足もとの中心, by:足もとの高さ, w:幅, h:高さ} のまわりだけ明るいまま、ほかを暗く ---- */
function dimPaint240(g,W,H,b,a){
 if(!(a>.003))return;
 if(!b){g.save();g.globalAlpha=1;g.fillStyle='rgba(5,7,15,'+a.toFixed(3)+')';g.fillRect(0,0,W,H);g.restore();return}
 var cx=b.x,cy=b.by-b.h*.5,rx=Math.max(b.w*.62,b.h*.22),ry=b.h*.62,sy=ry/rx;
 g.save();g.globalAlpha=1;g.translate(cx,cy);g.scale(1,sy);
 var gr=g.createRadialGradient(0,0,rx*TK240.inner,0,0,rx*TK240.outer);gr.addColorStop(0,'rgba(5,7,15,0)');gr.addColorStop(1,'rgba(5,7,15,'+a.toFixed(3)+')');
 g.fillStyle=gr;g.fillRect(-cx,-cy/sy,W,H/sy);g.restore()}
/* 毎コマ: 濃さを目標へなめらかに近づける。話す人がいて、その人の場所が分かるときだけ暗くする */
function focusAlpha240(b){var n=talkNow240(),dt=Math.min(.1,Math.max(0,(n-(TALK240.ts||n))/1000));TALK240.ts=n;
 if(!TK240.dimOn){TALK240.a=0;return 0}   /* タスク253: 話者が変わっても明るさは変えない */
 if(!b&&others245()){TALK240.a=0;return 0}   /* タスク245: ほかの人が話す場面は、前の場面の暗さも残さず、すぐ明るいまま */

 var tg=b?TK240.dim:0,k=Math.min(1,dt/Math.max(.01,TK240.fade));TALK240.a+=(tg-TALK240.a)*k;if(Math.abs(tg-TALK240.a)<.004)TALK240.a=tg;return TALK240.a}
/* 絵の無い場面(ドットの画面 320×150。ロヴァニエミのドットの場所など)。drawFront のあとに呼ぶ */
function focus240px(){
 talkPoll240();var w=focusW240(),b=null;
 try{
  if(w==='lulu'&&OUT.lvis){var bm=OUT.lulu==='abaya'?BUDDYAB:BUDDYMAP;b={x:24+OUT.ldx+bm[0].length*2,by:147+OUT.ldy,w:bm[0].length*4,h:bm.length*4}}
  else if(w==='king'&&OUT.hvis){var hm=OUT.hero==='kandura'?HKMAP:HEROMAP;b={x:76+OUT.hdx+hm[0].length*2,by:147+OUT.hdy,w:hm[0].length*4,h:hm.length*4}}
  else if(w==='npc'&&speaker&&!speaker.ghost&&speaker.m&&!(G.scene&&G.scene.anim)){var pm=speaker.m[0][0],n=speaker.m.length,bx=(n>1?150:206)+spX;
   var pi=speaker.png&&typeof artImg==='function'?artImg('npc/'+speaker.png+'.png'):null;
   if(pi&&!pi.bad&&typeof artOKimg==='function'&&artOKimg(pi))b={x:(speaker.pcx!=null?speaker.pcx:228)+spX,by:speaker.pby!=null?speaker.pby:147,w:pi.naturalWidth,h:pi.naturalHeight};
   else b={x:bx+pm[0].length*2+(n>1?26:0),by:147,w:pm[0].length*4*(n>1?2:1),h:pm.length*4}}
 }catch(e){b=null}
 var a=focusAlpha240(b);if(b||a>.003)dimPaint240(c,VW,VH,b||TALK240.box,a);if(b)TALK240.box=b}
/* メッセージ欄の色分け(全ページ同じ) */
(function(){try{var C=TK240.col,css='',k;for(k in C){css+='#msg.t240-'+k+'{border-color:'+C[k]+'}#msg.t240-'+k+' .who{background:'+C[k]+';border-color:'+C[k]+';color:#05070f}'}
 var s=document.createElement('style');s.id='talk240css';s.textContent=css;(document.head||document.documentElement).appendChild(s)}catch(e){}})();
/* ---- つなぎ: 名前札を書く道(typeText・setMsgInstant)で話す人を決める。ドットの画面(drawFront)は、文字だけの行も声の行と同じ「…」とゆれにし、最後に暗くする ---- */
(function(){
 var tt=typeText;typeText=function(text,cb){try{talk240(text,document.getElementById('who')?document.getElementById('who').textContent:'')}catch(e){}return tt.apply(this,arguments)};
 var si=setMsgInstant;setMsgInstant=function(text,w){var r=si.apply(this,arguments);talk240(text,w);return r};
 var df=drawFront;drawFront=function(){
  talkPoll240();var s0=spSay,l0=luTalk,h0=OUT.hdy,tl=TALK240.w==='lulu'&&txt240(),tn=TALK240.w==='npc'&&txt240();
  if(tl){luTalk=true;spSay=true}else if(tn){spSay=true;luTalk=false}
  OUT.hdy=h0+kbob240(TK240.bobPx);
  try{df.apply(this,arguments)}finally{spSay=s0;luTalk=l0;OUT.hdy=h0}
  if(!(G.scene&&G.scene.anim))focus240px()}})();
