/* ===== 2026-12-30 試作: スタッフの人柄の窓(本編のページにはまだ入れていない) =====
 * キング「スタッフをタップすると、その人の出身地・性格・趣味・年齢が、短く出てくるのはどう思いますか」。
 *  - 当たり: 画面に描かれた人の絵そのもの。絵の置き場は場面ごとにちがうので、描いた場所(drawImage)を覚えて、その上に透明のボタンを重ねる。場面側の数字は足さない
 *  - 窓: 会話の枠と同じ形。From / Age / Type / Likes の4行。まだ知らない行は「? ? ?」。もう一度さわるか、絵のほかの所をさわると閉じる。会話もマイクも止めない
 *  - 知る: 1回話すと Type、2回話すと Likes が開く(D.p[id].r の3つ目=開くまでの回数)。会った回数だけをスマホの中に残す(kanpe-people-v1)。どこへも送らない
 *  - えらぶ(pick1230 の場面): 人をさわると窓が出る(見るだけ)。決めるのは、いつものカンペとマイクで「Let's talk!」。話せないモードは、いつもの単語タップ */
var STAFF1230=(function(){
 var D=/*STAFF1230DATA*/null,KEY='kanpe-people-v1',met={},tapped=0;
 try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&typeof o==='object'){D.o.forEach(function(k){var v=o.m&&+o.m[k];if(v>0)met[k]=Math.min(99,Math.floor(v))});tapped=o.t?1:0}}catch(e){}
 function sv(){try{localStorage.setItem(KEY,JSON.stringify({m:met,t:tapped}))}catch(e){}}
 var FILE={};D.o.forEach(function(k){FILE[D.p[k].a]=k});
 /* ---- 描いた場所を覚える ---- */
 var at={};
 (function(){var P=CanvasRenderingContext2D.prototype,f=P.drawImage;
  P.drawImage=function(im){var r=f.apply(this,arguments);
   try{var s=im&&im.src,k=s&&FILE[s.split('/').slice(-2).join('/')];
    if(k){var a=arguments,n=a.length,x=n===9?a[5]:a[1],y=n===9?a[6]:a[2],w=n===9?a[7]:n===5?a[3]:im.naturalWidth,h=n===9?a[8]:n===5?a[4]:im.naturalHeight,q=at[k];
     if(!q||q.t!==t)at[k]={t:t,ms:Date.now(),x0:x,y0:y,x1:x+w,y1:y+h};else{q.x0=Math.min(q.x0,x);q.y0=Math.min(q.y0,y);q.x1=Math.max(q.x1,x+w);q.y1=Math.max(q.y1,y+h)}}}catch(e){}
   return r}})();
 /* ---- 重ねる層 ---- */
 var lay=null,win=null,mark=null,hit={},tag={},open=null,sel=null;
 var CSS='.sc30{position:absolute;inset:0;z-index:2;pointer-events:none;overflow:hidden}'
 +'.sc30 .h{position:absolute;pointer-events:auto;background:none;border:0;padding:0;margin:0;cursor:pointer;-webkit-tap-highlight-color:transparent;border-radius:8px}.sc30 .h:focus-visible{outline:3px solid #ffe600}'
 +'.sc30 .m{position:absolute;width:14px;height:10px;margin:-14px 0 0 -7px;background:#ffc72c;clip-path:polygon(0 0,100% 0,100% 20%,78% 20%,78% 50%,64% 50%,64% 80%,57% 80%,57% 100%,43% 100%,43% 80%,36% 80%,36% 50%,22% 50%,22% 20%,0 20%);filter:drop-shadow(0 2px 0 #10131f);animation:sc30b .9s steps(2) infinite}@keyframes sc30b{50%{transform:translateY(-4px)}}'
 +'.sc30 .g{position:absolute;transform:translate(-50%,0);white-space:nowrap;font-size:13px;font-weight:800;line-height:1.25;color:#fff;background:#05070f;border:2px solid #f4f1e8;border-radius:4px;padding:0 6px}.sc30 .g.on{color:#10131f;background:#ffc72c}'
 +'.sc30 .w{position:absolute;pointer-events:auto;box-sizing:border-box;width:max-content;min-width:150px;max-width:min(218px,60%);background:#05070f;border:3px solid #f4f1e8;border-radius:6px;padding:5px 10px 6px;color:#f4f1e8;font-weight:800;font-size:14.5px;line-height:1.36}'
 +'.sc30 .w b{display:block;font-size:15px;line-height:1.3;color:#ffc72c;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
 +'.sc30 .w div{display:flex;gap:6px;opacity:0;animation:sc30r .01s forwards}.sc30 .w i{flex:none;width:44px;font-style:normal;font-weight:500;color:#aab4d6}.sc30 .w span{white-space:nowrap}.sc30 .w .q span{color:#7f8ab0;letter-spacing:.1em}.sc30 .w .new span{color:#ffe08a;animation:sc30n .5s steps(2) 3}'
 +'@keyframes sc30r{to{opacity:1}}@keyframes sc30n{50%{opacity:.2}}@media (prefers-reduced-motion:reduce){.sc30 .m,.sc30 .w .new span{animation:none}}';
 function E(t0,c0,x){var e=document.createElement(t0);if(c0)e.className=c0;if(x!=null)e.textContent=x;return e}
 function layer(){
  if(lay&&lay.isConnected)return lay;
  if(!document.getElementById('sc30css')){var s=E('style');s.id='sc30css';s.textContent=CSS;document.head.appendChild(s)}
  var st=document.querySelector('#sceneView .stage');lay=E('div','sc30');st.appendChild(lay);
  st.addEventListener('click',function(ev){if(open&&!sel&&ev.target&&/^scene/.test(ev.target.id||''))close()});
  return lay}
 function isPick(){return !!(G.view==='scene'&&G.scene&&G.scene.d&&G.scene.d.pick1230)}
 function here(){   /* いま画面にいる人だけ */
  var S=G.view==='scene'&&G.scene;if(!S||!S.d||cvA.hidden)return [];var n=Date.now();
  return D.o.filter(function(k){return at[k]&&n-at[k].ms<900&&(S.d.staff===k||S.d.pick1230)})}
 function place(e,x,y,w,h){var s=e.style;s.left=x+'px';s.top=y+'px';if(w!=null){s.width=w+'px';s.height=h+'px'}}
 function tick(){
  var ks=here();if(!ks.length&&!lay)return;var L=layer(),R=cvA.getBoundingClientRect(),B=L.getBoundingClientRect(),k0=R.width/1536,ox=R.left-B.left,oy=R.top-B.top;
  Object.keys(hit).forEach(function(k){if(ks.indexOf(k)<0){hit[k].remove();delete hit[k];if(tag[k]){tag[k].remove();delete tag[k]}if(open===k)close()}});
  ks.forEach(function(k){var q=at[k],b=hit[k],x=ox+q.x0*k0,y=oy+q.y0*k0,w=(q.x1-q.x0)*k0,h=(q.y1-q.y0)*k0,cx=x+w/2,W=Math.max(48,w),H=Math.max(48,h);
   if(!b){b=hit[k]=E('button','h');b.type='button';b.setAttribute('data-k',k);b.setAttribute('aria-label',D.p[k].n);b.addEventListener('click',function(ev){ev.stopPropagation();touch(k)});L.appendChild(b)}
   place(b,cx-W/2,Math.max(0,y+h-H),W,H);
   if(isPick()){var g=tag[k];if(!g){g=tag[k]=E('div','g',D.p[k].l);L.appendChild(g)}g.className='g'+(sel===k?' on':'');place(g,cx,Math.min(y+h+2,B.height-24))}});
  /* 目印▼: はじめてさわるまで1回だけ。えらぶ画面では、いま見ている人の上 */
  var mk=isPick()?sel:(!tapped&&ks[0]);if(mk&&at[mk]&&ks.indexOf(mk)>=0){if(!mark){mark=E('div','m');L.appendChild(mark)}var p=at[mk];place(mark,ox+(p.x0+p.x1)/2*k0,oy+p.y0*k0)}else if(mark){mark.remove();mark=null}}
 setInterval(tick,120);
 /* ---- 窓 ---- */
 function blip(){try{Snd.fxp(function(A,m){var T=A.currentTime;[[660,0],[990,.05]].forEach(function(q){var o=A.createOscillator(),g=A.createGain();o.type='square';o.frequency.value=q[0];g.gain.setValueAtTime(.05,T+q[1]);g.gain.setTargetAtTime(0,T+q[1]+.03,.012);o.connect(g);g.connect(m);o.start(T+q[1]);o.stop(T+q[1]+.12)})})}catch(e){}}   /* 窓が開く小さな音(このゲームの中で作った2音) */
 function known(k,r){return (met[k]||0)>=r[2]}
 function show(k,fresh){
  close();open=k;var P=D.p[k],L=layer(),w=win=E('div','w');w.setAttribute('role','status');w.appendChild(E('b','',P.n));
  P.r.forEach(function(r,i){var y=known(k,r),d=E('div',(y?'':'q')+(fresh===i?' new':''));d.style.animationDelay=(60+i*80)+'ms';d.appendChild(E('i','',r[0]));d.appendChild(E('span','',y?r[1]:'? ? ?'));w.appendChild(d)});
  w.addEventListener('click',function(ev){ev.stopPropagation();if(!sel)close()});L.appendChild(w);
  w.style.right='8px';w.style.top='8px';   /* 右上。左上には、いつもの戻るボタンがある */
  var q=at[k],R=cvA.getBoundingClientRect(),z=R.width/1536,r=w.getBoundingClientRect();   /* 顔に重なる時だけ、下へ置く */
  if(q&&!isPick()&&r.left<R.left+q.x1*z&&r.right>R.left+q.x0*z&&r.top<R.top+(q.y0+(q.y1-q.y0)*.5)*z&&r.bottom>R.top+q.y0*z){w.style.top='auto';w.style.bottom='8px'}}
 function close(){if(win){win.remove();win=null}open=null}
 function touch(k){
  if(!tapped){tapped=1;sv()}blip()
  if(isPick()){if(sel===k)return;sel=k;show(k);tick();if(G.phase==='pick1230')later(200,function(){cue0()});return}
  if(open===k)close();else show(k)}
 /* えらぶ画面: だれかをさわるまで、カンペとマイクを出さない */
 var cue0=showCue;showCue=function(){if(isPick()&&!sel){G.phase='pick1230';clearPanel();return}return cue0.apply(this,arguments)};
 /* 会話が終わった時: 1回ぶん知る。新しく開いた行だけ光らせて、少し見せてから次へ(さわればすぐ次へ) */
 function learned(k,done){
  var a=met[k]||0,P=D.p[k],fr=-1;met[k]=a+1;sv();P.r.forEach(function(r,i){if(r[2]===a+1)fr=i});if(fr<0){close();done();return}
  show(k,fr);try{Snd.fx('ding')}catch(e){}var d=0,s=document.querySelector('#sceneView');function go(){if(d)return;d=1;clearTimeout(T);s.removeEventListener('click',go,true);close();done()}var T=setTimeout(go,2600);setTimeout(function(){if(!d)s.addEventListener('click',go,true)},500)}
 function reset(){sel=null;close();Object.keys(hit).forEach(function(k){hit[k].remove();delete hit[k]});Object.keys(tag).forEach(function(k){tag[k].remove();delete tag[k]});if(mark){mark.remove();mark=null}at={}}
 function clear(){met={};tapped=0;try{localStorage.removeItem(KEY)}catch(e){}}
 return {d:D,met:function(k){return met[k]||0},set:function(k,n){met[k]=n;sv()},learned:learned,sel:function(){return sel},open:function(){return open},reset:reset,clear:clear,at:function(k){return at[k]}}})();
