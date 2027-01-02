/* ===== 動詞のコンパス(キング 2027-01-02) =====
   キングの言葉: 「コンパスがオンの間は、どの場面でも相手の動詞が光って表示される」「使うか使わないかは本人が選ぶ。設定画面でもオン・オフできる」「光るのは基本動詞だけではなく、相手の質問の動詞全部」
   1. VTAG  : 質問の文 → 光らせる語(表 = verbs0102_data.py)。外へは通信しない
   2. VCOMP : 手に入れる → 「使う」 → 同じ相手と1回ためす → ルルの説明。オン・オフは 右上のアイコン / 🎒の「道具」 / 設定の「ひょうじ」の3か所(覚える所は save.keep の1つ)
      it_vcomp=持っている  vc_off=オフ  vc_tried=ためし終わった
   恒常テスト: tests/test_verbcompass0102.py(決まりと、相手の質問2,172文の正解表)・tests/test_verbcompass0102_ui.py(実ブラウザ) */
/* ---------- 1. 動詞を見つける(表 = verbs0102_data.py)。文 → 光らせる所 [[はじめ,おわり],...] ----------
   光らせる: その質問の動詞(基本動詞だけではなく全部)と、そのまま返事に持っていける will / would / can / could / should / have(been など)
   光らせない: do / does / did(返事に持っていけない)・進行形の am / is / are(あとの -ing が光る)・相手自身のことを聞く Can I / May I / Shall we の助動詞
   is / are / was は、その質問にほかの動詞がない時に光る(Is this your bag? → Yes, it is.) */
