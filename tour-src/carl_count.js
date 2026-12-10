/* ===== カールおじさん(タスク167)の裏の数え: 世界一周編の全ページに入る =====
   ・「ルルに発音させた回数」= ルルが代わりに言った回数(ヘルプのボタン・3回目の失敗の自動救済。どちらも luSayCue を通る)。強化合宿の中は数えない。
   ・数は画面に出さない。通常のセーブ(kanpe-tour-save-v1)の save.carl に置く。チェックモードでは check_shim が chk1: 側へ向ける(従来の作法)。
     save.carl = {lu:ルルが言った回数(前の遭遇のあとから), th:次の遭遇までの目安(4〜6。1回目は5), n:読んであげた回数(=遭遇の済んだ数), named:名前が分かったか}
   ・目安に届いたら「次の移動で現れる資格」。遭遇そのもの(carl.js)は、161の練習の部品があるページ(tour/)で起きる。 */
var CARLC={first:5,min:4,max:6};
function carlTh(n){return n?CARLC.min+Math.floor(Math.random()*(CARLC.max-CARLC.min+1)):CARLC.first}
function carlSv(){
 var c=save.carl;if(!c||typeof c!=='object'||Array.isArray(c))c=save.carl={};
 c.lu=Math.max(0,Math.floor(+c.lu||0));c.n=Math.max(0,Math.floor(+c.n||0));c.named=c.named?1:0;
 if(!(c.th>=CARLC.min&&c.th<=CARLC.max))c.th=carlTh(c.n);
 return c}
function carlCount(){try{if(G.camp||(G.scene&&G.scene.d&&G.scene.d.camp78))return;var c=carlSv();c.lu++;storeSave()}catch(e){}}
function carlDue(){try{var c=carlSv();return c.lu>=c.th}catch(e){return false}}
