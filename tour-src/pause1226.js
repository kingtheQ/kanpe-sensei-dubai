/* ---- 一息ついても切れない聞き取り(2026-12-26・キング実機「最初のセンテンスを言って、ちょっとでも間が空くとエラーになる」) ----
   setupAction の中(start の直前)に差しこむ。変えるのは「いつ判定するか」だけ。合格ライン(7割)・聞き返し・失敗の流れ(finish)はそのまま使う。
   ・4語以上の文、または途中に文の切れ目(. ! ?)がある文: 聞こえた分をためて、次のどれかで1回だけ finish を呼ぶ。
     (1) 合格ライン(7割)に届き、最後の語まで聞こえた → 待たずにすぐ(途中経過の結果でも)  (2) 言いかけで静か: 約1.2秒(文の切れ目ちょうどで止まったときは、息継ぎとして今までどおり2.5秒)  (3) マイクをタップ
     2026-12-27 キング実機「読み終わったあと1〜2秒待たないと次に進まない」で、待ち時間を直した。
   ・認識が途中で切れても(端末が一息で切る)、ためた分は捨てずに聞き直しを自動で始める。環境音・マイクの絵は、その間も動かさない。
   ・3語までの短い一文と、合宿の場面(camp78)は、これまでの start のまま(最初の結果ですぐ判定)。
   ・continuous=true にする理由: Android の Chrome は continuous=false だと1回の発話で聞き取りを終える。つなぎ直しの間の声は拾えないので、なるべく切れない形にする(freetalk.js と同じ)。
     出典: chromium の SpeechRecognitionImpl.java(onResults・EXTRA_SEGMENTED_SESSION のところ)。2026-12-26 確認
   ・待ち時間は PZT の1か所。window.__GAP213OLD(213より前の間合いで回す古いテスト)では、待たずに最初の結果で判定する */
 var PZOK=.7,PZT={tail:400,sil:1200,breath:2500,tap:700,re:80,more:3000,none:15000,cap:40000,reMax:8},PZOLD=!!window.__GAP213OLD,pz=null;
 function pzLong(){
  if(G.scene&&G.scene.d&&G.scene.d.camp78)return false;
  var n=tgToks.filter(function(t){return expandTok(t).length>0}).length;
  return n>3||(n>1&&tgToks.slice(0,-1).some(function(t){return /[.!?…]["')\]”’]*$/.test(t)}))}
 function pzOff(){if(pz){clearTimeout(pz.tm);clearInterval(pz.gd)}pz=null}
 function pzT(me,ms,f){return setTimeout(function(){if(pz===me&&alive())f()},ms)}   /* この番の聞き取りが続いているときだけ動く */
 function pzText(){return pz?(pz.base+' '+pz.ses).replace(/\s+/g,' ').trim():''}
 /* 古い Android の Chrome は、continuous のとき途中経過を「確定」として、ここまで全部の形で重ねて返す。b が a の続き(言い直し)なら true */
 function pzCum(a,b){
  var x=a.toLowerCase().replace(/[^a-z0-9 ]/g,''),y=b.toLowerCase().replace(/[^a-z0-9 ]/g,''),p=x.split(/\s+/),q=y.split(/\s+/);
  if(y.indexOf(x)===0)return true;
  return p.length>1&&q.length>=p.length&&p[0]===q[0]&&alignWords(p,q).t.filter(function(r){return r.ok}).length>=p.length*.6}
 function pzJoin(rs,soft){   /* soft=途中経過(確定でない結果)を返す端末。その端末の「確定」は重ならないので、そのままつなぐ */
  var out=[],i,t,l;
  for(i=0;i<rs.length;i++){
   t=String(rs[i]&&rs[i][0]&&rs[i][0].transcript||'').replace(/\s+/g,' ').trim();if(!t)continue;
   l=out.length-1;
   if(soft||l<0){out.push(t);continue}
   if(pzCum(out[l],t)){   /* 続き(言い直し)か、同じ言い出しの次の文(I have a bag. / I have a ticket.)か: 並べたほうが合う語が増えるなら次の文 */
    var h=out.slice(0,l).join(' ');if(t.toLowerCase().indexOf(out[l].toLowerCase())!==0&&analyze(tgToks,h+' '+out[l]+' '+t).okN>analyze(tgToks,h+' '+t).okN)out.push(t);else out[l]=t}
   else if(!pzCum(t,out[l]))out.push(t)}
  return out.join(' ')}
 var PZUM=/^(?:u+m*|u+h+|e+r+m?|a+h+|h+m+|m+)[^a-z0-9]*$/i;
 /* どこまで言えたか: done=合格ラインに届き、最後の語まで聞こえた / tail=合格ラインに届き、最後の語は違って聞こえたが残りの語数ぶんは話した / ''=まだ途中(合格ラインに届かないときも) */
 function pzReach(txt){
  var r=analyze(tgToks,txt),i,last=-1,tl=0,hl=0,e,end,fin='done';
  /* 2026-12-28: 文の最後の名前(…, Khalid!)は、言えなくても待たない。いま言っている途中かもしれないので、すぐではなく tail の間だけ聞く */
  for(end=r.words.length-1;end>=0&&(r.words[end].nm||!expandTok(r.words[end].t).length);end--)if(r.words[end].nm)fin='tail';
  if(r.ratio&&r.okN===r.n)return fin;
  if(r.ratio<PZOK)return '';
  for(i=end;i>=0;i--){e=expandTok(r.words[i].t).length;if(!e||r.words[i].nm)continue;if(last<0)last=i;if(r.words[i].ok)break;tl+=e}
  /* 最後の語と同じ語が前にもあるとき(…, please. …, please.)は、前の語が後ろに当てられただけかもしれないので、最後の語を外しても合う数が同じなら「まだ」 */
  if(!tl)return analyze(tgToks.slice(0,last),txt).okN<r.okN?fin:'';
  for(i=r.heardRaw.length-1;i>=0&&r.hflags[i]==='bad';i--)if(!PZUM.test(r.heardRaw[i]))hl+=expandTok(r.heardRaw[i]).length;
  return hl>=tl?'tail':''}
 /* 言いかけで静かになったときに待つ時間: ちょうど文の切れ目(. ! ?)で止まっていれば息継ぎかもしれないので長め、文の途中なら短く */
 function pzWait(txt){
  var r=analyze(tgToks,txt),n=0,h=0,i;
  r.heardRaw.forEach(function(w){h+=expandTok(w).length});
  if(PZUM.test(r.heardRaw[r.heardRaw.length-1]||''))return PZT.breath;   /* 「um」で止まっているのは、次の語を考えている間 */
  for(i=0;i<tgToks.length-1;i++){
   n+=expandTok(tgToks[i]).length;
   if(/[.!?…]["')\]”’]*$/.test(tgToks[i])&&h===n)return PZT.breath}
  for(i=r.words.length-1;i>=0;i--)if(r.words[i].ok&&expandTok(r.words[i].t).length){
   return i<r.words.length-1&&/[.!?…]["')\]”’]*$/.test(tgToks[i])&&r.hflags[r.hflags.length-1]!=='bad'?PZT.breath:PZT.sil}
  return PZT.sil}
 function pzSaid(txt){var h=0,n=0;analyze(tgToks,txt).heardRaw.forEach(function(w){h+=expandTok(w).length});tgToks.forEach(function(t){n+=expandTok(t).length});return h>=n}
 function pzJudge(){   /* ここで初めて判定する(finish は1つの番の聞き取りで1回だけ) */
  var me=pz,txt=pzText(),r0=rec;if(!me)return;
  pzOff();rec=null;if(r0){try{r0.abort()}catch(e){}}Snd.duck(0);setIdle();
  if(alive())finish(txt,me.cf)}
 function pzSeen(me,fin,raw){   /* 新しく聞こえた分があったら見せて、待ち時間を数え直す */
  var txt=pzText();if(!txt)return;
  heardEl.textContent=txt;
  if(fin&&(PZOLD||me.tap)){pzJudge();return}
  if(PZOLD||(txt===me.last&&raw===me.raw))return;   /* 新しい言葉が届いていない(同じ文の確定だけ)なら、静かな時間を数えつづける */
  me.last=txt;me.raw=raw;me.re=0;
  var k=pzReach(txt),w;
  if(k==='done'){pzJudge();return}   /* 言えたことが分かったら、沈黙を待たない */
  w=k?PZT.tail:pzWait(txt);
  if(!k&&!pzSaid(txt))me.dl=0;else{   /* 文の長さぶん話したあとに雑音や同じ文が届きつづけても、待ち時間をのばしつづけない(最初から3秒まで) */
   var lim=Date.now()+PZT.more;me.dl=me.dl?Math.min(me.dl,lim):lim;w=Math.max(0,Math.min(w,me.dl-Date.now()))}
  pzArm(me,w)}
 function pzArm(me,ms){if(me.tm)clearTimeout(me.tm);me.tm=pzT(me,ms,pzJudge)}
 function pzStart(){
  pzOff();var me=pz={base:'',ses:'',last:'',raw:'',dl:0,tm:0,re:0,tap:0,cf:0,n:0};
  listening=true;got=false;lastInt='';errCode='';
  if(typeof DREC!=='undefined')DREC.echoArm();
  Snd.duck(1);micPrep(act);
  pzT(me,typeof gap213==='function'?gap213('live',1500):1500,function(){if(act.classList.contains('prep'))micLive(act)});
  pzT(me,PZT.none,function(){if(!pzText()&&rec){try{rec.stop()}catch(e){}}});   /* 何も聞こえないまま15秒: これまでと同じ */
  pzT(me,PZT.cap,function(){if(pzText())pzJudge()});
  me.gd=setInterval(function(){if(pz===me&&!alive()){var r0=rec;pzOff();rec=null;if(r0){try{r0.abort()}catch(e){}}Snd.duck(0)}},300);   /* 場面を離れたら、マイクをすぐ閉じる(continuous は自分では終わらない) */
  pzOpen(me)}
 function pzOpen(me){
  var r,err='',soft=false,first=!me.n++;
  try{r=new SR()}catch(e){if(pzText()){pzJudge();return}pzOff();Snd.duck(0);blocked('マイクが使えません');return}
  rec=r;r.lang='en-US';r.interimResults=true;r.maxAlternatives=3;r.continuous=true;
  r.onaudiostart=function(){if(pz===me&&rec===r)micLive(act)};
  r.onspeechstart=function(){if(pz===me&&rec===r&&me.tm&&!first&&pzReach(pzText())==='')pzArm(me,pzWait(pzText()))};   /* 聞き直しのあとに声がした: 文字になるまで待つ */
  r.onresult=function(ev){
   if(rec!==r||pz!==me)return;if(!alive()){try{r.abort()}catch(e){}return}
   var rs=ev.results,l=rs[rs.length-1],i;for(i=0;i<rs.length;i++)if(!rs[i].isFinal)soft=true;
   if(l&&l.isFinal&&l[0])me.cf=l[0].confidence||0;
   me.ses=pzJoin(rs,soft);pzSeen(me,!!(l&&l.isFinal),l&&l[0]?String(l[0].transcript).trim():'')};
  r.onerror=function(ev){err=(ev&&ev.error)||'error'};
  r.onend=function(){
   if(rec!==r||pz!==me)return;rec=null;
   if(!alive()){pzOff();Snd.duck(0);return}
   var t=pzText();
   if(err==='not-allowed'||err==='service-not-allowed'){pzOff();Snd.duck(0);blocked('マイクが許可されていません');return}
   if(err==='audio-capture'&&!t){pzOff();Snd.duck(0);blocked('マイクが見つかりません');return}   /* つなぎ直しの直後の audio-capture は「認識がまだ片づいていない」こともある(Android)ので、言いかけがあるときは聞き直しへ */
   if(err==='network'){pzOff();Snd.duck(0);setIdle();stat.className='stat ng';stat.textContent='ネットワークエラー';return}
   if(!t){pzOff();Snd.duck(0);setIdle();noResult();return}
   if(PZOLD||me.tap||pzReach(t)==='done'){pzJudge();return}
   me.base=t;me.ses='';   /* 言いかけは捨てない。静かな時間は、つなぎ直しの間も数えつづける */
   if(++me.re>PZT.reMax)return;
   pzT(me,PZT.re,function(){if(!rec)pzOpen(me)})};
  try{r.start()}catch(e){rec=null;if(pzText())return;pzOff();Snd.duck(0);blocked('マイクが使えません')}}
 function pzTap(){   /* 聞いている間のタップ=言い終わり。最後の語の結果が届くまで少しだけ(最大0.7秒)待って判定する。何も聞こえていなければ、これまでと同じ(聞き取れなかった) */
  var me=pz;if(!me)return G.phase==='pass';   /* すぐ進むようになったので、言い終わりのつもりのタップが合格のあとに届いても、聞き直しを始めない */
  
  if(me.tap)return true;me.tap=1;
  if(pzText()&&(!rec||pzReach(pzText())==='done')){pzJudge();return true}
  if(rec){try{rec.stop()}catch(e){}}
  pzT(me,PZT.tap,function(){if(pzText())pzJudge()});return true}
