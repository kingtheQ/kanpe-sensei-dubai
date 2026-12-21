/* ===== 2026-12-21(キング提案・決定): ジュエルの滝に「滝を見る」全画面の眺める場面(シンガポールのページだけ) =====
   ・ジュエルの滝の場面(sin_x_dep_jewel)の会話が終わったとき、▶ Watch the waterfall.(▶ Let's go to the gate.)を出す(英文だけ・選んだ1文だけ見本の声。タスク240の決まり)。
     任意の寄り道で、必須の進行・日付・お金・セーブには何も足さない。オーロラ(ロヴァニエミ)と同じ「場面のあとに選ぶ」方式。
   ・「滝を見る」: 縦長の背景 sin-jewel-portrait-v2-realphoto.webp(キングの実写真が元。864×1536)を画面いっぱいに出し、セリフなしでただ眺める。タップで選択に戻る。
   ・色変化: 滝とドームの格子(赤く光るところ)だけを別の層にして、CSS の hue-rotate で一緒に色相を回す(実物は青・黄・赤・白に変わる。白は彩度を下げて明るく)。
     光る所の見分けは、絵の赤さ(R が G・B より十分に大きい)。左の橋は滝ではないので外す。絵を描き直さない(元の絵の画素の色相を回すだけ)。ぼかさない(pixelated)。
   ・空中ネット(段階4)は JW.opts に足す(未実装の選択肢は出さない)。 */
var JW={vid:'sin_x_dep_jewel',bg:'sin-jewel-portrait-v2-realphoto.webp',W:864,H:1536,q:'What shall we do?',
 opts:[['view','Watch the waterfall.'],['go',"Let's go to the gate."]],
 BRIDGE:[0,740,310,1010],   /* 左の橋(x0〜310・y740〜1010)は色を回さない */
 layers:null,ov:null};
function jwCss(){if(document.getElementById('jw1221css'))return;var s=document.createElement('style');s.id='jw1221css';
 s.textContent='#jw1221{position:fixed;inset:0;z-index:10050;background:#000;cursor:pointer}'
  +'#jw1221 .jwl,#jw1221 .jwh{position:absolute;inset:0}#jw1221 canvas{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center;image-rendering:pixelated;image-rendering:crisp-edges}'
  +'#jw1221 .jwh{animation:jwWhite 24s linear infinite}#jw1221 .jwh canvas{animation:jwHue 24s linear infinite}'
  +'@keyframes jwHue{0%{filter:hue-rotate(0deg)}100%{filter:hue-rotate(360deg)}}'
  +'@keyframes jwWhite{0%,40%,58%,100%{filter:none}47%,51%{filter:saturate(.18) brightness(1.25)}}'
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
