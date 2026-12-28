/* ===== 世界一周編: 窓口フロー(タスク012→088→089) =====
   (前の旅のメモ・初回のみ) → 宣言(初回のみ) → はじめての人 → 地図とルール(win_route合体版) → (再訪の挨拶) → 値段 → 読み上げ確認 → 名前の確認 → 搭乗券(ticket_star だけ)
   タスク089: 宣言は「係員の短い導入→ルルのお手本→プレイヤーが文ごとに言う(マイク大)」。前の旅のメモは宣言と混ぜず win_memo に分ける。
   win_c2/c5/c7/c8・win_rec・win_rules・win_count のデータは消さず、1周目の流れからは行かない(2周目用)。2回目に窓口へ来たら、宣言・ルール・地図を飛ばして win_back の挨拶から値段へ。
   タスク130: 賢者の広間のあと、窓口の会話の前に「Round the World Desk」の1枚(win_desk: 背景 ticket-place-v1.png・決まりのカード)を挟む。
   流れ: 賢者 → win_desk → 窓口の会話(WSTEP) → 発券 → 羽田出発。win_desk は WSTEP に入れない(WSTEP の番号はセーブの step に入っているため、並びを変えない)。
   済んだ印は save.win.dk(新しい鍵を1つ足すだけ。古いセーブには無い)。古いセーブで窓口の途中(step>0・宣言済み・説明済み)の人には出さない。
   タスク088: 発券はスターに統一(1周目)。ow4/ow5・ticket_ow のデータは2周目用に残し、この流れからは行かない。
   設計の正本: docs/pm/deliverables/003・004・011。build.py が tour/index.html に差しこむ。 */
var WSTEP=['win_memo','win_decl','win_c1','win_route','win_back','win_price','win_rb','win_name','win_pass'];
var WSTEP_OLD=['win_decl','win_c1','win_c2','win_c5','win_c7','win_c8','win_route','win_rec','win_rules','win_count','win_price','win_rb','win_name','win_pass'];   /* 089より前のセーブの step(番号)を読みかえる用 */
var ORD=['','first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth','thirteenth','fourteenth','fifteenth','sixteenth','seventeenth','eighteenth','nineteenth','twentieth','twenty first','twenty second','twenty third','twenty fourth','twenty fifth','twenty sixth','twenty seventh','twenty eighth','twenty ninth','thirtieth','thirty first'];
var WSTOP={a:1,an:1,the:1,to:1,of:1,'in':1,on:1,at:1,and:1,or:1,'for':1,'with':1,from:1,as:1,is:1,am:1,are:1,be:1,it:1,that:1,'this':1,my:1,your:1,our:1,so:1};
/* カンペの強調(＊): 冠詞・前置詞などのほかを太字にする(data 側の star() と同じ規則) */
function wst(s){return s.split(' ').map(function(tok){var m=/^([^A-Za-z0-9]*)(.*?[A-Za-z0-9])([^A-Za-z0-9]*)$/.exec(tok);if(!m||WSTOP[m[2].toLowerCase()])return tok;return m[1]+'*'+m[2]+'*'+m[3]}).join(' ')}

/* ---- 次の旅のメモ(はじめからでも消えない別のキー。端末の中だけ) ---- */
var MEMOKEY='kanpe-tour-memo-v1';
function memoLoad(){try{var a=JSON.parse(localStorage.getItem(MEMOKEY)||'[]');return Array.isArray(a)?a.filter(function(x){return typeof x==='string'&&x.length<40}).slice(0,12):[]}catch(e){return[]}}
function winMemo(en){var a=memoLoad();if(a.indexOf(en)<0)a.push(en);try{localStorage.setItem(MEMOKEY,JSON.stringify(a))}catch(e){}}

/* ---- 状態: save.win = {step, m:{場面:{t,why}}, cont, pick, done, ver:2, dd:宣言済み, rr:ルール・地図の説明済み, vis:窓口に来た回数, rrv:説明したときの回数, bk:再訪の挨拶済み} ---- */
function winMigrate(W){
 if(W.ver===2)return;
 var nm=WSTEP_OLD[W.step]||WSTEP_OLD[0],oi=WSTEP_OLD.indexOf(nm),ni=-1,rv=WSTEP_OLD.indexOf('win_route');
 for(var j=oi;j<WSTEP_OLD.length&&ni<0;j++)ni=WSTEP.indexOf(WSTEP_OLD[j]);
 W.step=ni<0?0:ni;W.ver=2;if(oi>0)W.dd=1;if(oi>rv){W.rr=1;W.rrv=1}}
function winStart(){
 var W=save.win,old=W;if(!W||typeof W!=='object'||W.done){W=save.win={step:0,m:{},cont:5,pick:null,ver:2,vis:0,dd:(old&&old.dd)?1:0,dk:(old&&old.dk)?1:0,rr:(old&&old.rr)?1:0,rrv:(old&&old.rrv)||0}}
 if(!W.m||typeof W.m!=='object')W.m={};if(typeof W.step!=='number'||W.step<0||W.step>=WSTEP.length)W.step=0;
 winMigrate(W);W.vis=(W.vis||0)+1;
 if(W.rr&&W.vis>(W.rrv||0)&&!W.bk&&W.step>WSTEP.indexOf('win_back'))W.gh=1;   /* 説明のあと、値段などへ進んだ状態で出た人も、戻ったら挨拶から */
 storeSave();winRun()}