var VTAG=(function(){
 var D=/*VERBS*/null,self={},F={},ING={},PP={},AMB={},NO={},C={},CN=0;
 function set(s){var o={};s.split(' ').forEach(function(x){o[x]=1});return o}
 var V='aeiou';
 function ing(b){if(/ie$/.test(b))return b.slice(0,-2)+'ying';if(/[^eoy]e$/.test(b))return b.slice(0,-1)+'ing';if(/^(tip|tap|stop|skip|slip|chat|wrap|scan|drop|shop|ship|plan|grab|clap|snap|hug|jog|pat|cut|sit|put|get|run|win|hit|set|let|swim|fit|step)$/.test(b))return b+b.slice(-1)+'ing';return b+'ing'}
 function ed(b){if(/e$/.test(b))return b+'d';if(/[^aeiou]y$/.test(b))return b.slice(0,-1)+'ied';if(/^(tip|tap|stop|skip|slip|chat|wrap|scan|drop|shop|ship|plan|grab|clap|snap|hug|jog|pat|fit|step|prefer)$/.test(b))return b+b.slice(-1)+'ed';return b+'ed'}
 function es(b){if(/(s|x|ch|sh|o|z)$/.test(b))return b+'es';if(/[^aeiou]y$/.test(b))return b.slice(0,-1)+'ies';return b+'s'}
 function init(){if(self.ok||!D)return;self.ok=1;
  Object.keys(D.irr).forEach(function(b){F[b]=b;D.irr[b].forEach(function(f){F[f]=b;if(/ing$/.test(f)&&f!=='ring'&&f!=='bring'&&f!=='sing')ING[f]=1;else if(!/s$/.test(f))PP[f]=1});if(!ING[ing(b)]){F[ing(b)]=b;ING[ing(b)]=1}if(/^(come|become|run|put|cut|let|read|set|cost)$/.test(b))PP[b]=1});
  D.reg.forEach(function(b){F[b]=b;F[es(b)]=F[es(b)]||b;F[ed(b)]=b;PP[ed(b)]=1;F[ing(b)]=b;ING[ing(b)]=1});
  D.amb.forEach(function(w){AMB[w]=1;AMB[es(w)]=1});D.noun.forEach(function(w){NO[w]=1})}
 var DO=set("do does did don't doesn't didn't"),MOD=set("will would can could shall should may might must 'll 'd won't wouldn't can't couldn't shouldn't cannot"),
  BE=set("am is are was were 's 're 'm isn't aren't wasn't weren't"),HV=set("have has had 've haven't hasn't hadn't"),
  PR=set('i you we they he she it who someone anyone everyone somebody anybody everybody people there that this these those'),OBJ=set('me you us him her it them this that these those'),
  ADV=set("really also still ever already just always usually often never not all both even please only now here there actually maybe today again once first then together quickly quietly kindly currently long"),
  DET=set("the a an my your our his her its their this that these those some any no every each another one two three four five six seven eight nine ten which what whose many much more most other same next last first second third good big small little nice long short new old best better early late hot cold warm free fresh local special great right wrong final single double green red blue white black yellow sweet side back front main full extra own"),PREP=set('of for with from in on at by about without as than like into near under over behind after before'),SD=set('the a an my your our their'),
  CAUS=set('let help make watch see hear have'),GV=set('like love enjoy mind try go keep start stop finish hate prefer come'),INTER=set("oh so well hey okay ok hi hello yes no and or but please sorry now um hmm ah then wow psst excuse welcome perfect great good nice right sure ready honestly tell still");
 function atoms(s){var a=[],r=/[A-Za-z\u00C0-\u024F]+(?:['\u2019][A-Za-z]+)*['\u2019]?/g,m;
  while((m=r.exec(s))){var w=m[0].replace(/\u2019/g,"'").toLowerCase(),i=m.index,q=w.indexOf("'"),pc=/[,;:\u2014\u2026.]\s*$/.test(s.slice(0,i))||i===0;
   if(q>0&&q<w.length-1&&!/n't$/.test(w)&&/'(s|re|ll|d|ve|m)$/.test(w)){var k=w.lastIndexOf("'");a.push({w:w.slice(0,k),a:i,b:i+k,c:pc});a.push({w:w.slice(k),a:i+k,b:i+w.length,q:1})}
   else a.push({w:w.replace(/'$/,''),a:i,b:i+m[0].replace(/['\u2019]$/,'').length,c:pc})}
  return a}
 function tag(s){
  var A=atoms(s),n=A.length,L={},i,j,k;
  function w(x){return x>=0&&x<n?A[x].w:''}
  function pv(x){x--;while(x>=0&&ADV[w(x)]&&!PR[w(x)])x--;return x}
  function nx(x){x++;while(x<n&&ADV[w(x)]&&!PR[w(x)])x++;return x}
  function sk(x){while(x<n&&ADV[w(x)]&&!PR[w(x)])x++;return x}
  function base(x){var t=w(x);return !!F[t]&&F[t]===t}
  function vf(x){var t=w(x);return !!F[t]&&!NO[t]&&!BE[t]&&!DO[t]&&!HV[t]||t==='have'||t==='do'}
  /* 名詞のかたまりを1つとばす: x から始まる主語のあとの位置 */
  function np(x){var t=w(x);if(/^(i|you|we|they|he|she|it|someone|anyone|everyone|somebody|anybody|everybody|there)$/.test(t)){x++;if(t==='you'&&/^(two|both|guys|all)$/.test(w(x)))x++;return x}
   if(/^(this|that|these|those)$/.test(t)&&base(x+1))return x+1;
   var y=x;while(y<n&&DET[w(y)]&&!F[w(y)])y++;if(y<n&&!A[y].q)y++;while(y<n&&!A[y].q&&!PR[w(y)]&&!DET[w(y)]&&!ADV[w(y)]&&!F[w(y)]&&!A[y].c)y++;return y}
  function det(x){var p=w(x-1);return !!DET[p]||!!PREP[p]||p==="'s"&&x>1&&!PR[w(x-2)]&&!/^(what|where|who|how|when|here|there|let|that|it)$/.test(w(x-2))}
  function lit(x){L[x]=1}
  for(i=0;i<n;i++){var t=w(i);
   if(A[i].q&&t==="'s"&&w(i-1)==='let'){delete L[i-1];j=nx(i);if(base(j))lit(j);continue}
   if(A[i].q&&t==="'s"&&!PR[w(i-1)]&&!/^(what|where|who|how|when|here|there|that|it|everything|something|which|why)$/.test(w(i-1))&&!/^(a|the|on|in|it)$/.test('')){ if(!(ING[w(i+1)]||DET[w(i+1)]||/^(ready|open|closed|nice|good)$/.test(w(i+1))))continue}
   if(L[i])continue;
   if(MOD[t]||DO[t]&&!A[i].q){   /* 助動詞: 主語をとばして、本動詞をさがす */
    var inv=PR[w(i+1)]||DET[w(i+1)]||!vf(nx(i)),x=i+1,y=-1,sj;
    if(!PR[w(i-1)]||i===0||A[i].c||t==="'d"&&!PR[w(i-1)]){sj=w(i+1);j=sk(np(i+1));for(k=j;k<Math.min(n,j+5);k++)if(vf(k)&&!ING[w(k)]&&(k===j||!det(k))||w(k)==="be"){y=k;break}if(y<0&&vf(nx(i))&&!PR[w(i+1)])y=nx(i)}
    else{sj=w(i-1);j=nx(i);if(vf(j)||w(j)==='be')y=j}
    if(y<0){if(t==='do'&&/^(it|that|them|this)$/.test(w(i+1)))lit(i);continue}
    lit(y);if(MOD[t]&&!/^(i|we|us)$/.test(sj)&&!(t==="'d"&&/^(how|where|what|why|when)$/.test(w(i-1))))lit(i);A[y].m=1;if(w(y)==='be'||w(y)==='have'){j=nx(y);if(w(y)==='be'&&ING[w(j)]&&!NO[w(j)]){delete L[y];lit(j)}}
    continue}
   if(BE[t]){var sb=-1;
    if(PR[w(i-1)]&&!A[i].c&&i>0&&!/^(who)$/.test(w(i-1))||/^(what|who|which|where|how)$/.test(w(i-1))&&ING[w(nx(i))])j=nx(i);else j=sk(np(i+1));
    if(ING[w(j)]&&!NO[w(j)]&&!det(j)){lit(j);A[j].m=1;continue}
    if(PP[w(j)]&&!AMB[w(j)]&&!det(j)&&w(j)!=='had'&&!base(j)){lit(j);A[j].m=1;continue}
    lit(i);continue}
   if(HV[t]&&!A[i].m){   /* have: been / got / 過去の形が続けば、have も返事に持っていける */
    if(PR[w(i-1)]&&i>0&&!A[i].c){j=nx(i);sj=w(i-1)}else{sj=w(i+1);j=sk(np(i+1))}
    if(w(j)==='been'||PP[w(j)]&&!det(j)&&!AMB[w(j)]){lit(j);A[j].m=1;if(!/^(i|we)$/.test(sj))lit(i);continue}
    if(t!=="'ve"){lit(i)}continue}
   if(t==='to'){j=nx(i);if((vf(j)||w(j)==='be')&&!ING[w(j)]&&base(j)){lit(j);A[j].m=1};continue}
   if(!vf(i)||L[i]||t==='have'||t==='do'&&0)continue;
   if(NO[t])continue;
   if(!AMB[t]){if(t==='do'){lit(i);continue}if(SD[w(i-1)]&&!ING[w(i-1)])continue;lit(i);continue}
   /* 名詞にもなる語 */
   var p=pv(i),pp=w(p);
   if(t==='like'){if(/^(i|you|we|they|people)$/.test(pp)&&!L[p-1]||(i===0||A[i].c)&&/^(it|them)$/.test(w(i+1))&&!/^(i|you|we)$/.test(w(i+2)))lit(i);continue}
   if((i===0||A[i].c||INTER[pp]&&p===i-1&&(p===0||A[p].c))&&!(/^(and|or)$/.test(pp)&&Object.keys(L).length)){j=i+1;if(j<n&&!A[j].c&&base(i)&&(DET[w(j)]||OBJ[w(j)]||w(j)==='to'||PR[w(j)]||/^(here|there|around|up|back|across|safely|inside|outside)$/.test(w(j)))||PP[t]&&!base(i)&&(SD[w(j)]||OBJ[w(j)])||j<n&&!A[j].c&&/^(stay|wait|look|walk|stand|rest)$/.test(t)&&PREP[w(j)])lit(i);continue}
   if(w(i-1)==='please'&&base(i)){lit(i);continue}
   if(/^(i|you|we|they|he|she|it|who|people)$/.test(pp)&&!ING[t]){if(CAUS[w(p-1)]||!/^(closed|lost|married|scared|tired|ready|present|surprised|worried|excited|open|clear|clean|warm)$/.test(t))lit(i);continue}
   if(pp==='us'||pp==='me'||pp==='him'||pp==='her'){if(CAUS[w(p-1)]&&base(i))lit(i);continue}
   if(/^(and|or)$/.test(pp)&&base(i)&&Object.keys(L).some(function(x){return x<i})&&(i+1>=n||A[i+1].c||DET[w(i+1)]||OBJ[w(i+1)]||PREP[w(i+1)]||ADV[w(i+1)]||/^(around|next|along|up|down|out|back)$/.test(w(i+1)))){lit(i);continue}
   if(ING[t]&&GV[F[pp]]&&L[p])lit(i);
   if(base(i)&&/^(go|come)$/.test(pp)&&L[p])lit(i)}
  var o=[];Object.keys(L).map(Number).sort(function(a,b){return a-b}).forEach(function(x){o.push([A[x].a,A[x].b])});return o}
 /* FIX の「語#2」を場所に直す */
 function fixed(s,f){var o=[];(f?f.split(' '):[]).forEach(function(x){var q=x.split('#'),k=+(q[1]||1),r=new RegExp("(^|[^A-Za-z'])("+q[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+")(?![A-Za-z])",'gi'),m;if(q[0].charAt(0)==="'")r=new RegExp('()('+q[0]+')(?![A-Za-z])','gi');while((m=r.exec(s)))if(--k===0){o.push([m.index+m[1].length,m.index+m[0].length]);break}});return o.sort(function(a,b){return a[0]-b[0]})}
 self.set=function(d){D=d;self.ok=0;init()};
 self.sent=function(s){init();if(!D)return [];var k=s.replace(/\u2019/g,"'").trim(),f=D.fix[k],off=s.indexOf(s.trim());if(f!=null)return fixed(s.replace(/\u2019/g,"'"),f);return tag(s)};
 /* 何文かの台詞 → 質問の文だけ見る */
 self.line=function(t){t=String(t||'');if(C[t])return C[t];var o=[],r=/[^.?!\u2026]*(?:[.?!\u2026]+["'\u201D\u2019)]*|$)/g,m,at=0;
  while((m=r.exec(t))){if(!m[0]){break}var s=m[0];at=m.index;if(/\?/.test(s)&&!/[\u3040-\u30FF\u4E00-\u9FFF]/.test(s))self.sent(s).forEach(function(x){o.push([x[0]+at,x[1]+at])})}
  if(++CN>400){C={};CN=0}return C[t]=o};
 init();return self})();
/* ---------- 2. 動詞のコンパス(道具) ---------- */
var VCOMP=(function(){
 var self={},ART='item-verb-compass-v1.png',SRC='',BUSY=0;
 /* 仮の置き場(キングに確認中): はじめてのナイロビの入国審査のあと。もう通りすぎた人は、次に、土地のスタッフと話した場面のあと */
 var PLACE=/^nbo_immig[12]$/,NOT=/^(hnd_|[a-z]{3}_(chat\d|ft|rv_|x_|sch_|cafe242|ev_|plane|gate|board|dep))/,
  STAFF=/\b(staff|officer|clerk|vendor|seller|desk|agent|receptionist|barista|guide|driver|ranger|shopkeeper|owner|keeper)\b/i;
 var X=self.X={
  name:'動詞のコンパス',head:'道具',use:'使う',later:'あとで',ask:'Do you want to use it now?',
  q:['One more question. Where do you want to go next?','Oh, wait! Where do you want to go first?'],
  y:'*I* *want* to *go* to a *cafe*.',yjp:'カフェに行きたいです。',
  fin:['A cafe? Good choice. Have fun!','A cafe? Good choice. Enjoy it!'],verbs:['want','go'],
  again:'光った want と go を使って、もう1回 言ってみよう！',
  how:'こうやって使うんだよ。オフにしてカンペのままでしたい時は、アイコンをもう1回タップすると消えるよ。もう一度出したい時は、道具からチェックしてね',
  off:'道具から、いつでも出せるよ。',ok:'OK',setd:'相手の 質問の 動詞が 光る'};
 function keep(){if(!save.keep||typeof save.keep!=='object')save.keep={};return save.keep}
 function put(k,v){var q=keep();if(v)q[k]=1;else delete q[k];storeSave()}
 /* 覚える所は旅のセーブ1つ(save.keep)だけ。アイコン・道具・設定の3か所とも、ここを見る。「つづきから」で残り、「はじめから」で消える */
 var has=self.has=function(){try{return !!(save.keep&&save.keep.it_vcomp)}catch(e){return false}},
  on=self.on=function(){return has()&&!save.keep.vc_off};
 self.set=function(v){if(!has())return;put('vc_off',!v);sync()};

 /* ---------- 見た目 ---------- */
 function css(){if($m('vc0102css'))return;var s=el('style');s.id='vc0102css';s.textContent=
  '.vb{color:#ffd54a;text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:5px;text-shadow:0 0 10px rgba(255,213,74,.75)}'+
  '#msgText .vb.go,.vcsee .vb{animation:vbGlow 1.5s ease-in-out 3}@keyframes vbGlow{50%{text-shadow:0 0 14px #ffd54a,0 0 4px #fff}}'+
  '.ceSay .vb{color:inherit;text-decoration-color:#e09a00;text-shadow:none;background:#ffe27a;border-radius:3px;box-shadow:0 0 0 2px #ffe27a}'+
  '#vcIcon{position:absolute;top:calc(6px + env(safe-area-inset-top,0px));right:6px;width:44px;height:44px;box-sizing:border-box;padding:2px;border-radius:10px;border:2px solid #ffd54a;background:rgba(5,7,15,.75);cursor:pointer;z-index:3}#vcIcon[hidden],#sceneView.gs #vcIcon,#sceneView.mth #vcIcon{display:none}'+
  '#vcIcon img{display:block;width:100%;height:100%;image-rendering:pixelated}#vcIcon.new{animation:vcPop .5s ease-out 1,vcHot 1.1s ease-in-out .5s infinite}'+
  '@keyframes vcPop{0%{transform:scale(0)}70%{transform:scale(1.25)}100%{transform:scale(1)}}@keyframes vcHot{50%{box-shadow:0 0 0 5px rgba(255,213,74,.55),0 0 16px #ffd54a}}'+
  '.cue .w.vbc{background:linear-gradient(transparent 62%,#ffd54a 62%);border-radius:2px}'+
  '.vcsee{background:#05070f;border:3px solid #f4f1e8;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;gap:8px;font-weight:800;font-size:20px;line-height:1.5;color:#fff}.vcsee small{display:block;font-size:12px;line-height:1.3;color:#b9c0d4;font-weight:700}'+
  '.vctool{margin-top:10px}.vctool .h{font-weight:800;font-size:15px;margin:0 0 4px}.vctool button{display:flex;align-items:center;gap:10px;width:100%;min-height:52px;padding:4px 12px;box-sizing:border-box;border:3px solid #1d2a4d;border-radius:8px;background:#fff;color:#1d2a4d;font:inherit;font-weight:800;font-size:17px;text-align:left;cursor:pointer}'+
  '.vctool i{flex:none;width:24px;height:24px;box-sizing:border-box;border:3px solid #1d2a4d;border-radius:5px;background:#fff;font-style:normal;font-size:20px;line-height:17px;text-align:center}.vctool [aria-checked=true] i{background:#ffd54a}.vctool img{width:34px;height:34px;image-rendering:pixelated}'+
  '@media (prefers-reduced-motion:reduce){#vcIcon.new,#msgText .vb.go,.vcsee .vb{animation:none}}';document.head.appendChild(s)}
 function pic(){var i=el('img');i.alt='';i.src=ARTBASE+ART;return i}
 /* 文 t の sp の所を光らせて、箱 p に入れる(文字は1字も変えない) */
 function fill(p,t,sp,c){p.textContent='';var at=0;sp.forEach(function(x){var a=x[0],b=Math.min(x[1],t.length);if(a>=b)return;if(a>at)p.appendChild(document.createTextNode(t.slice(at,a)));p.appendChild(el('span',c||'vb',t.slice(a,b)));at=b});if(at<t.length)p.appendChild(document.createTextNode(t.slice(at)))}

 /* ---------- 相手の質問の動詞を光らせる(黒い窓の文字が変わるたび)。オフの時は何もしない ---------- */
 function partner(t){
  if(typeof G==='undefined'||G.view!=='scene'||!G.scene||G.camp)return false;
  if(G.phase==='inter'||G.phase==='retry'||RETRY.indexOf(t)>=0)return false;   /* 発音の聞き返し(もう1回言って)は、返事に使う動詞ではない */
  var T=G.scene.turns&&G.scene.turns[G.ti],w=who.textContent;if(T&&T.npc===t)return w!=='King';   /* ルルが相手の会話もある */
  return !!w&&!/^(Lulu|King|ルル|キング)$/.test(w)}
 var OB=null;
 function paint(){
  if(!OB||BUSY)return;var p=msgText,t=p.textContent,k=p.children,i,had=0;
  for(i=0;i<k.length;i++){if(!k[i].classList.contains('vb'))return;had=1}   /* 紫の聞き返し・歌詞など、ほかの飾りがある時はさわらない */
  var full=SRC&&SRC.indexOf(t)===0?SRC:t,sp=t&&on()&&partner(full)?VTAG.line(full).filter(function(x){return x[0]<t.length}):[];
  if(!sp.length&&!had)return;BUSY=1;fill(p,t,sp,t===full?'vb go':'vb');OB.takeRecords();BUSY=0}
 /* 黒い窓ではない所(カールや知らない人の吹き出し) */
 self.mark=function(p,w){try{if(!on()||/^(Lulu|King|ルル|キング)$/.test(w||''))return;css();var t=p.textContent,sp=VTAG.line(t);if(sp.length)fill(p,t,sp)}catch(e){}};

 /* ---------- アイコン(場面の絵の右上) ---------- */
 function icon(){var b=$m('vcIcon');if(b)return b;var st=document.querySelector('#sceneView .stage');if(!st)return null;
  b=el('button');b.id='vcIcon';b.type='button';b.hidden=true;b.setAttribute('aria-label',X.name+'を オフにする');b.appendChild(pic());b.addEventListener('click',function(ev){ev.stopPropagation();self.set(false)});st.appendChild(b);return b}
 function tick(x){x.setAttribute('aria-checked',on()?'true':'false');x.querySelector('i').textContent=on()?'✓':''}
 function sync(){css();var b=icon();if(b){b.hidden=!on();if(!on())b.classList.remove('new')}paint();
  [].forEach.call(document.querySelectorAll('.vctool button'),tick);
  var g=$m('vcSet');if(g)g.setAttribute('aria-pressed',on()?'true':'false')}
 self.sync=sync;

 /* ---------- 道具(🎒の中)・設定 ---------- */
 self.row=function(c,before){if(!has()||!c)return;css();var d=el('div','vctool'),b=el('button'),i=el('i','');d.appendChild(el('div','h',X.head));b.type='button';b.setAttribute('role','checkbox');b.appendChild(i);b.appendChild(pic());b.appendChild(el('span','',X.name));
  b.addEventListener('click',function(){self.set(!on())});d.appendChild(b);tick(b);c.insertBefore(d,before||null);sync()};   /* 水晶のポケットは、箱を画面に入れる前に呼ぶ。だから自分の印は、じかに付ける */
 function setting(){if(!has())return;var s=[].filter.call($m('setBody').children,function(x){return /^ひょうじ/.test(x.textContent)})[0];if(!s)return;
  var r=el('div','stg'),x=el('div','tx'),b=el('button','tgl');x.appendChild(el('div','tt',X.name));x.appendChild(el('div','dd',X.setd));b.id='vcSet';b.type='button';b.setAttribute('aria-label',X.name);b.addEventListener('click',function(){self.set(!on())});r.appendChild(x);r.appendChild(b);s.appendChild(r);sync()}

 /* ---------- 手に入れる → 「使う」 → その場で1回ためす ---------- */
 function lastTurn(S){return S.turns&&S.turns[S.turns.length-1]}
 function due(S){
  try{if(window.__CHK||!S||!S.d||G.camp||G.view!=='scene'||has()&&(!on()||save.keep.vc_tried))return false;var d=S.d,v=String(S.vid||''),T=lastTurn(S);
   if(!T||d.ja||d.win||d.ev||d.camp78||d.dream||d.freetalk||d.school||d.shop||d.hook||S.from==='ev'||NOT.test(v))return false;
   if(!STAFF.test(T.ctx?T.ctx.who:d.who))return false;
   return PLACE.test(v)||has()||!!(save.seen&&(save.seen.nbo_immig1||save.seen.nbo_immig2))}catch(e){return false}}
 self.due=due;
 function live(S){return G.view==='scene'&&G.scene===S}
 self.get=function(S,cont){
  if(has()){use(S,cont);return}
  if(!IGET.get('vcomp',{put:function(ok){put('it_vcomp',1);put('vc_off',1);ok(true)}},function(r){if(!live(S))return;if(!r.kept){cont();return}choose(S,cont)}))cont()};
 function choose(S,cont){
  G.phase='inter';clearPanel();setMsgInstant(X.ask,'Lulu');$m('tapHint').textContent='';try{sayLulu(X.ask,.95,1.35)}catch(e){}
  var box=el('div','dqbox'),bs=[],used=0;[X.use,X.later].forEach(function(t,i){var b=el('button','dq'+(i?'':' sel'));b.type='button';b.setAttribute('data-vc',i?'later':'use');b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',t));
   ['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){bs.forEach(function(x,j){x.classList.toggle('sel',j===i)})})});
   b.addEventListener('click',function(){if(used||!live(S))return;used=1;stopSay();clearPanel();
    if(i){setMsgInstant(X.off,'Lulu');later(1900,function(){if(live(S))cont()})}
    else{self.set(true);$m('vcIcon').classList.add('new');try{Snd.jingle('pass')}catch(e){}setMsgInstant('','');later(700,function(){use(S,cont)})}});bs.push(b);box.appendChild(b)});
  panel.appendChild(box)}
 /* 同じ場所・同じ相手のまま、質問をもう1つ。返すのはいつものカンペと同じしくみ(マイク・単語タップ・ヘルプも同じ) */
 function use(S,cont){if(!live(S))return;var T0=lastTurn(S),im=/^nbo_immig/.test(S.vid)?1:0,T={npc:X.q[im],npcJp:'',cue:X.y,cueJp:X.yjp,ctx:T0&&T0.ctx,nh:0};if(!T.ctx)delete T.ctx;
  var S2=Object.assign({},S,{turns:[T],vct:{S:S,cont:cont,t0:Date.now(),n:0},evd:1,u212q:null,d:Object.assign({},S.d,{fin:X.fin[im],inter:[],lines:[],reveal:null,keep:null,rule:null})});
  css();sync();var b=$m('vcIcon');if(b)b.classList.add('new');G.scene=S2;G.ti=0;G.tries=0;G.ack=null;G.clar=null;npcTurn()}
 function missed(c){if(PREF.silent)return false;var a=plogLoad(),r=a[a.length-1];return !!(r&&r.ts>=c.t0&&r.v===G.scene.vid&&(r.miss||[]).some(function(m){return X.verbs.indexOf(m.t)>=0}))}
 function after(){var S2=G.scene,c=S2.vct;
  if(!c.n&&missed(c)){c.n=1;c.t0=Date.now();G.phase='inter';clearPanel();setMsgInstant(X.again,'Lulu');later(2300,function(){if(G.scene===S2){G.ti=0;G.tries=0;npcTurn()}});return}   /* 光った動詞だけ聞こえなかった時: 1回だけ、もう一度。止めない */
  G.phase='inter';clearPanel();stopSay();var T=S2.turns[0],see=el('div','vcsee');
  function line(w,t,sp){var d=el('div'),p=el('div');d.appendChild(el('small','',w));fill(p,t,sp);d.appendChild(p);see.appendChild(d)}
  var q=T.npc.replace(/^[^.!?]*[.!]\s*/,''),y=T.cue.replace(/\*/g,''),sp=[];X.verbs.forEach(function(v){var i=y.search(new RegExp('\\b'+v+'\\b'));sp.push([i,i+v.length])});
  line(T.ctx?T.ctx.who:S2.d.who,q,VTAG.line(q).filter(function(x){return X.verbs.indexOf(q.slice(x[0],x[1]))>=0}));line('キング',y,sp);panel.appendChild(see);
  setMsg(X.how,'Lulu');var row=el('div','row'),b=el('button','btn',X.ok),used=0;b.type='button';b.id='vcOk';row.appendChild(b);panel.appendChild(row);
  b.addEventListener('click',function(){if(used||G.scene!==S2)return;used=1;put('vc_tried',1);var i=$m('vcIcon');if(i)i.classList.remove('new');clearPanel();setMsgInstant('','');G.scene=c.S;G.phase='clear';c.cont()})}

 /* ---------- 本編につなぐ(もとの動きはそのまま。コンパスを持っていない・オフの時は素通し) ---------- */
 self.init=function(){if(self.ready)return;self.ready=1;css();
  var t0=typeText;typeText=function(x,cb){SRC=String(x==null?'':x);return t0(x,cb)};
  OB=new MutationObserver(paint);OB.observe(msgText,{childList:true});
  var h0=npcHide,b0=cueBlind,a0=advance,c0=showCue;
  npcHide=function(){return G.scene&&G.scene.vct?false:h0()};
  cueBlind=function(T){return G.scene&&G.scene.vct?false:b0(T)};   /* ためす時だけは、耳だけのモードでも文字を出す(光るのを見てもらうため) */
  advance=function(){if(G.scene&&G.scene.vct&&!G.camp){after();return}return a0.apply(this,arguments)};
  showCue=function(){c0.apply(this,arguments);if(G.scene&&G.scene.vct)[].forEach.call(panel.querySelectorAll('.cue .w'),function(w){if(X.verbs.indexOf(w.textContent.replace(/[^A-Za-z]/g,'').toLowerCase())>=0)w.classList.add('vbc')})};
  if(typeof openSettings==='function'){var o0=openSettings;openSettings=function(){var r=o0.apply(this,arguments);try{setting()}catch(e){}return r}}
  if(typeof PKMAP!=='undefined'&&PKMAP.menu){var m0=PKMAP.menu;PKMAP.menu=function(){var o=m0.apply(PKMAP,arguments);try{var bs=o.querySelector('.pkmbs');self.row(bs.parentNode,null)}catch(e){}return o}}
  if(typeof TRIP!=='undefined'&&TRIP.afterScene){var f0=TRIP.afterScene;TRIP.afterScene=function(S,cont){var sid=G.sid,day=(TRIP.state()||{}).day,ok=due(S);
   return f0.call(TRIP,S,function(){if(ok&&G.sid===sid&&G.scene===S&&G.view==='scene'&&(TRIP.state()||{}).day===day&&due(S))self.get(S,cont);else cont()})}}
  sync()};
 return self})();
try{window.VCOMP=VCOMP;VCOMP.init()}catch(e){window.__vcerr=String(e)}
