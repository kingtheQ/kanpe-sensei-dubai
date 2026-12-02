/* ===== フォニックスカード v3(43枚)の「失敗した音 → カード」の選び方(タスク128) =====
   画面にも通信にも保存にも触らない部品(語のリスト → カードのid を返すだけ)。ナイロビ(tour/)の合宿(camp.js)から呼ぶ。
   データは phocard_data.py(docs/materials/phonics-cards-v3 の表から生成)。優先順位は対応表どおり:
   紛らわしいペア(tier0) > 個別の音(tier1) > 母音(tier2) > #1・#2(tier3)。ただし #1・#2 は、そのカードの6語そのものが失敗したときだけ tier0.5(動かないカードにならないための例外。phocard_data.py の EXACT_TIER)。同じ段階なら、
   (1)ペアの入れ替わりで見つかった > (2)代表語に完全一致 > (3)綴りパターン(当たった長さが長い順) > (4)語の順 > (5)カードの番号。
   検出は綴りの簡易マッチ。完全な音声解析はしない。どれにも当たらないときは、まだ出していないカードを番号順に(フォールバック)。 */
var PCD=/*PCDATA*/null;
function pcNorm(w){return String(w==null?'':w).toLowerCase().replace(/[^a-z]/g,'')}
function pcRx(c){
 if(!c.R){c.R={pos:c.pos.map(function(s){return new RegExp(s)}),neg:c.neg.map(function(s){return new RegExp(s)})}}
 return c.R}
function pcExact(c,w){
 if(c.ex.indexOf(w)>=0)return true;
 return w.length>3&&/s$/.test(w)&&c.ex.indexOf(w.slice(0,-1))>=0}
/* 綴りパターンで当たった長さ(0=当たらない)。neg に当たったら 0 */
function pcSpell(c,w){
 var R=pcRx(c),i,m,best=0;
 for(i=0;i<R.neg.length;i++)if(R.neg[i].test(w))return 0;
 for(i=0;i<R.pos.length;i++){m=R.pos[i].exec(w);if(m&&m[0].length+1>best)best=m[0].length+1}   /* 長さ0の当たり(前向き検索だけのパターン)も「当たった」(1) */
 return best}
/* 失敗した語(exp)と聞こえた語(hd)が、ペアの入れ替わりか。返す値=ペアの種類('rl'|'ee'|'th'|'vowel')か ''。 */
function pcPairSub(exp,hd){
 var a=pcNorm(exp),b=pcNorm(hd),i,d;
 if(!a||!b||a===b)return '';
 if(a.length===b.length){
  d=[];for(i=0;i<a.length;i++)if(a.charAt(i)!==b.charAt(i))d.push([a.charAt(i),b.charAt(i)]);
  if(d.length&&d.every(function(p){return (p[0]==='r'&&p[1]==='l')||(p[0]==='l'&&p[1]==='r')}))return 'rl';
  if(d.length===1&&'aue'.indexOf(d[0][0])>=0&&'aue'.indexOf(d[0][1])>=0)return 'vowel'}
 if(a.replace(/th/g,'s')===b||a.replace(/th/g,'f')===b||b.replace(/th/g,'s')===a||b.replace(/th/g,'f')===a)return 'th';
 var sk=function(x){return x.replace(/[aeiouy]/g,'')},lg=/ee|ea/,sh=/^[^aeiouy]*i[^aeiouy]*$/;
 if(sk(a)===sk(b)&&((lg.test(a)&&sh.test(b))||(lg.test(b)&&sh.test(a))))return 'ee';
 return ''}
/* 語のリスト(list=[{t:失敗した語, h:聞こえた語(なくてもよい)}…])から1枚選ぶ。見つからなければ null */
function pcPickFrom(list){
 var best=null,i,j,k;
 for(i=0;i<list.length;i++){
  var raw=String(list[i].t==null?'':list[i].t),hd=list[i].h||'',toks=[pcNorm(raw)];
  raw.split(/[-‐-―]+/).forEach(function(p){var n=pcNorm(p);if(n&&n!==toks[0])toks.push(n)});
  var pk=pcPairSub(raw,hd);
  for(j=0;j<toks.length;j++){
   var w=toks[j];if(!w)continue;
   for(k=0;k<PCD.length;k++){
    var c=PCD[k],spec=0,len=0;
    if(c.pair){if(pk&&pk===c.pair&&j===0){spec=3;len=99}else if(pcExact(c,w)){spec=2;len=99}}
    else if(pcExact(c,w)){spec=2;len=99}
    else{len=pcSpell(c,w);if(len)spec=1}
    if(!spec)continue;
    var tr=(spec===2&&c.xt!=null&&c.xt!==undefined)?c.xt:c.tier;   /* #1・#2 は、そのカードの6語そのものが失敗したときだけ段階を上げる(phocard_data.py の EXACT_TIER) */
    var key=[tr,-spec,-len,i,c.n];
    if(!best||pcLess(key,best.key))best={key:key,card:c.id,word:w,tier:tr,spec:spec,i:i}}}}
 return best}
function pcLess(a,b){for(var i=0;i<a.length;i++){if(a[i]!==b[i])return a[i]<b[i]}return false}
/* groups=[list,list,…](新しい失敗 → 古い失敗 → いまのセリフ)。最初に見つかったグループの結果を返す。used=すでに出したカードのid配列(フォールバック用) */
function pcPick(groups,used){
 for(var g=0;g<groups.length;g++){var r=pcPickFrom(groups[g]);if(r){r.group=g;return r}}
 used=used||[];
 for(var k=0;k<PCD.length;k++)if(used.indexOf(PCD[k].id)<0)return {card:PCD[k].id,word:'',tier:PCD[k].tier,spec:0,group:-1,fallback:'unused'};
 return {card:PCD[0].id,word:'',tier:PCD[0].tier,spec:0,group:-1,fallback:'first'}}
/* セリフ(*で強調したカンペ文字)を語に分ける */
function pcWordsOf(cue){return String(cue||'').replace(/\*/g,'').split(/\s+/).map(function(t){return {t:t.replace(/^[^A-Za-z']+|[^A-Za-z']+$/g,''),h:''}}).filter(function(x){return x.t})}
