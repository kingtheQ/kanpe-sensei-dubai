/* ===== ホテルの部屋でルルと自己紹介を作る → キングのノート → 次の国で使う(キング 2026-12-29。試作: まだどの場面からも呼んでいない) =====
   流れ: ①相談  ルルは先生ではなく相談役。日本語の▶を声で選ぶ(話せないモード・マイクが使えない時だけ指)。1回の声でいくつでも選べる(「名前と、犬のこと」)
         ②声に出す  選んだ内容が型の英文(表の1対1。AIは使わない)になり、1文ずつ本編のカンペと同じ画面で言う
         ③ノート  書いておくかを声で選ぶ。選んだ時だけ、このスマホの中(kanpe-note-v1)に残る。アイテム=ルルのポケット、学んだもの=キングのリュック
         ④次の国  相手が、作った話題をひとつずつ聞く。習った文をそのまま言う。作っていない話題は、短い英文を2つから声で選べる(ノートが空でも最後まで行ける)
   使い方: SELFI.room(cb) / SELFI.meet(cb) / SELFI.look()。場面を離れたら(✕・地図)、選んでいる途中の物は残さない。
   発音: 判定は今の analyze(ブラウザの聞き取りと1語ずつ比べる)のまま。変えるのは「伝わらなかった時」だけ:
         ・文を丸ごと言い直させない。伝わらなかった語(a・the などを除く。多くて2つ)だけを、相手が拾って聞き直す。その1語だけ言えばよい
         ・同じ語が2回伝わらなければ、ルルが代わりに言って次へ(本編の決まりと同じ)。文法は直さない
         ・選んだ名前・町の名前は判定に入れない(本編の nmFlags に、選んだ物だけ足す)
   決まり: ルルの日本語は選ぶ所の一言だけで、声は出さない(2026-12-16 キング「ルルは日本語を話さない」)。声に出す所からは英語。
           同じ文を2回出さない(ルルが代わりに言う時は、下のカードを片づける)。外へ通信しない。発音の記録には、文を残さず、言えなかった語だけを残す。
   表は selfintro1229_data.py。恒常テスト tests/test_selfintro1229.py */
