/* 2026-12-26(監査の8位): まちがえるとお金・体にかかわる3場面(シドニーの検疫・ニューヨークの税関・ボンダイの旗)の終わりに、その国の決まりを日本語で1つだけ見せる。
   会話の場面(conv)には日本語訳の答え合わせ(startReveal)が出ないので、同じ見た目(.reveal の箱・バー・「つぎへ」)で1枚だけ出して、そのまま finishScene へ。文は rule1226.py */
function rule1226(){
 var S=G.scene;if(!S||!S.d||!S.d.rule){finishScene();return}
 G.phase='reveal';stopSay();$m('tapHint').textContent='';clearPanel();
 var box=el('div','reveal'),done=false;box.style.flex='0 1 auto';   /* 1文だけなので、箱は文の高さに */

 box.appendChild(el('div','who2','この国の決まり'));box.appendChild(el('div','jp',S.d.rule));panel.appendChild(box);
 var bar=el('div','bar'),f=el('i');bar.appendChild(f);panel.appendChild(bar);
 var skip=el('button','btn sub','つぎへ');skip.type='button';panel.appendChild(skip);
 function go(){if(done)return;done=true;finishScene()}
 f.style.transition='none';f.style.width='100%';void f.offsetWidth;f.style.transition='width 12s linear';f.style.width='0%';
 later(12000,go);skip.addEventListener('click',go)}
