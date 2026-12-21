/* ===== 2026-12-21(キング提案・決定): ジュエルの滝に「滝を見る」全画面の眺める場面(シンガポールのページだけ) =====
   ・ジュエルの滝の場面(sin_x_dep_jewel)の会話が終わったとき、▶ Watch the waterfall.(▶ Let's go to the gate.)を出す(英文だけ・選んだ1文だけ見本の声。タスク240の決まり)。
     任意の寄り道で、必須の進行・日付・お金・セーブには何も足さない。オーロラ(ロヴァニエミ)と同じ「場面のあとに選ぶ」方式。
   ・「滝を見る」: 縦長の背景 sin-jewel-portrait-v2-realphoto.webp(キングの実写真が元。864×1536)を画面いっぱいに出し、セリフなしでただ眺める。タップで選択に戻る。
   ・色変化: 滝とドームの格子(赤く光るところ)だけを別の層にして、CSS の hue-rotate で一緒に色を変える(実物と同じ 赤→黄→白→青→赤。緑・紫は通らない。白は彩度を下げて明るく)。
     光る所の見分けは、絵の赤さ(R が G・B より十分に大きい)。左の橋は滝ではないので外す。絵を描き直さない(元の絵の画素の色相を回すだけ)。ぼかさない(pixelated)。
   ・空中ネット(段階4・2026-12-21): ▶ Bounce on the sky net. 豆キングがネットで跳ねる。着地の瞬間にタップすると高く跳ぶ。4回決めると上まで跳んで、上から滝を見る。
     失敗の罰はない(高さが上がらないだけ)。✕ でいつでも戻る。終わったら Again / Back。ルルは英語だけで応援(Higher! / You can do it! / Almost!)、声はルルの声(日本語の声はなし)。
     絵: 背景は同じ縦長の実写真の絵。ネットは画面の下の帯(コードで描く)。キングとルルは今ある立ち絵(wide-king-idle / wide-lulu-idle)。新しい絵は描かない。 */
var JW={vid:'sin_x_dep_jewel',bg:'sin-jewel-portrait-v2-realphoto.webp',W:864,H:1536,q:'What shall we do?',
 opts:[['view','Watch the waterfall.'],['net','Bounce on the sky net.'],['go',"Let's go to the gate."]],
 BRIDGE:[0,740,310,1010],   /* 左の橋(x0〜310・y740〜1010)は色を回さない */
 layers:null,ov:null};
function jwCss(){if(document.getElementById('jw1221css'))return;var s=document.createElement('style');s.id='jw1221css';
 s.textContent='#jw1221{position:fixed;inset:0;z-index:10050;background:#000;cursor:pointer}'
  +'#jw1221 .jwl,#jw1221 .jwh{position:absolute;inset:0}#jw1221 canvas{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center;image-rendering:pixelated;image-rendering:crisp-edges}'
  +'#jw1221 .jwh canvas{animation:jwHue 24s linear infinite}'
  /* 実物の色の順(赤→黄→白→青→赤)。緑や紫を通らないよう、黄から青・青から赤へは白っぽくしたまま色相を切りかえる */
  +'@keyframes jwHue{0%,18%{filter:hue-rotate(0deg) saturate(1) brightness(1)}24%,40%{filter:hue-rotate(72deg) saturate(1) brightness(1.05)}46%,54%{filter:hue-rotate(72deg) saturate(.15) brightness(1.3)}'
  +'54.2%{filter:hue-rotate(230deg) saturate(.15) brightness(1.3)}60%,78%{filter:hue-rotate(230deg) saturate(1) brightness(1)}84%{filter:hue-rotate(230deg) saturate(.15) brightness(1.15)}84.2%{filter:hue-rotate(360deg) saturate(.15) brightness(1.15)}90%,100%{filter:hue-rotate(360deg) saturate(1) brightness(1)}}'
  +'#jw1221 .jwtap{position:absolute;right:12px;bottom:max(12px,env(safe-area-inset-bottom,0px));color:#f4f1e8;font-size:20px;opacity:.75;animation:jwTap 1.2s steps(2) infinite}@keyframes jwTap{50%{opacity:.25}}';
 document.head.appendChild(s)}
