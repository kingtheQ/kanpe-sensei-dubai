/* ===== 2026-12-21夜(キング実機): ナイロビ市場の店番(nbo_ev_shop1)で、店の人が代わりを頼むところに、気持ちの選択肢(日本語)を入れる =====
 * キング指摘「英語が分からない人だと、突然自分が店員になったことが分からない。その後何人にも話しかけられて驚く」。
 * 店の人の頼み(1往復目の相手の台詞)のあと、キングの番(カンペ)の前に、日本語の選択肢を3つ出す。どれを選んでも引き受ける(同じカンペへ進む・会話は足さない)。
 * 誓いの選択肢(window.js の oathFeel1221)と同じ型: ▶・二重枠(dqbox)・文字だけ(読み上げない・タスク240)・選んだら進む。選んだ番号は save.shop1221 に残す(画面には何も足さない)。
 * 恒常テスト: tour-src/tests/test_shop1221.py */
var SHOP1221={nbo_ev_shop1:['スタッフの代わりに店員役を引き受ける','面倒くさいけど店員やる','大変だけど、店員の代わりをする']};
function shop1221Due(){try{var S=G.scene;return !!(S&&SHOP1221[S.vid]&&G.ti===0&&!S.f1221&&!G.camp)}catch(e){return false}}
function shop1221(go){
 var S=G.scene,sid=G.sid,L=SHOP1221[S.vid];S.f1221=1;G.phase='shopfeel';clearPanel();try{$m('tapHint').textContent=''}catch(e){}
 var box=el('div','dqbox feel1221 shop1221'),bs=[];box.setAttribute('lang','ja');
 L.forEach(function(t,i){var b=el('button','dq');b.type='button';b.dataset.feel=String(i);b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',t));
  b.addEventListener('click',function(){if(G.sid!==sid||G.phase!=='shopfeel')return;G.phase='cue';try{save.shop1221=i;storeSave()}catch(e){}go()});box.appendChild(b);bs.push(b)});
 panel.appendChild(box);
 function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});sel(0)}
(function(){if(typeof showCue!=='function')return;var sc0=showCue;showCue=function(){if(shop1221Due()){var a=arguments,self=this;shop1221(function(){sc0.apply(self,a)});return}return sc0.apply(this,arguments)}})();
