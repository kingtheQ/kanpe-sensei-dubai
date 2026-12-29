/* ===== ホテルの部屋でルルと自己紹介を作る → キングのノート → 次の国で使う(キング 2026-12-29。試作2: まだどの場面からも呼んでいない) =====
   流れ: ①話す  ルルは先生ではなく相談役。プレイヤーが日本語で自由に話す(1つずつ聞かない・選ばせない)。話せないモード・マイクが使えない時は、文字で入れる
         ②英語にする  英語にする役(SELFI.tr)に頼み、返ってきた短い英文を1枚の紙で見せる。足す・話しなおすも、声で選ぶ
         ③声に出す  1文ずつ本編のカンペと同じ画面で言う
         ④ノート  書いておくかを声で選ぶ。選んだ時だけ、このスマホの中(kanpe-note-v1)に残る。アイテム=ルルのポケット、学んだもの=キングのリュック
         ⑤次の国  相手が、ノートの文に合う質問をする。習った文をそのまま言う(ノートが空なら、短い英文を2つから声で選んで最後まで行ける)
   使い方: SELFI.room(cb) / SELFI.meet(cb) / SELFI.look()。場面を離れたら(✕・地図)、話した言葉も作った文も残さない。
   英語にする役: SELFI.tr=function(日本語, 返す(結果))。結果={l:[{e:英文,j:もとの日本語}], left:[]} / {err:…}。本編では null のまま(AIはまだつないでいない)。
         試作とテストでは、作り物(selfintro1229_mock.js)を入れる。返ってきた文は信用しない: 英字と決まった記号だけ・長さ・行数・アドレスや長い数字を、ここでもう一度確かめる(line)
   名前: 日本語の中の名前は、頼む前にスマホの中で NAME に置きかえる(hide)。英文が返ってから元に戻す。読み方が分からない時だけ、ひらがなで入れてもらう
   発音: 判定は今の analyze(ブラウザの聞き取りと1語ずつ比べる)のまま。変えるのは「伝わらなかった時」だけ:
         ・文を丸ごと言い直させない。伝わらなかった語(a・the などを除く。多くて2つ)だけを、相手が拾って聞き直す。その1語だけ言えばよい
         ・同じ語が2回伝わらなければ、ルルが代わりに言って次へ(本編の決まりと同じ)。文法は直さない
         ・人の名前・町の名前は判定に入れない(本編の nmFlags に、その文の名前だけ足す)
   決まり: ルルの日本語は短い一言だけで、声は出さない(2026-12-16 キング「ルルは日本語を話さない」)。声に出す所からは英語。
           同じ文を2回出さない(ルルが代わりに言う時は、下のカードを片づける)。外へ通信しない。発音の記録には、文を残さず、言えなかった語だけを残す。
   表は selfintro1229_data.py。恒常テスト tests/test_selfintro1229.py */
