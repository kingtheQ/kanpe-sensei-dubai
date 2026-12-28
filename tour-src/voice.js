/* ===== 声(タスク016): 同意・記録(kanpe-voice-v1)・Azure 発音評価・設定 =====
   設計の正本: docs/pm/deliverables/013-ending-scores-design-v1.md
   声の行き先: ブラウザの音声認識(いつも) / Azure(同意した人の、旅の始めの宣言・窓口の読み返し・旅の終わりの宣言だけ)。
   キーはゲームに置かない。中継(relay/)が10分だけ使えるトークンを渡す。中継の URL が空なら Azure は使わない。
   build.py が /*RELAY_URL*/'' の中身を tour-src/relay-url.txt から差しこむ(中継のURLは、そこ1か所だけ)。 */
var VOICEKEY='kanpe-voice-v1',VREF='decl-v1',VCALC=2,CONSENT_VER=4;   /* VCALC: 4つの数字の意味の版。1=016の仮の式(正確さ×0.6＋流れ×0.2＋言い切り度[単語の一致率]×0.2)／2=Azure の値そのまま(タスク024)。印のない古い記録は1として扱う */
var RELAY_URL=/*RELAY_URL*/'';
var SDK_URL='https://cdn.jsdelivr.net/npm/microsoft-cognitiveservices-speech-sdk@1.45.0/distrib/browser/microsoft.cognitiveservices.speech.sdk.bundle-min.js';
var SDK_SRI='sha384-RrysmqdtkBJHdL3yBqslKJR4EMsU7hA1rz+HpC9qMY001mmfKeRcKisr+NyuyI6H';

/* ---- 保存: consent・旅ごとの始め/終わり・次の旅のメモ。「はじめから」でも消さない別のキー(苦手な音と同じ扱い) ---- */
function vLoad(){
 var v=null;try{v=JSON.parse(localStorage.getItem(VOICEKEY)||'null')}catch(e){}
 if(!v||typeof v!=='object'||v.v!==1)v={v:1,consent:null,trips:[],next:null};
 if(!Array.isArray(v.trips))v.trips=[];
 if(!v.consent||typeof v.consent!=='object'||typeof v.consent.az!=='boolean')v.consent=null;
 if(!v.next||typeof v.next!=='object')v.next=null;
 return v}