function winVid(k){
 /* 088: 券はスター。save.win.pick が ow でも(古いセーブ・点検モード)、ここで無視する。
    188: 賢者のところでプレイヤーが選んだ券(save.win.tk)だけを見る。ow は oneworld Explorer の5大陸(ow5。値段・読み上げ・券の会話は既存のデータ) */
 var ow=tkNow()==='ow';
 if(k==='win_route')return ow?'win_route_ow':'win_route';
 if(k==='win_price')return ow?'win_price_ow5':'win_price_star';if(k==='win_rb')return ow?'win_rb_ow5':'win_rb_star';if(k==='win_pass')return ow?'ticket_ow':'ticket_star';return k}
/* 089: 済んだ部分は飛ばす。前の旅のメモは中身があるときだけ。再訪の挨拶は「説明したのとは別の回に来たとき」だけ */
function winSkip(W,k){
 if(k==='win_memo')return (!!W.dd&&W.step>0)||!!W.mm||!winMemoBuild();   /* 2026-12-21: 誓いは賢者の広間で先に読む(dd=1・step 0)ので、前の旅のメモは窓口に来たときに1回(mm) */
 if(k==='win_decl')return !!W.dd;
 if(k==='win_c1')return true;   /* 188: 窓口は取引とルート数えだけ。はじめての人の相談(win_c1)は通常の流れから外した(データは残す・チェックモードで見られる) */
 if(k==='win_route')return !!W.rr;
 if(k==='win_price')return !window.__CHK;   /* 2026-12-21(羽田の短縮 候補2・キング決定): 値段は券の中身の確認(win_rb)の1つ目で言う。値段だけの往復は通常の流れから外した(データは残す・チェックモードで見られる) */
 if(k==='win_back')return !(W.rr&&(W.vis||0)>(W.rrv||0)&&!W.bk);
 return false}
function winRun(){
 var W=save.win;
 if(pickDue()&&!window.__CHK){startVid(PBY.ticket,'win_explain','win');return}   /* 2026-12-21(キング決定): 券はチケットセンターで選ぶ。世界一周航空券の説明(win_explain)を聞いた最後に「どっちにしますか？」(pickRun) */
 if(deskDue(W)){winDesk();return}   /* タスク130: 窓口の会話の前に、デスクの1枚(初回だけ) */
 if(W.gh===1&&!W.bk){W.bk=1;W.gh=2;storeSave();startVid(PBY.ticket,'win_back','win');return}   /* 挨拶だけ。終わったら同じ段にもどる */
 while(WSTEP[W.step]&&winSkip(W,WSTEP[W.step]))W.step++;
 var k=WSTEP[W.step];if(!k){showMap();return}
 if(k==='win_decl'&&voiceNeedConsent()){winConsent();return}
 /* 宣言の直前に、声を送ってよいかを一度だけ聞く(013 3-3) */
 if(k==='win_rec')winRecBuild();
 if(k==='win_back'){W.bk=1;storeSave()}
 if(k==='win_memo'){W.mm=1;storeSave()}
 var vid=winVid(k),pl=PBY.ticket;
 if(k==='win_pass'){var tk=tkNow();save.ticket=tk;W.pick=tk;W.done=1;storeSave();
  if(window.__CHK){startVid(pl,vid,'hub');return}   /* チェックモードは ticket_star の会話を従来どおり見られる */
  ticketSilent(pl,vid);return}   /* タスク180: 通常の流れでは ticket_star の会話(5往復)を飛ばし、場面の終わりの処理だけ行う */
 startVid(pl,vid,'win')}
/* タスク180: ticket_star の会話を飛ばして「場面が終わった」処理だけ行う。券(setTicket)・費用の記録(note の ticket)・見たしるし(save.seen)・搭乗券の束(bundle)・羽田への切りかえは、
   会話を遊んだときと同じ finishScene を通るので変わらない。羽田のチェックインで搭乗券をもらうのは hnd_checkin_star(従来どおり) */
function ticketSilent(pl,vid){
 vid=vid==='ticket_ow'?'ticket_ow':'ticket_star';var d=DLG[vid];G.sid++;clearTimers();stopSay();
 G.scene={id:pl.id,vid:vid,pl:pl,d:d,turns:[],words:d.words,pitch:1,from:'hub',anim:null,lastSp:null,tables:null};
 finishScene()}
function winAfter(S){var W=save.win,k=WSTEP[W.step];
 if(S&&S.d&&S.d.crys){var cc=G.evCont;G.evCont=null;if(cc)cc();else showMap();return}   /* 未来の声の水晶: 日本語のあとの英語の宣言(写し)。窓口の段(W.step・W.dd)は進めない */
 if(W.gh===2){W.gh=0;storeSave();winRun();return}
 if(S&&S.vid==='sage_decl'){W.dd=1;W.od=1;storeSave();oathDone1221();return}   /* 2026-12-21: 賢者の広間の旅立ちの誓いのあと → チケットセンターへ(窓口の段 W.step は進めない) */
 if(S&&S.vid==='win_explain'){W.ex=1;storeSave();pickRun(S);return}   /* 2026-12-21: 説明の最後に券を選ぶ */

 if(k==='win_decl')W.dd=1;
 if(k==='win_route'){W.rr=1;W.rrv=W.vis||1}
 W.step++;storeSave();winRun()}

