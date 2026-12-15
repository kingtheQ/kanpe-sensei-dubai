/* ===== カールおじさんの突然登場(タスク167・2026-12-10 キング決定) =====
   ・タスク183: 「場面を進めた数」(carl_count.js の sc)でも現れる(失敗が少ない人にも。どちらか一方が目安に届けば次の移動で)。無声モードは従来どおり来ない。
   ・旧「ルル5回で合宿」(ヘルプを使い切ると強化合宿)の代わり。裏で数えた「ルルに発音させた回数」(carl_count.js)が目安(1回目5・以後4〜6)に届くと、
     次の「場所の移動」(地図で別の場所へ歩いたとき。onNode の歩きのあと)で、ドラクエの敵のように画面が切り替わってカールが現れる。
   ・登場のたびに同じテーマ(carl_theme.js の1か所)。老眼で読めないものを「読んでくれんか」と差し出す。
     ▶ 読む → タスク161の練習(文→単語→文＋ビフォーアフター・先生ルル・口の形)をそのまま使い、読む文だけ差しかえる(MTH.sent / MTH.words)。新しい練習の仕組みは作らない。
     ▶ あとで → 罰なし。行こうとしていた場所へそのまま入る。数えた回数はそのままなので、後の移動でまた来る。
   ・名前: はじめは「おじいさん」。3回目の遭遇で本人が名乗り、以後「カール」。遭遇スクリプトは3回分(手紙／チケット／伝言メモ)。4回目以降は3つを順に使い回す。
   ・この画面に出す言葉: カールの台詞と選択肢は英語(場面の台詞・選択肢を英語だけにする決まり)。話し手の札だけ日本語(既存の場面の札と同じ)。数・点数は出さない。
   ・タスク206: カールの声は voice_data.py の CARL(年配男性の Azure の声)。以前は表に行が無く端末の読み上げに落ちていた。
   ・タスク206: 背景は黒でなく、練習の画面と同じ場所(黒板の教室の絵)。「読む」を選ぶと、カールが手紙を渡し、先生ルルがその場に出てきて「一緒に読もう」と言う → 同じ背景のまま練習へ。
   ・この画面は tour/(161の練習の部品があるページ)だけで起きる。チェックモードの点検パネルから直接呼べる(carlTest)。 */
