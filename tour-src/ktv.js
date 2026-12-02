/* ============================================================
   カラオケ場面 sin_ktv1 の歌のパート(タスク132)。シンガポール(tour/singapore/)だけに入る。
   - 受付の会話が終わったあと(finishScene のなか)に __ktvStart(S, done) が呼ばれる。歌い終わる/「おわる」を押すと done() でマップにもどる。
   - 歌詞の見せ方は、タスク118のカラオケ式の部品(karaoke.css の #msg.kara=横長バンド・会話より大きい文字・歌った単語が金色+下線)をそのまま使う。
     行の中の配分は song.js の karaWords と同じ考え方。表(KTV)は ktv_data.py(この曲専用・初版の概算)。
   - マイクの判定・採点・点数はない。曲(伴奏)は「うたう」ボタンを押してから鳴らす(自動再生の制限)。鳴らせなかったときは歌詞だけ進める。
   - ルルは、丸かっこの答えの部分を、声(say)で答える。保存データには何も書かない。
   ============================================================ */
var KTV=/*KTVDATA*/null,KARACSS=/*KARACSS*/'';
(function(){
 var SB=(typeof ARTBASE!=='undefined'?ARTBASE:'../assets/art/').replace(/art\/$/,'song/'),au=null,raf=0,spoken={},fin=null,stopped=false;
 function $(i){return document.getElementById(i)}
 function css(){if($('ktvcss'))return;var s=document.createElement('style');s.id='ktvcss';
  s.textContent=KARACSS+'#ktv{display:flex;flex-direction:column;gap:10px;padding-top:6px}#ktv .row{display:flex;gap:10px}#ktv .row button{flex:1;min-height:52px;font-size:20px}'
  +'#msg.kara .kw.lu{color:#b9c8ff}#msg.kara .kw.lu.kd{color:var(--gold)}';   /* KARACSS=118の karaoke.css(シンガポールのページには入っていないので、ここで足す) */
  document.head.appendChild(s)}
 var KR={i:-9,w:null,n:-1,pv:null,nx:null};
 function karaOn(){var m=$('msg');if(!m)return;if(!KR.pv){KR.pv=document.createElement('div');KR.pv.className='kprev';KR.nx=document.createElement('div');KR.nx.className='knext';m.insertBefore(KR.pv,$('msgText'));m.appendChild(KR.nx)}m.classList.add('kara')}
 function karaOff(){var m=$('msg');if(!m)return;m.classList.remove('kara');if(KR.pv){KR.pv.remove();KR.nx.remove();KR.pv=KR.nx=null}KR.i=-9;KR.w=null;KR.n=-1}
 function lt(L){return L.king+(L.lulu?' ('+L.lulu+')':'')}
 function words(i){   /* 行 i の単語ごとの開始秒: 行の長さを単語の長さ(文字数+1)に比例配分。かっこの中=ルル */
  var L=KTV.lines[i],t0=L.t,t1=i+1<KTV.lines.length?KTV.lines[i+1].t:KTV.end,ws=lt(L).split(' '),tot=0,c=0,out=[],k,lu=0;
  var cl=function(w){return w.replace(/[^A-Za-z0-9’']/g,'').length+1};
  for(k=0;k<ws.length;k++)tot+=cl(ws[k]);
  for(k=0;k<ws.length;k++){if(ws[k].charAt(0)==='(')lu=1;out.push({t:ws[k],s:t0+(t1-t0)*.88*c/tot,lu:lu});c+=cl(ws[k])}
  return out}
 function show(t){
  var i=-1,k,L=KTV.lines;for(k=0;k<L.length;k++){if(L[k].t<=t)i=k;else break}
  karaOn();var tx=$('msgText');
  if(i!==KR.i){KR.i=i;KR.n=-1;KR.pv.textContent=i>0?lt(L[i-1]):'';KR.nx.textContent=i+1<L.length?lt(L[i+1]):'';
   if(i<0){KR.w=null;tx.textContent='♪';KR.nx.textContent=lt(L[0])}
   else{KR.w=words(i);var sp=document.createElement('span');sp.className='kl';
    KR.w.forEach(function(w,j){var e=document.createElement('span');e.className='kw'+(w.lu?' lu':'');e.textContent=w.t;w.e=e;sp.appendChild(e);if(j<KR.w.length-1)sp.appendChild(document.createTextNode(' '))});
    tx.textContent='';tx.appendChild(sp)}}
  if(KR.w){var n=0;KR.w.forEach(function(w){if(w.s<=t)n++});if(n!==KR.n){KR.n=n;KR.w.forEach(function(w,j){w.e.classList.toggle('kd',j<n)})}}
  return i}
 function stop(){cancelAnimationFrame(raf);raf=0;if(au){try{au.pause();au.removeAttribute('src');au.load()}catch(e){}au=null}}
 function leave(){if(stopped)return;stopped=true;stop();karaOff();var p=$('panel');if(p)p.innerHTML='';var f=fin;fin=null;if(f)f()}
 function frame(t0,useAudio){
  var t=useAudio&&au?au.currentTime:(performance.now()-t0)/1000,i=show(t);
  if(i>=0){var L=KTV.lines[i];if(L.lulu&&!spoken[i]){var lw=0;KR.w.forEach(function(w){if(w.lu&&!lw)lw=w.s});if(t>=lw){spoken[i]=1;try{if(typeof say==='function')say(L.lulu,.95,1.2,function(){},'lulu')}catch(e){}}}}
  if(t>=KTV.end+.8){window.__ktvDone=1;setTimeout(leave,600);return}
  raf=requestAnimationFrame(function(){frame(t0,useAudio)})}
 window.__ktvStart=function(S,done){
  css();stopped=false;fin=done;spoken={};window.__ktvDone=0;
  $('panel').innerHTML='<div id="ktv"><div class="row"><button type="button" class="btn" id="ktvGo">▶ うたう</button><button type="button" class="btn sub" id="ktvEnd">おわる</button></div></div>';
  try{$('who').textContent=''}catch(e){}try{Snd.go(null)}catch(e){}show(0);
  $('ktvEnd').addEventListener('click',leave);
  $('ktvGo').addEventListener('click',function(){
   $('ktvGo').disabled=true;$('ktvGo').style.opacity=.5;var t0=performance.now(),on=false;
   try{if(localStorage.getItem('kd_snd')!=='off'){au=new Audio(SB+KTV.file);au.preload='auto';au.volume=.7;var pr=au.play();on=true;
     if(pr&&pr.catch)pr.catch(function(){au=null;t0=performance.now()})}}catch(e){au=null}
   frame(t0,!!on)})};
})();