/* ---- 世界一周デスク(タスク130): 賢者のあと・窓口の会話の前の1枚。HIS 世界一周旅行デスク(実在の窓口)がモデル。
   背景は ticket-place-v1.png(ART.deskrtw)。画面は英語だけ。決まりの数字は088の確定値(window_data.py の desk_rows。ビルドが DESKROWS に入れる)。
   終わりは ▶ Next の1つだけ。押すと save.win.dk=1 を残して、窓口の会話(winRun)へ進む。途中で閉じたら、次に来たときまた出る。 ---- */
var DESKROWS=/*DESKROWS*/[],DESKET=/*DESKET*/'';
/* 出す人: 窓口の最初の段(step 0)で、宣言・説明がまだの人だけ。古いセーブで途中の人・済んだ人には出さない */
function deskDue(W){return !!window.__CHK&&!W.dk&&!(W.step>0||W.dd||W.rr)}   /* 188: 決まりのカードは、ルールを旅の途中(初めて効く場面)へ移したので通常の流れから外した。チェックモードだけ */
function winDesk(){
 DLG.win_desk=DLG.win_desk||{who:'',story:0,bg:'rtdesk',sp:'',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'',lines:[],words:[],win:1,auto:1,hook:'desk'};
 startVid(PBY.ticket,'win_desk','win')}
function deskScene(S){
 applyCtx({bg:'rtdesk',who:'',sp:'',hero:'blue',lulu:'plain',gold:0});
 setMsgInstant('Round the World Desk','');spSay=false;clearPanel();G.phase='desk';
 var card=el('div','vcons vdesk');   /* 題は上のメッセージ枠に出す(カードには重ねて出さない。小さい画面で下まで収める) */
 var ol=el('ol','');DESKROWS.forEach(function(t){ol.appendChild(el('li','',t))});card.appendChild(ol);
 if(DESKET)card.appendChild(el('p','vet',DESKET));
 panel.appendChild(card);
 var box=el('div','dqbox'),b=el('button','dq sel');b.type='button';b.appendChild(el('span','cur','▶'));b.appendChild(el('span','','Next'));box.appendChild(b);panel.appendChild(box);
 var used=false;b.addEventListener('click',function(){if(used||G.phase!=='desk')return;used=true;var W=save.win;if(W){W.dk=1;storeSave()}winRun()})}

/* 同意の1枚: 賢者の見送りのあと、宣言の直前。ルルが紙をわたす。選んだら宣言へ進む */
function winConsent(){
 DLG.win_consent=DLG.win_consent||{who:'Lulu',story:0,bg:'tdesk',sp:'',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'',lines:[],words:[],win:1,auto:1,hook:'consent'};
 var sg=!!G.c1221;DLG.win_consent.bg=sg?'sage':'tdesk';DLG.win_consent.sage1221=sg?1:0;   /* 2026-12-21: 誓いを賢者の広間で読むときは、同意の1枚も広間で */
 startVid(sg?PBY.sage:PBY.ticket,'win_consent','win')}
function consentScene(S){
 var sg=!!G.c1221;applyCtx({bg:sg?'sage':'tdesk',who:'Lulu',sp:'lulu',hero:'blue',lulu:'plain',gold:0});
 var en='King, one question before we start.';setMsgInstant(en,'Lulu');spSay=false;say(en,.95,1.35);
 consentCard(function(){if(G.c1221){G.c1221=0;oathDecl1221();return}winRun()})}

/* 前の旅のメモ・苦手な音があれば、宣言とは別の短いやり取りにする(089。係員の1つの吹き出しは1文まで)。なければ false を返し、この段は飛ばす */
/* タスク223: 窓口のスタッフは日本語(文字+日本語の声)。キングの確認は短い英語。日本語訳(jp)は付けない(場面の ja=1) */
function winMemoBuild(){
 var mm=memoLoad(),nx=vLoad().next,k=nx&&nx.k?String(nx.k).slice(0,12):'',L=[];
 if(!mm.length&&!k)return false;
 L.push({n:'おかえりなさい。',jp:''},{y:wst("Thank you."),jp:'ありがとう。'});
 if(mm.length){
  L.push({n:'前回、'+mm.join('と')+'に行きたいと言っていましたね。',jp:''},{y:wst("Yes, I did."),jp:'はい、そうです。'});
  L.push({n:'次の旅のために、メモしておきました。',jp:''},{y:wst("Thank you."),jp:'ありがとう。'})}
 if(k){
  L.push({n:'前回は、「'+k+'」の音が少しむずかしかったですね。',jp:''},{y:wst("Yes, it was."),jp:'はい、そうでした。'});
  L.push({n:'旅の途中で、また会いましょう。',jp:''},{y:wst("Okay!"),jp:'はい！'})}
 DLG.win_memo={who:'Desk agent',story:1,bg:'tdesk',sp:'desk_rtw',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'The Round the World desk.',win:1,auto:1,words:[],lines:L,ja:1};
 return true}

