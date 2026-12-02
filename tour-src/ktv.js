/* ============================================================
   カラオケ場面 sin_ktv1 の歌のパート(タスク132)。シンガポール(tour/singapore/)だけに入る。
   - 受付の会話が終わったあと(finishScene のなか)に呼ばれる: window.__ktvStart(S, done)。歌い終わる/おわるを押すと done() でマップにもどる。
   - 歌詞は、横長の枠・会話より大きい文字・歌い終わった部分から色が変わるカラオケ式(タスク118のカラオケ式の部品の仕様。118 は main に入っていなかったので、
     この仕様どおりの部品をここで作った。ほかの曲でも使えるよう、表(KTV)を渡せば動く形にしてある)。
   - マイクの判定・採点・点数はない。曲(伴奏)は「うたう」ボタンを押してから鳴らす(自動再生の制限)。鳴らせなかったときは、鳴らさずに歌詞だけ進める。
   - ルルは、丸かっこの答えの部分を、声(say)で答える。保存データには何も書かない。
   ============================================================ */
var KTV=/*KTVDATA*/null;
(function(){
 var SB=(typeof ARTBASE!=='undefined'?ARTBASE:'../assets/art/').replace(/art\/$/,'song/'),box=null,au=null,raf=0,spoken={},fin=null,stopped=false;
 function $(i){return document.getElementById(i)}
 function css(){if($('ktvcss'))return;var s=document.createElement('style');s.id='ktvcss';
  s.textContent='#ktv{flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;justify-content:flex-start;padding-top:6px}'
  +'#ktv .frame{background:var(--win);border:3px solid var(--line);border-radius:6px;box-shadow:0 0 0 2px var(--win),0 0 0 4px #5b6690;padding:14px 12px;text-align:center;min-height:150px;display:flex;flex-direction:column;justify-content:center;gap:10px}'
  +'#ktv .cur{font-size:32px;line-height:1.3;font-weight:900;letter-spacing:.02em;word-break:break-word}'
  +'#ktv .cur .d{color:#ffd36a}#ktv .cur .u{color:#e8ecff}#ktv .cur .lu.u{color:#c9b0ff}#ktv .cur .lu.d{color:#ff9ad0}'
  +'#ktv .nx{font-size:20px;line-height:1.3;font-weight:800;color:#8a94bb;min-height:26px}'
  +'#ktv .row{display:flex;gap:10px}#ktv .row button{flex:1;min-height:52px;font-size:20px}'
  +'@media (max-height:700px){#ktv .cur{font-size:26px}#ktv .nx{font-size:17px}#ktv .frame{min-height:120px}}';document.head.appendChild(s)}
 function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
 function parts(L){var a=[{t:L.king,l:0}];if(L.lulu)a.push({t:' ('+L.lulu+')',l:1});return a}
 function render(i,p){   /* i=いまの行, p=その行の進み(0〜1)。文字数に比例して左から色を変える */
  var L=KTV.lines[i],sg=parts(L),tot=0,pos=0,h='';sg.forEach(function(s){tot+=s.t.length});var upto=Math.round(tot*Math.max(0,Math.min(1,p)));
  sg.forEach(function(s){var d=Math.max(0,Math.min(s.t.length,upto-pos)),c=s.l?'lu ':'';
   h+='<span class="'+c+'d">'+esc(s.t.slice(0,d))+'</span><span class="'+c+'u">'+esc(s.t.slice(d))+'</span>';pos+=s.t.length});
  box.querySelector('.cur').innerHTML=h;
  var N=KTV.lines[i+1];box.querySelector('.nx').textContent=N?(N.king+(N.lulu?' ('+N.lulu+')':'')):''}
 function stop(){cancelAnimationFrame(raf);raf=0;if(au){try{au.pause();au.removeAttribute('src');au.load()}catch(e){}au=null}}
 function leave(){if(stopped)return;stopped=true;stop();var m=$('msg');if(m)m.hidden=false;var p=$('panel');if(p)p.innerHTML='';var f=fin;fin=null;if(f)f()}
 function lineAt(t){var i=-1;for(var k=0;k<KTV.lines.length;k++){if(t>=KTV.lines[k].t)i=k;else break}return i}
 function frame(t0,useAudio){
  var t=useAudio&&au?au.currentTime:(performance.now()-t0)/1000,i=lineAt(t);
  if(i<0){box.querySelector('.cur').innerHTML='<span class="u">♪</span>';box.querySelector('.nx').textContent=KTV.lines[0].king+' ('+KTV.lines[0].lulu+')'}
  else{var a=KTV.lines[i].t,b=i+1<KTV.lines.length?KTV.lines[i+1].t:KTV.end,p=Math.min(1,(t-a)/Math.max(.1,(b-a)*.88));render(i,p);
   var L=KTV.lines[i];if(L.lulu&&!spoken[i]&&p>=(L.king.length+1)/(L.king.length+L.lulu.length+3)){spoken[i]=1;try{if(typeof say==='function')say(L.lulu,.95,1.2,function(){},'lulu')}catch(e){}}}
  if(t>=KTV.end+.8){window.__ktvDone=1;setTimeout(leave,600);return}
  raf=requestAnimationFrame(function(){frame(t0,useAudio)})}
 window.__ktvStart=function(S,done){
  css();stopped=false;fin=done;spoken={};window.__ktvDone=0;
  var m=$('msg');if(m)m.hidden=true;var p=$('panel');p.innerHTML='<div id="ktv"><div class="frame"><div class="cur"><span class="u">♪</span></div><div class="nx"></div></div><div class="row"><button type="button" class="btn" id="ktvGo">▶ うたう</button><button type="button" class="btn sub" id="ktvEnd">おわる</button></div></div>';
  box=$('ktv');try{Snd.go(null)}catch(e){}
  $('ktvEnd').addEventListener('click',leave);
  $('ktvGo').addEventListener('click',function(){
   $('ktvGo').disabled=true;$('ktvGo').style.opacity=.5;var t0=performance.now(),on=false;
   try{var on0=localStorage.getItem('kd_snd')!=='off';
    if(on0){au=new Audio(SB+KTV.file);au.preload='auto';au.volume=.7;var pr=au.play();on=true;
     if(pr&&pr.catch)pr.catch(function(){au=null;t0=performance.now();})}}catch(e){au=null}
   frame(t0,!!on)});
  window.__ktvOpen=1};
})();
