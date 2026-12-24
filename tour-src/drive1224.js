/* ===== ホノルルのドライブの小場面の入口(2026-12-24 キング「車に乗る様子がない」。台本 drive1224_data.py・絵 ART.hbdrive) =====
   場所: 空港のレンタカー(hnrental。到着の荷物受取から枝分かれする寄り道)。
   ・1回目: 今までどおり、すぐ係員の場面(車の受け取り)。
   ・車を受け取ったあと: ▶ Talk to the staff / Go for a drive(ドーハのタクシー乗り場などと同じ▶の画面)。どちらも何度でも選べる。
     Talk to the staff は今までどおり: まだ見ていない再訪の会話(stalk.js)があれば上から順に、なければいつもの係員の場面。
   ・ドライブは、終わると地図へ戻るだけ: 見た回数・日付・お金・カールの数え・進み具合のどれにも書かない(finishScene を通さない)。 */
var DRIVE1224=(function(){
 var PL='hnrental',ST='hnl_x_arr_rental',V='hnl_rv_drive';
 function got(){return !!(save.seen&&save.seen[ST]>0)}
 function staff(pl){var q=Object.assign({},pl,{hub:false,menu:null});G.view='map';if(typeof STALK!=='undefined'&&STALK.place(q))return;startVid(pl,ST,'hub')}
 function init(){
  var p=PBY[PL];if(!p||!DLG[V]||!DLG[ST])return;
  p.hub=true;p.hubMap=1;p.hubBg=DLG[ST].bg;p.hubHero='blue';p.hubEn='The car is ready. What will you do?';p.hubMsg=p.name;p.hub1220=1;p.menu=[['Talk to the staff',ST],['Go for a drive',V]];
  var e0=enterHub;enterHub=function(pl){if(pl&&pl.id===PL&&!got()){startVid(pl,ST,null);return}return e0.apply(this,arguments)};
  var r0=runStory;runStory=function(v){var pl=G.scene&&G.scene.pl;if(v===ST&&pl&&pl.id===PL){staff(pl);return}return r0.apply(this,arguments)};
  var f0=finishScene;finishScene=function(){var S=G.scene;if(S&&S.vid===V){showMap();return}return f0.apply(this,arguments)}}
 return {init:init,got:got}})();
DRIVE1224.init();