/* 分かれ目(▶): 英文だけを出す(読み上げない・タスク240)。選んだ文だけ見本の音声で流し、そのまま言う */
function winOpts(T){
 G.phase='opts';clearPanel();clearInterval(G.typeTimer);msgText.textContent=npcHide()?'':T.npc;var S=G.scene,sid=G.sid;
 var box=el('div','dqbox'),bs=[];
 T.opts.forEach(function(o){var b=el('button','dq');b.type='button';b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',cueText(o.y)));
  b.addEventListener('click',function(){pickOpt(T,o)});box.appendChild(b);bs.push(b)});
 panel.appendChild(box);
 function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});
 sel(0);
 /* タスク240(キング 2026-12-15「選択肢は文字だけ見せ、1つずつ発音させない。選んだあとに選んだ文だけ発音する」): 読み上げない */}
function pickOpt(T,o){
 if(G.phase!=='opts')return;stopSay();var S=G.scene;
 S.pick=o.k;T.pk=o.k;T.cue=o.y;T.cueJp=o.jp;if(o.rep)T.rep=o.rep;
 winMark(S.vid,o);if(o.memo)winMemo(o.memo);
 pick240(T)}
function winMark(vid,o){
 var W=save.win;if(!W)return;if(!W.m)W.m={};delete W.m[vid];
 if(o.mt)W.m[vid]={t:o.mt,why:o.why||''};if(o.cont)W.cont=o.cont;if(o.tk)W.pick=o.tk;storeSave()}

/* おすすめ(088): 印の多い券の理由は聞いたうえで、最後はいつもスター。選ぶ分岐はなく、係員が「スターが合います」と寄せる */
function winRecBuild(){
 var W=save.win,m=W.m||{},cnt={star:0,ow:0},why={star:[],ow:[]};
 Object.keys(m).forEach(function(k){var x=m[k];if(cnt[x.t]!=null){cnt[x.t]++;if(x.why)why[x.t].push(x.why)}});
 var intro;
 if(cnt.star===0&&cnt.ow===0)intro="You are still deciding, so I recommend Star Alliance. The rules are simple, and it has the most routes.";
 else if(cnt.star>cnt.ow)intro="Let me look at your answers. "+why.star.slice(0,2).join(' ')+" So I recommend Star Alliance.";
 else intro="Let me look at your answers. "+why.ow.slice(0,1).join(' ')+" oneworld is a good ticket for another trip. But your route goes one way, around the world, and home. Star Alliance fits your route best, and its rules are simple.";
 DLG.win_rec={who:'Desk agent',story:1,bg:'tdesk',sp:'desk_rtw',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'The Round the World desk.',win:1,auto:1,words:[],
  ja:1,   /* タスク223: スタッフは日本語(英語の intro は使わない。流れの外=古いセーブだけが通る) */
  lines:[{n:(cnt.star===0&&cnt.ow===0)?'まだ迷っているなら、スターアライアンスがおすすめです。決まりが簡単です。':'お答えを見ました。あなたのルートには、スターアライアンスがいちばん合います。',jp:''},{y:wst("Thank you. That makes sense."),jp:'ありがとうございます。なるほど。'},
   {n:'スターアライアンスの券を用意しましょうか。',jp:''},
   {y:wst("Yes, please. I'll take Star Alliance."),jp:'はい、お願いします。スターアライアンスにします。'}]}}

/* ---- 宣言のマイク(タスク089): プレイヤーが話す番になったら、ステージの右下に大きいマイクのドット絵を出す。
   「ルルが言う → 大きなマイクが出る → プレイヤーが言う」を目で見て分かるように。きいている間は、はねる。次の画面(clearPanel)で消える。
   素材: PM が新しいドット絵を用意する。MICBIG_IMG にファイル名を入れると、それに差しかわる(空のあいだは、下の仮のドット絵) ---- */
var MICBIG_IMG='assets/art/mic-large-v1.png';   /* タスク090: PM作成の大きなマイク(240×240・透明PNG)。仮のドット絵(MICPIX)は、画像が読めないときの保険として残す */
var MICPIX=["...XXXXXX...","..XhggggggX.",".XhgXgXgXggX",".XgXgXgXgXgX",".XgggggggggX",".XgXgXgXgXgX",".XgggggggggX",".XmmmmmmmmmX","..XmmmmmmmX.","...XrrrrrX..","....XmmmX...","....XmmmX...","....XmmmX...","....XmmmX...","..XXXmmmXXX.",".XmmmmmmmmmX",".XXXXXXXXXXX"];
function declMicPix(box){var cv=document.createElement('canvas');cv.width=12;cv.height=17;var cx=cv.getContext('2d'),COL={X:'#3a2a1a',g:'#d8dce6',h:'#ffffff',m:'#8a8f9a',r:'#e8452c'};
 MICPIX.forEach(function(row,y){for(var x=0;x<row.length;x++){var c=COL[row.charAt(x)];if(c){cx.fillStyle=c;cx.fillRect(x,y,1,1)}}});box.appendChild(cv)}