var SELFI=(function(){
 var D=/*SELFI*/null,KEY='kanpe-note-v1',self={},R=null,W=null,ORDER=['name','from','live','hobby','job','pet','trip','last'];
 function $(i){return document.getElementById(i)}
 function plain(t){return String(t).replace(/\*/g,'')}
 function topic(k){return D.topics.filter(function(t){return t.k===k})[0]}
 function on(){return !!(R&&G.scene===R.S&&G.view==='scene'&&G.scene.d.self)}
 self.on=on;self.D=function(){return D};

 /* ---------- ノート(スマホの中だけ) ---------- */
 var NAME=/^[A-Z][a-z]{1,11}$/;
 /* 残す形: {v:1,at,l:[{k:話題,e:英文,n:名前か町}]}。読む時は、表にある文か、名前の型に合う文だけを使う(ほかの文字は捨てる) */
 function known(x){if(!x||typeof x.e!=='string')return null;
  if(x.k==='name')return NAME.test(x.n||'')?{k:'name',e:nameLine(x.n),n:x.n,r:D.nameRep}:null;
  if(x.k==='from')return x.e===D.frm.e?{k:'from',e:D.frm.e,r:D.frm.r}:null;
  if(x.k==='live'){var p=D.places.filter(function(q){return q.e===x.e})[0];return p?{k:'live',e:p.e,n:p.nm,r:D.liveRep}:null}
  var t=topic(x.k),o=t&&t.opts.filter(function(q){return q.e===x.e})[0];return o?{k:x.k,e:o.e,r:o.r}:null}
 function nameLine(n){return "*Hello*, I'm *"+n+"*."}
 self.note=function(){try{var o=JSON.parse(localStorage.getItem(KEY)||'null');var l=o&&Array.isArray(o.l)?o.l.map(known).filter(Boolean):[];return l.length?l:null}catch(e){return null}};
 self.put=function(L){try{localStorage.setItem(KEY,JSON.stringify({v:1,at:Date.now(),l:L.map(function(x){var o={k:x.k,e:x.e};if(x.n)o.n=x.n;return o})}));return !!self.note()}catch(e){return false}};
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
   var a=panel.clientHeight-(P.finger?12:72),per=Math.max(3,Math.floor((a-26)/(P.finger?50:42)));if(o.rows.length<=per)return {l:o.rows,more:0};
   per--;var n=Math.ceil(o.rows.length/per),k=P.pg%n;return {l:o.rows.slice(k*per,k*per+per),more:1}}
  function draw(){
   clearPanel();var x=rows(),b=el('div','dqbox si29'+(P.finger?'':' v')),bs=[];
   x.l.forEach(function(w){add(w.t,function(){finish(w.v,'')},w.v)});if(x.more)add(D.row.more,function(){page()},'more');
   function add(t,f,v){var e=el('button','dq');e.type='button';e.appendChild(el('span','cur','▶'));var s=el('span','',t);if(o.lang==='ja-JP')s.setAttribute('lang','ja');e.appendChild(s);e.__v=v;
    e.addEventListener('click',function(){if(!live())return;mark([v]);if(P.finger){f();return}nudge()});bs.push(e);b.appendChild(e)}
   panel.appendChild(b);P.bs=bs;mark([x.l[0].v]);
   if(!P.finger){var row=el('div','row microw mic211row');row.style.minHeight='0';mic=el('button','btn','');mic.type='button';mic.setAttribute('aria-label','Speak');mic.style.display='none';row.appendChild(mic);panel.appendChild(row);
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

 /* ---------- 日本語の聞き取り(決まった言葉をさがすだけ) ---------- */
 function clean(t){return String(t).replace(/[\s、。,.!?！？「」]/g,'').replace(/[Ａ-Ｚａ-ｚ０-９]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-65248)}).replace(/東京都/g,'東京')}
 function hits(w,t){return w?w.split('|').filter(function(k){return k&&t.indexOf(k)>=0}):[]}
 /* 1つに決まる時だけ返す。強い言葉 → 同点なら長い言葉 → それでも同じなら決めない(聞き直す)。soft=弱い言葉も使う */
 function best(opts,t,soft){
  var b=null,m=0,tie=0;opts.forEach(function(o){var h=hits(o.w.split(';;')[0],t),s=h.length?h.length*10+Math.max.apply(null,h.map(function(x){return x.length})):0;if(s>m){m=s;b=o;tie=0}else if(s&&s===m)tie=1});
  if(b)return tie?null:b;if(!soft)return null;
  opts.forEach(function(o){if(hits(o.w.split(';;')[1]||'',t).length){if(b)tie=1;b=b||o}});return tie?null:b}
 var DONE=/これでいい|これで良い|これでOK|以上|もういい|終わり|おわり|おしまい|できた|出来た|大丈夫|オッケー|ok$/i;
 self.menu=function(t0,left,any){var t=clean(t0).replace(/日本/g,''),k=[],det={};   /* → {t:[話題],det:{話題:中身}} / 'done' */
  var work=/仕事|しごと|職業|働/.test(t);
  left.forEach(function(p){var h=hits(p.kw,t).length>0;
   if(p.k==='name'||p.k==='live'){if(p.k==='live'){var q=best(D.places,t);if(q&&(h||q.nm)){det.live=q;h=true}}if(h)k.push(p.k);return}
   var o=null;if(p.k==='hobby'?(!work||h):h)o=best(p.opts,p.k==='pet'?t:t);
   if(p.k==='hobby'&&o)h=true;if(h){k.push(p.k);if(o)det[p.k]=o}});
  /* 「旅行が好き」は旅行だけ・「動画の仕事」は仕事だけ */
  if(k.length)return {t:k,det:det};
  return any&&DONE.test(t)?'done':undefined};
 /* 名前: 表にある → そのまま / ひらがな・カタカナ・英字 → ローマ字にして、もう一度見せて聞く */
 var KANA={'きゃ':'kya','きゅ':'kyu','きょ':'kyo','しゃ':'sha','しゅ':'shu','しょ':'sho','ちゃ':'cha','ちゅ':'chu','ちょ':'cho','にゃ':'nya','にゅ':'nyu','にょ':'nyo','ひゃ':'hya','ひゅ':'hyu','ひょ':'hyo','みゃ':'mya','みゅ':'myu','みょ':'myo','りゃ':'rya','りゅ':'ryu','りょ':'ryo','ぎゃ':'gya','ぎゅ':'gyu','ぎょ':'gyo','じゃ':'ja','じゅ':'ju','じょ':'jo','びゃ':'bya','びゅ':'byu','びょ':'byo','ぴゃ':'pya','ぴゅ':'pyu','ぴょ':'pyo','じぇ':'je','しぇ':'she','ちぇ':'che','てぃ':'ti','でぃ':'di','ふぁ':'fa','ふぃ':'fi','ふぇ':'fe','ふぉ':'fo','うぃ':'wi','うぇ':'we'};
 (function(){var a='あaいiうuえeおoかkaきkiくkuけkeこkoさsaしshiすsuせseそsoたtaちchiつtsuてteとtoなnaにniぬnuねneのnoはhaひhiふfuへheほhoまmaみmiむmuめmeもmoやyaゆyuよyoらraりriるruれreろroわwaをoんnがgaぎgiぐguげgeごgoざzaじjiずzuぜzeぞzoだdaぢjiづzuでdeどdoばbaびbiぶbuべbeぼboぱpaぴpiぷpuぺpeぽpoゔvu',m,re=/([ぁ-ゖ])([a-z]+)/g;while(m=re.exec(a))KANA[m[1]]=m[2]})();
 self.roma=function(t){t=String(t).replace(/[ァ-ヶ]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-96)});var o='',i=0,dbl=false;
  while(i<t.length){var c=t.charAt(i),x;if(c==='ー'){i++;continue}if(c==='っ'){dbl=true;i++;continue}x=KANA[t.substr(i,2)];if(x)i+=2;else{x=KANA[c];if(!x)return '';i++}if(dbl){o+=x.charAt(0)==='c'?'t':x.charAt(0);dbl=false}o+=x}
  return o.replace(/ou/g,'o').replace(/oo/g,'o').replace(/uu/g,'u')};
 self.nameOf=function(t0){var t=clean(t0).replace(/^(えっと|えーと|うーん|じゃあ|私|わたし|僕|ぼく|俺|おれ|の|は|名前|なまえ)+/,'').replace(/(って|と)(呼|よ|言|い|申).*$/,'').replace(/(にして|にする|がいい|でいい|でお願い|でおねがい|です|だよ|かな|さん|ちゃん|くん).*$/,'').replace(/で$/,'');
  if(!t)return undefined;var a=D.names.filter(function(n){return n.n.toLowerCase()===t.toLowerCase()||n.w.split('|').indexOf(t)>=0})[0];if(a)return {n:a.n,ok:1};
  var k=t.replace(/[ァ-ヶ]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-96)});a=D.names.filter(function(n){return n.w.split('|').indexOf(k)>=0})[0];if(a)return {n:a.n,ok:1};
  var e=/^[A-Za-z]{2,12}$/.test(t)?t.toLowerCase():/^[ぁ-ゖー]{2,8}$/.test(k)?self.roma(k):'';if(e.length<2||e.length>12)return undefined;return {n:e.charAt(0).toUpperCase()+e.slice(1),ok:0}};
 self.best=best;self.clean=clean;

 /* ---------- ①相談 ---------- */
 self.room=function(cb){var r=scene({id:'self_room',bg:'nroom',who:'Lulu',sp:null,snd:'hotel',art:null},cb),n=self.note();r.lulu=1;r.sel={};
  later(500,function(){if(n)return ask(D.say.redo,[{t:D.row.same,v:'same'},{t:D.row.remake,v:'new'}],function(t){t=clean(t);var a=/このまま|そのまま|言ってみる|同じ/.test(t),b=/作|つく|変え|かえ|新し|直/.test(t);return a===b?undefined:a?'same':'new'},function(v){if(v==='same'){r.keep=1;say1(n)}else begin()});begin()})};
 function ask(q,rows,hear,cb,fast){ja(q,function(){choose({lang:'ja-JP',rows:rows,hear:hear,cb:cb,q:q,fast:fast})})}
 function begin(){R.sel={};menu(D.open)}
 function menu(q){var r=R,left=D.topics.filter(function(t){return !r.sel[t.k]}),any=left.length<D.topics.length;if(!left.length){made();return}
  var rows=left.map(function(t){return {t:t.ja,v:t.k}});if(any)rows.unshift({t:D.row.done,v:'done'});
  ask(q,rows,function(t){return self.menu(t,left,any)},function(v){if(v==='done'){made();return}if(typeof v==='string')v={t:[v],det:{}};detail(v.t.slice(),v.det)})}
 /* 選んだ話題の中身を、1つずつ聞く。もう分かっている物(「東京に住んでる」)は聞かない */
 function detail(Q,det){var r=R,k=Q.shift();if(!k){menu(D.say.more[Math.min(D.say.more.length,Object.keys(r.sel).length)-1]);return}
  function set(x){r.sel[k]=x;detail(Q,det)}
  if(k==='name'){askName(function(n){set({k:'name',e:nameLine(n),n:n,r:D.nameRep})});return}
  var P=k==='live'?D.places:topic(k).opts;function mk(o){return k==='live'?{k:'live',e:o.e,n:o.nm,r:D.liveRep}:{k:k,e:o.e,r:o.r}}
  if(det[k]){set(mk(det[k]));return}
  ask(topic(k).ask,P.map(function(o){return {t:o.j,v:o.j}}),function(t){var o=best(P,clean(t),true);return o?o.j:undefined},function(j){set(mk(P.filter(function(o){return o.j===j})[0]))})}
 function askName(cb){ask(topic('name').ask,D.names.map(function(n){return {t:n.n,v:n.n}}),self.nameOf,function(v){if(typeof v==='string'){cb(v);return}if(v.ok){cb(v.n);return}
   ask(D.say.name.replace('%s',v.n),[{t:D.row.ok,v:1},{t:D.row.ng,v:2}],function(t){t=clean(t);var no=/ちがう|違う|違い|ちがい|いや|ううん|だめ/.test(t),y=/うん|それ|はい|いい|そう|ok/i.test(t);return no?2:y?1:undefined},function(a){if(a===1)cb(v.n);else askName(cb)},1)},1)}
 function made(){var r=R,L=[];ORDER.forEach(function(k){if(k==='from'){if(r.sel.live)L.push({k:'from',e:D.frm.e,r:D.frm.r})}else if(r.sel[k])L.push(r.sel[k])});say1(L)}

 /* ---------- ②1文ずつ声に出す ---------- */
 function say1(L){var r=R;r.L=L;r.S.turns=L.map(function(x){return {npc:x.k==='from'?D.frm.lead:topic(x.k).lead,npcJp:'',cue:x.e,cueJp:'',slow:[D.again,D.again],nm:x.n}});
  ja(D.say.go,function(){r.done=function(){r.done=null;if(r.keep)bye();else keep()};run()})}
 function run(){msgText.removeAttribute('lang');G.ti=0;G.tries=0;npcTurn()}

 /* ---------- ③ノートに書く ---------- */
 function keep(){var r=R;r.S.turns=[];clearPanel();ask(D.say.save,[{t:D.row.keep,v:'yes'},{t:D.row.skip,v:'no'},{t:D.row.remake,v:'new'}],self.keepOf,function(v){
   if(v==='new'){begin();return}if(v==='no'){ja(D.say.no,bye);return}
   if(!self.put(r.L)){ja(D.say.full,bye);return}write(r.L,function(){ja(D.say.yes,bye)})})}
 self.keepOf=function(t){t=clean(t);var w=/作りなお|作り直|つくりなお|やりなお|やり直|変え/.test(t),n=/やめ|いらない|書かない|残さない|いや|ううん|だいじょうぶ|大丈夫/.test(t),y=/書いて|書いと|書く|書こう|残し|残す|お願い|おねがい|うん|はい|入れて|入れと/.test(t);return (w?1:0)+(n?1:0)+(y?1:0)!==1?undefined:w?'new':n?'no':'yes'};
 function bye(){var r=R,c=r.cb;later(500,function(){if(R!==r||!on())return;R=null;W=null;if(c)c();else showMap()})}

 /* ノートの紙。1行ずつ書かれて出て、キングの背中(リュック)へ入る。押すと、すぐ次へ */
 function css(){if($('si1229css'))return;var s=el('style');s.id='si1229css';s.textContent=
  '.dqbox.si29 .dq{min-height:48px;font-size:19px;padding:6px 6px 6px 30px;line-height:1.25}.dqbox.si29.v .dq{min-height:40px;padding-top:3px;padding-bottom:3px}'+
  '.sfnote{position:relative;box-sizing:border-box;background:#fffaf0;color:#1d2a4d;border:3px solid #1d2a4d;border-radius:6px;padding:14px 14px 14px 40px;font-weight:800;font-size:22px;line-height:1.35}'+
  '.sfnote:before{content:"";position:absolute;left:28px;top:0;bottom:0;width:2px;background:#e08a8a}.sfnote:after{content:"";position:absolute;left:9px;top:16px;bottom:16px;width:9px;background:repeating-linear-gradient(#1d2a4d 0 9px,transparent 9px 30px)}'+
  '.sfnote button,.sfnote p{display:block;width:100%;box-sizing:border-box;margin:0;padding:8px 2px;text-align:left;font:inherit;color:inherit;background:none;border:0;border-bottom:2px solid #b9c6de;overflow-wrap:anywhere}.sfnote button{cursor:pointer;min-height:46px}.sfnote button:focus-visible{outline:3px solid #2f7de1}.sfnote .on{background:#fff0a8}'+
  '.sfov{position:fixed;inset:0;z-index:70;background:rgba(10,16,34,.72);display:flex;align-items:center;justify-content:center;padding:16px;box-sizing:border-box}.sfov .sfnote{width:min(420px,100%);transition:transform .75s cubic-bezier(.5,0,.8,.4),opacity .75s;transform-origin:50% 50%}.sfov p{visibility:hidden}.sfov p.w{visibility:visible}.sfov{transition:background .5s}.sfov.go{background:rgba(10,16,34,0)}'+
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

 /* ---------- ④次の国 ---------- */
 self.meet=function(cb){var r=scene({id:'self_meet',bg:'calley',who:'Khalid',sp:'fr_doh',snd:'fr_oud',art:'fr_doh_meet'},cb),N=self.note()||[],H={},T=[],mid=['hobby','job','pet','trip'];N.forEach(function(x){H[x.k]=x});
  function turn(q,x){return {npc:q,npcJp:'',cue:x.e,cueJp:'',nm:x.n,rep:{n:x.r,jp:''}}}
  function free(q,o){return {npc:q,npcJp:'',cue:'',cueJp:'',opts:o.map(function(x,i){return {k:'o'+i,y:x.e,jp:'',rep:{n:x.r,jp:''}}})}}
  T.push(H.name?turn(topic('name').q,H.name):free(D.hello.q,D.hello.opts));
  if(H.live){T.push(turn(D.frm.q,{e:D.frm.e,r:D.frm.r}));T.push(turn(topic('live').q,H.live))}else T.push(free(D.frm.q,D.nofrom));
  /* 作った話題は全部聞く。作っていない話題も1つだけ聞く(ノートが空なら2つ)。答えは短い英文を2つから選べる */
  var no=mid.filter(function(k){return !H[k]}),ex=['pet','hobby','trip','job'].filter(function(k){return no.indexOf(k)>=0}).slice(0,mid.length===no.length?2:1);
  mid.forEach(function(k){if(H[k])T.push(turn(topic(k).q,H[k]));else if(ex.indexOf(k)>=0)T.push(free(topic(k).q,topic(k).no))});
  T.push(H.last?turn(topic('last').q,H.last):free(topic('last').q,D.nolast));
  r.S.turns=T;r.done=function(){r.done=null;if(!H.last){bye();return}later(300,function(){clearPanel();setMsg(D.bye,'Khalid');spSay=true;sayNpc(D.bye,.95,r.S.pitch,gd(function(){spSay=false;bye()}))})};
  later(700,run);return T.length};

 /* ---------- 本編の部品に足す所(この2つの場面の間だけ働く) ---------- */
 var a0=analyze;analyze=function(tk,h){var r=a0(tk,h);if(on()&&W&&W.S===G.scene&&W.ti===G.ti&&tk.length===W.n){   /* 1語だけ聞き直している間: その語が言えたら、文は言えたことにする */
   var i=W.q[0].i,ok=(r.words[i]&&r.words[i].ok)||a0([tk[i]],h).words[0].ok;if(ok){r.words.forEach(function(w){if(!w.ok)w.nm=1});r.n=r.okN=Math.max(1,r.okN);r.ratio=1;r.hflags=r.hflags.map(function(){return 'ok'});r.one=1}else{r.ratio=0;r.okN=0}}return r};
 var n0=nmFlags;nmFlags=function(tk){var f=n0(tk),T=on()&&G.scene.turns[G.ti],n=T&&T.nm;if(n)tk.forEach(function(t,i){if(nmW(t)===n)f[i]=1});return f};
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
 self.state=function(){return R?{id:R.o.id,ph:G.phase,ti:G.ti,n:G.scene.turns.length,pick:R.pick?{f:R.pick.finger,rec:!!R.pick.rec,rows:(R.pick.bs||[]).map(function(b){return b.textContent.replace('▶','')})}:null,word:W?W.q[0].t:'',L:R.L.map(function(x){return plain(x.e)})}:null};
 css();return self})();
try{window.SELFI=SELFI;SELFI.init()}catch(e){}
