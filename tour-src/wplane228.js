
/* ===== タスク228: 羽田の出発ゲートで、木の飛行機を拾う場面(秘密イベント043の「拾う」を覚えていられる形に) =====
   データは wplane228_data.py(hnd_gate_ow / hnd_gate_star の最後の会話のあとに inter を1つ。anim='wp228'・8.6秒・字幕4行・声なし)。
   時間割(秒): 0〜2.6 親子が右へ走って出ていく(男の子の手の飛行機が 約1.0 で床に落ちる) / 2.6 落ちた飛行機がきらっと光る(ding)
              3.3〜5.5 まんなかの枠で飛行機を大きく見せる(sparkle) / 5.6 床の飛行機がぽんと消えて、ルルのポケットのあたりできらり(poof)
   ゲートの絵(art.js の hgate_ow / hgate_st)はそのまま描き、その上に重ねる(ARTframe を包む)。絵が読めないときは、古いドットの画面に小さく描く(fg)。
   新しい素材ファイル・保存キー・外部通信はなし。 */
var WP228={MS:8600,HU:.55,DROP:1.0,WALK:2.6,DING:2.6,ZOOM0:3.3,ZOOM1:5.5,PICK:5.6,
 C:{lt:'#e6b273',md:'#c48a4c',dk:'#8a5528',ol:'#3b2412',bl:'#2f6fd6',bd:'#1d47a0',wh:'#f6e7c8',tire:'#22242c'},
 /* 木の飛行機(横向き・機首が左)。u=1マスの大きさ。(x,y)=左上。[行, 左, 右, 色, ふちどり(1=あり)] */
 SPANS:[[0,24,26,'bl',1],[1,23,26,'bl',1],[2,22,26,'bl',1],[3,21,26,'bl',1],[4,20,26,'bd',1],   /* 青い尾翼(うしろへ傾く) */
  [5,3,25,'lt',1],[6,1,26,'md',1],[7,0,26,'md',1],[8,1,23,'md',1],[9,3,21,'dk',1],                 /* 胴(木) */
  [7,22,29,'bl',1],                                                                                 /* 青い水平の尾翼 */
  [10,8,17,'md',1],[11,7,16,'dk',1],                                                                /* 主翼 */
  [2,-1,-1,'dk',1],[3,-1,-1,'dk',1],[4,-1,-1,'dk',1],[5,-1,-1,'dk',1],[8,-1,-1,'dk',1],[9,-1,-1,'dk',1],[10,-1,-1,'dk',1],[11,-1,-1,'dk',1],[6,-2,-1,'ol',1],[7,-2,-1,'ol',1],  /* プロペラ */
  [6,5,5,'wh',0],[6,8,8,'wh',0],[6,11,11,'wh',0],[6,14,14,'wh',0],                                  /* まど */
  [12,9,10,'tire',0],[13,9,10,'tire',0],[12,14,15,'tire',0],[13,14,15,'tire',0]],                  /* 車輪 */
 plane:function(P,x,y,u){var C=WP228.C,S=WP228.SPANS,i,q;
  for(i=0;i<S.length;i++){q=S[i];if(q[4])P(C.ol,x+(q[1]-1)*u,y+(q[0]-1)*u,(q[2]-q[1]+3)*u,3*u)}
  for(i=0;i<S.length;i++){q=S[i];P(C[q[3]],x+q[1]*u,y+q[0]*u,(q[2]-q[1]+1)*u,u)}},
 /* 横向きに歩く人(右向き)。big=1 父 / 0 男の子。bx=足もとのまんなか, by=足もと */
 person:function(P,bx,by,u,big,ph,hold){var hw=big?6:5,th=big?11:7,lg=big?9:5,hh=big?6:5,x=bx-hw*u/2,top=by-(hh+th+lg)*u,
   skin='#e7b48f',hair=big?'#2a1d16':'#3a2618',coat=big?'#3c5a7a':'#e2463c',pant=big?'#2b2f3a':'#2f4f8f',ol='#14141a';
  P(ol,x-u*.5,top-u*.5,(hw+1)*u,(hh+1)*u);P(skin,x,top,hw*u,hh*u);P(hair,x,top,hw*u,(big?2:2)*u);P(hair,x,top,u*1.5,hh*u*.7);P(ol,x+(hw-1.6)*u,top+2.6*u,u*.8,u*.9);
  var ty=top+hh*u;P(ol,x-u*.5,ty,(hw+1)*u,th*u+u*.5);P(coat,x,ty,hw*u,th*u);
  if(big){P('#e9e2d0',x+hw*u*.55,ty,u*1.2,u*3)}else{P('#ffd23a',x,ty+u*2,hw*u,u)}
  var ly=ty+th*u,s=ph?1:-1;P(ol,x+u*.4+s*u,ly,u*2.2,lg*u+u*.4);P(pant,x+u*.8+s*u,ly,u*1.4,lg*u);P(ol,x+(hw-2.6)*u-s*u,ly,u*2.2,lg*u+u*.4);P(pant,x+(hw-2.2)*u-s*u,ly,u*1.4,lg*u);
  P(ol,x-u*.2+s*u*1.2,by-u,u*3,u);P(ol,x+(hw-2.8)*u-s*u*1.2,by-u,u*3,u);
  if(big){P(ol,x+hw*u-u*.2,ty+u*2,u*1.4,u*5);P('#5b3a1f',x+hw*u,ty+u*6,u*3,u*4)}   /* 父: 手にかばん */
  else{P(ol,x+hw*u-u*.2,ty+u*1.5,u*1.4,u*3.6);P(skin,x+hw*u,ty+u*4,u*1.2,u*1.2);if(hold)WP228.plane(P,x+hw*u+u*1.4,ty+u*.5,WP228.HU*u)}},
 glint:function(P,x,y,s,a){if(a<=0)return;var col=a>.5?'#ffffff':'#ffe27a';P(col,x-s,y,s*2+2,2);P(col,x,y-s,2,s*2+2);P('#ffffff',x-1,y-1,4,4)},
 poof:function(P,cx,cy,q,k){if(q<0||q>1)return;for(var i=0;i<10;i++){var a=i*.628+.3,r=(4+q*22)*k,s=Math.max(2,(9-q*7)*k);P(i%2?'#ffffff':'#d8dff0',cx+Math.cos(a)*r-s/2,cy+Math.sin(a)*r*.8-s/2,s,s)}},
 /* 1コマ分を描く。P(col,x,y,w,h) は「絵の座標(1536×960)」で受けて、描く先の大きさに直す */
 draw:function(P,p,A){var W=WP228,u=4,floorY=948,dropX=Math.round(1150+W.DROP/W.WALK*480+3.9*u);   /* 落ちる場所=落とした瞬間の男の子の手の下 */
  /* 1) 親子が右へ */
  if(p<W.WALK+.2){var f=Math.min(1,p/W.WALK),bxB=1150+f*480,bxF=bxB+96,ph=Math.floor(p/.15)%2;
   W.person(P,bxF,950,u,1,ph,0);W.person(P,bxB,950,u,0,1-ph,p<W.DROP)}
  /* 2) 落ちた飛行機(拾うまで床に) */
  if(p>=W.DROP&&p<W.PICK){var q=Math.min(1,(p-W.DROP)/.3),y0=950-12*u+u*.5,y1=floorY-14*W.HU*u,yy=y0+(y1-y0)*q*q;   /* 男の子の手の高さから床へ */
   W.plane(P,dropX,yy,W.HU*u);
   if(p>=W.DING){var g=(Math.sin((p-W.DING)*9)+1)/2;W.glint(P,dropX+24*W.HU*u,yy-4,8+g*8,g)}}
  /* 3) まんなかの枠で大きく見せる */
  if(p>=W.ZOOM0&&p<W.ZOOM1){var z=Math.min(1,(p-W.ZOOM0)/.2,(W.ZOOM1-p)/.2),bw=560*z,bh=340*z,cx=768,cy=330;
   if(z>.05){P('#c9a03a',cx-bw/2-8,cy-bh/2-8,bw+16,bh+16);P('#10131f',cx-bw/2,cy-bh/2,bw,bh);P('#26304a',cx-bw/2,cy+bh/2-bh*.22,bw,bh*.22);
    if(z>=1){W.plane(P,cx-14*14,cy-7*14-16,14);var g2=(Math.sin((p-W.ZOOM0)*7)+1)/2;W.glint(P,cx+200,cy-120,10+g2*10,g2);W.glint(P,cx-190,cy-90,6+(1-g2)*8,1-g2)}}}
  /* 4) ぽんと消えて、ルルのポケットへ */
  if(p>=W.PICK){W.poof(P,dropX+14*W.HU*u,floorY-14,(p-W.PICK)/.7,2.2);var q2=(p-W.PICK-.5)/.9;if(q2>0&&q2<1)W.glint(P,690,800,10+Math.sin(q2*Math.PI)*12,Math.sin(q2*Math.PI))}},
 tick:function(p,S){var an=S.anim;if(!an)return;try{
  if(p>=WP228.DING&&!an.w1){an.w1=1;Snd.fx('ding')}
  if(p>=WP228.ZOOM0&&!an.w2){an.w2=1;Snd.fx('sparkle')}
  if(p>=WP228.PICK&&!an.w3){an.w3=1;Snd.fx('poof')}}catch(e){}}};
ANIM.wp228={tick:WP228.tick,
 /* 絵が読めないとき(古いドットの画面 320×150): 絵の座標を縮めて重ねる */
 fg:function(p,S){var kx=VW/1536,ky=VH/960;WP228.draw(function(col,x,y,w,h){R(col,Math.round(x*kx),Math.round(y*ky),Math.max(1,Math.round(w*kx)),Math.max(1,Math.round(h*ky)))},p)},
 art:1};
/* ゲートの絵(ARTframe)のまま、上に重ねて描く。ほかの割りこみ(anim)は今までどおり(絵を止めて古い画面) */
(function(){if(typeof ARTframe!=='function')return;var af0=ARTframe;
 ARTframe=function(S,A0,dt){if(A0&&A0===ANIM.wp228&&S&&S.anim){var ok=af0(S,null,dt);if(ok){var p=t-S.anim.t0;WP228.draw(artR,p)}return ok}return af0(S,A0,dt)}})();
