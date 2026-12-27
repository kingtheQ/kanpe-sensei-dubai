/* その日の発音の記録から「聞き取りに届きにくかった言葉」を1〜3個えらぶ(2026-12-27 試作)。
   ・画面に点数は出さない。ここで出す数字は、えらぶためだけに使う。
   ・「発音が悪い」とは決めない。聞き取りの部品が別の言葉として受けとった、という事実だけを使う。
   ・記録1件 r = 今の kanpe-pron-v1 の形 {ts,v,tg,hd,cf,ok,n,miss:[{t,h,k}]} ＋ 新しく足す案 {d:旅の日, c:都市, a:何回目に言ったか, i:場面の何番目の番か, alt:[ほかの候補], p:1=先へ進めた}
     新しい項目が無い古い記録でも動く(都市は場面IDの頭、日は ts から決める)。 */
var PICK=(function(){
 var key=function(s){return String(s||'').replace(/[^A-Za-z']/g,'').toLowerCase()};
 function lev(a,b){var d=[],i,j;for(i=0;i<=a.length;i++)d.push([i]);for(j=1;j<=b.length;j++)d[0][j]=j;
  for(i=1;i<=a.length;i++)for(j=1;j<=b.length;j++)d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]===b[j-1]?0:1));return d[a.length][b.length]}
 var one=function(from,to){return function(s){return s.replace(from,to)}};
 /* 音のパターン。has=その音をふくむか(発音記号) / f=同じ音にまとめる / w=重さ(意味を取りちがえやすい音ほど重い) / jp=説明用の名前 */
 var PAT=[
  {k:'dh', w:1,   has:/ð/,        f:one(/[ðdzvθstf]/g,'D'), jp:'声を出す th (them)'},
  {k:'th', w:1,   has:/θ/,        f:one(/[θstfð]/g,'T'),    jp:'息だけの th (thank)'},
  {k:'rl', w:1.5, has:/[rl]/,     f:one(/[rl]/g,'R'),       jp:'r と l (right / light)'},
  {k:'vb', w:1.5, has:/v/,        f:one(/[vb]/g,'B'),       jp:'v と b (very / berry)'},
  {k:'fh', w:1.2, has:/f/,        f:one(/[fh]/g,'F'),       jp:'f と h (food / hood)'},
  {k:'sh', w:1.2, has:/s|ʃ/,      f:one(/[sʃ]/g,'S'),       jp:'s と sh (sea / she)'},
  {k:'end',w:1.5, has:/[tdkgɡpbsz]$/, f:function(s){return s.replace(/[tdkgɡpbszvf][əuoʊɪi]?ː?$/,'')}, jp:'言葉の終わりの子音 (card)'},
  {k:'ng', w:1,   has:/[nmŋ]$/,   f:one(/[nmŋ]g?$/g,'N'),   jp:'終わりの n・m・ng (thing)'},
  {k:'ae', w:1,   has:/æ|ʌ/,      f:one(/[æʌɑa]ː?/g,'A'),   jp:'2つの「ア」 (cat / cut)'},
  {k:'er', w:1,   has:/ɜr|ɝ|ɜːr/, f:one(/(ɜː?r|ɝ|ɑː?r|ɔː?r?)/g,'E'), jp:'er と ar・or (work / walk)'},
  {k:'ii', w:1,   has:/ɪ|iː/,     f:one(/(ɪ|iː)/g,'I'),     jp:'短い i と長い ee (live / leave)'},
  {k:'w',  w:1,   has:/^w/,       f:one(/^(w|ʊ|u)?/,'W'),   jp:'w (would)'}];
 var WEAK=/^(a|an|the|to|of|for|at|in|on|is|are|am|was|and|or|as|it|do|does|can|have|has|from|with)$/;
 /* 届いたのに文字だけ違うもの(同じ音の言葉)は、はじめから数えない */
 var SAME={there:['their',"they're"],their:['there'],then:['than'],to:['two','too'],two:['to','too'],for:['four'],by:['buy'],buy:['by'],here:['hear'],right:['write'],one:['won'],see:['sea'],sea:['see'],no:['know'],our:['hour'],eight:['ate']};
 var strip=function(s){return String(s||'').replace(/[\/ˈˌ. ]/g,'')};
 function sound(t,h,ipa){   /* 目標の語と、聞こえた語から、入れかわった音のパターンを1つ決める。分からなければ null */
  var a=strip(ipa(t)),b=strip(ipa(h));if(!a)return null;
  if(!b){var r=null;if(/ð/.test(a)&&!/th/.test(h))r='dh';else if(/θ/.test(a)&&!/th/.test(h))r='th';return r}
  var d0=lev(a,b),best=null,gain=0;
  PAT.forEach(function(p){if(!p.has.test(a))return;var g=d0-lev(p.f(a),p.f(b));if(g>gain){gain=g;best=p.k}});
  return best}
 /* その1文を、数えてよいか(聞き取りの失敗を、言った人のせいにしない) */
 function fair(r){
  if(r.camp||!String(r.hd||'').trim())return 'none';       /* 何も届いていない=マイクや間合いのせいかもしれない */
  if(r.n>=3&&r.ok/r.n<.4)return 'noise';                    /* 文のほとんどが違う=まわりの音・別の文・途中切れ */
  return ''}
 function choose(rec,o){
  o=o||{};var ipa=o.ipa||function(){return ''},names=o.names||{},W={},skip={none:0,noise:0,name:0,tail:0,alt:0,same:0,short:0},ok={};
  rec.forEach(function(r){
   var toks=String(r.tg||'').split(' '),bad={},why=fair(r);(r.miss||[]).forEach(function(m){bad[key(m.t)]=1});
   if(why){skip[why]++;return}
   toks.forEach(function(t){var k=key(t);if(k&&!bad[k])ok[k]=(ok[k]||0)+1});
   (r.miss||[]).forEach(function(m){
    var t=key(m.t),h=key(m.h),at=toks.map(key).lastIndexOf(t);if(!t)return;
    if(names[t]||/\d/.test(toks[at]||'')){skip.name++;return}                       /* 地名・人名・数字は、聞き取りの部品が苦手 */
    if(t.length<2){skip.short++;return}
    if(!h&&at>=toks.length-2){skip.tail++;return}                                   /* 文の終わりが丸ごと無い=先にマイクが閉じた */
    if((SAME[t]||[]).indexOf(h)>=0){skip.same++;return}
    if((r.alt||[]).some(function(x){return (' '+String(x).toLowerCase().replace(/[^a-z' ]/g,'')+' ').indexOf(' '+t+' ')>=0})){skip.alt++;return}   /* 2番目・3番目の候補には、正しく入っていた */
    var s=h?sound(t,h,ipa):(WEAK.test(t)?'weak':null),e=W[t]=W[t]||{w:t,n:0,hs:[],s:{},ln:[]},ln=r.v+'|'+r.tg;
    if(e.ln.indexOf(ln)<0){e.ln.push(ln);e.n+=(h?1:.5)}                              /* 同じ文を何度言っても1回と数える */
    if(h&&e.hs.indexOf(h)<0)e.hs.push(h);if(s)e.s[s]=(e.s[s]||0)+1})});
  var L=Object.keys(W).map(function(k){var e=W[k],a=ok[k]||0;e.ok=a;e.p=e.n/(e.n+a+1);var b=Object.keys(e.s).sort(function(x,y){return e.s[y]-e.s[x]})[0];e.snd=b||null;return e});
  /* 音でまとめる: 2つ以上の文で起きた音だけを「今日の音」にする */
  var S={};L.forEach(function(e){if(!e.snd||e.snd==='weak')return;var p=PAT.filter(function(x){return x.k===e.snd})[0],g=S[e.snd]=S[e.snd]||{k:e.snd,w:p.w,sc:0,ln:{},ws:[]};g.ws.push(e);g.sc+=e.n*(.5+e.p);e.ln.forEach(function(l){g.ln[l]=1})});
  var B=Object.keys(S).map(function(k){var g=S[k];g.sc*=g.w*(o.last===k?.6:1);return g}).filter(function(g){return Object.keys(g.ln).length>=2}).sort(function(a,b){return b.sc-a.sc||(a.k<b.k?-1:1)});
  var by=function(a,b){return b.n*(.5+b.p)-a.n*(.5+a.p)||(a.w<b.w?-1:1)};
  if(B.length)return {snd:B[0].k,words:B[0].ws.sort(by).slice(0,3),skip:skip};
  /* 音にまとまらない日: 2つ以上の文で届かなかった言葉だけを、口の形の説明なしで1〜2個 */
  var Z=L.filter(function(e){return e.ln.length>=2&&e.snd!=='weak'}).sort(by).slice(0,2);
  return {snd:null,words:Z,skip:skip}}
 return {PAT:PAT,choose:choose,sound:sound,fair:fair,key:key}})();
if(typeof module!=='undefined')module.exports=PICK;
