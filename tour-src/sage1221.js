/* ===== 2026-12-21(キング決定): 賢者の広間と夢の場面を、縦長の背景で画面いっぱいに =====
   ・対象は ART.sage / ART.dream を使う場面だけ(art.js が body に sage221・夢は dream221 を付ける)。ほかの会話の場面は変えない。
   ・背景は縦長の sage-dream-bg-portrait-v1.webp(864×1536。旧い横長の背景の拡大ではない)。画面いっぱい(cover)に出し、台詞の箱(#msg)と下の枠(#panel)は画面の一番下に置く。
   ・2026-12-26: .stage のふだんの左右の余白消し(margin -16px)が残っていて、絵が左へ16pxずれ右端に暗いすき間が出ていた → margin:0。
   ・絵はぼかさない(キャンバスは NEAREST・CSS は image-rendering: pixelated)。
   ・人物: 賢者は背景の玉座の前(足もと y=840＝画面の約55%)に2倍。キングとルルは後ろ姿の標準の大きさ(177×298・170×267。ほかの場面と同じ)で、赤い絨毯の手前・台詞の箱のすぐ上に立つ。
   ・地球儀(16コマの別素材)は背景の左の輪(中心 148,706・内側の半径 66)の中で回る。ろうそくの炎(4コマの別素材)は背景のろうそく10本の芯の上。水晶は背景に描いてあるので、光(DREC.glow)だけを重ねる。
     夢は夢の炎・夢の地球儀と、水晶から浮かぶ言葉(artDreamWords)。シャンデリアは描かない。
   ・背景が読めないときは今までどおり(横長の絵)。左上の ◀(#exitBtn)は、旅の最初(券を買う前)の賢者の広間では出さない(night1220 の迷う所)。 */
var SPT={W:864,H:1536,bg:'sage-dream-bg-portrait-v1.webp',on:false,cv:null,g:null,raf:0,
 SAGE:{x:432,by:840,z:2},LULU:{x:362,w:170,h:267},KING:{x:506,w:177,h:298},FEET:{min:1000,max:1500,gap:14},
 GLOBE:{cx:148,cy:706,d:130},CRYSTAL:{x:715,y:718},
 CANDLES:[[58,281],[805,281],[277,797],[321,797],[540,797],[588,797],[263,963],[600,963]],
 hidden:0};
function sptStyle(){
 if(document.getElementById('spt1221css'))return;var st=document.createElement('style');st.id='spt1221css';
 st.textContent='body.pt1221 #sceneView .stage{position:fixed;top:0;bottom:0;left:50%;margin:0;width:min(100vw,512px);transform:translateX(-50%);z-index:0;background:#0d1030;overflow:hidden}'
  +'body.pt1221 #sceneView .stage>canvas#sceneA,body.pt1221 #sceneView .stage>canvas#scene{visibility:hidden;position:absolute}'
  +'#spt1221{display:none}body.pt1221 #spt1221{display:block;position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center bottom;image-rendering:pixelated;image-rendering:crisp-edges}'
  +'body.pt1221{overflow:hidden}body.pt1221 #sceneView{justify-content:flex-end}'
  +'body.pt1221:not(.oath1221) #sceneView:not(:has(#panel .cue))>#panel{order:-1;justify-content:flex-end}'
  +'body.pt1221:not(.oath1221) #sceneView:not(:has(#panel .cue))>#msg{margin-bottom:max(10px,env(safe-area-inset-bottom))}'
  +'body.pt1221 #lead1221{background:rgba(8,10,30,.86);color:#fff;border-left-color:#ffd23f;padding:10px 12px;border-radius:6px;text-shadow:none}'
  +'body.pt1221 #sceneView>.win,body.pt1221 #sceneView>#panel{position:relative;z-index:2}'
  +'body.pt1221.ptfirst #exitBtn{display:none!important}'
  /* 旅立ちの誓い(sage_decl): キングが言う文は、巻物ふうの別枠に大きな文字(ほかの発音の英文と見た目を変える)。ルルのお手本はいつもの枠(#msg)。マイクはいつもの右下のまま */
  +'body.oath1221 #panel>.cue.diag{position:relative;background:#f3e2b4;color:#3a2410;border:4px solid #7a5230;border-radius:2px;box-shadow:0 -10px 0 -2px #b9874a,0 10px 0 -2px #b9874a,0 -14px 0 -2px #5b3a1c,0 14px 0 -2px #5b3a1c;margin:14px 2px;padding-top:30px}'
  +'body.oath1221 #panel>.cue.diag::before{content:"旅立ちの誓い";position:absolute;top:6px;left:0;right:0;text-align:center;font-size:13px;font-weight:900;letter-spacing:.3em;color:#7a5230}'
  +'body.oath1221 #panel>.cue.diag .w{color:#2a1a0a}';
 document.head.appendChild(st)}
