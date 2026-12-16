/* ============================================================
   オーロラの夜 (タスク179)。ロヴァニエミ(tour/rovaniemi/)だけに入る。DAY 9「オーロラを待つ夜」の全画面の場面。
   見た目と動きの正本: キング承認の試作 aurora-proto-v13.html(シェーダは試作のまま。変えた点は docs/pm/deliverables/179-aurora-report-v1.md)。
   - 入口: ホテルの夜(場所 rhotel = rvn_hotel1 / rvn_hotel2)の場面が終わって、その日(rvn_night の日)が終わるとき。
           finishScene → __aurGate → (ルル "Look.") → オーロラ → いつもの TRIP.afterScene(夜の1枚)。チェックモードは rhotel の場面のあと毎回。
   - 約105秒の一生: 出はじめ(〜18%)→広がってカーテン(〜48%)→最盛期(〜66%)→消える(〜92%)→静かな星空(〜100%)→自然に終わる。
   - 操作: タップ(Enter・Space)で次の段階の頭へ早送り。最後の星空でタップすると終わる。✕(Esc)でいつでも抜ける。
   - 保存・進行度・日の進行には何も書かない(save・localStorage・storeSave・finishScene・TRIP の書きこみを呼ばない)。場面の最中は台詞も文字も出さない。
   - WebGL が使えない・途中で失われた・いちばん軽くしても遅すぎるときは、同じ絵を1コマだけ描いた静止画(夜空＋薄い緑の帯)にする。
   - 重いとき: 解像度を下げる → ノイズの反復(OCT)を減らす、の順に自動で軽くする(LEVELS)。
   - 音: 新しい曲は作らない。ロヴァニエミの静かな音(K.rvn: 低い風と、ときどき1音)にして、終わったら場面の音へもどす。
   - 二人: 既存の後ろ姿(npc/hall-lulu-back・hall-king-back)。ルルが左・キングが右。読めないときは出さない。
   ============================================================ */
