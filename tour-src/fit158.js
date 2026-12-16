/* ===== タスク158: カンペの文字をカードに収める(B2・B3)。build.py が元の fitCue を fitCueOld に改名し、これを showCue の前に入れる =====
   決まり(結果の指定): 全場面・全ての発話ターンで、カンペ全文が読める大きさのままカード内に収まり、ヘルプと単語チップが最初から画面内にあること。
   ・文字の下限: 強調の語(.w.s)は FIT_MIN_S、ふつうの語は FIT_MIN_W(px)。これより小さくしない(元は 0.45 倍まで縮めて 12.6px になっていた)。
   ・縮める順: (1) 単語チップの箱を少し詰める(t1→t2。押す大きさは 40px 以上を保つ) (2) カンペの文字を下限まで縮める
     (3) 下限でも収まらない文は、カードの中だけを縦にスクロールできるようにする(1行目を上端にそろえて、上が切れないようにする)。
   ・元の作りで1行目が上で切れたのは、カードが中央ぞろえ(align-content:center)のまま中身があふれていたため。あふれるときは上ぞろえにする。
   ・台詞の文面・カンペの出し方(どの語を強調するか・チップの並び)は変えない。 */
var FIT_MIN_S=20,FIT_MIN_W=16,FIT_MAX_D=52;   /* 2026-12-16: 宣言(.diag)の発音文は、枠に収まる範囲でいちばん大きく(上限は強調の語 .w.s と同じ 52px。下限は FIT_MIN_W) */
function fitCue(card){
 if(!card||!card.isConnected)return;
 var ws=[].slice.call(card.querySelectorAll('.w'));
 var pn=card.parentNode,tray=pn&&pn.querySelector?pn.querySelector('.wchips'):null;
 card.classList.toggle('chipm',!!tray);   /* 単語タップ(無声)の番: 下の「聞こえた文字」の場所は使わないので、下の余白を小さくする */
 card.classList.remove('ovf','ovfm');card.scrollTop=0;
 if(tray)tray.classList.remove('t1','t2');
 if(!ws.length||card.classList.contains('blind'))return;
 var base=ws.map(function(w){w.style.fontSize='';return parseFloat(getComputedStyle(w).fontSize)});
 var flo=ws.map(function(w,j){return Math.min(base[j],w.classList.contains('s')?FIT_MIN_S:FIT_MIN_W)});
 function avail(){var cs=getComputedStyle(card);return card.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)}
 function need(){var top=1e9,bot=-1e9;ws.forEach(function(w){var r=w.getBoundingClientRect();if(r.height){top=Math.min(top,r.top);bot=Math.max(bot,r.bottom)}});return bot>top?bot-top:0}
 function over(){return need()>avail()+.5}
 function setK(k){ws.forEach(function(w,j){w.style.fontSize=Math.max(flo[j],base[j]*k).toFixed(1)+'px'})}
 function atFloor(k){return ws.every(function(w,j){return base[j]*k<=flo[j]+.05})}
 /* 2026-12-16(KING 実機): 宣言(.diag)の発音文は、ほかの発音文より小さかった(19px固定)。枠に収まる範囲でいちばん大きくする(二分探索)。
    収まる大きさが下限(FIT_MIN_W)より小さい長い文は、これまでどおり (3) のスクロールに任せる。声を言い終えて文字を見せる(.shown)あとは測り直さない */
 if(card.classList.contains('diag')&&!card.classList.contains('shown')){
  var dlo=FIT_MIN_W,dhi=FIT_MAX_D;
  function dsz(f){ws.forEach(function(w){w.style.fontSize=f.toFixed(1)+'px'})}
  dsz(dhi);
  if(over()){while(dhi-dlo>.1){var dmid=(dlo+dhi)/2;dsz(dmid);if(over())dhi=dmid;else dlo=dmid}dsz(dlo);dhi=dlo}
  base=ws.map(function(){return dhi});flo=ws.map(function(){return Math.min(dhi,FIT_MIN_W)});
  card.style.setProperty('--dfs',dhi.toFixed(1)+'px')}
 /* (1) チップの箱を詰める: 下限の文字で2行ぶん入る高さがカードにないとき */
 var two=2*Math.ceil(FIT_MIN_S*1.2)+2;
 if(tray&&avail()<two){tray.classList.add('t1');if(avail()<two)tray.classList.add('t2')}
 /* (2) 文字を下限まで縮める */
 var k=1;for(var i=0;i<40&&over()&&!atFloor(k);i++){k=Math.max(.2,k-.05);setK(k)}
 /* (3) それでも入らない文は、カードの中だけスクロール。チップも詰めていなければ詰めて、もう一度試す */
 if(over()&&tray&&!tray.classList.contains('t2')){tray.classList.add('t1','t2');k=1;setK(1);for(i=0;i<40&&over()&&!atFloor(k);i++){k=Math.max(.2,k-.05);setK(k)}}
 if(over()){card.classList.add('ovf');fitMore(card)}
 if(typeof MICFAB!=='undefined'&&MICFAB&&MICFAB.tick){try{MICFAB.tick()}catch(e){}}}   /* スクロールするカードでは、マイクをカードの外(画面の右下)へ */
/* スクロールできるカードの下に「▼」(まだ下に続く印)。いちばん下まで見たら消す */
function fitMore(card){
 var m=card.querySelector('.fitmore');if(!m){m=el('span','fitmore','▼');m.setAttribute('aria-hidden','true');card.appendChild(m)}
 function upd(){   /* 最後の語がカードの見えている所の下に切れているときだけ出す(下の余白に少し入っているだけなら出さない) */
  var ws=card.querySelectorAll('.w'),l=ws[ws.length-1];if(!l){card.classList.remove('ovfm');return}
  var cr=card.getBoundingClientRect(),bb=parseFloat(getComputedStyle(card).borderBottomWidth)||0;
  card.classList.toggle('ovfm',l.getBoundingClientRect().bottom>cr.bottom-bb-1)}
 if(!card.__fitS){card.__fitS=1;card.addEventListener('scroll',upd,{passive:true})}
 upd()}
/* 灯った語(単語タップ)がスクロールの外にあるときは、カードの中だけを動かして見せる(ページは動かさない) */
function fitShow(w){
 var card=w&&w.parentNode;if(!card||!card.classList||!card.classList.contains('ovf'))return;
 var cr=card.getBoundingClientRect(),r=w.getBoundingClientRect(),cs=getComputedStyle(card),pt=parseFloat(cs.paddingTop),pb=parseFloat(cs.paddingBottom);
 if(r.bottom>cr.bottom-pb)card.scrollTop+=r.bottom-(cr.bottom-pb)+4;else if(r.top<cr.top+pt)card.scrollTop-=(cr.top+pt)-r.top+4}
/* 画面の向き・大きさが変わったら、いまのカードを測り直す */
window.addEventListener('resize',function(){clearTimeout(window.__fitT);window.__fitT=setTimeout(function(){var c=document.querySelector('#panel>.cue');if(c)fitCue(c)},120)});
/* 単語チップを区切って出すかどうかの目安: カードに、下限の文字で2行ぶん(＋上下の余白)が残ること */
var CHIP_MINC=2*Math.ceil(FIT_MIN_S*1.2)+2+56;
