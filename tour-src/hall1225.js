/* ===== 2026-12-25(キング「3場面は、到着ホールの中の選択として今まで通り入れるようにする」): 空港の到着ホールの▶ =====
 * 到着ホール(ドーハ dohapt1)に入ると、カラクの店・SIMのブース・メトロの駅の3つから選ぶ。画面はタクシー乗り場・ゲートの▶と同じ(enterHub・hubMenu)。データは apt_doh.py の HALL。
 *  ・場面・場面の順・鍵(XTRA214=到着の手続きのあと)・記録(save.seen は場面ごと)は変えない。3つはどれも最初から選べる(鍵にしない)。
 *  ・行ごとの場面: 3つとも1回ずつ終わるまでは1つ目の場面。そのあとは、その行の中でまだ少ない場面を上から(前の pickV と同じ数え方)。
 *  ・最初に▶が付く行 = 前に、地図で押したら始まっていた場面(pickV)の行。▶のまま押していけば、前と同じ順番で全部まわれる。
 *  ・終わったら地図へ戻る(前と同じ)。保存するものは何もない。 */
var HALL1225=(function(){
 var D=/*HALL1225*/null,P=D&&PBY[D.id];if(!P)return null;
 function n(v){return (save.seen&&save.seen[v])||0}
 function opened(){return D.rows.every(function(r){return n(r[1][0])>0})}
 function next(vs){if(!opened())return vs[0];var m=Math.min.apply(null,vs.map(n));return vs.filter(function(v){return n(v)===m})[0]}
 function menu(){return D.rows.map(function(r){return [r[0],next(r[1])]})}
 function is(p){return !!p&&p.id===D.id}
 function first(){var v=pickV(P),i;for(i=0;i<D.rows.length;i++)if(D.rows[i][1].indexOf(v)>=0)return i;return 0}
 P.hub=true;P.hubMap=1;P.hubBg=(DLG[D.art]||{}).bg||'room';P.hubHero='blue';P.hubEn=D.ask;P.hubMsg=P.name;P.menu=menu();
 var eh=enterHub;enterHub=function(pl){if(is(pl))pl.menu=menu();return eh.apply(this,arguments)};
 var af=artIdFor;artIdFor=function(S){if(S&&S.hub&&is(S.pl))return artIdFor({vid:D.art,pl:S.pl});return af(S)};   /* 画面の絵 = 天井と床の広いメトロの入口の絵(Ooredoo の看板の絵は、となりの丸の店に見えるので使わない) */
 return {is:is,first:first,menu:menu,data:D}})();
