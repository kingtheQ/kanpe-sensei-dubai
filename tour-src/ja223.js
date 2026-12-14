/* ===== タスク223(キング指摘 2026-12-14): 羽田(日本)とチケット窓口では、スタッフが日本語で話す =====
   ・場面の ja=1(ja223.py が付ける。窓口の前の旅のメモ win_memo は window.js)。スタッフの台詞はデータの時点で日本語。声は azvoice.js の AZV.jaLine(日本語の Azure の声・機械の読み上げにはしない)。
   ・聞き返し・相槌も日本語にする(英語の「Sorry, one more time?」「Okay.」を混ぜない)。キングの番(カンペ)は短い英語のまま。
   ・耳学モードでも、日本語のスタッフの台詞は隠さない(英語の聞き取りの練習ではないので)。
   ・ルルの合いの手(T.lu)は文字だけ(声なし)。スタッフの台詞を読み終わったら、メッセージ枠の下に「ルル」の札つきで出す。券で変わる合いの手は {star, ow}。 */
function ja223On(){try{return !!(G.scene&&G.scene.d&&G.scene.d.ja&&!G.camp)}catch(e){return false}}
var RETRYJA=['すみません、もう一度お願いします。','もう一度、言っていただけますか。','すみません、もう一度だけお願いします。'];
var THANKSJA=['はい。','かしこまりました。','承知しました。','ありがとうございます。'];
var ACKJA_LAST='';
/* 発音のあとのスタッフの相槌(日本語)。次のスタッフの台詞が同じ言葉で始まるときは省く(141・143 と同じ考え) */
function ja223Ack(){
 G.ack=null;
 var S=G.scene,T=S&&S.turns&&S.turns[G.ti],N=S&&S.turns&&S.turns[G.ti+1],nx=(T&&T.rep&&T.rep.n)||(N&&N.npc)||'';
 var c=THANKSJA.filter(function(a){var k=a.replace(/。$/,'');return a!==ACKJA_LAST&&String(nx).indexOf(k)!==0});
 if(THANKSJA.some(function(a){return String(nx).indexOf(a.replace(/。$/,''))===0}))return '';
 if(!c.length)return '';
 var a=c[Math.floor(Math.random()*c.length)];ACKJA_LAST=a;return a}
function ja223Clar(heard){return 'すみません、'+heard+' ですか？'}
/* いまの券(羽田では save.ticket。窓口では選んだ券 save.win.tk) */
function ja223Tk(){try{if(save.ticket==='ow'||save.ticket==='star')return save.ticket;var W=save.win;return W&&W.tk==='ow'?'ow':'star'}catch(e){return 'star'}}
function ja223LuText(T){var L=T&&T.lu;if(!L)return '';if(typeof L==='string')return L;return L[ja223Tk()]||''}
function ja223Css(){
 if(document.getElementById('lu223css'))return;var st=document.createElement('style');st.id='lu223css';
 st.textContent='.lu223{margin:6px 0 0;padding:4px 8px;border-left:4px solid #136a5e;background:rgba(19,106,94,.08);color:#136a5e;font-weight:800;font-size:clamp(13px,3.8vw,16px);line-height:1.4}'
  +'.lu223 b{display:inline-block;margin-right:6px;font-size:11px;letter-spacing:.12em}';
 document.head.appendChild(st)}
function ja223LuClear(){try{var e=document.getElementById('lu223');if(e)e.remove()}catch(e){}}
function ja223Lu(T){
 ja223LuClear();var t=ja223LuText(T);if(!t)return;
 try{ja223Css();var p=el('p','lu223');p.id='lu223';p.setAttribute('lang','ja');p.appendChild(el('b','','ルル'));p.appendChild(document.createTextNode(t));
  var m=$m('msgText');if(m&&m.parentNode)m.parentNode.insertBefore(p,m.nextSibling)}catch(e){}}   /* 声は出さない(say を呼ばない) */
