/* ===== 2027-01-02 試作2: 人柄は、会話とふるまいで見せる(本編のページには入れていない) =====
 *  - 場面の d.ev2={番:起きる事}。その番の相手の一言の前に、絵の中で短い出来事が起きる(1〜3秒)。プロフィールの表示は無い
 *  - 絵は今ある物だけ(店の人・お菓子は、いまの背景から切り出した物)。箱と券だけは、四角を重ねた仮の絵 */
var STORY2=(function(){
 var A={},K={},C={},gone=artImgS('tart-gone-1.png'),gone2=artImgS('tart-gone-2.png'),tart=artImgS('tart.png'),man=artImgS('man.png');
 function artImgS(f){var i=new Image();i.src='a/s2/'+f;return i}
 function now(){return performance.now()}
 function ok(i){return i.complete&&i.naturalWidth>0}
 function reset(){A={};K={};C={};view();if(window.__ny4)__ny4.reset()}
 /* ---- 寄り: 出来事の所だけ、絵を大きく見せる(小さい人の動きが見えるように)。引き=view() ---- */
 /* 2027-01-02 直し: ページの見た目の拡大(CSS)だと横幅がはみ出し、絵のマイクが画面の外へ出ていた。描き終えた絵の中で、見せる所だけを引きのばす */
 var V0=[0,0,1536],V1=V0,VT=0,VM=0;
 function rect(){var p=VM?Math.min(1,(now()-VT)/VM):1;p=1-(1-p)*(1-p);return [0,1,2].map(function(i){return V0[i]+(V1[i]-V0[i])*p})}
 function view(x,y,w,ms){V0=ms?rect():[x||0,y||0,w||1536];V1=[x||0,y||0,w||1536];VT=now();VM=ms||0}
 function zoom(){var q=rect();if(q[2]>=1535)return;ca.save();ca.setTransform(1,0,0,1,0,0);ca.imageSmoothingEnabled=false;f0.call(ca,cvA,Math.round(q[0]),Math.round(q[1]),Math.round(q[2]),Math.round(q[2]*.625),0,0,1536,960);ca.restore()}
 /* キングの描かれた大きさ(店の人をそろえる)と、カウンターの店の人の場所を覚える */
 var P=CanvasRenderingContext2D.prototype,f0=P.drawImage;
 P.drawImage=function(im){try{if(im&&im.src&&/hall-king-back|tk-king-back/.test(im.src)&&this===ca){var a=arguments,n=a.length,y=n===9?a[6]:a[2],h=n===9?a[8]:n===5?a[4]:im.naturalHeight;if(K.t!==t){K={t:t,y0:y,y1:y+h}}else{K.y0=Math.min(K.y0,y);K.y1=Math.max(K.y1,y+h)}}}catch(e){}return f0.apply(this,arguments)};
 var cn0=artCounterNpc;artCounterNpc=function(img,x,top,clip,d,z){var hop=on()&&A.hop?hopY(now()-A.hop,420,26):0;C={x:x,top:top-hop,z:z||1,clip:clip};return cn0(img,x,top-hop,clip,d,z)};
 function on(){return !!(G.view==='scene'&&G.scene&&G.scene.d&&G.scene.d.ev2)}
 function hopY(e,per,h){return e<0||e>per*2?0:Math.round(Math.abs(Math.sin(e/per*Math.PI))*h)}
 /* ---- 音(このゲームの中で作った音) ---- */
 function noise(at,len,vol,fq){Snd.fxp(function(X,m){var n=Math.floor(X.sampleRate*len),b=X.createBuffer(1,n,X.sampleRate),d=b.getChannelData(0);for(var i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,2);var s=X.createBufferSource(),g=X.createGain(),f=X.createBiquadFilter();f.type='bandpass';f.frequency.value=fq;g.gain.value=vol;s.buffer=b;s.connect(f);f.connect(g);g.connect(m);s.start(X.currentTime+at)})}
 function crunch(){noise(0,.07,.5,2600);noise(.06,.09,.4,1500)}
 function foot(){noise(0,.05,.45,420)}
 function beep(a){Snd.fxp(function(X,m){a.forEach(function(q){var o=X.createOscillator(),g=X.createGain(),T=X.currentTime+q[1];o.type='square';o.frequency.value=q[0];g.gain.setValueAtTime(.05,T);g.gain.setTargetAtTime(0,T+.06,.02);o.connect(g);g.connect(m);o.start(T);o.stop(T+.2)})})}
 /* ---- 出来事 ---- */
 function steps(ms,gap){for(var x=0;x<ms;x+=gap)later(x,foot)}
 var EV={
  eat:function(go){view(200,282,1000,700);later(650,function(){A.g1=1;A.eat={t0:now(),n:3,hold:2,per:560,from:[678,595]};[620,1180].forEach(function(x){later(x,crunch)});later(1700,go)})},   /* 食べ終わらないうちに、ルルが気づく */
  notice:function(go){A.eat=null;A.crumb=1;A.mark=now();A.hop=now();beep([[880,0],[1320,.07]]);later(1000,function(){A.mark=0;go()})},
  eat2:function(go){A.g2=1;A.eat={t0:now(),n:2,per:620,from:[786,595]};[680,1300].forEach(function(x){later(x,crunch)});later(1750,function(){A.eat=null;go()})},
  run:function(go){view(290,345,820,600);A.man={x0:150,x1:490,t0:now(),ms:1500};A.ticket=1;steps(1450,170);later(1750,function(){A.puff=1;go()})},
  leave:function(go){A.puff=0;A.man={x0:490,x1:180,t0:now(),ms:1700};steps(1600,190);later(1900,function(){A.man=null;A.box=1;beep([[660,0],[880,.09]]);later(500,go)})},
  /* ここから下は、また会いに行く話(試作3 staffmeet0102) */
  spot:function(go){view(200,282,1000,600);later(500,function(){A.mark=now();A.hop=now();beep([[880,0],[1320,.07]])});later(1400,function(){A.mark=0;go()})},
  box:function(go){A.shut=1;beep([[660,0],[880,.09]]);later(450,go)},
  peek:function(go){A.shut=0;A.peek=1;beep([[300,0],[220,.14]]);later(1000,go)},
  tada:function(go){A.eat=null;A.tada=now();beep([[523,0],[659,.1],[784,.2],[1047,.32]]);later(900,go)},
  wave:function(go){A.box=0;A.man={x0:180,x1:380,t0:now(),ms:700};steps(650,170);later(900,function(){A.hop=now();go()})}};
 var nt0=npcTurn;npcTurn=function(){var S=G.scene,k=!G.camp&&on()&&S.d.ev2[G.ti];if(G.ti===2&&A.ticket&&!G.camp)A.ticket=0;if(G.ti===4)A.peek=0;if(k&&!S['ev'+G.ti]){S['ev'+G.ti]=1;A.ev=[S.vid,G.ti];clearPanel();G.phase='npc';setMsgInstant('','');(EV[k]||__ny4.EV[k])(nt0);return}return nt0()};
 /* 自分の番のあとの決まり文句(Certainly. など)と、場面の終わりの褒め言葉は、話の流れを切るので入れない */
 var as0=ackSkip;ackSkip=function(){return on()||as0()};
 var av0=advance;advance=function(){if(on()&&!G.camp){var T=G.scene.turns[G.ti];if(G.ti===G.scene.turns.length-1&&(!T.rep||T.repd)){if(G.scene.d.free3){A.tada=A.peek=A.shut=0;MEET3.talk();return}G.ti++;G.phase='clear';clearPanel();if(/^(s2_gate|s4_meet)$/.test(G.scene.vid))Snd.jingle('clear');later(900,finishScene);return}}return av0.apply(this,arguments)};
 var ss0=startScene;startScene=function(){reset();var x=ss0.apply(this,arguments);if(window.__ny4&&__ny4.on())__ny4.begin(G.scene.vid);return x};
 /* ---- 絵 ---- */
 function r(c,x,y,w,h){ca.fillStyle=c;ca.fillRect(Math.round(x),Math.round(y),w,h)}
 function bang(x,y){r('#05070f',x-22,y-52,44,46);r('#ffc72c',x-18,y-48,36,38);r('#05070f',x-4,y-43,8,18);r('#05070f',x-4,y-20,8,7);r('#05070f',x-4,y-6,8,6)}
 function bitten(x,y,z,n,im){   /* お菓子。n=かじった数。右から四角く減る。im=上の色を変えたお菓子 */
  if(!ok(tart))return;var w=im?im.naturalWidth||im.width:tart.naturalWidth,h=im?im.naturalHeight||im.height:tart.naturalHeight,W=w*z,H=h*z,u=4*z;ca.save();ca.beginPath();
  if(!n)ca.rect(x,y,W,H);else{var e=W*(1-.3*n);ca.rect(x,y,Math.max(0,e-u*3),H);ca.rect(x,y+u*3,e-u*1.5,H-u*6);ca.rect(x,y+H*.62,e,H*.38)}ca.clip();ca.imageSmoothingEnabled=false;f0.call(ca,im||tart,x,y,W,H);ca.restore()}
 function drawShop(){
  if(A.g1&&ok(gone))f0.call(ca,gone,622,552);if(A.g2&&ok(gone2))f0.call(ca,gone2,731,552);
  if(!C.z)return;var mx=C.x,my=C.top+47*C.z;
  if(A.crumb){r('#c9772b',mx-18,my+6,5,5);r('#f0b24a',mx+14,my+2,5,5);r('#c9772b',mx+22,my+9,4,4)}
  if(A.eat){var e=now()-A.eat.t0,p=Math.min(1,e/380),n=Math.max(0,Math.min(A.eat.hold||A.eat.n,Math.floor((e-60)/A.eat.per))),z=.72,w=tart.naturalWidth*z,h=tart.naturalHeight*z,x=A.eat.from[0]+(mx-A.eat.from[0])*p,y=A.eat.from[1]+(my+14-A.eat.from[1])*p;if(n<A.eat.n)bitten(x-w/2,y-h/2+(p>=1&&Math.floor(e/140)%2?3:0),z,n);if(p>=1&&n>0)for(var i=0;i<3;i++)r(i%2?'#f0b24a':'#c9772b',mx-30+i*28,my+30+((e/9+i*13)%34),5,5)}
  if(A.mark)bang(mx+112,C.top+62);
  var T=G.scene.turns[4];if(G.scene.vid==='s2_shop'){if(T&&T.repd)boxShut(850,590);return}
  T=G.scene.turns[1];if(G.scene.vid==='s3_back'&&T&&T.repd&&G.ti===1&&K.y1){r('#05070f',984,K.y0-34,74,46);r('#ffffff',988,K.y0-30,66,38);r('#2a6fd0',988,K.y0-30,66,11);r('#05070f',996,K.y0-12,28,4);r('#05070f',996,K.y0-3,18,4)}
  if(A.shut)boxShut(850,590);
  if(A.peek){tray(470,590,520,230);bitten(520,650,1.7,0);bitten(760,650,1.7,1)}
  if(A.tada){var q=G.scene.turns[2],n=G.scene.vid==='s3_cake'&&q&&q.repd?1:0,k=now()-A.tada,u=Math.round(Math.max(0,1-k/260)*60);tray(500,590,460,250);bitten(570,616+u,2.9,n,tintOf(MEET3.word()));if(n&&!A.cr){A.cr=1;crunch()}
   for(var i=0;i<6;i++)if((Math.floor(k/260)+i)%3){var sx=[486,520,930,956,700,820][i],sy=[640,570,580,700,560,566][i];r('#ffc72c',sx,sy-10,6,26);r('#ffc72c',sx-10,sy,26,6)}}}
 function tray(x,y,w,h){r('#05070f',x-10,y-10,w+20,h+20);r('#f4f1e8',x-5,y-5,w+10,h+10);r('#8a4a24',x,y,w,h);r('#c8733a',x+14,y+14,w-28,h-28);r('#fff6e0',x+28,y+28,w-56,h-56)}
 /* 新しいお菓子: 今の絵の、黄色いクリームの所だけを、話した物の色にぬりかえる(仮の絵) */
 var TN={};
 function tintOf(w){var c=MEET3.color(w);if(!c||!ok(tart))return null;if(TN[c])return TN[c];var W=tart.naturalWidth,H=tart.naturalHeight,cv=document.createElement('canvas');cv.width=W;cv.height=H;var x=cv.getContext('2d');f0.call(x,tart,0,0);
  try{var d=x.getImageData(0,0,W,H),p=d.data,R=parseInt(c.slice(0,2),16),Gg=parseInt(c.slice(2,4),16),B=parseInt(c.slice(4),16);for(var i=0;i<p.length;i+=4){var X=(i/4)%W,Y=Math.floor(i/4/W),ex=(X-W/2)/(W*.43),ey=(Y-H*.33)/(H*.3);if(p[i+3]&&ex*ex+ey*ey<1){var l=Math.min(1.12,.42+(p[i]*.3+p[i+1]*.59+p[i+2]*.11)/255*.85);p[i]=R*l;p[i+1]=Gg*l;p[i+2]=B*l}}x.putImageData(d,0,0)}catch(e){return null}
  return TN[c]=cv}
 /* 自由に話す所のふるまい: 考えているあいだは、つまみ食い。話した物が決まると、ぴょんとはねる */
 function nibble(y){if(window.__ny4&&__ny4.on()){if(y)__ny4.serve();return}if(y){if(A.g1)A.g2=1;A.g1=1;A.eat={t0:now(),n:3,hold:2,per:760,from:[678,595]};[820,1580].forEach(function(x){later(x,function(){if(A.eat)crunch()})})}else{if(A.eat)A.crumb=1;A.eat=null}}
 function idea(){A.mark=now();A.hop=now();beep([[880,0],[1320,.07]]);later(900,function(){A.mark=0})}
 function boxShut(x,y){r('#5b2f17',x,y,132,76);r('#c8733a',x+5,y+5,122,66);r('#e0915a',x+5,y+5,122,16);r('#fff6e0',x+58,y+5,16,66)}
 function boxOpen(){var x=440,y=372,w=640,h=276;r('#05070f',x-10,y-10,w+20,h+20);r('#f4f1e8',x-5,y-5,w+10,h+10);r('#8a4a24',x,y,w,h);r('#c8733a',x+14,y+14,w-28,h-28);r('#fff6e0',x+30,y+30,w-60,h-60);var z=1.5;[0,1,2].forEach(function(i){bitten(x+44+i*188,y+84,z,i===2?1:0)});if(Math.floor(now()/420)%2)r('#ffc72c',x+44+2*188+40,y+46,20,20),r('#ffc72c',x+44+2*188+46,y+66,8,8)}
 function manAt(){var m=A.man;if(!m)return null;var e=(now()-m.t0)/m.ms,p=Math.max(0,Math.min(1,e));return {x:m.x0+(m.x1-m.x0)*p,mv:p<1,e:now()-m.t0}}
 function drawGate(){
  var m=manAt();if(m&&ok(man)&&K.y1){var H=Math.round((K.y1-K.y0)*1.04),W=Math.round(man.naturalWidth*H/man.naturalHeight),by=K.y1,hop=m.mv?Math.round(Math.abs(Math.sin(m.e/85))*18):A.hop?hopY(now()-A.hop,420,24):0,pf=A.puff&&!m.mv?(Math.floor(now()/230)%2?5:0):0;
   artShadowP(m.x,by,Math.round(W*1.05));ca.save();ca.imageSmoothingEnabled=false;f0.call(ca,man,Math.round(m.x-W/2),by-H-hop+pf,W,H-pf);ca.restore();
   if(m.mv){var s=A.man.x1>A.man.x0?-1:1;for(var i=0;i<3;i++){var q=(m.e/260+i*.33)%1;r('rgba(214,208,196,'+(1-q)+')',m.x+s*(W*.4+q*60),by-10-q*26-i*4,14-q*6,14-q*6)}}
   if(pf!==undefined&&A.puff&&!m.mv){var d=Math.floor(now()/300)%3;r('#8fd0f0',m.x+W*.42,by-H+10+d*8,8,12);r('#8fd0f0',m.x-W*.5,by-H+26+d*8,8,12)}
   if(A.ticket){var tx=m.x+W*.36,ty=by-H*.56-hop;r('#05070f',tx,ty,62,38);r('#ffffff',tx+4,ty+4,54,30);r('#2a6fd0',tx+4,ty+4,54,9);r('#05070f',tx+10,ty+19,22,4);r('#05070f',tx+10,ty+26,14,4)}
   if(SAYN240()&&speaker&&!luTalk)artBubble(m.x+W*.3,by-H-24)}
  if(A.box)boxOpen()}
 var ad0=artDep;artDep=function(){var ny=on()&&/^s4_/.test(G.scene.vid);if(ny)__ny4.before();var x=ad0.apply(this,arguments);if(ny){__ny4.people();__ny4.over();zoom()}else if(on()){if(G.scene.vid!=='s2_gate')drawShop();else drawGate();zoom()}return x};
 window.STORY2T=function(){return A.ev};   /* 点検用: いま起きている出来事 */
 return {reset:reset,nibble:nibble,idea:idea,near:function(){if(window.__ny4&&__ny4.on())__ny4.near();else view(200,282,1000,500)},view:view,c:function(){return C},h:{r:r,bang:bang,beep:beep,foot:foot,crunch:crunch,tray:tray,bitten:bitten,f0:f0},st:function(){return A},ok:function(){return ok(gone)&&ok(gone2)&&ok(tart)&&ok(man)}}})();
