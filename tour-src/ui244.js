
/* ===== タスク244(キング 2026-12-15) =====
   (2)「「マップにもどる」ボタンは日本語の文字をやめ、地図のマークや記号だけにしてください。全場面でそろえてください。」
      場面の左上のボタン(239)と、ホテルのロビー・賢者の広間のメニューの「マップに もどる」を、同じ地図の絵(MAP244_SVG)だけにする。
      読み上げ用の名前(マップにもどる)は残す。押したときの動き(今いる都市の地図にもどる)は変えない。
   (4)「紫色で聞き返された単語は、次の発音場面でその単語だけを画面のどこかに出し、発音記号も添えてください。口の形を作りやすくするためです。例：slowly が何度やっても通らなかった。」
      ↓ キングの実機確認で出し方を変えた(2026-12-15「今は右上に小さく出て目立たず、時間差で出るので、実際に発音するときには出ていない。」)
      ・相手が紫で聞き返したその場面で、聞き返しの文字の右隣に、大きめに出す(メッセージ枠の中。紫の文字の右)。
        出すのは言うはずだった単語(119 の tgt。紫の文字は「聞こえてしまった単語」)と発音記号(例 slowly /ˈsloʊli/)。
      ・言い直す番(retry)でも、同じ場所に出したまま。発音するときに見える。
      ・同じ会話の中で別の単語を聞き返されたら、前のカードは消えて新しい単語のカードに入れ替わる(カードはいつも1枚)。
      ↓ キングの実機確認でさらに変えた(2026-12-15「文章が変わるたびに動くのをやめ、右側に固定。その単語の文章を読み終わったら消す。ずっと出しておかない」)
      ・場所は枠の右端の決まった列(幅は枠の46%。本文の長さ・文章が変わっても動かない)。上そろえ。
      ・消えるとき: その単語を言うはずだった番を読み終えたとき(発音が通った onPass・ルルが代わりに言って進む advance)。次の番には持ち越さない。
      ・そのほか、会話が終わったとき(finishScene)・マップ・ロビーにもどったとき・次の会話が始まったときも消す。
      ・全場面で同じ出し方(聞き返しは onClarify の1か所だけ)。文字は英語の単語と発音記号だけ。押しても何も起きない。保存はしない。
      ・発音記号は cmudict(211 と同じ ipa.py)から、このページの自分の番の文に出る単語の分を build.py が作る(CLW244_IPA)。無い単語は場面の単語表・合宿の辞書(ipaOf)を見る。 */
var MAP244_SVG=/*MAP244SVG*/'';   /* 絵は tour-src/map244.svg(build.py が入れる) */
function map244Item(b){   /* ロビー・賢者の広間のメニュー(hubMenu)の「マップに もどる」の行を、地図の絵だけにする */
 if(!b)return;b.classList.add('map244');b.setAttribute('aria-label','マップにもどる');
 var s=b.querySelectorAll('span');if(s.length>1)s[1].innerHTML=MAP244_SVG}
var CLW244={cur:null,card:null};   /* cur={w,ip,s(聞き返された会話=場面),ti(その単語を言うはずだった番)} */
var CLW244_IPA=/*CLW244IPA*/{};
function clw244Ipa(w){var k=String(w||'').toLowerCase().replace(/[^a-z']/g,'');if(!k)return '';
 if(CLW244_IPA[k])return '/'+CLW244_IPA[k]+'/';var v='';try{v=ipaOf(k)}catch(e){}return v||''}
function clw244Msg(){return document.getElementById('msg')}
function clw244Clear(){   /* カードを消す(会話の終わり・マップ・次の会話) */
 CLW244.cur=null;var c=CLW244.card;if(c&&c.parentNode)c.parentNode.removeChild(c);var m=clw244Msg();if(m)m.classList.remove('c244')}
function clw244Put(){   /* カードを、メッセージ枠の中の本文(#msgText = 紫の文字・相手の台詞)のすぐ右に置く */
 var x=CLW244.cur,m=clw244Msg(),p=document.getElementById('msgText');if(!x||!m||!p)return;
 if(x.s!==G.scene||x.ti!==G.ti){clw244Clear();return}   /* 別の会話・別の番になっていたら出さない(その文章を読み終えたら消す) */
 var c=CLW244.card;
 if(!c){c=document.createElement('div');c.className='clw244';c.setAttribute('role','note');c.setAttribute('aria-label','聞き返された単語');CLW244.card=c}
 c.textContent='';
 var wd=document.createElement('b');wd.setAttribute('lang','en');wd.textContent=x.w;c.appendChild(wd);c.setAttribute('data-len',x.w.length>=11?'xl':x.w.length>=9?'l':x.w.length>=7?'m':'s');   /* 長い単語は文字を小さくして1行に収める(右の列の幅は固定のまま) */
 if(x.ip){var ip=document.createElement('span');ip.className='ip';ip.textContent=x.ip;c.appendChild(ip)}
 if(c.parentNode!==m||c.previousSibling!==p)m.insertBefore(c,p.nextSibling);
 m.classList.add('c244')}
function clw244Set(tgt){   /* 聞き返された: 単語を覚えて、すぐ出す。同じ会話で別の単語なら入れ替え(カードは1枚) */
 var w=String(tgt||'').toLowerCase().replace(/[^a-z']/g,'');if(!w||!G.scene)return;
 CLW244.cur={w:w,ip:clw244Ipa(w),s:G.scene,ti:G.ti};clw244Put()}
var __oc244=onClarify;onClarify=function(heard,tgt,T){try{return __oc244.apply(this,arguments)}finally{try{clw244Set(tgt)}catch(e){}}};   /* 紫の文字(showClarify)が出たあとで、その右に置く */
var __sc244=showCue;showCue=function(){var r=__sc244.apply(this,arguments);try{if(CLW244.cur)clw244Put()}catch(e){}return r};   /* 言い直す番(同じ番)で出したまま。別の番なら clw244Put が消す */
var __op244=onPass;onPass=function(){try{clw244Clear()}catch(e){}return __op244.apply(this,arguments)};   /* その文章を言い終えた(通った)ら消える */
var __ad244=advance;advance=function(){try{clw244Clear()}catch(e){}return __ad244.apply(this,arguments)};   /* ルルが代わりに言って進むときも消える */
var __fs244=finishScene;finishScene=function(){try{clw244Clear()}catch(e){}return __fs244.apply(this,arguments)};   /* 会話が終わったら消える */
var __sm244=showMap;showMap=function(){try{clw244Clear()}catch(e){}return __sm244.apply(this,arguments)};
var __sv244=startVid;startVid=function(){try{clw244Clear()}catch(e){}return __sv244.apply(this,arguments)};
if(typeof enterHub==='function'){var __eh244=enterHub;enterHub=function(){try{clw244Clear()}catch(e){}return __eh244.apply(this,arguments)}}