function sptImg(){return (typeof artImg==='function')?artImg(SPT.bg):null}
function sptReady(){var b=sptImg();return !!(b&&!b.bad&&b.complete&&b.naturalWidth)}
function sptCanvas(){
 if(SPT.cv&&SPT.cv.isConnected)return SPT.cv;
 var st=document.querySelector('#sceneView .stage');if(!st)return null;
 var c=document.createElement('canvas');c.id='spt1221';c.width=SPT.W;c.height=SPT.H;c.setAttribute('aria-hidden','true');
 st.insertBefore(c,st.firstChild);SPT.cv=c;SPT.g=c.getContext('2d');SPT.g.imageSmoothingEnabled=false;return c}
/* 画面(CSS)の y を、キャンバスの y にする(object-fit: cover・下そろえ) */
function sptToCanvasY(sy){var c=SPT.cv,r=c.getBoundingClientRect(),s=Math.max(r.width/SPT.W,r.height/SPT.H),oy=r.height-SPT.H*s;return (sy-r.top-oy)/s}
function sptFeet(){
 var w=document.getElementById('msg'),y=SPT.FEET.max;
 if(w&&SPT.cv){var tp=w.getBoundingClientRect().top;if(tp>0)y=sptToCanvasY(tp)-SPT.FEET.gap}
 return Math.round(Math.max(SPT.FEET.min,Math.min(SPT.FEET.max,y)))}
function sptFirst(){try{var S=G.scene;return !save.ticket&&!!(S&&(S.vid==='sage_rev'||(S.d&&S.d.sage1221)))}catch(e){return false}}
function sptSway(g,img,cx,by,dw,dh,d){var w=img.naturalWidth,h=img.naturalHeight,x=Math.round(cx-dw/2),y=Math.round(by-dh),sc=Math.round(h*.58),dc=Math.round(dh*sc/h);
 if(!d){g.drawImage(img,x,y,dw,dh);return}
 g.drawImage(img,0,0,w,sc,x,y-d,dw,dc+d);g.drawImage(img,0,sc,w,h-sc,x,y+dc,dw,dh-dc)}
