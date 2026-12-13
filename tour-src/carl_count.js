/* ===== カールおじさん(タスク167)の裏の数え: 世界一周編の全ページに入る =====
   ・「ルルに発音させた回数」= ルルが代わりに言った回数(ヘルプのボタン・3回目の失敗の自動救済。どちらも luSayCue を通る)。強化合宿の中は数えない。
   ・数は画面に出さない。通常のセーブ(kanpe-tour-save-v1)の save.carl に置く。チェックモードでは check_shim が chk1: 側へ向ける(従来の作法)。
     save.carl = {lu:ルルが言った回数(前の遭遇のあとから), th:次の遭遇までの目安(4〜6。1回目は5), sc:終えた場面の数(前の遭遇のあとから・タスク183), sth:その目安(50〜60。1回目は45), n:読んであげた回数(=遭遇の済んだ数), named:名前が分かったか}
   ・目安に届いたら「次の移動で現れる資格」。遭遇そのもの(carl.js)は、161の練習の部品があるページ(tour/)で起きる。
   ・タスク183: 失敗が少ない人(ルルに言わせない人)にも現れるよう、「場面を進めた数」(save.carl.sc＝前の遭遇のあとに終えた場面の数。camp・カールの練習は数えない)も条件に足した。
     どちらか一方が目安(lu>=th または sc>=sth)に届けば、次の移動で現れる。失敗ベースの出方は従来どおり。遭遇のあと(読み終わり)に両方0へ戻す。
     場面の目安: 1回目 sfirst(45)・以後 smin〜smax(50〜60)。1周(最短238場面)で失敗ゼロでも 4回前後=3回目の名乗り(おじいさん→カール)に必ず届く(165場面までに3回目)。 */
var CARLC={first:5,min:4,max:6,sfirst:45,smin:50,smax:60,city:1};   /* 210: city=1つの都市で現れる回数の上限(出すぎ防止) */
function carlTh(n){return n?CARLC.min+Math.floor(Math.random()*(CARLC.max-CARLC.min+1)):CARLC.first}
function carlSth(n){return n?CARLC.smin+Math.floor(Math.random()*(CARLC.smax-CARLC.smin+1)):CARLC.sfirst}
function carlSv(){
 var c=save.carl;if(!c||typeof c!=='object'||Array.isArray(c))c=save.carl={};
 c.lu=Math.max(0,Math.floor(+c.lu||0));c.n=Math.max(0,Math.floor(+c.n||0));c.named=c.named?1:0;c.sc=Math.max(0,Math.floor(+c.sc||0));
 if(!(c.th>=CARLC.min&&c.th<=CARLC.max))c.th=carlTh(c.n);
 if(!(c.sth>=CARLC.sfirst&&c.sth<=CARLC.smax))c.sth=carlSth(c.n);
 return c}
function carlCount(){try{if(G.camp||(G.scene&&G.scene.d&&G.scene.d.camp78))return;var c=carlSv();c.lu++;storeSave()}catch(e){}}
/* 場面を1つ終えた(finishScene の頭。同じ場面は1回だけ。合宿・カールの練習・遭遇の最中は数えない) */
function carlScene(S){try{
 if(!S||S.cn||G.camp||(typeof CARL_RUN!=='undefined'&&CARL_RUN)||(typeof CE!=='undefined'&&CE))return;
 var d=S.d||{};if(d.camp78||/^camp_/.test(String(S.vid||'')))return;
 S.cn=1;var c=carlSv();c.sc++;storeSave()}catch(e){}}
/* タスク210(キング決定 2026-12-13): カールは1つの都市につき CARLC.city 回まで。上限に届いた都市では現れず、資格(lu・sc の数え)は次の都市へ持ち越す=全体の回数の保証は変わらない。
   都市=旅でいまいる空港(TRIP.here)。同じ都市へは戻らないので、覚えるのは最後の都市と回数だけ(save.carl.city・cn)。旅の外・チェックモードは数えない */
function carlCity(){try{return (!window.__CHK&&typeof TRIP!=='undefined'&&TRIP.inTrip&&TRIP.inTrip())?String(TRIP.here()):''}catch(e){return ''}}
function carlCityOk(){try{var k=carlCity();if(!k)return true;var c=carlSv();return !(c.city===k&&(c.cn|0)>=CARLC.city)}catch(e){return true}}
function carlCityMark(){try{var k=carlCity();if(!k)return;var c=carlSv();if(c.city!==k){c.city=k;c.cn=0}c.cn=(c.cn|0)+1;storeSave()}catch(e){}}
function carlDue(){try{var c=carlSv();return c.lu>=c.th||c.sc>=c.sth}catch(e){return false}}
