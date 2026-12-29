/* ===== 選択肢は声で選ぶ(新しい町の試作 2026-12-29・キング「選択肢は通常すべて声で選び、話せないモードの時だけ指で選ぶ形」) =====
   画面の形はそのまま(▶の行・絵のカード)。出ている選択肢の文を声に出すと、その行の ▶ が動いて、そのまま話が進む。
   ・文をほとんど全部言えたら、もう一度は言わせない(言ったばかりの文をまた読ませない)。短く言って選んだだけなら、いつもどおり見本 → カンペ。
   ・指で押しても選ばれず、▶ が動いてマイクが小さくはねる。「↻ Again」(聞き返し)だけは今までどおり指でも押せる。
   ・話せないモード(PREF.silent)・声の聞き取りが無いスマホ・マイクが許されていないとき・3回続けて合わないときは、今までどおり指。
   ・人の名前・土地の名前は合っているかに数えない(names1228 の一覧)。 */
var VOPT=(function(){
 var self={live:null,said:0};
 self.can=function(){return !window.__VOPT_OFF&&!!SR&&!PREF.silent&&!!panel};
 function words(t){return String(t||'').toLowerCase().replace(/[’‘]/g,"'").replace(/[^a-zà-ÿ0-9' ]+/g,' ').replace(/'/g,'').split(/\s+/).filter(Boolean)}
 function lev(a,b){if(Math.abs(a.length-b.length)>1)return 2;var i=0,j=0,e=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue}if(++e>1)return 2;if(a.length>b.length)i++;else if(a.length<b.length)j++;else{i++;j++}}return e+(a.length-i)+(b.length-j)}
 function same(a,b){return a===b||(a.length>=4&&b.length>=4&&lev(a,b)<=1)}
 var LIGHT=/^(i|a|an|the|to|am|im|is|it|its|we|are|can|have|just|now|you|my|please|do|and|of|in|for|ill|id|with|this|that|me|some|one)$/;
 /* 文 → 数える語。名前を外す。残らなければ名前も使う */
 function core(t){var tk=String(t).split(/\s+/),f=[];try{f=nmFlags(tk)}catch(e){}var a=words(tk.filter(function(x,i){return !f[i]}).join(' '));return a.some(function(x){return !LIGHT.test(x)})?a:words(t)}
 self.core=core;
 /* どの選択肢か: ほかの選択肢と重ならない語で比べる。同点は選ばない(聞き直す) */
 self.best=function(opts,heard){
  var H=words(heard),C=opts.map(function(o){return o.map(core)}),b=-1,m=0,tie=false;
  C.forEach(function(alts,i){
   var oth=[];C.forEach(function(x,j){if(j!==i)x.forEach(function(w){oth=oth.concat(w)})});
   var p=0;alts.forEach(function(w){
    var k=1,u=w.filter(function(x){return !LIGHT.test(x)&&oth.indexOf(x)<0});if(!u.length){u=w;k=.55}   /* 重ならない語が無い短い札(Same gate など)は、全部言えたときだけ、弱く数える */
    
    var h=u.filter(function(x){return H.some(function(y){return same(x,y)})}).length;p=Math.max(p,k*h/u.length)});
   if(p>m+1e-9){m=p;b=i;tie=false}else if(p>0&&Math.abs(p-m)<1e-9)tie=true});
  return m>=.5&&!tie?b:-1};
 /* 言えた割合(その文のうち何割を言ったか) */
 self.ratio=function(sent,heard){var H=words(heard),w=core(sent);return w.length?w.filter(function(x){return H.some(function(y){return same(x,y)})}).length/w.length:0};
 self.stop=function(){if(self.live){var o=self.live;self.live=null;o.off()}};
 /* 出し終わった選択肢に、声の耳をつける */
 self.arm=function(T,L){
  self.stop();if(!self.can()||T.vo28||G.phase!=='opts')return;
  var bs=[].slice.call(panel.querySelectorAll('.dqbox .dq, .jcards .jcard'));if(!bs.length||bs.length!==L.length)return;
  var sid=G.sid,done=false,open=false,bad=0,rec=null,idle=0;
  var opts=L.map(function(o){var a=[cueText(o.y)];if(o.en)a.push(o.en);return a});
  var row=el('div','row microw mic211row'),mic=el('button','btn','');mic.type='button';mic.setAttribute('aria-label','Speak');mic.appendChild(MICFAB.icon());mic.style.display='none';row.style.minHeight='0';row.appendChild(mic);panel.appendChild(row);MICFAB.bind(mic);
  function live(){return self.live===me&&G.sid===sid&&G.phase==='opts'&&row.isConnected}
  function off(){mic.classList.remove('down');mic.classList.remove('ftlisten');duckV(0);if(rec){var r=rec;rec=null;try{r.abort()}catch(e){}}}
  function duckV(n){try{if(typeof Snd!=='undefined'&&Snd.duck)Snd.duck(n?1:0)}catch(e){}}
  function give(){open=true;off()}
  function mark(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
  function hit(t){if(done||!live())return false;var i=self.best(opts,t);if(i<0)return false;done=true;off();mark(i);
   self.said=self.ratio(opts[i][0],t)>=.7?1:0;
   later(350,function(){if(G.sid!==sid||G.phase!=='opts'){self.said=0;return}self.live=null;self.pass=1;try{bs[i].click()}finally{self.pass=0}});return true}
  function go(){if(done||open||!live())return;var r;try{r=new SR()}catch(e){give();return}rec=r;var got='',err='';r.lang='en-US';r.interimResults=true;r.maxAlternatives=3;r.continuous=false;mic.classList.add('down');mic.classList.add('ftlisten');duckV(1);
   r.onresult=function(ev){if(rec!==r||done)return;var t='',f=false,alt=[];for(var i=0;i<ev.results.length;i++){t+=' '+(ev.results[i][0]&&ev.results[i][0].transcript||'');f=f||ev.results[i].isFinal!==false;for(var k=1;k<(ev.results[i].length||0);k++)alt.push(ev.results[i][k].transcript||'')}got=t.trim();
    if(f&&got&&!hit(got))alt.some(function(a){return hit(a)})};
   r.onerror=function(ev){err=(ev&&ev.error)||''};
   r.onend=function(){if(rec!==r||done)return;rec=null;if(!live()){off();return}if(/not-allowed|audio-capture|service/.test(err)){give();return}
    if(got){idle=0;if(hit(got))return;if(++bad>=3){give();return}}else if(++idle>=3){off();return}   /* だまっている間は、マイクを休ませる(押せばまた聞く) */
    later(250,go)};
   try{r.start()}catch(e){give()}}
  bs.forEach(function(b,i){b.addEventListener('click',function(ev){if(self.pass||open||!live())return;ev.stopImmediatePropagation();ev.preventDefault();mark(i);nudge()},true)});
  function nudge(){try{var f=document.getElementById('micFab')||mic;f.style.transition='transform .12s';f.style.transform='translateY(-8px)';setTimeout(function(){f.style.transform=''},140)}catch(e){}if(!rec&&!done){idle=0;go()}}
  mic.addEventListener('click',function(){if(done||open||!live())return;idle=0;off();later(120,go)});
  var me={off:off,hit:hit,go:go};self.live=me;self.L=L;later(200,go)};
 return self})();