function declMic(act){
 declMicOff();if(typeof MICFAB!=='undefined')return;   /* タスク211: 絵のマイク(#micFab)が同じ場所でボタンを兼ねるので、2つ目のマイクは出さない。下は MICFAB が無いときの保険 */
 var st=document.querySelector('#sceneView .stage');if(!st)return;
 var box=el('div','declmic');box.setAttribute('aria-hidden','true');
 if(MICBIG_IMG){var im=new Image();im.alt='';im.onerror=function(){if(im.parentNode){box.removeChild(im);declMicPix(box)}};im.src=MICBIG_IMG;box.appendChild(im)}
 else declMicPix(box);
 st.appendChild(box);G.dmic=box;
 function sync(){box.classList.toggle('on',act.classList.contains('down'))}
 try{var mo=new MutationObserver(sync);mo.observe(act,{attributes:true,attributeFilter:['class']});box._mo=mo}catch(e){}
 sync()}
function declMicOff(){var b=G.dmic;if(b){if(b._mo){try{b._mo.disconnect()}catch(e){}}if(b.parentNode)b.parentNode.removeChild(b)}G.dmic=null}

/* ---- 線を引く地図(窓口の壁。絵が使えないときの描き直し用): 1周目の実際のルート16区間(089) 羽田→ナイロビ→ドーハ→…→グアム→羽田。番号の札と数えるカウンターは、絵の側(art.js)と同じ ---- */
/* タスク134: 航路を自動で描くモンタージュの音。1区間(0.8秒)ごとに、低めのやわらかい2音。区間の数だけ、描く時間(art.js の D)に合わせて鳴らす */
function winRouteSound(a,b){try{var n=Math.max(0,(b|0)-(a|0));for(var i=0;i<n;i++)later(i*800+250,function(){try{Snd.fx('pen')}catch(e){}})}catch(e){}}
var WM=/*WMAP*/[];
var WP={tok:[139.8,35.5,'HANEDA',0,8],nbo:[36.8,-1.3,'',0,0],doh:[51.5,25.3,'',0,0],rov:[25.7,66.5,'',0,0],ath:[23.7,38,'',0,0],rom:[12.5,41.9,'',0,0],zur:[8.5,47.4,'',0,0],fra:[8.7,50.1,'',0,0],lon:[-0.1,51.5,'',0,0],lis:[-9.1,38.7,'',0,0],nyc:[-74,40.7,'',0,0],hon:[-157.9,21.3,'',0,0],syd:[151.2,-33.9,'',0,0],sin:[103.8,1.4,'',0,0],bkk:[100.5,13.7,'',0,0],gum:[144.8,13.5,'',0,0]};
var WSG=[['tok','nbo',0],['nbo','doh',0],['doh','rov',0],['rov','ath',0],['ath','rom',0],['rom','zur',0],['zur','fra',0],['fra','lon',0],['lon','lis',0],['lis','nyc',0],['nyc','hon',0],['hon','syd',-360],['syd','sin',0],['sin','bkk',0],['bkk','gum',0],['gum','tok',0]];
function wmx(lon){return 22+(lon+180)/360*276}function wmy(lat){return 40+(75-lat)/130*48}
function wmPt(a,b,sh,f){var A=WP[a],B=WP[b],lon=A[0]+(B[0]+sh-A[0])*f,lat=A[1]+(B[1]-A[1])*f,x=wmx(lon),y=wmy(lat);while(x<22)x+=276;while(x>=298)x-=276;return [x,y]}
function wmN(a,b,sh){var A=WP[a],B=WP[b];return Math.max(2,Math.round(Math.sqrt(Math.pow((B[0]+sh-A[0])*.77,2)+Math.pow((B[1]-A[1])*.37,2))/2.2))}
function wmSeg(i,f,col){var sg=WSG[i],n=wmN(sg[0],sg[1],sg[2]);for(var k=0;k<=n*f;k++){var q=wmPt(sg[0],sg[1],sg[2],k/n);R(col,q[0]-1,q[1]-1,2,2)}}
BGS.rtmap=function(ctx,S){
 airWall('#e9edf3');floorAir('#d8dce6','#c4c8d4');
 R('#0b1d33',17,36,286,56);R('#f4f1e8',17,36,286,1);R('#f4f1e8',17,91,286,1);R('#1c4a78',22,40,276,48);
 for(var r=0;r<WM.length;r++){var row=WM[r];for(var c0=0;c0<row.length;c0++)if(row.charAt(c0)==='#')R(((r+c0)%5===0)?'#4f9a5c':'#3f8450',22+c0*3,40+r*3,3,3)}
 var rf=(S&&S.rf)||0,rn=(S&&S.rn)||0,e=(S&&S.rt!=null)?t-S.rt:0,D=.8,mv=0;
 for(var i=0;i<WSG.length;i++){if(i<rf){wmSeg(i,1,'#ffd36a');mv=i+1}else if(i<rn){var f=Math.max(0,Math.min(1,(e-(i-rf)*D)/D));if(f>0){wmSeg(i,f,'#ffd36a');mv=i+1}}}
 Object.keys(WP).forEach(function(k){var p=WP[k],x=wmx(p[0]),y=wmy(p[1]);R('#0b1d33',x-2,y-2,4,4);R('#ffd36a',x-1,y-1,2,2);if(p[2])T(p[2],x+p[3],y+p[4],5,'#fff')});
 if(mv>0)T('MOVES '+mv+'/16',60,98,6,'#ffd36a');
 if(S&&S.stp>0)T('STOPS '+S.stp+'/15',250,98,6,'#ffd36a')};

