
/* ===== タスク244(キング 2026-12-15) =====
   (2)「「マップにもどる」ボタンは日本語の文字をやめ、地図のマークや記号だけにしてください。全場面でそろえてください。」
      場面の左上のボタン(239)と、ホテルのロビー・賢者の広間のメニューの「マップに もどる」を、同じ地図の絵(MAP244_SVG)だけにする。
      読み上げ用の名前(マップにもどる)は残す。押したときの動き(今いる都市の地図にもどる)は変えない。
   (4)「紫色で聞き返された単語は、次の発音場面でその単語だけを画面のどこかに出し、発音記号も添えてください。口の形を作りやすくするためです。例：slowly が何度やっても通らなかった。」
      ・相手が紫の文字で聞き返したとき(onClarify)、言うはずだった単語(例 slowly)を覚える。
        紫の文字は「聞こえてしまった単語」なので、出すのは言うはずだった単語(119 の tgt)。
      ・次の自分の番(showCue)から、舞台の右上に その単語と発音記号(例 /ˈsloʊli/)を出す。聞き返されたその番には出さない。
      ・出しつづけるのは、聞き返された場面のつづきと、その次の発音のある場面の終わりまで。その場面が終わったら消える。
      ・同時に出すのは新しい順に3語まで。文字は英語の単語と発音記号だけ(日本語の説明は出さない)。押しても何も起きない(場面のタップのじゃまをしない)。
      ・保存はしない(このページの中だけ。保存キー・保存の記録は増やさない)。
      ・発音記号は cmudict(211 と同じ ipa.py)から、このページの自分の番の文に出る単語の分を build.py が作る(CLW244_IPA)。無い単語は場面の単語表・合宿の辞書(ipaOf)を見る。 */
var MAP244_SVG=/*MAP244SVG*/'';   /* 絵は tour-src/map244.svg(build.py が入れる) */
function map244Item(b){   /* ロビー・賢者の広間のメニュー(hubMenu)の「マップに もどる」の行を、地図の絵だけにする */
 if(!b)return;b.classList.add('map244');b.setAttribute('aria-label','マップにもどる');
 var s=b.querySelectorAll('span');if(s.length>1)s[1].innerHTML=MAP244_SVG}
var CLW244={q:[],box:null,max:3};
var CLW244_IPA=/*CLW244IPA*/{};
function clw244Ipa(w){var k=String(w||'').toLowerCase().replace(/[^a-z']/g,'');if(!k)return '';
 if(CLW244_IPA[k])return '/'+CLW244_IPA[k]+'/';var v='';try{v=ipaOf(k)}catch(e){}return v||''}
function clw244Add(tgt){
 var w=String(tgt||'').toLowerCase().replace(/[^a-z']/g,'');if(!w||!G.scene)return;
 CLW244.q=CLW244.q.filter(function(x){return x.w!==w});
 CLW244.q.unshift({w:w,ip:clw244Ipa(w),s:G.scene,ti:G.ti,nxt:null})}
function clw244Hide(){if(CLW244.box){CLW244.box.hidden=true;CLW244.box.textContent=''}}
function clw244Vis(){var S=G.scene;if(!S||G.camp||G.view!=='scene')return [];
 return CLW244.q.filter(function(x){return !(x.s===S&&x.ti===G.ti)}).slice(0,CLW244.max)}
function clw244Show(){
 var L=clw244Vis();if(!L.length){clw244Hide();return}
 L.forEach(function(x){if(x.s!==G.scene)x.nxt=G.scene});   /* 聞き返された場面のあとで、いま出している場面=「次の発音場面」。これが終わったら消える */
 var st=document.querySelector('#sceneView .stage');if(!st)return;
 var b=CLW244.box;if(!b||b.parentNode!==st){b=document.createElement('div');b.className='clw244';b.setAttribute('role','note');b.setAttribute('aria-label','聞き返された単語');st.appendChild(b);CLW244.box=b}
 b.textContent='';
 L.forEach(function(x){var it=document.createElement('div');it.className='it';
  var wd=document.createElement('b');wd.setAttribute('lang','en');wd.textContent=x.w;it.appendChild(wd);
  if(x.ip){var ip=document.createElement('span');ip.className='ip';ip.textContent=x.ip;it.appendChild(ip)}
  b.appendChild(it)});
 b.hidden=false}
function clw244Done(S){   /* 場面が終わった: その場面を「次の発音場面」として出していた単語は消す */
 if(S)CLW244.q=CLW244.q.filter(function(x){return x.nxt!==S});clw244Hide()}
var __oc244=onClarify;onClarify=function(heard,tgt,T){try{clw244Add(tgt)}catch(e){}return __oc244.apply(this,arguments)};
var __sc244=showCue;showCue=function(){var r=__sc244.apply(this,arguments);try{clw244Show()}catch(e){}return r};
var __fs244=finishScene;finishScene=function(){try{clw244Done(G.scene)}catch(e){}return __fs244.apply(this,arguments)};
var __sm244=showMap;showMap=function(){try{clw244Hide()}catch(e){}return __sm244.apply(this,arguments)};
var __sv244=startVid;startVid=function(){try{clw244Hide()}catch(e){}return __sv244.apply(this,arguments)};
if(typeof enterHub==='function'){var __eh244=enterHub;enterHub=function(){try{clw244Hide()}catch(e){}return __eh244.apply(this,arguments)}}
