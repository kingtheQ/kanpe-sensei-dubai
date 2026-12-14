/* ===== タスク238(キング 2026-12-14「世界地図は出発準備のときだけ出してください」「ホテルのロビーの地球アイコンは消してください」) =====
   🌏(世界マップへ)を出すのは、出発の手続きの間だけ。
   ・出発の手続きの間 = いまの地図のモードが 出発(dep)・羽田の出発(hdep)・ナイロビの空港の日(air)のどれか。
     地図で出発のスポットを押すと、そのモードになる(modeTo)。到着・街・滞在(ホテルのロビー)・英語スクール・28日目の羽田(hret)では出さない。
   ・会話の場面: 地図に戻るハブ(タクシー乗り場・搭乗口など)のうち、いまのモードが出発の手続きのときだけ。ホテルのロビー(滞在)と賢者の広間には出さない。
   ・終わりの場面のページ(都市の地図が無い)には出さない。
   ・チェックモードも同じ決まり(点検で本番と同じ見え方を確かめるため)。
   隠し方は今までの wbSync と同じ style.display='none'(ui226.css / ui232.css の :has の詰め方がそのまま効く)。
   ドバイ編・グアム編(dubai/・guam/)は世界一周編ではないので変えない。 */
(function(){
 var DEP238={dep:1,hdep:1,air:1};
 function om(){try{return window.OM198||null}catch(e){return null}}
 /* いまのモードが出発の手続きか(都市の地図が無いページは false) */
 function depNow(){var O=om();if(!O)return false;var m;try{m=O.mode()}catch(e){return false}
  if(!DEP238[m])return false;try{if(!O.mapOf(m))return false}catch(e){return false}
  if(m==='hdep'&&!window.__CHK){try{if(typeof hdepOn==='function'&&!hdepOn())return false}catch(e){return false}}
  return true}
 /* 場面のときは、地図に戻るハブ(G.scene.hub)で、合宿でないときだけ(今までの条件) */
 function show(){
  if(typeof G==='undefined'||!G)return false;
  if(G.view==='scene')return !!(G.scene&&G.scene.hub&&!G.camp)&&depNow();
  return depNow()}
 var btns=null;
 function list(){if(!btns||!btns.length||btns.some(function(b){return !b.isConnected})){try{btns=[].slice.call(document.querySelectorAll('button[aria-label="世界マップへ"]'))}catch(e){btns=[]}}return btns}
 var last=null;
 function sync238(){var on=show();var bs=list();if(on===last&&bs.length===list.n)return;last=on;list.n=bs.length;
  bs.forEach(function(b){b.style.display=on?'':'none'})}
 window.WB238={show:show,depNow:depNow,DEP:DEP238,g:function(){return G},sync:function(){wbSync()}};   /* 恒常テスト(wb238_harness.js)が読む(G はページの中の変数なので、ここから渡す) */
 /* 今までの wbSync(毎フレーム呼ばれる)を置きかえる。場面の 🌏 だけでなく、地図の上・発音教室・フォニックスの 🌏 も同じ決まりで */
 try{wbSync=function(){try{sync238()}catch(e){}}}catch(e){}
 try{sync238()}catch(e){}
})();