/* 気持ちのカードは日本語の文字なので、声で選ぶときは言う英文を主に、日本語を小さく下に置く */
function voptFeel(){
 var S=G.scene,T=S&&S.turns[G.ti],bs=[].slice.call(panel.querySelectorAll('.dqbox.feel1222 .dq'));if(!T||!T.opts)return null;
 var L=bs.map(function(b){return T.opts.filter(function(o){return o.k===b.dataset.k&&(o.g||'base')===b.dataset.g})[0]});if(L.some(function(o){return !o}))return null;
 bs.forEach(function(b,i){var o=L[i],s=b.lastChild;if(o.fj&&s){s.textContent=cueText(o.y);var j=el('small','',o.fj);j.setAttribute('lang','ja');j.style.cssText='display:block;font-size:10px;opacity:.72;line-height:1.3;margin-top:2px';s.appendChild(j)}});
 return L}
(function(){
 function main(T){var m=T.opts.filter(function(o){return o.k!=='again'});return m.length?m:T.opts}
 var a=evOpts;evOpts=function(T){a(T);if(VOPT.can())VOPT.arm(T,main(T))};
 var b=forkOpts;forkOpts=function(T){b(T);if(VOPT.can())VOPT.arm(T,T.opts)};
 if(typeof winOpts==='function'){var c=winOpts;winOpts=function(T){c(T);if(VOPT.can())VOPT.arm(T,T.opts)}}
 var d=feelOpts;feelOpts=function(T){d(T);if(VOPT.can()){var L=voptFeel();if(L)VOPT.arm(T,L)}};
 var e=cardsOpts;cardsOpts=function(T){e(T);if(VOPT.can())VOPT.arm(T,T.opts)};
 var f=arrowOpts;arrowOpts=function(T){f(T);if(!T.vo28&&VOPT.can())VOPT.arm(T,T.opts)};
 /* 声で全部言えた文は、もう一度は言わせず、そのまま相手の返事へ */
 var g=sampleThenCue;sampleThenCue=function(T){if(VOPT.said){VOPT.said=0;T.vsaid=1;G.phase='pass';G.tries=0;clearPanel();later((window.gap213?gap213('pick',0):0),advance);return}return g(T)};
})();
/* 2026-12-29: 相手が話している間・締めの一言の間に、メッセージ枠をさわると、言い直しが始まって「次へ進む」合図が消え、場面が止まることがある(本編からの作り)。
   その間のタップでは言い直しを始めない。▼ が出ている時のタップ(次へ)と、キングの番で聞き直すタップは、いままでどおり */
(function(){var m=typeof document!=='undefined'&&document.getElementById&&document.getElementById('msg');if(!m||!m.addEventListener)return;
 m.addEventListener('click',function(ev){if(ev.target&&ev.target.closest&&ev.target.closest('button'))return;var h=document.getElementById('tapHint');if(h&&h.textContent==='▼')return;
  if(G.scene&&(G.phase==='pass'||G.phase==='rep'||(G.phase==='npc'&&spSay))){ev.stopImmediatePropagation();ev.preventDefault()}},true)})();
/* 長い1語(Congratulations! など)がカードの右にはみ出す時は、その語だけ、はばに収まる大きさにする */
(function(){if(typeof fitCue!=='function')return;var f=fitCue;fitCue=function(card){var r=f.apply(this,arguments);try{
 var cs=getComputedStyle(card),av=card.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
 [].forEach.call(card.querySelectorAll('.w'),function(w){var g=w.getBoundingClientRect().width;if(av>0&&g>av)w.style.fontSize=(parseFloat(getComputedStyle(w).fontSize)*av/g*.985).toFixed(1)+'px'})}catch(e){}return r}})();