/* ===== タスク188: 冒頭の再構成 =====
   タスク211(キング決定 2026-12-13): 逆再生の声は廃止。賢者はふつうの英語をゆっくり読み(声は賢者の声 'sage'。Azure が使えなければ端末の読み上げ)、日本語訳を字幕に出す。
   1行ごとの ▶ Next ボタンは置かない。読み終わったら少し間をおいて自動で次の行へ(さらっと流れる)。字幕の枠をタップしても次へ。
   声が鳴らない(音オフ・読み上げなし)ときは、字幕の長さに合わせた時間で自動で進む(場面は止まらない)。このあいだ、キングとルルは応答しない。
   4行のあと、プレイヤーがチケットを本当に選ぶ(物としてのチケット2枚から1枚。star=スターアライアンス / ow=oneworld Explorer)。
   選んだ券は save.win.tk に置く(新しい鍵。古いセーブには無い＝従来どおりスター)。発券(win_pass)で save.ticket になり、旅の表(TRIP.setTicket)もそれになる。
   流れ: 賢者(逆再生4行) → チケットを選ぶ → 窓口へ(同意の1枚・宣言 win_decl・ルート数え・値段・読み上げ・名前) → 発券。
   夢の中の賢者(dream_1)は通常の英語のまま(ここでは触らない)。 */
var REVLINES=/*REVLINES*/[];
var REV211={rate:.85,gap:650,min:2600,perCh:140,max:16000,wait:6000};   /* タスク222: wait=賢者の声が鳴りはじめるのを待つぶん(azvoice.js の SAGE_START_MS と START_MS の差)を保険の時計に足す */   /* 賢者の速さ(ゆっくり)・読み終わりから次の行までの間・声なしのときの1行の時間(字幕の文字数×perCh、min〜max) */
function revDlg(){DLG.sage_rev=DLG.sage_rev||{who:'Sage',story:0,bg:'sage',sp:'sage',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'',lines:[],words:[],win:1,auto:1,hook:'rev'};
 DLG.win_pick=DLG.win_pick||{who:'Lulu',story:0,bg:'tdesk',sp:'',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'',lines:[],words:[],win:1,auto:1,hook:'pick'};
 DLG.pick221=DLG.pick221||{who:'Lulu',story:0,bg:'sage',sp:'',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'',lines:[],words:[],win:1,auto:1,hook:'pick',view:1}}   /* タスク221: チェックモードで賢者の広間のチケット選びだけを見る(選んでも記録は変えず、地図へ戻る) */
revDlg();
/* 券を選んでよいか: まだ発券前で、窓口の会話(宣言・説明・段)に入っていない人だけ。古いセーブで窓口の途中の人には出さない(券は従来どおりスター) */
function pickOpen(){var W=save.win;if(save.ticket)return false;if(!W||W.done)return true;return !(W.step>0||(W.dd&&!W.od)||W.rr)}   /* 2026-12-21: 賢者の広間で誓いを読んだ人(od)は、誓いのあとチケットセンターで券を選ぶ */
function pickDue(){var W=save.win;return pickOpen()&&!(W&&!W.done&&(W.tk==='star'||W.tk==='ow'))}
function tkNow(){var W=save.win;return (W&&W.tk==='ow')?'ow':'star'}
function revStart(){revPre(0);startVid(PBY.sage,'sage_rev','hub')}   /* タスク222: 1行目の声を先に作りはじめる */
function revPre(k){try{var L=REVLINES[k];if(L&&L.en&&typeof AZV!=='undefined'&&AZV&&AZV.pre)AZV.pre('sage',L.en,REV211.rate)}catch(e){}}   /* タスク222 */
function revSndOff(){try{return localStorage.getItem('kd_snd')==='off'}catch(e){return false}}
function revMs(L){return Math.max(REV211.min,Math.min(REV211.max,String(L.jp||'').length*REV211.perCh))}
function revScene(S){
 try{if(typeof CHANT!=='undefined')CHANT.stop()}catch(e){}   /* 最初の会話が始まったときと同じく、オープニングのチャントは止める(050) */
 var sid=G.sid,i=0,tm=0,guard=0,REVLINES=revLines1221();G.phase='rev';clearPanel();$m('tapHint').textContent='';
 function clr(){clearTimeout(tm);clearTimeout(guard)}
 function show(){
  if(G.sid!==sid)return;clr();
  var my=i,L=REVLINES[i];
  applyCtx({bg:'sage',who:'Sage',sp:'sage',hero:'blue',lulu:'plain',gold:0});
  setMsgInstant(L.jp,'Sage');clearPanel();$m('tapHint').textContent='▼';
  function after(ms){if(G.sid!==sid||G.phase!=='rev'||i!==my)return;spSay=false;clearTimeout(tm);tm=setTimeout(function(){if(i===my)next()},ms)}
  stopSay();
  if(L.en&&!revSndOff()){spSay=true;
   say(L.en,REV211.rate,1,function(){after(REV211.gap)},'sage');
   revPre(i+1);   /* タスク222: 次の行の賢者の声を、いま読んでいるあいだに作っておく */
   guard=setTimeout(function(){after(0)},Math.max(revMs(L),L.en.length*160+7000)+REV211.wait)}   /* 声の終わりが来ないときの保険 */
  else{spSay=false;tm=setTimeout(function(){if(i===my)next()},revMs(L))}}
 var busy=false;
 function next(){if(G.sid!==sid||G.phase!=='rev'||busy)return;busy=true;setTimeout(function(){busy=false},250);
  clr();stopSay();spSay=false;i++;
  if(i<REVLINES.length){show();return}
  G.phase='revdone';clearPanel();$m('tapHint').textContent='';
  if(window.__CHK&&!pickOpen()){showMap();return}
  if(oathDue1221()){oath1221(S);return}   /* 2026-12-21(キング決定): 賢者の広間で旅立ちの誓い。券はこのあとチケットセンターで選ぶ */
  winStart()}
 S.revNext=next;show()}