var SELFI=(function(){
 var D=/*SELFI*/null,KEY='kanpe-note-v1',self={},R=null,W=null,MAXL=6,KS=['name','from','live','hobby','job','pet','trip','more','lang','last'];self.tr=null;self.sil=4000;self.wait=15000;
 function $(i){return document.getElementById(i)}
 function plain(t){return String(t).replace(/\*/g,'')}
 function topic(k){return D.topics.filter(function(t){return t.k===k})[0]}
 function on(){return !!(R&&G.scene===R.S&&G.view==='scene'&&G.scene.d.self)}
 self.on=on;self.D=function(){return D};

 /* ---------- ノート(スマホの中だけ) ---------- */
 /* 英文を1つ確かめる: 使えるのは、英字・数字・決まった記号だけの、短い1文。だめなら '' */
 function line(e){e=String(e==null?'':e).replace(/[‘’`]/g,"'").replace(/[*_"“”]/g,'').replace(/\s+/g,' ').trim();
  if(!/^[A-Za-z0-9 ,.!?'-]+$/.test(e)||e.length>90||e.split(' ').length>14||!/[A-Za-z]{2}|\bI\b/.test(e)||/www|http|\.[a-z]|\d{4}/i.test(e))return '';
  return e.charAt(0).toUpperCase()+e.slice(1)+(/[.!?]$/.test(e)?'':'.')}
 self.line=line;
 /* 英文から話題を決める(表の文と同じなら、その話題)。頼んだ相手の言う話題は使わない */
 var TB=null;function table(e){if(!TB){TB={};D.topics.forEach(function(t){t.opts.forEach(function(o){TB[plain(o.e)]={k:t.k,r:o.r}})})}return TB[e]}
 function kind(e){var t=e.replace(/^(Hello|Hi|Hey)[,!.]? /,'');
  if(/^(I'm|I am|My name is|My name's|Call me|Please call me) [A-Z][a-z]+[.!]$/.test(t)&&!/ (Japanese|English|American|Buddhist|Christian)[.!]$/.test(t))return 'name';
  if(/\benglish\b|\bslowly\b/i.test(t))return 'lang';
  if(/nice to meet|glad to meet|be friends|be my friend|talk again|thank you|thanks|see you/i.test(t))return 'last';
  if(/^(I'm|I am|I come|We're|I was born) .*\bfrom\b|^I was born in|^My hometown/i.test(t))return 'from';
  if(table(e))return table(e).k;
  if(/\b(dogs?|cats?|pets?|pupp(y|ies)|kittens?|birds?|rabbits?|hamsters?|animals?)\b/i.test(t))return 'pet';
  if(/^I (live|moved)\b|^My (city|town|house)\b/i.test(t))return /with my|alone/i.test(t)&&!/\bin\b/.test(t)?'more':'live';
  if(/\b(work(?!ing out)|job|company|office|shop|business|teacher|nurse|student|engineer|driver|farmer|cook|designer|hairdresser|retired|for work)\b/i.test(t)&&!/\b(love|like|enjoy)\b/i.test(t))return 'job';
  if(/\btravel|\btrips?\b|abroad|overseas|around the world|want to go|want to visit|I've been/i.test(t))return 'trip';
  if(/^I want to (make|meet|find) .*(friends|people)/i.test(t))return 'trip';if(/^I want to/i.test(t))return 'more';
  if(/^I (make|share)\b|\b(love|like|enjoy|hobby|hobbies|favorite|good at|every (day|morning|night)|on weekends|on my days off|play|go to)\b/i.test(t))return 'hobby';
  return 'more'}
 self.kind=kind;
 /* 英文の中の名前(文の途中の大文字の語)。発音の判定に入れない */
 function names(e){var a=e.split(' '),o=[];a.forEach(function(w,i){var t=nmW(w);if(i&&!/[.!?]$/.test(a[i-1])&&/^[A-Z][a-z]/.test(t)&&!/^(I|I'm|I've|I'd|I'll|English|Japan|Japanese|January|February|March|April|May|June|July|August|September|October|November|December|TV)$/.test(t))o.push(t)});return o}
 /* 強く言う語の印: 意味のある語だけ。1つも無ければ、最後の語 */
 var SMALL=/^(a|an|the|to|of|in|on|at|for|and|or|but|so|is|am|are|was|were|be|i|i'm|i've|i'd|me|my|you|your|it|its|it's|we|our|us|he|she|they|this|that|have|has|had|do|with|from|by|as|if|very|really|too|some|any|there|as|near|not|s)$/i;
 function mark(e){var a=e.split(' '),n=0,o=a.map(function(w){var m=w.match(/^([^A-Za-z0-9]*)(.*?)([^A-Za-z0-9]*)$/);if(!m[2]||SMALL.test(m[2]))return w;n++;return m[1]+'*'+m[2]+'*'+m[3]});return n?o.join(' '):e.replace(/([A-Za-z0-9']+)([^A-Za-z0-9']*)$/,'*$1*$2')}
 self.mark=mark;
 function mk(e,j){return {k:kind(e),e:e,j:String(j||'').slice(0,60)}}
 /* 残す形: {v:1,at,l:[{k:話題,e:英文}]}。読む時も、上と同じ確かめを通った文だけを使う(壊れた記録・よその文字は捨てる) */
 function known(x){var e=x&&typeof x.e==='string'?line(x.e):'';return e?mk(e):null}
 self.note=function(){try{var o=JSON.parse(localStorage.getItem(KEY)||'null');var l=o&&Array.isArray(o.l)?o.l.map(known).filter(Boolean).slice(0,MAXL):[];return l.length?l:null}catch(e){return null}};
 self.put=function(L){try{localStorage.setItem(KEY,JSON.stringify({v:1,at:Date.now(),l:L.map(function(x){return {k:x.k,e:x.e}})}));return !!self.note()}catch(e){return false}};
 self.clear=function(){try{localStorage.removeItem(KEY)}catch(e){}};

 /* ---------- 場面 ---------- */
 function scene(o,cb){
  G.sid++;clearTimers();stopSay();try{Snd.go(G.snd=o.snd)}catch(e){}resetOUT();W=null;G.clar=null;G.ack=null;
  var d={id:o.id,bg:o.bg,who:o.who,sp:o.sp,hero:'blue',lulu:'plain',nogold:1,ev:1,story:1,self:o.id,selfArt:o.art,lines:[],inter:[],intro:''},pl={id:o.id,name:'',v:[]};
  G.scene={id:pl.id,vid:o.id,pl:pl,d:d,turns:[],words:[],pitch:o.sp?(SP[o.sp]?SP[o.sp].pitch:1):1.35,from:null,anim:null,lastSp:null,tables:null};
  speaker=null;applyCtx({bg:o.bg,who:o.who,sp:o.sp||null,hero:'blue',lulu:'plain',gold:0});cam=0;spX=360;spSay=false;luTalk=false;
  G.view='scene';G.ti=0;G.tries=0;$('mapView').hidden=true;$('sceneView').hidden=false;try{$('boothView').hidden=true}catch(e){}
  clearPanel();setMsgInstant('','');$('tapHint').textContent='';G.phase='inter';
  R={S:G.scene,o:o,sid:G.sid,cb:cb,pick:null,tap:null,L:[]};return R}
 var aid=artIdFor;artIdFor=function(S){var a=S&&S.d&&S.d.selfArt;if(!a)return aid(S);if(ART[a])return a;return typeof frArt==='function'?frArt(a):null};

 /* ルルの日本語の一言: 文字だけ。読む時間を待って次へ。黒い窓を押すと、すぐ次へ */
 function ja(t,cb){var r=R,d=0;G.phase='inter';who.textContent='Lulu';luTalk=true;
  setMsg(t,'Lulu');msgText.setAttribute('lang','ja');
  function end(){if(d||R!==r||!on())return;d=1;r.tap=null;$('tapHint').textContent='';clearInterval(G.typeTimer);msgText.textContent=t;luTalk=false;cb()}
  r.tap=end;$('tapHint').textContent='▼';later(700+t.length*95,end)}

 /* ---------- ▶で選ぶ(声)。o={lang,rows:[{t,v}],hear(聞こえた文の候補)->値かundefined,cb(値,聞こえた文),q:聞いている一言} ---------- */
 function choose(o){
  var r=R,P=r.pick={o:o,pg:0,finger:!SR||!!PREF.silent,bad:0,quiet:0,rec:null,done:0},mic=null;G.phase='inter';
  function live(){return R===r&&on()&&r.pick===P&&!P.done}
  function rows(){   /* 画面に入る数だけ出す。入らない分は「ほかの答え」でめくる(声なら、出ていない答えも選べる) */
   var a=panel.clientHeight-(P.finger?12:72),per=Math.max(3,Math.floor((a-26)/(P.finger?50:42)));if(o.top||o.rows.length<=per)return {l:o.rows,more:0};
   per--;var n=Math.ceil(o.rows.length/per),k=P.pg%n;return {l:o.rows.slice(k*per,k*per+per),more:1}}
  function draw(){
   clearPanel();if(o.top)panel.appendChild(o.top);var x=rows(),b=el('div','dqbox si29'+(P.finger?'':' v')),bs=[];
   x.l.forEach(function(w){add(w.t,function(){finish(w.v,'')},w.v)});if(x.more)add(D.row.more,function(){page()},'more');
   function add(t,f,v){var e=el('button','dq');e.type='button';e.appendChild(el('span','cur','▶'));var s=el('span','',t);if(o.lang==='ja-JP')s.setAttribute('lang','ja');e.appendChild(s);e.__v=v;
    e.addEventListener('click',function(){if(!live())return;mark([v]);if(P.finger){f();return}nudge()});bs.push(e);b.appendChild(e)}
   P.bs=bs;mark([x.l[0].v]);if(o.may)b.appendChild(el('div','sfmay',D.say.may));var row=el('div','row microw mic211row'+(o.top?' sfrow':''));if(o.top)row.appendChild(b);else panel.appendChild(b);   /* 紙を見せる時は、選ぶ枠をマイクの左に置いて、紙を広くする */
   if(o.top&&P.finger)panel.appendChild(row);
   if(!P.finger){if(!o.top)row.style.minHeight='0';mic=el('button','btn','');mic.type='button';mic.setAttribute('aria-label','Speak');mic.style.display='none';row.appendChild(mic);panel.appendChild(row);
    mic.addEventListener('click',function(){if(!live()||P.finger)return;P.quiet=0;off();later(120,listen)});MICFAB.bind(mic)}}
  function mark(v){(P.bs||[]).forEach(function(b){b.classList.toggle('sel',v.indexOf(b.__v)>=0)})}
  function page(){off();P.pg++;draw();later(250,listen)}
  function nudge(){try{var f=$('micFab');f.style.transition='transform .12s';f.style.transform='translateY(-8px)';setTimeout(function(){f.style.transform=''},140)}catch(e){}if(!P.rec){P.quiet=0;listen()}}   /* 声で選ぶ時に押したら、マイクがはねるだけ */
  function duck(n){try{Snd.duck(n?1:0)}catch(e){}}
  function off(){var c=P.rec;P.rec=null;if(mic){mic.classList.remove('down');mic.classList.remove('ftlisten')}if(c){duck(0);try{c.onresult=c.onerror=c.onend=null;c.abort()}catch(e){}}}
  P.off=off;
  function give(){off();P.finger=true;MICFAB.bind(null);draw()}   /* 指でも選べる形に(マイクが使えない・3回続けて合わない) */
  function finish(v,t){if(!live())return;P.done=1;off();mark(Array.isArray(v)?v:[v&&v.t?v.t:v]);if(v&&v.t)mark(v.t);later(o.fast?200:420,function(){if(R!==r||!on())return;r.pick=null;MICFAB.bind(null);clearPanel();o.cb(v,t)})}
  function take(A){for(var i=0;i<A.length;i++){var v=o.hear(A[i]);if(v!==undefined&&v!==null){finish(v,A[i]);return true}}
   if(o.rows.length>P.bs.length&&A.some(function(t){return /ほか|他の|ほかに|別の|べつの|つぎ|次/.test(t)})){page();return true}return false}
  function listen(){if(!live()||P.finger||P.rec||document.hidden)return;if(PREF.silent){give();return}
   var c,got=[],err='';try{c=new SR()}catch(e){give();return}
   P.rec=c;c.lang=o.lang;c.interimResults=true;c.maxAlternatives=5;c.continuous=false;duck(1);
   function lit(){if(P.rec===c&&mic){mic.classList.add('down');mic.classList.add('ftlisten')}}c.onaudiostart=lit;later(900,lit);
   c.onresult=function(ev){if(P.rec!==c||!live())return;var f=false,n=0,A=[],i,j;for(i=0;i<ev.results.length;i++){n=Math.max(n,ev.results[i].length||1);f=f||ev.results[i].isFinal!==false}
    for(j=0;j<n;j++){var t='';for(i=0;i<ev.results.length;i++){var x=ev.results[i][j]||ev.results[i][0];t+=' '+(x&&x.transcript||'')}t=t.trim();if(t)A.push(t)}got=A;if(f&&A.length)take(A)};
   c.onerror=function(ev){err=(ev&&ev.error)||''};
   c.onend=function(){if(P.rec!==c)return;off();if(!live())return;if(/not-allowed|audio-capture|service/.test(err)){give();return}
    if(got.length){P.quiet=0;if(take(got))return;if(++P.bad>=3){give();return}   /* 聞こえたが、どれか分からない: ひとこと聞き直す */
     if(o.lang==='ja-JP'){setMsgInstant(D.say.again,'Lulu');later(1100,function(){if(live())setMsgInstant(o.q,'Lulu')})}later(500,listen);return}
    if(++P.quiet<3)later(300,listen)};   /* だまっている: 3回でマイクを休ませる(押すとまた聞く) */
   try{c.start()}catch(e){give()}}
  P.wake=function(){if(live()&&!P.rec){P.quiet=0;listen()}};
  draw();later(200,listen)}

 /* ---------- 日本語の聞き取り ---------- */
 function clean(t){return String(t).replace(/[\s、。,.!?！？「」]/g,'').replace(/[Ａ-Ｚａ-ｚ０-９]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-65248)}).replace(/東京都/g,'東京')}
 /* 名前: 表にある → そのまま / ひらがな・カタカナ・英字 → ローマ字にして、もう一度見せて聞く */
 var KANA={'きゃ':'kya','きゅ':'kyu','きょ':'kyo','しゃ':'sha','しゅ':'shu','しょ':'sho','ちゃ':'cha','ちゅ':'chu','ちょ':'cho','にゃ':'nya','にゅ':'nyu','にょ':'nyo','ひゃ':'hya','ひゅ':'hyu','ひょ':'hyo','みゃ':'mya','みゅ':'myu','みょ':'myo','りゃ':'rya','りゅ':'ryu','りょ':'ryo','ぎゃ':'gya','ぎゅ':'gyu','ぎょ':'gyo','じゃ':'ja','じゅ':'ju','じょ':'jo','びゃ':'bya','びゅ':'byu','びょ':'byo','ぴゃ':'pya','ぴゅ':'pyu','ぴょ':'pyo','じぇ':'je','しぇ':'she','ちぇ':'che','てぃ':'ti','でぃ':'di','ふぁ':'fa','ふぃ':'fi','ふぇ':'fe','ふぉ':'fo','うぃ':'wi','うぇ':'we'};
 (function(){var a='あaいiうuえeおoかkaきkiくkuけkeこkoさsaしshiすsuせseそsoたtaちchiつtsuてteとtoなnaにniぬnuねneのnoはhaひhiふfuへheほhoまmaみmiむmuめmeもmoやyaゆyuよyoらraりriるruれreろroわwaをoんnがgaぎgiぐguげgeごgoざzaじjiずzuぜzeぞzoだdaぢjiづzuでdeどdoばbaびbiぶbuべbeぼboぱpaぴpiぷpuぺpeぽpoゔvu',m,re=/([ぁ-ゖ])([a-z]+)/g;while(m=re.exec(a))KANA[m[1]]=m[2]})();
 self.roma=function(t){t=String(t).replace(/[ァ-ヶ]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-96)});var o='',i=0,dbl=false;
  while(i<t.length){var c=t.charAt(i),x;if(c==='ー'){i++;continue}if(c==='っ'){dbl=true;i++;continue}x=KANA[t.substr(i,2)];if(x)i+=2;else{x=KANA[c];if(!x)return '';i++}if(dbl){o+=x.charAt(0)==='c'?'t':x.charAt(0);dbl=false}o+=x}
  return o.replace(/ou/g,'o').replace(/oo/g,'o').replace(/uu/g,'u')};
 self.nameOf=function(t0){var t=clean(t0).replace(/^(えっと|えーと|うーん|じゃあ|私|わたし|僕|ぼく|俺|おれ|の|は|名前|なまえ)+/,'').replace(/(って|と)(呼|よ|言|い|申).*$/,'').replace(/(にして|にする|がいい|でいい|でお願い|でおねがい|です|だよ|かな|さん|ちゃん|くん).*$/,'').replace(/で$/,'');
  if(!t)return undefined;var a=D.names.filter(function(n){return n.n.toLowerCase()===t.toLowerCase()||n.w.split('|').indexOf(t)>=0})[0];if(a)return {n:a.n,ok:1};
  for(var i=t.length;i>0;i--){var s=D.sur.filter(function(n){return n.w.split('|').indexOf(t.slice(0,i))>=0})[0];if(s){if(i===t.length)return {n:s.n,ok:1};a=self.nameOf(t.slice(i));return a?{n:a.n,ok:a.ok}:undefined}}   /* 名字+名前なら、名前のほう */
  var k=t.replace(/[ァ-ヶ]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-96)});a=D.names.filter(function(n){return n.w.split('|').indexOf(k)>=0})[0];if(a)return {n:a.n,ok:1};
  var e=/^[A-Za-z]{2,12}$/.test(t)?t.toLowerCase():/^[ぁ-ゖー]{2,8}$/.test(k)?self.roma(k):'';if(e.length<2||e.length>12)return undefined;return {n:e.charAt(0).toUpperCase()+e.slice(1),ok:0}};

 /* 頼む前に、名前を NAME に置きかえる。→ {t:置きかえた日本語, n:ローマ字の名前, raw:読み方が分からない名前}。犬や家族の名前は、そのまま */
 var NC='([一-龥々]{1,5}[ぁ-んァ-ヶ]{0,3}?|[ァ-ヶー]{2,10}|[ぁ-んー]{2,8}?|[A-Za-z]{2,12})',NP=[
  new RegExp('((?:私|わたし|僕|ぼく|俺|おれ)の(?:名前|なまえ)は|(?:名前|なまえ)は)、?'+NC+'(?=です|だよ|だ|と|って|で|。|、|$)'),
  new RegExp('((?:私|わたし|僕|ぼく|俺|おれ)は、?|はじめまして、?|初めまして、?|こんにちは、?|^|。|です|ます)'+NC+'(?=と(?:言|い|申)|って(?:言|い|呼|よ)|と(?:呼|よ)んで)'),
  new RegExp('((?:私|わたし|僕|ぼく|俺|おれ)は、?|はじめまして、?|初めまして、?|こんにちは、?|どうも、?|^)'+NC+'(?=です|だよ)')];
 self.hide=function(t0){var t=String(t0).replace(/\s+/g,''),i,m,r;t=t.replace(/えーっと|えっと|えーと|ええと|うーんと|うーん|あのー/g,'');
  for(i=0;i<NP.length;i++){m=NP[i].exec(t);if(!m)continue;if(i===0&&!/^(私|わたし|僕|ぼく|俺|おれ)/.test(m[1])&&/(の|犬|猫|子|娘|息子|妻|夫)$/.test(t.slice(0,m.index)))continue;
   r=self.nameOf(m[2]);if(i===2&&!(r&&r.ok))continue;if(i===1&&!r&&!/(私|わたし|僕|ぼく|俺|おれ)は|まして/.test(m[1]))continue;
   var a=m.index+m[1].length,o={t:t.slice(0,a)+'NAME'+t.slice(a+m[2].length),n:r?r.n:'',raw:r?'':m[2],w:m[2]};o.t=o.t.split(m[2].length>1?m[2]:'\u0000').join('NAME');return o}
  return {t:t,n:'',raw:''}};
 self.clean=clean;

 /* ---------- ①日本語で自由に話す ----------
    聞き取りは途中で切れても続ける。だまって約4秒・「できた」・マイクを押す・「以上です」で終わり。話せないモードとマイクが使えない時は、文字で入れる */
 var END=/(?:以上です|以上|これでいいです|これでいい|これで全部です|これで全部|おわりです|終わりです|おわり|終わり)$/,CAP=60000,MAXC=300;
 function free(q,cb,kana){ja(q,function(){hear(q,cb,kana)})}
 function hear(q,cb,kana){
  var r=R,P=r.pick={o:{lang:'ja-JP'},rec:null,done:0,free:1,finger:!!kana||!SR||!!PREF.silent,buf:'',ses:'',quiet:0,net:0,bs:[]},box,mic,ta=null,sT=0,cT=0;G.phase='inter';
  function live(){return R===r&&on()&&r.pick===P&&!P.done}
  function txt(){return (P.buf+P.ses).replace(/\s+/g,'').slice(0,MAXC)}
  function draw(){clearPanel();MICFAB.bind(null);var b=el('div','ftbox sffree'),row=el('div','row microw mic211row');b.setAttribute('lang','ja');
   mic=el('button','btn','');mic.type='button';mic.setAttribute('aria-label','Speak');var by=el('button','btn sub',D.row.fin);by.type='button';
   if(P.finger){ta=el('textarea','ftheard sfta');ta.maxLength=kana?12:MAXC;ta.placeholder=kana?'ひらがな':D.hint;ta.setAttribute('aria-label',kana?'ひらがな':D.hint);ta.setAttribute('autocomplete','off');ta.value=kana?'':txt();b.appendChild(ta)}
   else{box=el('div','ftheard live sfhear');b.appendChild(box);show()}
   mic.addEventListener('click',function(){if(!live()||P.finger)return;if(txt()){fin();return}P.quiet=0;off();later(120,listen)});by.addEventListener('click',function(){if(live())fin()});
   mic.style.display='none';row.className+=' sfrow';row.appendChild(mic);row.appendChild(by);panel.appendChild(b);panel.appendChild(row);if(!P.finger)MICFAB.bind(mic)}
  function show(){if(!box)return;var t=txt();box.classList.toggle('hint',!t);box.textContent=t||D.hint;box.scrollTop=box.scrollHeight}
  function duck(n){try{Snd.duck(n?1:0)}catch(e){}}
  function off(){var c=P.rec;P.rec=null;clearTimeout(sT);sT=0;P.buf=(P.buf+P.ses).slice(0,MAXC);P.ses='';if(mic){mic.classList.remove('down');mic.classList.remove('ftlisten')}if(c){duck(0);try{c.onresult=c.onerror=c.onend=null;c.abort()}catch(e){}}}
  P.off=off;P.text=txt;
  function type(){off();clearTimeout(cT);P.finger=true;draw();setMsgInstant(D.say.type,'Lulu')}
  function fin(){var t=(ta?ta.value:txt()).replace(/\s+/g,'').replace(/[<>{}\\]/g,'').slice(0,MAXC).replace(END,'');if(!live())return;if(!t){if(ta)ta.focus();else{P.quiet=0;if(!P.rec)listen()}return}
   P.done=1;off();clearTimeout(cT);later(150,function(){if(R!==r||!on())return;r.pick=null;MICFAB.bind(null);cb(t)})}
  /* 端末によっては「ここまで全部」を重ねて返す(Android の Chrome)。前の続き(言い直し)なら置きかえ、別の文ならつなぐ */
  function join(rs){var o=[],i,t,l;for(i=0;i<rs.length;i++){t=String(rs[i]&&rs[i][0]&&rs[i][0].transcript||'').replace(/\s+/g,'');if(!t)continue;l=o.length-1;if(l>=0&&cum(o[l],t))o[l]=t;else if(l<0||!cum(t,o[l]))o.push(t)}return o.join('')}
  function cum(a,b){if(b.indexOf(a)===0)return true;var n=0;while(n<a.length&&a.charAt(n)===b.charAt(n))n++;return a.length>=4&&b.length>=a.length&&n>=a.length*.6}
  function listen(){if(!live()||P.finger||P.rec||document.hidden)return;if(PREF.silent){type();return}
   var c,err='';try{c=new SR()}catch(e){type();return}P.rec=c;c.lang='ja-JP';c.interimResults=true;c.maxAlternatives=1;c.continuous=true;duck(1);
   function lit(){if(P.rec===c&&mic){mic.classList.add('down');mic.classList.add('ftlisten')}}c.onaudiostart=lit;later(900,lit);
   c.onresult=function(ev){if(P.rec!==c||!live())return;P.ses=join(ev.results);if(P.buf&&P.ses.indexOf(P.buf)===0)P.buf='';if(!txt())return;P.quiet=0;show();clearTimeout(sT);if(!cT)cT=setTimeout(function(){if(live())fin()},CAP);
    sT=setTimeout(function(){sT=0;if(live())fin()},txt().length>=MAXC?300:END.test(txt())?900:self.sil)};
   c.onerror=function(ev){err=(ev&&ev.error)||''};
   c.onend=function(){if(P.rec!==c)return;var s=sT;sT=0;P.rec=null;P.buf=(P.buf+P.ses).slice(0,MAXC);P.ses='';duck(0);if(!live())return;sT=s;   /* 話の途中で切れただけなら、待ち時間はそのまま、すぐ聞き直す */
    if(/not-allowed|audio-capture|service/.test(err)||(err==='network'&&++P.net>=2)){type();return}
    if(txt()){later(80,listen);return}mic.classList.remove('down');mic.classList.remove('ftlisten');if(++P.quiet<3)later(300,listen);else setMsgInstant(D.say.rest,'Lulu')};
   try{c.start()}catch(e){type()}}
  P.wake=function(){if(live()&&!P.rec&&!P.finger){P.quiet=0;listen()}};
  draw();if(!P.finger)later(200,listen)}

 self.room=function(cb){var r=scene({id:'self_room',bg:'nroom',who:'Lulu',sp:null,snd:'hotel',art:null},cb),n=self.note();r.lulu=1;r.none=0;r.nm=r.nj='';
  later(500,function(){if(n)return ask(D.say.redo,[{t:D.row.same,v:'same'},{t:D.row.remake,v:'new'}],function(t){t=clean(t);var a=/このまま|そのまま|言ってみる|同じ/.test(t),b=/作|つく|変え|かえ|新し|直|話しなお|なおす/.test(t);return a===b?undefined:a?'same':'new'},function(v){if(v==='same'){r.keep=1;say1(n)}else begin()});begin()})};
 function ask(q,rows,hear,cb,fast){ja(q,function(){choose({lang:'ja-JP',rows:rows,hear:hear,cb:cb,q:q,fast:fast})})}
 function begin(){R.L=[];free(D.open,think)}
 /* ---------- ②英語にする ---------- */
 function think(t){var r=R,h=self.hide(t);if(h.raw){free(D.say.yomi,function(y){var a=self.nameOf(y);h.n=a?a.n:'';send(h)},1);return}send(h);
  function send(h){if(h.n){r.nm=h.n;r.nj=h.w||h.n}clearPanel();var kb=el('div','ftbox sffree'),kt=el('div','ftheard done sfhear',t);kb.setAttribute('lang','ja');kb.appendChild(kt);panel.appendChild(kb);luTalk=true;setMsgInstant(D.say.think,'Lulu');msgText.setAttribute('lang','ja');var d=0,t0=Date.now();
   function got(x){if(d||R!==r||!on())return;d=1;later(Math.max(0,900-(Date.now()-t0)),function(){luTalk=false;take(x)})}
   later(self.wait,function(){got({err:'slow'})});if(!self.tr){got({err:'off'});return}try{self.tr(h.t,got)}catch(e){got({err:'x'})}}}
 function take(x){var r=R,had=r.L.length;if(!x||x.err||!Array.isArray(x.l)){if(had)made([]);else ja(D.say.off,bye);return}
  x.l.slice(0,12).forEach(function(y){var e=line(y&&y.e);if(!e||(/\bNAME\b/.test(e)&&!r.nm))return;e=e.replace(/\bNAME\b/g,r.nm);if(r.L.length>=MAXL||r.L.some(function(z){return z.e.toLowerCase()===e.toLowerCase()}))return;r.L.push(mk(e,String(y.j||'').replace(/NAME/g,r.nj)))});
  /* 言う順: 名前がはじめ、あいさつが最後。ほかは話した順のまま */
  var od=function(z){return z.k==='name'?0:z.k==='last'?2:1};r.L=r.L.map(function(z,i){return [z,i]}).sort(function(a,b){return od(a[0])-od(b[0])||a[1]-b[1]}).map(function(a){return a[0]});
  var left=(Array.isArray(x.left)?x.left:[]).slice(0,4).map(function(s){return String(s).replace(/NAME/g,r.nj||'').slice(0,40)});
  if(!r.L.length){r.none++;free(D.say.none,think);return}made(left)}
 /* できた英文を1枚の紙で見せる。英文の下に、もとの日本語を小さく(自分の言葉のどこが英語になったか分かるように) */
 function made(left){var r=R,p=el('div','sfpaper');r.L.forEach(function(x){var a=el('div','sfl');var e=el('b','',x.e);e.setAttribute('lang','en');a.appendChild(e);if(x.j){var j=el('span','',x.j);j.setAttribute('lang','ja');a.appendChild(j)}p.appendChild(a)});
  if(left.length){var f=el('div','sfleft',D.say.left+': '+left.join('、'));f.setAttribute('lang','ja');p.insertBefore(f,p.firstChild)}
  var rows=[{t:D.row.ok,v:'ok'}];if(r.L.length<MAXL)rows.push({t:D.row.add,v:'add'});rows.push({t:D.row.remake,v:'new'});
  setMsgInstant(D.say.made,'Lulu');msgText.setAttribute('lang','ja');
  choose({lang:'ja-JP',q:D.say.made,top:p,rows:rows,may:1,hear:self.okOf,cb:function(v){if(v==='new'){begin();return}if(v==='add'){free(D.say.more,think);return}say1(r.L.slice())}})}
 self.okOf=function(t){t=clean(t);var w=/話しなお|話し直|やりなお|やり直|作りなお|作り直|最初から|はじめから|違う|ちがう/.test(t),a=/もう少し|もうすこし|足す|足し|たす|追加|続き|まだある|もっと/.test(t),y=/これでいい|これで良い|それでいい|いいよ|いいね|いいです|大丈夫|オッケー|ok|うん|はい|ばっちり|完璧/i.test(t);return w?'new':a?'add':y?'ok':undefined};

 /* ---------- ③1文ずつ声に出す ---------- */
 function say1(L){var r=R,U={},ls=D.leads.slice();r.L=L;r.S.turns=L.map(function(x){var p=lead(x.k),t=U[x.k]||!p?ls.shift()||p:p;U[x.k]=1;return {npc:t,npcJp:'',cue:mark(x.e),cueJp:'',slow:[D.again,D.again],nm:names(x.e)}});
  ja(D.say.go,function(){r.done=function(){r.done=null;if(r.keep)bye();else keep()};run()})}
 function lead(k){return k==='from'?D.frm.lead:k==='more'?D.more.lead:k==='lang'?D.lang.lead:topic(k).lead}
 function run(){msgText.removeAttribute('lang');G.ti=0;G.tries=0;npcTurn()}

 /* ---------- ④ノートに書く ---------- */
 function keep(){var r=R;r.S.turns=[];clearPanel();ask(D.say.save,[{t:D.row.keep,v:'yes'},{t:D.row.skip,v:'no'},{t:D.row.remake,v:'new'}],self.keepOf,function(v){
   if(v==='new'){begin();return}if(v==='no'){ja(D.say.no,bye);return}
   if(!self.put(r.L)){ja(D.say.full,bye);return}write(r.L,function(){ja(D.say.yes,bye)})})}
 self.keepOf=function(t){t=clean(t);var w=/話しなお|話し直|作りなお|作り直|つくりなお|やりなお|やり直|変え/.test(t),n=/やめ|いらない|書かない|残さない|いや|ううん|だいじょうぶ|大丈夫/.test(t),y=/書いて|書いと|書く|書こう|残し|残す|お願い|おねがい|うん|はい|入れて|入れと/.test(t);return (w?1:0)+(n?1:0)+(y?1:0)!==1?undefined:w?'new':n?'no':'yes'};
 function bye(){var r=R,c=r.cb;later(500,function(){if(R!==r||!on())return;R=null;W=null;if(c)c();else showMap()})}

 /* ノートの紙。1行ずつ書かれて出て、キングの背中(リュック)へ入る。押すと、すぐ次へ */
 function css(){if($('si1229css'))return;var s=el('style');s.id='si1229css';s.textContent=
  '.dqbox.si29 .dq{min-height:48px;font-size:19px;padding:6px 6px 6px 30px;line-height:1.25}.dqbox.si29.v .dq{min-height:40px;padding-top:3px;padding-bottom:3px}'+
  '.sfnote{position:relative;box-sizing:border-box;background:#fffaf0;color:#1d2a4d;border:3px solid #1d2a4d;border-radius:6px;padding:14px 14px 14px 40px;font-weight:800;font-size:22px;line-height:1.35}'+
  '.sfnote:before{content:"";position:absolute;left:28px;top:0;bottom:0;width:2px;background:#e08a8a}.sfnote:after{content:"";position:absolute;left:9px;top:16px;bottom:16px;width:9px;background:repeating-linear-gradient(#1d2a4d 0 9px,transparent 9px 30px)}'+
  '.sfnote button,.sfnote p{display:block;width:100%;box-sizing:border-box;margin:0;padding:8px 2px;text-align:left;font:inherit;color:inherit;background:none;border:0;border-bottom:2px solid #b9c6de;overflow-wrap:anywhere}.sfnote button{cursor:pointer;min-height:46px}.sfnote button:focus-visible{outline:3px solid #2f7de1}.sfnote .on{background:#fff0a8}'+
  '.sfov{position:fixed;inset:0;z-index:70;background:rgba(10,16,34,.72);display:flex;align-items:center;justify-content:center;padding:16px;box-sizing:border-box}.sfov .sfnote{width:min(420px,100%);transition:transform .75s cubic-bezier(.5,0,.8,.4),opacity .75s;transform-origin:50% 50%}.sfov p{visibility:hidden}.sfov p.w{visibility:visible}.sfov{transition:background .5s}.sfov.go{background:rgba(10,16,34,0)}'+
  '.sfpaper{flex:1 1 auto;min-height:0;overflow-y:auto;box-sizing:border-box;background:var(--paper);color:#4a4536;border:3px solid var(--brown);border-radius:12px;padding:6px 14px;box-shadow:0 4px 0 var(--brown);display:flex;flex-direction:column}.sfpaper>:first-child{margin-top:auto}.sfpaper>:last-child{margin-bottom:auto}.sfpaper .sfl{padding:3px 0;border-bottom:2px solid #e3d5ab}.sfpaper b{display:block;font-size:19px;font-weight:800;line-height:1.25;overflow-wrap:anywhere}.sfpaper span{display:block;font-size:12px;font-weight:700;line-height:1.35;color:#8a7b55}.sfleft{font-size:12px;font-weight:700;line-height:1.4;color:#1f4e9a;padding:5px 0}.sfmay{font-size:11px;font-weight:500;line-height:14px;text-align:center;color:#b9c3e2}#panel>.sfrow{flex:none;margin:0}body #panel>.sfrow.row>.btn.sub{flex:1 1 auto;min-width:0;min-height:64px;font-size:26px;font-weight:900;letter-spacing:.04em;padding:12px 18px;background:var(--hot);color:#fff;border:3px solid var(--brown);border-radius:14px;box-shadow:0 5px 0 var(--brown)}#panel>.sfrow .dqbox{flex:1 1 auto;min-width:0;margin:0}'+
  '#panel .sffree{flex:1;min-height:0}.ftheard.sfhear,.ftheard.sfta{flex:1 1 auto;min-height:0;display:block;overflow-y:auto;box-sizing:border-box;width:100%;padding:14px 16px;font-size:22px;line-height:1.5;color:#4a4536}.ftheard.sfhear.hint,.ftheard.sfta::placeholder{color:#a5946a;opacity:1}.ftheard.sfta{font-family:inherit;resize:none}.ftheard.sfta:focus-visible{outline:3px solid #2f7de1}'+
  '@media (max-height:700px){.sfpaper b{font-size:17px}.dqbox.si29.v .dq{min-height:34px}.sfrow .dqbox.si29 .dq{min-height:44px}.sfrow .dqbox.si29.v .dq{min-height:34px}.ftheard.sfhear,.ftheard.sfta{font-size:19px;padding:8px 12px}}'+
  '.sfip{display:block;margin-top:4px;font-size:20px;color:#fff}.sfq{margin:12px 0 0;font-weight:800}@media (prefers-reduced-motion:reduce){.sfov .sfnote{transition:none}}';document.head.appendChild(s)}
 self.css=css;
 function write(L,cb){var r=R;css();clearPanel();setMsgInstant('','');G.phase='inter';var o=el('div','sfov'),n=el('div','sfnote'),d=0;L.forEach(function(x){n.appendChild(el('p','',plain(x.e)))});o.appendChild(n);document.body.appendChild(o);r.ov=o;
  var P=[].slice.call(n.children),i=0;function pen(){if(!on()||R!==r){o.remove();return}if(i<P.length){P[i++].className='w';later(330,pen)}else later(1500,go)}
  function go(){if(d)return;d=1;P.forEach(function(p){p.className='w'});var st=document.querySelector('#sceneView .stage').getBoundingClientRect(),q=n.getBoundingClientRect(),x=st.left+st.width*.44-(q.left+q.width/2),y=st.top+st.height*.80-(q.top+q.height/2);
   o.classList.add('go');n.style.transform='translate('+x.toFixed(0)+'px,'+y.toFixed(0)+'px) scale(.05)';later(780,function(){o.remove();r.ov=null;try{Snd.jingle('pass')}catch(e){}cb()})}
  o.addEventListener('click',go);later(300,pen)}

 /* ---------- 後で見返す: 🎒の画面に「キングのリュック」を足す(ノートがある時だけ。アイコンは増やさない) ---------- */
 self.look=function(back){var L=self.note();css();try{PKMAP.menu([]);PKMAP.close()}catch(e){}
  var o=el('div','pkmov'),b=el('div','pkmbox');o.id='sfLook';b.appendChild(el('h2','','キングのノート'));o.appendChild(b);document.body.appendChild(o);
  function end(){try{stopSay()}catch(e){}o.remove();if(back)back()}self.lookOff=end;
  if(L){var n=el('div','sfnote');n.setAttribute('lang','en');L.forEach(function(x){var p=el('button','',plain(x.e));p.type='button';p.addEventListener('click',function(){[].forEach.call(n.children,function(c){c.classList.toggle('on',c===p)});try{stopSay()}catch(e){}sayD(plain(x.e),.9,1,function(){p.classList.remove('on')})});n.appendChild(p)});b.appendChild(n)}   /* 文を押すと、見本の声が1回 */
  var s=el('div','pkmbs');b.appendChild(s);function bt(t,f,c){var x=el('button',c||'',t);x.type='button';x.addEventListener('click',f);s.appendChild(x);return x}
  function base(){s.textContent='';bt('とじる',end,'main');if(L)bt('このページを消す',function(){s.textContent='';var q=el('p','sfq','消していい？');s.appendChild(q);bt('消す',function(){self.clear();end()});bt('やめる',base,'main')})}
  base();o.addEventListener('click',function(e){if(e.target===o)end()});return o};
 self.init=function(){if(typeof PKMAP==='undefined'||!PKMAP.menu||PKMAP.menu.sf)return;var m0=PKMAP.menu;PKMAP.menu=function(L){return m0.call(PKMAP,(L||[]).concat(self.note()?[{t:'キングのリュック',f:function(){self.look()}}]:[]))};for(var k in m0)PKMAP.menu[k]=m0[k];PKMAP.menu.sf=1};

 /* ---------- ⑤次の国 ---------- */
 self.meet=function(cb){var r=scene({id:'self_meet',bg:'calley',who:'Khalid',sp:'fr_doh',snd:'fr_oud',art:'fr_doh_meet'},cb),N=self.note()||[],T=[],ids={},go=D.goon.slice(),rp={},far=0;
  function free2(q,o){return {npc:q,npcJp:'',cue:'',cueJp:'',opts:o.map(function(x,i){return {k:'o'+i,y:x.e,jp:'',rep:{n:x.r,jp:''}}})}}
  function rep(x){var t=table(x.e),k=x.k==='from'?'frm':x.k,L=rp[k]=rp[k]||(D.rep[k]||[]).slice();if(t)return t.r;if(k==='name')return D.nameRep;if(k==='frm'&&/Japan/.test(x.e))return D.frm.r;
   if(/n't |\bnot\b|hate/.test(x.e)&&k!=='lang'){rp.neg=rp.neg||D.rep.neg.slice();if(rp.neg.length)return rp.neg.shift()}
   var w=plain(x.e).toLowerCase().replace(/[^a-z' ]/g,'').split(' '),b=null;if(k==='hobby'||k==='pet')D.topics.forEach(function(p){if(p.k===k)p.opts.forEach(function(o){var n=plain(o.e).toLowerCase().replace(/[^a-z' ]/g,'').split(' ').pop();if(!b&&w.indexOf(n)>=0&&!ids[o.r])b=o.r})});if(b){ids[b]=1;return b}
   return L.length>1?L.shift():L[0]||D.rep.more[0]}
  function que(x){var k=x.k,f=!ids['q'+k],q;if(k==='trip'&&/want to (go|visit|see)/i.test(x.e)&&!far){far=1;return D.farq}ids['q'+k]=1;q=k==='from'?D.frm.q:k==='more'?D.more.q:k==='lang'?D.lang.q:topic(k).q;return f?q:go.shift()||D.more.q}
  if(N.length){   /* ノートの文を、話題の順に全部使う。相手は、その文が答えになる質問をする。選ばせる所は無い */
   var A=[];KS.forEach(function(k){N.forEach(function(x){if(x.k===k)A.push(x)})});
   A.forEach(function(x,i){var q=que(x);if(!i&&x.k!=='name')q=D.hello.q+' '+q;T.push({npc:q,npcJp:'',cue:mark(x.e),cueJp:'',nm:names(x.e),rep:{n:rep(x),jp:''}})})}
  else{T.push(free2(D.hello.q,D.hello.opts));T.push(free2(D.frm.q,D.nofrom));['pet','hobby'].forEach(function(k){T.push(free2(topic(k).q,topic(k).no))});T.push(free2(topic('last').q,D.nolast))}
  r.S.turns=T;r.done=function(){r.done=null;if(!N.length){bye();return}later(300,function(){clearPanel();setMsg(D.bye,'Khalid');spSay=true;sayNpc(D.bye,.95,r.S.pitch,gd(function(){spSay=false;bye()}))})};
  later(700,run);return T.length};

 /* ---------- 本編の部品に足す所(この2つの場面の間だけ働く) ---------- */
 var a0=analyze;analyze=function(tk,h){var r=a0(tk,h);if(on()&&W&&W.S===G.scene&&W.ti===G.ti&&tk.length===W.n){   /* 1語だけ聞き直している間: その語が言えたら、文は言えたことにする */
   var i=W.q[0].i,ok=(r.words[i]&&r.words[i].ok)||a0([tk[i]],h).words[0].ok;if(ok){r.words.forEach(function(w){if(!w.ok)w.nm=1});r.n=r.okN=Math.max(1,r.okN);r.ratio=1;r.hflags=r.hflags.map(function(){return 'ok'});r.one=1}else{r.ratio=0;r.okN=0}}return r};
 var n0=nmFlags;nmFlags=function(tk){var f=n0(tk),T=on()&&G.scene.turns[G.ti],n=T&&T.nm;if(n&&n.length)tk.forEach(function(t,i){if(n.indexOf(nmW(t))>=0)f[i]=1});return f};
 var c0=clarCheck;clarCheck=function(res,T){if(!on()||!T)return c0(res,T);
  if(W&&W.ti===G.ti){if(res.one){W.q.shift();if(!W.q.length){W=null;return null}W.t=0;return hold()}
   if(++W.t>=2){W=null;R.help=1;return {fail:1}}return hold(res)}
  var q=[];res.words.forEach(function(w,i){var t=missKey(w.t);if(!w.ok&&!w.nm&&t.length>1&&!CLAR_STOP[t.replace(/'.*$/,'')])q.push({i:i,t:t,h:near(w,t)})});
  if(!res.okN&&res.n)return null;   /* 1語も合わない: 文を丸ごと聞き直す(今までの流れ) */
  if(!q.length){res.ratio=1;return null}   /* a・the・have などだけが聞こえなかった: 通じた */
  W={S:G.scene,ti:G.ti,n:res.words.length,w:res.words.map(function(w){return w.t}),q:q.slice(0,2),t:0};return hold();
  function hold(r){if(r&&W.q[0]){var w=r.words[W.q[0].i];W.q[0].h=near(w,W.q[0].t)}return {ask:1,heard:W.q[0].h||'',tgt:W.q[0].t}}};
 function near(w,t){var h=w.k==='diff'&&w.h&&!/\s/.test(w.h)?String(w.h).replace(/[^a-z']/g,''):'';return h.length>1&&h!==t&&!CLAR_STOP[h]&&lev(t,h)/t.length<=.6?h:''}
 var o0=onClarify;onClarify=function(heard,tgt,T){if(!on())return o0(heard,tgt,T);
  if(!R.lulu&&heard)return o0(heard,tgt,T);   /* 相手には、聞こえたとおりの語で聞き返される(本編と同じ) */
  G.phase='retry';clearInterval(G.typeTimer);who.textContent=whoNow()||'';msgText.textContent='';spSay=true;
  var i=W?W.q[0].i:0,shown=W?W.w[i].replace(/^[^A-Za-z]+|[^A-Za-z']+$/g,''):tgt,line;
  if(R.lulu){line=shown+'?';msgText.appendChild(el('span','clw',line));var ip=D.ipa[tgt];if(ip)msgText.appendChild(el('span','sfip','/'+ip+'/'))}   /* ルル: その語だけを、正しい音で */
  else{line='Sorry, '+W.w.slice(Math.max(0,i-3),i).join(' ').replace(/[,.!?]+/g,'')+'...?';if(i===0)line='Sorry...?';msgText.appendChild(document.createTextNode(line));try{clw244Set(tgt)}catch(e){}}   /* 抜けた語: その手前までを言って聞く */
  (R.lulu?sayLulu:sayNpc)(line,.9,G.scene.pitch,gd(function(){spSay=false;later(200,function(){if(G.phase==='retry'&&G.kick)G.kick()})}))};
 var r0=onNoResult;onNoResult=function(){if(on()&&W&&W.ti===G.ti){onClarify(W.q[0].h,W.q[0].t,G.scene.turns[G.ti]);return}return r0.apply(this,arguments)};
 var f0=onFail;onFail=function(){if(on()&&R.help){R.help=0;G.tries=0;autoRescue();return}return f0.apply(this,arguments)};
 var l0=luSayCue;luSayCue=function(T){if(on()){clearPanel();W=null}return l0(T)};   /* ルルが言う文は上の窓に出るので、下のカードは片づける */
 var v0=advance;advance=function(){if(on()){W=null;var S=G.scene,T=S.turns[G.ti];if(T&&!(T.rep&&!T.repd)&&G.ti>=S.turns.length-1){clearPanel();G.phase='inter';if(R.done)R.done();return}}return v0.apply(this,arguments)};
 var p0=pickAck;pickAck=function(){return on()?'':p0.apply(this,arguments)};   /* 相づちは、表の返しがある */
 var s0=sayNpc;sayNpc=function(t,rate,pitch,done){return on()&&R.lulu?sayLulu(t,(typeof AZV!=='undefined'&&AZV&&AZV.luStd)||.95,1.35,done):s0(t,rate,pitch,done)};
 var t0=npcTurn;npcTurn=function(){if(on()&&R.lulu)luTalk=true;return t0.apply(this,arguments)};
 var q0=showCue;showCue=function(){if(on())luTalk=false;return q0.apply(this,arguments)};
 var g0=plogAdd;plogAdd=function(x){if(on()){if(!x.miss.length||R.help||(W&&W.log))return;if(W)W.log=1;x.tg='';x.hd='';x.v='self'}return g0(x)};   /* 自己紹介の文は、発音の記録に残さない(言えなかった語だけ) */
 var w0=noteWeak;noteWeak=function(T){if(on())return;return w0(T)};
 if(typeof stumble1221==='function'){var b0=stumble1221;stumble1221=function(){if(on())return;return b0()}}   /* 羽田・ナイロビのページだけにある */
 var k0=carlCount;carlCount=function(){if(on())return;return k0()};
 /* 作っていない話題: 英文を2つから声で選ぶ。全部言えたら、もう一度は言わせない */
 var e0=evOpts;evOpts=function(T){if(!on())return e0(T);
  var L=T.opts.map(function(o){return {t:plain(o.y),v:o.k}});
  function ws(s){return s.toLowerCase().replace(/[^a-z' ]/g,' ').split(/\s+/).filter(Boolean)}
  /* その文だけにある語で決める(意味のある語が先。無ければ I'm / We などの小さい語も使う) */
  var U=T.opts.map(function(o,i){var oth=[];T.opts.forEach(function(x,j){if(j!==i)oth=oth.concat(ws(plain(x.y)))});var a=ws(plain(o.y)).filter(function(w){return oth.indexOf(w)<0}),b=a.filter(function(w){return !CLAR_STOP[w.replace(/'.*$/,'')]});return b.length?b:a});
  choose({lang:'en-US',rows:L,q:T.npc,hear:function(t){var b,m=0,tie=0;T.opts.forEach(function(o,i){var k=U[i].filter(function(w){return a0([w],t).okN>0}).length/(U[i].length||1);if(k>m){m=k;b=o.k;tie=0}else if(k&&k===m)tie=1});return m>=.5&&!tie?b:undefined},
   cb:function(k,t){var o=T.opts.filter(function(x){return x.k===k})[0];G.phase='opts';if(t&&a0(plain(o.y).split(' '),t).ratio>=.7){T.pk=k;T.cue=o.y;T.rep=o.rep;G.scene.pick=k;G.phase='pass';advance()}else evPick(T,o)}})};

 /* 黒い窓を押した時: 日本語の一言は次へ。相手が話している間は、言い直しを始めない(始めると「次へ進む」合図が消えて場面が止まる。新しい5つの町の試作で見つけた本編の不具合) */
 (function(){var m=$('msg');if(!m||!m.addEventListener)return;m.addEventListener('click',function(ev){if(!on()||(ev.target&&ev.target.closest&&ev.target.closest('button')))return;
   if(R.tap){ev.stopImmediatePropagation();R.tap();return}if(G.phase==='inter'||G.phase==='pass'||G.phase==='rep'||G.phase==='retry'||G.phase==='help'||(G.phase==='npc'&&spSay))ev.stopImmediatePropagation()},true)})();
 /* 場面を離れたら、マイクと紙を片づける。裏から戻ったら、また聞く */
 setInterval(function(){if(R&&!on()){var r=R;R=null;W=null;if(r.pick&&r.pick.off)r.pick.off();if(r.ov)r.ov.remove();try{msgText.removeAttribute('lang')}catch(e){}}},250);
 document.addEventListener('visibilitychange',function(){var P=on()&&R.pick;if(!P)return;if(document.hidden)P.off();else later(400,function(){if(P.wake)P.wake()})});
 self.state=function(){return R?{id:R.o.id,ph:G.phase,ti:G.ti,n:G.scene.turns.length,pick:R.pick?{f:!!R.pick.finger,rec:!!R.pick.rec,free:!!R.pick.free,t:R.pick.text?R.pick.text():'',rows:(R.pick.bs||[]).map(function(b){return b.textContent.replace('▶','')})}:null,word:W?W.q[0].t:'',L:R.L.map(function(x){return plain(x.e)})}:null};
 css();return self})();
try{window.SELFI=SELFI;SELFI.init()}catch(e){}