/* 背景を2つの層に分ける: base=光る所を暗くした絵 / glow=光る所だけ(アルファ=光る強さ)。1回だけ作る */
function jwLayers(img){
 if(JW.layers)return JW.layers;
 var W=JW.W,H=JW.H,c=document.createElement('canvas');c.width=W;c.height=H;var g=c.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(img,0,0,W,H);
 var d=g.getImageData(0,0,W,H),p=d.data,b=g.createImageData(W,H),h=g.createImageData(W,H),bp=b.data,hp=h.data,B=JW.BRIDGE,n=0;
 for(var y=0;y<H;y++)for(var x=0;x<W;x++){var i=(y*W+x)*4,R=p[i],G0=p[i+1],Bl=p[i+2],mx=G0>Bl?G0:Bl;
  var a=Math.max(0,Math.min(1,(R-mx-25)/60))*Math.max(0,Math.min(1,(R-70)/60));
  if(x>=B[0]&&x<B[2]&&y>=B[1]&&y<B[3])a=0;
  if(a>0)n++;
  bp[i]=Math.round(R*(1-a));bp[i+1]=Math.round(G0*(1-a));bp[i+2]=Math.round(Bl*(1-a));bp[i+3]=255;
  hp[i]=R;hp[i+1]=G0;hp[i+2]=Bl;hp[i+3]=Math.round(a*255)}
 var cb=document.createElement('canvas'),ch=document.createElement('canvas');cb.width=ch.width=W;cb.height=ch.height=H;
 cb.getContext('2d').putImageData(b,0,0);ch.getContext('2d').putImageData(h,0,0);
 JW.layers={base:cb,glow:ch,cover:n/(W*H)};return JW.layers}
function jwView(back){
 jwCss();var img=(typeof artImg==='function')?artImg(JW.bg):null;
 function open(){
  var L=null;try{L=jwLayers(img)}catch(e){L=null}
  var o=document.createElement('div');o.id='jw1221';o.setAttribute('role','img');o.setAttribute('aria-label','Jewel waterfall');
  var w1=document.createElement('div');w1.className='jwl';var w2=document.createElement('div');w2.className='jwh';
  if(L){w1.appendChild(L.base);w2.appendChild(L.glow)}else if(img){var cv=document.createElement('canvas');cv.width=JW.W;cv.height=JW.H;var cg=cv.getContext('2d');cg.imageSmoothingEnabled=false;cg.drawImage(img,0,0,JW.W,JW.H);w1.appendChild(cv)}
  o.appendChild(w1);o.appendChild(w2);var tp=document.createElement('div');tp.className='jwtap';tp.textContent='▼';o.appendChild(tp);
  document.body.appendChild(o);JW.ov=o;
  var t0=Date.now();
  o.addEventListener('click',function(){if(Date.now()-t0<600)return;try{o.remove()}catch(e){}JW.ov=null;if(back)back()})}   /* セリフなしで眺める。タップで戻る */
 if(img&&img.complete&&img.naturalWidth)open();
 else if(img&&!img.bad){var tm=setTimeout(function(){if(back)back()},8000);img.addEventListener('load',function(){clearTimeout(tm);open()},{once:true});img.addEventListener('error',function(){clearTimeout(tm);if(back)back()},{once:true})}
 else if(back)back()}
/* 場面のあとの選択(英文だけ・読み上げない。選んだ1文だけ見本の声) */
function jwMenu(S,k){
 var sid=G.sid;G.phase='jw';clearPanel();
 try{setMsgInstant(JW.q,'Lulu');say(JW.q,.95,1.35,null,'lulu')}catch(e){}
 var box=el('div','dqbox jw1221'),bs=[];
 JW.opts.forEach(function(o){var b=el('button','dq');b.type='button';b.dataset.jw=o[0];b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',o[1]));
  b.addEventListener('click',function(){if(G.sid!==sid||G.phase!=='jw')return;G.phase='jwgo';stopSay();
   var go=function(){if(G.sid!==sid)return;
    if(o[0]==='view'){jwView(function(){if(G.sid===sid)jwMenu(S,k)});return}
    if(o[0]==='net'&&typeof jwNet==='function'){jwNet(function(){if(G.sid===sid)jwMenu(S,k)});return}
    k()};
   try{say(o[1],.95,1,go)}catch(e){go()}});
  box.appendChild(b);bs.push(b)});
 panel.appendChild(box);
 function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});sel(0)}
window.__jwGate=function(S,k){if(!S||S.vid!==JW.vid)return false;try{jwMenu(S,k);return true}catch(e){return false}};