/* 字幕の枠をタップしても次へ(1行ごとにタップで進む) */
try{$m('msg').addEventListener('click',function(){var S=G.scene;if((G.phase==='rev'||G.phase==='oath1221')&&S&&S.revNext)S.revNext()})}catch(e){}
/* ---- チケットを選ぶ(物としての券2枚から1枚を取る) ----
   タスク221(キング決定 2026-12-14): どちらを選ぶか考えさせる表示。カタカナ名・世界一周・その券だけの決まり(大きく)・2枚に共通の決まり(下に1行)。
   数字は公式で確認できたものだけ(tour-src/pick221_data.py。出典と確認日は docs/pm/deliverables/221-report-v1.md)。選ぶしくみ(save.win.tk・窓口へ)は 188 のまま */
var PICK221=/*PICK221*/null;
function pickLeg(tk){try{var L=TRIP.LEGS[tk][0];return L[0]+' → '+L[1]}catch(e){return tk==='star'?'HND → NBO':'HND → DOH'}}
var PICKCARDS=[['star','STAR ALLIANCE'],['ow','oneworld Explorer']];
/* tkcities1228(キング決定 2026-12-28): 券ごとに「このゲームで遊べる町」の数を出す。数は書かずに、旅の区間(TRIP.LEGS)のうち場面のある町(TRIP.IMPL)を数える(通り過ぎるだけの町は入らない)。
   券の決まり「寄れる町 2〜15」(公式の数字・PICK221)とは別のもの。文は pick221_data.py の TOWN1228。道順も記録もさわらない(読むだけ) */
var TOWN1228=/*TOWN1228*/null;
function pickTowns(tk){try{var m={};TRIP.LEGS[tk].forEach(function(l){[l[0],l[1]].forEach(function(c){if(TRIP.IMPL[c])m[c]=1})});return Object.keys(m).length}catch(e){return 0}}
function pickRun(S){
 var sid=G.sid;G.phase='pick';
 var desk=!!(S&&(S.vid==='win_explain'||S.vid==='win_pick'));   /* 2026-12-21(キング決定): チケットセンターで、係員が日本語で「どっちにしますか？」 */
 if(desk){applyCtx({bg:'tdesk',who:'Desk agent',sp:'desk_rtw',hero:'blue',lulu:'plain',gold:0});var qj=PICKQ1221;setMsgInstant(qj,'Desk agent');spSay=true;say(qj,.95,1,function(){spSay=false},'desk_rtw')}
 else{applyCtx({bg:S&&S.d&&S.d.bg||'sage',who:'Lulu',sp:'lulu',hero:'blue',lulu:'plain',gold:0});
 var en='Which ticket, King?';setMsgInstant(en,'Lulu');spSay=true;say(en,.95,1.35,function(){spSay=false})}
 clearPanel();var P=PICK221||{},wrap=el('div','tkwrap'),box=el('div','tkpick'),used=false;
 if(P.q)wrap.appendChild(el('div','tkq',P.q));
 PICKCARDS.forEach(function(c){var b=el('button','tkc tkc-'+c[0]),D=(P.cards||{})[c[0]];b.type='button';b.dataset.tk=c[0];
  b.appendChild(el('span','tkn',c[1]));
  if(D){b.appendChild(el('span','tkk',D.kana));b.appendChild(el('span','tkr',D.rtw+'／'+D.rtwj))}else b.appendChild(el('span','tkr','Round the World'));
  b.appendChild(el('span','tkl',pickLeg(c[0])));
  if(D){var f=el('span','tkf');f.appendChild(el('span','tkfk',D.key));f.appendChild(el('span','tkfv',D.val));b.appendChild(f)}
  var tw=(TOWN1228||{})[c[0]],tn=pickTowns(c[0]);
  if(tw&&tn){var g=el('span','tkt');tw.forEach(function(x){g.appendChild(el('span','tktp',x.replace('{n}',tn)))});b.appendChild(g)}   /* 折り返すときは、かたまりの間だけ */
  b.addEventListener('click',function(){if(used||G.sid!==sid||G.phase!=='pick')return;used=true;stopSay();spSay=false;
   box.classList.add('took');b.classList.add('take');
   if(S&&S.d&&S.d.view){later(1200,function(){if(G.sid===sid)showMap()});return}   /* 221: チェックモードの見るだけ(記録は変えない) */
   var W=save.win;if(!W||typeof W!=='object'||W.done){W=save.win={step:0,m:{},cont:5,pick:null,ver:2,vis:0,dd:(W&&W.dd)?1:0,dk:(W&&W.dk)?1:0,rr:(W&&W.rr)?1:0,rrv:(W&&W.rrv)||0}}
   W.tk=c[0];storeSave();try{Snd.fx('sparkle')}catch(e){}
   later(900,function(){if(G.sid!==sid)return;G.phase='picked';
    if(S&&(S.vid==='win_pick'||S.vid==='win_explain')){winRun();return}   /* 窓口(チケットセンター)で選んだ: そのまま窓口の流れへ */
    winStart()})});
  box.appendChild(b)});
 wrap.appendChild(box);
 if(P.both&&P.both.length)wrap.appendChild(el('div','tkboth','どちらも：'+P.both.join('・')));
 panel.appendChild(wrap)}
