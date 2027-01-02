/* ===== 動詞のコンパス(キング 2027-01-02) =====
   キングの言葉: 「コンパスがオンの間は、どの場面でも相手の動詞が光って表示される」「使うか使わないかは本人が選ぶ。設定画面でもオン・オフできる」「光るのは基本動詞だけではなく、相手の質問の動詞全部」
   1. VTAG  : 質問の文 → 光らせる語(表 = verbs0102_data.py)。外へは通信しない
   2. VCOMP : ルルが誘う → 英会話カフェの先生がくれる → 「使う」 → 同じ先生と1回ためす → ルルの説明。オン・オフは 右上のアイコン / 地図の🎒の「道具」 / 設定の「ルルのポケット」の3か所(覚える所は save.keep の1つ)
      オンの間: 質問の動詞が光る・答えの文でも同じ動詞が光る・カンペを読む番か自由に答える番かを1行で出す
      it_vcomp=持っている  vc_off=オフ  vc_tried=ためし終わった
   恒常テスト: tests/test_verbcompass0102.py(決まりと、相手の質問2,172文の正解表)・tests/test_verbcompass0102_ui.py(実ブラウザ) */
/* ---------- 1. 動詞を見つける(表 = verbs0102_data.py)。文 → 光らせる所 [[はじめ,おわり],...] ----------
   光らせる: 質問の文にある動詞と、動詞を助ける言葉を、全部。do / does / did・am / is / are・have・will / would / can / may / shall なども省かない
   (キング 2027-01-02「do・does・didも光らせてほしい。Yes, I doの形で使うから。…文法を知っている前提で省かないでほしい」。それまでは、返事に持っていけない助けの言葉は光らせていなかった)
   答えの文(カンペ・選ぶ文)では、質問で光った動詞と同じ動詞だけが光る。形が変わっても同じ動詞なら光る(Did you sleep well? → I slept well.) */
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
   if(A[i].q&&t==="'s"&&w(i-1)==='let'){lit(i-1);j=nx(i);if(base(j))lit(j);continue}
   if(A[i].q&&t==="'s"&&!PR[w(i-1)]&&!/^(what|where|who|how|when|here|there|that|it|everything|something|which|why)$/.test(w(i-1))&&!/^(a|the|on|in|it)$/.test('')){ if(!(ING[w(i+1)]||DET[w(i+1)]||/^(ready|open|closed|nice|good)$/.test(w(i+1))))continue}
   if(L[i])continue;
   if(MOD[t]||DO[t]&&!A[i].q){   /* 助動詞: 主語をとばして、本動詞をさがす */
    var inv=PR[w(i+1)]||DET[w(i+1)]||!vf(nx(i)),x=i+1,y=-1,sj;
    if(!PR[w(i-1)]||i===0||A[i].c||t==="'d"&&!PR[w(i-1)]){sj=w(i+1);j=sk(np(i+1));for(k=j;k<Math.min(n,j+5);k++)if(vf(k)&&!ING[w(k)]&&(k===j||!det(k))||w(k)==="be"){y=k;break}if(y<0&&vf(nx(i))&&!PR[w(i+1)])y=nx(i)}
    else{sj=w(i-1);j=nx(i);if(vf(j)||w(j)==='be')y=j}
    lit(i);if(y<0)continue;
    lit(y);A[y].m=1;if(w(y)==='be'||w(y)==='have'){j=nx(y);if(w(y)==='be'&&ING[w(j)]&&!NO[w(j)])lit(j)}
    continue}
   if(BE[t]){var sb=-1;
    if(PR[w(i-1)]&&!A[i].c&&i>0&&!/^(who)$/.test(w(i-1))||/^(what|who|which|where|how)$/.test(w(i-1))&&ING[w(nx(i))])j=nx(i);else j=sk(np(i+1));
    lit(i);
    if(ING[w(j)]&&!NO[w(j)]&&!det(j)){lit(j);A[j].m=1;continue}
    if(PP[w(j)]&&!AMB[w(j)]&&!det(j)&&w(j)!=='had'&&!base(j)){lit(j);A[j].m=1;continue}
    continue}
   if(HV[t]&&!A[i].m){   /* have: been / got / 過去の形が続けば、have も返事に持っていける */
    if(PR[w(i-1)]&&i>0&&!A[i].c){j=nx(i);sj=w(i-1)}else{sj=w(i+1);j=sk(np(i+1))}
    lit(i);if(w(j)==='been'||PP[w(j)]&&!det(j)&&!AMB[w(j)]){lit(j);A[j].m=1}continue}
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
 /* 動詞の元の形(slept → sleep、isn't → be、I'll の 'll → will)。質問と答えで同じ動詞かを見る */
 var HELP={"'ll":'will',"won't":'will',"'d":'would',"wouldn't":'would',cannot:'can',"can't":'can',"couldn't":'could',"shouldn't":'should'};
 function lem(t){t=t.toLowerCase();return HELP[t]||(BE[t]||t==='be'||t==='been'||t==='being'?'be':DO[t]||t==='done'||t==='doing'?'do':HV[t]||t==='having'?'have':MOD[t]?t:F[t]||t)}
 /* 答えの文 y の中で、質問 q で光った動詞と同じ動詞の場所。名詞として使っている語(a drink など)は光らせない */
 self.lem=lem;self.reply=function(q,y){init();var S={},L={},o=[];if(!D)return o;y=String(y||'').replace(/\u2019/g,"'");q=String(q||'').replace(/\u2019/g,"'");self.line(q).forEach(function(x){S[lem(q.slice(x[0],x[1]))]=1});
  tag(y).forEach(function(x){L[x[0]]=1});atoms(y).forEach(function(a){if(!S[lem(a.w)])return;var be=y.slice(0,a.a);if(a.w==="'s"&&!/\b(it|that|there|here|he|she|what|where|who|how|let|this|everything|everyone|nothing)$/i.test(be)||a.w==='close'&&/\b(so|very|too|really)\s+$/i.test(be))return;   /* my mother's の 's ・so close は動詞ではない */
  if(!(L[a.a]||BE[a.w]||DO[a.w]||HV[a.w]||MOD[a.w]||F[a.w]&&!AMB[a.w]&&!NO[a.w]))return;o.push([a.a,a.b])});return o};
 /* 見せ方(キング 2027-01-02「3箇所光ると、どこがポイントか分かりません」「聞かれた形と返す形の対応が見えるように」): 光る所を2色に分けて、質問と答えで同じ色にする。
    vh = 助けの言葉(do / does / did / would / can / are …。ピンク)、無印 = 中身の動詞(黄色)。続く動詞は1つの塊(want to go)。
    What … do? の do は「自分の動詞に入れかえる所」なので光らせない(What would you like to do? → I'd like to …) */
 var MODW=/^(will|would|can|could|shall|should|may|might|must)$/;
 function word(t,x){return t.slice(x[0],x[1]).toLowerCase().replace(/\u2019/g,"'")}
 function join(t,S){var o=[];S.forEach(function(x){var p=o[o.length-1];if(p&&!p[2]&&!x[2]&&/^\s+(to\s+)?$/i.test(t.slice(p[1],x[0])))p[1]=x[1];else o.push(x)});return o}
 self.pair=function(t){init();t=String(t||'');var all=self.line(t),o=[],r=/[^.?!\u2026]*(?:[.?!\u2026]+["'\u201D\u2019)]*|$)/g,m;if(!all.length)return o;
  while((m=r.exec(t))&&m[0]){var a=m.index,b=a+m[0].length,S=all.filter(function(x){return x[0]>=a&&x[1]<=b});if(!S.length)continue;
   var wh=/\bwhat\b/i.test(t.slice(a,S[0][0])),cut={};
   S=S.filter(function(x,i){if(wh&&i&&/^(do|doing|done)$/.test(word(t,x))){cut[x[0]]=1;return false}return true});
   var later=false,K=[];
   for(var i=S.length-1;i>=0;i--){var l=lem(word(t,S[i])),h=MODW.test(l)||/^(do|be|have)$/.test(l)&&(i===0||later);if(!h)later=true;K[i]=[S[i][0],S[i][1],h?'vh':'']}
   K.forEach(function(x){var q=!x[2]&&/^(\s+to)\s+/i.exec(t.slice(x[1],b));if(q&&cut[x[1]+q[0].length])x[1]+=q[1].length});   /* like to [do] → like to */
   o=o.concat(join(t,K))}
  return o};
 /* 答えの文 y: 質問と同じ動詞に、質問と同じ色をつける */
 self.back=function(q,y){init();q=String(q||'');y=String(y||'');var K={},TO={},o=[];
  self.pair(q).forEach(function(x){var t=q.slice(x[0],x[1]).split(/\s+/);t.forEach(function(w,i){if(/^to$/i.test(w))return;var l=lem(w.replace(/\u2019/g,"'"));if(!(l in K)||x[2])K[l]=x[2];if(/^to$/i.test(t[i+1]||''))TO[l]=1})});
  self.reply(q,y).forEach(function(x){var w=word(y,x),l=lem(w);if(!(l in K)||/^(do|doing)$/.test(w)&&/\bto\s+$/i.test(y.slice(0,x[0])))return;o.push([x[0],x[1],K[l]])});
  o=join(y,o);o.forEach(function(x){if(x[2])return;var last=y.slice(x[0],x[1]).split(/\s+/).pop(),to=/^\s+to(?![A-Za-z])/i.exec(y.slice(x[1]));if(to&&TO[lem(last.replace(/\u2019/g,"'"))])x[1]+=to[0].length});
  return o};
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
 /* もらう所(キング 2027-01-02「ナイロビの英会話カフェでもらう形にしてください。もらえてる感があるからです」): 先生が、あいさつのあとにくれる。
    もうナイロビを通りすぎた人は、いまいる町の英語スクール(英会話カフェと同じしくみ)の先生から */
 var CAFE=/^[a-z]{3}_(eikaiwa1|sch_[fm]\d\d)$/,NOT=/^(hnd_|[a-z]{3}_(chat\d|ft|rv_|x_|sch_|eikaiwa|cafe242|ev_|plane|gate|board|dep))/,
  STAFF=/\b(staff|officer|clerk|vendor|seller|desk|agent|receptionist|barista|guide|driver|ranger|shopkeeper|owner|keeper)\b/i;
 var X=self.X={
  name:'動詞のコンパス',head:'道具',use:'使う',later:'あとで',ask:'Do you want to use it now?',
  inv:'英会話カフェあるよ、立ち寄ろうよ',invs:'英語スクールあるよ、立ち寄ろうよ',go:['英会話カフェにいく','ルルが行きたそうだから、行く','いいことありそうだから、行く'],yay:'やったー！ 行こう、行こう！',
  gift:'Wait! I have a gift for you.',
  q:["One more question. Do you want to go to the market?","Let's try it! Do you want to go to the market?"],
  y:'*Yes*, *I* *do*. *I* *want* to *go*!',yjp:'はい。行きたいです。',fin:'Great! Have fun!',verbs:['do','want','go'],   /* 光った言葉(言えたかを見る) */
  
  again:'光った言葉を使って、もう1回 言ってみよう！',
  how:'こうやって使うんだよ。オフにしてカンペのままでしたい時は、アイコンをもう1回タップすると消えるよ。もう一度出したい時は、道具からチェックしてね',
  off:'道具から、いつでも出せるよ。',ok:'OK',back:'ルルのポケットに 入れたよ',back2:'押すと、また出せる',
  way:{read:'📖 カンペを そのまま、声に出して 読んでね',tap:'📖 カンペの順に、単語を 押してね',ear:'👂 お手本を まねして、言ってね',pick:'👆 言いたいことを、1つ 選んでね',free:'💬 カンペなし。自分の言葉で、自由に 答えてね'}};
 function keep(){if(!save.keep||typeof save.keep!=='object')save.keep={};return save.keep}
 function put(k,v){var q=keep();if(v)q[k]=1;else delete q[k];storeSave()}
 /* 覚える所は旅のセーブ1つ(save.keep)だけ。アイコン・道具・設定の3か所とも、ここを見る。「つづきから」で残り、「はじめから」で消える */
 var has=self.has=function(){try{return !!(save.keep&&save.keep.it_vcomp)}catch(e){return false}},
  on=self.on=function(){return has()&&!save.keep.vc_off};
 self.set=function(v){if(!has())return;put('vc_off',!v);sync()};

 /* ---------- 見た目 ---------- */
 function css(){if($m('vc0102css'))return;var s=el('style');s.id='vc0102css';s.textContent=
  '.vb{color:#ffd54a;text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:5px;text-shadow:0 0 10px rgba(255,213,74,.75)}'+
  '.vb.vh{color:#ff9ad5;text-decoration-style:double;text-shadow:0 0 10px rgba(255,154,213,.75)}'+
  '#msgText .vb.go,.vcsee .vb{animation:vbGlow 1.5s ease-in-out 3}@keyframes vbGlow{50%{text-shadow:0 0 14px #ffd54a,0 0 4px #fff}}'+
  '.ceSay .vb{color:inherit;text-decoration-color:#e09a00;text-shadow:none;background:#ffe27a;border-radius:3px;box-shadow:0 0 0 2px #ffe27a}'+
  '.ceSay .vb.vh{color:inherit;background:#ffc4e6;box-shadow:0 0 0 2px #ffc4e6;text-decoration-color:#c2388a;text-shadow:none}'+
  '#vcIcon{position:absolute;top:calc(6px + env(safe-area-inset-top,0px));right:6px;width:44px;height:44px;box-sizing:border-box;padding:2px;border-radius:10px;border:2px solid #ffd54a;background:rgba(5,7,15,.75);cursor:pointer;z-index:3}#vcIcon[hidden],#sceneView.gs #vcIcon,#sceneView.mth #vcIcon{display:none}'+
  '#vcIcon img{display:block;width:100%;height:100%;image-rendering:pixelated}#vcIcon.new{animation:vcPop .5s ease-out 1,vcHot 1.1s ease-in-out .5s infinite}'+
  '@keyframes vcPop{0%{transform:scale(0)}70%{transform:scale(1.25)}100%{transform:scale(1)}}@keyframes vcHot{50%{box-shadow:0 0 0 5px rgba(255,213,74,.55),0 0 16px #ffd54a}}'+
  '.cue .w.vbc{background:linear-gradient(transparent 62%,#ffd54a 62%) no-repeat var(--p,0%) 0/var(--z,100%) 100%}'+
  '.cue .w.vbc.vh{background-image:linear-gradient(transparent 62%,#ff9ad5 62%)}.cue .w.vbj{position:relative}.cue .w.vbj::after{content:"";position:absolute;left:100%;width:10px;top:62%;bottom:0;background:#ffd54a}'+
  '.vcway{flex:none;font-weight:800;font-size:14px;line-height:1.3;color:#5a3d00;background:#ffe9a8;border-radius:6px;padding:1px 8px}#panel>.cue.vcw{padding-top:var(--vt,46px)}.cue .vcway{position:absolute;left:8px;right:8px;top:3px;box-sizing:border-box}.cue.vcw .lab{display:none}.vcway.free{color:#08315e;background:#bfe0ff}.vcway.pick{margin-bottom:-2px}'+
  '#vcToast{position:absolute;right:6px;top:calc(6px + env(safe-area-inset-top,0px));z-index:3;box-sizing:border-box;min-height:44px;padding:4px 10px;border:2px solid #ffd54a;border-radius:10px;background:rgba(5,7,15,.9);color:#fff;font:inherit;font-weight:800;font-size:14px;line-height:1.35;text-align:left;cursor:pointer}#vcToast small{display:block;font-size:12px;color:#ffd54a}'+
  '.vcinv .opt button:disabled{opacity:.45}'+
  '.vcsee{background:#05070f;border:3px solid #f4f1e8;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;gap:8px;font-weight:800;font-size:28px;line-height:1.4;color:#fff}@media (max-height:760px){.vcsee{font-size:23px;gap:4px;padding:8px 12px}}.vcsee small{display:block;font-size:12px;line-height:1.3;color:#b9c0d4;font-weight:700}'+
  '.vctool{margin-top:10px}.vctool .h{font-weight:800;font-size:15px;margin:0 0 4px}.vctool button{display:flex;align-items:center;gap:10px;width:100%;min-height:52px;padding:4px 12px;box-sizing:border-box;border:3px solid #1d2a4d;border-radius:8px;background:#fff;color:#1d2a4d;font:inherit;font-weight:800;font-size:17px;text-align:left;cursor:pointer}'+
  '.vctool i{flex:none;width:24px;height:24px;box-sizing:border-box;border:3px solid #1d2a4d;border-radius:5px;background:#fff;font-style:normal;font-size:20px;line-height:17px;text-align:center}.vctool [aria-checked=true] i{background:#ffd54a}.vctool img{width:34px;height:34px;image-rendering:pixelated}'+
  '@media (prefers-reduced-motion:reduce){#vcIcon.new,#msgText .vb.go,.vcsee .vb{animation:none}}';document.head.appendChild(s)}
 function pic(){var i=el('img');i.alt='';i.src=ARTBASE+ART;return i}
 /* 文 t の sp の所を光らせて、箱 p に入れる(文字は1字も変えない) */
 function fill(p,t,sp,c){p.textContent='';var at=0;sp.forEach(function(x){var a=x[0],b=Math.min(x[1],t.length);if(a>=b)return;if(a>at)p.appendChild(document.createTextNode(t.slice(at,a)));p.appendChild(el('span',(c||'vb')+(x[2]?' '+x[2]:''),t.slice(a,b)));at=b});if(at<t.length)p.appendChild(document.createTextNode(t.slice(at)))}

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
  var full=SRC&&SRC.indexOf(t)===0?SRC:t,sp=t&&on()&&partner(full)?VTAG.pair(full).filter(function(x){return x[0]<t.length}):[];
  if(!sp.length&&!had)return;BUSY=1;fill(p,t,sp,t===full?'vb go':'vb');OB.takeRecords();BUSY=0}
 /* 答えの文(キング 2027-01-02「答えの文でも同じ動詞が光るようにしてほしい」): カンペと、選ぶ文。質問で光った動詞と同じ動詞だけ */
 function ask(T){return T&&!npcHide()&&T.npc?T.npc.replace(/\*/g,''):''}
 function glow(c,T){var ws=[].slice.call(c.querySelectorAll('.w')),q=on()&&!c.classList.contains('blind')?ask(T):'',at=0,y=ws.map(function(w){return w.textContent}).join(' '),sp=q?VTAG.back(q,y):[];
  ws.forEach(function(w){var n=w.textContent.length,a=at,h=sp.filter(function(x){return x[0]<a+n&&x[1]>a})[0];at+=n+1;w.classList.toggle('vbc',!!h);w.classList.toggle('vh',!!h&&!!h[2]);w.classList.toggle('vbj',!!h&&h[1]>a+n+1);if(!h||!n)return;
   var s=Math.max(h[0],a),z=(Math.min(h[1],a+n)-s)/n;w.style.setProperty('--z',z*100+'%');w.style.setProperty('--p',z<1?(s-a)/n/(1-z)*100+'%':'0%')})}
 /* いまは カンペを読む番か、自由に答える番か(キング 2027-01-02「どちらなのか分かるようにしてほしい」)。コンパスがオンの間だけ、1行で出す */
 function way(k){return el('div','vcway'+(k==='free'?' free':k==='pick'?' pick':''),X.way[k])}
 /* 紙の大きさ合わせ(fitCue)の前後に足す2つ。
    1) 番の1行の下に、文字との間を1行ぶん空ける(1行の高さを測って決める)
    2) 長い語(Sightseeing. など)が、字の幅の広いスマホで紙の右から出る時だけ、その語を紙の幅まで縮める(コンパスがオフでも同じ。枝 light0102 の直しと同じ考え) */
 /* 2027-01-02(キング「カンペのフォントサイズが前より小さく見えます。本編に合わせて」): 文字の大きさは、番の1行が無い時(本編)と必ず同じ。
    先に本編の余白で大きさを決め、同じ大きさのまま入る中で、1行の下の間を 16px から広い順に選ぶ(入らない長い文だけ、間がせまくなる) */
 function room(c,fit){var o=c.querySelector('.vcway');if(!o){c.style.removeProperty('--vt');return fit()}
  c.classList.remove('vcw');var base=parseFloat(getComputedStyle(c).paddingTop);c.classList.add('vcw');
  function run(v){c.style.setProperty('--vt',v+'px');var r=fit();return {r:r,k:[].map.call(c.querySelectorAll('.w'),function(w){return getComputedStyle(w).fontSize}).join()+c.classList.contains('ovf')}}
  var want=run(base).k,low=o.offsetTop+o.offsetHeight,x;
  for(var g=16;g>0;g-=2){if(low+g<=base)break;x=run(low+g);if(x.k===want)return x.r}
  return run(base).r}
 function slim(c){if(!c.isConnected||c.classList.contains('blind'))return;var cs=getComputedStyle(c),m=c.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
  [].forEach.call(c.querySelectorAll('.w'),function(w){for(var i=0;i<4;i++){var b=w.getBoundingClientRect().width,z=parseFloat(getComputedStyle(w).fontSize);if(b<=m+.5||z<=16)return;w.style.fontSize=Math.max(16,Math.floor(z*m/b*10)/10-.1)+'px'}})}
 var PB=0;
 function deco(){if(PB||!OB)return;PB=1;try{
  var ok=on()&&G.view==='scene'&&G.scene&&!G.camp,T=ok&&G.scene.turns?G.scene.turns[G.ti]:null,c=panel.querySelector('.cue'),f=panel.querySelector('.ftbox'),b=panel.querySelector('.dqbox,.jcards'),o=panel.querySelector('.vcway');
  if(!ok){if(o)o.parentNode.removeChild(o);if(c){c.classList.remove('vcw');glow(c,null);if(o)fitCue(c)}}
  else if(c){if(!(T&&T.diag)){glow(c,T);if(!o&&!en0102()){var bl=c.classList.contains('blind');c.classList.add('vcw');c.appendChild(way(bl?'ear':!SR||PREF.silent?'tap':'read'));fitCue(c)}}}
  else if(f){if(!o&&!en0102())f.insertBefore(way('free'),f.firstChild)}
  else if(b&&!o&&!en0102()&&T&&T.opts&&!T.pk&&G.phase==='opts')panel.insertBefore(way('pick'),b);
  if(b&&T&&T.opts||b&&!ok)[].forEach.call(b.querySelectorAll('.dq>span:last-child'),function(p){var t=p.textContent,q=ok?ask(T):'',hit=ok&&T.opts.some(function(x){return x.y&&cueText(x.y)===t}),sp=q&&hit?VTAG.back(q,t):[];if(sp.length||p.querySelector('.vb'))fill(p,t,sp)});
  if(OB2)OB2.takeRecords()}finally{PB=0}}
 var OB2=null;
 /* 黒い窓ではない所(カールや知らない人の吹き出し) */
 self.mark=function(p,w){try{if(!on()||/^(Lulu|King|ルル|キング)$/.test(w||''))return;css();var t=p.textContent,sp=VTAG.pair(t);if(sp.length)fill(p,t,sp)}catch(e){}};

 /* ---------- アイコン(場面の絵の右上) ---------- */
 function icon(){var b=$m('vcIcon');if(b)return b;var st=document.querySelector('#sceneView .stage');if(!st)return null;
  b=el('button');b.id='vcIcon';b.type='button';b.hidden=true;b.setAttribute('aria-label',X.name+'を オフにする');b.appendChild(pic());b.addEventListener('click',function(ev){ev.stopPropagation();self.set(false);toast(st)});st.appendChild(b);return b}
 /* 消した直後だけ、どこへ行ったかを出す。押すと、ルルのポケット(設定)の「道具」が開く(キング 2027-01-02「もう一度出せるようにしてほしい」) */
 var TT=0;function untoast(){clearTimeout(TT);var t=$m('vcToast');if(t)t.remove()}
 function toast(st){untoast();var b=el('button');b.id='vcToast';b.type='button';b.appendChild(document.createTextNode('🎒 '+X.back));b.appendChild(el('small','',X.back2));b.addEventListener('click',function(ev){ev.stopPropagation();untoast();openSettings();var r=document.querySelector('#setBody .vctool');if(r){r.scrollIntoView({block:'center'});r.querySelector('button').focus({preventScroll:true})}});st.appendChild(b);
  TT=setTimeout(untoast,7000)}
 function tick(x){x.setAttribute('aria-checked',on()?'true':'false');x.querySelector('i').textContent=on()?'✓':''}
 function sync(){css();var b=icon();if(b){b.hidden=!on();if(!on())b.classList.remove('new')}if(on())untoast();paint();deco();
  [].forEach.call(document.querySelectorAll('.vctool button'),tick);}
 self.sync=sync;

 /* ---------- 道具(地図の🎒の中)・設定のルルのポケットの中 ---------- */
 self.row=function(c,before){if(!has()||!c)return;css();var d=el('div','vctool'),b=el('button'),i=el('i','');d.appendChild(el('div','h',X.head));b.type='button';b.setAttribute('role','checkbox');b.appendChild(i);b.appendChild(pic());b.appendChild(el('span','',X.name));
  b.addEventListener('click',function(){self.set(!on())});d.appendChild(b);tick(b);c.insertBefore(d,before||null);sync()};   /* 水晶のポケットは、箱を画面に入れる前に呼ぶ。だから自分の印は、じかに付ける */
 /* 設定の「ルルのポケット」のいちばん上にも、同じ「道具」の段 */
 function setting(){var s=[].filter.call($m('setBody').children,function(x){return /^ルルのポケット/.test(x.textContent)})[0];if(s)self.row(s,s.children[1])}

 /* ---------- 手に入れる → 「使う」 → その場で1回ためす ---------- */
 function lastTurn(S){return S.turns&&S.turns[S.turns.length-1]}
 function due(S){
  try{if(window.__CHK||!S||!S.d||G.camp||G.view!=='scene'||has()&&(!on()||save.keep.vc_tried))return false;var d=S.d,v=String(S.vid||''),T=lastTurn(S);
   if(!T||d.ja||d.win||d.ev||d.camp78||d.dream||d.freetalk||d.school||d.shop||d.hook||S.from==='ev'||NOT.test(v))return false;
   if(!STAFF.test(T.ctx?T.ctx.who:d.who))return false;
   return has()}catch(e){return false}}   /* 「あとで」にした人が、あとからオンにした時: 次に店や駅の人と話したあとに、1回だけためす */
 self.due=due;
 /* 英会話カフェの先生がくれる(あいさつのあと、メニューの前)。持っている人には何も起きない */
 function giftDue(S){return !window.__CHK&&!!S&&!S.vct&&CAFE.test(S.vid||'')&&(!has()||on()&&!save.keep.vc_tried)}
 self.gift=function(S,cont){if(has()){self.get(S,cont);return}
  G.phase='inter';clearPanel();$m('tapHint').textContent='';setMsg(X.gift,whoNow());var d=0,t0=performance.now();function go(){if(d||!live(S))return;d=1;self.get(S,cont)}spSay=true;try{sayAs(S.d.sp||'eikai_teacher',X.gift,.95,S.pitch,gd(function(){spSay=false;later(Math.max(500,2200-(performance.now()-t0)),go)}))}catch(e){}later(6000,function(){spSay=false;go()})};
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
 function use(S,cont){if(!live(S))return;var T0=lastTurn(S),im=CAFE.test(S.vid||'')?1:0,T={npc:X.q[im],npcJp:'',cue:X.y,cueJp:X.yjp,ctx:T0&&T0.ctx,nh:0};if(!T.ctx)delete T.ctx;
  var S2=Object.assign({},S,{turns:[T],vct:{S:S,cont:cont,t0:Date.now(),n:0},evd:1,u212q:null,d:Object.assign({},S.d,{fin:X.fin,inter:[],lines:[],reveal:null,keep:null,rule:null})});
  css();sync();var b=$m('vcIcon');if(b)b.classList.add('new');G.scene=S2;G.ti=0;G.tries=0;G.ack=null;G.clar=null;npcTurn()}
 function missed(c){if(PREF.silent)return false;var a=plogLoad(),r=a[a.length-1];return !!(r&&r.ts>=c.t0&&r.v===G.scene.vid&&(r.miss||[]).some(function(m){return X.verbs.indexOf(m.t)>=0}))}
 function after(){var S2=G.scene,c=S2.vct;
  if(!c.n&&missed(c)){c.n=1;c.t0=Date.now();G.phase='inter';clearPanel();setMsgInstant(X.again,'Lulu');later(2300,function(){if(G.scene===S2){G.ti=0;G.tries=0;npcTurn()}});return}   /* 光った動詞だけ聞こえなかった時: 1回だけ、もう一度。止めない */
  G.phase='inter';clearPanel();stopSay();var T=S2.turns[0],see=el('div','vcsee');
  function line(w,t,sp){var d=el('div'),p=el('div');d.appendChild(el('small','',w));fill(p,t,sp);d.appendChild(p);see.appendChild(d)}
  var q=T.npc.replace(/^[^.!?]*[.!]\s*/,''),y=T.cue.replace(/\*/g,'');
  line(T.ctx?T.ctx.who:S2.d.who,q,VTAG.pair(q));line('キング',y,VTAG.back(q,y));panel.appendChild(see);
  setMsg(X.how,'Lulu');var row=el('div','row'),b=el('button','btn',X.ok),used=0;b.type='button';b.id='vcOk';row.appendChild(b);panel.appendChild(row);
  b.addEventListener('click',function(){if(used||G.scene!==S2)return;used=1;put('vc_tried',1);var i=$m('vcIcon');if(i)i.classList.remove('new');clearPanel();setMsgInstant('','');G.scene=c.S;G.phase='clear';c.cont()})}

 /* ---------- 本編につなぐ(もとの動きはそのまま。コンパスを持っていない・オフの時は素通し) ---------- */
 self.init=function(){if(self.ready)return;self.ready=1;css();
  var t0=typeText;typeText=function(x,cb){SRC=String(x==null?'':x);return t0(x,cb)};
  OB=new MutationObserver(paint);OB.observe(msgText,{childList:true});OB2=new MutationObserver(deco);OB2.observe(panel,{childList:true});
  var h0=npcHide,b0=cueBlind,a0=advance,u0=fitCue;
  fitCue=function(c){var me=this,a=arguments,fit=function(){return u0.apply(me,a)};if(!c||!c.isConnected)return fit();var r=room(c,fit);slim(c);return r};
  npcHide=function(){return G.scene&&G.scene.vct?false:h0()};
  cueBlind=function(T){return G.scene&&G.scene.vct?false:b0(T)};   /* ためす時だけは、耳だけのモードでも文字を出す(光るのを見てもらうため) */
  advance=function(){if(G.scene&&G.scene.vct&&!G.camp){after();return}return a0.apply(this,arguments)};
  if(typeof openSettings==='function'){var o0=openSettings;openSettings=function(){var r=o0.apply(this,arguments);try{setting()}catch(e){}return r}}
  if(typeof PKMAP!=='undefined'&&PKMAP.menu){var m0=PKMAP.menu;PKMAP.menu=function(){var o=m0.apply(PKMAP,arguments);try{var bs=o.querySelector('.pkmbs');self.row(bs.parentNode,null)}catch(e){}return o}}
  if(typeof CAF242!=='undefined'&&CAF242.menu){var n0=CAF242.menu;CAF242.menu=function(){var S=G.scene;if(giftDue(S)){self.gift(S,n0);return}return n0.apply(this,arguments)}}
  if(typeof TRIP!=='undefined'&&TRIP.afterScene){var f0=TRIP.afterScene;TRIP.afterScene=function(S,cont){var sid=G.sid,day=(TRIP.state()||{}).day,ok=due(S);
   return f0.call(TRIP,S,function(){if(ok&&G.sid===sid&&G.scene===S&&G.view==='scene'&&(TRIP.state()||{}).day===day&&due(S))self.get(S,cont);else cont()})}}
  if(!(typeof EVQ!=='undefined'&&EVQ==='off'||/[?&]enc=off\b/.test(location.search)))setInterval(invTick,700);   /* ?ev=off・?enc=off(点検のために出来事を止める、もとからある印)の時は誘わない */
  sync()};

 /* ---------- ルルが英会話カフェへ誘う(キング 2027-01-02「寄らない人問題は、ルルが強引に誘う形で解決してください」) ----------
    いつ: コンパスを持っていない人が、その町のホテルに着いたあと(ホテルより先に街の場所へ行った人は、そこを1つ終えたあと)、地図に戻って落ち着いた時(約1.4秒)。断る選択肢はない。3つとも行く
    カフェでもらわずに出てきた時は、ほかの場面を1つ終えたら、また誘う。出発の手続きに入ったあと・羽田では誘わない */
 var IV=0,SKIP=0;
 function place(){try{var c=CAF242._D().c,k=Object.keys(c).filter(function(x){return x!=='hnd'})[0];return k==='nbo'?PBY.eikai:PBY[k+'school']}catch(e){return null}}
 function settled(){if(OM198.checkedIn())return true;return Object.keys(PBY).some(function(id){var g=TRIP.PLACEGRP[id];return !!g&&!/^hnd|_(arr|dep)$/.test(g)&&(PBY[id].v||[]).some(function(v){return (save.seen[v]||0)>0})})}
 function clearMap(){var e=document.elementFromPoint(innerWidth/2,innerHeight*.55);return !!(e&&e.closest('#map'))}   /* 手紙・夜の1枚・ポケットなどが上に出ている間は待つ */
 self.want=function(){try{return !window.__CHK&&!has()&&!SKIP&&G.view==='map'&&TRIP.inTrip()&&!/^(hdep|hret|sch|dep|sage)$/.test(MODE)&&!!place()&&!TRIP.lockedPlace(place().id)&&!OM198.walking()&&settled()&&!document.hidden&&$m('setView').hidden&&clearMap()}catch(e){return false}};
 function invTick(){if(G.view==='scene'&&G.scene&&!CAFE.test(G.scene.vid||''))SKIP=0;if(!self.want()){IV=0;return}if(++IV<2)return;IV=0;self.invite()}
 self.invite=function(){var pl=place();if(!pl||$m('wait242'))return;SKIP=1;css();try{CAF242.css()}catch(e){}
  var o=el('div','vcinv'),lu=el('div','lu'),im=el('img'),q=el('div','q'),op=el('div','opt'),bs=[],used=0;o.id='wait242';o.setAttribute('role','dialog');im.alt='';im.src=ARTBASE+'npc/cd159-lulu.png';im.onerror=function(){im.remove()};lu.appendChild(im);q.appendChild(el('b','','LULU'));var tx=el('span','',pl.id==='eikai'?X.inv:X.invs);q.appendChild(tx);lu.appendChild(q);o.appendChild(lu);o.appendChild(op);
  function sel(i){bs.forEach(function(b,j){b.className=j===i?'sel':''})}
  X.go.forEach(function(t,i){var b=el('button','',pl.id==='eikai'?t:t.replace('英会話カフェ','英語スクール'));b.type='button';b.addEventListener('pointerenter',function(){if(!used)sel(i)});b.addEventListener('focus',function(){if(!used)sel(i)});
   b.addEventListener('click',function(){if(used)return;used=1;sel(i);bs.forEach(function(x){x.disabled=true});tx.textContent=X.yay;try{Snd.jingle('pass')}catch(e){}setTimeout(function(){o.remove();if(G.view!=='map')return;OM198.goTo(pl.id,function(){enterPlace(pl.id)})},1100)});bs.push(b);op.appendChild(b)});
  document.body.appendChild(o);sel(0)};
 return self})();
try{window.VCOMP=VCOMP;VCOMP.init()}catch(e){window.__vcerr=String(e)}
