/* ===== 2027-01-02 試作4: 列を待たせない店(ニューヨークのベーグル屋)の絵の動き(本編のページには入っていない) =====
 *  - 人の絵・背景・ベーグル・袋は、全部いまある絵。メニュー板の文字と、上の色(話した物の色)だけコードで描く */
var NYC4=(function(){
 var N={},T0=0,BG=img('bagel.png'),BAG=img('ny-bag.png'),PP=['man-suit-2','woman-blonde-suit','backpacker','man-suit-1','woman-hijab','man-dashiki'].map(function(n){return img('ny-'+n+'.png')}),SL=[1010,905,800,695,590,485],TN={};
 function img(f){var i=new Image();i.src='a/s2/'+f;return i}
 function ok(i){return i.complete&&i.naturalWidth>0}
 function now(){return performance.now()}
 function dep(){return ART.s4ny.dep}
 function H(){return STORY2.h}
 function A(){return STORY2.st()}
 function two(k,l,jump){N.k=k;N.l=l;if(jump){dep().king.x=k;dep().lulu.x=l}}
 function on(){return !!(G.scene&&/^s4_/.test(G.scene.vid))}
 function row(xs){N.q=xs.map(function(x,i){return {i:i,x:x,t:x}})}
 function behind(){var k=0;N.q.forEach(function(p){if(!p.out&&k<SL.length)p.t=SL[k++]})}
 function serve(){var p=N.q.filter(function(p){return !p.out}).sort(function(a,b){return b.x-a.x})[0];if(p){p.out=1;p.t=1680;p.bub=1}H().beep([[988,0]])}
 function reset(){N={q:[],hop:0};T0=0;if(!G.scene&&!ART.s4ny)return;two(1240,1130,1)}
 /* 場面の始まりの並び方 */
 function begin(v){if(v==='s4_meet'){two(1000,890,1);row([1240,1120,770,660,550,440])}else if(v==='s4_back'){two(560,450,1);row([1240,1130,1020,910,800,690])}else{two(1240,1130,1);row(SL)}}
 function near(ms){STORY2.view(400,250,1136,ms==null?700:ms)}
 function shout(){var a=A();a.mark=now();a.hop=now();H().beep([[440,0],[330,.1]]);later(1000,function(){a.mark=0})}
 var EV={
  nyline:function(go){later(350,serve);later(1150,serve);later(2000,go)},
  nyfront:function(go){two(1240,1130);behind();near(900);later(1300,function(){H().beep([[988,0]]);go()})},
  nypush:function(go){N.hop=now();[0,170,340,510].forEach(function(x){later(x,H().foot)});later(900,go)},
  nyhold:function(go){near(0);N.stop=now();shout();later(1100,function(){N.stop=0;go()})},
  nybag:function(go){near(0);N.bag=1;H().beep([[660,0],[880,.09]]);later(550,go)},
  nylong:function(go){later(700,go)},
  nycall:function(go){shout();later(500,function(){two(1240,1130);behind();near(1100)});[700,900,1100,1300,1500].forEach(function(x){later(x,H().foot)});later(2200,go)},
  nymenu:function(go){later(500,function(){STORY2.view(330,70,920,700);H().beep([[523,0],[659,.1],[784,.2],[1047,.32]])});later(2100,go)},
  nyhot:function(go){near(700);later(600,function(){N.bub=1;H().beep([[880,0],[988,.08]])});later(1300,go)},
  nymine:function(go){N.bag=0;N.tray=now();H().beep([[660,0],[880,.09]]);later(900,go)},
  nygone:function(go){near(700);later(500,function(){shout();N.q.forEach(function(p,i){p.bub=1;p.out=1;p.t=1700+i*60})});later(2100,go)},
  nyspot:function(go){near(600);later(500,shout);later(1500,go)}};
 function tint(w){var c=MEET3.color(w);if(!c||!ok(BG))return BG;if(TN[c])return TN[c];var W=BG.naturalWidth,Hh=BG.naturalHeight,cv=document.createElement('canvas');cv.width=W;cv.height=Hh;var x=cv.getContext('2d');x.drawImage(BG,0,0);
  try{var d=x.getImageData(0,0,W,Hh),p=d.data,R=parseInt(c.slice(0,2),16),g=parseInt(c.slice(2,4),16),B=parseInt(c.slice(4),16);for(var i=0;i<p.length;i+=4){var X=(i/4)%W,Y=Math.floor(i/4/W),l=(p[i]*.3+p[i+1]*.59+p[i+2]*.11)/255,e=Hh*.62+[0,8,3,10,2,7][Math.floor(X/8)%6];if(p[i+3]&&l>.5&&Y<e){l=Math.min(1.1,.3+l*.95);p[i]=R*l;p[i+1]=g*l;p[i+2]=B*l}}x.putImageData(d,0,0);[[30,16],[52,12],[70,20],[22,32],[78,38],[36,28],[62,30],[20,46],[82,52]].forEach(function(q,i){x.fillStyle=i%2?'#ffffff':'#fff2a8';x.fillRect(q[0],q[1],4,4)})}catch(e){return BG}
  return TN[c]=cv}
 function pic(im,x,y,z){ca.save();ca.imageSmoothingEnabled=false;H().f0.call(ca,im,Math.round(x),Math.round(y),Math.round((im.naturalWidth||im.width)*z),Math.round((im.naturalHeight||im.height)*z));ca.restore()}
 function text(s,x,y,px,w,c){ca.save();ca.fillStyle=c;ca.textAlign='left';ca.textBaseline='alphabetic';do{ca.font='800 '+px+'px "M PLUS Rounded 1c",sans-serif';px-=4}while(px>20&&ca.measureText(s).width>w);ca.fillText(s,x,y);ca.restore()}
 function board(w){var r=H().r,b=tint(w);r('#f9ead6',650,137,563,198);pic(b,668,158,1.65);r('#e8452c',862,152,118,44);text('NEW!',872,187,36,100,'#ffffff');text(w.toUpperCase(),862,258,62,340,'#1f2a4d');text('BAGEL',862,320,62,340,'#1f2a4d');r('#f9ead6',362,164,130,134);pic(b,376,184,1.02)}
 function bubble(x,y,b){var r=H().r;r('#05070f',x-27,y-50,54,46);r('#ffffff',x-23,y-46,46,38);r('#05070f',x-4,y-6,10,6);pic(b,x-19,y-44,.38)}
 function step(){var n=now(),d=T0?Math.min(.1,(n-T0)/1000):0;T0=n;var D=dep();function mv(x,t,v){return x<t?Math.min(t,x+v*d):Math.max(t,x-v*d)}D.king.x=mv(D.king.x,N.k,620);D.lulu.x=mv(D.lulu.x,N.l,620);N.q.forEach(function(p){p.mv=Math.abs(p.t-p.x)>1;p.x=mv(p.x,p.t,p.out?560:300)});
  N.q=N.q.filter(function(p){return p.x<1650});if(G.phase==='free'&&N.q.length<5)N.q.push({i:(N.c=(N.c||0)+1)%6,x:-60,t:SL[5]}),behind()}
 /* 人はキングより先に描く: 場面の絵の前に呼ばれる */
 function people(){var r=H().r,b=tint(MEET3.word());N.q.slice().sort(function(a,b){return a.x-b.x}).forEach(function(p){var im=PP[p.i%PP.length];if(!ok(im))return;var h=122,w=Math.round(im.naturalWidth*h/im.naturalHeight),hop=p.mv?Math.round(Math.abs(Math.sin(now()/90+p.i))*9):N.hop&&now()-N.hop<900?Math.round(Math.abs(Math.sin((now()-N.hop)/110+p.i))*12):0,by=p.by||941;
   artShadowP(p.x,by,Math.round(w*1.05));ca.save();ca.imageSmoothingEnabled=false;H().f0.call(ca,im,Math.round(p.x-w/2),by-h-hop,w,h);ca.restore();
   if(p.out&&ok(BAG))pic(BAG,p.x+w*.2,by-52-hop,.62);
   if(N.stop)H().bang(p.x,by-h-6);else if(N.bub&&!p.out)bubble(p.x,by-h-8,b)})}
 function over(){var a=A(),c=STORY2.c(),r=H().r,w=MEET3.word(),v=G.scene.vid;
  if(w&&(v==='s4_cake'||v==='s4_again'))board(w);
  if(a.mark&&c.z)H().bang(c.x-118*1,c.top+70);
  if(N.bag&&ok(BAG))pic(BAG,1228,606-BAG.naturalHeight*1.25,1.25);
  if(N.tray){var q=G.scene.turns[2],n=q&&q.repd?1:0,k=now()-N.tray,u=Math.round(Math.max(0,1-k/260)*60),b=tint(w);H().tray(640,548,430,262);H().bitten(728,572+u,2.35,n,b);if(n&&!N.cr){N.cr=1;H().crunch()}
   for(var i=0;i<6;i++)if((Math.floor(k/260)+i)%3){var sx=[626,660,1040,1086,820,930][i],sy=[610,540,546,690,530,536][i];r('#ffc72c',sx,sy-10,6,26);r('#ffc72c',sx-10,sy,26,6)}}}
 return {on:on,reset:reset,begin:begin,EV:EV,near:function(){N.tray=N.bag=0;N.bub=0;near(500)},serve:serve,before:step,people:people,over:over,st:function(){return N},ok:function(){return ok(BG)&&ok(BAG)&&PP.every(ok)}}})();
window.__ny4=NYC4;