function pickScene(S){pickRun(S)}

/* ===== 2026-12-21(キング決定): 冒頭の流れ =====
   賢者の心得(5行) → 賢者「今からこの広間で英語を話してみてくれ。…」 → ルル(日本語・Aoi の声)「キング、私のあとに続いて…」 → 気持ちの選択肢(3つ・断る選択肢なし。どれも同じ)
   → (声を送ってよいかの1枚・初回だけ) → 旅立ちの誓い(sage_decl: ルルのお手本はいつもの枠、キングの番は巻物の別枠に大きな文字。9文のまま)
   → チケットセンター: 世界一周航空券の説明(win_explain) → 最後に「どっちにしますか？」で券を選ぶ → ルート数え・券の中身の確認(値段)・名前・発券(win_*)
   → チケットセンターの人が世界マップを渡す → 世界一周の地図を飛行機が回って羽田へ戻る → DAY 1 → 羽田(trip.js の map1221)。
   sage_1〜3(世界一周の説明・ナイロビ・アライアンス・英語のコツ)は通常の流れには入れない(メニュー・チェックモードのまま)。 */
var OATH1221=/*OATH1221*/null,PICKQ1221='どっちにしますか？';
/* 誓いをまだ読んでいない、券を買う前の人(券を選ぶ前・窓口の途中ではない) */
function oathDue1221(){var W=save.win;return pickOpen()&&!(W&&W.dd)&&!!OATH1221}
function revLines1221(){var L=REVLINES.slice();try{if(oathDue1221()&&OATH1221.sage)L.push(OATH1221.sage)}catch(e){}return L}
function oathW1221(){var W=save.win;if(!W||typeof W!=='object'||W.done){W=save.win={step:0,m:{},cont:5,pick:null,ver:2,vis:0,dd:(W&&W.dd)?1:0,dk:(W&&W.dk)?1:0,rr:(W&&W.rr)?1:0,rrv:(W&&W.rrv)||0};storeSave()}return W}
function oath1221(S){
 var O=OATH1221,sid=G.sid,went=false;G.phase='oath1221';oathW1221();
 applyCtx({bg:'sage',who:'Lulu',sp:'lulu',hero:'blue',lulu:'plain',gold:0});
 clearPanel();setMsgInstant(O.lulu,'Lulu');$m('tapHint').textContent='▼';
 function go(){if(went||G.sid!==sid||G.phase!=='oath1221')return;went=true;clearTimeout(gd);spSay=false;stopSay();oathFeel1221(S)}
 spSay=true;say(O.lulu,.95,1.35,function(){later(400,go)},'lulu');   /* ルルの日本語(羽田より前の案内だけ)。声は azvoice.js の LULU_JA(Aoi)。Azure が使えなければ字幕だけ */
 var gd=setTimeout(go,Math.max(9000,O.lulu.length*160+9000));
 S.revNext=go}
function oathFeel1221(S){
 var O=OATH1221,sid=G.sid;G.phase='oathfeel';clearPanel();$m('tapHint').textContent='';
 try{if(typeof ja223Css==='function')ja223Css();var p=el('p','lu223');p.id='lead1221';p.setAttribute('lang','ja');p.textContent=O.lead;panel.appendChild(p)}catch(e){}   /* オープニングの語りから移した2行(文字だけ・声なし) */
 var box=el('div','dqbox feel1221'),bs=[];
 O.feel.forEach(function(t,i){var b=el('button','dq');b.type='button';b.dataset.feel=String(i);b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',t));
  b.addEventListener('click',function(){if(G.sid!==sid||G.phase!=='oathfeel')return;G.phase='oathgo';stopSay();try{save.feel1221=i;storeSave()}catch(e){}oathGo1221()});box.appendChild(b);bs.push(b)});
 panel.appendChild(box);
 function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});sel(0)}   /* 選択肢は文字だけ(読み上げない・タスク240)。どれを選んでも同じ発音の場面へ(会話は足さない) */
function oathGo1221(){if(voiceNeedConsent()){G.c1221=1;winConsent();return}oathDecl1221()}
function oathDecl1221(){oathW1221();startVid(PBY.sage,'sage_decl','win')}
function oathDone1221(){winStart()}   /* 誓いのあと: チケットセンターへ(winRun が説明 win_explain → 券えらび → 窓口の段) */
