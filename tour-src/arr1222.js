/* ===== 2026-12-22夜(キング決定): 到着場面の「その国の人の層」(データは arr1222_data.py。素材の縮小は art/prep_arr1222.py) =====
 * 目的: 国に降り立った瞬間の「人の密度・色合い・動き」を、到着の最初の場面に置く。話しかけない背景の人々(会話はしない・押せない)。
 * 形:   ・奥を横切る人 = 既存の4コマ歩き(walk1222。足の開き幅が変わる・頭の中心でそろえる・1コマごとに同じ量だけ進む)を頭56pxに縮めた絵。
 *       ・奥に立つ人   = 既存の人物の絵(t- の後ろ姿など)。小さくゆっくりゆれる。
 *       奥の人は、奥の窓口の係官と同じ頭の大きさ(キングの頭の0.4倍)・少し弱く(alpha)描く。重ね順は足もとの高さの順(ARTframe の L に入れる)
 *       → キング・ルル・列の人・話し相手より奥。話し相手の顔にはかからない高さ(データ側で決め、テストが見る)。
 * 進行: 何も足さない(操作なし・待ちなし)。場面に入った瞬間から、もう歩いている(at=途中から始める)。
 * 絵が読めないとき: その人だけ描かない(場面は今までどおり出る)。端末には何も残さない。 */
var ARR1222=(function(){
 var D=/*ARR1222DATA*/null,LAST=null;
 function im(n){return artImg('npc/'+n+'.png')}
 function good(i){return !!(i&&!i.bad&&i.complete&&i.naturalWidth>0)}
 /* この場面の人の層。絵の id が同じでも、到着の場面(vid の決まり)でなければ出さない(同じ絵を使う出発の場面がある) */
 function of(id,vid){var Y=(D&&D.sc&&id&&D.sc[id])||null;if(!Y)return null;try{if(Y.vid&&!(new RegExp(Y.vid)).test(String(vid||'')))return null}catch(e){return null}return Y}
 /* 場面に入ってからの秒 te → 歩く人のいまの形(画面の外にいる間は null)。1コマごとに同じ量だけ進む */
 function pose(w,te){var cyc=w.every*1000,tau=((te+w.at)*1000)%cyc;if(tau<0)tau+=cyc;var i=Math.floor(tau/w.ms);if(i>=w.n)return null;return {x:w.x0+w.dir*i*w.step,f:i%4,i:i}}
 function spr(img,cx,by,flip){var w=img.naturalWidth,h=img.naturalHeight,x=Math.round(cx-w/2),y=Math.round(by-h);ca.imageSmoothingEnabled=false;
  if(flip){ca.save();ca.translate(x+w,y);ca.scale(-1,1);ca.drawImage(img,0,0);ca.restore()}else ca.drawImage(img,x,y)}
 /* 2026-12-23(キング「こびとみたい」): 奥に立つ人は z 倍で描く(全身がキングの 0.65 倍以上。最近傍=ドットをぼかさない) */
 function sprZ(img,cx,by,z){var w=Math.round(img.naturalWidth*z),h=Math.round(img.naturalHeight*z);ca.imageSmoothingEnabled=false;ca.drawImage(img,Math.round(cx-w/2),Math.round(by-h),w,h)}
 /* ARTframe から呼ぶ: この場面の奥の人を、重ね順の表 L に足す(足もとの高さ by の順に描かれる) */
 function push(id,cf,L,te,S){
  var Y=of(id,S&&S.vid);if(!Y){LAST=null;return}var rec={id:id,walk:[],stand:[]};LAST=rec;
  Y.walk.forEach(function(w){var q=pose(w,te);rec.walk.push(q?{k:w.k,x:q.x,f:q.f,i:q.i,by:w.by}:null);if(!q)return;
   var img=im(w.f[q.f]);if(!good(img))return;
   L.push({by:w.by,f:function(){var a=ca.globalAlpha;ca.globalAlpha=D.alpha;artShadowP(q.x,w.by,Math.round(w.w*.5));spr(img,q.x,w.by,w.dir<0);ca.globalAlpha=a}})});   /* 素材は右向き。左へ歩く人は左右反転 */
  Y.stand.forEach(function(s,si){var img=im(s.n);if(!good(img)){rec.stand.push(null);return}
   var o=Math.floor(t*.9+(s.ph||0)*2)%2?-2:0;rec.stand.push({n:s.n,x:s.x,by:s.by,z:s.z||1});
   L.push({by:s.by,f:function(){var a=ca.globalAlpha;ca.globalAlpha=D.alpha;artShadowP(s.x,s.by,Math.round(img.naturalWidth*(s.z||1)*.7));sprZ(img,s.x,s.by+o,s.z||1);ca.globalAlpha=a}})})}
 return {push:push,pose:pose,of:of,last:function(){return LAST},_D:function(){return D}}})();
