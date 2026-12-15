/* ===== タスク240: 話している人が分かる見せ方(キング 2026-12-15「文字だけの会話は誰が喋っているか分かる形にする。名前札だけに頼らず、
   喋っているキャラを明るく・少し動かし、相手を暗くする。吹き出しの色分けも含めて全場面でそろえる」) =====
   ・話している人は、メッセージ欄の名前札から決める(全場面共通。Lulu=ルル / King=キング / 空=語り(だれも光らせない) / それ以外=話し相手)。
     名前札を書く道がいろいろあっても同じになるよう、typeText・setMsgInstant に加えて、毎コマ名前札の変化も見る。
   ・自分の番(カンペ・選択肢・見本の音声)は、キングが話す人。
   ・明るさ: 話す人のまわりだけ明るいまま、ほかを TK240.dim の濃さで暗くする(やわらかいふち)。切りかえは TK240.fade 秒でなめらかに。
   ・動き: 声のある行は今までどおり(声のあいだ上下にゆれて「…」)。文字だけの行も、読む時間(TK240.readMs)のあいだ同じ動きと「…」を出す。
   ・色分け: メッセージ欄のわくと名前札を、話す人の色にする(TK240.col)。ルルの色は話者ハイライト(タスク172)と同じ黄色。
   数値の決定値はここ1か所(恒常テスト test_task240.py が見る)。 */
var TK240={dim:.45,fade:.18,inner:.72,outer:1.18,readMs:[600,80,9000],bobArt:6,bobPx:2,
 col:{lulu:'#ffe600',king:'#7cc8ff',npc:'#ffa463'},kingPh:['cue','sample','opts','retry']};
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
function focusW240(){var p=typeof G!=='undefined'&&G?G.phase:'';if(TK240.kingPh.indexOf(p)>=0)return 'king';return TALK240.w}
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