/* ===== 段階4(2026-12-21 キング決定): ジュエルの空中ネット(キャノピーパーク)の寄り道ミニゲーム。ニューヨークのスケートと同じ作り =====
   寄り道: 進行・日数・お金・セーブの「済み」に何も足さない。罰なし。✕ でいつでも選択にもどる。画面の文字は英語の短い一言と記号だけ。 */
var JWN={W:864,H:1536,NETY:1352,NX0:270,NX1:594,KX:432,KH:112,LX:228,LH:84,   /* ネットとルルは、遊ぶあいだ(1.5倍)も画面に入る幅 */

 G:1500,H0:170,STEP:150,NEED:4,DIP:.26,PRE:.13,LOCK:.3,ZOOM:1.5,
 LINES:{start:"Let's bounce! Tap when you land.",up:'Higher!',miss:'Almost!',push:'You can do it!',top:'Wow! Look at the waterfall!'},
 st:null,root:null};
function jwnCss(){if(document.getElementById('jwn1221css'))return;var s=document.createElement('style');s.id='jwn1221css';
 s.textContent='#jwn1221{position:fixed;inset:0;z-index:10060;background:#000;overflow:hidden;touch-action:manipulation;user-select:none;-webkit-tap-highlight-color:transparent}'
  +'#jwn1221 .zw{position:absolute;inset:0;transform-origin:50% 100%;transition:transform 2.2s ease-in-out}'
  +'#jwn1221 .zw>div{position:absolute;inset:0}#jwn1221 canvas{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center bottom;image-rendering:pixelated;image-rendering:crisp-edges}'
  +'#jwn1221 .jwh canvas{animation:jwHue 24s linear infinite}'
  +'#jwn1221 .cx{position:absolute;left:10px;top:calc(env(safe-area-inset-top,0px) + 10px);z-index:3;min-width:44px;min-height:44px;font:800 20px/1 monospace;color:#fff;background:rgba(16,19,31,.78);border:3px double #fff;border-radius:6px}'
  +'#jwn1221 .bub{position:absolute;z-index:2;left:64px;right:72px;top:calc(env(safe-area-inset-top,0px) + 12px);padding:7px 12px;font:800 18px/1.3 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:#fffaf0;border:3px solid #10131f;border-radius:6px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
  +'#jwn1221 .bub[hidden]{display:none}'
  +'#jwn1221 .dots{position:absolute;z-index:2;right:12px;top:calc(env(safe-area-inset-top,0px) + 18px);display:flex;flex-direction:column;gap:6px}'
  +'#jwn1221 .dots i{width:14px;height:14px;background:rgba(16,19,31,.45);border:2px solid #fff}#jwn1221 .dots i.on{background:#ffc72c;border-color:#10131f}'
  +'#jwn1221 .opt{position:absolute;z-index:3;left:22%;right:22%;bottom:18%;display:flex;flex-direction:column;padding:6px 10px;background:#fffaf0;border:3px double #10131f;border-radius:4px}'
  +'#jwn1221 .opt[hidden]{display:none}#jwn1221 .opt button{min-height:46px;text-align:left;padding:4px 6px 4px 26px;font:800 20px/1.2 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:transparent;border:0;position:relative}'
  +'#jwn1221 .opt button:first-child:before{content:"\\25B6";position:absolute;left:4px;top:50%;transform:translateY(-50%)}';
 document.head.appendChild(s)}