function vSave(v){try{localStorage.setItem(VOICEKEY,JSON.stringify(v))}catch(e){}}
function voiceRelayOn(){return /^https:\/\//.test(RELAY_URL)}
/* 同意の版(ver): 1=冒頭と終わりの宣言の2回／2=宣言2回＋窓口の読み返し(タスク024)／3=声と文字の行き先を全部書いた文(2026-12-24 キング)／4=足りなかった送り先・年齢・合成の声を足した文(2026-12-25 キング「この文で決まり」)。
   4より前の答えは「まだ聞いていない」と同じ扱い(null)。前の答えは違う説明への答えなので、答えた人にも新しい文を1回だけ出す。聞き直すまで Microsoft へは送らない。
   3に答えた人には、変わった所だけの1枚(voiceDiff1225)。1と2に答えた人は3の文を見ていないので、全文の1枚 */
function voiceConsent(){var c=vLoad().consent;if(!c||(c.ver||1)<CONSENT_VER)return null;return c.az}
/* 前の文に答えたことがあって、新しい文をまだ見ていない人(ページを開いたときに1回だけ出す) */
function voiceOldAnswer(){var c=vLoad().consent;return !!c&&(c.ver||1)<CONSENT_VER}
function voiceNeedConsent(){return voiceRelayOn()&&voiceConsent()===null}      /* 中継がなければ、送る先がないので聞かない */
function voiceAzureOn(){return voiceRelayOn()&&voiceConsent()===true}
function voiceSetConsent(b){var v=vLoad();v.consent={az:!!b,at:Date.now(),ver:CONSENT_VER};vSave(v)}
function voiceClear(){var v=vLoad();v.trips=[];v.next=null;vSave(v);if(typeof DREC!=='undefined')DREC.clearAll()}   /* タスク116: 端末に残した宣言の声も消える */              /* 同意の選びは残す(切り替えは別) */
function voiceSetNext(o){var v=vLoad();v.next=o;vSave(v)}
function voiceTripCur(){var v=vLoad();return v.trips.length?v.trips[v.trips.length-1]:null}
/* kind: 'decl'=旅の始め / 'decl_end'=旅の終わり。2周目の始めは、前の旅に終わりがあれば新しい旅として測り直す */
function voiceSetM(kind,M){
 var v=vLoad(),tr=v.trips.length?v.trips[v.trips.length-1]:null;
 if(kind==='decl'){if(!tr||tr.end)v.trips.push(tr={id:tr?tr.id+1:1,ref:VREF,start:null,end:null});tr.ref=VREF;tr.start=M}
 else{if(!tr)v.trips.push(tr={id:1,ref:VREF,start:null,end:null});tr.end=M}
 if(v.trips.length>20)v.trips=v.trips.slice(-20);
 vSave(v)}
/* ブラウザの音声認識だけで読んだとき(同意なし・通信なし)の記録。数字は null、単語ごとは bits だけ */
function voiceSaveSR(kind,tg,res,txt,T){
 voiceSetMPart(kind,{ts:Date.now(),src:'sr',tot:null,acc:null,flu:null,cmp:null,w:null,
  bits:res.words.map(function(w){return w.ok?'1':'0'}).join(''),heard:String(txt||'').slice(0,600)},T)}
/* タスク089: 始めの宣言は文ごとに区切って言う(T.dp)。文ごとの結果をためて、最後の文(T.dl)で1つにまとめ、これまでと同じ1件の記録(kanpe-voice-v1 の start)として残す。
   最初の文(T.df)で、前の途中までのたまりは捨てる。Azure の値は語数で重みづけして平均(1文でも Azure でなければ、まとめた記録はブラウザの音声認識の扱い) */
function voiceMergeM(L){
 var az=L.every(function(m){return m.src==='az'&&m.w&&m.w.length}),M={ts:L[L.length-1].ts,src:az?'az':'sr',tot:null,acc:null,flu:null,cmp:null,w:null,
  bits:L.map(function(m){return m.bits}).join(''),heard:L.map(function(m){return String(m.heard||'').trim()}).filter(Boolean).join(' ').slice(0,600)};
 if(az){var n=0,k=['tot','acc','flu','cmp'],sum=[0,0,0,0],w=[],sg=[];
  L.forEach(function(m){var c=m.w.length;n+=c;k.forEach(function(q,i){sum[i]+=(+m[q]||0)*c});w=w.concat(m.w);sg=sg.concat(m.sg||[])});
  M.calc=VCALC;M.tot=Math.round(sum[0]/n*10)/10;M.acc=Math.round(sum[1]/n*10)/10;M.flu=Math.round(sum[2]/n*10)/10;M.cmp=Math.round(sum[3]/n*10)/10;M.sg=sg;M.w=w}
 return M}
function voiceSetMPart(kind,M,T){
 if(kind==='decl'&&T&&T.dp){
  if(T.df||!G.dAcc)G.dAcc=[];G.dAcc.push(M);
  if(T.dl){var L=G.dAcc;G.dAcc=null;voiceSetM('decl',voiceMergeM(L))}
  return}
 voiceSetM(kind,M)}

/* ---- 中継からトークンをもらう(8秒で見切る)・Speech SDK を読みこむ(同意した人が読むときだけ) ---- */
var _vt=null,_sdkP=null;
var _vtP=null;   /* 2026-12-21: 取りに行っている最中のトークンは1つにまとめる(warm と発話が重なっても中継へは1回) */
function voiceToken(){
 if(_vt&&_vt.exp>Date.now())return Promise.resolve(_vt);
 if(_vtP)return _vtP;
 _vtP=new Promise(function(res,rej){
  var done=false,ac=(typeof AbortController!=='undefined')?new AbortController():null;
  var tm=setTimeout(function(){if(done)return;done=true;try{if(ac)ac.abort()}catch(e){}rej('token_timeout')},8000);
  var fail=function(e){if(done)return;done=true;clearTimeout(tm);rej(String(e))};
  try{fetch(RELAY_URL.replace(/\/+$/,'')+'/token',{cache:'no-store',signal:ac?ac.signal:undefined}).then(function(r){if(!r.ok)throw 'http'+r.status;return r.json()}).then(function(j){
   if(done)return;if(!j||typeof j.token!=='string'||!j.token)throw 'bad_token';
   done=true;clearTimeout(tm);_vt={token:j.token,region:String(j.region||'eastus'),exp:Date.now()+Math.max(60,+j.expiresInSec||60)*1000-20000};res(_vt)}).catch(fail)}
  catch(e){fail(e)}});
 var clr=function(){_vtP=null};_vtP.then(clr,clr);
 return _vtP}
function voiceSdk(){
 if(window.SpeechSDK)return Promise.resolve(window.SpeechSDK);
 if(_sdkP)return _sdkP;
 _sdkP=new Promise(function(res,rej){
  var s=document.createElement('script');s.src=SDK_URL;s.integrity=SDK_SRI;s.crossOrigin='anonymous';s.async=true;
  var tm=setTimeout(function(){rej('sdk_timeout')},12000);
  s.onload=function(){clearTimeout(tm);if(window.SpeechSDK)res(window.SpeechSDK);else rej('sdk_missing')};
  s.onerror=function(){clearTimeout(tm);rej('sdk_error')};
  document.head.appendChild(s)});
 _sdkP.catch(function(){_sdkP=null});
 return _sdkP}

/* ---- Azure の発音評価(連続認識。70語は約40秒なので、30秒を超える音声は連続で扱う) ----
   cb: started() / live(文字) / seg({text,pa,words}) / canceled(エラー文) / fail(理由)。返す H.stop(done) で止めて、まだ来る最後の結果も待つ。
   抑揚(prosody)は別料金なので使わない。 */
function voiceAzStart(ref,cb){
 var H={dead:false,rec:null,segs:[]};
 H.abort=function(){H.dead=true;try{if(H.rec)H.rec.close()}catch(e){}H.rec=null};
 H.stop=function(done){
  var fin=false,r=H.rec;function f(){if(fin)return;fin=true;H.abort();if(done)done()}
  if(!r){f();return}
  var tm=setTimeout(f,4000);
  try{r.stopContinuousRecognitionAsync(function(){clearTimeout(tm);f()},function(){clearTimeout(tm);f()})}catch(e){clearTimeout(tm);f()}};
 Promise.all([voiceToken(),voiceSdk()]).then(function(r){
  if(H.dead)return;
  var tk=r[0],S=r[1],rec;
  try{
   var cfg=S.SpeechConfig.fromAuthorizationToken(tk.token,tk.region);cfg.speechRecognitionLanguage='en-US';
   var pa=new S.PronunciationAssessmentConfig(ref,S.PronunciationAssessmentGradingSystem.HundredMark,S.PronunciationAssessmentGranularity.Phoneme,true);
   try{pa.phonemeAlphabet='IPA'}catch(e){}
   rec=new S.SpeechRecognizer(cfg,S.AudioConfig.fromDefaultMicrophoneInput());pa.applyTo(rec)}
  catch(e){cb.fail('init');return}
  H.rec=rec;
  rec.recognizing=function(s,e){if(!H.dead&&e&&e.result)cb.live(String(e.result.text||''))};
  rec.recognized=function(s,e){
   if(H.dead||!e||!e.result)return;var res=e.result;
   if(res.reason!==S.ResultReason.RecognizedSpeech)return;
   var j=null;try{j=JSON.parse(res.properties.getProperty(S.PropertyId.SpeechServiceResponse_JsonResult))}catch(x){}
   var nb=j&&j.NBest&&j.NBest[0];
   var sg={text:String(res.text||''),pa:(nb&&nb.PronunciationAssessment)||null,words:(nb&&nb.Words)||[]};
   H.segs.push(sg);cb.seg(sg)};
  rec.canceled=function(s,e){if(H.dead)return;cb.canceled(e&&e.reason===S.CancellationReason.Error?String(e.errorDetails||'error'):'')};
  rec.startContinuousRecognitionAsync(function(){if(!H.dead)cb.started()},function(err){if(!H.dead)cb.fail(String(err))})
 },function(e){if(!H.dead)cb.fail(String(e))});
 return H}

/* ---- 結果を、紙の単語(宣言文70語)の順にそろえて持つ。Azure の言葉と紙の言葉を、近い順に対応づける ---- */
function vnorm(s){return String(s).toLowerCase().replace(/[^a-z0-9']/g,'')}
function valign(rn,an){
 var n=rn.length,m=an.length,D=[],B=[],i,j;
 for(i=0;i<=n;i++){D.push([]);B.push([]);for(j=0;j<=m;j++){D[i].push(0);B[i].push(0)}}
 for(i=1;i<=n;i++){D[i][0]=i;B[i][0]=1}for(j=1;j<=m;j++){D[0][j]=j;B[0][j]=2}
 for(i=1;i<=n;i++)for(j=1;j<=m;j++){
  var sub=D[i-1][j-1]+(rn[i-1]===an[j-1]?0:1.2),del=D[i-1][j]+1,ins=D[i][j-1]+1;
  if(sub<=del&&sub<=ins){D[i][j]=sub;B[i][j]=0}else if(del<=ins){D[i][j]=del;B[i][j]=1}else{D[i][j]=ins;B[i][j]=2}}
 var map=[];for(i=0;i<n;i++)map.push(-1);i=n;j=m;
 while(i>0||j>0){var b=B[i][j];if(i>0&&j>0&&b===0){map[i-1]=j-1;i--;j--}else if(i>0&&(j===0||b===1)){i--}else{j--}}
 return map}
/* tg=紙の単語, segs=Azure の区切りごとの結果, txt=聞こえた文, res=analyze の結果。
   単語の半分以上が対応づかなければ、Azure の結果は使わない(src='sr'。数字なし) */
function voiceBuildM(tg,segs,txt,res){
 var rn=tg.map(vnorm),aw=[];
 segs.forEach(function(sg){
  (sg.words||[]).forEach(function(w){
   var a=w.PronunciationAssessment||{};
   if(a.ErrorType==='Insertion'||a.ErrorType==='Omission')return;
   aw.push({n:vnorm(w.Word),a:typeof a.AccuracyScore==='number'?a.AccuracyScore:null,e:a.ErrorType||'None',
    p:(w.Phonemes||[]).map(function(p){var q=p.PronunciationAssessment||{};return [String(p.Phoneme||''),Math.round(typeof q.AccuracyScore==='number'?q.AccuracyScore:0)]})})})});
 var map=valign(rn,aw.map(function(x){return x.n})),w=[],matched=0;
 rn.forEach(function(r,i){
  var j=map[i],x=j>=0?aw[j]:null,ok=x&&x.a!=null&&(x.n===r||lev(x.n,r)<=Math.max(1,Math.floor(r.length*.5)));
  if(ok){matched++;w.push([tg[i],Math.round(x.a),x.e,x.p])}else w.push([tg[i],null,'Omission',[]])});
 var cov=tg.length?matched/tg.length:0,ag=voiceAgg(segs),usable=cov>=.5&&!!ag;
 var M={ts:Date.now(),src:usable?'az':'sr',tot:null,acc:null,flu:null,cmp:null,w:null,
  bits:res.words.map(function(x){return x.ok?'1':'0'}).join(''),heard:String(txt||'').slice(0,600)};
 if(usable){M.calc=VCALC;M.tot=ag.tot;M.acc=ag.acc;M.flu=ag.flu;M.cmp=ag.cmp;M.sg=ag.sg;M.w=w}
 return M}
/* 4つの数字(タスク024・016-1): Azure が返した値そのもの。総合=PronScore、正確さ=AccuracyScore、流れ=FluencyScore、言い切り度=CompletenessScore。
   Azure の連続認識は 区切り(セグメント)ごとにしか値を返さない(全体の値は返らない)。区切りが1つなら そのまま。
   複数なら、各区切りの Azure の値を、その区切りで聞き取れた語の数で重みづけして平均する(Azure が返した値のほかに、新しい式は入れない)。
   区切りごとの元の値は M.sg=[[Pron,Acc,Flu,Comp,語数],...] に残す(あとから集計のしかたを変えても、測りなおさずに済む)。 */
function voiceAgg(segs){
 var raw=[],tw=0,S=[0,0,0,0];
 segs.forEach(function(sg){
  var pa=sg&&sg.pa;
  if(!pa||typeof pa.PronScore!=='number'||typeof pa.AccuracyScore!=='number'||typeof pa.FluencyScore!=='number'||typeof pa.CompletenessScore!=='number')return;
  var n=(sg.words||[]).filter(function(w){var e=w.PronunciationAssessment&&w.PronunciationAssessment.ErrorType;return e!=='Insertion'&&e!=='Omission'}).length||1;
  var v=[pa.PronScore,pa.AccuracyScore,pa.FluencyScore,pa.CompletenessScore];
  raw.push([Math.round(v[0]*10)/10,Math.round(v[1]*10)/10,Math.round(v[2]*10)/10,Math.round(v[3]*10)/10,n]);
  for(var k=0;k<4;k++)S[k]+=v[k]*n;tw+=n});
 if(!raw.length)return null;
 return {tot:Math.round(S[0]/tw),acc:Math.round(S[1]/tw),flu:Math.round(S[2]/tw),cmp:Math.round(S[3]/tw),sg:raw}}

/* ---- 「こえを ださない モード」(PREF.silent)では、マイクをぜったいに開かない(2026-12-24 キング)。
   場面ごとの分かれ道とは別の、最後の守り。音声認識は micGate1224、録音と Microsoft の聞き取りは getUserMedia の1か所で断る。
   聞いている最中に切りかえたら、その場で止める(せっていの切りかえ → micStop1224)。 ---- */
var MICREC1224=[],MICSTR1224=[];
function micOff1224(){return typeof PREF!=='undefined'&&!!PREF.silent}
function micGate1224(C){
 if(!C)return C;
 return function(){if(micOff1224())throw new Error('silent mode');var r=new C();MICREC1224.push(r);if(MICREC1224.length>8)MICREC1224.shift();return r}}
function micEnd1224(st){try{st.getTracks().forEach(function(k){k.stop()})}catch(e){}}
function micStop1224(){
 MICREC1224.splice(0).forEach(function(r){try{r.abort()}catch(e){}});
 MICSTR1224.splice(0).forEach(micEnd1224)}
(function(){try{
 var md=navigator.mediaDevices;if(!md||!md.getUserMedia||md.__g1224)return;
 var g=md.getUserMedia.bind(md),no=function(){return new DOMException('silent mode','NotAllowedError')};
 md.getUserMedia=function(c){
  if(!c||!c.audio)return g(c);
  if(micOff1224())return Promise.reject(no());
  return g(c).then(function(st){if(micOff1224()){micEnd1224(st);throw no()}MICSTR1224.push(st);if(MICSTR1224.length>8)MICSTR1224.shift();return st})};
 md.__g1224=1}catch(e){}})();

/* ---- 同意の1枚(ゲーム内の紙。画面いっぱい)。文はキングが全文を確認したもの(2026-12-25 13:25「この文で決まり」=v3)。
   正本: docs/pm/deliverables/consent1225-report-v1.md。ここだけ日本語(013 3-4)。
   o.end=旅の終わり: 2(宣言の声)だけ聞く。ただし「こえを ださない モード」の人には1から聞く。o.host=紙を置く所(なければ場面の下の枠) ---- */
/* ふだんの発音の行き先: Chrome は Google と書く。ほかのブラウザは会社によって違い、端末の中だけで済むこともあるので、名前を決めつけない(2026-12-25 キング) */
function isChrome1225(){var u=navigator.userAgent||'';return /Chrom(e|ium)\//.test(u)&&!/Edg|OPR\/|SamsungBrowser|YaBrowser|Vivaldi|DuckDuckGo|; wv\)/.test(u)}
var CONSENT1224={h:'発音をチェックしてみよう！',lead:'はじめに発音を聞かせてね。旅のおわりに、どれだけ言えるようになったかを並べて見られるよ。',
 age:'13さい以上の人のゲームです。15さい以下の人は、おうちの人と一緒に読んで、いいと言われてから えらんでね。',
 other:'ふだんの発音：文字にするために、お使いのブラウザの会社が処理します。声がその会社へ送られることがあります。',
 v:['声の行き先',['ふだんの発音：文字にするために、Googleへ送ります。','旅のはじめと終わりの宣言：発音を調べるために、Microsoftへ送ります。送るかどうかは下で選べます。Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります。','水晶の録音：このスマホの中だけに置きます。']],
 t:['文字の行き先',['店員やルルの台詞、AIの返事、友だちの手紙、会話で直した英文：声を作るために、Microsoftへ送ります。','カフェ・英語スクール・街角の自由な会話：話したことを文字にして、AI（Cloudflare）へ送ります。会話の相手もAIです。','友だちの手紙：AIが書きます。遊んだ記録の数と、つまずいた英文を2つまで送ります。']],
 syn:'店員やルル、話し相手の声は、合成した声です。',
 s:'「こえを ださない モード」では、マイクの声はどこへも送りません。台詞と手紙の文字は送ります。',
 q1:'遊び方をえらんでね',a1:['声を使って遊ぶ','こえを ださない モード'],q2:'宣言の声を、Microsoftへ送りますか？',a2:['送ってOK','送らない'],
 n2:'送らないときは、ふだんの発音と同じやり方で聞き取ります。',last:'あとから、せっていで変えられます。'};
/* すでに v2 の文に答えた人へ1回だけ出す、変わった所だけの1枚 */
var DIFF1225={h:'声と文字の行き先を、書き足しました',lead:'送る会社は、前と同じです。足りなかった所だけ、お知らせします。',
 li:['宣言の声：「送ってOK」でも、Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります。','自由な会話：カフェだけでなく、英語スクールと街角の会話も、文字にしてAI（Cloudflare）へ送ります。会話の相手もAIです。','会話で直した英文：声を作るために、Microsoftへ送ります。',CONSENT1224.syn,'年齢：13さい以上の人のゲームです。15さい以下の人は、おうちの人と一緒に読んでね。'],
 now:'今の選択：',sil:'こえを ださない モード',on:'声を使って遊ぶ',az:' ／ 宣言の声は、Microsoftへ送る',no:' ／ 宣言の声は、Microsoftへ送らない',a:['このまま つづける','えらびなおす']};
/* 2026-12-26: プライバシーポリシーの入口(同意の1枚のいちばん下)。確認ずみの文は変えない。別のタブで開くので、選ぶ途中の画面は消えない */
function pvLink1226(card){var p=el('p','cslast pvln'),a=el('a','','プライバシーポリシー');a.href=(/\/tour\/[^\/]+\/(index\.html)?$/.test(location.pathname)?'../../':'../')+'privacy/';a.target='_blank';a.rel='noopener';p.appendChild(document.createTextNode('くわしく：'));p.appendChild(a);card.appendChild(p)}
function consentCard(done,o){
 o=o||{};if(!o.host){clearPanel();G.phase='consent'}
 var C=CONSENT1224,used=false,full=!o.end||PREF.silent;
 var sh=el('div','cs1224'),card=el('div','vcons');sh.setAttribute('role','dialog');sh.setAttribute('aria-label',C.h);card.tabIndex=-1;sh.appendChild(card);
 card.appendChild(el('div','vh',C.h));card.appendChild(el('p','',C.lead));card.appendChild(el('p','',C.age));
 [C.v,C.t].forEach(function(g){card.appendChild(el('div','csh','【'+g[0]+'】'));var u=el('ul','');g[1].forEach(function(x,i){u.appendChild(el('li','',g===C.v&&i===0&&!isChrome1225()?C.other:x))});card.appendChild(u)});
 card.appendChild(el('p','',C.syn));card.appendChild(el('p','',C.s));
 function ask(n,q,a,fn){
  var box=el('div','csq');box.appendChild(el('div','csh',(full?n+'. ':'')+q));
  var row=el('div','csr'),bs=a.map(function(t,i){var b=el('button','btn sub',t);b.type='button';b.setAttribute('aria-pressed','false');
   b.addEventListener('click',function(){if(used)return;bs.forEach(function(x,j){x.classList.toggle('on',j===i);x.setAttribute('aria-pressed',j===i?'true':'false')});fn(i)});row.appendChild(b);return b});
  box.appendChild(row);card.insertBefore(box,last);return box}
 function fin(silent,az){
  if(used)return;used=true;
  if(silent!==null&&!!PREF.silent!==silent){PREF.silent=silent?1:0;prefSave();prefApply();if(silent)micStop1224()}
  voiceSetConsent(az);if(o.host)sh.remove();done()}
 var last=el('p','cslast',C.last),b2=null;card.appendChild(last);pvLink1226(card);
 function two(sil){
  if(b2)return;b2=ask(2,C.q2,C.a2,function(i){fin(sil,i===0)});b2.appendChild(el('p','csn',C.n2));
  if(full)try{b2.scrollIntoView({block:'end'});b2.querySelector('button').focus({preventScroll:true})}catch(e){}}
 if(full)ask(1,C.q1,C.a1,function(i){if(i===1)fin(true,false);else two(false)});   /* こえを ださない: マイクを使わないので2は聞かない(送らないで残す) */
 else two(null);
 (o.host||panel).appendChild(sh);try{card.focus({preventScroll:true})}catch(e){}}
/* すでに答えた人へ: ページを開いたとき、旅の続き(朝の1枚など)より先に1回だけ。旅の記録にはさわらない */
function voiceNotice1224(go){
 if(window.__CHK||!voiceRelayOn()||!voiceOldAnswer()){go();return}
 if(vLoad().consent.ver===3)voiceDiff1225(go);else consentCard(go,{host:document.body})}
/* 変わった所だけの1枚。「このまま」=前の答えをそのまま新しい版で残す。「えらびなおす」=全文の1枚へ(答えるまでは何も書きかえない) */
function voiceDiff1225(go){
 var D=DIFF1225,az=vLoad().consent.az,used=false,sh=el('div','cs1224'),card=el('div','vcons');sh.setAttribute('role','dialog');sh.setAttribute('aria-label',D.h);card.tabIndex=-1;sh.appendChild(card);
 card.appendChild(el('div','vh',D.h));card.appendChild(el('p','',D.lead));
 var u=el('ul','');D.li.forEach(function(x){u.appendChild(el('li','',x))});card.appendChild(u);
 var q=el('div','csq'),r=el('div','csr');q.appendChild(el('div','csh',D.now+(PREF.silent?D.sil:D.on+(az?D.az:D.no))));
 D.a.forEach(function(t,i){var b=el('button','btn sub',t);b.type='button';b.addEventListener('click',function(){
  if(used)return;used=true;sh.remove();if(i===0){voiceSetConsent(az);go()}else consentCard(go,{host:document.body})});r.appendChild(b)});
 q.appendChild(r);card.appendChild(q);card.appendChild(el('p','cslast',CONSENT1224.last));pvLink1226(card);
 document.body.appendChild(sh);try{card.focus({preventScroll:true})}catch(e){}}
try{(function(){var en=TRIP.enter;TRIP.enter=function(cb,page){voiceNotice1224(function(){en.call(TRIP,cb,page)})}})()}catch(e){}

/* ---- はじめて自由な会話をする前の一言(AIの相手だと知らせる)。「はなす」を選んだら、次からは出さない ---- */
function aiNoteDue1224(){return voiceRelayOn()&&!vLoad().ai}
function aiNote1224(yes,no){
 clearPanel();var used=false,card=el('div','vcons');card.appendChild(el('p','','ここから先の相手はAIです。話したことは文字にしてAIへ送り、返事と、直した英文の声はMicrosoftのサービスが作ります。名前や住所は話さないでね。'));panel.appendChild(card);
 var row=el('div','row cuerow');
 [['はなす',function(){var v=vLoad();v.ai=Date.now();vSave(v);yes()}],['やめておく',no]].forEach(function(x){var b=el('button','btn sub',x[0]);b.type='button';b.addEventListener('click',function(){if(used)return;used=true;clearPanel();x[1]()});row.appendChild(b)});
 panel.appendChild(row)}

/* ---- せってい: 「こえの おくりさき」(切り替え・記録を消す) ---- */
function voiceSetSection(b){
 var s=sSec('こえの おくりさき');
 if(voiceRelayOn()){
  var r=el('div','stg'),tx=el('div','tx');tx.appendChild(el('div','tt','声をMicrosoftに送る'));
  tx.appendChild(el('div','dd','旅のはじめと終わりの宣言だけ、発音を調べるために送ります。オフのときと、Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります'));
  var tg=el('button','tgl');tg.type='button';tg.setAttribute('aria-label','声をMicrosoftに送る');tg.setAttribute('aria-pressed',voiceConsent()===true?'true':'false');
  tg.addEventListener('click',function(){var nv=voiceConsent()!==true;voiceSetConsent(nv);tg.setAttribute('aria-pressed',nv?'true':'false')});
  r.appendChild(tx);r.appendChild(tg);s.appendChild(r)}
 var cl=el('button','btn sub','声の記録を消す'),armed=false;cl.type='button';
 cl.addEventListener('click',function(){
  if(!armed){armed=true;cl.textContent='ほんとうに消す？ もういちど押す';setTimeout(function(){if(armed){armed=false;cl.textContent='声の記録を消す'}},4000);return}
  voiceClear();armed=false;cl.textContent='消しました'});
 s.appendChild(cl);s.appendChild(el('div','dd2','はじめと終わりを比べる記録だけ消します。ほかの発音の記録はそのままです'));
 b.appendChild(s)}

/* ---- Azure で読む長いカンペ(宣言)。見た目と進み方は setupDiag(ブラウザの音声認識)と同じ。使えないときは、そちらにかえる ---- */
function setupDiagAz(act,stat,toks,spans,T,card){
 MICFAB.bind(act);
 var sid=G.sid,tg=toks.map(function(k){return k.txt}),ref=tg.join(' '),heardEl=el('div','heard',''),IDLE='もういちど',
  H=null,listening=false,starting=false,fin=false,segs=[],lastInt='',lastAt=0,silent=0,t0=Date.now(),tick=0;
 card.appendChild(heardEl);
 function alive(){return G.sid===sid&&G.view==='scene'&&!fin}
 function setIdle(){listening=false;act.classList.remove('down');act.textContent=IDLE}
 function segTxt(){return segs.map(function(s){return s.text}).join(' ')}
 function heardTxt(){return segTxt()+(lastInt?' '+lastInt:'')}
 function hl(){var r=analyze(tg,heardTxt()),last=-1;r.words.forEach(function(w,i){if(w.ok&&w.h!=null)last=i});spans.forEach(function(s,i){s.classList.toggle('on',i===last)})}
 function enough(){var r=analyze(tg,segTxt()),n=r.words.length;return r.ratio>=.97||(r.okN>=n*.5&&r.words.slice(-3).every(function(w){return w.ok}))}
 function kill(){clearInterval(tick);if(H){var h0=H;H=null;h0.abort()}Snd.duck(0)}
 function toSR(why){   /* Azure をやめて、ブラウザの音声認識で続ける(通信できない・SDKが読めない・認証が通らない) */
  if(fin)return;fin=true;kill();listening=false;starting=false;G.azFail=String(why||1).slice(0,40);
  var a2=act.cloneNode(false);a2.className='btn';a2.textContent=IDLE;if(act.parentNode)act.parentNode.replaceChild(a2,act);
  if(heardEl.parentNode)heardEl.parentNode.removeChild(heardEl);
  if(SR){setupDiag(a2,stat,toks,spans,T,card);if(G.kick)later(300,G.kick);return}
  if(G.onBlocked){var ob=G.onBlocked;G.onBlocked=null;ob('azure');return}
  setupChips(a2,stat,toks,spans,T)}   /* タスク148: 録れないときは単語タップ(長押しは撤去) */
 function finish(why){
  if(fin)return;fin=true;listening=false;act.disabled=true;clearInterval(tick);var h0=H;H=null;
  function go(){
   Snd.duck(0);
   var txt=segTxt().trim(),res=analyze(tg,txt),M=voiceBuildM(tg,segs,txt,res);
   if(typeof DREC!=='undefined')DREC.declEnd(T,txt);   /* タスク116: この文の声を端末の中だけに残す(Azure には従来どおり別に送る。ここで録った声は送らない) */
   plogAdd({ts:M.ts,v:G.scene?G.scene.vid:'',tg:tg.join(' '),hd:txt.slice(0,600),cf:0,ok:res.okN,n:res.n,
    miss:res.words.filter(function(w){return !w.ok&&!w.nm}).slice(0,40).map(function(w){return {t:missKey(w.t),h:w.h,k:w.k}}),
    diag:T.diag,why:why,seg:segs.length,bits:M.bits,alts:[],src:M.src,az:M.src==='az'?[M.tot,M.acc,M.flu,M.cmp]:undefined});   /* src: 'az'=Azure／'sr'=ブラウザの音声認識。az=[総合,正確さ,流れ,言い切り度](Azure の値) */
   if(T.diag==='decl'||T.diag==='decl_end')voiceSetMPart(T.diag,M,T);   /* 始め・終わりの宣言だけ、比べるための記録(kanpe-voice-v1)に入れる。窓口の読み返し(readback)は plog だけ */
   card.classList.add('shown');heardEl.className='heard fin';heardEl.textContent=txt||'…';
   later(Math.min(6500,2600+txt.length*16),diagDone)}
  if(h0)h0.stop(go);else go()}
 function start(){
  if(fin||listening||starting)return;stopSay();starting=true;if(typeof DREC!=='undefined')DREC.declBegin(T);heardEl.className='heard live';heardEl.textContent='…';stat.className='stat';stat.textContent='';
  Snd.duck(1);lastAt=Date.now();
  H=voiceAzStart(ref,{
   started:function(){starting=false;if(!alive())return;listening=true;lastAt=Date.now();act.classList.add('down');act.textContent='きいてます…'},
   live:function(tx){if(!alive())return;lastInt=tx;lastAt=Date.now();heardEl.textContent=heardTxt();hl()},
   seg:function(sg){if(!alive())return;segs.push(sg);lastInt='';lastAt=Date.now();silent=0;heardEl.textContent=heardTxt();hl();if(enough())finish('enough')},
   canceled:function(){if(!alive())return;if(segs.length)finish('cancel');else toSR('canceled')},
   fail:function(e){starting=false;if(!alive())return;toSR(e)}});
  clearInterval(tick);
  tick=setInterval(function(){
   if(!alive()||!listening)return;var now=Date.now();
   if(now-t0>110000||(segs.length&&now-lastAt>9000)){finish(segs.length?'silence':'none');return}
   if(!segs.length&&now-lastAt>15000){silent++;kill();setIdle();starting=false;if(silent>=2){finish('none');return}later(300,function(){if(alive())start()})}},500)}
 G.kick=function(){if(G.phase==='cue'&&alive()&&!listening&&!starting&&act.isConnected)start()};
 G.mute=function(){if(typeof DREC!=='undefined')DREC.mute();kill();listening=false;starting=false;segs=[];lastInt='';silent=0;t0=Date.now();if(act.isConnected)setIdle();heardEl.textContent=''};
 act.addEventListener('click',function(){
  if(fin)return;
  if(listening||starting){
   if(segs.length||lastInt){if(!segs.length)segs.push({text:String(lastInt).trim(),pa:null,words:[]});lastInt='';finish('manual')}
   else{kill();starting=false;setIdle()}
   return}
  start()});
 act.addEventListener('contextmenu',function(e){e.preventDefault()});
 stat.className='stat';stat.textContent=''}