var CARL={
 dir:'assets/art/carl/',
 img:{base:'carl-base.png',offer:'carl-offer.png',smile:'carl-smile.png',surprise:'carl-surprise.png',dazed:'carl-dazed.png'},
 who:{anon:'おじいさん',named:'カール'},
 rate:.85,pitch:.7,          /* カールの声: 声そのものは voice_data.py の CARL(Azure)。rate=速さ。pitch は Azure が使えず端末の読み上げに落ちたときだけ効く */
 gapMs:700,                  /* 台詞を言い終えてから次の台詞までの間(タップで早送り) */
 choice:{read:"Sure! I'll read it.",later:'Sorry, maybe later.'},
 later:[['base','Oh, all right. Maybe next time.']],
 /* タスク206: 橋渡し(「読む」のあと)。カールが手紙を渡す → ルルがその場に出てきて「一緒に読もう」。{sp:'lulu'}=ルルの台詞(札は「ルル」・ルルの声) */
 bridge:[['offer','Thank you! Here you are.'],['offer','Let\'s read it together!',{sp:'lulu'}]],   /* タスク209: {sp:'lulu'}=「今の先生」の台詞(札・声・絵は mthTeacher()。未選択=ルル・先生チェンジ後=その先生) */
 luWho:'ルル',
 /* 台詞 = [顔, 英語, {name:1 = この台詞から名前の札にかわる}] */
 /* タスク209: 読む紙は「背景が分かる実在らしい紙」を3〜5文(paper=1文ずつの配列)。読み終えたあとのカールのお礼(thanks)は、紙の中身で具体的に助かったことを言って、人助けできた印象で締める。
    毎回ちがう種類の紙: 孫の手紙・航空券・ホテルのフロントのメモ(3回目で名乗る)→ 買い物リスト・ホテルのカード・薬局の紙・バスの時刻・友だちのはがき・食事の予約のメモ(4回目以降は順に使い回す)。
    電話番号は架空(555-01xx)・店やホテルの名前・個人名は紙に書かない(公開物)。item は紙の見た目(carl.css の lt-*)。 */
 scripts:[
  {item:'letter',
   meet:[['surprise','Oh! Hello there!'],['base',"Hmm... I can't read this letter. My eyes are too old."],['offer','Could you read it for me?']],
   paper:['Dear Grandpa, I drew a picture of you.','It is in the red box.','Please come to my school on Friday.','I will wait for you at the gate.','Love, your grandson.'],
   thanks:[['smile','Oh! A letter from my grandson!'],['smile','Friday, at his school gate. Now I can go and see him. You helped me so much!']]},
  {item:'ticket',
   meet:[['surprise',"Oh! It's you again!"],['base',"I have a ticket, but I can't read it."],['offer','Where do I go? Could you read it for me?']],
   paper:['Flight 214 to Lisbon.','Gate 12, seat 18A.','Boarding starts at 9:40.','The gate closes at 10:10.'],
   thanks:[['dazed','Gate 12... Or was it 20?'],['smile','Ha ha! Gate 12, seat 18A. Boarding at 9:40. Now I will not miss my flight. Thank you, my friend!']]},
  {item:'memo',
   meet:[['surprise','Oh! There you are!'],['base',"Someone gave me this note. I can't read it."],['offer','Would you read it for me?']],
   paper:['Good morning! You left your reading glasses at the front desk.','Please come and get them before noon.','The front desk phone number is 555-0142.','Have a nice day!'],
   thanks:[['dazed',"My reading glasses? ...Oh! That's why I can't read!"],['smile','Now I can go and get them before noon. You really helped me!'],['smile','Ha ha! By the way, my name is Carl. Nice to meet you!',{name:1}]]}],
 /* 4回目以降(名前が分かったあと): 6つを順に使い回す */
 again:[
  {item:'list',
   meet:[['surprise','Oh! Hello again!'],['base',"It's me, Carl. I can't read my shopping list."],['offer','Could you read it for me?']],
   paper:['Shopping list.','Two bottles of milk and a loaf of bread.','Six eggs and one lemon.','Some tea for my friend.','The shop closes at 6:00.'],
   thanks:[['smile','Milk, bread, eggs, and tea! Now I can do my shopping.'],['smile',"And the shop closes at six. I'm just in time. Thank you!"]]},
  {item:'card',
   meet:[['surprise','Oh! Hello again!'],['base',"It's me, Carl. I can't read my hotel card."],['offer','Could you read it for me?']],
   paper:['Welcome to your hotel.','The address is 24 Garden Street.','Your room number is 508.','The front desk phone number is 555-0178.','Breakfast is from 7:00 to 10:00.'],
   thanks:[['smile','Room 508! I forgot my room number again.'],['smile','Now I can go back to my hotel, and have breakfast tomorrow. Thank you so much!']]},
  {item:'rx',
   meet:[['surprise','Oh! Hello again!'],['base',"It's me, Carl. This paper is from the pharmacy. I can't read it."],['offer','Could you read it for me?']],
   paper:['Take one after breakfast.','Drink a glass of water.','Keep it in a cool, dry place.','Call the pharmacy if you have a question.','The pharmacy is open until 8:00.'],
   thanks:[['smile','After breakfast, with water. Now I know!'],['smile','I can take my medicine the right way. You are a big help!']]},
  {item:'bus',
   meet:[['surprise','Oh! Hello again!'],['base',"It's me, Carl. I can't read the bus time."],['offer','Could you read it for me?']],
   paper:['The number 7 bus leaves at 8:15.','It stops in front of the park.','The ride takes twenty minutes.','Get off at the museum.'],
   thanks:[['smile',"Number 7, at 8:15. I still have time!"],['smile','The museum, in twenty minutes. Thank you, my friend!']]},
  {item:'post',
   meet:[['surprise','Oh! Hello again!'],['base',"It's me, Carl. A postcard came, but I can't read it."],['offer','Could you read it for me?']],
   paper:['Dear Carl, thank you for the flowers.','They are on the kitchen table.','Come to dinner on Sunday at 6:00.','I will make your favorite soup.','See you soon!'],
   thanks:[['smile','Dinner on Sunday at six! How nice.'],['smile','And my favorite soup! Thank you for reading it for me!']]},
  {item:'resv',
   meet:[['surprise','Oh! Hello again!'],['base',"It's me, Carl. I found a note in my pocket."],['offer','Could you read it for me?']],
   paper:['Table for two at 7:00 tonight.','The restaurant is on the second floor.','Please show this paper at the door.','The restaurant phone number is 555-0166.'],
   thanks:[['smile','A table at 7:00! I almost forgot.'],['smile','Now I can go with my friend. You helped me so much!']]}]};
