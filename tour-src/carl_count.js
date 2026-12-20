/* ===== カールおじさん(タスク167)の裏の数え: 世界一周編の全ページに入る =====
   ・「ルルに発音させた回数」= ルルが代わりに言った回数(ヘルプのボタン・3回目の失敗の自動救済。どちらも luSayCue を通る)。強化合宿の中は数えない。
   ・数は画面に出さない。通常のセーブ(kanpe-tour-save-v1)の save.carl に置く。チェックモードでは check_shim が chk1: 側へ向ける(従来の作法)。
     save.carl = {lu:ルルが言った回数(前の遭遇のあとから), th:次の遭遇までの目安(4〜6。1回目は5), sc:終えた場面の数(前の遭遇のあとから・タスク183), sth:その目安(50〜60。1回目は45), n:読んであげた回数(=遭遇の済んだ数), named:名前が分かったか}
   ・目安に届いたら「次の移動で現れる資格」。遭遇そのもの(carl.js)は、161の練習の部品があるページ(tour/)で起きる。
   ・タスク183: 失敗が少ない人(ルルに言わせない人)にも現れるよう、「場面を進めた数」(save.carl.sc＝前の遭遇のあとに終えた場面の数。camp・カールの練習は数えない)も条件に足した。
     どちらか一方が目安(lu>=th または sc>=sth)に届けば、次の移動で現れる。失敗ベースの出方は従来どおり。遭遇のあと(読み終わり)に両方0へ戻す。
     場面の目安: 1回目 sfirst(45)・以後 smin〜smax(50〜60)。1周(最短238場面)で失敗ゼロでも 4回前後=3回目の名乗り(おじいさん→カール)に必ず届く(165場面までに3回目)。 */
/* 2026-12-20(キング「カールは1か国に1回だけ、3回目くらいのルル呼び出しで。ほかの回は友達の再登場と、知らない人」): 目安は「出来事」(カール・友達・知らない人)の目安になった。
   ルルに言わせた回数(ルル呼び出し) 2〜3回(1回目2)、または進めた場面 6〜8(1回目6)で、次の移動に出来事が1つ。1つの国の出来事は cmax 回まで。
   その国の出来事の何回目か(save.carl.ek)が、その国のカールの番(save.carl.slot = slots から1つ。3回目がいちばん多い)に届いたらカール。それより前と、カールのあとは友達か知らない人(enc1220.js の ENC)。
   点検モード(?check=1)と、点検パネルの「次の移動で出す」(carlArm → save.carl.arm)は今までどおりカール。 */
var CARLC={first:2,min:2,max:3,sfirst:6,smin:6,smax:8,city:1,cmax:4,slots:[2,3,3,4]};   /* 210: city=1つの都市でカールが現れる回数の上限 */
/* 出来事を出さないとき(点検モード・?ev=off。割りこみの出来事を全部切っている EVQ='off')は、今までどおりカールだけ・今までの目安(CARLC0) */
var CARLC0={first:5,min:4,max:6,sfirst:45,smin:50,smax:60};
function carlOld(){try{return (typeof EVQ!=='undefined'&&EVQ==='off')||/[?&]enc=off\b/.test(location.search)}catch(e){return false}}   /* ?enc=off: 出来事(友達・知らない人)だけ切る(長い流れを通すテスト用) */
function carlK(){return carlOld()?CARLC0:CARLC}
function carlTh(n){var K=carlK();return n?K.min+Math.floor(Math.random()*(K.max-K.min+1)):K.first}
function carlSth(n){var K=carlK();return n?K.smin+Math.floor(Math.random()*(K.smax-K.smin+1)):K.sfirst}
function carlSv(){
 var c=save.carl;if(!c||typeof c!=='object'||Array.isArray(c))c=save.carl={};
 c.lu=Math.max(0,Math.floor(+c.lu||0));c.n=Math.max(0,Math.floor(+c.n||0));c.named=c.named?1:0;c.sc=Math.max(0,Math.floor(+c.sc||0));
 var K=carlK();if(!(c.th>=K.min&&c.th<=K.max)&&c.th!==K.first)c.th=carlTh(c.n);
 if(!(c.sth>=K.sfirst&&c.sth<=K.smax))c.sth=carlSth(c.n);
 if(c.ek!=null)c.ek=Math.max(0,Math.floor(+c.ek||0));if(c.slot!=null&&CARLC.slots.indexOf(c.slot)<0)delete c.slot;   /* 国ごとの数え(ek・slot)は、国に入って最初の出来事のとき encCity が作る(読むだけでセーブを変えない) */
 return c}
function carlSlot(){return CARLC.slots[Math.floor(Math.random()*CARLC.slots.length)]}
function carlCount(){try{if(G.camp||(G.scene&&G.scene.d&&G.scene.d.camp78))return;var c=carlSv();c.lu++;storeSave()}catch(e){}}
/* 場面を1つ終えた(finishScene の頭。同じ場面は1回だけ。合宿・カールの練習・遭遇の最中は数えない) */
function carlScene(S){try{
 if(!S||S.cn||G.camp||(typeof CARL_RUN!=='undefined'&&CARL_RUN)||(typeof CE!=='undefined'&&CE))return;
 if(/^enc_/.test(String(S.vid||'')))return;   /* 2026-12-20: 出来事(友達・知らない人)の場面は数えない */
 var d=S.d||{};if(d.camp78||/^camp_/.test(String(S.vid||'')))return;
 S.cn=1;var c=carlSv();c.sc++;storeSave()}catch(e){}}
/* タスク210(キング決定 2026-12-13): カールは1つの都市につき CARLC.city 回まで。上限に届いた都市では現れず、資格(lu・sc の数え)は次の都市へ持ち越す=全体の回数の保証は変わらない。
   都市=旅でいまいる空港(TRIP.here)。同じ都市へは戻らないので、覚えるのは最後の都市と回数だけ(save.carl.city・cn)。旅の外・チェックモードは数えない */
function carlCity(){try{return (!window.__CHK&&typeof TRIP!=='undefined'&&TRIP.inTrip&&TRIP.inTrip())?String(TRIP.here()):''}catch(e){return ''}}
function carlCityOk(){try{var k=carlCity();if(!k)return true;var c=carlSv();return !(c.city===k&&(c.cn|0)>=CARLC.city)}catch(e){return true}}
function carlCityMark(){try{var k=carlCity();if(!k)return;var c=carlSv();if(c.city!==k){c.city=k;c.cn=0}c.cn=(c.cn|0)+1;storeSave()}catch(e){}}
function carlDue(){try{var c=carlSv();return c.lu>=c.th||c.sc>=c.sth}catch(e){return false}}

/* 2026-12-20: いまの国の出来事の数え(国が変わると0から・カールの番も引き直す)。旅の外・点検モードはページの都市で数える */
function encKey(){var k=carlCity();if(k)return k;try{return 'pg:'+String(location.pathname)}catch(e){return 'pg'}}
function encCity(){var c=carlSv(),k=encKey(),nw=c.ecity!==k;if(nw||c.slot==null){if(nw){c.ecity=k;c.ek=0}c.ek=c.ek|0;c.slot=carlSlot();storeSave()}return c}
/* 出来事が1つ起きた(カール以外): 数えを0へ戻し、次の目安を引き直す */
function encDone(){var c=carlSv();c.lu=0;c.sc=0;c.th=carlTh(1);c.sth=carlSth(1);storeSave()}