function jwNet(back){
 jwCss();jwnCss();var img=(typeof artImg==='function')?artImg(JW.bg):null,N=JWN;
 var st=N.st={on:true,s:'ready',lvl:0,oks:0,miss:0,y:0,v:0,t:0,dip:0,lock:0,clock:0,tap:0,fly:0,manual:!!window.__JWN_MANUAL},raf=0,t0=0;
 var o=document.createElement('div');o.id='jwn1221';o.setAttribute('role','dialog');o.setAttribute('aria-label','sky net');
 var zw=document.createElement('div');zw.className='zw';zw.style.transform='scale('+N.ZOOM+')';
 var w1=document.createElement('div'),w2=document.createElement('div');w2.className='jwh';
 var L=null;try{if(img&&img.complete&&img.naturalWidth)L=jwLayers(img)}catch(e){L=null}
 if(L){var b1=document.createElement('canvas'),b2=document.createElement('canvas');b1.width=b2.width=N.W;b1.height=b2.height=N.H;
  b1.getContext('2d').drawImage(L.base,0,0);b2.getContext('2d').drawImage(L.glow,0,0);w1.appendChild(b1);w2.appendChild(b2)}   /* 滝を見るの層と同じ絵(写し) */
 var cv=document.createElement('canvas');cv.width=N.W;cv.height=N.H;var g=cv.getContext('2d');g.imageSmoothingEnabled=false;
 zw.appendChild(w1);zw.appendChild(w2);zw.appendChild(cv);o.appendChild(zw);
 var bub=document.createElement('div');bub.className='bub';bub.hidden=true;o.appendChild(bub);
 var dots=document.createElement('div');dots.className='dots';for(var q=0;q<N.NEED;q++)dots.appendChild(document.createElement('i'));o.appendChild(dots);
 var opt=document.createElement('div');opt.className='opt';opt.hidden=true;o.appendChild(opt);
 var x=document.createElement('button');x.type='button';x.className='cx';x.textContent='✕';x.setAttribute('aria-label','back');o.appendChild(x);
 document.body.appendChild(o);N.root=o;
 var kg=artImg('wide-king-idle.png'),lu=artImg('wide-lulu-idle.png');
 function talk(t){bub.textContent=t||'';bub.hidden=!t;if(t){try{say(t,.95,1.1,null,'lulu')}catch(e){}}}   /* ルルの声(英語だけ。基準 .95 → ルルの決定の速さ) */
 function paintDots(){[].forEach.call(dots.children,function(d,i){d.className=i<st.oks?'on':''})}
 function sfx(k){try{if(k==='up')Snd.jingle('pass');else if(k==='top')Snd.jingle('clear');else if(k==='boing')Snd.fx('ding')}catch(e){}}
 function apex(){return N.H0+N.STEP*st.lvl}
 function launch(){st.s='air';st.y=0;st.v=Math.sqrt(2*N.G*apex())}
 function begin(){opt.hidden=true;st.lvl=0;st.oks=0;st.miss=0;st.y=0;st.fly=0;zw.style.transform='scale('+N.ZOOM+')';paintDots();talk(N.LINES.start);launch()}
 function close(){if(!st.on)return;st.on=false;if(raf)cancelAnimationFrame(raf);raf=0;try{stopSay()}catch(e){}try{o.remove()}catch(e){}N.root=null;if(back)back()}
 function showOpt(){opt.textContent='';[['again','Again'],['back','Back']].forEach(function(a){var b=document.createElement('button');b.type='button';b.textContent=a[1];b.dataset.k=a[0];
  b.addEventListener('click',function(e){e.stopPropagation();if(a[0]==='again')begin();else close()});opt.appendChild(b)});opt.hidden=false}
 /* 決まる窓: 着地の少し前(PRE秒)から、ネットが沈んで戻るまで(DIP秒) */
 function inWin(){if(st.s==='dip')return true;if(st.s!=='air'||st.v>0)return false;var tt=(st.y>0)?(st.v+Math.sqrt(st.v*st.v+2*N.G*st.y))/N.G:0;   /* ネットに着くまでの秒 */return Math.abs(tt)<=N.PRE}
 function tap(){if(!st.on||(st.s!=='air'&&st.s!=='dip'))return false;if(st.lock>0)return false;if(st.tap)return false;
  if(!inWin()){st.lock=N.LOCK;return false}st.tap=1;return true}
 function land(){   /* ネットから跳ね上がる瞬間 */
  if(st.tap){st.oks++;st.lvl++;st.miss=0;sfx('up');paintDots();
   if(st.oks>=N.NEED){st.s='fly';st.t=0;talk('');return}
   talk(N.LINES.up)}
  else{st.miss++;sfx('boing');talk(st.miss%3===0?N.LINES.push:(st.miss%3===1?N.LINES.miss:''))}
  st.tap=0;launch()}
 function update(dt){st.clock+=dt;if(st.lock>0)st.lock=Math.max(0,st.lock-dt);
  if(st.s==='air'){st.v-=N.G*dt;st.y+=st.v*dt;if(st.y<=0){st.y=0;st.s='dip';st.t=0}}
  else if(st.s==='dip'){st.t+=dt;if(st.t>=N.DIP)land()}
  else if(st.s==='fly'){st.t+=dt;st.fly=Math.min(1,st.t/2.2);
   if(st.t<.05){zw.style.transform='scale(1)'}   /* 上へ跳びながら全体が見える(上から滝を見る) */
   if(st.fly>=1&&st.s==='fly'){st.s='top';st.t=0;sfx('top');talk(N.LINES.top);showOpt()}}
  else if(st.s==='top'){st.t+=dt}}
 function drawSpr(im,cx,by,h,rot){if(!artOKimg(im))return;var w=Math.round(im.naturalWidth*h/im.naturalHeight);g.save();g.translate(Math.round(cx),Math.round(by));if(rot)g.rotate(rot);g.drawImage(im,-Math.floor(w/2),-Math.round(h),w,Math.round(h));g.restore()}
 function render(){g.clearRect(0,0,N.W,N.H);g.imageSmoothingEnabled=false;
  if(!L){if(artOKimg(img))g.drawImage(img,0,0,N.W,N.H);else{g.fillStyle='#1a2a40';g.fillRect(0,0,N.W,N.H)}}
  /* ネット(画面の下の帯): 枠と格子。キングが乗ると真ん中が沈む */
  var d=(st.s==='dip')?Math.sin(Math.min(1,st.t/N.DIP)*Math.PI)*42:0,Y=N.NETY,x0=N.NX0,x1=N.NX1,win=(st.s==='air'||st.s==='dip')&&inWin();
  function ny(xx){var u=(xx-x0)/(x1-x0);return Y+d*Math.sin(u*Math.PI)}
  g.fillStyle='rgba(16,19,31,.55)';g.fillRect(x0-14,Y-10,x1-x0+28,8);g.fillRect(x0-14,Y+64,x1-x0+28,8);
  g.fillStyle=win?'#ffc72c':'#e9f4ff';
  for(var xx=x0;xx<=x1;xx+=24){var yy=ny(xx);g.fillRect(xx-1,yy-6,3,72)}
  for(var r=0;r<4;r++)for(var xx2=x0;xx2<x1;xx2+=6){g.fillRect(xx2,Math.round(ny(xx2))+r*18,6,3)}
  g.fillStyle='#10131f';g.fillRect(x0-18,Y-16,12,96);g.fillRect(x1+6,Y-16,12,96);
  /* ルル(ネットの左はしで見守る。決まったら ぴょん) */
  var lb=(st.s==='top')?Math.round(Math.abs(Math.sin(st.clock*6))*14):0;
  drawSpr(lu,N.LX,Y+90-lb,N.LH,0);
  /* キング */
  var ky,kh=N.KH;
  if(st.s==='fly'||st.s==='top'){var u=st.fly;ky=(Y+d)-(apex()+u*(Y-260-apex()));kh=N.KH*(1-.35*u)}
  else ky=(Y+d)-st.y;
  var rot=(st.s==='air'&&st.v<0&&st.y>40)?0:0;
  if(st.s!=='fly'&&st.s!=='top'){g.fillStyle='rgba(16,19,31,.35)';var sw=Math.round(30*(1-Math.min(1,st.y/700)))+10;g.fillRect(N.KX-sw,Math.round(ny(N.KX))-3,sw*2,6)}
  drawSpr(kg,N.KX,ky,kh,rot);
  if(st.s==='top'){for(var q=0;q<5;q++){var a=st.clock*2+q*1.256;g.fillStyle='#fff6c8';g.fillRect(Math.round(N.KX+Math.cos(a)*70)-4,Math.round(ky-kh*.5+Math.sin(a)*22)-4,8,8)}}}
 function loop(ts){if(!st.on){raf=0;return}var dt=t0?Math.min(.05,(ts-t0)/1000):0;t0=ts;update(dt);render();raf=requestAnimationFrame(loop)}
 o.addEventListener('pointerdown',function(e){if(e.target===x||opt.contains(e.target))return;e.preventDefault();tap()});
 x.addEventListener('click',function(e){e.stopPropagation();close()});
 begin();render();if(!st.manual)raf=requestAnimationFrame(loop);
 /* 点検・テスト用(画面には出さない) */
 N.api={tap:tap,step:function(dt){update(dt);render()},state:function(){return {s:st.s,lvl:st.lvl,oks:st.oks,y:st.y,v:st.v,win:inWin(),bub:bub.hidden?'':bub.textContent,opt:opt.hidden?[]:[].map.call(opt.children,function(b){return b.dataset.k})}},close:close,choose:function(k){var b=opt.querySelector('[data-k="'+k+'"]');if(b){b.click();return true}return false}};
 return N.api}
try{window.JWN=JWN;window.jwNet=jwNet}catch(e){}