function sptShadow(g,cx,by,rx){var ry=Math.max(4,rx*.12);g.fillStyle='rgba(0,0,0,.45)';for(var yy=-Math.round(ry);yy<=ry;yy+=4){var half=rx*Math.sqrt(Math.max(0,1-(yy/ry)*(yy/ry)));g.fillRect(Math.round(cx-half),Math.round(by-2+yy),Math.round(half*2),4)}}
function sptDraw(){
 var g=SPT.g,b=sptImg(),tt=(typeof t==='number')?t:Date.now()/1000,dream=document.body.classList.contains('dream221');
 g.imageSmoothingEnabled=false;g.clearRect(0,0,SPT.W,SPT.H);g.drawImage(b,0,0,SPT.W,SPT.H);
 /* 炎(4コマ・14×32)。ろうそくごとに速さをずらす */
 var fl=artImg(dream?'sage-dream-flame-v1.png':'sage-hall-flame-v2.png');
 if(artOKimg(fl))SPT.CANDLES.forEach(function(c,i){var st=(.11+(i%5)*.017)*(dream?1.6:1),f=Math.floor(tt/st+i)%4;g.drawImage(fl,f*14,0,14,32,c[0]-7,c[1]-28,14,32)});
 /* 地球儀: 球だけ回す(NEAREST) */
 var gl=artImg(dream?'sage-dream-globe-v1.png':'sage-hall-globe-v2.png'),G0=SPT.GLOBE;
 if(artOKimg(gl)){var per=dream?14:8,f2=Math.floor(tt/(per/16))%16;g.drawImage(gl,f2*72,0,72,72,G0.cx-G0.d/2,G0.cy-G0.d/2,G0.d,G0.d)}
 /* 水晶の光(背景の水晶に重ねる。声が返るあいだ強く) */
 var k=(typeof DREC!=='undefined'&&DREC.glow)?DREC.glow():.25,C=SPT.CRYSTAL,tw=Math.floor(Date.now()/380),i;
 for(i=0;i<6;i++){var a=((tw+i*2)%12)/12*Math.PI*2,rr=44+((tw+i)%3)*8;g.globalAlpha=Math.min(.9,.25+k*.6);g.fillStyle='#e8f8ff';g.fillRect(Math.round(C.x+Math.cos(a)*rr)-2,Math.round(C.y+Math.sin(a)*rr)-2,4,4)}
 g.globalAlpha=1;
 /* 夢: 水晶から言葉が浮かぶ(art.js の artDreamWords を、このキャンバスで描く) */
 if(dream&&typeof artDreamWords==='function'){var keep=ca;try{ca=g;artDreamWords({x:C.x,by:C.y+150})}catch(e){}ca=keep}
 /* 賢者(玉座の前・2倍) */
 var sg=artImg('npc/hall-sage.png'),sd=Math.floor(tt*.8)%2?3:0;
 if(artOKimg(sg)){var sw=sg.naturalWidth*SPT.SAGE.z,sh=sg.naturalHeight*SPT.SAGE.z;sptShadow(g,SPT.SAGE.x,SPT.SAGE.by,sw*.5);sptSway(g,sg,SPT.SAGE.x,SPT.SAGE.by,sw,sh,sd)}
 /* ルルとキング(後ろ姿・標準の大きさ。台詞の箱のすぐ上) */
 var by=sptFeet(),lu=artImg('npc/tk-lulu-back.png'),kg=artImg('npc/tk-king-back.png'),ld=Math.floor(tt*1.1+.5)%2?3:0,kd=Math.floor(tt*1.1)%2?3:0;
 if(artOKimg(lu)){sptShadow(g,SPT.LULU.x,by,70);sptSway(g,lu,SPT.LULU.x,by,SPT.LULU.w,SPT.LULU.h,ld)}
 if(artOKimg(kg)){sptShadow(g,SPT.KING.x,by,74);sptSway(g,kg,SPT.KING.x,by,SPT.KING.w,SPT.KING.h,kd)}
 SPT.feet=by}
function sptTick(){
 SPT.raf=requestAnimationFrame(sptTick);
 var body=document.body,sv=document.getElementById('sceneView'),want=!!(body&&body.classList.contains('sage221')&&sv&&!sv.hidden&&sptReady()&&!SPT.hidden);
 if(want!==SPT.on){SPT.on=want;body.classList.toggle('pt1221',want)}
 if(body)body.classList.toggle('ptfirst',want&&sptFirst());
 try{if(body)body.classList.toggle('oath1221',!!(sv&&!sv.hidden&&G.scene&&G.scene.d&&G.scene.d.oath))}catch(e){}
 if(!want){if(body&&body.classList.contains('sage221'))sptImg();return}
 if(!sptCanvas())return;
 try{sptDraw()}catch(e){}}
try{window.SPT=SPT;sptStyle();sptTick()}catch(e){}