(function(){
 var CYCLE=105,                    /* 一生の長さ(秒)。試作と同じ */
     PH=[.18,.48,.66,.92,1],       /* 段階の境目(試作の envelope と同じ): 出はじめ|広がる|最盛期|消える|星空 */
     FFMS=1400,                    /* タップの早送りにかける時間(ms)。急に切りかえず、なめらかに進める */
     FADE=900,                     /* 入り・自然な終わりの暗転(ms) */
     FBSEC=20,                     /* 静止画のとき、何もしなくても終わるまでの秒 */
     PXMAX=900000,                 /* 描く画素の上限(幅×高さ)。これより大きい画面は縮めて描いて引きのばす */
     LEVELS=[[1,5],[.75,5],[.75,4],[.5,4],[.5,3]],   /* [解像度の倍率, ノイズの反復]。遅いと 1つずつ下げる */
     SLOW=40,                      /* 1コマの中央値がこれ(ms)を超えたら1段軽くする(25コマ/秒を下回ったら) */
     VSLOW=120,                    /* 中央値がこれ(ms)を超えるほど遅いときは、6コマで判定して2段まとめて軽くする(もたつく時間を短く) */
     TOOSLOW=200,                  /* いちばん軽くしても中央値がこれ(ms)を超えるなら静止画にする */
     FBP=.34;                      /* 静止画に使う一生の位置(広がりはじめ = 薄い緑の帯) */
 /* ホテルの夜の作り直し(キング 2026-12-15): 見える量を3段階(ホテルの夜 rvnnight.js が無作為に決めて opt.level で渡す)。1=暗い空で何も起こらない・2=ちょろっと出る・3=全開(今までのまま)。
    amp=光の強さの倍率・g=広がりの倍率・c=カーテンの倍率・cyc=一生の秒 */
 var LVL={1:{amp:0,g:0,c:0,cyc:34},2:{amp:.6,g:.5,c:0,cyc:62},3:{amp:1,g:1,c:1,cyc:CYCLE}};
 var st=null;
 function $(i){return document.getElementById(i)}
 function ss(a,b,x){x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)}
 /* 明るさの一生(試作のまま): 0-18% かすかに現れる / 18-48% カーテンへ / 48-66% 最盛期 / 66-92% 消える / 92-100% 星空 */
 function envelope(p){
  if(p<.18)return .04+.20*ss(0,.18,p);
  if(p<.48)return .24+.76*ss(.18,.48,p);
  if(p<.66)return 1;
  if(p<.92)return 1-.96*ss(.66,.92,p);
  return .04*(1-ss(.92,1,p))}
 function uni(p,lv){var q=LVL[lv||3]||LVL[3];return {S:envelope(p)*q.amp,G:ss(.10,.55,p)*q.g,C:ss(.46,.55,p)*(1-ss(.64,.72,p))*q.c}}
 function phaseOf(p){for(var i=0;i<PH.length;i++)if(p<PH[i])return i;return PH.length-1}

 /* ---------- シェーダ(試作 v13 のまま。変えたのは fbm の反復を OCT にしたことだけ。OCT=5 が試作と同じ) ---------- */
 var VS='attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
 function FS(oct){
  var norm={5:'1.',4:'1.0453',3:'1.1389'}[oct]||'1.';   /* 反復を減らしたぶんの振幅を戻す(光の出る場所・量が変わらないように) */
  return 'precision highp float;uniform vec2 R;uniform float T;uniform float S;uniform float GROW;uniform float COR;\n'
  +'float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}\n'
  +'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);\n'
  +' return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\n'
  +'float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<'+oct+';i++){v+=a*n(p);p*=2.03;a*=.55;}return v*'+norm+';}\n'
  +'void main(){\n'
  +' vec2 uv=gl_FragCoord.xy/R; float t=T*.028;\n'
  +' vec3 col=mix(vec3(.006,.012,.034),vec3(.001,.002,.010),uv.y);\n'
  +' vec2 sp=uv*vec2(R.x/R.y,1.)*90.;\n'
  +' float st=step(.9975,h(floor(sp)))*(0.55+0.45*sin(T*.9+h(floor(sp))*40.));\n'
  +' col+=vec3(st)*smoothstep(.22,.6,uv.y)*.85;\n'
  +' vec3 acol=vec3(0.);\n'
  +' float edge=smoothstep(0.,.20,uv.x)*smoothstep(1.,.80,uv.x);\n'
  +' for(int i=0;i<2;i++){\n'
  +'   float fi=float(i);\n'
  +'   float seed=fbm(vec2(uv.x*1.4+fi*9.3, fi*5.1+t*.16));\n'
  +'   float patch=smoothstep(1.02-GROW*.8, 1.5-GROW*.8, seed+GROW*.3);\n'
  +'   float arc=(uv.x-.5)*.20*sin(t*.35+fi)+(fbm(vec2(uv.x*1.1+fi*3.,t*.18))-.5)*.26*GROW;\n'
  +'   float fold=fbm(vec2(uv.x*2.4+fi*7.,t*.35+fi*3.))*.13*GROW;\n'
  +'   float border=.57-fi*.02-GROW*.04+arc+fold;\n'
  +'   float hgt=uv.y-border;\n'
  +'   float prof=smoothstep(-.05,.005,hgt)*exp(-max(hgt,0.)*3.2);\n'
  +'   float shade=.75+.5*fbm(vec2(uv.x*2.4+fi*7.+.37,t*.35+fi*3.));\n'
  +'   float wx=uv.x+(arc+fold)*1.3+hgt*.10*sin(uv.x*5.+t*.5+fi*2.);\n'
  +'   float ang=atan(uv.x-.5,1.38-uv.y);\n'
  +'   float rays=.5+.5*fbm(vec2(mix(wx*(20.+GROW*14.),ang*46.,COR*.7)+fi*13.,t*.8));\n'
  +'   float raymix=mix(1.,rays,.55*exp(-max(hgt,0.)*1.4))*step(0.,hgt)+step(hgt,0.)*1.;\n'
  +'   float gain=mix(.45,1.,patch);\n'
  +'   float inten=prof*shade*raymix*S*gain*(i==0?.9:.35)*(.25+.75*edge);\n'
  +'   float region=fbm(vec2(uv.x*1.3+fi*2.7, fi*8.));\n'
  +'   float dr=.5+.5*sin(T*.13+uv.x*3.1+fi*1.9);\n'
  +'   float hs=.5+.5*sin(T*.30+uv.x*2.6+fi*1.7+hgt*3.);\n'   /* 2026-12-16 キング「もっとエメラルドグリーンに鮮やかに、動いて色が変わる」: エメラルド⇄青緑⇄黄緑が時間と場所で流れる。ピンク・紫は薄い縁だけ */
  +'   vec3 c=mix(vec3(.00,1.00,.46),vec3(.00,.94,.80),clamp(region*.6+hs*.55,0.,1.));\n'
  +'   c=mix(c,vec3(.50,1.00,.26),smoothstep(.5,1.,sin(T*.21+uv.x*1.9+fi*2.3)*.5+.5)*.55);\n'
  +'   c=mix(c,vec3(.62,.40,.95),smoothstep(.12,.34,hgt)*patch*dr*dr*.22);\n'
  +'   c=mix(c,vec3(.58,1.00,.34),exp(-abs(hgt-.01)*16.)*.5);\n'
  +'   float lum=dot(c,vec3(.35,.5,.15));\n'
  +'   c=mix(vec3(lum)*vec3(.92,1.05,.95),c,clamp(.45+inten*1.6,0.,1.));\n'
  +'   acol+=c*inten*1.25;\n'
  +'   float core=pow(patch*rays,3.5)*prof*S*(i==0?.30:.10);\n'
  +'   acol+=vec3(.08,.95,.42)*core;\n'
  +' }\n'
  +' acol=mix(vec3(dot(acol,vec3(.35,.5,.15))),acol,1.7);\n'
  +' acol+=vec3(.30,.85,.55)*COR*.10*exp(-abs(uv.x-.5)*2.5)*smoothstep(.55,.95,uv.y)*S;\n'
  +' acol=min(acol,vec3(.92));\n'
  +' col+=acol*.86;\n'
  +' col+=vec3(.03,.10,.06)*exp(-abs(uv.y-.50)*6.)*S*.4;\n'
  +' float hill=.20+.045*fbm(vec2(uv.x*3.,7.));\n'
  +' float snow=smoothstep(hill,hill-.012,uv.y);\n'
  +' vec3 scol=mix(vec3(.05,.08,.13),vec3(.10,.16,.22),fbm(uv*14.));\n'
  +' scol+=acol*.18*snow;\n'
  +' col=mix(col,scol,snow);\n'
  +' float tree=smoothstep(hill+.055,hill+.045,uv.y)*(1.-snow);\n'
  +' col=mix(col,vec3(.01,.02,.03),tree*.85);\n'
  +' gl_FragColor=vec4(col,1.);\n'
  +'}'}

 /* ---------- WebGL の用意。使えないときは null(→静止画) ---------- */
 function glInit(cv){
  var gl=null;
  try{gl=cv.getContext('webgl',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'low-power',preserveDrawingBuffer:false})
        ||cv.getContext('experimental-webgl')}catch(e){gl=null}
  if(!gl)return null;
  try{var pf=gl.getShaderPrecisionFormat(gl.FRAGMENT_SHADER,gl.HIGH_FLOAT);if(!pf||!pf.precision)return null}catch(e){return null}   /* highp がない端末は ノイズが崩れるので静止画 */
  var o={gl:gl,progs:{},cur:null};
  try{
   var buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);
   gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  }catch(e){return null}
  return glUse(o,5)?o:null}
 function glProg(o,oct){
  if(o.progs[oct]!==undefined)return o.progs[oct];
  var gl=o.gl,ok=null;
  try{
   var sh=function(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return gl.getShaderParameter(x,gl.COMPILE_STATUS)?x:null};
   var v=sh(gl.VERTEX_SHADER,VS),f=sh(gl.FRAGMENT_SHADER,FS(oct));
   if(v&&f){var pr=gl.createProgram();gl.attachShader(pr,v);gl.attachShader(pr,f);gl.bindAttribLocation(pr,0,'p');gl.linkProgram(pr);
    if(gl.getProgramParameter(pr,gl.LINK_STATUS))ok={pr:pr,R:gl.getUniformLocation(pr,'R'),T:gl.getUniformLocation(pr,'T'),S:gl.getUniformLocation(pr,'S'),G:gl.getUniformLocation(pr,'GROW'),C:gl.getUniformLocation(pr,'COR')}}
  }catch(e){ok=null}
  o.progs[oct]=ok;return ok}
 function glUse(o,oct){
  var p=glProg(o,oct);if(!p)return false;
  try{var gl=o.gl;gl.useProgram(p.pr);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);o.cur=p;o.oct=oct;return true}catch(e){return false}}
 function glDraw(o,w,h,T,u){
  var gl=o.gl,p=o.cur;gl.viewport(0,0,w,h);gl.uniform2f(p.R,w,h);gl.uniform1f(p.T,T);gl.uniform1f(p.S,u.S);gl.uniform1f(p.G,u.G);gl.uniform1f(p.C,u.C);gl.drawArrays(gl.TRIANGLES,0,3)}

 /* ---------- 静止画(WebGL なし): 上のシェーダと同じ式を1コマだけ、小さく計算して引きのばす ---------- */
 function fallbackDraw(cv,W,H,lv){
  var k=Math.max(1,Math.ceil(Math.sqrt(W*H/60000))),w=Math.max(2,Math.round(W/k)),h=Math.max(2,Math.round(H/k));
  var sm=document.createElement('canvas');sm.width=w;sm.height=h;var g=sm.getContext('2d'),im=g.createImageData(w,h),d=im.data;
  var u=uni(FBP,lv),S=u.S,GROW=u.G,COR=u.C,T=FBP*CYCLE,t=T*.028,asp=w/h;
  function fr(x){return x-Math.floor(x)}
  function hh(x,y){return fr(Math.sin(x*127.1+y*311.7)*43758.5453)}
  function nn(x,y){var ix=Math.floor(x),iy=Math.floor(y),fx=x-ix,fy=y-iy;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);
   var a=hh(ix,iy),b=hh(ix+1,iy),c=hh(ix,iy+1),e=hh(ix+1,iy+1);return (a+(b-a)*fx)+((c+(e-c)*fx)-(a+(b-a)*fx))*fy}
  function fbm(x,y){var v=0,a=.5,i;for(i=0;i<5;i++){v+=a*nn(x,y);x*=2.03;y*=2.03;a*=.55}return v}
  function sst(a,b,x){x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)}
  function mix(a,b,q){return a+(b-a)*q}
  var X,Y,i,col=[0,0,0],ac=[0,0,0],c=[0,0,0];
  for(Y=0;Y<h;Y++){var uy=1-(Y+.5)/h;
   for(X=0;X<w;X++){var ux=(X+.5)/w;
    col[0]=mix(.006,.001,uy);col[1]=mix(.012,.002,uy);col[2]=mix(.034,.010,uy);
    var cx=Math.floor(ux*asp*90),cy=Math.floor(uy*90),hs=hh(cx,cy),stv=(hs>=.9975?1:0)*(.55+.45*Math.sin(T*.9+hs*40))*sst(.22,.6,uy)*.85;
    col[0]+=stv;col[1]+=stv;col[2]+=stv;
    ac[0]=ac[1]=ac[2]=0;
    var edge=sst(0,.20,ux)*sst(1,.80,ux);
    for(i=0;i<2;i++){
     var seed=fbm(ux*1.4+i*9.3,i*5.1+t*.16),patch=sst(1.02-GROW*.8,1.5-GROW*.8,seed+GROW*.3);
     var arc=(ux-.5)*.20*Math.sin(t*.35+i)+(fbm(ux*1.1+i*3,t*.18)-.5)*.26*GROW,fold=fbm(ux*2.4+i*7,t*.35+i*3)*.13*GROW;
     var hgt=uy-(.57-i*.02-GROW*.04+arc+fold),hp=Math.max(hgt,0);
     var prof=sst(-.05,.005,hgt)*Math.exp(-hp*3.2);
     if(prof<.0005)continue;
     var shade=.75+.5*fbm(ux*2.4+i*7+.37,t*.35+i*3);
     var wx=ux+(arc+fold)*1.3+hgt*.10*Math.sin(ux*5+t*.5+i*2),ang=Math.atan2(ux-.5,1.38-uy);
     var rays=.5+.5*fbm(mix(wx*(20+GROW*14),ang*46,COR*.7)+i*13,t*.8);
     var raymix=hgt>=0?mix(1,rays,.55*Math.exp(-hp*1.4)):1;
     var inten=prof*shade*raymix*S*mix(.45,1,patch)*(i===0?.9:.35)*(.25+.75*edge);
     var region=fbm(ux*1.3+i*2.7,i*8),q;
     var dr=.5+.5*Math.sin(T*.13+ux*3.1+i*1.9);
     q=Math.min(1,Math.max(0,region*.8+dr*.35));c[0]=mix(.06,.05,q);c[1]=mix(.95,.80,q);c[2]=mix(.50,.70,q);
     q=sst(.05,.32,hgt)*patch*dr*dr*1;c[0]=mix(c[0],.90,q);c[1]=mix(c[1],.40,q);c[2]=mix(c[2],.95,q);
     q=sst(.62,.85,region)*patch*dr*.6;c[0]=mix(c[0],.95,q);c[1]=mix(c[1],.40,q);c[2]=mix(c[2],.72,q);
     q=Math.exp(-Math.abs(hgt-.01)*16)*.5;c[0]=mix(c[0],.62,q);c[1]=mix(c[1],.98,q);c[2]=mix(c[2],.38,q);
     var lum=c[0]*.35+c[1]*.5+c[2]*.15;q=Math.min(1,Math.max(0,.45+inten*1.6));
     c[0]=mix(lum*.92,c[0],q);c[1]=mix(lum*1.05,c[1],q);c[2]=mix(lum*.95,c[2],q);
     var core=Math.pow(patch*rays,3.5)*prof*S*(i===0?.30:.10);
     ac[0]+=c[0]*inten+.08*core;ac[1]+=c[1]*inten+.95*core;ac[2]+=c[2]*inten+.42*core}
    var al=ac[0]*.35+ac[1]*.5+ac[2]*.15;
    ac[0]=Math.min(.80,mix(al,ac[0],1.3));ac[1]=Math.min(.80,mix(al,ac[1],1.3));ac[2]=Math.min(.80,mix(al,ac[2],1.3));
    var gl0=Math.exp(-Math.abs(uy-.5)*6)*S*.4;
    col[0]+=ac[0]*.68+.03*gl0;col[1]+=ac[1]*.68+.10*gl0;col[2]+=ac[2]*.68+.06*gl0;
    var hill=.20+.045*fbm(ux*3,7),snow=sst(hill,hill-.012,uy);
    if(snow>0){var sn=fbm(ux*14,uy*14);
     col[0]=mix(col[0],mix(.05,.10,sn)+ac[0]*.18*snow,snow);col[1]=mix(col[1],mix(.08,.16,sn)+ac[1]*.18*snow,snow);col[2]=mix(col[2],mix(.13,.22,sn)+ac[2]*.18*snow,snow)}
    var tree=sst(hill+.055,hill+.045,uy)*(1-snow)*.85;
    col[0]=mix(col[0],.01,tree);col[1]=mix(col[1],.02,tree);col[2]=mix(col[2],.03,tree);
    var o=(Y*w+X)*4;d[o]=Math.min(255,col[0]*255);d[o+1]=Math.min(255,col[1]*255);d[o+2]=Math.min(255,col[2]*255);d[o+3]=255}}
  g.putImageData(im,0,0);
  cv.width=W;cv.height=H;var G2=cv.getContext('2d');G2.imageSmoothingEnabled=true;G2.drawImage(sm,0,0,W,H)}

 /* ---------- 画面 ---------- */
 function css(){if($('aurcss'))return;var s=document.createElement('style');s.id='aurcss';
  s.textContent='#aur{position:fixed;left:0;top:0;width:100vw;height:100vh;height:100dvh;z-index:100000;background:#000;overflow:hidden;touch-action:manipulation;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none;outline:none}'
   +'#aur .aw{position:absolute;left:0;top:0;width:100%;height:100%;opacity:0;transition:opacity '+FADE+'ms linear}#aur.on .aw{opacity:1}#aur.fast .aw{transition-duration:300ms}'
   +'#aur.lv1 .kl{filter:brightness(.5) drop-shadow(0 0 4px rgba(120,160,255,.15))}#aur.lv1 .kl img{opacity:.92}'
   +'#aur canvas{display:block;position:absolute;left:0;top:0;width:100%;height:100%}'
   +'#aur .kl{position:absolute;left:50%;bottom:11%;height:8.3%;transform:translateX(-50%);display:flex;align-items:flex-end;gap:1.1vh;pointer-events:none;filter:drop-shadow(0 0 6px rgba(120,255,170,.25))}'
   +'#aur .kl img{display:block;width:auto;image-rendering:pixelated;image-rendering:crisp-edges}#aur .kl .k{height:100%}#aur .kl .l{height:89.5%}'
   +'#aurX{position:absolute;top:10px;top:max(10px,env(safe-area-inset-top));right:10px;width:44px;height:44px;border-radius:10px;border:2px solid #f4f1e8;background:rgba(5,7,15,.6);color:#f4f1e8;font:inherit;font-size:18px;font-weight:800;cursor:pointer;z-index:2;padding:0}';
  document.head.appendChild(s)}
 function size(){var r=st.root.getBoundingClientRect();return {w:Math.max(2,r.width),h:Math.max(2,r.height)}}
 function fit(){   /* 描く大きさ: 端末の幅・高さ × 画素の比(最大2) を、画素の上限と、いまの軽さの段に合わせる */
  if(!st||st.mode!=='gl')return;
  var z=size(),dpr=Math.min(2,window.devicePixelRatio||1),w=z.w*dpr,h=z.h*dpr,k=Math.min(1,Math.sqrt(PXMAX/(w*h)))*LEVELS[st.lv][0];
  st.cv.width=Math.max(2,Math.round(w*k));st.cv.height=Math.max(2,Math.round(h*k))}
 function toFallback(why){
  if(!st||st.mode==='fb')return;
  try{if(st.g&&st.g.gl.isContextLost())why='lost'}catch(e){}   /* 失われた直後に 描画や段の切りかえで気づいたときも、理由は「失われた」 */
  st.mode='fb';st.why=why||'';st.fbT=0;
  var z=size(),cv=document.createElement('canvas');
  try{fallbackDraw(cv,Math.round(z.w),Math.round(z.h),st.lvl)}catch(e){try{cv.width=2;cv.height=2;var g=cv.getContext('2d');g.fillStyle='#01020a';g.fillRect(0,0,2,2)}catch(e2){}}
  try{st.cv.parentNode.replaceChild(cv,st.cv)}catch(e){}
  glFree();st.cv=cv}
 function glFree(){if(st&&st.g){try{var x=st.g.gl.getExtension('WEBGL_lose_context');st.freed=true;if(x)x.loseContext()}catch(e){}st.g=null}}
 function median(a){var b=a.slice().sort(function(x,y){return x-y});return b[b.length>>1]}
 function frame(ms){
  if(!st||st.off)return;
  st.raf=requestAnimationFrame(frame);
  if(document.hidden){st.last=0;return}
  var dt=st.last?Math.min(250,ms-st.last):0;st.last=ms;st.frames++;
  if(st.mode==='fb'){st.fbT+=dt*st.speed;if(st.fbT>=FBSEC*1000)close('end');return}
  st.T+=dt/1000;
  if(st.ff){var q=(ms-st.ff.t0)/FFMS;st.p=st.ff.a+(st.ff.b-st.ff.a)*ss(0,1,q);if(q>=1){st.p=st.ff.b;st.ff=null}}
  else st.p+=dt/1000/st.cyc*st.speed;
  if(st.p>=1){st.p=1;close('end')}   /* 自然な終わり。暗転のあいだも最後の星空を描きつづける */
  try{glDraw(st.g,st.cv.width,st.cv.height,st.T,uni(st.p,st.lvl))}catch(e){toFallback('draw');return}
  /* 重さの見はり: 最初の数コマ(シェーダの準備)は数えない。20コマごとの中央値で判定。とても遅い(VSLOW超)ときは6コマで判定して、2段まとめて下げる */
  if(dt>0&&st.frames>4&&st.adapt){st.dts.push(dt);
   var m=st.dts.length>=6?median(st.dts):0;
   if(st.dts.length>=20||m>VSLOW){st.dts=[];st.med=m;
    if(m>SLOW){
     if(st.lv<LEVELS.length-1){st.lv=Math.min(LEVELS.length-1,st.lv+(m>VSLOW?2:1));if(LEVELS[st.lv][1]!==st.g.oct&&!glUse(st.g,LEVELS[st.lv][1])){toFallback('shader');return}fit();st.frames=0}
     else if(m>TOOSLOW)toFallback('slow')}}}}
 function advance(){   /* タップ: 次の段階の頭へ。最後の星空なら終わる */
  if(!st||st.off||st.closing)return;
  if(st.mode==='fb'){close('tap');return}
  var from=st.ff?st.ff.b:st.p,i=phaseOf(from+1e-6);
  if(i>=PH.length-1){close('tap');return}
  st.ff={a:st.p,b:PH[i],t0:performance.now()};st.taps++}
 function close(how){
  if(!st||st.closing)return;st.closing=how||'x';
  var s=st,quick=how==='x';
  if(quick)s.root.classList.add('fast');
  s.root.classList.remove('on');
  setTimeout(function(){
   s.off=true;try{cancelAnimationFrame(s.raf)}catch(e){}
   document.removeEventListener('keydown',s.kd,true);window.removeEventListener('resize',s.rs);
   if(st===s){glFree();st=null}
   try{s.root.remove()}catch(e){}
   try{if(s.snd!==undefined&&typeof Snd!=='undefined'){Snd.go(s.snd);if(window.__ambScene&&s.bg)window.__ambScene(s.snd,s.bg)}}catch(e){}
   last={how:s.closing,mode:s.mode,why:s.why,p:s.p,taps:s.taps,lv:s.lv,level:s.lvl};
   var d=s.done;s.done=null;if(d)d()
  },quick?320:FADE+40)}
 var last=null;
 function open(done,opt){
  if(st){if(done)done();return false}
  opt=opt||{};css();
  var root=document.createElement('div');root.id='aur';root.tabIndex=-1;root.setAttribute('role','img');root.setAttribute('aria-label','Northern lights');
  var aw=document.createElement('div');aw.className='aw';
  var cv=document.createElement('canvas');aw.appendChild(cv);
  var kl=document.createElement('div');kl.className='kl';
  var base=(typeof ARTBASE!=='undefined'?ARTBASE:'../assets/art/')+'npc/';
  [['l','hall-lulu-back.png'],['k','hall-king-back.png']].forEach(function(q){   /* ルルが左・キングが右 */
   var im=new Image();im.className=q[0];im.alt='';im.draggable=false;im.onerror=function(){kl.style.display='none'};im.src=base+q[1];kl.appendChild(im)});
  aw.appendChild(kl);root.appendChild(aw);
  var x=document.createElement('button');x.type='button';x.id='aurX';x.textContent='✕';x.setAttribute('aria-label','Close');root.appendChild(x);
  document.body.appendChild(root);
  var lvl=LVL[opt.level]?opt.level:3;if(opt.level)root.classList.add('lv'+lvl);
  st={lvl:lvl,cyc:LVL[lvl].cyc,root:root,cv:cv,done:done||null,mode:'gl',why:'',g:null,lv:0,p:0,T:0,ff:null,last:0,frames:0,dts:[],med:0,taps:0,speed:1,adapt:opt.adapt!==false,fbT:0,off:false,closing:null,raf:0};
  try{if(typeof Snd!=='undefined'&&typeof G!=='undefined'){st.snd=G.snd||null;st.bg=G.scene&&G.scene.d&&G.scene.d.bg||'';Snd.go('rvn')}}catch(e){}
  if(opt.fb)toFallback('forced');
  else{st.g=glInit(cv);
   if(!st.g){st.g=null;toFallback('nogl')}
   else{fit();
    cv.addEventListener('webglcontextlost',function(ev){try{ev.preventDefault()}catch(e){}if(st&&st.cv===cv&&!st.freed)toFallback('lost')})}}
  x.addEventListener('click',function(ev){ev.stopPropagation();close('x')});
  x.addEventListener('pointerdown',function(ev){ev.stopPropagation()});
  root.addEventListener('pointerdown',function(ev){if(ev.target===x)return;advance()});
  st.kd=function(ev){if(!st)return;if(ev.key==='Escape'){ev.preventDefault();ev.stopPropagation();close('x')}else if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();ev.stopPropagation();advance()}};
  document.addEventListener('keydown',st.kd,true);
  st.rs=function(){if(!st)return;if(st.mode==='gl')fit();else{try{var z=size();fallbackDraw(st.cv,Math.round(z.w),Math.round(z.h),st.lvl)}catch(e){}}};
  window.addEventListener('resize',st.rs);
  try{root.focus({preventScroll:true})}catch(e){}
  requestAnimationFrame(function(){requestAnimationFrame(function(){if(st&&st.root===root)root.classList.add('on')})});
  st.raf=requestAnimationFrame(frame);
  return true}

 /* ---------- 入口(finishScene から呼ばれる) ---------- */
 function due(S){
  try{
   if(!S||!S.pl||S.pl.id!=='rhotel'||(S.d&&S.d.ev))return false;
   if(window.__CHK)return true;                              /* チェックモード: ホテルの夜の場面のあと毎回(点検用) */
   var s=TRIP.state(),r=TRIP.rowOf(s.td);
   if(TRIP.stayOn&&TRIP.stayOn())return s.ph==='day'&&s.c.code==='RVN';   /* 210: 滞在の決まりでは「その日を終える場面」が無い。ロヴァニエミにいる間、ホテルの夜の場面のあと毎回 */
   return !!s.tk&&s.ph==='day'&&!!r&&(r[5]||[]).indexOf('rvn_night')>=0&&TRIP.dayDone(s.td);   /* その日を終える場面のあと = このあと夜の1枚が来るとき */
  }catch(e){return false}}
 function lead(k){   /* 場面の前の ひとことだけ。場面の最中は台詞なし */
  var fired=false,go=function(){if(fired)return;fired=true;setTimeout(k,350)};
  try{if(typeof clearPanel==='function')clearPanel();setMsgInstant(LINE,'LULU');var h=$('tapHint');if(h)h.textContent=''}catch(e){}
  try{say(LINE,.95,1.35,go,'lulu')}catch(e){}
  setTimeout(go,2600)}
 var LINE='Look.';
 window.__aurGate=function(S,k){
  if(!due(S)){k();return}
  if(window.__rvnNight&&window.__rvnNight.run){window.__rvnNight.run(S,k);return}   /* ホテルの夜の作り直し(キング 2026-12-15): ロビーのあとの ▶選択・無作為3段階・部屋・寝る前の会話(rvnnight.js) */
  lead(function(){if(!open(k))return})};
 window.__aurora={open:open,close:function(){close('x')},tap:advance,due:due,LINE:LINE,PH:PH,CYCLE:CYCLE,LEVELS:LEVELS,
  info:function(){return st?{on:true,level:st.lvl,mode:st.mode,why:st.why,p:st.p,phase:phaseOf(st.p),ff:!!st.ff,lv:st.lv,oct:st.g?st.g.oct:0,w:st.cv.width,h:st.cv.height,frames:st.frames,med:st.med,taps:st.taps,closing:st.closing}:{on:false,last:last}},
  LVL:LVL,_st:function(){return st},_env:envelope,_uni:uni,_fs:FS};
 /* 点検用の直行口(チェックモードだけ。リンク元はない): ?check=1&aurora=1 で すぐ開く / &aurora=fb で 静止画のほうを開く */
 try{if(window.__CHK){var am=/[?&]aurora=(1|fb)(?:&|$)/.exec(location.search);if(am)setTimeout(function(){open(null,{fb:am[1]==='fb'})},700)}}catch(e){}
})();