/* 読む文(sent)は、紙の文を続けた1本(お手本・重ね聞き・旧の部品が使う) */
CARL.scripts.concat(CARL.again).forEach(function(c){c.sent=c.paper.join(' ')});
var CE=null,CARL_RUN=null,CARL_MTH0=null;
/* 読む文 → 1語ずつの語(小文字・記号なし・同じ語は1回) */
function carlWords(s){var o=[];String(s).toLowerCase().replace(/[^a-z' ]+/g,' ').split(/\s+/).forEach(function(w){if(w&&o.indexOf(w)<0)o.push(w)});return o}
function carlScript(n){return n<CARL.scripts.length?CARL.scripts[n]:CARL.again[(n-CARL.scripts.length)%CARL.again.length]}
/* 遭遇できるページ・状態か(161の部品・合宿の場面があり、旅が始まっていて、賢者の広間でも合宿のタブでもない。声を出さないモードでは来ない) */
function carlReady(){
 try{return typeof mthEnter==='function'&&typeof gsReady==='function'&&!!PBY.camp&&!!DLG.camp_demo1&&(!!save.ticket||!!window.__CHK)&&MODE!=='sage'&&MODE!=='camp'&&!PREF.silent&&!G.camp&&!CE}catch(e){return false}}
/* onNode の歩きのあと(build.py の差しこみ)。現れたら true(行き先には、カールのあとで入る) */
function carlMove(id){if(!carlReady()||!carlDue()||!carlCityOk())return false;carlCityMark();carlMeet(carlSv().n,id);return true}   /* 210: 1つの都市で1回まで */
/* ---- 画面 ---- */
function carlImg(f){var i=new Image();i.alt='';i.draggable=false;i.src=CARL.dir+CARL.img[f];return i}
/* タスク206: 背景。練習の画面(mouth.js の mthTeach)と同じ黒板の教室の絵を、カールの画面にも敷く(黒い背景から明るい教室へ瞬間移動しないように)。
   複製元(強化合宿のフォニックス画面の絵)が無いときは何も敷かない(従来の暗い背景) */
function carlBackdrop(){
 try{var src=document.querySelector('#phoView .phostage > svg:not(#phoLips)');if(!src)return null;
  var bg=src.cloneNode(true);bg.removeAttribute('id');bg.setAttribute('class','ceBg');bg.setAttribute('aria-hidden','true');
  var bl=bg.querySelector('.lulu');if(bl&&bl.parentNode&&bl.parentNode.parentNode)bl.parentNode.parentNode.removeChild(bl.parentNode);
  return bg}catch(e){return null}}
/* ===== タスク232(BRIEF-222 14・キング 2026-12-14): 先生とカールを「頭の大きさ」でそろえる(全身の高さではそろえない)。白く空いた背景は元の場面の背景に ======
   頭 = 髪(帽子)の上端〜あご(先生の HEAD と同じ決め方。teacher_data.py)。カール 100粒(帽子の上 y=28〜あご y=128。足もと y=220・左右 52〜212・絵は256四方)。
   先生ルル(teacher-lulu-v1.png 84×87)は 40粒。先生チェンジ後の先生は TEACHER_NOW().hd。2人とも同じ床(窓の下から5%)に立つ */
var CARL232={head:100,top:28,foot:220,l:52,r:212,px:256,luHead:40,luW:84,luH:87,luR:.64};
/* タスク243(キング 2026-12-15「カールの場面でルルが大きすぎる」): 先生がルルのときだけ、ルルの頭 = カールの頭 × luR。
   カールは大人(キングと同じ大きさの人)として扱い、ルルは全場面の前向きのルルと同じ「キングの頭の0.64倍」(頭=上端〜あご。
   部屋・広い場面の前向きのルル room-lulu-idle / wide-lulu-idle の測り値 0.643)。以前は先生と同じ 1.00倍で、ルルがカールと同じ大きさだった。
   先生30人(大人)は今までどおり 1.00倍 */
function carlFitCalc(W,H,t,lu){   /* 窓の大きさ(W,H)・先生の絵 t={w,h,hd}・lu=先生が出ているか → 置き場(px)。ブラウザ不要の計算だけ(恒常テストが全都市・全先生で使う) */
 var C=CARL232,rl=t.lulu?C.luR:1,tw=t.w/t.hd*rl,th=t.h/t.hd*rl,fl=Math.round(H*.05);
 var hh=Math.min(W*.21,(H*.9-fl)/Math.max((C.foot-C.top)/C.head,th),W*.89/(tw+(C.r-C.l)/C.head));
 var k=hh/C.head,fs=C.px*k,o={hh:hh,floor:fl,fig:{w:fs,h:fs,bottom:fl-(C.px-C.foot)*k},lu:{w:t.w*hh*rl/t.hd,h:t.h*hh*rl/t.hd,left:W*.04,bottom:fl}};
 o.fig.left=lu?W-W*.04-C.r*k:(W-fs)/2-((C.l+C.r)/2-C.px/2)*k;o.teachHead=t.hd*o.lu.h/t.h;o.carlHead=C.head*k;return o}
function carlTeachArt(){var T=mthTeacher(),hd=0;try{var t=typeof window.TEACHER_NOW==='function'?window.TEACHER_NOW():null;if(t&&+t.hd>0)hd=+t.hd}catch(e){}
 return {img:T.img,hd:hd||(T.lulu?CARL232.luHead:0),lulu:!hd&&!!T.lulu}}
function carlFit(){
 if(!CE||!CE.ui||!CE.ui.win)return;var ui=CE.ui,win=ui.win,W=win.clientWidth,H=win.clientHeight,im=ui.lim;if(!W||!H)return;
 var t={w:(im&&im.naturalWidth)||CARL232.luW,h:(im&&im.naturalHeight)||CARL232.luH};t.hd=ui.thd||t.h*.49;t.lulu=!!ui.tlu;   /* 頭の高さが表に無い先生(今は無い)は、絵の高さの0.49(30人の平均) */
 var o=carlFitCalc(W,H,t,win.classList.contains('lu'));win.classList.add('fit232');
 var f=ui.fig.style;f.width=o.fig.w+'px';f.height=o.fig.h+'px';f.left=o.fig.left+'px';f.bottom=o.fig.bottom+'px';
 var l=ui.lu.style;l.width=o.lu.w+'px';l.height=o.lu.h+'px';l.left=o.lu.left+'px';l.bottom=o.lu.bottom+'px';CE.fit=o;return o}
/* 元の場面の背景: 行こうとしていた場所(dest)の場面の絵(ART の bg)。場所が学校・絵の無い場面・行き先なし(チェックモード)なら、その都市の学校の絵(208)。
   どちらも無いページは、今までの教室の絵(タスク206) */
function carlBgFor(dest){
 try{var pl=dest&&typeof PBY!=='undefined'?PBY[dest]:null;
  if(pl&&typeof artIdFor==='function'&&typeof ART!=='undefined'){
   var cand=[];if(pl.hub)cand.push({id:pl.id,vid:null,pl:pl,d:{who:''},hub:true,ctx:{bg:pl.hubBg||'room'}});
   (pl.v||[]).forEach(function(v){var d=typeof DLG!=='undefined'?DLG[v]:null;if(!d)return;cand.push({id:pl.id,vid:v,pl:pl,d:d});
    if(d.story&&typeof ctxAt==='function'){try{var x=ctxAt(d,0),d2={};for(var k in d)d2[k]=d[k];if(x&&x.bg)d2.bg=x.bg;cand.push({id:pl.id,vid:v,pl:pl,d:d2,ctx:x})}catch(e){}}});   /* 物語の場面は1行目の背景 */
   for(var i=0;i<cand.length;i++){var a=null;try{a=artIdFor(cand[i])}catch(e){a=null}if(a&&ART[a]&&ART[a].bg)return {src:ARTBASE+ART[a].bg,kind:'scene',art:a}}}
  if(typeof SCH208!=='undefined'&&SCH208.bg){var b=SCH208.bg();if(b)return {src:b,kind:'school'}}}catch(e){}
 return null}
function carlBuild(dest){
 var o=document.getElementById('carlEnc');if(o&&o.parentNode)o.parentNode.removeChild(o);
 var r=el('div','');r.id='carlEnc';r.setAttribute('role','dialog');r.setAttribute('aria-label','encounter');
 var inn=el('div','ceIn'),win=el('div','ceWin'),fig=el('div','ceFig'),say=el('div','ceSay'),who=el('span','who',''),p=el('p','en',''),nx=el('span','nx','▼'),opts=el('div','ceOpts');
 Object.keys(CARL.img).forEach(function(k){var im=carlImg(k);im.setAttribute('data-f',k);fig.appendChild(im)});
 var bg2=carlBgFor(dest),bd=null;
 if(bg2){bd=el('div','ceBg ceBg232');bd.setAttribute('aria-hidden','true');bd.setAttribute('data-kind',bg2.kind);bd.style.backgroundImage='url("'+bg2.src+'")';win.appendChild(bd)}   /* タスク232: 元の場面の背景 */
 else{bd=carlBackdrop();if(bd)win.appendChild(bd)}
 var TA=carlTeachArt(),lu=el('div','ceLu');lu.setAttribute('aria-hidden','true');var lim=new Image();lim.alt='';lim.draggable=false;lim.onload=function(){if(CE&&CE.ui&&CE.ui.lim===lim)carlFit()};lim.src=TA.img;lu.appendChild(lim);   /* 先生ルル(練習の画面と同じ絵)。橋渡しで出てくる */
 win.appendChild(lu);win.appendChild(fig);say.appendChild(who);say.appendChild(p);say.appendChild(nx);opts.hidden=true;
 var bot=el('div','ceBot');bot.appendChild(say);bot.appendChild(opts);   /* タスク200: 会話枠(say)は下の固定位置。選択肢(opts)はその上に重ねて出す(枠は動かさない) */
 inn.appendChild(win);inn.appendChild(bot);r.appendChild(inn);
 var bars=el('div','ceBars');for(var i=0;i<8;i++){var b=el('i','');b.style.animationDelay=(i*40)+'ms';b.style.transformOrigin=i%2?'right':'left';bars.appendChild(b)}r.appendChild(bars);document.body.appendChild(r);
 return {root:r,fig:fig,say:say,who:who,p:p,nx:nx,opts:opts,lu:lu,bd:!!bd,win:win,lim:lim,thd:TA.hd,tlu:TA.lulu,bgk:bg2?bg2.kind:(bd?'class':'')}}
function carlFace(f){if(!CE)return;CE.face=f;[].forEach.call(CE.ui.fig.children,function(im){im.classList.toggle('on',im.getAttribute('data-f')===f)});
 CE.ui.fig.classList.remove('pop');void CE.ui.fig.offsetWidth;CE.ui.fig.classList.add('pop')}
function carlWho(){var c=carlSv();return c.named?CARL.who.named:CARL.who.anon}
/* 台詞を順に。各台詞は文字を出してカールの声で読み、言い終えて少し待つかタップで次へ */
function carlLines(list,done){
 var tok=CE.tok=(CE.tok||0)+1;
 (function step(i){
  if(!CE||CE.tok!==tok)return;
  if(i>=list.length){CE.ui.nx.classList.remove('on');CE.tap=null;done();return}
  var L=list[i],moved=false;
  if(L[2]&&L[2].name){var c=carlSv();c.named=1;storeSave()}
  var lulu=!!(L[2]&&L[2].sp==='lulu');
  carlFace(L[0]);var T=mthTeacher();CE.ui.who.textContent=lulu?T.name:carlWho();CE.ui.p.textContent=L[1];CE.ui.nx.classList.remove('on');CE.log.push({f:L[0],t:L[1],who:CE.ui.who.textContent,sp:lulu?'lulu':'carl'});
  if(lulu)carlLuShow();
  function go(){if(moved||!CE||CE.tok!==tok)return;moved=true;clearTimeout(CE.tm);CE.tap=null;stopSay();step(i+1)}
  CE.tap=go;   /* 読み上げ中でもタップで次へ */
  say(L[1],lulu?T.rate:CARL.rate,lulu?1.35:CARL.pitch,function(){if(!CE||CE.tok!==tok||moved)return;CE.ui.nx.classList.add('on');CE.tm=setTimeout(go,CARL.gapMs)},lulu?T.sp:'carl')})(0)}
/* 先生ルルがその場に出てくる(合図のチャイムは1回だけ。そのあとの練習の画面では鳴らさない) */
function carlLuShow(){
 if(!CE||CE.ui.lu.classList.contains('on'))return;
 CE.ui.lu.classList.add('on');CE.ui.lu.parentNode.classList.add('lu');CE.lulu=1;carlFit();
 if(!CE.after&&typeof carlTeachChime==='function'){carlTeachChime();CE.chimed=1}}
/* ▶ の選択(世界マップの搭乗ゲートと同じ: 1つの二重枠・選んでいる行だけ ▶ が点滅・最初は先頭)。英文だけを出す(読み上げない・タスク240) */
function carlChoose(){
 var box=CE.ui.opts;box.textContent='';box.hidden=false;var btns=[],cur=0;
 function sel(i){cur=i;btns.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 [['read',CARL.choice.read],['later',CARL.choice.later]].forEach(function(q,i){
  var b=el('button','ceOpt');b.type='button';b.setAttribute('data-k',q[0]);b.appendChild(el('span','cur','▶'));b.appendChild(el('span','nm',q[1]));
  ['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})});
  b.addEventListener('click',function(){if(CE.picked)return;CE.picked=q[0];stopSay();btns.forEach(function(x){x.disabled=true});carlSaid(q[0],function(){if(q[0]==='read')carlRead();else carlLater()})});
  btns.push(b);box.appendChild(b)});
 box.onkeydown=function(e){if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();var n=(cur+1)%btns.length;sel(n);btns[n].focus({preventScroll:true})}};
 sel(0);
 /* タスク240: 選択肢は文字だけ(読み上げない)。選んだあと、選んだ文だけをキングの声で言う(carlSaid) */}
function carlSaid(k,cb){var t=k==='read'?CARL.choice.read:CARL.choice.later,done=false;function go(){if(done)return;done=true;cb()}say(t,1,1,go,'king');setTimeout(go,t.length*85+2200)}
/* 遭遇の始まり: 地図の音を止め、テーマを鳴らし、黒い帯が閉じて(約0.5秒)、驚いた顔で現れる */
function carlMeet(n,dest){
 var sc=carlScript(n);
 G.sid++;clearTimers();stopSay();try{Snd.go(null)}catch(e){}
 CE={n:n,sc:sc,dest:dest||null,ui:carlBuild(dest),log:[],tok:0,picked:null,t0:Date.now()};carlFit();
 G.view='carl';
 var ui=CE.ui;ui.root.classList.add('flash');ui.say.hidden=true;
 ui.say.addEventListener('click',function(){if(CE&&CE.tap)CE.tap()});
 ui.root.querySelector('.ceWin').addEventListener('click',function(){if(CE&&CE.tap)CE.tap()});
 CE.theme=carlTheme();
 setTimeout(function(){if(!CE||CE.sc!==sc)return;ui.root.classList.remove('flash');ui.root.classList.add('on');ui.say.hidden=false;
  carlLines(sc.meet,carlChoose)},560)}
/* fade=true(練習へ進むとき): 下に練習の画面ができるあいだ、カールの画面をゆっくり消す(背景が同じなので、場面が切りかわった感じが出ない) */
function carlClose(fade){var c=CE;CE=null;if(c&&c.tm)clearTimeout(c.tm);stopSay();var r=document.getElementById('carlEnc');
 if(r&&r.parentNode){if(fade){r.classList.add('out');setTimeout(function(){if(r.parentNode)r.parentNode.removeChild(r)},450)}else r.parentNode.removeChild(r)}
 if(G.view==='carl')G.view='map';return c}
/* 行こうとしていた場所へ(チェックモードから直接呼んだときは地図へ) */
function carlGo(dest){if(dest&&PBY[dest]){G.view='map';enterPlace(dest)}else showMap()}
/* ▶ あとで: 罰なし。数えた回数はそのまま(後の移動でまた来る) */
function carlLater(){CE.ui.opts.hidden=true;carlLines(CARL.later,function(){var c=carlClose();carlGo(c&&c.dest)})}
/* ▶ 読む: 161の練習へ。読む文だけ差しかえる(GO の画面の黒板の文も、この文になる) */
function carlRead(){
 CE.ui.opts.hidden=true;
 carlLines(CARL.bridge,function(){
  var chimed=CE.chimed,c=carlClose(true),sc=c.sc;
  CARL_RUN={n:c.n,sc:sc,dest:c.dest,chimed:chimed?1:0};carlMth(sc);
  mthEnter(function(){G.view='map';startVid(PBY.camp,'camp_demo1',null)})})}
function carlMth(sc){carlFont();if(!CARL_MTH0)CARL_MTH0={sent:MTH.sent,words:MTH.words.slice(),paper:MTH.paper};
 if(sc){MTH.paper=sc.paper.slice();MTH.sent=sc.sent;MTH.words=carlWords(sc.sent)}else{MTH.paper=CARL_MTH0.paper;MTH.sent=CARL_MTH0.sent;MTH.words=CARL_MTH0.words.slice()}}
/* 読み終わり(161 の聞き比べの OK): クリア音 → 地図 → カールが喜ぶ → 行き先へ */
function carlDone(){
 var r=CARL_RUN;CARL_RUN=null;if(!r){showMap();return}
 var c=carlSv();c.n=Math.max(c.n,r.n+1);c.lu=0;c.th=carlTh(c.n);c.sc=0;c.sth=carlSth(c.n);storeSave();
 showMap();try{Snd.go(null)}catch(e){}
 CE={n:r.n,sc:r.sc,dest:r.dest,ui:carlBuild(r.dest),log:[],tok:0,picked:'read',t0:Date.now(),after:1};G.view='carl';
 var ui=CE.ui;ui.root.classList.add('on');ui.lu.classList.add('on');ui.lu.parentNode.classList.add('lu');carlFit();   /* ルルは練習のあともその場にいる */
 ui.say.addEventListener('click',function(){if(CE&&CE.tap)CE.tap()});
 ui.root.querySelector('.ceWin').addEventListener('click',function(){if(CE&&CE.tap)CE.tap()});
 carlLines(r.sc.thanks,function(){var e=carlClose();carlGo(e&&e.dest)})}
/* 161 の部品への差しこみ(161 のファイルは変えない。ここで包む) */
/* ---- タスク200: 先生ルルの登場の音・手紙の見た目(161の部品は変えず、ここで包む) ---- */
var CARL_FONT_ON=0;
/* 手紙の書体(手書き風。Google Fonts は他の書体と同じ読み込み方。読めなければ明朝系のセリフ体になる) */
function carlFont(){if(CARL_FONT_ON)return;CARL_FONT_ON=1;try{var l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Zen+Kurenaido&display=swap';document.head.appendChild(l)}catch(e){}}
/* 手紙の枠: カンペ(発音する文)の縦長の白いカードではなく、横長の便箋(手紙・チケット・メモで紙の色がかわる) */
function carlLetterCard(){
 var c=GS&&GS.mtCard;if(!c||!CARL_RUN)return;
 var it=(CARL_RUN.sc&&CARL_RUN.sc.item)||'letter',L=(MTH.paper&&MTH.paper.length)?MTH.paper:[c.textContent],n=L.join(' ').length;
 c.className='sent letter lt-'+it;c.textContent='';
 /* タスク209: 紙は3〜5文。1文ずつ行をかえて、長さに合わせて字の大きさを下げる(いちばん長い紙でも画面に収まり、大きく読める) */
 /* タスク217: 字はくっきりした丸ゴシックの太字で、前より大きく(前は手書き風の細い字 30/25/23/21px) */
 var pa=el('div','lp'),tx=el('div','lt ms');tx.style.fontSize=(n<=75?34:n<=105?30:n<=135?27:25)+'px';
 L.forEach(function(t){tx.appendChild(el('div','ls',t))});pa.appendChild(tx);
 pa.appendChild(el('i','lstamp'));pa.appendChild(el('i','lseal'));
 /* タスク217: 紙の種類がひと目で分かる印(左上の札=絵＋実物の紙に印刷してある英語の見出し。読む文ではない)。チケット・バスは切り取り線の半券 */
 var lk=CARL_LOOK[it]||CARL_LOOK.letter,tg=el('div','ltag');tg.setAttribute('aria-hidden','true');tg.appendChild(el('span','lic',lk[0]));if(lk[1])tg.appendChild(el('span','lnm',lk[1]));pa.appendChild(tg);
 if(lk[2]){var sb=el('div','lstub');sb.setAttribute('aria-hidden','true');sb.appendChild(el('span','lic',lk[2]));pa.appendChild(sb)}
 c.appendChild(pa);var sv=document.getElementById('sceneView');if(sv)sv.classList.add('mtLetter');
 carlFitCard(pa,tx)}
/* タスク209: 小さい画面(360×640 など)でも、紙が先生の頭に重ならないよう、収まるまで字を1pxずつ下げる(最小17px。紙の高さは文の数と画面の高さで変わる)。217: 最小18px */
function carlFitCard(pa,tx){
 try{var t=document.getElementById('mtTch')||document.getElementById('gsLulu');if(!t)return;
  var fs=parseFloat(tx.style.fontSize)||21;
  for(var i=0;i<18&&fs>18;i++){var top=t.getBoundingClientRect().top,bt=pa.getBoundingClientRect().bottom;if(!top||bt<=top-4)break;fs--;tx.style.fontSize=fs+'px'}
  CARL_FIT=fs}catch(e){}}
var CARL_FIT=0;
/* タスク217(キング 2026-12-14「紙が何なのか分かりづらい」): 紙の種類ごとの印 [絵, 見出し(実物の紙に印刷してある英語。空=見出しなし), 半券の絵(空=半券なし)]。見た目は carl.css の lt-* */
/* タスク235(キング 2026-12-14「全種類に種類の見出しを」): 見出しのなかった手紙・メモ・買い物リストにも英語の見出しを付けた(9種類すべてに絵＋見出し) */
var CARL_LOOK={letter:['✉️','LETTER'],ticket:['✈️','BOARDING PASS','✈️'],memo:['📌','MEMO'],list:['🛒','SHOPPING LIST'],card:['🏨','HOTEL'],rx:['💊','PHARMACY'],bus:['🚌','BUS','🚌'],post:['📮','POST CARD'],resv:['🍽️','RESERVATION']};
(function(){
 if(typeof gsEnd!=='function'||typeof mthOff!=='function'||typeof mthEnter!=='function')return;
 var end0=gsEnd,off0=mthOff,ent0=mthEnter;
 gsEnd=function(){if(!CARL_RUN||!GS||!GS.mth)return end0.apply(this,arguments);
  gsHi(null);G.phase='clear';Snd.jingle('clear');later(1600,carlDone)};
 /* 練習の画面を閉じたら(読み終わり・途中で ✕): 文を161の元に戻す。途中でやめたときは読んだことにならない(数えた回数はそのまま=後の移動でまた来る) */
 mthOff=function(){var r=off0.apply(this,arguments);CARL_RUN=null;carlMth(null);var sv=document.getElementById('sceneView');if(sv)sv.classList.remove('mtLetter');return r};
 mthEnter=function(go){if(!CARL_RUN)carlMth(null);return ent0.apply(this,arguments)};
 /* 手紙の読み(カールの練習)のときだけ: 文のカードを便箋に・単語のカードでは元に戻す */
 if(typeof mthCardSent==='function'&&typeof mthCardWord==='function'){
  var cs0=mthCardSent,cw0=mthCardWord;
  mthCardSent=function(){var r=cs0.apply(this,arguments);carlLetterCard();return r};
  mthCardWord=function(){var sv=document.getElementById('sceneView');if(sv)sv.classList.remove('mtLetter');return cw0.apply(this,arguments)}}
 /* 先生ルルが現れたとき、練習の画面ごとに1回だけ短い合図の音を鳴らす */
 if(typeof mthTeach==='function'){var te0=mthTeach;mthTeach=function(){var r=te0.apply(this,arguments);if(r&&CARL_RUN&&!CARL_RUN.chimed){CARL_RUN.chimed=1;carlTeachChime()}return r}}
})();
/* チェックモードの確認(点検パネル): k回目の遭遇をすぐ出す(k=0,1,2…)。名前の札は k に合わせる(3回目=名前不明から始まって名乗る) */
function carlTest(k){var c=carlSv();c.n=k;c.named=k>=CARL.scripts.length?1:0;storeSave();if(G.view!=='map')showMap();carlMeet(k,null)}
/* チェックモード: 次の移動で出るようにする(回数を目安まで進める) */
function carlArm(){var c=carlSv();c.lu=Math.max(c.lu,c.th);storeSave()}

try{window.addEventListener('resize',function(){if(CE)carlFit()})}catch(e){}   /* タスク232: 画面の向き・大きさが変わったら置き直す */
